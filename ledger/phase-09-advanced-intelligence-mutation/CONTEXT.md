# Phase 9 — Advanced Intelligence + Mutation: Context

**Phase:** 9 (main.md §9 roadmap item 0.4; system_design §15, §14.4, §5.6)
**Ledger:** `ledger_phase_9.md` (P9.01–P9.32)

## 1. Background

Workcell CI's v0.1 is change-aware regression testing: analyse a change, select the affected tests, execute them on a real backend, produce reproducible evidence. Phase 9 asks the next question — **is the selection actually good?** — and answers it with the verification methodology of system_design §15: comparison groups, formal metrics, a benchmark corpus with known ground truth, and mutation testing as the central product-quality measurement (§5.6: "I would make mutation detection a central product-quality measurement, not just a research appendix").

The phase also builds the two "advanced intelligence" features of main.md §9 roadmap item 0.4 (coverage-guided selection, mutation testing, test-maintenance recommendations, change-impact explanations) — as proposals and comparison implementations, not as shipped selectors. The product selector stays conservative and dependency-based (ADR-004) until an advanced selector is validated against groups A–D on the same corpus.

## 2. Sections to re-read before starting

| Source | Sections | Why |
|---|---|---|
| system_design | §5.6 | Mutation testing: the six example operators; operators must reflect language/runtime semantics |
| system_design | §14.4 | The seven reference mutations on the CNC program |
| system_design | §14.3 | The ten-scenario suite the mutants are judged against |
| system_design | §15.1–§15.4 | Comparison groups A–D; metrics R_T/D_M/P_S/R_S; benchmark dataset; success criteria |
| system_design | §3.2 | ISSRE 2023: scope, precise figure, novelty limit |
| system_design | §3.3 | Dantas 2026: per-tool verdicts, timer semantics, no universal IR |
| system_design | §8.3, §8.4, §8.5 | Selection modes; fallback conditions; result/scope discipline |
| system_design | §11.1, §11.2 | Evidence manifest fields; bundle structure |
| system_design | §18 ADR-004, ADR-005, ADR-010 | Conservative selection; full-suite baseline; AI outside the trusted path |
| main.md | §2, §8, §9 | ISSRE 2023 as cited (rounded figure — do NOT use); research questions + 7 metrics; roadmap 0.4 |
| context 05 | §1–§5 | ISSRE 2023 (precise figure), Dantas (pinning), STMutants, UNVERIFIED studies |
| context 13 | (whole file) | Verification + benchmarks: D_M flag, metrics difference, corpus FLAG, OQ-31–OQ-33 |
| context 12 | (whole file) | CNC: three inconsistent state models, door-signal flag, §14.4 mutations |
| context 14 | (whole file) | Decisions register: OQ-23, OQ-24, OQ-31–OQ-33, ADR status, Gate 0 |
| context 02 | §5.6 | Mutation-testing position; §5.5 operator-attribution flag (the §5.5 six-operator set is the design's invention, not Lamport's — do not attribute it to Lamport) |

## 3. Terminology

| Term | Meaning here |
|---|---|
| Mutant | A program copy differing from the original by exactly one atomic syntactic change (one catalogue operator at one site) |
| Killed / survived | A mutant is killed if at least one test in the full suite fails on it (with the expected failure mode); survived if the full suite passes on it |
| Equivalent mutant | A mutant no test could ever distinguish from the original (argued semantically, two reviewers) — excluded from scoring, never counted as survived |
| Mutation score | killed / (generated − equivalent − uncompilable) |
| D_M | Mutation detection retention: M_detected_by_selected_suite / M_detected_by_full_suite (§15.2). Undefined if the full suite detects zero mutants |
| R_T | Test execution reduction: 1 − (T_selected / T_full), same backend, equivalent conditions |
| P_S / R_S | Selection precision / recall against the independently established relevance set — never against labels from the selector itself |
| False omission | A test in the independent relevance set that the selector omitted |
| Comparison groups | A full suite; B random selection; C dependency-based selection; D proposed Workcell CI selection; E search-based reference (P9.10) |
| Ground truth (Dantas discipline) | Verdicts established by construction, fault injection, or audited cross-tool consensus — method recorded per verdict |
| Revision pair | baseline/ + revision-NNN/ in the §15.3 layout, with all seven required elements |
| PRIORITIZED_FULL | §8.3 mode: tests ordered by predicted relevance but the whole suite executes — ordering only, no omission |

