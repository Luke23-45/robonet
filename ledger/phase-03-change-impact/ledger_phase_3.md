# Ledger — Phase 3: Change-Impact Analysis and Dependency Graph

| Field | Value |
|---|---|
| Phase | Phase 3 — Change-impact + dependency graph |
| Design trace | system_design §5 (§5.1, §5.2, §5.3, §5.4, §5.6), §6.2 (`change-engine`, `dependency-engine`), §6.3, §7 (§7.1, §7.2, §7.3), §8 (§8.1–§8.5), §15.2; context 02, 07, 13; main.md §3, §8 |
| Gate | system_design §16 Gate 2 (Dependency and change analysis, weeks 5–6): explainable change-impact report |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Authority | `docs/foundations/main.md` (518 lines) and `docs/foundations/system_design.md` (2,110 lines, §§1–20) govern; `docs/context/` v5 FINALIZED 28 Nov 2026 is the working context, but v5 had NO fresh independent review, so every version/date/number acted on here was re-verified against a primary source in `RESEARCH.md`. Where the design and context disagree, the design wins; where the design is internally inconsistent, the inconsistency is recorded, not silently resolved. |
| Hard rules | Conservative fallback everywhere (system_design §5.1, §8.4): uncertainty expands the selected suite, never reduces it. A partial run must never become an unqualified PASS (§8.5). Results are exactly `PASS` / `FAIL` / `INCONCLUSIVE` / `UNSUPPORTED` / `ERROR` / `CANCELLED`, each carrying a scope record (§8.5). No safety/certification claims. No "CellGuard" name anywhere. No universal vendor-neutrality claim. No claim that reduced test time proves unselected tests safe (main.md §8). |

## How to use this ledger

- Every subtask has an ID (`P3.01`…), a design trace, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) at creation.
- Subtask IDs are stable: `P3.<nn>`. New subtasks added in review continue the sequence; never renumber existing IDs, because other phases cross-reference them.
- Cross-references: Phase 4 consumes the contract-mapping outputs of P3.18–P3.19 and the result/scope contract of P3.23–P3.24; Phase 5 consumes the selection-mode and fallback outputs of P3.21–P3.22. Do not duplicate Phase 3 subtasks in later phases; later phases reference `P3.xx` IDs.
- **Sequencing (v2, M-03):** work in dependency order, not ID order — P3.06 needs P3.17, and P3.10 builds PLACEHOLDER contract/test edges (no Phase 4 dependency; re-executed once P4.01/P4.11 freeze — see H-03).
- Prior-phase outputs consumed: Phase 1/2 outputs (normalized project model, supported-project snapshots, project fingerprinting) are assumed as inputs; if a prior phase has not produced them, the affected subtask records the missing input and does not invent it. This ledger does not define the ingestion format — that belongs to the ingestion phase.

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person.

---

## P3.01 — Freeze the dependency-graph schema (node and edge types)

- **Objective:** Produce one authoritative graph schema naming every node class and relationship type the change-impact engine may create, so no implementation invents a node or edge type ad hoc.
- **Trace:** system_design §7.2; context 07 (Dependency graph)
- **Inputs / prerequisites:** system_design §7.1–§7.2; context 07.
- **Steps:**
  1. Record the nine node types verbatim from §7.2: Project, POU, Function block instance, Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test.
  2. Record the eight relationship types verbatim from §7.2: Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts.
  3. Record the §7.2 worked example (`MachineSequence` writes `MachineReady` and `RobotLoadPermit`; `RobotLoadPermit` mapped to PLC Output Q0.4; contract `CNC_LoadHandshake`; exercised by `Test_Load_Normal`, `Test_Load_Timeout`, `Test_Load_Fault`) as the schema's canonical worked example, labelled illustrative.
  4. State explicitly that no other node or edge type exists in v0.1; any new type needs a recorded decision.
- **Deliverable / output:** `ledger/phase-03-change-impact/` graph-schema note (or a docs note referenced from it) titled "Dependency graph schema v1", versioned.
- **Acceptance criteria / exit check:**
  - [ ] The note lists all nine §7.2 node types and all eight §7.2 relationship types, spelled as in §7.2.
  - [ ] The note reproduces the §7.2 worked example with the same node/edge names.
  - [ ] The note states the closed-type rule (no new type without a recorded decision).
- **Owner role:** Architect
- **Dependencies:** None (first subtask).
- **Verification method:** Line-by-line check of the note against §7.2.
- **Risks / failure modes:** A later implementation adds an untyped "depends on" edge and silently widens or narrows impact. Mitigation: the closed-type rule and the provenance record (P3.02).

## P3.02 — Freeze the edge-provenance record

- **Objective:** Define the provenance fields every graph edge must carry, so the graph preserves *why* each relationship exists.
- **Trace:** system_design §7.2; context 07 (Edge provenance)
- **Inputs / prerequisites:** P3.01; system_design §7.2.
- **Steps:**
  1. Record the §7.2 example edge fields: `source`, `target`, `relation`, `origin`, `confidence`, `analysis_version`.
  2. Record the §7.2 warning verbatim in substance: `confidence` "must not be treated as a mathematical guarantee"; the important distinction is between supported, resolved relationships and unknown relationships.
  3. Record the §7.2 example origin value `static_dataflow` and state that the origin vocabulary is open only via a recorded decision (P3.03 owns the versioning; this subtask owns the origin vocabulary list as found in §7.2).
  4. Require that an edge with no determinable origin is recorded as origin-unknown, never given a guessed origin.
- **Deliverable / output:** Edge-provenance section of the graph-schema note (P3.01).
- **Acceptance criteria / exit check:**
  - [ ] Every edge field in the schema note matches §7.2 (six fields, same names).
  - [ ] The note states the confidence warning and the supported/resolved-vs-unknown distinction.
  - [ ] The note states the origin-unknown rule.
- **Owner role:** Architect
- **Dependencies:** P3.01.
- **Verification method:** Check against §7.2; a sample edge from the §7.2 example is written out in full and matches the design's example.
- **Risks / failure modes:** Confidence values are later read as probabilities or guarantees. Mitigation: the warning is in the schema note and in P3.03's confidence-scale decision.

## P3.03 — Define an analysis-version scheme distinct from the product version

- **Objective:** Resolve the §7.2 `analysis_version: 0.1` conflation (context 07 flag) with a versioning scheme for the analysis itself, and decide the confidence scale or drop the field.
- **Trace:** system_design §7.2; context 07 (OQ-18, OQ-19); context 02 (OQ-06, OQ-07); context 14 (OQ-18, OQ-19, OQ-07)
- **Inputs / prerequisites:** P3.02; context 07 flags; context 14 OQ-18/OQ-19.
- **Steps:**
  1. Record the flag: §7.2's `analysis_version: 0.1` conflates product version with analysis version; `0.1` must not be treated as a meaningful analysis-version identifier.
  2. Define an analysis-version scheme (e.g. a dated, content-hashed analysis-rules version) that is independent of the product version, with a rule for when it increments.
  3. Decide the confidence scale: either define what non-`exact` confidence values mean, or remove the `confidence` field and keep only the supported/resolved-vs-unknown distinction from §7.2. Record the decision and its rationale; do not leave both options open.
  4. Record the decision as OPEN until the owner decides it; a recommended default must never be written up as decided.
