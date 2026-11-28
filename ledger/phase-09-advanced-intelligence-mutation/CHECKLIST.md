# Phase 9 — Advanced Intelligence + Mutation: Exit-Gate Checklist

**Exit gate (§15.4 + §16 Gate 5 input): the first benchmark run is honest, reproducible, and independently reviewed — or the gate is NOT MET with the missing evidence named.**

Each item is a checkbox plus the evidence required. Check an item only when the evidence exists at the location named and has been inspected. A checked item without evidence is not checked. All checkboxes are `- [ ]` (unchecked).

## Mutation core

- [ ] **Mutation-operator catalogue frozen** — `mutation-operator-catalogue.md` (versioned): all six §5.6 and seven §14.4 operators with definition, fault class, applicability, exclusions; supported subset stated; STMutants cross-check recorded (P9.01). Evidence: the catalogue file + the §5.6/§14.4 line-by-line comparison.
- [ ] **Operator-applicability matrix complete** — every language in the support profile × every operator has a cell; adaptations defined; timer/retained-state semantics recorded; untestable languages recorded as such (P9.02). Evidence: the matrix in the catalogue file.
- [ ] **Equivalent-mutant screening procedure defined** — four-phase procedure; equivalence requires a semantic argument + two reviewers; dispositions killed / survived / equivalent / uncompilable; scoring rule excludes equivalents (P9.03). Evidence: `equivalent-mutant-screening-procedure.md` + three sample walkthroughs.
- [ ] **Mutant-generation pipeline built** — single atomic change per mutant; compilability checked on the real backend; no interpreter execution; per-mutant provenance (§11.1 hashes); deterministic re-generation from seed (P9.04). Evidence: pipeline + first generation log + two-run reproducibility check.
- [ ] **Mutation-execution harness built** — full suite per mutant on the pinned backend; kill/survive/incomplete dispositions; retained-state reset; raw counts shown with the score (P9.05). Evidence: harness + first full mutation-score report.
- [ ] **Mutation-score and D_M definitions frozen** — formulas exact; zero-denominator rule (D_M undefined when the full suite detects zero mutants, count shown); main.md reconciliation recorded (P9.06). Evidence: `mutation-metrics-definitions.md` + zero-detection example rendering.
- [ ] **§14.4 reference-mutation run complete** — all seven mutants generated through the pipeline and executed; every mutant killed-with-evidence or survived-with-explanation; every survived mutant has a test-gap record (P9.07). Evidence: `reference-mutation-run-001.md`.

## Advanced selectors (proposal / comparison only)

- [ ] **Coverage-guided selection design written as a proposal** — candidate criterion + source named; OQ-24 gate on page one; conservative fallback for missing coverage; validation bar stated; labelled proposal, not decision (P9.08). Evidence: `coverage-guided-selection-design.md`.
- [ ] **Coverage measurement implemented per backend capability** — capability test recorded first; UNAVAILABLE discipline (never 0% or estimated); unsupported-for-coverage constructs listed; reproducible across two runs (P9.09). Evidence: capability-test record + per-unit coverage report.
- [ ] **Search-based reference selector built (comparison-only)** — ISSRE 2023 method followed; paper scope recorded; precise figure cited (8h 07m 44s → 44m 11s, f7, FDC-based only); labelled group E, not the product selector (P9.10). Evidence: selector + method note.

## Benchmarking

- [ ] **Comparison-group harness built (A–E)** — identical conditions across groups; group B procedure + seed defined; group D elements marked present/gap; §8.5 result + scope per run; five §8 research questions answered or marked unanswered (P9.11). Evidence: harness + first A–E comparison report.
- [ ] **Formal metrics implemented + reconciled** — R_T, D_M, P_S, R_S per §15.2; seven additional §15.2 measures; main.md vs §15.2 non-equation rule recorded; P_S/R_S from independent labels only (P9.12). Evidence: metrics implementation + `metrics-reconciliation.md` + hand-computed check.
- [ ] **Ground-truth procedure defined** — tripartite discipline (construction / fault injection / audited consensus); relevance sets created before the selector runs; self-labelling prohibited; audit step defined (P9.13). Evidence: `ground-truth-procedure.md` + one audited relevance set.
- [ ] **Corpus builder built** — §15.3 layout exact; seven required elements enforced by schema; expected impact independently reviewed; corpus versioning recorded (P9.14). Evidence: builder + validator + one validated pair + rejection test.
- [ ] **Corpus run #1 (extending P8.21 corpus v1) created OR recorded as blocked** — OQ-30 check recorded; if built, every pair schema-valid with per-class coverage; if blocked, the missing Gate 0 project is named (P9.15). Evidence: updated corpus version record OR the blocking record.
- [ ] **Dantas benchmark imported as conformance input (pinned)** — pin by record/DOI (arXiv 2609.18994 + Zenodo ≥ v1.3.0, never v1.2.0); per-program verdicts; divergences recorded; conformance-only caveat stated; current corpus size cited, not "50/83" (P9.16). Evidence: pin record + import-verdict report.
- [ ] **Per-tool verdicts + divergences recorded** — per-variant verdicts; timer-semantics assumptions per verdict; serialisation divergences; importer consequence handed to P9.02/P9.25 (P9.17). Evidence: `dantas-per-tool-verdicts.md`.

