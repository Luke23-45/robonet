# Workcell CI Ledger v5 — Patch Log, Iteration 04

**Patcher:** patching agent (did not review v4).
**Date:** 28 November 2026.
**Source findings:** `_iterations/iteration-04/findings.md` (0 Critical, 0 High,
2 Medium, 0 Low) and `iteration-log.md`, read in full before patching.
**Scope:** both iteration-04 findings applied. No subtask ID renumbered, no
subtask added or removed, no checkbox added, removed, or ticked.
**Files edited (6):**
`ledger/MASTER_LEDGER.md`, `ledger/README.md`,
`ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md`,
`ledger/phase-09-advanced-intelligence-mutation/CHECKLIST.md`,
`ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md`,
`ledger/phase-10-pilot-verification-release-hardening/CHECKLIST.md`.
**Files NOT edited:** `iteration-04/findings.md`, `iteration-04/iteration-log.md`
(and no other `_iterations/` file). No `FINALIZATION.md` written.
**Verification script:** `/tmp/verify-v5.py` (64 checks, all PASS — see §3).
It re-derives every count and the dependency graph from the files; it does not
reuse the iteration-04 reviewer's scripts.

## 1. M-01 (it-04) — APPLIED

**Finding:** P9.31 and P10.31 claim "CHECKLIST.md is complete" while the
checklist contains the handover box (P9.32 / P10.32), whose evidence can only
exist after the gate finishes. Fix is a rewording, not a dependency change.

### What changed

| File + subtask | Change |
|---|---|
| `phase-09…/ledger_phase_9.md`, P9.31 step 1 | "Complete CHECKLIST.md with evidence per item" → "…with evidence per item, **except the handover box (P9.32), which the handover subtask evidences after the gate**" |
| `phase-09…/ledger_phase_9.md`, P9.31 step 5 | Gate verdict PASS condition "all checklist items evidenced" → "**every checklist item except the handover box** evidenced" (same claim in the verdict line; left unscoped it would contradict the fixed box 1) |
| `phase-09…/ledger_phase_9.md`, P9.31 deliverable | "Completed CHECKLIST.md + exit-gate record" → "Completed CHECKLIST.md **(every item except the handover box, which P9.32 evidences)** + exit-gate record" |
| `phase-09…/ledger_phase_9.md`, P9.31 acceptance box 1 | "CHECKLIST.md is complete with evidence per item." → "…with evidence per item, **except the handover box (P9.32), which the handover subtask evidences**." |
| `phase-09…/ledger_phase_9.md`, P9.31 (new note) | New `Sequencing (v5, M-01 it-04)` note: the P9.32 box is the one item this subtask does NOT evidence; adding P9.32 to Dependencies would create a genuine cycle (P9.32 consumes the exit-gate record); P9.32 evidences its own box as its final act (P9.32 step 6) |
| `phase-09…/ledger_phase_9.md`, P9.32 step 6 (new step) | "Evidence the handover's own CHECKLIST box (P9.32) with the handover record as its final act — this is the one box the exit-gate subtask (P9.31) could not evidence, because the handover runs after the gate." No acceptance box added (that would change the checkbox counts restated under M-02) |
| `phase-09…/CHECKLIST.md`, P9.31 box (line 54) | "**Exit-gate self-check complete** — this checklist complete with evidence" → "— **every item in this checklist except the handover box evidenced**" (the same unachievable claim lived in the checklist box itself; a reword of the subtask alone would have left it standing) |
| `phase-10…/ledger_phase_10.md`, P10.31 objective | "Complete the Phase 10 exit-gate checklist with evidence per item" → "…with evidence per item **(except the handover box, P10.32, which the handover subtask evidences after the gate)**" |
| `phase-10…/ledger_phase_10.md`, P10.31 step 1 | Same scoping as P9.31 step 1, for P10.32 |
| `phase-10…/ledger_phase_10.md`, P10.31 step 5 | PASS condition scoped the same way as P9.31 step 5 |
| `phase-10…/ledger_phase_10.md`, P10.31 deliverable | Same scoping as P9.31 deliverable, for P10.32 |
| `phase-10…/ledger_phase_10.md`, P10.31 acceptance box 1 | Same scoping as P9.31 box 1, for P10.32 |
| `phase-10…/ledger_phase_10.md`, P10.31 sequencing note | `Sequencing (v4, M-01 it-03)` extended to `(v4, M-01 it-03; v5, M-01 it-04)` and now names the handover leg, as the finding requires: P10.32 consumes the exit-gate record, so adding it to Dependencies would cycle; P10.32 evidences its own box as its final act (P10.32 step 6) |
| `phase-10…/ledger_phase_10.md`, P10.32 step 6 (new step) | Same as P9.32 step 6, for P10.31/P10.32 |
| `phase-10…/CHECKLIST.md`, P10.31 box (line 55) | "**Exit-gate checklist complete** — this checklist complete with evidence" → "— **every item in this checklist except the handover box evidenced**" |
| `ledger/README.md`, rule 4 | Added parenthetical: "The handover box is the one CHECKLIST item the gate does not evidence — the handover subtask evidences its own box as its final act, after the gate (see P9.31/P10.31 and P9.32/P10.32)." Rule 4 as written ("complete its CHECKLIST.md with evidence per item, then hand over") carried the same unachievable shape for every phase, since every CHECKLIST contains a handover box |