- **Deliverable / output:** Analysis-versioning decision record in the graph-schema note.
- **Acceptance criteria / exit check:**
  - [ ] The record states the §7.2 conflation and that `0.1` is not an analysis version.
  - [ ] The record defines an analysis-version scheme independent of the product version.
  - [ ] The record decides the confidence scale (defined scale, or field removed with rationale).
- **Owner role:** Architect
- **Dependencies:** P3.02.
- **Verification method:** Reviewer check that the scheme can distinguish two analyses of the same project under different rules; check that no `0.1` analysis version appears in any example.
- **Risks / failure modes:** Two different analyses produce the same version stamp and their evidence becomes indistinguishable. Mitigation: the scheme includes the rules content (or its hash).

## P3.04 — Build the graph from the normalized project model

- **Objective:** Specify how the dependency graph is constructed from the normalized project model, preserving identity and provenance of supported source elements.
- **Trace:** system_design §7, §7.1, §6.2 (`dependency-engine`); context 07
- **Inputs / prerequisites:** P3.01–P3.03; P2.10 (normalized project model from the ingestion phase); system_design §6.3 (source vs runtime model).
- **Steps:**
  1. State the construction inputs: program objects, symbols, tasks, I/O mappings, interface bindings, contracts, test scenarios (the §7.1 entities).
  2. Require that every node carries its source provenance (which project revision, which source element) per §7's "preserves the identity and provenance of supported source elements".
  3. Require that construction records which supported constructs were consumed and which were skipped as unsupported, with the skip list carried forward to the fallback decision (P3.22).
  4. State that the graph is built per project revision and versioned with it; a graph is never silently reused across revisions.
- **Deliverable / output:** Graph-construction specification in the graph-schema note.
- **Acceptance criteria / exit check:**
  - [ ] The specification names all §7.1 entities as construction inputs.
  - [ ] The specification requires per-node source provenance.
  - [ ] The specification requires an unsupported-construct skip list and per-revision graph versioning.
- **Owner role:** Architect
- **Dependencies:** P3.01–P3.03; P2.10 (ingestion-phase normalized model).
- **Verification method:** Construct the §7.2 worked-example graph from the example inputs and compare node-by-node with §7.2.
- **Risks / failure modes:** Graph built from a stale revision is used for a new change. Mitigation: per-revision versioning rule.

## P3.05 — Extract data dependencies (reads and writes)

- **Objective:** Specify data-dependency extraction: which program units read and write which variables, including globals and structured fields.
- **Trace:** system_design §5.1, §7.2; context 02 (§5.1)
- **Inputs / prerequisites:** P3.04; system_design §5.1 dependency list.
- **Steps:**
  1. Record the §5.1 dependency classes to follow: program units, function/function-block calls, variables read and written, global data, function-block instances and retained state, PLC tasks, physical/logical I/O, external device interfaces, test scenarios and expected behaviour.
  2. Define the Reads/Writes edge extraction rule for the supported language subset, including global variables and structured fields (§7.1 `Symbol`).
  3. Define what happens for a read/write the extractor cannot resolve (e.g. indirect reference): record as unresolved, never drop silently — it feeds the closure-expansion rules (P3.15).
  4. Work the §5.1 example: a change to the logic producing `RobotLoadPermit` must reach the CNC loading test through the data dependency, even though the test does not directly execute the modified block.
- **Deliverable / output:** Data-dependency extraction rules in the graph-construction specification.
- **Acceptance criteria / exit check:**
  - [ ] The rules cover all §5.1 dependency classes applicable to data flow.
  - [ ] The rules state the unresolved-read/write handling (recorded, never dropped).
  - [ ] The §5.1 `RobotLoadPermit` example is worked through and reaches the CNC loading test.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.04.
- **Verification method:** Worked example check; a review test where a variable is renamed through an alias and the extractor records it unresolved rather than guessing.
- **Risks / failure modes:** An indirect write is missed and an affected test is omitted. Mitigation: unresolved handling + fallback (P3.22).

## P3.06 — Extract control dependencies