## 4. Constraints

- **Conservative fallback everywhere.** Any §8.4 condition (unsupported construct, ambiguous identity, timer/clock change, unresolvable I/O, unqualified tool version, …) forces a FULL run. There is no reason to sacrifice coverage to advertise a smaller suite (§8.4).
- **Partial run ≠ unqualified PASS.** §8.5: a partial execution that passes its selected tests is reported with its scope (impacted / prioritized-full), never as a bare PASS — in the report, the bundle, and the CI status.
- **Results are exactly one of** PASS / FAIL / INCONCLUSIVE / UNSUPPORTED / ERROR / CANCELLED (§8.5).
- **No safety/certification claims.** No ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849 compliance from any result (§1, §12.3).
- **No CellGuard name.** The product is Workcell CI (main.md §11).
- **No universal vendor-neutrality claim.** Explicitly supported adapters with an explicit supported subset; PLCopen XML does not guarantee 100% compatibility (CODESYS documentation, context 03).
- **No claim that reduced test time proves unselected tests safe** (main.md §8; §15.2 on D_M).
- **No LLM as the central testing mechanism.** AI may assist with test drafting; it must not invent the assertions that determine correctness (main.md §2; ADR-010).
- **No novelty claim for PLC regression-test selection** (§3.2).
- **The rounded "8 hours → 44 minutes" figure must not be cited as the ISSRE 2023 result.** Use 8h 07m 44s → 44m 11s, FRTD first-order mutants, fitness f7, FDC-based combinations only (context 05 §1).
- **"50 programs, 83 variants" is the manuscript's count, not the current corpus size.** The Zenodo corpus has grown; cite the pinned release's counts (P9.16).

## 5. Prior-phase outputs consumed

| Phase (folder) | Output consumed | Verification at start |
|---|---|---|
| phase-03-change-impact | Dependency graph; impact report; selection modes (FULL / CONSERVATIVE_IMPACT / PRIORITIZED_FULL) | Confirm which modes are actually implemented |
| phase-04-contracts-test-specification | Versioned test catalog; contract schemas | Confirm catalog version + hash |
| phase-05-execution-backends | Backend adapter; pinned environment; coverage capability record | Confirm backend identity/version + coverage capability test result |
| phase-06-evidence-pipeline | Evidence manifest + bundle implementation | Confirm bundle structure vs §11.2 |
| phase-07-cnc-machine-tending | CNC reference program; §14.3 scenario suite | Confirm program revision + scenario list |
| phase-08-multiple-backends-level-3 | Additional backend capability records (if any) | Confirm which backends exist; do not assume Level 3 is complete |
| Gate 0 (Phases 0–2) | Supported-subset record; authorised representative project (if any) | Confirm the subset is frozen; confirm the project exists or record it as blocked (P9.15) |

Phase numbers and folder names above are as found in `ledger/` at build time (28 Nov 2026). This phase does not own those phases' contents; if a consumed output does not exist as documented, record that as a blocker in the affected subtask, do not invent it.

## 6. Open questions (carried in; see context 14 for the full register)

- **OQ-23** — First PLC/toolchain target (biggest unresolved decision, §20). Gates the corpus (P9.15) and the coverage source (P9.08).
- **OQ-24** — Coverage source varies by runtime. Gates coverage-guided selection (P9.08).
- **OQ-31** — Who creates the controlled revision-pair corpus, and against which runtime(s)? (P9.14)
- **OQ-32** — D_M zero-denominator reporting rule. Adopted by this phase (P9.06); record adoption or the reason it was not adopted.
- **OQ-33** — Reconcile main.md's 7 metrics with §15.2's 4+7. Recorded by this phase (P9.12).
- **OQ-15** — Pin Dantas arXiv + Zenodo release before benchmark use. Done by this phase (P9.16).
- **OQ-14** — Locate or drop the TUM 2014 and LLM 2024 studies. Still open; neither study is used as evidence in this phase (RESEARCH.md R-P9-06).
- **OQ-06 / OQ-27** — "Qualified"/"supported" never operationalised; no HIL qualification procedure. This phase invents neither.
- **OQ-21 / OQ-29** — Canonical CNC state machine; door-signal definition. The reference run (P9.07) uses the model named in its run record; no canonical machine is picked here.