### What was NOT changed (deliberately)

- **Dependencies untouched:** P9.32 was NOT added to P9.31's Dependencies and
  P10.32 was NOT added to P10.31's — the finding confirms that would create a
  genuine cycle in both cases. P9.31 Dependencies remain `P9.29, P9.30`;
  P10.31 Dependencies remain `P10.01–P10.30, P10.33` (P10.33 leg fixed in v4).
- **No subtask IDs renumbered; no subtask added or removed.** Steps added are
  steps (P9.32 step 6, P10.32 step 6), not subtasks; no acceptance box added.

### Other 9 phases — verified, no change needed

Every exit-gate / handover subtask in the other 9 phases was read in full
(P0.32, P1.31, P2.32, P3.32, P4.32, P5.32, P6.31, P6.32, P7.32, P7.33, P8.31,
P8.32) and confirms the reviewer's claim — none claims whole-checklist
completion:
P0.32/P1.31/P2.32 are exit-gate reviews recording a gate outcome; P3.32/P4.32/
P5.32 state only the entry condition "Phase N may start when the exit gate
(CHECKLIST.md) is met"; P6.31 defines the bundle-completeness check the gate
runs; P7.32 is a pre-check, not a verdict; P8.31 is an audit; P6.32/P7.33/
P8.32 verify by *reading* the handover note against CHECKLIST.md. Grep
corroborates: `CHECKLIST.md is complete` and `Complete CHECKLIST.md with
evidence per item` occur nowhere else in the ledger (excl. `_iterations/`).

### Evidence

- `grep -rn "CHECKLIST.md is complete" --exclude-dir=_iterations .` → 2 hits,
  both now carrying "except the handover box (P9.32/P10.32)".
- `grep -rn "Complete CHECKLIST.md with evidence per item" --exclude-dir=_iterations .`
  → 2 hits, both now scoped the same way.
- `grep -rn "this checklist complete with evidence" --exclude-dir=_iterations .`
  → 0 hits (both CHECKLIST boxes reworded).
- Dependency graph re-run over Dependencies AND Inputs (script §3): 0 cycles
  on Dependencies; union SCC groups exactly the 4 known genuinely-broken
  groups; 22 forward same-phase edges (unchanged); 0 dangling refs.

**Status: APPLIED.**

## 2. M-02 (it-04) — APPLIED