- **Objective:** Specify control-dependency extraction: which conditions and branches govern which statements, calls, and outputs.
- **Trace:** system_design §5.1, §7.2; context 02 (§5.1)
- **Inputs / prerequisites:** P3.04; Rothermel & Harrold control-flow-graph basis (P3.17).
- **Steps:**
  1. Define control-dependency edges from conditions/branches to the statements, calls, and writes they guard, for the supported language subset.
  2. Require that a removed or inverted condition is treated as a change to every control-dependent edge (not only to the condition's own statement).
  3. Require that control dependencies through function-block calls are followed into the callee (with the call-graph rules of P3.07).
  4. Record the supported-subset limit: control flow the extractor cannot model is unresolved, not absent.
- **Deliverable / output:** Control-dependency extraction rules in the graph-construction specification.
- **Acceptance criteria / exit check:**
  - [ ] The rules define control-dependency edges for the supported subset.
  - [ ] The rules state that a condition change propagates to all control-dependent edges.
  - [ ] The rules state the unmodelable-control-flow handling (unresolved, not absent).
- **Owner role:** Analysis engineer
- **Dependencies:** P3.04, P3.17.
- **Sequencing (v2, M-03):** complete P3.17 before this subtask (the control-flow-graph basis it cites is numbered later); work in dependency order, not ID order.
- **Verification method:** Worked example: removing a machine-ready condition from a loading sequence changes the control-dependent permit write and reaches the admission tests.
- **Risks / failure modes:** A condition removal is treated as a local edit and the admission tests are not selected. Mitigation: propagation rule + mutation check (P3.31).

## P3.07 — Extract the call graph, including function-block instances and retained state

- **Objective:** Specify call-graph extraction covering function/function-block calls, instances, and retained (stateful) function-block state.
- **Trace:** system_design §5.1, §7.2, §7.3; context 02 (§5.1), 07 (§7.3)
- **Inputs / prerequisites:** P3.04; system_design §7.3 (FB internal state).
- **Steps:**
  1. Define Calls edges for direct calls between program units, and instance edges for each function-block instance (an instance is a distinct node from its type).
  2. Define retained-state handling: a function block with retained state creates a state dependency from the instance's previous-cycle outputs to its current-cycle behaviour; a change to the block type affects all instances.
  3. Define indirect/dynamic-call handling: an indirect or dynamic call that cannot be resolved is recorded as an unresolved dependency (P3.15), never resolved by name guessing.
  4. Require that a change to a function-block definition marks all its instances as directly changed (P3.13).
- **Deliverable / output:** Call-graph extraction rules in the graph-construction specification.
- **Acceptance criteria / exit check:**
  - [ ] The rules distinguish FB type nodes from FB instance nodes.
  - [ ] The rules define retained-state dependencies.
  - [ ] The rules state indirect-call handling (unresolved, never name-guessed).
  - [ ] The rules state that a type change marks all instances changed.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.04.
- **Verification method:** Worked example with two instances of one FB: changing the FB type reaches tests exercising both instances.
- **Risks / failure modes:** Instance state is treated as stateless and a retained-state regression is missed. Mitigation: retained-state rule + fallback on unresolved calls.

## P3.08 — Extract task and scheduling dependencies

- **Objective:** Specify how PLC tasks, priorities, and scheduling enter the graph, including cross-task dependencies.
- **Trace:** system_design §5.1, §6.3, §7.2, §7.3, §8.1 (input 4); context 07 (§8.1)
- **Inputs / prerequisites:** P3.04; system_design §6.3 (runtime model: task scheduling, scan cycles, interrupts).
- **Steps:**
  1. Define Schedules edges from PLC tasks to the program units they execute, with task priority and trigger type (cyclic, event-triggered, interrupt, freewheeling) recorded on the edge.
  2. Require that the runtime configuration (task configuration and scheduling) is captured alongside the source (§6.3: "not optional metadata").
  3. Define cross-task dependency handling: shared variables written in one task and read in another create a data dependency that crosses the task boundary, with the priority difference recorded.
  4. State that any task-priority or execution-schedule change is a fallback trigger (P3.22), not a graph-only edit.
- **Deliverable / output:** Task/scheduling extraction rules in the graph-construction specification.
- **Acceptance criteria / exit check:**
  - [ ] The rules define Schedules edges with priority and trigger type.
  - [ ] The rules require runtime configuration to be captured with the source.
  - [ ] The rules define cross-task shared-variable dependencies.
  - [ ] The rules state the schedule-change fallback trigger.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.04.
- **Verification method:** Worked example: a variable written in a high-priority task and read in a cyclic task produces a cross-task edge; changing the task priority triggers the fallback rule in P3.22.
- **Risks / failure modes:** Task reordering changes behaviour without any source diff. Mitigation: runtime configuration is a §8.1 input class (P3.12) and a fallback trigger.

## P3.09 — Extract I/O mapping and external-interface dependencies

- **Objective:** Specify how physical/logical I/O mappings and external device interfaces enter the graph.
- **Trace:** system_design §5.1, §7.2, §8.1 (inputs 5–6); context 07 (§8.1)
- **Inputs / prerequisites:** P3.04; system_design §7.2 (Maps to I/O).
- **Steps:**
  1. Define Maps to I/O edges from symbols to physical/logical I/O (e.g. `RobotLoadPermit` mapped to PLC Output Q0.4 in the §7.2 example).
  2. Define external-interface edges from symbols to robot/machine signals via InterfaceBinding (§7.1).
  3. Define I/O-image configuration handling: input sampling and output-update configuration are recorded as graph context, since they affect when a mapped value is observed.
  4. State that an I/O mapping that cannot be resolved is an unresolved dependency and a fallback trigger (P3.22).
- **Deliverable / output:** I/O-mapping extraction rules in the graph-construction specification.
- **Acceptance criteria / exit check:**
  - [ ] The rules define Maps to I/O edges, including the §7.2 Q0.4 example.
  - [ ] The rules define InterfaceBinding edges to external signals.
  - [ ] The rules record I/O-image configuration as graph context.
  - [ ] The rules state the unresolvable-mapping fallback trigger.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.04.
- **Verification method:** Worked example: changing the mapping of `RobotLoadPermit` from Q0.4 to another output reaches the contract and its tests.
- **Risks / failure modes:** A remapped output is treated as unchanged logic. Mitigation: mapping is a §8.1 input class (P3.12).

## P3.10 — Extract contract and test edges (Implements contract, Exercises, Asserts)

- **Objective:** Specify how contracts and tests attach to the graph, so impact can flow from a changed program element to the tests that exercise it.
- **Trace:** system_design §7.2, §8.2 (steps 5–6); context 07 (§8.2)
- **Inputs / prerequisites:** P3.04; the §9.1/§9.3 illustrative sketches ONLY as placeholders (labelled PLACEHOLDER) — the frozen inputs, Phase 4 contract schema (P4.01) and test-scenario format (P4.11), do not exist yet at Phase 3 time and are NOT dependencies of this subtask (see the Gate 2 rule in MASTER_LEDGER.md §2).
- **Steps:**
  1. Define Implements contract edges from program elements / signals to the interface contracts they implement.
  2. Define Exercises edges from tests to the contracts (and program elements) they exercise, and Asserts edges from tests to the expected behaviours they assert.
  3. Require that every test in the catalog has at least one Exercises or Asserts edge; a test with no edge is recorded as unmapped and included in any impacted suite by default (never silently omitted).
  4. Require that a contract change re-derives the attached test edges rather than reusing stale ones.
  5. Record the placeholder status: every Implements contract / Exercises / Asserts edge produced here is labelled PLACEHOLDER until it is re-executed against the frozen P4.01 contract schema and P4.11 test-scenario format (triggered by P4.01 step 5 and P4.11 step 5); Gate 2 closes with this placeholder status recorded, never with the §9.1/§9.3 sketches treated as frozen (verified by P4.33).
- **Deliverable / output:** Contract/test edge rules in the graph-construction specification.
- **Acceptance criteria / exit check:**
  - [ ] The rules define Implements contract, Exercises, and Asserts edges, each labelled PLACEHOLDER until re-executed against frozen P4.01/P4.11.
  - [ ] The rules state the unmapped-test default (included, never omitted).
  - [ ] The rules state contract-change re-derivation and the mandatory re-execution against frozen P4.01/P4.11.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.04.
- **Sequencing (v2, M-03):** no Phase 4 dependency — this subtask completes on PLACEHOLDER edges; re-execution follows P4.01/P4.11 (see H-03). The re-execution is verified by P4.33 (v8, M-01 it-07).
- **Verification method:** Worked example: the §7.2 `CNC_LoadHandshake` contract reaches `Test_Load_Normal`, `Test_Load_Timeout`, `Test_Load_Fault` through Exercises edges.
- **Risks / failure modes:** A test with no recorded edge is dropped from selection. Mitigation: unmapped-test default.

## P3.11 — Freeze object-identity resolution rules

- **Objective:** Define how program elements are matched between revisions, with unresolved identity marked, never guessed from a name.
- **Trace:** system_design §7.1, §8.2 (step 2); context 07 (§7.1, §8.2)
- **Inputs / prerequisites:** P3.04; P2.08 (ingestion-phase fingerprinting).
- **Steps:**
  1. Record the §7.1 identity rule verbatim in substance: identifiers should be stable across compatible revisions where identity can be established; if an import cannot determine that an object corresponds to its previous version, it must mark identity as unresolved instead of guessing based on its name.
  2. Define the identity-resolution procedure: which stable identifiers are used (and in what order), and what evidence counts as establishing identity.
  3. Define the unresolved-identity record: what is stored, how it propagates to the fallback decision (P3.22), and how it is reported in the change-impact report.
  4. State that rename-only changes are not treated as delete-plus-add unless identity cannot be established; if it cannot, both the delete and the add are treated as changes and identity is unresolved.
- **Deliverable / output:** Identity-resolution rules in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The rules reproduce the §7.1 identity rule.
  - [ ] The rules define the resolution procedure and its evidence standard.
  - [ ] The rules define the unresolved-identity record and its fallback propagation.
  - [ ] The rules state the rename handling.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.04.
- **Verification method:** Review test: a renamed POU with identical body is either matched (identity established) or marked unresolved — never silently treated as a new object with the old one deleted and no flag.
- **Risks / failure modes:** Name-guessing merges two different objects and hides a change. Mitigation: the unresolved rule and the fallback trigger.

## P3.12 — Freeze the structured change-set: all ten §8.1 input classes

- **Objective:** Define the structured change set comparing two project versions across all ten §8.1 input classes, not only source diffs.
- **Trace:** system_design §8.1; context 07 (§8.1)
- **Inputs / prerequisites:** P3.11; two project revisions (baseline + candidate) with fingerprints.
- **Steps:**
  1. Record the ten §8.1 input classes verbatim: (1) PLC source programs; (2) variable and data-type declarations; (3) function-block definitions and instances; (4) task configuration and scheduling; (5) I/O mappings; (6) hardware and communication configuration; (7) library and runtime versions; (8) controller and execution-environment configuration; (9) test scenarios and contracts; (10) build and compiler versions.
  2. Define the change-set record format: per class, changed/added/removed/unchanged objects with identity references from P3.11.
  3. Record the §8.1 warning: changing a PLC timer preset, a task priority, or an I/O mapping can affect behaviour without an obvious change to the main program's control flow — the change set must surface those classes explicitly.
  4. Require that a class the differ cannot compare is recorded as uncompared (with reason), never as unchanged.
- **Deliverable / output:** Change-set specification and record format.
- **Acceptance criteria / exit check:**
  - [ ] The specification lists all ten §8.1 classes.
  - [ ] The record format covers changed/added/removed/unchanged per class with identity references.
  - [ ] The specification states the timer/priority/mapping warning.
  - [ ] The specification states the uncompared-class rule.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.11.
- **Verification method:** A change set for a timer-preset-only revision shows a class-2/class-4 change and no source-flow change, and still triggers impact analysis.
- **Risks / failure modes:** A configuration-only change is reported as "no change". Mitigation: ten-class coverage + uncompared rule.

## P3.13 — Identify direct changes (pipeline step 3)

- **Objective:** Specify direct-change identification: the affected functions, function blocks, variables, configuration objects, and tasks for a given change set.
- **Trace:** system_design §8.2 (step 3); context 07 (§8.2)
- **Inputs / prerequisites:** P3.12; dependency graph (P3.04–P3.10).
- **Steps:**
  1. Define direct-change marking: every object in the change set that is changed, added, or removed is marked directly changed, with its change class from P3.12.
  2. Apply the P3.07 rule: a function-block definition change marks all its instances directly changed.
  3. Apply the contract/test rule: a changed contract or test scenario marks the contract/test node directly changed (P3.10 re-derivation follows).
  4. Require the direct-change list to be emitted as a standalone, reviewable artifact before closure is computed.
- **Deliverable / output:** Direct-change identification rules; direct-change list artifact format.
- **Acceptance criteria / exit check:**
  - [ ] The rules define direct-change marking per change-set class.
  - [ ] The rules apply the FB-type-to-instances propagation.
  - [ ] The rules apply the contract/test marking.
  - [ ] The direct-change list is a standalone artifact.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.12.
- **Verification method:** Worked example: changing the `MachineSequence` POU marks it and its written symbols as directly changed; the list is inspectable before closure.
- **Risks / failure modes:** Closure is computed from an incomplete direct-change list. Mitigation: standalone artifact reviewed before step 4.

## P3.14 — Compute the impact closure (pipeline step 4)

- **Objective:** Specify impact-closure computation as graph reachability from directly changed objects through data, control, call, shared-state, and external-signal dependencies.
- **Trace:** system_design §7.3, §8.2 (step 4); context 07 (§7.3, §8.2)
- **Inputs / prerequisites:** P3.13; dependency graph (P3.04–P3.10).
- **Steps:**
  1. Define closure as reachability: from each directly changed object, follow Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, and Asserts edges (transitively) to all reachable tests.
  2. Work the §7.3 example: a changed variable influencing three function blocks, influencing two physical outputs, exercised by four test cases — all four tests must be in the closure.
  3. Require the closure computation to be deterministic: same graph + same change set gives the same closure (record the algorithm version per P3.03).
  4. Require the closure to record the path(s) by which each test was reached, so the selection is explainable (Gate 2 deliverable: an explainable change-impact report).
- **Deliverable / output:** Impact-closure algorithm specification; closure record format with reachability paths.
- **Acceptance criteria / exit check:**
  - [ ] The specification defines closure as transitive reachability over the §7.2 edge types.
  - [ ] The §7.3 example (3 FBs, 2 outputs, 4 tests) is worked and all four tests are reached.
  - [ ] The specification requires determinism and algorithm-version recording.
  - [ ] The closure record includes a reachability path per selected test.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.13.
- **Verification method:** Run the §7.3 example through the specified algorithm by hand (or in a prototype) and check all four tests are reached with paths.
- **Risks / failure modes:** Closure stops one hop early and omits a transitively affected test. Mitigation: transitive definition + path recording + metric recall (P3.25).

## P3.15 — Define closure-expansion rules for unresolved dependencies

- **Objective:** Specify how each §7.3 unresolved-dependency case expands the test scope, implementing the core invariant "an unknown dependency is not an absent dependency".
- **Trace:** system_design §7.3; context 07 (§7.3)
- **Inputs / prerequisites:** P3.14; P3.05–P3.10 unresolved records.
- **Steps:**
  1. Record the §7.3 invariant verbatim: "An unknown dependency is not an absent dependency."
  2. For each §7.3 case — shared global variables; indirect calls; dynamic/indirect references; function-block internal state; tasks at different priorities; I/O image configuration; external library behaviour; vendor-specific runtime features — define the expansion: which additional tests are included, or whether the case forces full-suite fallback (P3.22).
  3. Require that every unresolved dependency encountered during closure is listed in the impact report with its expansion decision.
  4. State that expansion is never silently capped: if the expansion set cannot be bounded, the fallback is the full suite.
- **Deliverable / output:** Closure-expansion rules table (one row per §7.3 case) in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The table covers all eight §7.3 cases.
  - [ ] Each row states the expansion or the full-suite fallback.
  - [ ] The rules require unresolved dependencies to be listed in the impact report.
  - [ ] The rules state the unbounded-expansion fallback.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.14.
- **Verification method:** For each §7.3 case, a review test shows the expansion (or fallback) that results; no case silently yields "no impact".
- **Risks / failure modes:** An unresolved library call is treated as no dependency. Mitigation: per-case expansion table + fallback.

## P3.16 — Map slicing criteria to impact (Weiser 1984)

- **Objective:** Record how Weiser program slicing justifies the dependency-following approach, and where slicing ends and the graph takes over.
- **Trace:** system_design §5.1, §19; context 02 (§5.1), 05 (§4); main.md §8
- **Inputs / prerequisites:** P3.05–P3.06; RESEARCH.md §1 (Weiser 1984 verified).
- **Steps:**
  1. Record the verified citation: Weiser, M. (1984), "Program Slicing", IEEE Transactions on Software Engineering, SE-10(4):352–357, DOI 10.1109/TSE.1984.5010248 (verified 28 Nov 2026; see RESEARCH.md).
  2. State the slicing-criterion mapping: a slicing criterion is a (statement, variable) pair; in Workcell CI terms, the criterion is the changed object and the affected symbol, and the slice is the set of program elements that can influence (or be influenced by) that symbol — which the dependency graph approximates for PLC programs.
  3. Record the limits: Weiser's slicing is defined for sequential programs; PLC specifics (scan cycles, tasks, retained FB state, I/O images) are outside the paper and are handled by the graph rules of P3.05–P3.09, not attributed to Weiser.
  4. Require that no subtask or document claims Weiser proves the PLC selection safe; the safety qualification belongs to P3.17.
- **Deliverable / output:** Slicing-basis note in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The note carries the verified Weiser citation with DOI.
  - [ ] The note states the slicing-criterion mapping.
  - [ ] The note states the sequential-program limit and the PLC extensions as design additions.
  - [ ] The note states that Weiser does not prove PLC selection safe.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.05, P3.06.
- **Verification method:** Citation check against RESEARCH.md; reviewer check that no safety claim is attributed to Weiser.
- **Risks / failure modes:** Slicing is cited as a safety proof for PLC selection. Mitigation: explicit limit statement.

## P3.17 — Record the Rothermel & Harrold controlled-regression qualification

- **Objective:** Record exactly what Rothermel & Harrold (1997) proves and what it does not, so the selection algorithm never claims their safety result outside its conditions.
- **Trace:** system_design §5.1, §8.5, §19; context 02 (§5.1), 05 (§4)
- **Inputs / prerequisites:** RESEARCH.md §1 (Rothermel & Harrold 1997 verified).
- **Steps:**
  1. Record the verified citation: Rothermel, G. and Harrold, M. J. (1997), "A Safe, Efficient Regression Test Selection Technique", ACM Transactions on Software Engineering and Methodology, 6(2):173–210, DOI 10.1145/248233.248262 (verified 28 Nov 2026; see RESEARCH.md).
  2. Record the paper's result as verified: the algorithms construct control-flow graphs for a procedure/program and its modified version and select tests that execute changed code; under certain conditions the selected set includes every test that can expose faults in the modified program (the paper's definition of "safe").
  3. Record the qualification from §5.1: the proven safety result applies to *controlled* regression testing under stated assumptions; the paper explicitly distinguishes safety from precision. Do NOT quote "uncontrolled circumstances" as paper text — §5.1's wording is the design's paraphrase, not a quotation (context 02).
  4. State the design consequence: because PLC change-impact analysis is not the paper's controlled setting, Workcell CI must be conservative (P3.15, P3.22) and must never report a partial run as an unqualified PASS (P3.24).
