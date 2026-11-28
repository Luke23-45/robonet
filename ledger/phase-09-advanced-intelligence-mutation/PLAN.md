# Phase 9 — Advanced Intelligence + Mutation: Plan

**Phase:** 9 (main.md §9 roadmap item 0.4; system_design §15, §14.4, §5.6)
**Release target:** v0.1 (main.md §6). This phase builds verification capability, not a release.
**Ledger:** `ledger_phase_9.md` (P9.01–P9.32)

## 1. Scope

### In scope

- A frozen mutation-operator catalogue for the supported PLC language subset, an operator-applicability map per language, an equivalent-mutant screening procedure, a mutant-generation pipeline, and a mutation-execution harness that measures the full suite (P9.01–P9.07).
- Coverage-guided selection as a **proposal** gated on the coverage source (P9.08–P9.09), and a search-based selector built as a **comparison-group reference** from the ISSRE 2023 method (P9.10).
- The comparison-group harness (A full suite, B random, C dependency-based, D proposed Workcell CI selection, E search-based reference) with the four formal metrics R_T, D_M, P_S, R_S plus the seven additional §15.2 measures, reconciled with main.md §8's seven metrics (P9.11–P9.12).
- An independent ground-truth procedure and the controlled revision-pair benchmark corpus (§15.3 layout, seven required elements per pair), plus the Dantas benchmark imported as parser/import conformance input only (P9.13–P9.17).
- Change-impact explanations and test-maintenance recommendations (recommendations only; a human decides) (P9.18–P9.19).
- Honesty instrumentation: false-omission and dependency-resolution-coverage measurement, repeatability protocol, overhead accounting, per-change-class mutation detection (P9.20–P9.23).
- Discipline enforcement: selection-mode invariants, §8.4 fallback audit, §8.5 result/scope discipline, the AI/LLM boundary (ADR-010) (P9.24–P9.27).
- The benchmark-report template, the first benchmark run on the created corpus, its independent review, the exit-gate self-check, and the handover to Phase 10 (P9.28–P9.32).

### Non-goals (explicitly out of scope)

- **Shipping an advanced selector as the product selector.** Coverage-guided and search-based selection are comparison/proposal work in this phase. The product selector remains conservative dependency-based selection (ADR-004, §18) until validated (P9.24, P9.29–P9.30).
- **Any safety or certification claim.** Mutation results measure the test suite; they do not establish compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849 (§12.3, §1).
- **A universal vendor-neutral test runner or a universal intermediate language.** The Dantas import (§3.3) rules out translating every PLC program into one IR and assuming semantics are preserved. Execute on the actual target runtime or an explicitly qualified virtual runtime.
- **Automatic test deletion or modification.** Test-maintenance recommendations are recommendations; a human accepts, rejects, or defers each one (P9.19).
- **A "70% faster" or any arbitrary speedup claim.** §15.4 forbids it; the report template has no speedup-target field (P9.28).
- **Re-running Phases 0–8.** This phase consumes their outputs (notably the Phase 3 dependency graph, Phase 4 test catalog, Phase 5 backend, Phase 7 CNC reference program) and verifies them for its own use; it does not redo the product build.
- **Novelty claims for PLC regression-test selection.** "Our product cannot claim that PLC regression-test selection is a novel research contribution" (§3.2). The contribution is the relationship between source changes, runtime semantics, robot-cell interfaces, existing vendor test suites, and reproducible evidence.

## 2. Decisions in play

