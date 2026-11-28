# Workcell CI Ledger v10 — Patch Log, Iteration 09

**Patcher:** the v10 patcher (did not review v9). **Date:** 28 November 2026.
**Source:** `_iterations/iteration-09/findings.md` + `iteration-log.md`, read in full.
**Result:** all 3 findings applied (L-01, L-02, L-03). Nothing deferred.
**Ledger version after this patch: v10 — NOT FINALIZED.** No `FINALIZATION.md` was
written; a fresh independent review must return zero findings before finalization.
**No subtask ID was renumbered. No subtask was added or removed. No checkbox was
added, removed, or ticked.** Counts are unchanged: **358 subtasks, 1,520 acceptance
boxes, 361 checklist boxes, 1,881 total, 0 checked** (verified below).
No dependency-graph change: both ledger fixes touch Inputs lines only, and the
Dependencies lines of P9.30 (P9.29) and P10.17 (P10.16) are unchanged.

## Files changed

- `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md` (P9.30 Inputs)
- `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md` (P10.17 Inputs)
- `ledger/_iterations/ITERATION_LOG.md` (status v10, iteration-08 + iteration-09 rows, notes 08/09, count-history rows v9 + v10)
- `ledger/MASTER_LEDGER.md` (status v10, v10 patch line, §3 "it is v10")
- `ledger/README.md` (v10 patch line, "in v10 are unchecked")
- `ledger/_iterations/iteration-09/patch-log.md` (this file)

The iteration-09 `findings.md` and `iteration-log.md` were NOT edited.

---

## L-01 (it-09) — P9.30 Inputs name "the corpus; the relevance sets; the mutant records" with no owning subtask ID — APPLIED

### Owner verification (each read in full, not taken from the finding)

- **P9.15** ("Create corpus run #1: additional CNC revision pairs extending the
  P8.21 corpus v1"): deliverable is corpus run #1 (additional revision pairs
  extending P8.21 corpus v1 + updated version record). This IS the corpus the
  reviewer inspects. P9.29's own Inputs name P9.15 for exactly that.
- **P9.13** ("Define the ground-truth establishment procedure (independent
  relevance sets)"): deliverable is `ground-truth-procedure.md` + the
  relevance-set record schema; its verification method builds one relevance set
  and audits it. The relevance sets the reviewer inspects are the ones built
  during the P9.29 run under this procedure — procedure owner, as the finding
  directs.
- **P9.20–P9.23** (mutant records — no single owner, range used, no single ID
  invented): P9.20 measures false omissions and dependency-resolution coverage;
  P9.21 defines/runs the repeatability protocol; P9.22 accounts for analysis
  overhead vs execution savings; P9.23 measures mutation detection across
  change classes. The mutant records are produced across all four, all inside
  P9.29's Dependencies ranges (P9.11–P9.15, P9.20–P9.23).

**Change** — `phase-09-advanced-intelligence-mutation/ledger_phase_9.md:703`
(Inputs):
- Old: `P9.29 report; the corpus; the relevance sets; the mutant records.`
- New: `P9.29 report; P9.15 (the corpus run #1, extending P8.21); P9.13 (relevance-set procedure — the sets built during the P9.29 run); P9.20–P9.23 (mutant records).`

The wording follows the finding's suggested fix verbatim. The Dependencies line
(`:718`, P9.29 only) is unchanged: the fix is Inputs-only per the finding, and
P9.29's Dependencies already carry the P9.11–P9.15 and P9.20–P9.23 ranges.

**Evidence:** grep `the corpus; the relevance sets; the mutant records` over the
ledger (excl. `_iterations/`): 0 hits. New line verified at
`ledger_phase_9.md:703` (grep `P9.15 (the corpus`: 1 hit).

---

## L-02 (it-09) — P10.17 Inputs name "the licence record (if any)" with no owning subtask ID — APPLIED

### Owner verification (read in full, not taken from the finding)

- **P0.20** ("Record the licence as UNDECIDED (OQ-04) and bar any open-source
  claim", `phase-00-product-freeze/ledger_phase_0.md:441`): deliverable is
  `17_licence.md` — the conflict, the UNDECIDED ruling, the circularity note,
  and the dependency-licence facts. That is the licence record the audit
  consumes: P10.17's objective is to "enforce the licence-decision gate" and
  record the circularity, both of which are P0.20's contents. The licence is
  UNDECIDED — no licence is presented as existing. The "(if any)" hedge is
  replaced, not dropped: the new line states the UNDECIDED ruling record exists
  and that a later licence decision, if recorded, would supersede it.

**Change** — `phase-10-pilot-verification-release-hardening/ledger_phase_10.md:404`
(Inputs):
- Old: `P10.16 dependency inventory (licenses per dependency); the licence record (if any).`
- New: `P10.16 dependency inventory (licenses per dependency); P0.20 (the licence record — the UNDECIDED ruling in `17_licence.md`; if a licence decision is later recorded, that record).`

The wording follows the finding's suggested fix. The Dependencies line (`:419`,
P10.16 only) is unchanged: the fix is Inputs-only per the finding.