- **Deliverable / output:** Rothermel & Harrold qualification note in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The note carries the verified citation with DOI.
  - [ ] The note states the paper's safety result and its conditions.
  - [ ] The note states the controlled-regression qualification and the paraphrase warning.
  - [ ] The note states the design consequence (conservative selection; no unqualified PASS).
- **Owner role:** Analysis engineer
- **Dependencies:** None (may run in parallel with P3.01–P3.16).
- **Verification method:** Citation check against RESEARCH.md and the paper abstract; reviewer check that no "safe selection" claim appears without the qualification.
- **Risks / failure modes:** "Safe selection" is claimed for arbitrary PLC programs. Mitigation: the qualification note is referenced by P3.21–P3.24.

## P3.18 — Map changes to contracts (pipeline step 5)

- **Objective:** Specify how the impact closure maps to machine and robot interface contracts potentially affected by a change.
- **Trace:** system_design §8.2 (step 5); context 07 (§8.2)
- **Inputs / prerequisites:** P3.14; contract nodes in the graph (P3.10); Phase 4 contract schema (P4.01 — consumed only after it freezes; this subtask's rules are written against P3.10's PLACEHOLDER edges, not against a frozen schema).
- **Steps:**
  1. Define the mapping: every contract node reachable in the closure (via Implements contract edges or via affected signals) is listed as potentially affected.
  2. Require that a contract whose signals include any affected symbol is listed even if no program element directly implements it (signal-level reachability).
  3. Require that a contract change itself (change-set class 9, P3.12) lists the contract as directly affected and re-derives its test edges (P3.10).
  4. Emit the affected-contract list as part of the change-impact report.
