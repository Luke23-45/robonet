# CONTEXT — Phase 3: Change-Impact Analysis and Dependency Graph

## Background

Workcell CI is a change-aware regression-testing framework for PLC-controlled manufacturing systems, initially focused on robot-cell coordination (main.md §3). Its most technically important algorithm is change-impact analysis and test selection (system_design §8): when an engineer changes an industrial control program, the system must determine which existing tests are affected, select the smallest defensible regression suite, and provide evidence — without silently omitting a test because its dependency could not be understood.

Phase 3 is system_design §16 Gate 2 (Dependency and change analysis, weeks 5–6): structured diffs, variable dependencies, call relationships, POU relationships, and a conservative impact graph, delivering an explainable change-impact report. It is the middle of the change-to-evidence prototype (system_design §20): one PLC project revision, its modified revision, a known test suite, and a supported execution environment, producing a structured diff, an explainable dependency/impact graph, and a conservative test-selection decision.

## Key design sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §5.1 | Slicing; Rothermel & Harrold; the conservative first principle |
| system_design §5.2 | Discrete-event systems; the illustrative CNC state example (not a protocol) |
| system_design §5.3 | Petri nets — later component, not a v0.1 engine |
| system_design §5.4 | Timed automata; two forms of time |
| system_design §5.5 | Temporal logic; the six operators are the design's invention, not Lamport's (Phase 4 owns the operator set; Phase 3 records the timing consequence) |
| system_design §5.6 | Mutation testing; the six operators + the central-measurement position |
| system_design §6.2 | Module boundaries: `change-engine`, `dependency-engine`, `selection-engine` and their must-nots |
| system_design §6.3 | Source model vs runtime model; runtime configuration is not optional metadata |
| system_design §7.1 | Main entities; the identity rule |
| system_design §7.2 | Dependency graph: node/edge types, edge provenance, the `analysis_version: 0.1` conflation flag |
| system_design §7.3 | Graph closure; "An unknown dependency is not an absent dependency" |
| system_design §8.1 | Ten input classes for change analysis |
| system_design §8.2 | Eight-step pipeline (prose; the diagram is a destroyed artefact, reconstructed in context 07 — cite the prose steps) |
| system_design §8.3 | Three selection modes |
| system_design §8.4 | Ten fallback conditions |
| system_design §8.5 | Result vs scope; the never-unqualified-PASS rule; the 18/42/24 numbers are illustrative |
| system_design §15.2 | Formal metrics R_T, D_M, P_S, R_S + seven additional measures; D_M zero-denominator flag |
| system_design §16 Gate 2 | This phase's gate and deliverable |
| system_design §18 ADR-003/004/005 | Proposed ADRs this phase consumes |
| main.md §3 | Worked CNC loading example; the conservative-fallback requirement |
| main.md §8 | Research questions and the seven metrics (do not equate with §15.2) |
| context 02 | The six foundations, with attribution flags (operators ≠ Lamport; "uncontrolled circumstances" is a paraphrase) |
| context 07 | Data model and selection (the §8.2 flowchart reconstruction; the §7.2/§8.5 flags) |
| context 13 | Verification and benchmarks (metric reconciliation; D_M flag; corpus must still be created) |
| context 14 | OQ-06/07, OQ-18/19, OQ-32/33 register |

## Terminology

- **Dependency graph:** the typed graph of §7.2 (nodes: Project, POU, FB instance, Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test; edges: Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts).
- **Impact closure:** the transitive reachability set from directly changed objects (§7.3, §8.2 step 4).
- **Direct change:** an object in the change set that is changed, added, or removed (§8.2 step 3).
- **Conservative selection:** uncertainty expands the selected suite; never reduces it (§5.1).
- **Fallback:** defaulting to the full suite when any §8.4 condition fires.
- **Result vs scope:** the outcome (`PASS`/`FAIL`/`INCONCLUSIVE`/`UNSUPPORTED`/`ERROR`/`CANCELLED`) vs the execution scope (`full` | `impacted` | `prioritized-full` + counts) (§8.5).
- **Controlled regression testing:** the setting in which Rothermel & Harrold's safety result is proven; PLC change-impact analysis is not that setting as-is (context 02).
- **Analysis version:** the version of the analysis rules (P3.03) — distinct from the product version; §7.2's `analysis_version: 0.1` is a conflation, not a version.
- **Ground truth (for P_S/R_S):** an independently established relevance set (construction, fault injection, or audited cross-tool consensus) — never labels from the selector under test (§15.2).

## Constraints

- Conservative fallback everywhere; a partial run must never become an unqualified PASS.
- Results are exactly the six §8.5 values, each with a scope record.
- No safety/certification claims; no "CellGuard" name; no universal vendor-neutrality claim; no claim that reduced test time proves unselected tests safe.
- No subtask without a trace to a real section (main.md § / system_design § / context file+section).
- The §8.2 flowchart in context 07 is reconstructed from prose, not a recovered original — cite the eight prose steps.
- The §8.5 scope numbers (18/42/24) are illustrative, not measured.
- The §5.2 CNC state example, the §9.1 five-state list, and the §14.2 ten-row table disagree — NO CANONICAL STATE MACHINE exists (OQ-21).

## Prior-phase outputs consumed

- Ingestion phase (not this ledger's scope): normalized project model, supported-subset record, project fingerprints, comparable project snapshots. If any is missing, the affected subtask records the missing input and does not invent it.
- Phase 4 (later): contract schema (P4.01) and test-scenario format (P4.11) — P3.10 does NOT consume them at Phase 3 time (they do not exist yet); it builds PLACEHOLDER edges from the §9.1/§9.3 sketches only and is re-executed once P4.01/P4.11 freeze.

## Open questions

- **OQ-06 / OQ-27** — "Qualified"/"supported" never operationalised; the §1 support matrix was never delivered. (context 02, 14)
- **OQ-07 / OQ-19** — Confidence semantics for non-`exact` edges. (context 02, 07, 14; decided in P3.03 or left OPEN with owner)
- **OQ-18** — Analysis versioning distinct from product version. (context 07, 14; decided in P3.03)
- **OQ-32** — D_M zero-denominator reporting rule. (context 13, 14; decided in P3.26)
- **OQ-33** — Reconcile main.md's 7 metrics with §15.2's 4+7. (context 13, 14; decided in P3.27)
- **OQ-20 / OQ-21 / OQ-22** — Contract schema, canonical state machine, deadline selection. Owned by Phase 4; Phase 3 must not pre-decide them.
- **OQ-31** — Who creates the controlled revision-pair benchmark corpus. Later work; Phase 3 defines metrics only.