**Evidence:** grep `the licence record (if any)` over the ledger (excl.
`_iterations/`): 0 hits. New line verified at `ledger_phase_10.md:404` (grep
`P0.20 (the licence record`: 1 hit).

---

## L-03 (it-09) — `_iterations/ITERATION_LOG.md` is one iteration stale — APPLIED

The log said "latest patch: **v8**", its summary table ended at iteration 07,
and its count-history table ended at v8. Both missing rows are now added,
sourced only from the actual per-iteration files (nothing invented):

- **Iteration-08 row** — from `_iterations/iteration-08/findings.md`
  (reviewed v8; counts 0/0/1/2, total 3; verdict NOT READY) and
  `_iterations/iteration-08/patch-log.md` (patched to v9): "P9.01's P3.20
  corrected to P2.19/P2.20; P9.02/P3.20/P3.31/P7.07/P9.09/P9.15/P10.06/P10.18/
  P10.25/P10.27 re-pointed to owning subtask IDs; P5.12/P5.13 added to
  P7.12–P7.18; P4.33 verification method now requires the every-edge check
  (L-01); MASTER §3 / README rule 4 parenthetical extended to Phase 4 / P4.33
  (L-02)."
- **Iteration-09 row** — from `_iterations/iteration-09/findings.md`
  (reviewed v9; counts 0/0/0/3, total 3; verdict NOT READY) and this patch
  (patched to v10): "P9.30 Inputs re-pointed to owning subtask IDs — P9.15
  (corpus run #1), P9.13 (relevance-set procedure), P9.20–P9.23 (mutant
  records) (L-01); P10.17 Inputs re-pointed to P0.20, the licence record
  holding the UNDECIDED ruling in `17_licence.md` (L-02); this
  ITERATION_LOG.md brought current with the iteration-08 and iteration-09
  rows, status v10, and count-history rows for v9 and v10 (L-03)."
- **Status line** updated to **v10 — NOT FINALIZED**.
- **Count-history table:** v9 row (358 / 1,520 / 361 / 1,881) and v10 row
  (358 / 1,520 / 361 / 1,881) added — counts unchanged across v8→v9→v10, as
  the iteration-09 findings confirm.
- **Notes per iteration:** entries for 08 and 09 added in the existing style
  (08: all 3 applied, 0 deferred; no new subtask, no checkbox change; forward
  same-phase dependencies 23 → 24, new P7.07→P7.27. 09: all 3 applied,
  0 deferred; no new subtask, no checkbox change; no dependency-graph change).

The iteration-08 files were NOT backdated or edited. The iteration-09 files
were NOT edited by this patch (only this patch-log was written).

**Evidence:** summary table now carries rows 01–09 (grep `^\| 0[1-9] \|`: 9
rows); status line reads v10; count-history table carries v1, v2, v3–v7, v8,
v9, v10 rows, all matching the re-count below.

---

## Status updates (MASTER / README)

- `MASTER_LEDGER.md`: status line v9 → **v10**; v10 patch line added above the
  v9 line; §3 "Until then it is v9 under review" → "v10". The § counts history
  (MASTER:38) is deliberately untouched: v8 is the version the counts last
  changed at (P4.33), and v9/v10 add no subtask and no box — no new history
  row is owed by the counts, same reasoning as iteration-09's findings.
- `README.md`: v10 patch line added above the v9 line; "All 1,520 acceptance
  boxes and 361 checklist boxes (1,881 total) in v9" → "in v10". Rule 3's "v9"
  tag is deliberately untouched: it records the version the rule text was last
  set at, and v10 changes no forward-dependency count. The README history
  ranges (v8 latest) are untouched for the same reason as MASTER § counts.

---

## Verification (fresh script, `/tmp/verify-v10-it09.py`; counts re-derived, not copied)