- **Deliverable / output:** Contract-mapping rules; affected-contract list format.
- **Acceptance criteria / exit check:**
  - [ ] The rules define contract reachability via the graph and via affected signals.
  - [ ] The rules cover contract changes as direct effects.
  - [ ] The affected-contract list is part of the impact report.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.14, P3.10.
- **Verification method:** Worked example: changing `RobotLoadPermit` logic lists `CNC_LoadHandshake` as potentially affected.
- **Risks / failure modes:** A contract is missed because only program elements were followed. Mitigation: signal-level reachability rule.

## P3.19 — Map contracts to tests (pipeline step 6)

- **Objective:** Specify how affected contracts map to the test cases that exercise the affected behaviour, producing the selected suite.
- **Trace:** system_design §8.2 (step 6); context 07 (§8.2)
- **Inputs / prerequisites:** P3.18; test edges (P3.10).
- **Steps:**
  1. Define the mapping: every test exercising an affected contract (Exercises edge) or asserting affected behaviour (Asserts edge) is selected.
  2. Include tests that exercise affected program elements directly, even if no contract attaches to them.
  3. Apply the unmapped-test default (P3.10): a test with no edge is included, never omitted.
  4. Emit the selected-suite list with, per test, the reason it was selected (reaching path from P3.14) — the explainable-selection record.
- **Deliverable / output:** Test-mapping rules; selected-suite list format with per-test selection reasons.
- **Acceptance criteria / exit check:**
  - [ ] The rules define contract-to-test mapping via Exercises/Asserts edges.
  - [ ] The rules include directly-affected-element tests.
  - [ ] The rules apply the unmapped-test default.
  - [ ] Each selected test carries its selection reason/path.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.18.
- **Verification method:** Worked example: the §7.2 graph yields `Test_Load_Normal`, `Test_Load_Timeout`, `Test_Load_Fault` for a `RobotLoadPermit` change, each with its path.
- **Risks / failure modes:** Selection reasons are lost and the suite cannot be explained. Mitigation: per-test reason is part of the list format.

## P3.20 — Evaluate completeness (pipeline step 7)

- **Objective:** Specify the completeness check: the change and all its dependencies must be within supported analysis before an impacted suite may be run.
- **Trace:** system_design §8.2 (step 7); context 07 (§8.2)
- **Inputs / prerequisites:** P3.14–P3.19; P2.19, P2.20 (supported-subset record from the ingestion phase — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04).
- **Steps:**
  1. Define the completeness checklist: every directly changed object is in the supported subset; every dependency followed is resolved (not unresolved); every fallback condition (P3.22) is checked and none fires; the analysis version is recorded (P3.03).
  2. Define the outcome: complete → proceed to scope choice (P3.21); incomplete → full-suite fallback (P3.22) with the incompleteness reasons recorded.
  3. Require that completeness is evaluated on the actual change set and graph, not assumed from a previous run.
  4. Emit the completeness verdict as part of the change-impact report, with the per-item evidence.
- **Deliverable / output:** Completeness-check specification and verdict format.
- **Acceptance criteria / exit check:**
  - [ ] The checklist covers supported-subset, resolved-dependency, fallback, and version items.
  - [ ] The specification defines the complete/incomplete outcomes and their consequences.
  - [ ] The specification requires per-run evaluation.
  - [ ] The verdict format carries per-item evidence.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.14–P3.19.
- **Verification method:** A review test with one unresolved dependency shows an incomplete verdict and a full-suite fallback; a fully resolved change shows a complete verdict.
- **Risks / failure modes:** Completeness is assumed from a prior run and a new unsupported construct slips through. Mitigation: per-run evaluation rule.

## P3.21 — Freeze the three selection modes and the scope-choice rule (pipeline step 8)