## Explanations, maintenance, honesty instrumentation

- [ ] **Change-impact explanations generated** — every selected test has a dependency path; every omitted test has a reason; uncertainty stated with expansion; present in bundle + human report; reviewer walkthrough passed (P9.18). Evidence: generator + schema + validated explanations for one revision pair.
- [ ] **Test-maintenance recommendations issued (human decides)** — each recommendation has evidence + a human disposition; no test deleted/modified/disabled; accepted changes versioned (P9.19). Evidence: recommendation report + catalog hash check.
- [ ] **False omissions + dependency-resolution coverage measured** — defined against the independent relevance set; reported in every benchmark report; zero-missed-impacted-tests bar reported met/not-met with the §15.4 caveat (P9.20). Evidence: measurement in the benchmark report template.
- [ ] **Repeatability protocol executed** — N≥3 runs, pinned environment, recorded seeds/versions; set-for-set comparison for deterministic selectors; distributions for nondeterministic ones (P9.21). Evidence: protocol + repeatability report.
- [ ] **Overhead accounting complete** — all five time components measured; net saving reported alongside R_T; break-even observation; no-pay case with recommended default (P9.22). Evidence: overhead section in the benchmark report.
- [ ] **Per-change-class mutation detection reported** — every class defined with a row; per-class D_M with the zero rule; weakest class identified with cause; no aggregate without the per-class table (P9.23). Evidence: per-class table in the benchmark report.

## Discipline

- [ ] **Selection-mode invariants tested** — PRIORITIZED_FULL executes the whole suite; CONSERVATIVE_IMPACT is a superset of the dependency closure (or named exception); product default FULL/PRIORITIZED_FULL until validation (P9.24). Evidence: interaction note + invariant test records.
- [ ] **Fallback audit complete** — all ten §8.4 conditions with detection tests + constructed inputs (or recorded reasons); fallback runs record scope type full with reason; no reduced suite from a fallback run (P9.25). Evidence: fallback-audit report.
- [ ] **Result/scope discipline enforced** — every run carries the full §8.5 scope record; no partial run reported as bare PASS in report, bundle, or CI status; Rothermel & Harrold caveat stated per run (P9.26). Evidence: enforcement in harness + discipline test records.
- [ ] **AI/LLM boundary recorded** — per-feature AI table (including "no AI component"); human review required for AI-assisted drafts; no unreviewed AI-generated expected results; STMutants LLM figures cited as that study's (P9.27). Evidence: `ai-boundary-note.md`.

## Benchmark, review, gate, handover

- [ ] **Benchmark-report template built** — mandatory sections + three fixed caveats; no speedup-target field; §15.4's three questions required; template versioned (P9.28). Evidence: `benchmark-report-template.md` + one generated report.
- [ ] **First benchmark run complete OR recorded as NOT RUN** — preconditions checked; if run, groups A–E on every corpus pair with N≥3; all metrics + per-class + overhead present; §15.4 questions answered or marked unanswered; five aims met/not-met with evidence (P9.29). Evidence: first benchmark report + aims table.
- [ ] **Independent review complete** — reviewer named with independence basis; test weakness, mutant representativeness, ground-truth independence, metric correctness, aims honesty checked; findings by severity with patch targets; Critical/High findings block the gate until fixed or deferred (P9.30). Evidence: independent-review record.
- [ ] **Exit-gate self-check complete** — every item in this checklist except the handover box evidenced; §15.4 aims verified; Critical/High findings closed or deferred; open questions carried forward by ID; verdict PASS or NOT MET (P9.31). Evidence: exit-gate record.
- [ ] **Handover to Phase 10 complete** — pack inventory complete; blocked/missing items listed with reason + owner; open questions by ID; gate verdict carried verbatim; no output described beyond its evidence (P9.32). Evidence: `handover-phase-10.md`.