**Finding:** headline counts were occurrence counts (`count('- [ ]')`), which
count 2 prose mentions per phase-ledger header and 1 per CHECKLIST header in
Phases 3–10. True counts by line-start counting: 1,516 acceptance boxes,
360 checklist boxes, 1,876 total (not 1,538 / 368 / 1,906).

### What changed

| File | Change |
|---|---|
| `MASTER_LEDGER.md:7` (status line) | "1,538 acceptance checkboxes" → "**1,516 acceptance checkboxes and 360 checklist boxes (1,876 checkboxes total)**"; status `v4` → `v5` |
| `MASTER_LEDGER.md` (new line) | v5 patch line added at top: both iteration-04 findings applied; still NOT FINALIZED |
| `MASTER_LEDGER.md:33` (counts paragraph, rewritten) | Method corrected to **line-start counting** (a line whose stripped form starts with `- [ ]` is one box); true counts 1,516 / 360 / 1,876; corrected history (acceptance v1 1,506, v2 1,511, v3/v4/v5 1,516; checklist v2 359, v3/v4/v5 360; grand totals v2 1,870, v3/v4/v5 1,876); per-phase true counts table (see §3); the old v1–v4 figures 1,538 / 368 / 1,906 recorded only as the wrong occurrence-count figures, labelled as such; the "11 extra CHECKLIST boxes" claim corrected to **3** (the "Exit-gate review held" items in Phases 3/4/5) |
| `MASTER_LEDGER.md` §3 | "Until then it is v4 under review" → "**v5** under review" |
| `README.md` (new line) | v5 patch line added at top; still NOT FINALIZED |
| `README.md:68` (status-conventions bullet, rewritten) | "All 1,538 acceptance boxes in v4 are unchecked" → "All **1,516 acceptance boxes and 360 checklist boxes (1,876 total) in v5** are unchecked"; counting method defined as line-start counting (so future counts are reproducible); same corrected history and per-phase table as MASTER:33; old occurrence-count figures 1,538 / 368 / 1,906 recorded only as the wrong figures, labelled as such; "11 extra" corrected to 3 |

### History numbers — verified from the files, not copied

No v1/v2 snapshot survives on disk, so the history was derived from the v4
line-start count minus the two documented per-subtask deltas, and
cross-checked against the stated occurrence history:

- P8.33 carries exactly **5** boxes and P10.33 exactly **5** (counted from
  their subtask blocks); P8.28 keeps 4 boxes, P10.28 keeps 5 (counted).
- v1 acceptance = 1,516 − 5 (P8.33, added v2) − 5 (P10.33, added v3) = **1,506**.
  Cross-check: stated v1 occurrence figure 1,528 − 22 header mentions
  (2 per phase ledger, counted at the lines the finding lists) = 1,506. ✓
- v2 acceptance = 1,516 − 5 = **1,511**. Cross-check: stated v2 occurrence
  figure 1,533 − 22 = 1,511. ✓
- Checklist v2 = 360 − 1 (the P10.33 box, added v3) = **359**.
- Grand totals: v2 1,511 + 359 = **1,870**; v3/v4/v5 1,516 + 360 = **1,876**. ✓

### "11 extra CHECKLIST boxes" — corrected where it appears in the ledger

The claim does **not** appear anywhere in the ledger outside `_iterations/`
(grep `11 extra` over the ledger excl. `_iterations/` returned 0 hits before
patching). It appears only in the audit trail
(`_iterations/iteration-02/findings.md:100` and
`_iterations/iteration-02/patch-log.md:210`), which is a historical record
and was **not edited**. The corrected figure (3) is now stated in both
MASTER:33 and README:68, where the claim is mentioned only in the sentence
correcting it. Box-level re-check (script §3): the only boxes naming no
subtask of their phase are the 3 "Exit-gate review held" items in Phases
3/4/5; every one of the 357 subtasks is named in ≥1 box of its phase
CHECKLIST.

