#!/usr/bin/env python3
"""Workcell CI ledger v3 verification: counts, IDs, checkboxes, and the
dependency graph over BOTH Dependencies: and Inputs: lines (H-01 it-02)."""
import re, sys
from pathlib import Path

LEDGER = Path.home() / "workspace/workcell-ci/ledger"
PHASES = sorted(LEDGER.glob("phase-*/ledger_phase_*.md"))

ID_RE = re.compile(r"P(\d+)\.(\d+)")
RANGE_RE = re.compile(r"P(\d+)\.(\d+)[\u2013\-]P(\d+)\.(\d+)")

def expand_refs(line: str) -> set:
    """Expand a Dependencies/Inputs line into a set of subtask IDs."""
    line = line.strip()
    if line.startswith("None"):
        return set()
    refs = set()
    for m in RANGE_RE.finditer(line):
        p1, a, p2, b = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))
        assert p1 == p2, f"cross-phase range in: {line}"
        for n in range(a, b + 1):
            refs.add(f"P{p1}.{n:02d}")
    # remove ranges so single refs inside them are not double-counted (harmless anyway)
    stripped = RANGE_RE.sub("", line)
    for m in ID_RE.finditer(stripped):
        p, n = int(m.group(1)), int(m.group(2))
        refs.add(f"P{p}.{n:02d}")
    return refs

def parse_phase(path):
    text = path.read_text()
    blocks = re.split(r"(?m)^## (P\d+\.\d+) ", text)
    # blocks[0] = header, then pairs (id, body)
    subs = {}
    header = blocks[0]
    for i in range(1, len(blocks), 2):
        sid = blocks[i]
        body = blocks[i + 1] if i + 1 < len(blocks) else ""
        deps, inputs = set(), set()
        for line in body.splitlines():
            if line.startswith("- **Dependencies:**"):
                deps = expand_refs(line.split(":", 1)[1] if False else line[len("- **Dependencies:**"):])
            elif line.startswith("- **Inputs / prerequisites:**"):
                inputs = expand_refs(line[len("- **Inputs / prerequisites:**"):])
        subs[sid] = {"deps": deps, "inputs": inputs, "body": body,
                     "seq_note": "Sequencing" in body,
                     "boxes": body.count("- [ ]"), "checked": body.count("- [x]")}
    return header, subs, text

def cycles(graph):
    WHITE, GREY, BLACK = 0, 1, 2
    color = {n: WHITE for n in graph}
    found = []
    def dfs(n, stack):
        color[n] = GREY
        stack.append(n)
        for m in sorted(graph.get(n, ())):
            if m not in graph:
                continue
            if color[m] == GREY:
                found.append(stack[stack.index(m):] + [m])
            elif color[m] == WHITE:
                dfs(m, stack)
        stack.pop()
        color[n] = BLACK
    for n in sorted(graph):
        if color[n] == WHITE:
            dfs(n, [])
    return found

all_subs = {}
per_phase_counts, per_phase_boxes = [], []
checklist_boxes, checklist_checked = [], 0
total_checked = 0
for path in PHASES:
    header, subs, text = parse_phase(path)
    all_subs.update(subs)
    per_phase_counts.append(len(subs))
    per_phase_boxes.append(text.count("- [ ]"))
    total_checked += text.count("- [x]")
    # sequence completeness within phase
    nums = sorted(int(s.split(".")[1]) for s in subs)
    expect = list(range(1, len(subs) + 1))
    assert nums == expect, f"{path}: sequence gap {nums} vs {expect}"
    assert len(set(subs)) == len(subs)
    # checklist
    ck = path.parent / "CHECKLIST.md"
    ctext = ck.read_text()
    checklist_boxes.append(ctext.count("- [ ]"))
    checklist_checked += ctext.count("- [x]")
    # every subtask named in checklist
    missing = [s for s in subs if s not in ctext]
    assert not missing, f"{path.parent.name}: subtasks missing from CHECKLIST: {missing}"

print(f"subtasks per phase: {per_phase_counts} total={sum(per_phase_counts)}")
print(f"acceptance boxes per phase ledger: {per_phase_boxes} total={sum(per_phase_boxes)}")
print(f"checked boxes in phase ledgers: {total_checked}")
print(f"CHECKLIST boxes per phase: {checklist_boxes} total={sum(checklist_boxes)} checked={checklist_checked}")
print(f"grand total boxes: {sum(per_phase_boxes) + sum(checklist_boxes)}")