| Decision | Status in this phase | Source |
|---|---|---|
| First PLC vendor / language / execution backend | OPEN — biggest unresolved decision; gates the corpus (P9.15) and the coverage source (P9.08) | system_design §17, §20; context 14 (OQ-23) |
| Test-selection default (FULL vs advanced) | FULL (ADR-005) or PRIORITIZED_FULL (§8.3) until an advanced selector is validated | §18 ADR-005; §8.3; P9.24 |
| Coverage source | OPEN (OQ-24); P9.08 is a proposal gated on a toolchain capability test | §17; context 14 |
| Mutation-operator catalogue | Frozen by this phase (P9.01–P9.02) for the frozen supported subset; void outside it | §5.6; §14.4 |
| D_M zero-denominator rule | Adopted by this phase (P9.06): undefined when the full suite detects zero mutants | §15.2; context 13 (OQ-32) |
| Metric reconciliation (main.md §8 vs §15.2) | Recorded by this phase (P9.12); the two precision/recall pairs are NOT equated | §15.2; main.md §8; context 13 (OQ-33) |
| Corpus ownership (who creates it, against which runtime) | OPEN (OQ-31) | §15.3; context 13/14 |
| Dantas pin | Pinned by this phase (P9.16): arXiv 2609.18994 + Zenodo ≥ v1.3.0, never v1.2.0 | §15.3; context 05 §2 |
| ADR-001–ADR-012 | PROPOSED, not accepted (§18) | context 14 |
| Licence | UNDECIDED (OQ-04) — this phase makes no licence claim | context 14 |

No decision in this phase is recorded as made unless its status says so. A recommended default used for experimental work must never be written up as decided, approved, or committed.

## 3. Component breakdown

| Component / workstream | Subtasks | Notes |
|---|---|---|
| Mutation catalogue + applicability | P9.01–P9.02 | §5.6 + §14.4 operators; per-language matrix; timer/retained-state semantics recorded |
| Equivalence screening + generation + execution | P9.03–P9.05 | Four-phase screening; single atomic change; full-suite execution; retained-state reset |
| Metrics definitions | P9.06 | Mutation score + D_M + zero-denominator rule |
| Reference-program mutation set | P9.07 | Seven §14.4 mutants; detect-or-explain; test-gap records for survivors |
| Coverage-guided selection (proposal) | P9.08–P9.09 | Gated on OQ-24; UNAVAILABLE discipline, never 0% or estimated |
| Search-based reference selector | P9.10 | ISSRE 2023 method; comparison-only (group E); precise figure, never the rounded headline |
| Comparison harness + metrics | P9.11–P9.12 | Groups A–E under identical conditions; P_S/R_S from independent labels only |
| Ground truth + corpus | P9.13–P9.15 (applying P8.23; builder on P8.21 corpus v1) | Dantas tripartite discipline; §15.3 layout; blocked-or-built rule (Gate 0 project) |
| Dantas conformance import | P9.16–P9.17 | Pinned release; per-tool verdicts; divergence list feeds P9.02/P9.25 |
| Explanations + maintenance | P9.18–P9.19 | Every omission needs a reason; recommendations only, human decides |
| Honesty instrumentation | P9.20–P9.23 | False omissions; repeatability N≥3; overhead accounting; per-class tables |
| Discipline enforcement | P9.24–P9.27 | Mode invariants; §8.4 fallback audit; §8.5 scope discipline; ADR-010 AI boundary |
| Benchmarking + review + gate | P9.28–P9.31 | Template with fixed caveats; first run; independent review; exit-gate self-check |
| Handover | P9.32 | Pack inventory; blocked/missing list; open questions by ID |

## 4. Data contracts

| Contract | Definition | Owner |
|---|---|---|
| Mutation-operator catalogue | Versioned list: operator, definition, fault class, applicability, exclusions, supported subset | P9.01 |
| Operator-applicability matrix | Language × operator: applicable / inapplicable / applicable-with-adaptation | P9.02 |
| Mutant record | Operator, source location, original/replacement token, fault rationale, backend identity/version, compilation result, §11.1 hashes | P9.04 |
| Mutant disposition | killed / survived / equivalent / uncompilable, with reviewer + argument for equivalents | P9.03 |
| Relevance set | Change ID, test ID, relevant yes/no, method (construction / fault injection / audited consensus), reviewer(s), date; created before the selector runs | P9.13 |
| Revision pair | §15.3 layout; seven required elements; schema-validated; corpus-versioned | P9.14 |
| Benchmark report | P9.28 template: mandatory sections + fixed caveats + template version | P9.28 |
| Explanation record | Change summary, affected units, dependency paths, omission reasons, uncertainty statement | P9.18 |
| Run scope record | §8.5: type (full \| impacted \| prioritized-full), executed/available/omitted counts, selection_reason | P9.26 |