- **Subtask counts** (`## P<N>.<nn>` headings): **358 total** —
  per phase **33/32/33/32/33/32/32/33/33/32/33** (Phase 3: 32, last P3.32;
  Phase 4: 33, last P4.33; every phase sequence complete 1..N, 0 duplicates,
  0 gaps; 358 titles, 358 unique).
  - Discrepancy found, NOT patched (out of scope — none of the 3 it-09
    findings covers it, and this patch changes no count): MASTER:13 and
    `_iterations/iteration-09/iteration-log.md:37` both state the per-phase
    split as 33/32/33/**33/32**/32/32/33/33/32/33, transposing Phases 3 and 4.
    The files say Phase 3 = 32 / Phase 4 = 33 (verified by direct heading
    count and last-heading check per phase). The total 358 is unaffected
    either way. The transposition traces to the it-07 patch log, which wrote
    the v8 split with Phases 3/4 swapped when adding P4.33; the it-08
    patch log states the correct split (33/32/33/32/33/32/32/33/33/32/33).
    Flagged here for the next independent review round; MASTER:13 was left
    untouched because this patch's brief covers MASTER status only.
- **Acceptance boxes, line-start counting:** **1,520 total** — per phase
  130/133/132/119/131/128/137/148/136/160/166.
- **CHECKLIST boxes, line-start counting:** **361 total** — per phase
  33/32/33/32/34/33/33/33/33/32/33. **Grand total 1,881.**
- **Checked boxes (line-start `- [x]`): 0** in all phase ledgers and CHECKLISTs.
- **Dependency graph** (ranges expanded, slash notation read as both IDs,
  None-form Dependencies = empty): Dependencies-only **0 cycles, 0 dangling
  refs, 0 self-loops, 0 cross-phase forward edges, 24 forward same-phase
  edges** (unchanged from v9); union (Dependencies + Inputs) exactly the
  **4 known SCCs** — {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26},
  {P8.21, P8.22, P8.23} — the same groups iterations 03–09 ruled genuinely
  broken. No new SCC, no new forward edge: both fixes are Inputs-only and
  name only earlier subtasks (P9.15/P9.13/P9.20–P9.23 < P9.30; P0.20 < P10.17).
  - Note: my first graph run had a script bug (None-form Dependencies lines
    whose parenthetical names a range, e.g. P3.17 "None (may run in parallel
    with P3.01–P3.16)", were expanded as edges); it was caught by the
    impossible SCC output, fixed (None-form = empty), and re-run — the figures
    above are from the corrected run.
- **Free-text sweep (all 716 Dependencies + Inputs lines):** 24 lines contain
  no P-ID at all; each was read and falls in a class iteration-09's
  observation 1 already ruled justified — section/context refs (P0.01, P3.01,
  P5.01, P6.01 Inputs), None first-subtask/parallel Dependencies (P0.01,
  P3.01, P3.29, P4.01, P4.08, P5.01, P6.01, P8.23), RESEARCH.md refs (P3.17,
  P3.29, P4.08, P4.18, P7.28, P8.04), named-paper refs (P9.01 taxonomy,
  P9.10 ISSRE 2023 paper + its None external-input Dependencies), and the
  Gate 0 external input whose Dependencies line carries P7.27 (P7.01).
  **Zero remaining lines name a subtask-produced record without an owning
  subtask ID.** The two patched lines (P9.30, P10.17) no longer appear in the
  no-ID set.
- **Stale-claim sweeps (excl. `_iterations/`):** `Status: v9`, `it is v9`,
  `357 subtasks`, `356 subtasks` — 0 hits each. Old L-01/L-02 strings — 0 hits
  each (above).
- **ITERATION_LOG.md completeness:** rows 01–09 present; latest patch v10;
  count-history v1/v2/v3–v7/v8/v9/v10 all 358 / 1,520 / 361 / 1,881 where
  stated (v1 acceptance 1,506, pre-checklist — as recorded).
- **No `FINALIZATION.md`** exists anywhere in `ledger/` (`find -iname
  "*finalization*"` — no results).
- **Iteration-09 files unedited:** `findings.md` / `iteration-log.md` mtimes
  predate this patch; only this `patch-log.md` was written in `iteration-09/`.

## Applied vs deferred

| Finding | Status |
|---|---|
| L-01 (it-09) — P9.30 Inputs | **APPLIED** (P9.15 / P9.13 / P9.20–P9.23) |
| L-02 (it-09) — P10.17 Inputs | **APPLIED** (P0.20, licence UNDECIDED) |
| L-03 (it-09) — stale ITERATION_LOG.md | **APPLIED** (it-08 + it-09 rows, status v10, count-history v9 + v10) |
| Deferred | **None** |
