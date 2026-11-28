# Workcell CI Master Ledger

> **Status: v10 — NOT FINALIZED. Under independent review.**
> **v2 patch (28 Nov 2026): all 18 iteration-01 findings applied — see `_iterations/iteration-01/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v3 patch (28 Nov 2026): all 5 iteration-02 findings applied — see `_iterations/iteration-02/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v4 patch (28 Nov 2026): all 3 iteration-03 findings applied — see `_iterations/iteration-03/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v5 patch (28 Nov 2026): both iteration-04 findings applied (M-01 it-04 exit-gate rewording; M-02 it-04 true checkbox counts) — see `_iterations/iteration-04/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v6 patch (28 Nov 2026): the one iteration-05 finding applied (L-01 it-05 — P9.32 and P10.32 verification methods now require the handover's own CHECKLIST box evidenced with the handover record as its final act, step 6) — see `_iterations/iteration-05/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v7 patch (28 Nov 2026): the one iteration-06 finding applied (L-01 it-06 — stale "v5" version labels in MASTER §3, the README status, and the corrected-history ranges corrected to the current version v7; history ranges extended to v7, counts unchanged) — see `_iterations/iteration-06/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v8 patch (28 Nov 2026): all 3 iteration-07 findings applied (M-01 it-07 — new subtask P4.33 verifies the P3.10 re-execution and clears the Gate 2 PLACEHOLDER status; M-02 it-07 — free-text phase dependencies replaced with owning subtask IDs; L-01 it-07 — `_iterations/ITERATION_LOG.md` created) — see `_iterations/iteration-07/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v10 patch (28 Nov 2026): all 3 iteration-09 findings applied (L-01 it-09 — P9.30 Inputs re-pointed to owning subtask IDs: P9.15 for the corpus run #1, P9.13 for the relevance-set procedure, P9.20–P9.23 for the mutant records; L-02 it-09 — P10.17 Inputs re-pointed to P0.20, the licence record holding the UNDECIDED ruling in `17_licence.md`; L-03 it-09 — `_iterations/ITERATION_LOG.md` brought current with the iteration-08 and iteration-09 rows, status v10, and count-history rows for v9 and v10) — see `_iterations/iteration-09/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> **v9 patch (28 Nov 2026): all 3 iteration-08 findings applied (M-01 it-08 — free-text Dependencies/Inputs re-pointing finished: P9.01's P3.20 corrected to P2.19/P2.20, P9.02/P3.20/P3.31/P7.07/P9.09/P9.15/P10.06/P10.18/P10.25/P10.27 re-pointed to owning subtask IDs, P5.12/P5.13 added to P7.12–P7.18; L-01 it-08 — P4.33 verification method now requires the every-edge check; L-02 it-08 — MASTER §3 / README rule 4 parenthetical extended to Phase 4 / P4.33) — see `_iterations/iteration-08/patch-log.md`. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.**
> 11 phases, **358 subtasks** (verified by re-count: 33/32/33/32/33/32/32/33/33/32/33), 1,520 acceptance checkboxes and 361 checklist boxes (1,881 checkboxes total), all unchecked. No implementation work is done. Nothing is committed or pushed.
> "Finalized" will describe the *plan* only when a fresh independent review returns zero findings — see `FINALIZATION.md` (written only then, never before).

- Foundations: `docs/foundations/main.md` (518 lines, cut-off 18 Nov 2026) and `docs/foundations/system_design.md` (2,110 lines, §§1–20). Foundations win on any conflict.
- Working context: `docs/context/` v5 FINALIZED 28 Nov 2026 (README + files 01–15, 2,689 lines) — **with the honest limit that v5 itself had NO fresh independent review** (iteration-05 was cancelled). Load-bearing claims in the context were re-verified against primary sources during the ledger build; items labelled UNVERIFIED / ASSUMPTION / PARTIALLY VERIFIED in the context are research tasks in this ledger, not facts.
- Ledger cut-off: 28 November 2026. Research in each phase's `RESEARCH.md` was checked against primary sources on that date; re-verify versions at implementation time.
- Old ledger: the 19 Nov partial ledger (344 subtasks, built from `main.md` alone) was trashed 28 Nov 2026 on Krishna's order (trash_id `20261128-075305-35ca3114570444358b1faa91d8465cda`, recoverable until 28 Dec 2026). Nothing was copied from it unchecked; no RESEARCH note was salvaged from it in this build.
- How to use this file: pick the next phase whose entry gate is met, open its directory, work its `ledger_phase_<N>.md` in order. Tick a subtask only with evidence (see `README.md`).

## 1. Phase map