## 5. Interfaces

- **Consumes:** Phase 3 dependency graph + impact report; Phase 4 test catalog + selection modes; Phase 5 backend adapter + pinned environment; Phase 7 CNC reference program + §14.3 scenarios; Gate 0 authorised project (external input, may be absent — P9.15 blocked-or-built rule).
- **Produces for Phase 10:** corpus + benchmark report + independent-review record + metric definitions + exit-gate record (P9.32 handover pack).
- **External sources:** ISSRE 2023 paper (DOI 10.1109/ISSRE59848.2023.00040); Dantas et al. 2026 (arXiv:2609.18994 + pinned Zenodo release); STMutants (arXiv:2606.05499) as a reference taxonomy/methodology only. All re-verified at time of use (RESEARCH.md).

## 6. Sequencing

1. P9.01–P9.03 (catalogue, applicability, screening) before any mutant is generated.
2. P9.04–P9.07 (pipeline, harness, metric definitions, reference set) — the mutation core.
3. P9.08–P9.10 (coverage proposal, coverage measurement, search-based reference) — may run in parallel with the mutation core once P9.01 exists, but P9.09 needs the backend capability test.
4. P9.11–P9.13 (harness, metrics, ground truth) before any benchmark run.
5. P9.14–P9.17 (corpus builder, corpus run #1 extending P8.21 corpus v1, Dantas import + verdicts) — P9.15 is blocked without the Gate 0 project; P9.16–P9.17 are independent of P9.15.
6. P9.18–P9.19 (explanations, maintenance) once selection records exist.
7. P9.20–P9.23 (honesty instrumentation) ride on the harness outputs.
8. P9.24–P9.27 (discipline) before the first benchmark run is reported as evidence.
9. P9.28–P9.32 (template, first run, review, gate, handover) in order.

## 7. Roles

| Role | Owns |
|---|---|
| Test engineering | P9.01–P9.07, P9.18–P9.21, P9.24–P9.26 |
| Research | P9.06, P9.08, P9.10–P9.13, P9.20, P9.22–P9.23, P9.27–P9.29 |
| Platform engineering | P9.04, P9.09, P9.16–P9.17, P9.24, P9.26 |
| PLC engineering | P9.01–P9.02 (operator semantics) |
| Independent reviewer | P9.30 (must not have implemented the selector, corpus, or metrics) |
| Phase lead | P9.31–P9.32 |

## 8. Risks

| Risk | Mitigation (owning subtask) |
|---|---|
| Operators that don't reflect the supported language/runtime semantics | Per-operator applicability + semantics assumptions (P9.01–P9.02) |
| Survived mutants mislabelled equivalent | Two-reviewer semantic argument; survival ≠ equivalence (P9.03) |
| D_M quoted from a 0/0 division | Zero-denominator rule: undefined, count shown (P9.06) |
| P_S/R_S computed from the selector's own labels | Independent relevance sets, created before the run (P9.13) |
| Corpus fabricated without a representative project | Blocked-or-built rule (P9.15) |
| Dantas v1.2.0 used (58 LLM-generated benchmarks) | Pin rule: ≥ v1.3.0, never v1.2.0, by record/DOI (P9.16) |
| Benchmark targets claimed before the corpus exists | Precondition gate on P9.29 |
| Partial PASS presented as full verification | §8.5 scope discipline in report + bundle + CI status (P9.26) |
| Advanced selector silently omitting tests | Mode invariants + fallback audit (P9.24–P9.25) |
| LLM-drafted assertions entering the suite unreviewed | ADR-010 boundary + review gate (P9.27) |
| Weak tests / unrepresentative mutants making selection look effective | Independent review (P9.30) |

## 9. What must NOT be built yet

- A shipped coverage-guided or search-based product selector (proposal/comparison only in this phase).
- A universal PLC intermediate language or universal vendor adapter (§3.3, main.md §6 exclusions).
- Automatic test deletion/modification (P9.19).
- Any safety-certification artefact, HIL qualification procedure (OQ-27), or threat model (OQ-28 — Phase 10 records the gap).
- The 0.2–1.0 roadmap (main.md §9; OQ-03 — not designed).
