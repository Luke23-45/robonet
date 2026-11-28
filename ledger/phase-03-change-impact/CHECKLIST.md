# CHECKLIST — Phase 3: Change-Impact Analysis and Dependency Graph (Gate 2 exit gate)

Exit gate (system_design §16 Gate 2, weeks 5–6): *structured diffs, variable
dependencies, call relationships, POU relationships, and a conservative impact
graph are implemented; deliverable is an explainable change-impact report.*

Each item needs **evidence** (a named artefact + location), not assertion.
Tick an item only when the evidence exists and is linked. All boxes are
unchecked (`- [ ]`) at creation.

## Graph schema and construction

- [ ] Dependency-graph schema exists with all nine §7.2 node types and all eight §7.2 relationship types, plus the §7.2 worked example — Evidence: graph-schema note (P3.01)
- [ ] Edge-provenance record exists (six §7.2 fields) with the confidence warning and the origin-unknown rule — Evidence: graph-schema note (P3.02)
- [ ] Analysis-version scheme exists, distinct from the product version; the `analysis_version: 0.1` conflation is recorded as resolved or OPEN with owner; the confidence scale is decided (defined scale, or field removed with rationale) — Evidence: analysis-versioning decision record (P3.03)
- [ ] Graph-construction specification exists: §7.1 entities as inputs, per-node provenance, unsupported-construct skip list, per-revision versioning — Evidence: graph-construction specification (P3.04)
- [ ] Extraction rules exist for data dependencies (reads and writes), stating unresolved handling — Evidence: extraction rules (P3.05)
- [ ] Extraction rules exist for control dependencies, stating unresolved handling — Evidence: extraction rules (P3.06)
- [ ] Extraction rules exist for the call graph, including function-block instances and retained state, stating unresolved handling — Evidence: extraction rules (P3.07)
- [ ] Extraction rules exist for task and scheduling dependencies, stating unresolved handling — Evidence: extraction rules (P3.08)
- [ ] Extraction rules exist for I/O mapping and external-interface dependencies, stating unresolved handling — Evidence: extraction rules (P3.09)
- [ ] Extraction rules exist for contract/test edges (Implements contract, Exercises, Asserts), stating unresolved handling — PLACEHOLDER until re-executed against frozen P4.01/P4.11 (H-03) — Evidence: extraction rules (P3.10)

## Change analysis

- [ ] Identity-resolution rules exist: §7.1 rule reproduced, resolution procedure + evidence standard defined, unresolved-identity record + fallback propagation defined, rename handling stated — Evidence: identity rules (P3.11)
- [ ] Change-set specification exists covering all ten §8.1 input classes, with the uncompared-class rule and the timer/priority/mapping warning — Evidence: change-set specification (P3.12)
- [ ] Direct-change identification rules exist, including FB-type-to-instances propagation and the standalone direct-change list — Evidence: direct-change rules (P3.13)
- [ ] Impact-closure specification exists: transitive reachability over the §7.2 edge types, §7.3 example worked (3 FBs, 2 outputs, 4 tests all reached), determinism + algorithm-version recording, per-test reachability paths — Evidence: closure specification (P3.14)
- [ ] Closure-expansion rules exist for all eight §7.3 unresolved-dependency cases, each stating expansion or full-suite fallback, with the unbounded-expansion fallback — Evidence: expansion table (P3.15)

## Theory basis (with limits recorded)

- [ ] Slicing-basis note exists with the verified Weiser 1984 citation, the criterion mapping, the sequential-program limit, and the no-safety-proof statement — Evidence: slicing note (P3.16)
- [ ] Rothermel & Harrold qualification note exists with the verified 1997 citation, the safety result + conditions, the controlled-regression qualification, and the paraphrase warning — Evidence: qualification note (P3.17)
- [ ] DES note exists with the verified Ramadge & Wonham 1987 citation, the §5.2 example flagged illustrative, and the three-way state-model inconsistency recorded (OQ-21) — Evidence: DES note (P3.28)
- [ ] Petri-net scope note exists with the verified Murata 1989 citation and the later-component scope (§5.3) — Evidence: scope note (P3.29)
- [ ] Timing-constraint note exists with the verified Alur & Dill 1994 citation, the four §5.4 examples, the two-forms-of-time rule, and the timer/clock fallback consequence — Evidence: timing note (P3.30)

## Selection, results, metrics

- [ ] Contract-mapping and test-mapping rules exist, with per-test selection reasons and the unmapped-test default — Evidence: mapping rules (P3.18–P3.19)
- [ ] Completeness-check specification exists with per-item evidence and the complete/incomplete outcomes — Evidence: completeness specification (P3.20)
- [ ] Selection-modes specification exists reproducing the §8.3 table, with the scope-choice rule and the pre-validation default — Evidence: modes specification (P3.21)
- [ ] Fallback-conditions specification exists listing all ten §8.4 conditions, with the fallback procedure and the per-run fallback audit entry — Evidence: fallback specification (P3.22)
- [ ] Result/scope contract exists: all six §8.5 values with meanings, all five scope fields, the 18/42/24 illustrative flag, and the scope-on-every-result rule — Evidence: result/scope contract (P3.23)
- [ ] CI-interface reporting rules exist: the never-unqualified-PASS rule, the scoped reporting form, the full-verification gate check, and the reduced-time prohibition — Evidence: CI reporting rules (P3.24)
- [ ] Metrics definitions exist: all four §15.2 formulas with conditions, the D_M caveat, the independent ground-truth rule, and the seven additional measures — Evidence: metrics note (P3.25)
- [ ] D_M zero-denominator rule exists (undefined, not 1 or 0; full-suite count shown; no retention claim on zero detections) — Evidence: D_M rule (P3.26)
- [ ] Metric-reconciliation note exists (both sets listed; precision/recall non-equivalence; authoritative set named) — Evidence: reconciliation note (P3.27)
- [ ] Mutation-operator set exists (six §5.6 operators + §14.4 CNC operators, language/runtime constraint, per-change-class D_M reporting) — Evidence: mutation-operator set (P3.31)

## Handover and gate

- [ ] Handover pack index lists every P3.01–P3.31 deliverable with location + status; Phase 4 entry condition stated; inherited open questions listed with owning phases; must-not-assume list present — Evidence: handover pack (P3.32)
- [ ] Exit-gate review held: an explainable change-impact report can be produced for a controlled change (worked §7.2/§7.3 examples); outcome (pass / pass with conditions / fail) recorded with conditions or blocking items; dissent recorded — Evidence: ______________________ (review record; NOT HELD at ledger creation — requires human reviewers)