| Phase | Goal | Release | Subtasks |
|---|---|---|---|
| 0 — Product freeze | Freeze scope, vocabulary, contracts, threat model, ADR-001..012 (proposed); give every go/no-go evidence item an owner, venue, and date | Pre-v0.1.0 | P0.01–P0.33 (33) |
| 1 — Rust foundation | Cargo workspace, module→crate mapping, domain/project/normalise + contract crates, adapter-protocol spike + spec, SQLite, CI | v0.1.0 base | P1.01–P1.32 (32) |
| 2 — Project ingestion | PLCopen XML import, parser evaluation (RuSTy/MatIEC/blark/ironplc, iec-checker, PLCverif), fingerprinting, normalised model + provenance, Gate 1 deliverable (comparable snapshots) | v0.1.0 | P2.01–P2.33 (33) |
| 3 — Change-impact | Dependency graph, structured diff, conservative impact analysis, selection algorithm + fallback, metrics R_T/D_M/P_S/R_S | v0.1.0 | P3.01–P3.32 (32) |
| 4 — Contracts + test spec | Robot–PLC contracts, handshake invariants, machine-readable test specification, result semantics | v0.1.0 | P4.01–P4.33 (33) |
| 5 — Execution backends | Reference runtime (Beremiz), vendor virtual controllers (PLCSIM Advanced, CODESYS Test Manager, TwinCAT), Gate 0 spikes A/B/C, no own PLC interpreter | v0.1.0 | P5.01–P5.32 (32) |
| 6 — Evidence pipeline | Evidence manifest + bundle, trace schema, three comparisons, SQLite/filesystem storage, CI integration (JUnit XML) | v0.1.0 | P6.01–P6.32 (32) |
| 7 — CNC machine tending | Reference cell, protocol, 10-scenario suite, mutation tests, Level 1 + narrow Level 2 | v0.1.0 | P7.01–P7.33 (33) |
| 8 — Multiple backends + Level 3 | Second backend, Level 3 integrated validation via existing simulation, cross-backend comparison; **executes the Gate 5 evaluation programme and assembles the 0.1 RC** (Gate 5 owner) | v0.1.0 | P8.01–P8.33 (33) |
| 9 — Advanced intelligence + mutation | Mutation harness + score, search-based selection as comparison only, benchmark corpus, A–E comparison groups; extends the Gate 5 evidence (benchmark report + independent review) on the Phase 8 corpus/harness | v0.1.0 | P9.01–P9.32 (32) |
| 10 — Pilot verification + release hardening | Gate 4 re-verification, **Gate 5 re-verification + go/no-go verdict** (Phase 8 executed the evaluation; Phase 10 re-verifies and verdicts), security/OT audit, safety-boundary statement, v0.1.0-rc.N | **v0.1.0-rc** | P10.01–P10.33 (33) |
| **Total** | | | **358** |