- **Objective:** Freeze `FULL`, `CONSERVATIVE_IMPACT`, and `PRIORITIZED_FULL`, and the rule that chooses the execution scope.
- **Trace:** system_design §8.2 (step 8), §8.3; context 07 (§8.3)
- **Inputs / prerequisites:** P3.20; system_design §8.3 table.
- **Steps:**
  1. Record the §8.3 modes verbatim: `FULL` (run every registered test; initial baseline, release, unknown change, full verification); `CONSERVATIVE_IMPACT` (run every test in the resolved dependency closure; expand on uncertainty; change-aware CI); `PRIORITIZED_FULL` (order tests by predicted relevance but execute the whole suite; safe early optimisation and CI feedback).
  2. Record the §8.3 rationale for `PRIORITIZED_FULL`: until the selection engine is thoroughly validated, prioritising without omitting delivers faster feedback while retaining full regression evidence.
  3. Define the scope-choice rule: run the impacted suite only if the analysis is qualified for that change class (completeness verdict complete, P3.20); otherwise run the full suite.
  4. State the default scope before the selection engine is validated: `PRIORITIZED_FULL` or `FULL` (record which, with rationale); `CONSERVATIVE_IMPACT` is not the default until its validation is recorded.
- **Deliverable / output:** Selection-modes and scope-choice specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification reproduces the §8.3 mode table.
  - [ ] The specification states the `PRIORITIZED_FULL` rationale.
  - [ ] The specification defines the scope-choice rule tied to the completeness verdict.
  - [ ] The specification states the pre-validation default scope.
- **Owner role:** Architect
- **Dependencies:** P3.20.
- **Verification method:** Check against §8.3; a decision table shows each completeness outcome mapping to exactly one scope.
- **Risks / failure modes:** `CONSERVATIVE_IMPACT` becomes the default before validation and omits tests. Mitigation: explicit pre-validation default.

## P3.22 — Freeze the fallback conditions (all ten)

- **Objective:** Implement the §8.4 fallback: default to a full test run on every listed condition, with the trigger recorded.
- **Trace:** system_design §8.4; context 07 (§8.4)
- **Inputs / prerequisites:** P3.20; P3.05–P3.15 unresolved records.
- **Steps:**
  1. Record the ten §8.4 fallback conditions verbatim: unsupported language construct; unresolved or ambiguous object identity; change to an unsupported function block or library; unknown dynamic call or alias; task-priority or execution-schedule change; change to timer or clock semantics; compiler or runtime version change; changed global structure with incomplete dependency information; I/O mapping that cannot be resolved; importer or analysis-tool version not qualified for this project profile.
  2. Define the fallback procedure: on any condition firing, scope becomes `FULL`, the firing condition(s) are recorded in the selection record, and the impacted-suite list is discarded (not executed as a subset).
  3. Record the §8.4 principle: "There is no reason to sacrifice coverage merely to advertise a smaller test suite."
  4. Require a fallback audit: every run records whether fallback fired and why, even when it did not fire (explicit "no fallback condition fired" entry).
- **Deliverable / output:** Fallback-conditions specification and selection-record format.
- **Acceptance criteria / exit check:**
  - [ ] The specification lists all ten §8.4 conditions.
  - [ ] The procedure defines scope `FULL` + recorded reason on any firing condition.
  - [ ] The specification states the §8.4 principle.
  - [ ] The specification requires a fallback audit entry on every run.
- **Owner role:** Architect
- **Dependencies:** P3.20.
- **Verification method:** For each of the ten conditions, a review test shows the fallback firing; a clean change shows the explicit no-fallback entry.
- **Risks / failure modes:** A fallback condition fires but the impacted suite runs anyway. Mitigation: the procedure discards the impacted list on fallback.

## P3.23 — Freeze the result and scope semantics

- **Objective:** Freeze the six result values and the scope record that must accompany every result, so the CI interface distinguishes outcome from scope.
- **Trace:** system_design §8.5; context 07 (§8.5)
- **Inputs / prerequisites:** P3.21–P3.22.
- **Steps:**
  1. Record the six §8.5 result values verbatim: `PASS` (the declared full test suite passed); `FAIL` (at least one executed assertion failed); `INCONCLUSIVE` (the required evidence or semantic information is insufficient); `UNSUPPORTED` (the project contains functionality outside the declared support profile); `ERROR` (test infrastructure or execution failed); `CANCELLED` (the run was cancelled).
  2. Record the §8.5 scope record fields: `type` (`full` | `impacted` | `prioritized-full`), `executed_tests`, `available_tests`, `omitted_tests`, `selection_reason`.
  3. Record the flag from context 07: the §8.5 numbers (18 executed / 42 available / 24 omitted) are ILLUSTRATIVE, not labelled as such in the design, and must never be cited as measured results (they are arithmetically consistent: 18 + 24 = 42).
  4. Require that every result emitted by any phase carries both the result value and the scope record; a result without a scope record is malformed and must be rejected by consumers.
- **Deliverable / output:** Result/scope contract in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The contract lists all six §8.5 result values with the §8.5 meanings.
  - [ ] The contract lists all five scope fields with the §8.5 value sets.
  - [ ] The contract flags the 18/42/24 numbers as illustrative.
  - [ ] The contract requires scope on every result.
- **Owner role:** Architect
- **Dependencies:** P3.21, P3.22.
- **Verification method:** Check against §8.5; a result record without a scope field is rejected in a review test.
- **Risks / failure modes:** A consumer reads `PASS` without scope and treats a partial run as full verification. Mitigation: malformed-result rejection rule (P3.24).

## P3.24 — Enforce the never-unqualified-PASS rule in the CI interface

- **Objective:** Specify the CI-interface rule that a partial execution passing its selected tests is never reported as an unqualified overall `PASS`.
- **Trace:** system_design §8.5; context 07 (§8.5); main.md §8
- **Inputs / prerequisites:** P3.23.
- **Steps:**
  1. Record the §8.5 hard rule verbatim in substance: a partial test execution can pass its selected tests without establishing that every requirement in the project remains verified; never convert that into an unqualified overall `PASS`.
  2. Define the reporting form: an impacted-scope run that passes reports its result as `PASS` with `scope.type: impacted` (or the equivalent scoped form the CI contract defines), never as a bare `PASS`; the CI badge/status must show the scope alongside the result.
  3. Define the consumer rule: any CI gate that requires full verification must check `scope.type == full` (and `executed_tests == available_tests`), not merely the result value.
  4. State the related prohibition: no claim that reduced execution time proves unselected tests safe (main.md §8).
- **Deliverable / output:** CI-interface reporting rules in the result/scope contract.
- **Acceptance criteria / exit check:**
  - [ ] The rules state the §8.5 hard rule.
  - [ ] The rules define the scoped reporting form for partial runs.
  - [ ] The rules define the full-verification gate check (scope, not just result).
  - [ ] The rules state the reduced-time prohibition.
- **Owner role:** Architect
- **Dependencies:** P3.23.
- **Verification method:** Review test: an impacted-scope pass is rendered with scope visible; a gate configured for full verification rejects it.
- **Risks / failure modes:** A dashboard shows a green PASS for a 18-of-42 run. Mitigation: scoped reporting form + gate check.

## P3.25 — Define the selection metrics formally, before the algorithm is judged (R_T, D_M, P_S, R_S)

