# Workcell CI Implementation Ledger — README

> **v2 patch (28 Nov 2026): all 18 iteration-01 findings applied — see `_iterations/iteration-01/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v3 patch (28 Nov 2026): all 5 iteration-02 findings applied — see `_iterations/iteration-02/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v4 patch (28 Nov 2026): all 3 iteration-03 findings applied — see `_iterations/iteration-03/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v5 patch (28 Nov 2026): both iteration-04 findings applied (M-01 it-04 exit-gate rewording; M-02 it-04 true checkbox counts) — see `_iterations/iteration-04/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v6 patch (28 Nov 2026): the one iteration-05 finding applied (L-01 it-05 — P9.32 and P10.32 verification methods now require the handover's own CHECKLIST box evidenced with the handover record as its final act, step 6) — see `_iterations/iteration-05/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v7 patch (28 Nov 2026): the one iteration-06 finding applied (L-01 it-06 — stale "v5" version labels in MASTER §3, the README status, and the corrected-history ranges corrected to the current version v7; history ranges extended to v7, counts unchanged) — see `_iterations/iteration-06/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v8 patch (28 Nov 2026): all 3 iteration-07 findings applied (M-01 it-07 — new subtask P4.33 verifies the P3.10 re-execution and clears the Gate 2 PLACEHOLDER status; M-02 it-07 — free-text phase dependencies replaced with owning subtask IDs; L-01 it-07 — `_iterations/ITERATION_LOG.md` created) — see `_iterations/iteration-07/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v10 patch (28 Nov 2026): all 3 iteration-09 findings applied (L-01 it-09 — P9.30 Inputs re-pointed to owning subtask IDs: P9.15 for the corpus run #1, P9.13 for the relevance-set procedure, P9.20–P9.23 for the mutant records; L-02 it-09 — P10.17 Inputs re-pointed to P0.20, the licence record holding the UNDECIDED ruling in `17_licence.md`; L-03 it-09 — `_iterations/ITERATION_LOG.md` brought current with the iteration-08 and iteration-09 rows, status v10, and count-history rows for v9 and v10) — see `_iterations/iteration-09/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v9 patch (28 Nov 2026): all 3 iteration-08 findings applied (M-01 it-08 — free-text Dependencies/Inputs re-pointing finished: P9.01's P3.20 corrected to P2.19/P2.20, P9.02/P3.20/P3.31/P7.07/P9.09/P9.15/P10.06/P10.18/P10.25/P10.27 re-pointed to owning subtask IDs, P5.12/P5.13 added to P7.12–P7.18; L-01 it-08 — P4.33 verification method now requires the every-edge check; L-02 it-08 — MASTER §3 / README rule 4 parenthetical extended to Phase 4 / P4.33) — see `_iterations/iteration-08/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**

## What this is

The implementation ledger for **Workcell CI** — change-aware regression testing
and evidence orchestration for PLC-controlled industrial systems (Neryva).
It turns the foundations documents and the finalized working context into an
end-to-end, checkable work plan: 11 phases, **358 subtasks**, each with
testable acceptance criteria, so the product can be implemented without
missing anything and without guessing.

- **Start here:** `MASTER_LEDGER.md` — the master tracker: phase map,
  entry/exit gates, dependencies, definition of done, cross-phase risks,
  open-decision register, go/no-go gate status.
- **Then:** the phase directory for the phase you are about to start.
  Each phase directory is self-contained for its implementing agent.

## Sources

- `docs/foundations/main.md` — final research decision, cut-off 18 Nov 2026.
- `docs/foundations/system_design.md` — system design §§1–20. Foundations
  win on any conflict.
- `docs/context/` v5 FINALIZED 28 Nov 2026 — working context. Honest limit:
  v5 had NO fresh independent review; load-bearing claims were re-verified
  against primary sources during the ledger build, and UNVERIFIED /
  ASSUMPTION items are research tasks in the ledger, not facts.
- Ledger cut-off: 28 November 2026.

## Layout

```text
ledger/
  README.md                 — this file
  MASTER_LEDGER.md          — master tracker and status dashboard
  phase-00-product-freeze/          Phase 0 — product freeze + go/no-go
  phase-01-rust-foundation/         Phase 1 — Rust foundation + repo
  phase-02-project-ingestion/       Phase 2 — project ingestion / PLC frontends
  phase-03-change-impact/           Phase 3 — change-impact + dependency graph
  phase-04-contracts-test-specification/  Phase 4 — contracts + test spec
  phase-05-execution-backends/      Phase 5 — execution backends
  phase-06-evidence-pipeline/       Phase 6 — evidence pipeline
  phase-07-cnc-machine-tending/     Phase 7 — CNC machine tending (L1 + narrow L2)
  phase-08-multiple-backends-level-3/  Phase 8 — multiple backends + Level 3
  phase-09-advanced-intelligence-mutation/  Phase 9 — advanced intelligence + mutation
  phase-10-pilot-verification-release-hardening/  Phase 10 — pilot verification + release
  _iterations/              — review-iteration audit trail (see below)