Subtask counts are by `## P<N>.<nn>` headings in each `ledger_phase_<N>.md`, re-counted by the coordinator with grep. Checkbox counts are by **line-start counting**: a line whose stripped form starts with `- [ ]` is one box; prose mentions of the literal inside a phase header are not boxes. (The v1–v4 figures 1,538 acceptance / 368 checklist / 1,906 total were occurrence counts — they counted 2 header mentions per phase ledger and 1 per CHECKLIST header in Phases 3–10 — and are wrong as counts; they are recorded here only so the correction is traceable.) True counts: **1,520 acceptance boxes** in the phase ledgers and **361 checklist boxes**, **1,881 total**; all are unchecked, 0 checked. Corrected history: acceptance boxes v1 1,506, v2 1,511 (adds 5 for new subtask P8.33), v3/v4/v5/v6/v7 1,516 (adds 5 for new subtask P10.33; the P8.28 draft keeps its 4 boxes and the P10.28 draft keeps its 5), v8 1,520 (adds 4 for new subtask P4.33); checklist boxes v2 359, v3/v4/v5/v6/v7 360 (adds 1 for the P10.33 box), v8 361 (adds 1 for the P4.33 box); grand totals v2 1,870, v3/v4/v5/v6/v7 1,876, v8 1,881. Per-phase true counts (acceptance / checklist): 0: 130/33; 1: 133/32; 2: 132/33; 3: 119/32; 4: 131/34; 5: 128/33; 6: 137/33; 7: 148/33; 8: 136/33; 9: 160/32; 10: 166/33. CHECKLIST-to-subtask mapping: every subtask is named in at least one box of its phase CHECKLIST; the only boxes naming no subtask are the 3 "Exit-gate review held" items in Phases 3/4/5 (iteration-02's "11 extra boxes" was computed from the inflated occurrence count — the corrected figure is 3).

## 2. Entry / exit gates

Work one phase at a time, in phase order (0 → 10). Do not start a phase whose entry gate is not met.

- **Phase 0 entry:** foundations + context v5 on disk (met). **Exit:** scope frozen, ADR-001..012 recorded as proposed or decided with ADR, every go/no-go evidence item owned with venue + date, licence question owned (OQ-04, UNDECIDED — must not be written up as decided).
- **Phase 1 entry:** Phase 0 exit met. **Exit:** workspace builds, crate map decided (OQ-16), adapter-protocol v1 spec written, CI green on an empty skeleton.
- **Phase 2 entry:** Phase 1 exit met. **Exit (Gate 1):** comparable project snapshots from two revisions of a real project; structured diff over the §8.1 ten inputs; unsupported constructs reported, never silently dropped.
- **Phase 3 entry:** Gate 1 met. **Exit (Gate 2):** explainable change-impact report for a controlled change; no known impacted test omitted in the supported corpus. Gate 2 may close with P3.10's contract/test edges marked PLACEHOLDER (built on the §9.1/§9.3 illustrative sketches only); P3.10 MUST be re-executed once P4.01/P4.11 freeze (triggered by P4.01/P4.11 step 5), and the placeholder status clears only by that re-execution (verified by P4.33).
- **Phase 4 entry:** Phase 3 exit met. **Exit (Gate 3, contract half):** versioned contracts + machine-readable tests for the CNC reference cell; §9.1/§9.3 signal-set inconsistency resolved or recorded as blocking (OQ-20). P3.10 re-execution verified and the Gate 2 placeholder cleared (P4.33).
- **Phase 5 entry:** Phase 4 exit met. **Exit (Gate 3, execution half):** one runtime adapter executing a real supported PLC program; Gate 0 spikes A/B/C evidence recorded; first backend decided on spike evidence or left OPEN (OQ-23).
- **Phase 6 entry:** Phase 5 exit met. **Exit (Gate 4):** end-to-end change-to-evidence workflow producing an immutable evidence bundle; no partial run reported as an unqualified PASS.
- **Phase 7 entry:** Phase 6 exit met. **Exit:** CNC reference scenario suite green on the frozen toolchain; mutation tests detect-or-explain the §14.4 reference mutations.
- **Phase 8 entry:** Phase 7 exit met. **Exit:** second backend executing the same contracts; Level 3 validation demonstrated via existing simulation. Gate 5 evaluation executed (P8.18–P8.27) and the 0.1 RC assembled (draft P8.28, final P8.33 after the external review). Phase 8 OWNS Gate 5 execution; Phase 10 re-verifies and verdicts.
- **Phase 9 entry:** Phase 8 exit met. **Exit:** mutation score + D_M measured on the A–E harness; benchmark corpus v1 built or explicitly blocked on the Gate 0 project. Phase 9 extends the Gate 5 evidence (benchmark report P9.28–P9.29, independent review P9.30) on the Phase 8 corpus/harness; it does not re-run the Gate 5 evaluation. (Corpus: P8.21 corpus v1, extended by P9.15 run #1.)
- **Phase 10 entry:** Phase 9 exit met. **Exit (Gate 5):** Gate 5 re-verified against the Phase 8/9 evidence (P10.02 plan, P10.03 assessment); go/no-go verdict rendered with the stop condition applied first (main.md §12); v0.1.0-rc.N built by a human; known-limitations document published. Evidence package assembled as a draft (P10.28) before the external review (P10.23) and finalised (P10.33) after it. This phase does NOT finalise the ledger — `FINALIZATION.md` belongs to the review loop, not to Phase 10.

## 3. Definition of done

- A subtask is done only when its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. Never tick a box without evidence.
- A phase is done only when its `CHECKLIST.md` exit-gate items are each evidenced and its handover subtask (last in execution; in Phases 4, 8, and 10 a subtask numbered after the handover — P4.33 in Phase 4, the final-assembly subtasks P8.33/P10.33 in Phases 8 and 10 — executes before it) is complete.
- The ledger is done (FINALIZED) only when a fresh independent review returns zero findings. Until then it is v10 under review, however many findings have been patched.

## 4. Cross-phase risks

- **First toolchain target (OQ-23) undecided.** The biggest unresolved decision (§20). Phases 2, 5, 7, 9 and 10 all carry subtasks that are blocked-or-built on the Gate 0 authorised project. If Gate 0 finds no representative project, the affected subtasks record that — they do not assume one.
- **"Qualified" / "supported" never operationalised (OQ-06).** No subtask may claim a backend, construct, or language is "supported" without the operational definition Phase 0 is required to produce.
- **Licence UNDECIDED (OQ-04).** The product is asserted open-source in `main.md` with no licence named. No public release, and no licensing audit can close, until Phase 10's licence gate is satisfied.
- **Three inconsistent CNC state models (§14.2 vs §9 vs §14.1).** Phase 4 (P4.03) and Phase 7 (P7.01) must freeze one canonical machine or record NO CANONICAL STATE MACHINE. No subtask may silently pick one.
- **Dantas Zenodo pin — RESOLVED in iteration-01.** Zenodo v1.5.2 is confirmed: record 24573176, DOI 10.5281/zenodo.24573176, published 2026-11-27, `is_last: true`, 117 benchmarks / 186 variants (Zenodo API, checked by the iteration-01 reviewer). The duplicate v1.5.0 record 24573144 (27 Nov 2026) is also real — the pin-by-record/DOI rule stands.
- **NIST SP 800-82 Rev. 4.** Still Initial Public Draft at the 28 Nov 2026 cut-off (comment period to 30 Nov 2026). Phase 10 owns the post-30-Nov re-check; no subtask may cite Rev. 4 as final.
- **Version drift.** Rust 1.100.1, SQLite 3.54.1, rusqlite 0.42.0, Beremiz v1.6.2, CODESYS Test Manager 5.2.0.0, PLCSIM Advanced V8.0, TIA Test Suite V21 were verified 28 Nov 2026. Re-verify at implementation time; if a version moved, update the phase RESEARCH.md and record the change — do not silently pin a different version. `jsonrpc-core` 18.0.0 is unmaintained — do not adopt. `rusqlite` 0.43.0 was published 2026-11-15 (crates.io, confirmed in iteration-01) — the pin stays 0.42.0 because 0.43.0 was not evaluated in this pass; P1.14 re-verifies at execution time.

## 5. Open decisions (register)

Full register: context file 14 (OQ-01–OQ-35). The load-bearing ones for this ledger:

| OQ | Decision | Status at v1 |
|---|---|---|
| OQ-01 | First language / backend / scenario | OPEN (Gate 0) |
| OQ-04 | Licence | UNDECIDED |
| OQ-06 | "Qualified"/"supported" operational definition | OPEN |
| OQ-16/17 | Module→crate mapping / adapter-protocol versioning | Proposed ADRs in Phase 1 |
| OQ-18/19 | Analysis-version scheme / confidence scale | OPEN (Phase 3) |
| OQ-20 | §9.1/§9.3 signal-set inconsistency | OPEN, blocking (Phases 4, 7) |
| OQ-21 | Canonical CNC state machine | OPEN, blocking (Phases 4, 7) |
| OQ-22 | Deadlines (10-cycle value is NOT a requirement) | OPEN (Phases 4, 7) |
| OQ-23 | First toolchain target | OPEN (biggest, §20) |
| OQ-24 | Test coverage source | OPEN (Phases 5, 9) |
| OQ-25/26 | Hash algorithm / evidence-manifest schema | Verification spikes (Phases 1, 6, 10) |
| OQ-27 | HIL qualification | OPEN |
| OQ-28 | Threat model | OPEN |
| OQ-30 | Representative project access | OPEN (gates Phases 2, 7, 9) |
| OQ-31 | Benchmark corpus creator | OPEN (Phase 9) |
| OQ-32/33 | D_M zero-denominator rule / metric reconciliation | OPEN (Phases 3, 8, 9) |
| OQ-03 | Roadmap 0.2–1.0 | NOT DESIGNED (recorded, not promised) |

## 6. Go / no-go gate status (main.md §12)

**OPEN — not yet rendered.** Phase 0 assigns owners/venues/dates to the five evidence items (5 engineer/integrator interviews; 1 representative PLC project + scenarios with authorisation; baseline workflow/time; selection reduces execution without losing detections on an agreed mutation benchmark; 1 external team willing to evaluate). Phase 10 (P10.05–P10.10) renders GO / CONDITIONAL GO / NO-GO / STOP, stop condition first. No verdict is pre-judged in this ledger. If users already have adequate change-aware selection, the gate says stop — that outcome is recorded, not worked around.

## 7. What this ledger does NOT do

- No safety or certification claims: passing regression tests does not establish ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849 compliance. The safety boundary is stated in every phase header and in Phase 10.
- No CellGuard name anywhere except the prohibition itself.
- No universal vendor-neutrality claim: execution is on the actual target runtime or an explicitly qualified virtual runtime, never a silently substituted approximate runtime.
- No claim that reduced test time proves unselected tests safe to omit.
- No application code, no crate scaffolding, no commits, no push. Docs only.