- **Objective:** Define the four §15.2 formal metrics with their formulas and ground-truth requirements, before any selection result is reported.
- **Trace:** system_design §15.2; context 13 (§15.2)
- **Inputs / prerequisites:** P3.14–P3.19; context 13 metric definitions.
- **Steps:**
  1. Record the formulas verbatim: test-execution reduction R_T = 1 − (T_selected / T_full), both times measured on the same execution backend under equivalent conditions; mutation-detection retention D_M = M_detected_by_selected_suite / M_detected_by_full_suite; selection precision P_S = TP / (TP + FP); selection recall R_S = TP / (TP + FN).
  2. Record the D_M caveat: it "does not prove that either suite detects all possible defects" (§15.2).
  3. Record the P_S/R_S ground-truth rule: labels must refer to an independently established set of tests considered relevant to each known change, not labels generated by the selection engine (§15.2); ground truth comes from construction, fault injection, or audited cross-tool consensus (the Dantas methodology, context 13) — never from the selector under test.
  4. Record the seven additional §15.2 measures: change-impact analysis time; dependency-resolution coverage; unsupported-feature detection; false test omissions; test runtime overhead; repeatability across multiple executions; mutation detection across different change classes.
- **Deliverable / output:** Metrics definition note in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The note states all four formulas with the §15.2 conditions.
  - [ ] The note states the D_M caveat.
  - [ ] The note states the independent ground-truth rule for P_S/R_S.
  - [ ] The note lists all seven additional §15.2 measures.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.14–P3.19.
- **Verification method:** Formula check against §15.2; a reviewer confirms no metric is defined using selector-generated labels.
- **Risks / failure modes:** Precision/recall are computed against the selector's own labels and look perfect. Mitigation: independent ground-truth rule.

## P3.26 — Define the D_M zero-denominator reporting rule

- **Objective:** Adopt an explicit reporting rule for the case where the full suite detects zero mutants (D_M undefined), before the first benchmark run.
- **Trace:** system_design §15.2; context 13 (OQ-32, D_M flag); context 14 (OQ-32)
- **Inputs / prerequisites:** P3.25.
- **Steps:**
  1. Record the flag: D_M's denominator is the full suite's detection count; if that is zero, D_M has no value, and the design does not state this (context 13).
  2. Adopt the rule: report D_M as undefined (not 1, not 0) whenever the full suite detects zero mutants, and always show the full-suite detection count alongside any D_M value.
  3. Require that no retention claim is made where the full suite itself detected nothing.
  4. Record the rule as a benchmark-reporting requirement, not as an algorithm change.
- **Deliverable / output:** D_M reporting rule in the metrics definition note.
- **Acceptance criteria / exit check:**
  - [ ] The rule states D_M is undefined (not 1 or 0) at zero denominator.
  - [ ] The rule requires the full-suite detection count to be shown with any D_M value.
  - [ ] The rule forbids retention claims when the full suite detected nothing.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.25.
- **Verification method:** A benchmark report template with zero full-suite detections shows "D_M: undefined" and the count; a reviewer confirms no retention claim appears.
- **Risks / failure modes:** D_M = 0/0 is reported as 1 (perfect retention) on an empty benchmark. Mitigation: explicit undefined rule.

## P3.27 — Reconcile the main.md seven metrics with the §15.2 metrics

- **Objective:** Reconcile the two metric sets so no benchmark report presents them as identical.
- **Trace:** main.md §8; system_design §15.2; context 13 (Metrics difference, OQ-33); context 14 (OQ-33)
- **Inputs / prerequisites:** P3.25.
- **Steps:**
  1. Record both sets: main.md §8 — test execution time; fault-detection recall; mutation score; change-impact precision; change-impact recall; analysis overhead; reproducibility. §15.2 — R_T, D_M, P_S, R_S + seven additional measures (P3.25).
  2. Record the context 13 rule: do NOT equate change-impact precision/recall (main.md) with selection precision/recall (§15.2 P_S/R_S); they are different quantities with different denominators and ground-truth requirements.
  3. Decide which set is authoritative for benchmark reporting (§15.2 definitions, per context 13) and record how each main.md metric maps (or does not map) to a §15.2 metric.
  4. Require benchmark reports to name the metric set they use and to use the §15.2 definitions for any benchmark.
- **Deliverable / output:** Metric-reconciliation note in the metrics definition.
- **Acceptance criteria / exit check:**
  - [ ] The note lists both metric sets in full.
  - [ ] The note states the non-equivalence rule for precision/recall.
  - [ ] The note names the authoritative set for benchmarks and maps (or explicitly unmaps) each main.md metric.
  - [ ] The note requires reports to name their metric set.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.25.
- **Verification method:** Reviewer check that no report template mixes the two precision/recall definitions.
- **Risks / failure modes:** A benchmark reports "change-impact recall" using the P_S/R_S formula and the numbers are misread. Mitigation: reconciliation note + naming requirement.

## P3.28 — Specify the discrete-event state/event model for impact reasoning

- **Objective:** Specify how the Ramadge & Wonham discrete-event model supports impact reasoning about machine-state transitions and robot–PLC protocols.
- **Trace:** system_design §5.2; context 02 (§5.2)
- **Inputs / prerequisites:** P3.14; RESEARCH.md §1 (Ramadge & Wonham 1987 verified).
- **Steps:**
  1. Record the verified citation: Ramadge, P. J. & Wonham, W. M. (1987), "Supervisory Control of a Class of Discrete Event Processes", SIAM Journal on Control and Optimization, 25(1):206–230, DOI 10.1137/0325013.
  2. State the design use: cells are collections of interacting discrete-event processes (waiting for permission, performing an operation, reporting completion, recovering from a fault, waiting for acknowledgement); the theory gives the formal language for allowed and forbidden transitions and the basis for testing machine-state transitions and robot–PLC protocols.
  3. Record the §5.2 CNC state example as ILLUSTRATIVE only (IDLE → REQUESTED → LOADING → LOADED → PROCESSING → UNLOADING → IDLE), and that the actual state machine must come from the integrator's process specification; note it is inconsistent with the §9.1 (5 states) and §14.2 (10 rows) models — NO CANONICAL STATE MACHINE exists (context 02, file 12; OQ-21).
  4. Require that impact reasoning about a state transition names the process specification it comes from; no transition is treated as universal.
- **Deliverable / output:** DES-basis note in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The note carries the verified citation with DOI.
  - [ ] The note states the design use (allowed/forbidden transitions).
  - [ ] The note flags the §5.2 example as illustrative and records the three-way inconsistency (OQ-21).
  - [ ] The note requires a named process specification per transition.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.14.
- **Verification method:** Citation check; reviewer confirms no state machine in the phase is presented as canonical.
- **Risks / failure modes:** The §5.2 example is built as the real CNC protocol. Mitigation: explicit illustrative flag + OQ-21 reference.

## P3.29 — Record the Petri-net scope decision (later component, not a v0.1 engine)

- **Objective:** Record that Petri nets are a later modelling/analysis component, not a v0.1 execution engine, and define what v0.1 uses instead.
- **Trace:** system_design §5.3; context 02 (§5.3)
- **Inputs / prerequisites:** RESEARCH.md §1 (Murata 1989 verified).
- **Steps:**
  1. Record the verified citation: Murata, T. (1989), "Petri Nets: Properties, Analysis and Applications", Proceedings of the IEEE, 77(4):541–580, DOI 10.1109/5.24143.
  2. Record the §5.3 scope verbatim in substance: "I would use them in a later modeling or analysis component, not introduce a complex Petri-net execution engine in the first release. The practical first release can use explicit state-machine contracts."
  3. State what v0.1 uses instead for concurrency: explicit state-machine contracts (Phase 4) and the dependency graph's cross-task edges (P3.08); resource conflicts and deadlocks are out of v0.1 analysis scope and must be recorded as such, not claimed as covered.
  4. Record that any future Petri-net component needs its own decision and is not authorised by this phase.
