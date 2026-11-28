# Ledger — Phase 9: Advanced Intelligence + Mutation

| Field | Value |
|---|---|
| Phase | Phase 9 — Advanced intelligence + mutation (main.md §9 roadmap item 0.4; system_design §15 verification methodology, §14.4 mutation tests, §5.6 mutation testing) |
| Traces | system_design §3.2 (ISSRE 2023), §3.3 (Dantas 2026), §5.6, §8.3, §8.4, §8.5, §11.1, §14.4, §15.1–§15.4, §16 Gate 5, §18 ADR-004/ADR-005/ADR-010; main.md §2, §8, §9 (0.4); context 05, 12, 13, 14 |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Authority | `docs/foundations/main.md` (518 lines) and `docs/foundations/system_design.md` (2,110 lines, §§1–20) govern; `docs/context/` v5 FINALIZED (28 Nov 2026) is the working context — v5 had NO fresh independent review, so every version/date/number acted on here must be re-verified against a primary source at the time of use |
| Safety boundary | Nothing in this phase authorises safety or certification claims. Workcell CI is regression-testing infrastructure, not a functional-safety verification platform (system_design §1, §12.3). No ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849 compliance is established by any result in this phase. A partial run must never become an unqualified PASS (§8.5). Results are exactly one of PASS / FAIL / INCONCLUSIVE / UNSUPPORTED / ERROR / CANCELLED (§8.5) |
| Naming | The product is **Workcell CI**. Do not publish under the name "CellGuard" (main.md §11; context 01). The name is not cleared |
| Spelling | "license" (US spelling); "acknowledgement" (noun) — per the FlexCore template convention carried into this ledger |

## How to use this ledger

- Every subtask has an ID (`P9.01`…), a trace to a real section, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence.
- All checkboxes are `- [ ]` (unchecked). Tick a box only with evidence attached.
- Decisions remain OPEN until recorded by their owner in a recorded venue. A recommended default used for experimental work must never be written up as decided, approved, or committed. The biggest unresolved decision — the first real PLC/toolchain target — is still open (system_design §20; context 14, OQ-23) and gates corpus work in this phase (P9.15).
- Cross-references: later phases reference `P9.xx` IDs. Do not renumber; new subtasks continue the sequence.
- **Sequencing (v2, M-03):** work in dependency order, not ID order — P9.11 needs P9.14/P9.15, and P9.12 needs P9.13 (numbered later); P9.13 applies P8.23 and precedes P9.12.

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person, until the project assigns names.

---

## P9.01 — Freeze the mutation-operator catalogue for Structured Text

- **Objective:** Produce one authoritative mutation-operator catalogue for the supported Structured Text subset, so every mutant generated in this phase is drawn from a named, reviewed operator and not invented ad hoc.
- **Trace:** system_design §5.6 (mutation testing); §14.4 (introduce mutation tests); context 05 §1–§3; context 02 §5.6
- **Inputs / prerequisites:** §5.6 six example operators (reverse a comparison operator; change a timeout constant; remove a condition from an interlock; invert a Boolean assignment; change an edge-triggered condition to a level-triggered condition; remove a state transition); §14.4 seven reference mutations; STMutants operator categories (RESEARCH.md R-P9-03) as a reference taxonomy only.
- **Steps:**
  1. List the §5.6 operators verbatim as the design's own operator set.
  2. List the §14.4 operators verbatim (remove a machine-ready condition; reverse a comparison; modify a timeout; invert a permission output; remove a fault transition; accept a duplicate request; change a retained function-block state).
  3. Map each §14.4 operator to the nearest §5.6 operator or record it as an additional operator with its own definition; record overlaps explicitly (e.g. "reverse a comparison" appears in both).
  4. For each operator, record: the syntactic change, the fault class it models, the language constructs it applies to, and the constructs it must NOT be applied to (e.g. no mutation of safety-related logic — §12.3).
  5. Cross-check the catalogue against the STMutants seven categories (VRO, CRO, ARO, NIO, LRO, AOIO, IO) and record which of those categories are covered, which are out of scope for the supported subset, and why — STMutants is a reference, not a requirement.
  6. Record the catalogue version and the supported PLC language/runtime subset it applies to; the catalogue is void outside that subset.
- **Deliverable / output:** `mutation-operator-catalogue.md` (versioned), naming every operator, its definition, fault class, applicability, and exclusions.
- **Acceptance criteria / exit check:**
  - [ ] All six §5.6 operators and all seven §14.4 operators appear, each with definition, fault class, applicability, and exclusions.
  - [ ] Every overlap between the §5.6 and §14.4 lists is recorded, not silently merged.
  - [ ] No operator in the catalogue applies to safety-related logic.
  - [ ] The catalogue states the supported language/runtime subset it applies to and that it is void outside it.
  - [ ] The STMutants cross-check records covered / out-of-scope categories with reasons.
- **Owner role:** Test engineering + PLC engineering
- **Dependencies:** P7.27 (Gate 0 authorised project — source of the CNC reference program); P2.19, P2.20 (supported-subset record — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04); P5.02 (backend capability-declaration table — backend capabilities only, not the language subset) — verify at start which subset is actually frozen; if none is frozen, record that as a blocker, do not invent one.
- **Verification method:** Line-by-line comparison against §5.6 and §14.4; reviewer checks each operator definition against the STMutants taxonomy note in RESEARCH.md.
- **Risks / failure modes:** Operators invented from memory that do not reflect the supported language/runtime semantics (§5.6 warning); mutation of safety logic; a catalogue applied to a language it was not written for. Mitigation: applicability is per-operator and subset-bound.

## P9.02 — Define the operator-applicability map per supported language

- **Objective:** State, for each supported PLC language (ST, LD, FBD as the support profile actually declares), which catalogue operators apply, which do not, and what replaces them — so a mutant is never generated by applying an ST operator to FBD graphics or vice versa.
- **Trace:** system_design §5.6 ("mutation operators must reflect the supported PLC language and runtime semantics"); §3.3 (tool-frontend semantic differences); context 05 §2
- **Inputs / prerequisites:** P9.01; P2.19, P2.20 (the frozen supported-language subset — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04); P5.02 (backend capability-declaration table, for the backend-capability half); Dantas 2026 timer-semantics finding (§3.3).
- **Steps:**
  1. For each language in the support profile, mark each P9.01 operator as applicable, inapplicable, or applicable-with-adaptation, with the adaptation defined in full.
  2. Record language-specific operators where the design implies them (e.g. FBD block-replacement analogues of the ISSRE 2023 FBD mutants) only if a primary source defines them; otherwise record the gap as an open verification task.
  3. Record timer/counter operators separately with their runtime-semantics dependency, citing §3.3 (timer semantics vary across tools) — a timeout mutant is meaningless without the runtime's timer model.
  4. Record retained-state operators separately (change a retained function-block state, §14.4) with the scan-cycle/retention semantics they assume.
  5. If the support profile names a language with no applicable operators, record that language as mutation-untestable in this phase rather than forcing operators onto it.
- **Deliverable / output:** Operator-applicability matrix (language × operator) in the catalogue file, with adaptation definitions and untestable-language records.
- **Acceptance criteria / exit check:**
  - [ ] Every language in the support profile has a row; every P9.01 operator has a cell (applicable / inapplicable / applicable-with-adaptation).
  - [ ] Every "applicable-with-adaptation" cell carries its full adaptation definition.
  - [ ] Timer and retained-state operators record the runtime semantics they assume.
  - [ ] Any language with no applicable operators is recorded as mutation-untestable, not silently covered.
  - [ ] No operator is applied to a language without a matrix cell authorising it.
- **Owner role:** Test engineering + PLC engineering
- **Dependencies:** P9.01; P2.19, P2.20 (the supported-subset record); P5.02 (backend capability-declaration table).
- **Verification method:** Matrix completeness check (no empty cells); spot-check one operator per language against the language's actual syntax in the reference project.
- **Risks / failure modes:** Cross-language operator misuse; timer mutants that assume one vendor's timer semantics on another runtime (§3.3). Mitigation: semantics assumptions are recorded per operator.

## P9.03 — Define the equivalent-mutant screening procedure

