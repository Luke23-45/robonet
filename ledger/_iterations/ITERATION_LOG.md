# Workcell CI Ledger — Iteration Log (summary)

Summary of the independent-review iterations. This file duplicates the
per-iteration logs on purpose but keeps it short: one line per iteration
plus the table. Detail lives in `iteration-NN/findings.md`
(findings + verdict), `iteration-log.md` (checks run), and `patch-log.md`
(what the patch changed, applied vs deferred). Nothing here is invented:
every line below comes from those files.

Ledger status after the latest patch: **v10 — NOT FINALIZED**. No
`FINALIZATION.md` exists; one is written only when a fresh independent
review returns zero findings.

## Summary table

| Iteration | Ledger version reviewed | Findings (Critical / High / Medium / Low) | Verdict | Patch version | What the patch fixed |
|---|---|---|---|---|---|
| 01 | v1 | 0 / 5 / 3 / 10 (18) | NOT READY | v2 | §7.2 node/edge vocabulary (P2.16/P2.17); P3.10 PLACEHOLDER + re-execution rule; Gate 5 ownership; Phase 8/9 benchmark cross-references; rusqlite 0.43.0 note; Phase 3 CHECKLIST individual boxes; forward-dependency sequencing + new P8.33; 10 Low fixes. |
| 02 | v2 | 0 / 1 / 0 / 4 (5) | NOT READY | v3 | P10.23↔P10.28 cycle via draft/final split (new P10.33); Beremiz note (closes it-01 L-02 residual); README rule 3 counts (closes it-01 M-03 residual); v1 status labels; Phase 8 header range. |
| 03 | v3 | 0 / 0 / 1 / 2 (3) | NOT READY | v4 | P10.31 Dependencies add P10.33; "handover is the last subtask" wording for Phases 8/10; P8.31 audit-pack risk line. |
| 04 | v4 | 0 / 0 / 2 / 0 (2) | NOT READY | v5 | P9.31/P10.31 exit-gate wording (handover-box scoping); true checkbox counts 1,516 / 360 / 1,876 by line-start counting. |
| 05 | v5 | 0 / 0 / 0 / 1 (1) | NOT READY | v6 | P9.32/P10.32 verification methods require the handover's own CHECKLIST box evidenced (step 6). |
| 06 | v6 | 0 / 0 / 0 / 1 (1) | NOT READY | v7 | Stale "v5" version labels corrected to the current version v7; history ranges extended to v7; counts unchanged. |
| 07 | v7 | 0 / 0 / 2 / 1 (3) | NOT READY | v8 | New subtask P4.33 verifies the P3.10 re-execution and clears the Gate 2 PLACEHOLDER status (M-01); free-text phase dependencies replaced with owning subtask IDs (M-02); this ITERATION_LOG.md created (L-01). |
| 08 | v8 | 0 / 0 / 1 / 2 (3) | NOT READY | v9 | P9.01's P3.20 corrected to P2.19/P2.20; P9.02/P3.20/P3.31/P7.07/P9.09/P9.15/P10.06/P10.18/P10.25/P10.27 re-pointed to owning subtask IDs; P5.12/P5.13 added to P7.12–P7.18; P4.33 verification method now requires the every-edge check (L-01); MASTER §3 / README rule 4 parenthetical extended to Phase 4 / P4.33 (L-02). |
| 09 | v9 | 0 / 0 / 0 / 3 (3) | NOT READY | v10 | P9.30 Inputs re-pointed to owning subtask IDs — P9.15 (corpus run #1), P9.13 (relevance-set procedure), P9.20–P9.23 (mutant records) (L-01); P10.17 Inputs re-pointed to P0.20, the licence record holding the UNDECIDED ruling in `17_licence.md` (L-02); this ITERATION_LOG.md brought current with the iteration-08 and iteration-09 rows, status v10, and count-history rows for v9 and v10 (L-03). |

## Notes per iteration

- **01:** Patch log claims all 18 applied, none deferred. The iteration-02
  review re-verified them as **16 FIXED, 2 PARTIALLY FIXED** (M-03: README
  rule 3 still stated the v1 forward-dependency counts; L-02: the stale
  Beremiz "not independently verified" claim survived in two places). Both
  residuals were closed by the v3 patch (iteration-02 findings L-02 and
  L-01 respectively). No finding was NOT FIXED.
- **02:** All 5 findings applied, 0 deferred; the two iteration-01
  residuals above were closed in the same patch. Subtasks 356 → 357
  (new P10.33).
- **03:** All 3 findings applied, 0 deferred. No new subtask created.
- **04:** Both findings applied, 0 deferred. No subtask added or removed;
  no checkbox added, removed, or ticked (counts restated, not changed).
- **05:** The single finding applied, 0 deferred. Zero count cost.
- **06:** The single finding applied, 0 deferred. Counts unchanged.
- **07:** All 3 findings applied, 0 deferred. Subtasks 357 → 358 (new
  P4.33, +4 acceptance boxes); checklist boxes 360 → 361 (+1 P4.33 box);
  grand total 1,876 → 1,881; forward same-phase dependencies 22 → 23
  (new P4.32→P4.33).
- **08:** All 3 findings applied, 0 deferred. No new subtask created;
  no checkbox added, removed, or ticked (counts unchanged: 358 subtasks,
  1,520 acceptance / 361 checklist / 1,881 total); forward same-phase
  dependencies 23 → 24 (new P7.07→P7.27, from the P7.07 Dependencies
  re-pointing via P7.01/P7.27).
- **09:** All 3 findings applied, 0 deferred. No new subtask created;
  no checkbox added, removed, or ticked (counts unchanged: 358 subtasks,
  1,520 acceptance / 361 checklist / 1,881 total); no dependency-graph
  change (both fixes touch Inputs lines only).

## Count history (true counts, line-start counting)

| Version | Subtasks | Acceptance boxes | Checklist boxes | Total |
|---|---|---|---|---|
| v1 | 355 | 1,506 | — | — |
| v2 | 356 | 1,511 | 359 | 1,870 |
| v3–v7 | 357 | 1,516 | 360 | 1,876 |
| v8 | 358 | 1,520 | 361 | 1,881 |
| v9 | 358 | 1,520 | 361 | 1,881 |
| v10 | 358 | 1,520 | 361 | 1,881 |