- **Deliverable / output:** Petri-net scope note in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The note carries the verified citation with DOI.
  - [ ] The note states the §5.3 later-component scope.
  - [ ] The note states the v0.1 substitute and the out-of-scope concurrency analyses.
  - [ ] The note states that a future Petri-net component needs its own decision.
- **Owner role:** Architect
- **Dependencies:** None (may run in parallel).
- **Verification method:** Check against §5.3; reviewer confirms no Petri-net engine appears in any Phase 3 deliverable list.
- **Risks / failure modes:** A Petri-net engine is built in v0.1 and delays the change-to-evidence prototype. Mitigation: explicit scope note.

## P3.30 — Specify timing-constraint handling in impact (timed automata; two forms of time)

- **Objective:** Specify how timing constraints enter impact reasoning, keeping PLC execution time and observed elapsed time distinct.
- **Trace:** system_design §5.4, §9.4; context 02 (§5.4), 08 (§9.4)
- **Inputs / prerequisites:** P3.08; RESEARCH.md §1 (Alur & Dill 1994 verified); Phase 4 clock-domain work (P4.16) as a cross-reference, not a dependency to duplicate.
- **Steps:**
  1. Record the verified citation: Alur, R. & Dill, D. L. (1994), "A Theory of Timed Automata", Theoretical Computer Science, 126(2):183–235, DOI 10.1016/0304-3975(94)90010-8.
  2. Record the §5.4 timing examples: a request must receive an acknowledgement within a configured deadline; a gripper confirmation must occur before the next process stage; a machine must not accept a second start request while its cycle is active; a stale acknowledgement must not be interpreted as a new acknowledgement.
  3. Record the §5.4 two-forms-of-time rule: PLC execution time (tasks, scan cycles, controller timer semantics) and observed elapsed time (timestamps collected by the runtime and test adapter) — "One cannot automatically be substituted for the other."
  4. Require that a change to timer or clock semantics is a fallback trigger (P3.22) and that impact reasoning never converts a cycle-based deadline to wall-clock time (Phase 4, P4.17, owns the conversion prohibition; this subtask records the impact-side consequence).
- **Deliverable / output:** Timing-constraint note in the change-analysis specification.
- **Acceptance criteria / exit check:**
  - [ ] The note carries the verified citation with DOI.
  - [ ] The note lists the four §5.4 timing examples.
  - [ ] The note states the two-forms-of-time rule.
  - [ ] The note states the timer/clock-semantics fallback consequence.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.08.
- **Verification method:** Citation check; reviewer confirms no cycle-to-millisecond conversion appears in any impact rule.
- **Risks / failure modes:** A timer-preset change is treated as a no-op because the source diff looks small. Mitigation: fallback trigger + two-times rule.

## P3.31 — Define the mutation-operator set for validating selection

- **Objective:** Define the mutation operators used to validate the selection engine, tied to the supported PLC language and runtime semantics.
- **Trace:** system_design §5.6, §14.4, §15.2; context 02 (§5.6), 13 (§15.2)
- **Inputs / prerequisites:** P3.25; P2.19, P2.20 (supported-language subset from the ingestion phase — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04).
- **Steps:**
  1. Record the six §5.6 mutation operators: reverse a comparison operator; change a timeout constant; remove a condition from an interlock; invert a Boolean assignment; change an edge-triggered condition to a level-triggered condition; remove a state transition.
  2. Record the §5.6 design position: "I would make mutation detection a central product-quality measurement, not just a research appendix."
  3. Record the §5.6/§14.4 constraint: mutation operators must reflect the supported PLC language and runtime semantics; add the §14.4 operators (remove a machine-ready condition; accept a duplicate request; change a retained function-block state) as the CNC reference set.
  4. Require that selection validation reports D_M (P3.25–P3.26) per change class, and that a mutation the full suite does not detect is recorded as a full-suite gap, not as a selection success.
- **Deliverable / output:** Mutation-operator set for selection validation.
- **Acceptance criteria / exit check:**
  - [ ] The set lists all six §5.6 operators.
  - [ ] The set states the central-measurement design position.
  - [ ] The set adds the §14.4 CNC operators and the language/runtime-semantics constraint.
  - [ ] The set requires per-change-class D_M reporting and the full-suite-gap rule.
- **Owner role:** Analysis engineer
- **Dependencies:** P3.25.
- **Verification method:** Check against §5.6 and §14.4; a validation report template shows D_M per change class.
- **Risks / failure modes:** Mutations that do not represent meaningful failures make selection look effective (the §15 opening warning, context 13). Mitigation: operators tied to real language semantics + per-class reporting.

## P3.32 — Handover to Phase 4 (contracts + test specification)

- **Objective:** Hand over Phase 3 outputs to Phase 4 with a complete, checkable pack, and record what Phase 4 must not assume.
- **Trace:** system_design §8.2 (steps 5–6), §9; context 07 (§8.2)
- **Inputs / prerequisites:** P3.01–P3.31.
- **Steps:**
  1. List every Phase 3 deliverable with its location and status: graph-schema note (P3.01–P3.04), extraction rules (P3.05–P3.10), identity rules (P3.11), change-set specification (P3.12–P3.13), closure specification (P3.14–P3.15), theory notes (P3.16–P3.17, P3.28–P3.30), contract/test mapping rules (P3.18–P3.19), completeness and scope rules (P3.20–P3.24), metrics definitions (P3.25–P3.27), mutation-operator set (P3.31).
  2. State the Phase 4 entry condition: Phase 4 may start when the Phase 3 exit gate (CHECKLIST.md) is met; Phase 4 consumes P3.10 (contract/test edges — PLACEHOLDER until re-executed against frozen P4.01/P4.11, triggered by P4.01 step 5 / P4.11 step 5), P3.18–P3.19 (contract/test mapping), and P3.23–P3.24 (result/scope contract).
  3. Record the open questions Phase 4 inherits: OQ-18/OQ-19 (analysis versioning, confidence — P3.03 decides or leaves OPEN with owner), OQ-20/OQ-21/OQ-22 (contract schema, canonical state machine, deadline selection — Phase 4 owns), OQ-32/OQ-33 (D_M rule, metric reconciliation — P3.26–P3.27 decide or leave OPEN with owner).
  4. Record what Phase 4 must NOT assume: no canonical state machine exists; the §9.1/§9.3 sketches are illustrative, not frozen schemas; P3.10's contract/test edges are placeholders, not frozen rules; no backend is selected (spikes A/B/C are Phase 5).
- **Deliverable / output:** Handover pack index for Phase 4.
- **Acceptance criteria / exit check:**
  - [ ] The pack lists every P3.01–P3.31 deliverable with location + status.
  - [ ] The pack states the Phase 4 entry condition and the consumed outputs.
  - [ ] The pack lists the inherited open questions with owning phases.
  - [ ] The pack states what Phase 4 must not assume.
- **Owner role:** Architect
- **Dependencies:** P3.01–P3.31.
- **Verification method:** Checklist walk: every P3 deliverable appears in the pack; every inherited OQ names an owner.
- **Risks / failure modes:** Phase 4 builds on an illustrative sketch as if it were frozen. Mitigation: the must-not-assume list.