- **Objective:** Define how mutants that no test could ever distinguish from the original (equivalent mutants) are identified and excluded, so the mutation score is not diluted by undetectable mutants and no equivalent mutant is counted as "survived".
- **Trace:** system_design §5.6; §15.2 (D_M); context 05 §3 (STMutants methodology); context 13 (D_M flag)
- **Inputs / prerequisites:** P9.01; STMutants four-phase methodology (RESEARCH.md R-P9-03): fault-type profiling, syntactic transformation, compilability verification, manual equivalence screening with inter-rater agreement (κ=0.87 in that study).
- **Steps:**
  1. Adopt the STMutants four-phase shape as the procedure template (profiling → transformation → compilability → equivalence screening), adapted to the Workcell CI backend — record each adaptation.
  2. Define the equivalence test: a mutant is equivalent only if a stated argument shows no observable behaviour difference on the supported runtime (not merely "no test killed it" — survival is not equivalence).
  3. Require two independent reviewers for each equivalence verdict, and record agreement (report the agreement figure; do not copy STMutants' κ=0.87 as our result).
  4. Define the disposition record per mutant: killed / survived / equivalent / uncompilable, with reviewer names and the equivalence argument attached for equivalents.
  5. State the scoring rule: equivalent mutants are excluded from both numerator and denominator of the mutation score and of D_M; uncompilable mutants are excluded and counted separately as generation defects.
- **Deliverable / output:** `equivalent-mutant-screening-procedure.md`, with the disposition record schema.
- **Acceptance criteria / exit check:**
  - [ ] The procedure distinguishes equivalence (argued, reviewed) from survival (not killed by the suite).
  - [ ] Two-reviewer rule and agreement reporting are stated.
  - [ ] The disposition schema has exactly the four states killed / survived / equivalent / uncompilable.
  - [ ] The scoring rule excludes equivalents from mutation score and D_M and counts uncompilables separately.
  - [ ] No mutant is recorded as equivalent on the sole ground that the suite did not kill it.
- **Owner role:** Test engineering
- **Dependencies:** P9.01.
- **Verification method:** Reviewer walks three sample mutants (one of each disposition) through the procedure; all three dispositions are reproducible from the written procedure alone.
- **Risks / failure modes:** Survived mutants mislabelled equivalent (inflates the score); equivalence argued from test behaviour instead of program semantics. Mitigation: equivalence requires a semantic argument plus two reviewers.

## P9.04 — Build the mutant-generation pipeline (single atomic change, real backend)

- **Objective:** Build the pipeline that generates one mutant per run from exactly one catalogue operator applied at one site, verifies it compiles on the real supported backend, and records full provenance — no hand-edited mutants, no interpreter execution (§10.3).
- **Trace:** system_design §5.6; §10.3 (do not create a PLC interpreter); §11.1 (evidence manifest); context 05 §3
- **Inputs / prerequisites:** P9.01–P9.03; P5.01, P5.23 (supported backend adapter); P7.27 (reference PLC program via the Gate 0 authorised project).
- **Steps:**
  1. Implement generation as: select operator + site from the catalogue → apply exactly one atomic syntactic change → leave all surrounding source byte-for-byte unchanged (STMutants Phase 2 rule, RESEARCH.md R-P9-03).
  2. Verify compilability on the real supported backend (compile with the backend's own compiler/toolchain); a mutant that does not compile is recorded uncompilable and discarded from scoring (P9.03 rule), never hand-fixed into compilability.
  3. Never execute a mutant through a Workcell CI interpreter — there is none (§10.3); execution is through the backend adapter only.
  4. Record per mutant: operator, source location, original token, replacement token, fault rationale, backend identity and version, compilation result, and the project/test-suite/contract hashes it was generated against (§11.1 manifest fields).
  5. Generate mutants deterministically from a recorded seed and operator list so the same input reproduces the same mutant set.
- **Deliverable / output:** Mutant-generation pipeline (per the implementation plan) plus a generation log schema; first generation run log on the reference program.
- **Acceptance criteria / exit check:**
  - [ ] Every generated mutant differs from the original by exactly one atomic change; surrounding source is unchanged.
  - [ ] Every mutant is compilability-checked on the real backend; uncompilable mutants are logged as generation defects, not repaired by hand.
  - [ ] No mutant is executed through any Workcell CI interpreter.
  - [ ] Every mutant record carries operator, location, original/replacement token, rationale, backend identity/version, and the §11.1 hashes.
  - [ ] Re-running generation with the same seed and operator list reproduces the same mutant set.
- **Owner role:** Test engineering + platform engineering
- **Dependencies:** P9.01–P9.03; P5.01, P5.23; P7.27
- **Verification method:** Re-run generation twice with the same seed and diff the mutant sets (must be identical); audit five mutant records for the single-change rule and backend compilation evidence.
- **Risks / failure modes:** Hand-fixed mutants (provenance broken); mutants executed on an approximate runtime (§3.3); non-deterministic generation. Mitigation: single-change rule + backend compile + seed.

## P9.05 — Build the mutation-execution harness (full suite per mutant)

- **Objective:** Execute the full regression suite against each generated mutant on the pinned backend and record kill/survive per mutant, so the mutation score measures the suite, not the selector.
- **Trace:** system_design §5.6; §15.2 (D_M denominator is the full suite); §11.3 (execution trace); context 13
- **Inputs / prerequisites:** P9.04; P4.22 (full registered test suite — versioned catalog); P5.23, P5.29 (pinned execution environment).
- **Steps:**
  1. For each non-equivalent, compilable mutant: restore the original test suite unchanged, substitute the mutant program, execute the FULL suite (not a selected subset) on the pinned backend.
  2. Record per mutant: killed (at least one test failed with the expected failure mode) vs survived, the killing test(s) or the survival note, execution trace reference (§11.3), backend identity/version, and run result (PASS/FAIL/INCONCLUSIVE/UNSUPPORTED/ERROR/CANCELLED per §8.5).
  3. A mutant run whose execution is incomplete (ERROR/INCONCLUSIVE/UNSUPPORTED) is recorded as such — never as killed and never as survived.
  4. Guard against cross-contamination: mutant state (including retained FB state) is reset between runs per the backend's deterministic-initialisation procedure; record the reset step.
  5. Produce the mutation-score report: killed / (total − equivalent − uncompilable), with the raw counts shown alongside the score.
- **Deliverable / output:** Mutation-execution harness plus the first full mutation-score report on the reference program.
- **Acceptance criteria / exit check:**
  - [ ] Every mutant is executed against the FULL suite, unchanged, on the pinned backend.
  - [ ] Every mutant has a kill/survive/incomplete disposition with killing test(s) or survival note and a trace reference.
  - [ ] Incomplete runs are recorded as incomplete, never as killed or survived.
  - [ ] Retained-state reset between runs is performed and recorded.
  - [ ] The report shows raw counts (killed, survived, equivalent, uncompilable) alongside the score.
- **Owner role:** Test engineering
- **Dependencies:** P9.04; P4.22; P5.23, P5.29
- **Verification method:** Re-run three mutants and compare dispositions (must match); audit the report arithmetic from raw counts.
- **Risks / failure modes:** Selected-suite execution mistaken for full-suite mutation measurement (invalidates D_M's denominator); retained state leaking between mutant runs; incomplete runs counted as kills. Mitigation: full-suite-only rule, reset step, incomplete disposition.

## P9.06 — Freeze the mutation-score and D_M definitions, including the zero-denominator rule

- **Objective:** Freeze the exact formulas for mutation score and mutation-detection retention (D_M) and the reporting rule for the case where the full suite detects zero mutants, so no benchmark report can present a meaningless ratio as a result.
- **Trace:** system_design §15.2 (D_M formula; "does not prove that either suite detects all possible defects"); context 13 (D_M flag; OQ-32); context 05 §1
- **Inputs / prerequisites:** P9.03, P9.05; §15.2 formulas; context 13 D_M flag.
- **Steps:**
  1. Record the mutation-score formula: killed / (generated − equivalent − uncompilable), with each term defined by the P9.03 dispositions.
  2. Record D_M exactly as §15.2 defines it: D_M = M_detected_by_selected_suite / M_detected_by_full_suite, with the §15.2 caveat that it does not prove either suite detects all possible defects.
  3. Adopt the zero-denominator rule (context 13, OQ-32): if the full suite detects zero mutants, D_M is UNDEFINED — report it as undefined with the full-suite detection count (0) shown; never report it as 1, 0, or any other number, and never claim retention where the full suite detected nothing.
  4. Record the companion rule: a D_M value is only meaningful alongside the absolute counts (mutants generated, detected by full suite, detected by selected suite); a report that gives D_M without counts is incomplete.
  5. Reconcile with main.md §8's "mutation score" metric: record that main.md names the metric without a formula and that the §15.2/P9.06 definitions govern benchmark reporting (context 13, OQ-33).
- **Deliverable / output:** `mutation-metrics-definitions.md` (versioned), with formulas, the zero-denominator rule, and the main.md reconciliation note.
- **Acceptance criteria / exit check:**
  - [ ] Mutation-score and D_M formulas are stated exactly, with every term defined.
  - [ ] The zero-denominator rule states D_M is undefined when the full suite detects zero mutants, with the count shown.
  - [ ] No report template in this phase can emit a D_M value without the absolute counts.
  - [ ] The §15.2 caveat (D_M proves nothing about undetected defects) is stated.
  - [ ] The main.md §8 reconciliation is recorded (OQ-33).
- **Owner role:** Test engineering + research
- **Dependencies:** P9.03, P9.05.
- **Verification method:** Construct a zero-detection example and check the report renders D_M as undefined with count 0; formula check against §15.2.
- **Risks / failure modes:** D_M = 1 claimed from a 0/0 division; D_M quoted without counts; mutation score diluted by equivalents. Mitigation: frozen definitions + template enforcement.

## P9.07 — Run the §14.4 reference-program mutation set and report detect-or-explain

- **Objective:** Apply the seven §14.4 mutations to the CNC reference PLC program, run the original regression suite against each, and for every mutation record detected or explain why not — testing Workcell CI itself, not merely demonstrating YAML execution (§14.4).
- **Trace:** system_design §14.4; §14.3 (scenario suite); context 12 (mutation tests)
- **Inputs / prerequisites:** P9.01–P9.06; P7.27 (CNC reference program via the Gate 0 project) and P7.10–P7.19 (its §14.3 ten-scenario suite).
- **Steps:**
  1. Generate the seven §14.4 mutants (remove a machine-ready condition; reverse a comparison; modify a timeout; invert a permission output; remove a fault transition; accept a duplicate request; change a retained function-block state) through the P9.04 pipeline.
  2. Execute the original regression suite against each mutant on the pinned backend (P9.05 harness).
  3. For each mutant record: killed (by which test(s)) or survived with a written explanation (which assertion is missing, which signal is unobserved, which contract gap allows it).
  4. For each survived mutant, file a test-gap record: the missing assertion or contract addition that would kill it, owned as follow-up work — do not silently accept survival.
  5. Summarise: detection rate on the seven, with the per-mutant table as the evidence.
- **Deliverable / output:** `reference-mutation-run-001.md` — per-mutant table (mutant, operator, killed/survived, killing test(s) or explanation, test-gap record).
- **Acceptance criteria / exit check:**
  - [ ] All seven §14.4 mutants were generated through the pipeline and executed against the original suite.
  - [ ] Every mutant has a killed/survived disposition with evidence (killing test or written explanation).
  - [ ] Every survived mutant has a filed test-gap record.
  - [ ] No survived mutant is recorded as equivalent without the P9.03 two-reviewer argument.
  - [ ] The report states the detection rate with raw counts.
- **Owner role:** Test engineering
- **Dependencies:** P9.01–P9.06; P7.27; P7.10–P7.19
- **Verification method:** Independent re-run of two mutants; check the test-gap records exist for every survived mutant.
- **Risks / failure modes:** Survived mutants accepted without explanation (the suite looks stronger than it is); mutants generated by hand instead of through the pipeline. Mitigation: detect-or-explain rule + pipeline-only generation.

## P9.08 — Design coverage-guided selection (proposal, gated on the coverage source)

- **Objective:** Produce the design for coverage-guided selection (main.md §9 roadmap item 0.4) as a proposal that names its coverage source, its selection rule, and its validation bar — and does not build it until the coverage source is decided.
- **Trace:** main.md §9 (0.4 "coverage-guided selection"); system_design §15.1 (search-based comparison; coverage criteria); §17 (test coverage source open); context 14 (OQ-24)
- **Inputs / prerequisites:** The ISSRE 2023 coverage criteria (functional coverage + fault-detection criteria, §3.2); P5.02, P8.05 (backend capability records for coverage).
- **Steps:**
  1. State the design question: which coverage criterion (PLC-specific structural coverage per §3.2, or another named criterion) guides selection, and what the coverage source is for the frozen backend.
  2. Record OQ-24 as the gate: coverage availability and granularity vary by runtime; no coverage-guided selection may be implemented until the coverage source for the frozen backend is demonstrated by a toolchain capability test (§17).
  3. Define the proposed selection rule in words (not code): how coverage data ranks or filters tests, and what happens when coverage data is missing for a test or program unit (conservative fallback per §8.4 — expand scope, never silently omit).
  4. Define the validation bar: coverage-guided selection must be compared against groups A–D (§15.1) on the same corpus with the P9.12 metrics, and must not be adopted on coverage alone.
  5. Record what is explicitly NOT decided here: the coverage criterion, the source, and the selection rule are proposals; the decision belongs to the Gate 0/backend owner.
- **Deliverable / output:** `coverage-guided-selection-design.md` (proposal, versioned), with the OQ-24 gate stated on page one.
- **Acceptance criteria / exit check:**
  - [ ] The design names a candidate coverage criterion and its source in §3.2.
  - [ ] OQ-24 is recorded as the implementation gate, with the capability test it requires.
  - [ ] The missing-coverage rule is conservative fallback (§8.4), not silent omission.
  - [ ] The validation bar (A–D comparison on the same corpus with P9.12 metrics) is stated.
  - [ ] The document labels the criterion, source, and rule as proposals, not decisions.
- **Owner role:** Research + test engineering
- **Dependencies:** P5.02, P8.05. If no backend coverage capability is recorded, the design records that as the blocker.
- **Verification method:** Reviewer checks the OQ-24 gate is explicit and that no step in the design assumes coverage data exists.
- **Risks / failure modes:** Building coverage-guided selection on a coverage source the backend cannot supply; coverage treated as proof of fault detection. Mitigation: gate + A–D validation bar.

## P9.09 — Implement coverage measurement per backend capability (never assumed)

- **Objective:** Implement coverage measurement only for the coverage the frozen backend actually exposes, with an explicit per-test/per-unit coverage record — and report coverage as unavailable (not zero, not estimated) where the backend exposes none.
- **Trace:** system_design §15.2 (dependency-resolution coverage; unsupported-feature detection); §17 (test coverage source); context 14 (OQ-24)
- **Inputs / prerequisites:** P9.08; the toolchain capability test for coverage on the frozen backend — run in step 1 of this subtask (its result is produced here, not consumed from another subtask).
- **Steps:**
  1. Run the toolchain capability test for coverage on the frozen backend and record exactly what it exposes (criterion, granularity, API/format) — this result is the input, not an assumption.
  2. Implement measurement only for the exposed coverage; record the measurement procedure, the backend version, and the coverage criterion.
  3. Where the backend exposes no coverage, record coverage as UNAVAILABLE for those tests/units — never as 0% and never as an estimate.
  4. Record unsupported-feature detection (§15.2): any program construct the coverage measurement cannot see is listed as unsupported-for-coverage, and selection decisions depending on it fall back per §8.4.
  5. Validate the measurement on the reference program: coverage values are reproducible across two runs on the pinned backend.
- **Deliverable / output:** Coverage-measurement implementation plus a capability-test record and a per-unit coverage report on the reference program.
- **Acceptance criteria / exit check:**
  - [ ] The capability-test result is recorded before any measurement code.
  - [ ] Measurement covers only the exposed coverage; nothing is measured by assumption.
  - [ ] Unavailable coverage is recorded as UNAVAILABLE, never as 0% or an estimate.
  - [ ] Constructs invisible to coverage measurement are listed as unsupported-for-coverage.
  - [ ] Coverage values on the reference program reproduce across two pinned-backend runs.
- **Owner role:** Platform engineering + test engineering
- **Dependencies:** P9.08.
- **Verification method:** Re-run coverage measurement twice and diff; audit that no UNAVAILABLE cell carries a numeric value.
- **Risks / failure modes:** Coverage invented for constructs the backend cannot observe; 0% misread as "no coverage needed". Mitigation: capability-first rule + UNAVAILABLE discipline.

## P9.10 — Build the search-based selector reference (ISSRE 2023 method, comparison only)

- **Objective:** Build a search-based test selector following the ISSRE 2023 method as a comparison-group implementation — to benchmark against, not to ship as the product selector — with its scope limits recorded.
- **Trace:** system_design §3.2 (ISSRE 2023); §15.1 ("we can also compare an optimized search-based test selector, using the 2023 PLC study as a methodological reference"); context 05 §1
- **Inputs / prerequisites:** ISSRE 2023 paper (DOI 10.1109/ISSRE59848.2023.00040; RESEARCH.md R-P9-01): multi-objective search, 7 fitness-function combinations, NSGA-II vs Random Search baseline, functional coverage + fault-detection criteria, TIA Portal + PLCSIM Advanced execution.
- **Steps:**
  1. Implement the reference selector following the paper's method: existing test cases, functional-coverage and fault-detection fitness criteria, multi-objective search (NSGA-II as in the paper, or a named equivalent with the difference recorded), Random Search baseline.
  2. Record the paper's exact experimental scope alongside the implementation: 3 reactor-protection case studies, two 29-block cases (FFTD, FRTD), two mutant sets, FBD programs, TIA Portal simulation.
  3. Cite the precise result with its qualifications, never the rounded headline: FRTD first-order mutants, 8h 07m 44s → 44m 11s with fitness f7 (FDC + CCC + TET), same fault detection for FDC-based combinations only (context 05 §1). Do not cite "8 hours → 44 minutes" as the result.
  4. Label the implementation as a comparison-group reference (group E), not the product selector; the product selector remains dependency-based conservative selection (ADR-004, §18).
  5. Record the scope gap: the paper's FBD/reactor-protection setting differs from the Workcell CI CNC/ST setting; results on one do not transfer to the other without a fresh run.
- **Deliverable / output:** Search-based reference selector + method note with the paper's scope, precise result, and the comparison-only label.
- **Acceptance criteria / exit check:**
  - [ ] The selector follows the paper's method (existing cases, coverage + fault-detection fitness, multi-objective search, Random Search baseline).
  - [ ] The paper's scope (3 case studies, FBD, TIA Portal) is recorded with the implementation.
  - [ ] The precise figure (8h 07m 44s → 44m 11s, f7, FDC-based combinations only) is cited; the rounded headline is not used as the result.
  - [ ] The implementation is labelled comparison-only (group E), not the product selector.
  - [ ] The FBD/reactor vs CNC/ST scope gap is recorded.
- **Owner role:** Research + test engineering
- **Dependencies:** None (external input — the ISSRE 2023 paper text; verify access; if the paper text cannot be obtained, record that as a blocker and do not implement from secondary summaries)
- **Verification method:** Reviewer checks the method note against the paper's abstract/method section; spot-check one fitness combination against the paper.
- **Risks / failure modes:** Treating the paper's result as a Workcell CI result; shipping the reference selector as the product selector; citing the rounded figure. Mitigation: comparison-only label + precise citation + scope record.

## P9.11 — Build the comparison-group harness (A–D, plus E) — extends P8.18 with group E only

- **Objective:** Extend the Phase 8 harness (P8.18, groups A–D) with the P9.10 search-based group E — do not rebuild groups A–D — so one harness runs the same benchmark corpus through all five comparison groups under identical conditions, and differences are attributable to selection, not to setup.
- **Trace:** system_design §15.1; main.md §8 (five research questions; full vs random vs dependency-based vs coverage-/mutation-aware); context 13
- **Inputs / prerequisites:** P9.10; P8.18 (the Phase 8 harness — reused for groups A–D, not rebuilt); P3.14, P3.18, P3.19, P3.21, P3.22, P4.28 (the Phase 3/4 selection implementation, groups C and D); P8.21 corpus v1 as extended by P9.15 run #1 (the benchmark corpus).
- **Steps:**
  1. Reuse the P8.18 harness for groups A–D; implement group E (P9.10 search-based selector) on the same harness, so each group runs the same corpus, the same backend, the same environment profile, and the same test definitions; only the selection strategy differs.
  2. Define group B (random selection) precisely: comparable number of tests to the selected suite, uniform random choice, recorded seed (§11.1 random seed).
  3. Define group D precisely per §15.1: dependency analysis + external interfaces + configuration + conservative fallback — record which of those elements the current implementation actually has; missing elements are recorded as gaps, not assumed present.
  4. Run all groups on the same revision pair(s) and record per-group: executed tests, omitted tests with reasons, execution time, and the §8.5 result + scope for each run.
  5. Produce a comparison report that answers main.md §8's five research questions or marks each as unanswered with the reason.
- **Deliverable / output:** Extended comparison-group harness (P8.18 + group E) + first A–E comparison report on the extended corpus.
- **Acceptance criteria / exit check:**
  - [ ] All groups run the same corpus, backend, environment, and test definitions; only selection differs (groups A–D reused from the P8.18 harness; group E added here).
  - [ ] Group B's random procedure (count, distribution, seed) is defined and recorded per run.
  - [ ] Group D's four elements are each marked present or gap.
  - [ ] Every run records executed/omitted tests with reasons, time, and §8.5 result + scope.
  - [ ] The report answers or explicitly marks unanswered each of the five §8 research questions.
- **Owner role:** Test engineering + research
- **Dependencies:** P9.10, P8.18, P9.14/P9.15; P3.14, P3.18, P3.19, P3.21, P3.22, P4.28
- **Sequencing (v2, M-03):** complete P9.14/P9.15 before this subtask (corpus builder and run #1 are numbered later); work in dependency order, not ID order.
- **Verification method:** Re-run the harness on one revision pair and check all five groups executed; audit that group D's gap markings match the implementation.
- **Risks / failure modes:** Groups run under different conditions (comparison invalid); group D credited with elements it lacks; random selection without a recorded seed (unreproducible). Mitigation: identical-conditions rule + gap markings + seed.

## P9.12 — Implement the formal metrics (R_T, D_M, P_S, R_S) per P8.19's definitions and reconcile with main.md

- **Objective:** Implement P8.19's four §15.2 formal-metric definitions (do not redefine them) and reconcile them with main.md §8's seven named metrics, so no benchmark report conflates two different quantities.
- **Trace:** system_design §15.2; main.md §8; context 13 (metrics difference; OQ-33)
- **Inputs / prerequisites:** P9.06 (D_M); P9.11 (harness outputs); §15.2 formulas; context 13 metrics-difference note.
- **Steps:**
  1. Implement R_T = 1 − (T_selected / T_full) per P8.19 step 1, with both times measured on the same backend under equivalent conditions (§15.2).
  2. Implement D_M per P9.06 (including the zero-denominator rule).
  3. Implement P_S = TP / (TP + FP) and R_S = TP / (TP + FN), with labels from the independently established relevance set only (§15.2: "not labels generated by our own selection engine").
  4. Implement the seven additional §15.2 measures per P8.20's measurement definitions: change-impact analysis time; dependency-resolution coverage; unsupported-feature detection; false test omissions; test runtime overhead; repeatability across multiple executions; mutation detection across different change classes.
  5. Reconcile with main.md §8's seven metrics (test execution time; fault-detection recall; mutation score; change-impact precision; change-impact recall; analysis overhead; reproducibility): record both sets, state explicitly that main.md's change-impact precision/recall must NOT be equated with §15.2's selection precision/recall P_S/R_S (different quantities, different denominators), and state which set governs each report (context 13).
- **Deliverable / output:** Metrics implementation + `metrics-reconciliation.md` (both sets, the non-equation rule, governing set per report).
- **Acceptance criteria / exit check:**
  - [ ] R_T, D_M, P_S, R_S are implemented with P8.19's §15.2 definitions verbatim (no redefinition).
  - [ ] P_S/R_S labels come only from the independent relevance set (P9.13); no self-generated labels.
  - [ ] All seven additional §15.2 measures are implemented or explicitly marked unimplemented with the reason.
  - [ ] The reconciliation note states the main.md vs §15.2 non-equation rule and the governing set per report.
  - [ ] A report template cannot emit P_S/R_S without the relevance-set reference.
- **Owner role:** Research + test engineering
- **Dependencies:** P9.06, P8.19, P8.20, P9.11, P9.13.
- **Sequencing (v2, M-03):** complete P9.13 before this subtask (the ground-truth procedure is numbered later); work in dependency order, not ID order.
- **Verification method:** Hand-compute all four metrics on one harness run and compare with the implementation output; check the reconciliation note against context 13.
- **Risks / failure modes:** Precision/recall computed from the selector's own labels (circular); main.md and §15.2 metrics conflated; R_T computed across different backends. Mitigation: independent-labels rule + reconciliation note + same-backend rule.

## P9.13 — Define the ground-truth establishment procedure (independent relevance sets) — applies P8.23

- **Objective:** Apply P8.23's ground-truth procedure to define how the independently established set of tests relevant to each known change is produced — by construction, fault injection, or audited cross-tool consensus — so P_S/R_S have a legitimate denominator and the selector is never graded by its own output.
- **Trace:** system_design §15.2 (labels from an independently established set); §15.3 (Dantas ground-truth methodology as precedent); context 13; context 05 §2
- **Inputs / prerequisites:** P8.23 (ground-truth procedure — applied here, not redefined); the Dantas tripartite ground-truth discipline (construction / fault injection / audited cross-tool consensus) as the methodological precedent P8.23 already adopts.
- **Steps:**
  1. Apply P8.23's procedure (the §15.3 methods — construction, fault injection, audited cross-tool consensus — with the Dantas discipline as the precedent P8.23 adopts): every relevance verdict is established by construction (expert), fault injection, or audited cross-tool consensus — and the method used is recorded per verdict.
  2. Define the relevance-set record: change ID, test ID, relevant yes/no, method used, reviewer(s), and date; the record is created before the selector runs on that change.
  3. Prohibit self-labelling: no relevance verdict may be derived from the selector's own output, from coverage data the selector produced, or from a run of the system under test.
  4. Define the audit step: a second reviewer checks a sample of relevance verdicts against the change and the test definition; disagreements are resolved by a named procedure and recorded.
  5. Record the procedure's limit: relevance sets are valid only for the corpus revision and test-suite version they were built against; a new revision needs a new or re-validated set.
- **Deliverable / output:** `ground-truth-procedure.md` + the relevance-set record schema.
- **Acceptance criteria / exit check:**
  - [ ] Every relevance verdict carries one of the three methods (construction / fault injection / audited consensus) and the reviewer(s).
  - [ ] Relevance sets are created before the selector runs on that change.
  - [ ] Self-labelling is prohibited in writing, with the three prohibited sources named.
  - [ ] An audit step with a disagreement procedure is defined.
  - [ ] The validity limit (corpus revision + test-suite version) is stated.
- **Owner role:** Research
- **Dependencies:** P8.23.
- **Sequencing (v2, M-03):** complete this subtask before P9.12 (the metrics implementation needs the relevance-set record first); work in dependency order, not ID order.
- **Verification method:** Build one relevance set for one revision pair and audit it with a second reviewer; check no verdict cites selector output.
- **Risks / failure modes:** Selector-graded-by-itself (circular P_S/R_S); relevance sets reused across revisions. Mitigation: before-run rule + validity limit + audit.

## P9.14 — Build the controlled revision-pair corpus builder (§15.3 layout) on P8.21's corpus v1

- **Objective:** Build, on P8.21's corpus v1 (same §15.3 layout, same seven elements), the tooling that creates controlled revision pairs in the exact §15.3 layout, each pair carrying all seven required elements, so the benchmark corpus is a constructed artefact with known ground truth — not a collection of convenient projects.
- **Trace:** system_design §15.3 (benchmark dataset; revision-pair layout; seven elements); context 13 (corpus must be created; OQ-31)
- **Inputs / prerequisites:** P9.13; P8.21 corpus v1 (the builder's starting corpus — reused, not rebuilt); §15.3 layout (baseline/ + revision-001/ + revision-002/, each with changed-project, expected-impact.json, mutations.json).
- **Steps:**
  1. Implement the builder to emit the §15.3 layout exactly (the same layout P8.21's corpus v1 uses): `baseline/` (plc-project, contracts, tests, environment-profile) and each `revision-NNN/` (changed-project, expected-impact.json, mutations.json).
  2. Enforce the seven required elements per pair: (1) known original program; (2) controlled modification; (3) independently reviewed expected behaviour change; (4) test suite; (5) known mutations; (6) execution environment and runtime profile; (7) ground-truth records and the method used to establish them.
  3. Validate each emitted pair against a schema: missing element = invalid pair, rejected by the builder, never silently accepted.
  4. Record corpus versioning: corpus version, the revision-pair IDs it contains, the backend/environment profile each pair targets, and the ground-truth procedure version (P9.13).
  5. Record OQ-31 (who creates the corpus, against which runtime(s)) as the ownership question this builder does not answer by itself.
- **Deliverable / output:** Corpus builder + schema validator + corpus-version record format (compatible with P8.21 corpus v1 versioning).
- **Acceptance criteria / exit check:**
  - [ ] The builder emits the §15.3 layout exactly (directory and file names as specified — the same layout as P8.21 corpus v1).
  - [ ] All seven required elements are enforced; a pair missing one is rejected.
  - [ ] expected-impact.json is independently reviewed (reviewer recorded) before the pair is accepted.
  - [ ] Corpus versioning records version, pair IDs, target backend/profile, and ground-truth procedure version.
  - [ ] OQ-31 is recorded as open with an owner to be named.
- **Owner role:** Test engineering + research
- **Dependencies:** P8.21, P9.13.
- **Verification method:** Build one pair and validate it against the schema; delete one required element and confirm the builder rejects the pair.
- **Risks / failure modes:** Corpus assembled from unreviewed changes (ground truth unknown); layout drift from §15.3. Mitigation: schema enforcement + independent review of expected impact.

## P9.15 — Create corpus run #1: additional CNC revision pairs extending the P8.21 corpus v1 (blocked without the Gate 0 project)

- **Objective:** Create corpus run #1 — additional CNC revision pairs extending the P8.21 corpus v1, built with the P9.14 builder — or, if no authorised representative project exists, record the run as blocked and state exactly what is missing, rather than fabricating pairs from an unrepresentative program.
- **Trace:** system_design §15.3; §16 Gate 0 (authorised project sample); §14.3/§14.4; context 14 (OQ-30); context 12 (OQ-30)
- **Inputs / prerequisites:** P9.14; P8.21 corpus v1 (extended by this run); P7.27 (the Gate 0 authorised representative PLC project, if it exists); P7.10–P7.19 (the CNC reference program and its §14.3 ten-scenario suite).
- **Steps:**
  1. Check whether an authorised representative PLC project for CNC tending exists (OQ-30). If not, stop: record the run as BLOCKED, name the missing input (authorised project + authorisation), and do not proceed to step 2.
  2. If it exists, select controlled modifications from the §14.4 mutation set and from real change classes (signal change, FB change, timing change, configuration change), one per revision pair.
  3. For each pair, produce the seven §15.3 elements via the P9.14 builder, extending corpus v1 (P8.21), with expected-impact.json independently reviewed (P9.13 procedure).
  4. Include at least one revision pair per change class the corpus claims to cover; a change class with no pair is recorded as uncovered, not implied covered.
  5. Publish the updated corpus version record (P9.14 step 4 — corpus v1 + run #1) and hand it to P9.11/P9.29.
- **Deliverable / output:** Corpus run #1 (additional revision pairs extending P8.21 corpus v1 + updated version record) OR a blocking record naming the missing Gate 0 project.
- **Acceptance criteria / exit check:**
  - [ ] The OQ-30 existence check is recorded with its outcome.
  - [ ] If blocked: the blocking record names the missing input and no corpus is claimed to exist.
  - [ ] If built: every pair passed the P9.14 schema validation with all seven elements.
  - [ ] Every change class the corpus claims to cover has at least one pair; uncovered classes are listed.
  - [ ] The corpus version record is published and handed to P9.11/P9.29.
- **Owner role:** Test engineering + research
- **Dependencies:** P8.21, P9.14; P7.27 (the Gate 0 authorised project — the project itself is an external input; the record of it is P7.27's).
- **Verification method:** Inspect the OQ-30 check record; if built, re-validate every pair against the schema.
- **Risks / failure modes:** Corpus fabricated from an unrepresentative program and presented as a benchmark; change classes claimed without pairs. Mitigation: blocked-or-built rule + per-class pair requirement.

## P9.16 — Import the Dantas benchmark as parser/import conformance input (pinned release)

- **Objective:** Import the Dantas et al. 2026 benchmark as conformance input for the parser/importer — pinned to a specific arXiv version and Zenodo release — and record explicitly that it is NOT a regression-selection benchmark.
- **Trace:** system_design §3.3; §15.3 ("We should consider using it as a parser, import and verification conformance input. But it is not a ready-made benchmark for our regression-selection algorithm."); context 05 §2; context 13
- **Inputs / prerequisites:** Dantas et al. 2026, arXiv:2609.18994 (RESEARCH.md R-P9-02); Zenodo release pin (see steps); P2.02, P2.23 (the Workcell CI importer — Phase 2, not Phase 1/3).
- **Steps:**
  1. Pin the arXiv version (arXiv:2609.18994, submitted 17 Jul 2026 — manuscript: 50 programs, 83 variants) AND a Zenodo release v1.3.0 or later (never v1.2.0, per the 29 Oct 2026 notice on the v1.2.0 record; RESEARCH.md R-P9-02). Record the pin by record/DOI, not by version string alone.
  2. Import the pinned corpus through the Workcell CI importer and record per-program import verdicts: imported / rejected-with-reason / imported-with-divergence-noted.
  3. Record the known divergences the benchmark is designed to reveal: front-ends accepting different serialisations; timer semantics varying across tools (§3.3).
  4. State in the import record, in writing, that this corpus is parser/import/verification conformance input only and is NOT a regression-selection benchmark (§15.3 caveat).
  5. Do not cite "50 programs, 83 variants" as the current corpus size — the Zenodo corpus has grown (v1.5.2, 27 Nov 2026, record 24573176: 117 benchmarks / 186 variants, per RESEARCH.md R-P9-02); cite the pinned release's counts.
- **Deliverable / output:** Pinned-release record + Dantas import-verdict report (per-program verdicts + divergence notes).
- **Acceptance criteria / exit check:**
  - [ ] The pin names the arXiv version and a Zenodo release (v1.3.0 or later, never v1.2.0) by record/DOI.
  - [ ] Every imported program has a verdict (imported / rejected-with-reason / imported-with-divergence-noted).
  - [ ] Serialisation and timer-semantics divergences are recorded where found.
  - [ ] The record states the corpus is conformance input only, not a regression-selection benchmark.
  - [ ] No document cites "50 programs, 83 variants" as the current corpus size.
- **Owner role:** Platform engineering + test engineering
- **Dependencies:** P2.02, P2.23; Zenodo release availability (external — if the pinned release cannot be obtained, record that as a blocker)
- **Verification method:** Re-check the pin against arXiv and Zenodo at import time; audit five import verdicts against the importer log.
- **Risks / failure modes:** Using v1.2.0 (contains 58 LLM-generated benchmarks the manuscript excludes); citing stale corpus size; using the benchmark as a selection benchmark. Mitigation: pin rule + verdict report + explicit caveat.

## P9.17 — Record per-tool verdicts and semantic divergences from the Dantas import

- **Objective:** Turn the Dantas import into a per-tool semantic-divergence record (which front-ends accept which serialisations, which timer semantics each assumes), so the "never silently substitute an approximate runtime" principle (§3.3) has evidence behind it.
- **Trace:** system_design §3.3 ("The benchmark uses explicit per-tool verdicts and ground truth rather than assuming that the same serialized program executes identically everywhere."); §15.3; context 05 §2
- **Inputs / prerequisites:** P9.16 import verdicts; the Dantas ground-truth method (construction / fault injection / audited cross-tool consensus).
- **Steps:**
  1. For each program variant in the pinned corpus, record per-tool verdicts: which tools/front-ends accept it, which reject it, and the ground-truth verdict attached to it.
  2. Record timer-semantics divergences explicitly: which timer model each verdict assumes (scan-order, retained-state, timer/counter model — the semantics block the Zenodo releases carry per RESEARCH.md R-P9-02).
  3. Record serialisation divergences: which PLCopen XML serialisations each front-end accepts.
  4. Derive the Workcell CI consequence in writing: the importer must report unsupported/divergent constructs rather than silently normalising them (ADR-003, §18); any program whose semantics depend on a divergent construct is flagged UNSUPPORTED for that analysis, not approximated.
  5. Feed the divergence list into P9.02 (operator applicability) and P9.25 (fallback conditions).
- **Deliverable / output:** `dantas-per-tool-verdicts.md` — per-variant verdict table + divergence list + the importer consequence statement.
- **Acceptance criteria / exit check:**
  - [ ] Every variant in the pinned corpus has per-tool verdicts recorded.
  - [ ] Timer-semantics assumptions are recorded per verdict, not assumed uniform.
  - [ ] Serialisation divergences are recorded per front-end.
  - [ ] The importer consequence (report, don't normalise; flag UNSUPPORTED) is stated and handed to P9.02/P9.25.
  - [ ] No verdict is presented as if the same serialised program executes identically everywhere.
- **Owner role:** Platform engineering + research
- **Dependencies:** P9.16.
- **Verification method:** Cross-check five verdicts against the Dantas release's own evidence records; check the divergence list reaches P9.02 and P9.25.
- **Risks / failure modes:** Divergences noted but not carried into the importer (silent normalisation returns); timer assumptions unstated. Mitigation: explicit handover to P9.02/P9.25.

## P9.18 — Build the change-impact explanation generator

- **Objective:** Generate a human-readable explanation for every selection decision — why each test was selected and why each test was omitted — from the dependency graph and the change record, so selection is explainable, not a black box.
- **Trace:** main.md §9 (0.4 "change-impact explanations"); system_design §8.2 (analysis pipeline); §16 Gate 2 (explainable change-impact report); context 07/13
- **Inputs / prerequisites:** P3.04, P3.14 (Phase 3 dependency graph and impact report); P9.11 (selection records).
- **Steps:**
  1. Define the explanation record per run: change summary, affected symbols/program units, dependency paths from each change to each selected test, and the reason each omitted test was omitted (not affected / outside closure / explicitly excluded with reason).
  2. Require every omitted test to carry a reason; an omitted test with no reason is a defect in the explanation, not a valid omission.
  3. Include uncertainty in the explanation: where impact is uncertain, state the uncertainty and the conservative expansion applied (§8.4 fallback) — never present an uncertain omission as a confident one.
  4. Render explanations in the evidence bundle (§11.2 impact-analysis.json + selection.json) and in the human-readable report.
  5. Validate explanations on one revision pair: an independent reviewer can follow each explanation from the change to the test using only the explanation and the graph.
- **Deliverable / output:** Explanation generator + explanation record schema + validated explanations for one revision pair.
- **Acceptance criteria / exit check:**
  - [ ] Every selected test has a dependency-path explanation; every omitted test has an omission reason.
  - [ ] No omitted test lacks a reason.
  - [ ] Uncertain impact is stated with the conservative expansion applied.
  - [ ] Explanations are present in both the machine-readable bundle and the human report.
  - [ ] An independent reviewer can follow each explanation from change to test on the validated pair.
- **Owner role:** Platform engineering + test engineering
- **Dependencies:** P3.04, P3.14; P9.11
- **Verification method:** Independent-reviewer walkthrough on one revision pair; audit that every omitted test in one run carries a reason.
- **Risks / failure modes:** Explanations that restate the selection without the dependency path (unverifiable); uncertain omissions presented as confident. Mitigation: path-required rule + uncertainty statement.

## P9.19 — Build test-maintenance recommendations (recommendations only, human decides)

- **Objective:** Produce test-maintenance recommendations (stale, redundant, or never-killing tests; tests whose contracts drifted) as recommendations for a human to accept or reject — never as automatic deletion or modification of tests.
- **Trace:** main.md §9 (0.4 "test-maintenance recommendations"); system_design §18 ADR-008 (tests immutable and versioned); §11.1 (test-suite hash)
- **Inputs / prerequisites:** P9.05 mutation results (never-killing tests); P9.12 coverage/precision data; P4.22 (versioned test catalog).
- **Steps:**
  1. Define the recommendation types: stale (test covers a construct that no longer exists), redundant (test killed by no mutant no other test also kills — record with the evidence), never-killing (test kills no mutant in the P9.05 run), contract-drifted (test's contract changed since the test was written).
  2. Generate recommendations with evidence attached (mutant IDs, coverage data, contract diff) — a recommendation without evidence is not issued.
  3. Route every recommendation to a human reviewer; record accept / reject / defer with reason. No test is deleted, modified, or disabled by this phase.
  4. Record the versioning rule: any accepted change produces a new versioned test-suite hash (§11.1); the old suite remains reproducible.
  5. State the limit: a "redundant" recommendation is about the current mutant set and corpus only; it is not a claim the test can never detect a real fault.
- **Deliverable / output:** Test-maintenance recommendation report (recommendations + evidence + human dispositions).
- **Acceptance criteria / exit check:**
  - [ ] Each recommendation type is defined and each recommendation carries evidence.
  - [ ] Every recommendation has a human disposition (accept / reject / defer with reason).
  - [ ] No test was deleted, modified, or disabled by this phase.
  - [ ] Accepted changes produce a new versioned test-suite hash; the old suite is retained.
  - [ ] The "redundant" limit (current mutant set/corpus only) is stated.
- **Owner role:** Test engineering
- **Dependencies:** P9.05, P9.12; P4.22
- **Verification method:** Audit that every recommendation has evidence and a disposition; check the test catalog for unauthorised changes (hash comparison).
- **Risks / failure modes:** Automatic test deletion on a "redundant" label; redundancy claimed beyond the mutant set. Mitigation: human-decides rule + versioning + stated limit.

## P9.20 — Measure false omissions and dependency-resolution coverage

- **Objective:** Measure, for each benchmark run, how many tests the selector omitted that the independent relevance set says should have run (false omissions) and what fraction of dependencies the analysis actually resolved — the two honesty metrics for a selector.
- **Trace:** system_design §15.2 (false test omissions; dependency-resolution coverage); §15.4 (no missed impacted tests in the ground-truth revision set); context 13
- **Inputs / prerequisites:** P9.11 (harness runs); P9.13 (independent relevance sets).
- **Steps:**
  1. Define false omission: a test in the independent relevance set for a change that the selector omitted. Count false omissions per run and per change class.
  2. Define dependency-resolution coverage: resolved dependencies / (resolved + unresolved) for the change under test, with unresolved dependencies listed by cause (unsupported construct, ambiguous identity, unresolvable I/O mapping — §8.4 conditions).
  3. Report both metrics alongside P_S/R_S in every benchmark report; a report without false-omission counts is incomplete.
  4. Set the §15.4 bar in the report: the target is zero missed impacted tests in the defined ground-truth revision set — record met/not-met per run, and state that this is a benchmark acceptance target, not a proof of safety for all programs (§15.4).
  5. Feed unresolved-dependency causes back into P9.25 (fallback audit) and the Phase 3 impact analysis as known gaps.
- **Deliverable / output:** False-omission + dependency-resolution-coverage measurement in the benchmark report template.
- **Acceptance criteria / exit check:**
  - [ ] False omissions are defined against the independent relevance set and counted per run and per change class.
  - [ ] Dependency-resolution coverage is defined with unresolved causes listed (§8.4 conditions).
  - [ ] Every benchmark report carries both metrics alongside P_S/R_S.
  - [ ] The zero-missed-impacted-tests bar is reported as met/not-met per run, with the §15.4 caveat stated.
  - [ ] Unresolved causes are handed to P9.25 and Phase 3 as known gaps.
- **Owner role:** Research + test engineering
- **Dependencies:** P9.11, P9.13.
- **Verification method:** Hand-count false omissions on one run from the relevance set and compare with the implementation.
- **Risks / failure modes:** False omissions hidden by a relevance set built from selector output (circular — blocked by P9.13); unresolved dependencies unreported. Mitigation: independent-set rule + mandatory reporting.

## P9.21 — Define and run the repeatability protocol (seeds, pinned environment, N runs)

- **Objective:** Define and execute the repeatability protocol — same inputs, same pinned environment, same seeds, N runs — and report the variance, so "reproducible test selection" (§15.4) is measured, not asserted.
- **Trace:** system_design §15.2 (repeatability across multiple executions); §15.4 (reproducible test selection); §11.1 (random seed; toolchain/runtime identity); main.md §8 (reproducibility)
- **Inputs / prerequisites:** P9.11 (harness); P5.11, P5.29 (pinned environment record); §11.1 manifest fields.
- **Steps:**
  1. Define the protocol: N (minimum 3) runs of the same corpus + revision pair on the same pinned backend/environment, with recorded seeds (§11.1), toolchain/runtime/backend versions, and clock profile.
  2. Record per run: selected-test set, execution times, metric values (P9.12), and the §8.5 result + scope.
  3. Compare runs: selection sets must be identical for a deterministic selector; any difference is a repeatability defect with a recorded cause (nondeterministic ordering, time-dependent behaviour, unrecorded seed).
  4. Report variance for timing metrics (range and mean); state that timing variance does not imply selection variance.
  5. If the selector is nondeterministic by design (e.g. search-based group E), record the nondeterminism, the seed handling, and the distribution of outcomes across runs — never present one lucky run as the result.
- **Deliverable / output:** Repeatability protocol + repeatability report for the first benchmark run (N runs, variance, defects).
- **Acceptance criteria / exit check:**
  - [ ] The protocol states N (≥3), the pinned environment, and the recorded seeds/versions.
  - [ ] Per-run records carry selection sets, times, metrics, and §8.5 result + scope.
  - [ ] Deterministic-selector runs are compared set-for-set; any difference is a recorded defect.
  - [ ] Timing variance is reported as range + mean, distinguished from selection variance.
  - [ ] Nondeterministic selectors report distributions across runs, never a single run.
- **Owner role:** Test engineering
- **Dependencies:** P9.11; P5.11, P5.29
- **Verification method:** Execute the protocol on one revision pair and check the comparison step catches an injected ordering difference (test the test).
- **Risks / failure modes:** One run presented as reproducibility; timing variance mistaken for selection variance; unrecorded seeds. Mitigation: N-run rule + set comparison + seed recording.

## P9.22 — Account for analysis overhead vs execution savings (§15.4 question 3)

- **Objective:** Answer §15.4's third question — does the reduced test cost outweigh the analysis and orchestration overhead? — with measured numbers per benchmark run, including the overhead of mutation and coverage work itself.
- **Trace:** system_design §15.4 (question 3); §15.2 (change-impact analysis time; test runtime overhead); main.md §8 (analysis overhead)
- **Inputs / prerequisites:** P9.11 (harness times); P9.12 (R_T and overhead measures).
- **Steps:**
  1. Measure per run: full-suite time T_full, selected-suite time T_selected, change-impact analysis time, orchestration overhead (import, diff, graph, selection, evidence writing), and mutation/coverage overhead where it ran.
  2. Compute net saving: (T_full − T_selected) − (analysis + orchestration overhead); report it alongside R_T, not instead of it.
  3. Report the break-even condition: the suite size / change frequency at which selection stops paying, derived from the measured numbers — as a measured observation on this corpus, not a general claim.
  4. Record the case where selection does not pay (small suites, full suite cheaper — §17 "test-selection default" open decision) and state the recommended default for that case (FULL or PRIORITIZED_FULL per §8.3).
  5. Include the overhead numbers in every benchmark report; a report with R_T but no overhead accounting is incomplete.
- **Deliverable / output:** Overhead-accounting section in the benchmark report, with net-saving and break-even observations.
- **Acceptance criteria / exit check:**
  - [ ] All five time components are measured per run (T_full, T_selected, analysis, orchestration, mutation/coverage overhead).
  - [ ] Net saving is computed and reported alongside R_T.
  - [ ] A break-even observation is stated for the measured corpus.
  - [ ] The no-pay case is recorded with its recommended default (FULL / PRIORITIZED_FULL).
  - [ ] No benchmark report in this phase omits overhead accounting.
- **Owner role:** Research + test engineering
- **Dependencies:** P9.11, P9.12.
- **Verification method:** Recompute net saving by hand on one run; check the no-pay case is handled, not hidden.
- **Risks / failure modes:** R_T quoted as net saving (overhead ignored); break-even generalised beyond the corpus. Mitigation: net-saving rule + corpus-bound observations.

## P9.23 — Measure mutation detection across change classes

- **Objective:** Break down mutation detection (and D_M) by change class, so a selector that is strong on one class and blind on another cannot hide behind an aggregate score.
- **Trace:** system_design §15.2 (mutation detection across different change classes); §15.4; context 13
- **Inputs / prerequisites:** P9.05 (mutation runs); P9.12 (metrics); the change-class taxonomy from P9.15.
- **Steps:**
  1. Define the change classes used for the breakdown (at minimum: signal change, FB/program-unit change, timing change, configuration change — the P9.15 classes; add others only with definitions).
  2. For each class, report: mutants generated, detected by full suite, detected by selected suite, D_M per class (with the P9.06 zero-denominator rule applied per class), and false omissions per class (P9.20).
  3. Identify the weakest class per run and record it as a finding, with the suspected cause (missing operator, unresolvable dependency, coverage gap).
  4. State the aggregate limit: the overall D_M is the mean of nothing — report the per-class table alongside any aggregate; an aggregate without the per-class table is incomplete.
  5. Feed the weakest-class findings into the Phase 3/4 backlog as known gaps.
- **Deliverable / output:** Per-change-class mutation-detection table in the benchmark report.
- **Acceptance criteria / exit check:**
  - [ ] Every change class is defined; every class in the corpus has a row.
  - [ ] Per-class D_M is computed with the zero-denominator rule applied per class.
  - [ ] The weakest class per run is identified with a suspected cause.
  - [ ] No report presents an aggregate D_M without the per-class table.
  - [ ] Weakest-class findings are handed to the Phase 3/4 backlog.
- **Owner role:** Research + test engineering
- **Dependencies:** P9.05, P9.12, P9.15.
- **Verification method:** Recompute one class row by hand from the mutant records.
- **Risks / failure modes:** Aggregate score hiding a blind class; per-class D_M computed from a zero denominator. Mitigation: mandatory per-class table + per-class zero rule.

## P9.24 — Selection-mode interaction: advanced selectors must not silently become omission

- **Objective:** Define how the advanced selectors (coverage-guided P9.08, search-based P9.10) interact with the three §8.3 selection modes, and prove that no advanced selector can silently convert a PRIORITIZED_FULL run into an omission.
- **Trace:** system_design §8.3 (FULL / CONSERVATIVE_IMPACT / PRIORITIZED_FULL); §8.5 (result/scope distinction); §18 ADR-004/ADR-005
- **Inputs / prerequisites:** P9.08, P9.10; P3.21, P4.24 (the Phase 3/4 mode implementation — §8.3 modes and §8.5 result/scope semantics).
- **Steps:**
  1. State the mode rule: an advanced selector may rank or prioritise tests (PRIORITIZED_FULL) or propose a conservative closure (CONSERVATIVE_IMPACT); it may never omit a test outside the mode's contract.
  2. Define the PRIORITIZED_FULL invariant: the whole suite executes; ordering changes only. Any run labelled PRIORITIZED_FULL that omitted a test is a defect, and its §8.5 scope must be corrected to impacted (or the run re-executed).
  3. Define the CONSERVATIVE_IMPACT invariant for advanced selectors: the selected set must be a superset of the dependency-closure set (P9.11 group C) unless a named, reviewed exception is recorded with its justification.
  4. Test both invariants on one benchmark run per advanced selector; record the check results.
  5. Record the default: until an advanced selector is validated (P9.29/P9.30), the product default remains FULL (ADR-005) or PRIORITIZED_FULL (§8.3), never advanced selection.
- **Deliverable / output:** Selection-mode interaction note + invariant test records for each advanced selector.
- **Acceptance criteria / exit check:**
  - [ ] The mode rule (rank/prioritise or conservative closure; never silent omission) is stated.
  - [ ] The PRIORITIZED_FULL invariant (whole suite executes) is tested per advanced selector.
  - [ ] The CONSERVATIVE_IMPACT invariant (superset of dependency closure, or named exception) is tested per advanced selector.
  - [ ] The product default (FULL or PRIORITIZED_FULL until validation) is recorded.
  - [ ] Any invariant failure is a recorded defect, not a re-labelled run.
- **Owner role:** Test engineering + platform engineering
- **Dependencies:** P9.08, P9.10; P3.21, P4.24
- **Verification method:** Run one PRIORITIZED_FULL case per advanced selector and verify the executed-test count equals the available-test count; check the superset invariant on one CONSERVATIVE_IMPACT case.
- **Risks / failure modes:** Prioritisation silently dropping tests; advanced selector credited as conservative while selecting less than the closure. Mitigation: invariants + tests + default rule.

## P9.25 — Fallback audit: advanced selectors under the §8.4 conditions

- **Objective:** Audit that every advanced selector falls back to FULL under each §8.4 condition, with the fallback recorded in the run evidence — no advanced selector may produce a reduced suite when the analysis is incomplete.
- **Trace:** system_design §8.4 (fallback conditions); §8.5; §18 ADR-004; context 13
- **Inputs / prerequisites:** P9.08, P9.10, P9.17 (divergence list); the §8.4 condition list.
- **Steps:**
  1. Enumerate the §8.4 conditions verbatim: unsupported language construct; unresolved/ambiguous object identity; change to an unsupported FB or library; unknown dynamic call or alias; task-priority or execution-schedule change; change to timer or clock semantics; compiler or runtime version change; changed global structure with incomplete dependency information; unresolvable I/O mapping; importer or analysis-tool version not qualified for this project profile.
  2. For each condition, define the detection test (how the system recognises the condition) and the fallback action (FULL run + the condition recorded in selection.json).
  3. Test each condition with a constructed input (one per condition, or a named reason why a condition cannot be constructed — recorded, not skipped silently).
  4. Verify the fallback is recorded in the run's §8.5 scope (type: full, with the fallback reason) and that no reduced suite was produced for that run.
  5. Add the P9.17 divergence conditions (serialisation/timer divergences) as additional fallback triggers where they apply.
- **Deliverable / output:** Fallback-audit report: per-condition detection test, constructed input, fallback evidence.
- **Acceptance criteria / exit check:**
  - [ ] All ten §8.4 conditions are enumerated verbatim with a detection test and fallback action each.
  - [ ] Every condition has a constructed-input test or a recorded reason it cannot be constructed.
  - [ ] Every fallback run's §8.5 scope records type full with the fallback reason.
  - [ ] No fallback-tested run produced a reduced suite.
  - [ ] P9.17 divergence conditions are added as fallback triggers where they apply.
- **Owner role:** Test engineering
- **Dependencies:** P9.08, P9.10, P9.17.
- **Verification method:** Re-run two fallback conditions and check the scope record; audit the constructed inputs against the §8.4 list.
- **Risks / failure modes:** A fallback condition with no detection test (silent reduced suite); fallback recorded but a reduced suite still produced. Mitigation: per-condition tests + scope audit.

## P9.26 — Enforce result/scope discipline for advanced runs (never an unqualified PASS)

- **Objective:** Enforce the §8.5 result/scope discipline on every advanced-selector run: a partial execution that passes its selected tests is reported with its scope, never as an unqualified overall PASS.
- **Trace:** system_design §8.5 ("A partial test execution can pass its selected tests without establishing that every requirement in the project remains verified. We must never convert that into an unqualified overall PASS."); context 13
- **Inputs / prerequisites:** P9.11 (harness outputs); P9.24–P9.25.
- **Steps:**
  1. Implement the §8.5 scope record on every run: scope type (full | impacted | prioritized-full), executed_tests, available_tests, omitted_tests, selection_reason.
  2. Implement the result rule: PASS means the declared full test suite passed; a selected-suite run that passes its selected tests is reported as its §8.5 result with scope impacted (or prioritized-full), never as a bare PASS.
  3. Add the CI-interface check: the CI badge/status for a partial run must carry the scope (e.g. "PASS (impacted scope: 18/42)") — a bare green badge for a partial run is a defect.
  4. Test the discipline on one run per advanced selector: verify the report, the bundle, and the CI status all carry the scope.
  5. Record the Rothermel & Harrold caveat (§8.5): the formal safe-selection result depends on controlled regression testing and its assumptions — state which assumptions hold for this run and which do not.
- **Deliverable / output:** Result/scope enforcement in the harness + CI-status rule + discipline test records.
- **Acceptance criteria / exit check:**
  - [ ] Every run carries the full §8.5 scope record (type, executed, available, omitted, selection_reason).
  - [ ] No partial run is reported as a bare PASS in any report, bundle, or CI status.
  - [ ] The CI status for a partial run carries its scope.
  - [ ] The discipline is tested on one run per advanced selector.
  - [ ] The Rothermel & Harrold assumptions caveat is stated per run.
- **Owner role:** Platform engineering + test engineering
- **Dependencies:** P9.11, P9.24, P9.25.
- **Verification method:** Inspect one report + bundle + CI status per advanced selector; grep reports for bare "PASS" without scope.
- **Risks / failure modes:** A partial PASS presented as full verification; CI badge hiding scope. Mitigation: scope-carrying rule in all three surfaces + tests.

## P9.27 — Record the AI/LLM boundary for advanced intelligence (ADR-010)

- **Objective:** Record, for every "advanced intelligence" feature in this phase, what an LLM or other AI component may and may not do — AI stays outside the trusted execution path and never invents the assertions that decide correctness.
- **Trace:** system_design §18 ADR-010 (AI is optional and outside the trusted execution path); main.md §2 (do not make an LLM the central testing mechanism; AI may assist with test drafting but must not invent assertions); context 05 §3 (LLM position)
- **Inputs / prerequisites:** P9.08–P9.10, P9.18–P9.19 (the features an AI could touch).
- **Steps:**
  1. For each advanced feature, record whether any AI/LLM component is involved; if none, record "no AI component" explicitly.
  2. For any AI-assisted drafting (test drafts, explanation wording, recommendation text), require independent human review before the draft becomes a test, an assertion, or a recommendation — record the review step.
  3. Prohibit AI-generated expected results from entering the trusted path without qualified review (main.md §6 exclusion: "No AI-generated expected results accepted without qualified review").
  4. Record the STMutants LLM finding as context, not as a Workcell CI result: in that study three LLMs achieved 86.1% / 94.4% / 86.1% mutation-detection accuracy on 108 ST mutants (RESEARCH.md R-P9-03) — do not present those figures as Workcell CI performance.
  5. State the design consequence: deterministic core, independently defined expected behaviour (main.md §2); any AI feature that cannot meet that bar is out of scope for v0.1.
- **Deliverable / output:** `ai-boundary-note.md` — per-feature AI involvement table + review requirements + prohibitions.
- **Acceptance criteria / exit check:**
  - [ ] Every advanced feature has an AI-involvement entry (including "no AI component").
  - [ ] Every AI-assisted draft requires recorded human review before becoming a test/assertion/recommendation.
  - [ ] AI-generated expected results without qualified review are prohibited in writing.
  - [ ] The STMutants LLM figures are cited as that study's results, not Workcell CI's.
  - [ ] The deterministic-core rule (main.md §2) is stated as the bar for any AI feature.
- **Owner role:** Research + platform engineering
- **Dependencies:** P9.08–P9.10, P9.18, P9.19.
- **Verification method:** Audit the feature list against the AI table (no feature unlisted); check one AI-assisted draft for its review record.
- **Risks / failure modes:** LLM-drafted assertions entering the suite unreviewed; LLM benchmark figures quoted as product performance. Mitigation: review gate + per-feature table.

## P9.28 — Build the benchmark-report template (metrics, corpus, limits, no speedup claims)

- **Objective:** Build the single benchmark-report template every Phase 9 run must use, carrying metrics with counts, corpus and backend identity, ground-truth method, and stated limits — and structurally incapable of emitting an arbitrary speedup claim.
- **Trace:** system_design §15.4 ("I would not set an arbitrary claim such as '70% faster testing.'"); §15.2; §11.1–§11.2; context 13 (what must NOT be claimed)
- **Inputs / prerequisites:** P9.06, P9.12, P9.20–P9.23, P9.26.
- **Steps:**
  1. Define the mandatory report sections: corpus (version, pairs, change classes), backend/environment (identity, versions), ground-truth method (P9.13, applying P8.23), groups run (A–E), metrics with absolute counts (R_T, D_M, P_S, R_S, per-class table, false omissions, dependency-resolution coverage, overhead accounting, repeatability), §8.5 result + scope per run, limitations.
  2. Include the required caveats as fixed text: D_M does not prove either suite detects all possible defects (§15.2); §15.4 targets are benchmark acceptance targets, not proofs of safety for all programs; reduced-suite passing does not prove unselected tests safe (main.md §8).
  3. Exclude any speedup-target field: the template has no field for a target percentage and no "faster" headline; savings are reported as measured R_T with counts and conditions.
  4. Require the report to answer §15.4's three questions (does dependency analysis identify affected tests for the supported change classes? does selection retain mutation-detection capability relative to the full suite? does reduced cost outweigh overhead?) or mark each unanswered with the reason.
  5. Version the template; every report records the template version it was produced with.
- **Deliverable / output:** `benchmark-report-template.md` (versioned) with fixed caveat text and mandatory sections.
- **Acceptance criteria / exit check:**
  - [ ] All mandatory sections are present (corpus, backend, ground-truth method, groups, metrics with counts, per-class table, overhead, repeatability, result + scope, limitations).
  - [ ] The three fixed caveats (D_M, §15.4 targets, reduced-suite passing) appear in every report.
  - [ ] The template has no speedup-target or "faster" headline field.
  - [ ] The template requires §15.4's three questions to be answered or marked unanswered.
  - [ ] Every report records its template version.
- **Owner role:** Research + test engineering
- **Dependencies:** P9.06, P9.12, P9.20–P9.23, P9.26.
- **Verification method:** Generate one report from the template and check every mandatory section and caveat is present; confirm no speedup-target field exists.
- **Risks / failure modes:** A report that quotes R_T without counts or conditions; a "70% faster" style claim re-entering through a headline field. Mitigation: mandatory sections + fixed caveats + no-target-field rule.

## P9.29 — Run the first benchmark on the created corpus (groups A–E, §15.4 questions)

- **Objective:** Execute the first full benchmark run on the P8.21 corpus v1 as extended by P9.15 run #1, through groups A–E, and produce the P9.28 report — or record precisely why the run cannot happen yet (corpus blocked, backend unqualified, or ground truth missing). This run extends the Phase 8 benchmark evidence (P8.18–P8.20 values in the P8.28 draft / P8.33 final pack); it does not re-run the Gate 5 evaluation.
- **Trace:** system_design §15.1–§15.4; §16 Gate 5 (baseline comparisons, controlled mutations, reproducibility tests); context 13 (FLAG: §15.4 targets presuppose the §15.3 corpus)
- **Inputs / prerequisites:** P9.11–P9.15, P9.20–P9.23, P9.28; the corpus (or its blocking record).
- **Steps:**
  1. Check preconditions: corpus exists (P8.21 corpus v1 extended by P9.15 run #1, not blocked), ground-truth relevance sets exist (P9.13), backend is the pinned one. If any precondition fails, record the run as NOT RUN with the missing precondition named — do not run a partial benchmark and present it as the first benchmark.
  2. Run groups A–E on every revision pair in the corpus (P9.11 harness) with the repeatability protocol (P9.21, N≥3).
  3. Compute all P9.12 metrics, per-class tables (P9.23), false omissions (P9.20), and overhead accounting (P9.22).
  4. Produce the P9.28 report answering §15.4's three questions or marking each unanswered.
  5. Record the §15.4 aims as met/not-met per aim (no missed impacted tests in the ground-truth revision set; no false PASS when execution/analysis is incomplete; reproducible test selection; documented unsupported constructs; demonstrated execution-time savings on at least some nontrivial suites) — with evidence per aim.
- **Deliverable / output:** First benchmark report (P9.28 template) + the §15.4 aims table (met/not-met with evidence).
- **Acceptance criteria / exit check:**
  - [ ] Preconditions are checked and recorded; if not met, the run is recorded as NOT RUN with the missing precondition.
  - [ ] If run: all groups A–E ran on every corpus revision pair with N≥3 repeatability.
  - [ ] All P9.12 metrics, per-class tables, false omissions, and overhead accounting are present.
  - [ ] §15.4's three questions are answered or marked unanswered with reasons.
  - [ ] All five §15.4 aims are marked met/not-met with evidence.
- **Owner role:** Research + test engineering
- **Dependencies:** P9.11–P9.15, P9.20–P9.23, P9.28.
- **Verification method:** Independent re-computation of one metric set from the raw run data; check the aims table against the report evidence.
- **Risks / failure modes:** A partial run presented as the first benchmark; §15.4 aims claimed met before the corpus exists (context 13 FLAG). Mitigation: precondition gate + aims table with evidence.

## P9.30 — Independent review of the benchmark run (reviewer independent of the implementers)

- **Objective:** Obtain an independent review of the P9.29 benchmark run by a reviewer who did not implement the selector, the corpus, or the metrics — applying §15's opening warning that a selection system can accidentally appear effective because the tests are weak or the mutants unrepresentative.
- **Trace:** system_design §15 (opening: "A test-selection system can accidentally appear effective simply because the generated tests are weak or the injected mutations do not represent meaningful failures. We need independent evaluation."); §16 Gate 5 (external engineering review); context 13
- **Inputs / prerequisites:** P9.29 report; P9.15 (the corpus run #1, extending P8.21); P9.13 (relevance-set procedure — the sets built during the P9.29 run); P9.20–P9.23 (mutant records).
- **Steps:**
  1. Appoint a reviewer independent of the selector/corpus/metrics implementers; record the reviewer's name and independence basis.
  2. The reviewer checks: are the tests weak (do they assert little)? are the mutants representative of meaningful failures (or trivially detectable)? is the ground truth independent of the selector (P9.13)? are the metrics computed correctly (P9.12)? are the §15.4 aims honestly marked?
  3. The reviewer records findings by severity (Critical / High / Medium / Low, per the FlexCore template convention) with the exact report section each finding patches.
  4. Critical or High findings block the Phase 9 exit gate (P9.31) until fixed or explicitly deferred with a recorded reason and owner.
  5. Record the review as a review iteration (findings + applied-vs-deferred log), following the FlexCore `_iterations/` pattern adapted to this ledger (recorded in the phase folder, not in a shared location this phase does not own).
- **Deliverable / output:** Independent-review record (reviewer, independence basis, findings by severity, applied-vs-deferred log).
- **Acceptance criteria / exit check:**
  - [ ] The reviewer is named with an independence basis; the reviewer did not implement the selector, corpus, or metrics.
  - [ ] The review covers test weakness, mutant representativeness, ground-truth independence, metric correctness, and aims honesty.
  - [ ] Findings are recorded by severity with the exact section each patches.
  - [ ] Critical/High findings block the exit gate until fixed or deferred with reason + owner.
  - [ ] The review iteration record (findings + applied-vs-deferred log) exists.
- **Owner role:** Independent reviewer (external to the implementing team where possible)
- **Dependencies:** P9.29.
- **Verification method:** Check the reviewer's independence basis against the implementation record; confirm every Critical/High finding has a fix or a deferral record.
- **Risks / failure modes:** Self-review (implementer reviewing their own selector); findings recorded without severity or patch target; Critical findings waved through. Mitigation: independence requirement + severity + gate block.

## P9.31 — Phase 9 exit-gate self-check against the §15.4 aims

- **Objective:** Run the Phase 9 exit-gate check: each §15.4 aim is met or not-met with evidence, each P9.30 finding is closed or deferred, and the phase's open questions are carried forward by ID — the gate passes only on evidence, not on completion of subtask count.
- **Trace:** system_design §15.4; §16 Gate 5; context 13; context 14 (OQ register)
- **Inputs / prerequisites:** P9.29 report; P9.30 review record; CHECKLIST.md for this phase.
- **Steps:**
  1. Complete CHECKLIST.md with evidence per item, except the handover box (P9.32), which the handover subtask evidences after the gate (evidence location named and inspected).
  2. Verify each §15.4 aim (P9.29 step 5) against its evidence; any aim marked met without evidence is corrected to not-met.
  3. Verify every P9.30 Critical/High finding is fixed or deferred with reason + owner.
  4. List the open questions this phase leaves open (OQ-24 coverage source, OQ-31 corpus ownership, OQ-32 D_M rule if not adopted, OQ-33 metric reconciliation if not adopted, OQ-15 Dantas pinning, OQ-23 first backend) with their current status, and carry them into the P9.32 handover.
  5. Record the gate verdict: PASS (every checklist item except the handover box evidenced) or NOT MET (items listed with the missing evidence). A partial gate is recorded as NOT MET with the open items named.
- **Deliverable / output:** Completed CHECKLIST.md (every item except the handover box, which P9.32 evidences) + exit-gate record (verdict + evidence per aim + open-question carry-forward).
- **Acceptance criteria / exit check:**
  - [ ] CHECKLIST.md is complete with evidence per item, except the handover box (P9.32), which the handover subtask evidences.
  - [ ] Every §15.4 aim has a met/not-met verdict backed by evidence.
  - [ ] Every Critical/High review finding is fixed or deferred with reason + owner.
  - [ ] Open questions are listed by ID with status and carried into the handover.
  - [ ] The gate verdict is PASS or NOT MET with the open items named.
- **Owner role:** Phase lead
- **Dependencies:** P9.29, P9.30.
- **Sequencing (v5, M-01 it-04):** the P9.32 handover box is the one CHECKLIST item this subtask does NOT evidence: P9.32 consumes the exit-gate record this subtask produces, so adding P9.32 to the Dependencies would create a genuine cycle; P9.32 evidences its own box as its final act (see P9.32 step 6).
- **Verification method:** Re-inspect one evidence item per checklist section; confirm the gate verdict matches the checklist state.
- **Risks / failure modes:** Gate passed on subtask count instead of evidence; aims marked met without evidence. Mitigation: evidence-per-item rule + verdict tied to checklist state.

## P9.32 — Handover to Phase 10 (pilot verification + release hardening)

- **Objective:** Hand over Phase 9 to Phase 10 with a complete handover pack: corpus, metrics, benchmark report, review record, and the open-question register — so Phase 10's pilot verification starts from evidenced outputs, not from claims.
- **Trace:** system_design §15–§16 (Gate 5 consumes the verification methodology); context 13; context 14
- **Inputs / prerequisites:** P9.01–P9.31 outputs; CHECKLIST.md; the P9.31 exit-gate record.
- **Steps:**
  1. Assemble the handover pack: mutation-operator catalogue (P9.01–P9.02), screening procedure (P9.03), mutant-generation and execution logs (P9.04–P9.05), metric definitions (P9.06, P9.12), reference-mutation run (P9.07), coverage/search designs (P9.08–P9.10), harness + comparison report (P9.11), ground-truth procedure + relevance sets (P9.13), corpus builder (P9.14) + corpus v1 (P8.21) extended by run #1 (P9.15), or blocking record, Dantas import + verdicts (P9.16–P9.17), explanations + maintenance recommendations (P9.18–P9.19), benchmark report (P9.28–P9.29), independent-review record (P9.30), exit-gate record (P9.31).
  2. List every item that is NOT handed over because it is blocked, missing, or not-met, with the reason and the owner who must resolve it.
  3. Carry forward the open questions by ID (P9.31 step 4) with status.
  4. State the handover condition: Phase 10 may start its verification work on the handed-over evidence; it must not treat a NOT MET exit gate as a pass, and must re-verify the handed-over versions against primary sources at the time of use.
  5. Record the handover (date, from-role, to-role, pack location, gate verdict).
  6. Evidence the handover's own CHECKLIST box (P9.32) with the handover record as its final act — this is the one box the exit-gate subtask (P9.31) could not evidence, because the handover runs after the gate.
- **Deliverable / output:** `handover-phase-10.md` (pack inventory + blocked/missing list + open questions + gate verdict + signatures).
- **Acceptance criteria / exit check:**
  - [ ] Every P9.01–P9.31 output is listed as handed over or explicitly missing/blocked with reason + owner.
  - [ ] Open questions are carried forward by ID with status.
  - [ ] The handover states the NOT MET gate condition (if applicable) and the re-verification requirement.
  - [ ] The handover record carries date, roles, pack location, and gate verdict.
  - [ ] No Phase 9 output is described as final, certified, or complete beyond what its evidence supports.
- **Owner role:** Phase lead
- **Dependencies:** P9.01–P9.31.
- **Verification method:** Inventory check: every P9 subtask deliverable appears in the pack or in the missing list; confirm the gate verdict matches P9.31; confirm the handover's own CHECKLIST box (P9.32) is evidenced with the handover record as its final act (step 6).
- **Risks / failure modes:** Handover that omits blocked items (Phase 10 assumes they exist); a NOT MET gate presented as a pass. Mitigation: complete inventory + explicit missing list + verdict carried verbatim.
