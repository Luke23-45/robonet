# Workcell CI Ledger v4 — Independent Review, Iteration 04: Log

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Verdict:** NOT READY (see `findings.md`: 0 Critical,
0 High, 2 Medium, 0 Low — 2 findings).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Files reviewed (read in full or by targeted section)

- `ledger/MASTER_LEDGER.md`, `ledger/README.md`.
- All 11 phase directories, all five files each (55 files):
  `ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md`.
  Read in full: P10.31, P10.32, P10.33, P10.28, P10.29, P9.31, P9.32, P8.31,
  P8.32, P8.33, P8.28, P3.10, P3.18, P3.30, P4.01, P4.11, P4.15, P4.16, P5.26,
  P8.21, P8.22, P8.23, P0.32, P0.33, P1.31, P1.32, P2.32, P2.33, P6.31, P6.32,
  P7.32, P7.33, P2.29; Phase 9 and Phase 10 CHECKLIST.md read in full; every
  check below ran over all 55 files unless stated.
- Prior rounds, read in full: `_iterations/iteration-03/findings.md`,
  `_iterations/iteration-03/patch-log.md`, `_iterations/iteration-03/iteration-log.md`,
  `_iterations/iteration-02/findings.md` (for the extra-box inventory and the
  README rule 3 wording). The v4 patcher's script `/tmp/verify-v4.py` was not
  present on this machine and was not used or relied on.
- Sources, read in full or by targeted section:
  - `docs/foundations/main.md` (518 lines, §§2–12; §11 and §12 read verbatim)
  - `docs/foundations/system_design.md` (2,110 lines, §§1–20; §5.6, §8.1,
    §8.5, §11.1, §12.2, §14.3, §14.4, §15.4, §16, §17, §20 read verbatim)
  - `docs/context/` v5: README + files 01–15 (2,689 lines total including
    README, as stated) and `_review/FINALIZATION.md` (read for the v5 honest
    limit: no fresh independent review; iteration-05 cancelled).

## Checks run

### 1. Subtask counts, IDs, checkboxes — and the counting-method correction

My first script (`/tmp/it04_verify.py`) had a real bug: `re.split` with a
capturing group interleaves IDs and text, misaligning subtask blocks (it still
returned the right headline counts, but its per-subtask field/graph results
were unreliable). I caught it by cross-checking P8.32's Dependencies against
the file, discarded that script's per-subtask output, and rewrote the parser
fresh (`/tmp/it04_graph.py`, headings located with `re.finditer` and blocks
sliced by position). All per-subtask results below come from the corrected
parser. Lesson recorded here so the next reviewer does not reuse the first
script's method.

| Check | Method | Result |
|---|---|---|
| `## P<N>.<nn>` headings per phase | `re.findall(r"^## (P\d+\.\d+) ")` per file | 33/32/33/32/32/32/32/33/33/32/33 = **357**, exactly as claimed |
| ID sequences | extracted IDs per phase | complete 01..33/32 per phase, **no duplicates, no gaps**; no duplicate subtask titles |
| Acceptance boxes, occurrences | `count('- [ ]')` per file | 132/135/134/121/129/130/139/150/138/162/168 = **1,538** (reproduces the claimed number) |
| Acceptance boxes, **real** | lines whose stripped form starts with `- [ ]` | 130/133/132/119/127/128/137/148/136/160/166 = **1,516** — see finding M-02 (it-04). The 22-difference is exactly 2 prose mentions per ledger header (e.g. Phase 0 lines 16, 23) |
| Checked boxes | `count('- [x]')` over phase ledgers + checklists | **0** (the one `- [x]` in the tree is `README.md:65`, documentation of the convention; the `- [x]` hits inside `_iterations/` are review prose) |
| CHECKLIST boxes, occurrences | `count('- [ ]')` per file | 33/32/33/33/34/34/34/34/34/33/34 = **368** (reproduces the claimed number) |
| CHECKLIST boxes, **real** | lines starting with `- [ ]` | 33/32/33/32/33/33/33/33/32/33 = **360** — see M-02. The 8-difference is 1 header mention each in Phases 3–10 (lines 9/11/13/10/9/9/5/5) |
| Grand total, real | 1,516 + 360 | **1,876, not 1,906** |
| CHECKLIST-to-subtask mapping (box level) | every subtask ID named in ≥1 box of its phase CHECKLIST | **all 357 named**; only 3 boxes name no subtask (Phases 3/4/5 "Exit-gate review held" items) — not 11 as iteration-02 stated |
| Template fields per subtask | corrected parser: each block searched for Objective / Trace-or-Foundation-trace / Inputs / Steps / Deliverable / Acceptance criteria / Owner / Dependencies / Verification / Risks | all present in **357/357**, 0 missing |