```

Each phase directory contains:

| File | Purpose |
|---|---|
| `ledger_phase_<N>.md` | THE subtask ledger: step-by-step subtasks, each with ID, objective, trace (§), inputs, steps, deliverable, testable acceptance criteria, owner role, dependencies, verification method, risks. Checkboxes `- [ ]`. |
| `PLAN.md` | Detailed implementation plan: scope/non-goals, decisions, components, data contracts, interfaces, sequencing, roles, risks, what must NOT be built yet. |
| `CONTEXT.md` | Phase context for an implementing agent: background, sections to re-read, terminology, constraints, prior-phase outputs consumed, open questions. |
| `RESEARCH.md` | Online-researched latest approaches for this phase, checked 28 November 2026 against primary sources, with version/status + source URL + date checked. Unverified items are labelled UNVERIFIED or recorded as open verification tasks. |
| `CHECKLIST.md` | Exit-gate checklist, each item with the evidence required. |

## Status conventions

- `- [ ]` = not started / not done. `- [x]` = done **only** when the
  acceptance criteria are evidenced in the deliverable the subtask names.
  Verbal agreement is not evidence. Never tick a box without evidence.
  All 1,520 acceptance boxes and 361 checklist boxes (1,881 total) in v10
  are unchecked. Counts are by **line-start counting** — a line whose
  stripped form starts with `- [ ]` is one box; prose mentions of the
  literal in phase headers are not boxes (the v1–v4 occurrence-count figures
  1,538 / 368 / 1,906 counted 2 header mentions per phase ledger and 1 per
  CHECKLIST header in Phases 3–10, and are wrong as counts; recorded here
  only so the correction is traceable). History (true counts): acceptance
  boxes v1 1,506, v2 1,511 (+5 for new subtask P8.33), v3–v7 1,516 (+5 for
  new subtask P10.33; the P8.28 draft keeps its 4 boxes and the P10.28 draft
  keeps its 5), v8 1,520 (+4 for new subtask P4.33); checklist boxes v2 359,
  v3–v7 360 (+1 for the P10.33 box), v8 361 (+1 for the P4.33 box);
  grand totals v2 1,870, v3–v7 1,876, v8 1,881. Per-phase true counts (acceptance /
  checklist): 0: 130/33; 1: 133/32; 2: 132/33; 3: 119/32; 4: 131/34;
  5: 128/33; 6: 137/33; 7: 148/33; 8: 136/33; 9: 160/32; 10: 166/33. The
  only CHECKLIST boxes naming no subtask are the 3 "Exit-gate review held"
  items in Phases 3/4/5 (iteration-02's "11 extra boxes" was computed from
  the inflated occurrence count — the corrected figure is 3).
- Subtask IDs are stable: `P<N>.<nn>` (e.g. `P4.32`). New subtasks added
  in review continue the sequence; never renumber existing IDs, because
  other phases cross-reference them.
- Severity in iteration findings: **Critical** = would make a release
  decision unsafe; **High** = a claim a subtask would act on, or a missing
  proof for a gate; **Medium** = stale detail a re-verify rule would catch;
  **Low** = precision polish or an already-flagged open verification.

## How to update the ledger

1. Work one phase at a time, in phase order (0 → 10). Do not start a
   phase whose entry gate (see `MASTER_LEDGER.md`) is not met.
2. Before starting a phase, re-read its `CONTEXT.md`, `PLAN.md`, and
   `RESEARCH.md`, then re-verify the RESEARCH.md versions against the
   primary sources — versions move; the ledger's cut-off is 28 Nov 2026.
   If a version moved, update RESEARCH.md and record the change; do not
   silently pin a different version.
3. Complete subtasks in ID order unless a subtask's Dependencies say
   otherwise. Tick the checkbox only with evidence attached. v9 (M-01 it-08; M-01 it-07; v4 M-03; H-01 it-02; M-01 it-03):
   24 forward dependencies are recorded with per-subtask sequencing notes
   (no mutual-dependency pairs remain; the v8 count was 23 — the M-01 it-08 fix
   adds P7.07→P7.27; the v7 count was 22 — the M-01 it-07 fix
   adds P4.32→P4.33; the v3 count was 21 — the M-01 fix adds P10.31→P10.33; the v2 count was 18 — the H-01 split adds
   P10.23→P10.28, P10.29→P10.33, P10.32→P10.33); the Dependencies line
   governs, not the ID number.
4. When a phase's exit gate is met, complete its `CHECKLIST.md` with
   evidence per item, then hand over to the next phase using the handover
   subtask (last in execution in each phase; in Phases 4, 8, and 10 a
   subtask numbered after the handover — P4.33 in Phase 4, the final-assembly
   subtasks P8.33/P10.33 in Phases 8 and 10 — executes before it). The handover box is the one CHECKLIST item the gate
   does not evidence — the handover subtask evidences its own box as its
   final act, after the gate (see P9.31/P10.31 and P9.32/P10.32).
5. If you find a gap, an error, or a contradiction: do NOT silently fix
   the foundations' intent — fix the subtask, and record the finding in a
   new `_iterations/iteration-NN/findings.md` (see below). If a foundation
   document itself is wrong, record it; foundations are edited only by
   their owners.
6. Open decisions (OQ-01–OQ-35, context file 14) remain OPEN. A
   recommended default used for spike work must never be written up as
   decided, approved, or committed. When a decision is made, file an ADR
   and update the ledger.

## Traceability rules

- Every subtask traces to a real section (`main.md §`, `system_design §`,
  or a context file + section). If a trace does not resolve to a real
  heading, the subtask is wrong, not the trace format.
- If a subtask contradicts a foundation document, fix the subtask. The
  foundations win on any conflict.
- No duplicated subtasks across phases: cross-reference the owning
  subtask ID instead.
- Result values are exactly `PASS`, `FAIL`, `INCONCLUSIVE`,
  `UNSUPPORTED`, `ERROR`, `CANCELLED`, with executed/available/omitted
  counts. A partial run must never become an unqualified PASS.

## Safety boundary — read this before any phase

- Workcell CI is regression-testing infrastructure, **not** a
  functional-safety verification platform. Passing tests does not
  establish ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849 compliance.
- No production control path. No writes to physical devices in the
  0.1 line. Hardware-in-the-loop is a separately qualified integration
  (Phase 8 / Phase 10), never assumed safe because communication works.
- Never write text that implies otherwise. The product is not certified,
  not a safety case, and not permission for live machine control.

## Iterations (audit trail)

The ledger v1 was built in one pass (four builders in parallel, then
coordinator assembly) and is reviewed in iterations
(`_iterations/iteration-01/` …), each with a `findings.md` recording
missing subtasks, issues, suggestions, stale research, severity, the
exact file + subtask ID each item patches, and an applied-vs-deferred
log. `_iterations/ITERATION_LOG.md` summarises them. `FINALIZATION.md`
is written only when a fresh independent review returns zero findings.