### Evidence (line-start counts, re-derived by `/tmp/verify-v5.py`)

| Phase | Acceptance (true) | Acceptance (old occurrence) | CHECKLIST (true) | CHECKLIST (old occurrence) |
|---|---|---|---|---|
| 0 | 130 | 132 | 33 | 33 |
| 1 | 133 | 135 | 32 | 32 |
| 2 | 132 | 134 | 33 | 33 |
| 3 | 119 | 121 | 32 | 33 |
| 4 | 127 | 129 | 33 | 34 |
| 5 | 128 | 130 | 33 | 34 |
| 6 | 137 | 139 | 33 | 34 |
| 7 | 148 | 150 | 33 | 34 |
| 8 | 136 | 138 | 33 | 34 |
| 9 | 160 | 162 | 32 | 33 |
| 10 | 166 | 168 | 33 | 34 |
| **Total** | **1,516** | **1,538** | **360** | **368** |

Grand total true **1,876** (not 1,906). The 22-difference is exactly the 2
header mentions per phase ledger (lines verified per phase: P0 [16, 23],
P1 [16, 24], P2 [16, 24], P3 [15, 23], P4 [15, 23], P5 [15, 22], P6 [15, 23],
P7 [15, 24], P8 [15, 23], P9 [17, 24], P10 [18, 26] — identical to the
finding's table). The 8-difference is exactly the 1 header mention per
CHECKLIST in Phases 3–10 (P3:9, P4:11, P5:13, P6:10, P7:9, P8:9, P9:5, P10:5).
Checked boxes: **0** in all phase ledgers and checklists (the single `- [x]`
in the tree is `README.md:65`, documentation of the convention).

**Status: APPLIED.**

## 3. Verification after patching (`/tmp/verify-v5.py`, 64 checks, ALL PASS)

- **Subtask counts:** 33/32/33/32/32/32/32/33/33/32/33 = **357**; ID sequences
  complete 01..33/32 per phase, no duplicates, no gaps.
- **Checkbox counts (line-start):** acceptance 1,516; checklist 360; grand
  total 1,876. Old occurrence method reproduced for the delta: 1,538 / 368 /
  1,906. **0 checked boxes.**
- **CHECKLIST mapping:** every subtask named in ≥1 box of its phase; only 3
  boxes name no subtask (Phases 3/4/5 "Exit-gate review held").
- **Dependency graph (Dependencies AND Inputs, ranges expanded, Tarjan SCC):**
  0 dangling refs; Dependencies-only graph acyclic; union graph exactly the
  4 known genuinely-broken SCC groups — {P8.21, P8.22, P8.23},
  {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26}; 22 forward
  same-phase Dependencies edges (unchanged, incl. P10.31→P10.33); 0
  cross-phase forward Dependencies edges.
- **Stale-claim sweeps (ledger excl. `_iterations/`):** no unscoped
  "CHECKLIST.md is complete" / "Complete CHECKLIST.md with evidence per item";
  no "this checklist complete with evidence"; no `1,533`, no `1,528`; the
  figures 1,538 / 1,906 / 368 occur only inside the labelled sentences
  recording them as the wrong v1–v4 occurrence-count figures (MASTER:34,
  README:73); "11 extra" occurs only inside the sentences correcting it to 3
  (MASTER:34, README:83); no stale v4 status in MASTER_LEDGER.md or README.md.
- **No FINALIZATION.md** exists anywhere in `ledger/`. Iteration-01/02/03/04
  findings and logs unedited (iteration-04 files still at their 08:52/08:53
  mtimes).

## 4. Patch tally

| Finding | Verdict |
|---|---|
| M-01 (it-04) — exit-gate whole-checklist claim | **APPLIED** |
| M-02 (it-04) — inflated headline checkbox counts | **APPLIED** |

**2 applied, 0 deferred.** Ledger status is now **v5 — NOT FINALIZED**; a fresh
independent review must return zero findings before finalization.