### 2. Dependency graph — Dependencies lines AND Inputs lines (corrected parser, `/tmp/it04_graph.py`)

Ranges (`P8.01–P8.26`) expanded, a line starting `None` treated as empty,
Tarjan SCC for cycles.

| Check | Result |
|---|---|
| Dangling refs (Dependencies; union) | **0** in both graphs |
| Cycles (Dependencies-only) | **none** |
| Cycles (union, Dependencies + Inputs) | **exactly 4 SCC groups**: {P8.21, P8.22, P8.23}, {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26} — the same 5 cycles iteration-03 ruled genuinely broken; the P4.11 leg shares the H-03 placeholder break (see findings.md, verified-and-passed) |
| Cross-phase forward edges (Dependencies) | **0** |
| Forward same-phase edges (Dependencies) | **22**: P3.06→P3.17; P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27; P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33; P9.11→P9.14, P9.11→P9.15, P9.12→P9.13; P10.23→P10.28, P10.29→P10.33, **P10.31→P10.33** (new in v4), P10.32→P10.33 — **every one with a sequencing note** |
| Forward/later-phase Inputs-only refs | **exactly 5**: P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26 — all labelled non-prerequisites |
| Cross-phase Inputs refs (any direction) | 92 total; all except the 5 above point backwards (earlier phase) or are covered by a Dependencies edge. P10.02's Inputs name both the P8.33 final RC and the P8.28 draft report; its Dependencies are `P10.01; P8.33; P9.29` |
| P9.31/P9.32 and P10.31/P10.32 cycle check | Adding P9.32 to P9.31's (or P10.32 to P10.31's) Dependencies **would** create a genuine cycle (handover Inputs include the gate's exit-gate record) — patcher's cycle claim CONFIRMED; the pattern is nevertheless not sound — see finding M-01 (it-04) |

### 3. Iteration-03 fix verification (method per item in findings.md)

Each finding re-checked against the file it patches, not against the patch
log: P10.31 read in full with line numbers (Inputs :729, Dependencies :744,
sequencing note :745); MASTER §3 (:54) and README rule 4 (:95) read plus a
whole-ledger grep for `last subtask` and for the stale phrases; P8.31 read in
full (`ledger_phase_8.md:687–703`) plus P8.33/P8.32 component and dependency
re-checks. Result: **3 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED** — see the
table in `findings.md`. The patcher's P8.31 no-change call was re-verified
from the full subtask text (CONFIRMED). The patcher's P9.31 observation was
challenged independently: cycle claim CONFIRMED, "pattern is sound"
conclusion REJECTED — see findings.md §Ruling and M-01 (it-04).

### 4. Trace resolution (fixed heading parser) + semantic spot-checks

- Extracted every `system_design §…` (**719** refs, phase files only) and
  `main.md §…` (**324** refs) in all 55 phase files and checked the section
  number against the real heading sets (system_design §§1–20 with
  subsections; main.md §§2–12). Result: **all section numbers resolve**.
  The only `main.md §1` mentions (6) are the correct negative examples
  stating that no §1 exists. (Iteration-03's 748/331 included MASTER +
  README; the difference is those two files' refs.)
- Context files 01–15 all referenced; ADR-001–012 and OQ-01–OQ-35 all
  present in at least one phase ledger.
- Semantic spot-checks against the foundation text, all read verbatim by me:
  §11.1 thirteen manifest fields; §12.2 eleven controls; §15.4 five aims +
  three questions; §16 Gate 5 six elements; §17 eight winner criteria; §20
  milestone four inputs / six outputs / five acceptance items and five
  unestablished items; §8.1 ten inputs; §5.6 six operators; §14.3 ten
  scenarios; §14.4 seven mutations; §8.5 six result values + five scope
  fields; main.md §12 five go/no-go items + stop condition first; §9.1
  four parts / §9.3 five parts; §7.2 nine node types / eight relations.
  Every system_design section (§§1–20, incl. §6.3, §10.4, §13.2, §3.3, §19)
  is referenced at least once in a phase ledger.

### 5. Hard rules (grep across all ledger files, excl. `_iterations/`)

- `CellGuard`: **26 hits**, each line read — all prohibition / negation /
  stale-quote contexts (headers, P0.04/P0.05, CONTEXT files, P0.29 conflict
  list, MASTER §7). **Pass.** (Iteration-03 reported 27; my exhaustive grep
  over phase files + MASTER + README returns 26 — no use as a product name
  in either count.)
- `vendor-neutral` / `vendor neutral`: 25 hits; all prohibitions, the §1
  scoped rule, or non-goals. The three non-negated hits are the P0.32
  verification-method line, the P8.30 risk line quoting the false claim
  "OPC UA makes us vendor-neutral" as a failure mode, and the P9 PLAN
  non-goal "a universal vendor-neutral test runner". **Pass.**
- Safety/certification (`certif`, 85 hits; `ISO 10218` / `IEC 61508` /
  `IEC 62061` / `ISO 13849`): sampled — only negations, boundary statements,
  non-goals, and verification-method greps. **Pass.**
- Unqualified `PASS`: sampled across phases — all scoped definitions,
  negations ("never become an unqualified PASS"), or the §8.5 table. The
  P9.31/P10.31 "verdict PASS" is a gate verdict conditioned on all checklist
  items evidenced, with a partial gate recorded as NOT MET. **Pass.**
- `70% faster`: 13 hits, all prohibitions. **Pass.**
- `8 hours` / `44 minutes`: 6 hits each — all the recorded main.md rounding
  error or the precise "8h 07m 44s → 44m 11s, f7, FDC-based only" figure,
  never as a target. **Pass.**
- `UNVERIFIED`: 155 lines in phase files — sampled across phases; all label
  open items as open, none presented as fact. **Pass.**
- `not independently verified`: 1 hit remains (Phase 9 RESEARCH:88, Ugarte
  et al. 2025 venue/article details), correctly labelled PARTIALLY
  VERIFIED with "background only" use. **Pass.**
- Stale counts/phrases: `21 forward` / `20 forward` / `18 forward` /
  `Status: v1/v2/v3` / `it is v1/v2/v3` / `in v3 are unchecked` /
  `356 subtasks` / stale `P8.01–P8.32` / `P10.01–P10.32` ranges /
  `P10.01–P10.30.` as P10.31 Dependencies / `mirrors P8.31` /
  `Gate 5 input (P8.33 final pack)` — **0 hits each** (excl. `_iterations/`).
  The only `1,533` mention is the labelled v2-history figure inside the
  wrong README:68 sentence (finding M-02).

### 6. Research spot-checks against primary sources (live, this review)

| Claim | Source checked | Method / status | Result |
|---|---|---|---|
| IEC 62443-4-1:2018, Ed. 1.0, 2018-01-15, stability 2027 (P10.19) | Web search, multiple sources incl. IEC webstore listing | Ed. 1.0 published 15 Jan 2018; IEC lists stability date 2027; eight practices | **CONFIRMED** |
| ISO 10218-2:2025, 2nd ed., 5 Feb 2025, incl. disposal (P10.21) | Web search, ISO catalogue / Standard Norge / DPS Albania | Ed. 2, published 5 Feb 2025 | **CONFIRMED** (one secondary source lists 04-Feb-2025; the ledger's date matches the ISO catalogue) |
| NIST SP 800-82 Rev. 4 Initial Public Draft, comments to 30 Nov 2026; Rev. 3 final Sep 2023 (P10.20, MASTER §4) | Web search, NIST CSRC drafts-open-for-comment + publication notice | IPD published 21 Sep 2026; comments due 30 Nov 2026; Rev. 3 (Sep 2023) remains in force | **CONFIRMED** |

Not re-verified by me in this round (carried from iteration-01/02/03, labelled
as such in the ledger): Dantas Zenodo v1.5.2 (record 24573176), rusqlite 0.43.0
(2026-11-15, crates.io), Beremiz v1.6.2 (2026-11-08, GitHub releases), TIA Test
Suite v21 pages, arXiv:2609.18994 counts, ISSRE 2023 and other paper DOIs,
IEC/ISO standard texts (paywalled), MatIEC / iec-checker / PLCverif / TcUnit
latest versions (correctly labelled UNVERIFIED in the ledger).

## What was verified vs not verified

**Verified by me (primary source or foundation text):** all counts and ID
sequences (with the counting-method correction in §1); all trace section
numbers (719 + 324 refs); the §5.6, §8.1, §8.5, §11.1, §12.2, §14.3, §14.4,
§15.4, §16, §17, §20, main.md §11/§12 texts verbatim; the iteration-03 fixes
in full (P10.31, MASTER §3, README rule 4, P8.31 risk line) and the P8.31
no-change call; the dependency graph over `Dependencies:` lines (0 cycles /
0 dangling / 0 cross-phase forward / 22 forward, all sequenced) **and** over
`Dependencies:` + `Inputs:` lines (exactly 4 SCC groups, each ruled on from
the full subtask text); the P9.31/P10.31 exit-gate pattern across all 11
phases (every exit-gate and handover subtask read in full — only P9.31 and
P10.31 claim whole-CHECKLIST completion); CHECKLIST-to-subtask mapping for
all 11 phases at box level; template-field completeness for all 357 subtasks;
hard-rule compliance (all hits in the categories above read or sampled as
stated); the version/date claims in the table above marked CONFIRMED; the
iteration-01/02/03 files unedited (mtimes 08:15–08:47, pre-dating the v4
patch-log at 08:47; the only "v4" string in the iteration-01/02 files is
"OpenPLC Runtime v4.4.0" in the iteration-01 log).

**Not verified by me (carried, labelled as such in the ledger):** the items
in the last row of §6 above; full texts of the cited papers (DOIs checked
for resolution where possible in iteration-01; paper texts not read);
IEC/ISO standard texts beyond the catalogue metadata in §6; the CODESYS
Test Manager `--noUI` help page content beyond iteration-01's corroboration.

**Observations, not findings:** (1) README rule 3's "(no mutual-dependency
pairs remain)" is true of the Dependencies graph and is the wording
iteration-03 already confirmed; the union graph still holds 4 labelled
non-prerequisite pairs, all ruled genuinely broken — the sentence is read in
its rule-3 context ("the Dependencies line governs"), so I do not flag it.
(2) Handover acceptance box 1 ranges are inconsistent in form — P6.32/P7.33
list "Every P6.01–P6.31 / P7.01–P7.32" (excluding the handover itself) while
P8.32/P9.32/P10.32 list the full range including themselves — harmless,
since listing oneself is satisfied by the note existing; not flagged.
(3) The Phase 3/4/5 RESEARCH.md "handover as the last subtask" lines
describe the FlexCore template's format, explicitly excluded from L-01
(it-03); left as is.

## Gaps checked (no finding)

Go/no-go five items (P10.05–P10.09 + verdict P10.10 with stop condition
first); Gate 0 spikes A/B/C (P0.17, P5.17–P5.21); §15.4 five aims + three
questions (P10.03, P9.31, P7.32); §8.5 result semantics (P3.23/P3.24, P5.31,
P6.16/P6.17 — sampled, consistent); ADR and OQ coverage (see §4); licence
UNDECIDED with the Gate 5 audit circularity recorded (P0.20, P8.26, P10.17);
main.md §11 three decisions recorded as reopened/contradictory (OQ-01, §17)
rather than frozen; handover subtasks in all phases; MASTER §2 Phase 8/9/10
exits consistent with the H-04 ownership ruling; P10.02 correctly names both
the P8.33 final RC and the P8.28 draft report; P8.19 step 5 / P8.20 step 5 /
P8.24 step 5 / P8.26 step 4 all reference the P8.28 draft / P8.33 final split.