# Inputs refs that are explicitly labelled NOT prerequisites in the ledger text
# (cross-reference / placeholder / forward-looking population note). A cycle
# in the union graph (Dependencies + Inputs) is a real defect UNLESS every
# Inputs-only edge on the cycle is in this set; likewise any forward
# same-phase or later-phase Inputs-only ref must be in this set.
# (source, target) -> reason
EXCLUDED_INPUTS = {
    ("P8.23", "P8.21"): "per-item method/reviewer records populated as corpus pairs are created in P8.21; P8.23 Dependencies are None (method definition precedes the corpus)",
    ("P8.23", "P8.22"): "the Zenodo pin itself is P8.22's job, not a prerequisite for defining the method",
    ("P3.10", "P4.01"): "H-03 placeholder: P4.01 does not exist yet at Phase 3 time and is explicitly NOT a dependency",
    ("P3.10", "P4.11"): "H-03 placeholder: same as P4.01",
    ("P3.18", "P4.01"): "consumed only after it freezes; rules written against P3.10 PLACEHOLDER edges, not a frozen schema",
    ("P3.30", "P4.16"): "labelled 'as a cross-reference, not a dependency to duplicate'",
    ("P4.15", "P5.26"): "labelled 'as a cross-reference'",
}

def phase_num(sid):
    return tuple(int(x) for x in sid[1:].split("."))

def build(kind):
    g = {}
    for sid, s in all_subs.items():
        refs = s["deps"] if kind == "deps" else s["deps"] | s["inputs"]
        g[sid] = refs
    return g

def build_prereq():
    g = {}
    for sid, s in all_subs.items():
        g[sid] = set(s["deps"]) | {r for r in s["inputs"] if (sid, r) not in EXCLUDED_INPUTS}
    return g

# --- (a) every forward same-phase or later-phase Inputs-only ref must be labelled ---
print("\nForward/later-phase Inputs-only refs (must be labelled non-prerequisites):")
bad = []
for sid in sorted(all_subs):
    for r in sorted(all_subs[sid]["inputs"] - all_subs[sid]["deps"]):
        sp, sn = phase_num(sid)
        rp, rn = phase_num(r)
        if rp > sp or (rp == sp and rn > sn):
            if (sid, r) in EXCLUDED_INPUTS:
                print(f"  {sid} -> {r}: LABELLED ({EXCLUDED_INPUTS[(sid, r)]})")
            else:
                print(f"  {sid} -> {r}: *** UNLABELLED FORWARD/LATER-PHASE INPUTS PREREQUISITE ***")
                bad.append((sid, r))
assert not bad, f"unlabelled forward/later-phase Inputs refs: {bad}"
print("  (all labelled)")

# --- (b) every union-graph cycle must contain a labelled non-prerequisite edge ---
# A cycle is a real execution deadlock only if EVERY edge on it is a
# prerequisite. One labelled non-prerequisite edge breaks the loop.
union = build("deps+inputs")
ucyc = cycles(union)
print(f"\nUnion-graph (deps+inputs) cycles found: {len(ucyc)}")
real = []
for c in ucyc:
    edges = list(zip(c, c[1:]))
    labelled = [(a, b) for (a, b) in edges if (a, b) in EXCLUDED_INPUTS]
    ok = bool(labelled)
    print(f"  cycle {' -> '.join(c)}: labelled non-prerequisite edge(s) {labelled or 'NONE'} -> {'broken, NOT a prerequisite cycle' if ok else '*** REAL CYCLE ***'}")
    if not ok:
        real.append(c)
assert not real, f"real prerequisite cycles: {real}"
print("  (no real prerequisite cycle in the union graph)")

for kind in ("deps", "deps+inputs", "prereq"):
    g = build_prereq() if kind == "prereq" else build(kind)
    dangling = sorted({r for refs in g.values() for r in refs if r not in g})
    cyc = cycles(g)
    fwd, cross_fwd = [], []
    for src, refs in g.items():
        sp, sn = (int(x) for x in src[1:].split("."))
        for r in refs:
            rp, rn = (int(x) for x in r[1:].split("."))
            if rp > sp:
                cross_fwd.append((src, r))
            elif rp == sp and rn > sn:
                fwd.append((src, r))
    no_note = [(s, r) for (s, r) in fwd if not all_subs[s]["seq_note"]]
    print(f"\n[{kind}] nodes={len(g)} dangling={dangling or 'none'} cycles={cyc or 'none'}")
    print(f"[{kind}] forward same-phase edges ({len(fwd)}): {sorted(fwd)}")
    print(f"[{kind}] cross-phase forward edges ({len(cross_fwd)}): {sorted(cross_fwd)}")
    print(f"[{kind}] forward edges whose source subtask lacks a Sequencing note: {no_note or 'none'}")

print("\nSequencing notes: v2 M-03 =",
      sum(p.read_text().count("Sequencing (v2, M-03)") for p in PHASES),
      "| v3 H-01 it-02 =",
      sum(p.read_text().count("Sequencing (v3, H-01 it-02)") for p in PHASES))
