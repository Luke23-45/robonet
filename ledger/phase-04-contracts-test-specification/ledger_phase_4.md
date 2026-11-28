# Ledger — Phase 4: Contracts and Test Specification

| Field | Value |
|---|---|
| Phase | Phase 4 — Contracts + test specification |
| Design trace | system_design §5.2, §5.4, §5.5, §6.2 (`contract-engine`, `test-catalog`), §8.1 (input 9), §8.5, §9 (§9.1–§9.4), §14.2, §14.3; context 08, 02, 12; main.md §6C, §8 (research question 4) |
| Gate | system_design §16 Gate 3 (Test contracts and execution, weeks 7–8) — this phase owns the contract and test-specification half of Gate 3; the execution half is Phase 5 |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Authority | `docs/foundations/main.md` (518 lines) and `docs/foundations/system_design.md` (2,110 lines, §§1–20) govern; `docs/context/` v5 FINALIZED 28 Nov 2026 is the working context, but v5 had NO fresh independent review, so every version/date/number acted on here was re-verified against a primary source in `RESEARCH.md`. Where the design and context disagree, the design wins; where the design is internally inconsistent, the inconsistency is recorded, not silently resolved. |
| Hard rules | Contracts must be specified, never inferred from variable names (§9). A partial run must never become an unqualified PASS (§8.5). Results are exactly `PASS` / `FAIL` / `INCONCLUSIVE` / `UNSUPPORTED` / `ERROR` / `CANCELLED`, each carrying a scope record (§8.5). Expected behaviour must never be derived automatically from the code under test (§6.2 `test-catalog` must-not). No safety/certification claims. No "CellGuard" name anywhere. No universal vendor-neutrality claim. No claim that reduced test time proves unselected tests safe (main.md §8). |

## How to use this ledger

- Every subtask has an ID (`P4.01`…), a design trace, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) at creation.
- Subtask IDs are stable: `P4.<nn>`. New subtasks added in review continue the sequence; never renumber existing IDs, because other phases cross-reference them.
- Cross-references: Phase 4 consumes P3.10 (contract/test edges — PLACEHOLDER until re-executed against the frozen P4.01/P4.11, verified by P4.33; see H-03), P3.18–P3.19 (contract/test mapping), and P3.23–P3.24 (result/scope contract). Phase 5 consumes the frozen contract schema (P4.01), the test-scenario format (P4.11), the clock-domain rules (P4.16–P4.17), and the property-monitor contract (P4.18–P4.20). Do not duplicate subtasks across phases; later phases reference `P4.xx` IDs.
- **Sequencing (v2, M-03):** work in dependency order, not ID order — P4.04 needs P4.16, P4.05 needs P4.18, P4.09 needs P4.11, P4.13 needs P4.16, P4.14 needs P4.18 (all numbered later).
- The §9.1 contract sketch and the §9.3 test sketch are ILLUSTRATIVE, not frozen schemas (context 08). This phase freezes real schemas to replace them; until frozen, the sketches are placeholders only.

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person.

---

## P4.01 — Freeze a real contract schema (replacing the illustrative sketch)

- **Objective:** Freeze a versioned contract schema with a registry/versioning policy, replacing the illustrative `workcell-ci.io/v1` sketch.
- **Trace:** system_design §9.1; context 08 (OQ-20); context 14 (OQ-20)
- **Inputs / prerequisites:** system_design §9.1; context 08 status flags; P3.10 (contract/test edges).
- **Steps:**
  1. Record the §9.1 status flags: the sketch is "an illustrative design sketch, not a finalized schema"; the schema IDs `workcell-ci.io/v1` and `workcell-ci.test/v1` are invented, with no registry or versioning policy.
  2. Define the frozen schema: the four §9.1 parts (signal declaration; state model; timing requirements; behavioural properties), each with required/optional fields, types, and validation rules.
  3. Define the schema registry and versioning policy: where schemas live, how versions are numbered, how a contract declares the schema version it conforms to, and how breaking vs non-breaking schema changes are handled.
  4. State that no contract is valid against the illustrative sketch once the frozen schema exists; existing sketch-based contracts must be migrated or marked invalid.
  5. Trigger the P3.10 re-execution: once this schema freezes, the Phase 3 owner re-executes P3.10 so the placeholder Implements contract / Exercises / Asserts edges are re-derived against the frozen schema; the Gate 2 placeholder status clears only when the re-executed P3.10 records it (verified by P4.33 — the re-execution verification subtask).
- **Deliverable / output:** Frozen contract schema + registry/versioning policy document.
- **Acceptance criteria / exit check:**
  - [ ] The document states the §9.1 illustrative status and the invented-ID flag.
  - [ ] The schema defines all four §9.1 parts with fields, types, and validation rules.
  - [ ] The registry/versioning policy is defined (location, numbering, breaking-change rule).
  - [ ] The document states the sketch-migration/invalidity rule, and the P3.10 re-execution trigger is recorded.
- **Owner role:** Architect
- **Dependencies:** None (first subtask).
- **Verification method:** A sketch-based contract (the §9.1 example) is checked against the frozen schema and either passes with named changes or is marked invalid — never silently accepted.
- **Risks / failure modes:** The illustrative sketch is treated as frozen and contracts are written against invented IDs. Mitigation: explicit sketch status + migration rule.

## P4.02 — Freeze the signal-declaration fields

- **Objective:** Freeze the signal-declaration part of the contract schema: identity, data type, direction, owner, polarity, and semantics for every signal.
- **Trace:** system_design §9.1, §9.2; context 08 (§9.1, §9.2)
- **Inputs / prerequisites:** P4.01.
- **Steps:**
  1. Record the §9.1 signal-declaration definition: identity, data type, direction, owner, polarity, semantics.
  2. Freeze the field set, using the §9.1 example signals as the worked example: `robot.load_request` (bool, robot_controller, to_plc, active_high, level, reset_condition robot_load_complete), `robot.grip_confirmed` (bool, robot_controller, to_plc, active_high, level), `machine.ready` (bool, cnc_controller, to_plc, active_high, level), `plc.load_permit` (bool, plc_controller, to_robot, active_high, level).
  3. Require that every signal in a contract declares all six fields; a signal missing any field is a schema-validation failure, not a default.
  4. Require that signal identity is stable across contract versions where identity can be established (same rule as §7.1 for program objects).
- **Deliverable / output:** Signal-declaration section of the frozen contract schema.
- **Acceptance criteria / exit check:**
  - [ ] The section defines all six §9.1 fields with types and allowed values.
  - [ ] The §9.1 example signals are reproduced with all fields.
  - [ ] The section states the missing-field validation failure rule.
  - [ ] The section states the stable-identity rule.
- **Owner role:** Architect
- **Dependencies:** P4.01.
- **Verification method:** Schema validation test: a signal missing `owner` fails validation; the four §9.1 example signals pass.
- **Risks / failure modes:** A signal without an owner is executed and its meaning is guessed from its name. Mitigation: missing-field failure rule (§9: must be specified, not inferred).

## P4.03 — Decide the canonical CNC state machine

- **Objective:** Resolve the three-way state-model inconsistency and record one canonical state machine (or record that none can be decided yet, with owner and evidence needed).
- **Trace:** system_design §5.2, §9.1, §14.2; context 08 (OQ-21), 02 (§5.2), 12; context 14 (OQ-21)
- **Inputs / prerequisites:** P4.01; context 08/12 inconsistency record.
- **Steps:**
  1. Record the three inconsistent lists: §5.2 (6 distinct states: IDLE, REQUESTED, LOADING, LOADED, PROCESSING, UNLOADING); §9.1 (5 states: idle, request_pending, loading, loaded, fault); §14.2 (10 rows: IDLE, REQUESTED, PERMITTED, LOADING, LOADED, PROCESSING, COMPLETE, UNLOADING, FAULT, plus the return to IDLE).
  2. Record the design's own statements: §5.2's diagram is "an example, not a universal CNC protocol" and "the actual state machine must come from the integrator's process specification"; §14.2's table is "an illustrative sequence" and "the real project may use different states or handshakes".
  3. Decide: either freeze one canonical machine (with states, transitions, and the process specification it comes from), or record NO CANONICAL STATE MACHINE with the owner and the evidence needed (an integrator's process specification) and the rule that no contract may be written against any one of the three lists until the decision is made.
  4. Record the decision as OPEN until the owner decides it; a recommended default must never be written up as decided.
- **Deliverable / output:** Canonical-state-machine decision record.
- **Acceptance criteria / exit check:**
  - [ ] The record lists all three inconsistent models with their state counts.
  - [ ] The record quotes the design's illustrative-status statements.
  - [ ] The record either freezes one machine (with its source specification) or records NO CANONICAL STATE MACHINE with owner + evidence needed.
  - [ ] The record states the no-contract-against-undecided-lists rule.
- **Owner role:** Architect
- **Dependencies:** P4.01.
- **Verification method:** Reviewer check that no contract in this phase names a state machine without citing the decision record.
- **Risks / failure modes:** A contract is built on the §9.1 five-state list and a real cell uses the §14.2 ten-row protocol. Mitigation: the decision record blocks contract authoring until the machine is decided.

## P4.04 — Freeze timing requirements and the deadline-selection rule

- **Objective:** Freeze the timing-requirements part of the contract schema and the rule by which deadline values are selected.
- **Trace:** system_design §9.1, §9.4; context 08 (OQ-22); context 14 (OQ-22)
- **Inputs / prerequisites:** P4.01; P4.16 (clock domains).
- **Steps:**
  1. Record the §9.1 timing-requirements definition: deadlines, timeouts, stability intervals, clock interpretation.
  2. Record the §9.1 flag: the 10-cycle deadline in the example is explicitly unselectable without a process specification and execution profile — do not treat 10 cycles as a real requirement.
  3. Define the deadline-selection rule: a deadline value may only be recorded with (a) the process specification it comes from, (b) the execution profile (task cycle time) it assumes, and (c) the clock domain it is expressed in (P4.16).
  4. Require that every timing requirement names its clock domain; a timing requirement without a clock domain is a schema-validation failure.
- **Deliverable / output:** Timing-requirements section of the frozen contract schema + deadline-selection rule.
- **Acceptance criteria / exit check:**
  - [ ] The section defines deadlines, timeouts, stability intervals, and clock interpretation.
  - [ ] The section states the 10-cycle flag.
  - [ ] The deadline-selection rule requires process specification + execution profile + clock domain.
  - [ ] The section states the missing-clock-domain validation failure rule.
- **Owner role:** Architect
- **Dependencies:** P4.01, P4.16.
- **Sequencing (v2, M-03):** complete P4.16 before this subtask (clock domains are numbered later); work in dependency order, not ID order.
- **Verification method:** A timing requirement with a bare "10" and no clock domain fails validation; the §9.1 example is flagged as illustrative, not a real requirement.
- **Risks / failure modes:** An illustrative 10-cycle deadline becomes a real test expectation. Mitigation: the selection rule + flag.

## P4.05 — Freeze the behavioural-properties part of the contract schema

- **Objective:** Freeze how behavioural properties (conditions that must hold throughout execution) are expressed in contracts.
- **Trace:** system_design §9.1, §5.5; context 08 (§9.1)
- **Inputs / prerequisites:** P4.01; P4.18 (temporal operators).
- **Steps:**
  1. Record the §9.1 example properties: `permit_requires_machine_ready` (invariant: `load_permit implies machine.ready`) and `request_has_bounded_response` (bounded_response: trigger `robot.load_request`, response `plc.load_permit`, deadline 10 plc_cycles — illustrative value, P4.04).
  2. Define the property record: `id`, `type` (invariant, bounded_response, and any further types from P4.18), the expression or trigger/response, and the clock semantics (P4.16).
  3. Require that every property reference only signals declared in the same contract (P4.02); a property referencing an undeclared signal is a schema-validation failure.
  4. Require that a property's type is one of the supported operator set (P4.18); an unsupported property type is a validation failure, not a warning.
- **Deliverable / output:** Behavioural-properties section of the frozen contract schema.
- **Acceptance criteria / exit check:**
  - [ ] The section reproduces the two §9.1 example properties.
  - [ ] The section defines the property record (id, type, expression/trigger-response, clock semantics).
  - [ ] The section states the declared-signal-only rule.
  - [ ] The section states the supported-type-only rule.
- **Owner role:** Architect
- **Dependencies:** P4.01, P4.18.
- **Sequencing (v2, M-03):** complete P4.18 before this subtask (temporal operators are numbered later); work in dependency order, not ID order.
- **Verification method:** A property referencing an undeclared signal fails validation; both §9.1 example properties validate (with the deadline flagged illustrative).
- **Risks / failure modes:** A property asserts over a signal the contract never declares, and the assertion silently passes or fails. Mitigation: declared-signal-only rule.

## P4.06 — Freeze the signal-semantics table (six semantics)

- **Objective:** Freeze the six signal semantics and their exact meanings, so no contract invents a seventh meaning ad hoc.
- **Trace:** system_design §9.2; context 08 (§9.2)
- **Inputs / prerequisites:** P4.02.
- **Steps:**
  1. Record the §9.2 table verbatim: Level (remains asserted while a condition holds); Rising edge (a low-to-high transition triggers an event); Falling edge (a high-to-low transition triggers an event); Latched (remains set until an explicit reset); Pulse (asserted for a bounded duration); State value (represents the current state in an enumerated protocol).
  2. State that the table is closed in v0.1: a signal's `semantics` field takes exactly one of these six values.
  3. Record the §9 consequence: `RobotReady = TRUE` alone tells us nothing about level/edge, latched, stale, owner, clearing, or acknowledgement — all of it must be specified (P4.02, P4.07).
  4. Require that a test asserting an edge semantic checks the transition, not the level (see P4.18 `rising_edge`).
- **Deliverable / output:** Signal-semantics table in the contract schema.
- **Acceptance criteria / exit check:**
  - [ ] The table reproduces all six §9.2 semantics with the §9.2 meanings.
  - [ ] The table states the closed-set rule.
  - [ ] The table states the `RobotReady = TRUE` insufficiency.
  - [ ] The table states the edge-assertion rule.
- **Owner role:** Architect
- **Dependencies:** P4.02.
- **Verification method:** Check against §9.2; a contract using a seventh semantics value fails validation.
- **Risks / failure modes:** A level signal is tested as if it were an edge (or vice versa) and a real handshake failure is missed. Mitigation: closed table + edge-assertion rule.

## P4.07 — Freeze polarity, ownership, freshness, reset, and interruption rules

- **Objective:** Freeze the remaining signal attributes §9.2 requires: polarity, default/invalid states, ownership, freshness/sequence, acknowledgement, clearing/reset, and post-interruption behaviour.
- **Trace:** system_design §9.2; context 08 (§9.2)
- **Inputs / prerequisites:** P4.02, P4.06.
- **Steps:**
  1. Record the §9.2 list verbatim: active-high/active-low polarity; default and invalid states; signal ownership; freshness and sequence information where available; whether an acknowledgment is required; how signals are cleared or reset; what happens after a communication interruption.
  2. Define each attribute's field and allowed values in the schema (e.g. polarity: `active_high` | `active_low`; acknowledgement: required/not-required with the acknowledging signal named).
  3. Require that a contract states the post-interruption behaviour for every signal (or explicitly records it as unspecified, which makes any test relying on it INCONCLUSIVE rather than PASS — P4.20).
  4. Require that default and invalid states are declared for every signal; an undeclared default is a schema-validation failure.
- **Deliverable / output:** Signal-attribute rules in the contract schema.
- **Acceptance criteria / exit check:**
  - [ ] The rules cover all seven §9.2 attribute areas.
  - [ ] Each attribute has defined fields and allowed values.
  - [ ] The rules state the post-interruption requirement and its INCONCLUSIVE consequence.
  - [ ] The rules state the undeclared-default validation failure rule.
- **Owner role:** Architect
- **Dependencies:** P4.02, P4.06.
- **Verification method:** Check against §9.2; a contract with no post-interruption behaviour for a signal is flagged, and a test relying on it is specified as INCONCLUSIVE.
- **Risks / failure modes:** After a communication interruption, a stale signal is read as fresh and a test passes wrongly. Mitigation: post-interruption rule + INCONCLUSIVE consequence.

## P4.08 — Record the ABB "High active handshake" note correctly (ABB-specific)

- **Objective:** Record the ABB handshake recommendation with ABB's own term and its ABB-specific scope, so it is never generalised into a universal protocol.
- **Trace:** system_design §9.2; context 08 (ABB handshake)
- **Inputs / prerequisites:** RESEARCH.md §2 (ABB source verified in context v5).
- **Steps:**
  1. Record the verified source: ABB, *Application manual — RAPID development guidelines for handling applications*, 3HAC046417-001, RobotWare 5.15, 2013, p. 15: "a 'High active handshake' must always be used… A non-existent OK signal is not to be evaluated automatically as an OK indication, since on account of wire breakage or defective sensors…" (context 08).
  2. Record the design's paraphrase flag: §9.2's "a positive, active handshake" is a paraphrase; use ABB's term "High active handshake" when citing ABB.
  3. Record the second ABB rule from the same manual (context 08): only the edge of the PLC signal is evaluated; pulse signals are not permissible to the robot.
  4. State the scope: both are ABB-specific engineering recommendations, not a universal protocol specification; the contract format must allow engineers to document such behaviour, not impose a universal handshake (§9.2).
- **Deliverable / output:** ABB handshake note in the contract schema's guidance.
- **Acceptance criteria / exit check:**
  - [ ] The note cites the ABB manual with document number, version, year, and page.
  - [ ] The note uses ABB's term "High active handshake" and flags the design's paraphrase.
  - [ ] The note records the edge-only / no-pulse rule.
  - [ ] The note states the ABB-specific scope and the document-don't-impose rule.
- **Owner role:** Architect
- **Dependencies:** None (may run in parallel).
- **Verification method:** Citation check against context 08; a text search confirms "positive, active handshake" does not appear as an ABB attribution anywhere in Phase 4.
- **Risks / failure modes:** An ABB-specific rule is imposed on a non-ABB cell and a valid handshake is rejected. Mitigation: explicit scope statement.

## P4.09 — Resolve the §9.1/§9.3 signal-set inconsistency

- **Objective:** Resolve the inconsistency between the signals declared in §9.1 and the signals used in §9.3, before any contract or test is frozen against either set.
- **Trace:** system_design §9.1, §9.3; context 08 (§9.3 flag, OQ-20); context 14 (OQ-20)
- **Inputs / prerequisites:** P4.01, P4.02, P4.11.
- **Steps:**
  1. Record the inconsistency: §9.1 declares `robot.load_request`, `robot.grip_confirmed`, `machine.ready`, `plc.load_permit`. §9.3 additionally uses `machine.door_open`, `robot.fault`, `plc.start_machining`, `robot.load_complete` — none of them declared in §9.1 (context 08).
  2. Decide for each of the four undeclared signals: declare it in the contract (with all P4.02 fields) or remove its use from the test scenario; record the decision per signal.
  3. Require that the frozen contract's signal set and the frozen test suite's signal set are checked against each other (P4.12) and that the check is part of schema validation.
  4. Record the resolution in the contract schema document, naming the four signals and their dispositions.
- **Deliverable / output:** Signal-set reconciliation record.
- **Acceptance criteria / exit check:**
  - [ ] The record lists all four undeclared signals.
  - [ ] Each of the four has a recorded disposition (declared with fields, or removed from tests).
  - [ ] The record requires the contract/test signal-set cross-check.
  - [ ] The record is filed in the contract schema document.
- **Owner role:** Architect
- **Dependencies:** P4.01, P4.02, P4.11.
- **Sequencing (v2, M-03):** complete P4.11 before this subtask (the test-scenario format is numbered later); work in dependency order, not ID order.
- **Verification method:** Cross-check: every signal in the frozen test suite appears in the frozen contract with all six P4.02 fields.
- **Risks / failure modes:** A test asserts over `plc.start_machining` while no contract declares it, and the assertion's meaning is undefined. Mitigation: reconciliation + cross-check.

## P4.10 — Resolve the door-precondition question

- **Objective:** Decide what `machine.door_open` means: a test precondition, an admission condition, or both — and record the decision before any test uses it.
- **Trace:** system_design §9.3, §14.3; context 08 (door flag, OQ-29); context 14 (OQ-29)
- **Inputs / prerequisites:** P4.09; context 08 door flag.
- **Steps:**
  1. Record the flag: §9.3 requires `machine.door_open == true` as a precondition, while §14.3 says "Door not confirmed open → Loading is not permitted". The relationship between "door open" as a precondition and as an admission condition is unexplained; do not treat it as a verified interlock (context 08).
  2. Decide: either (a) door-open is a precondition (the test setup guarantees it, and the test does not verify the door logic), or (b) door-open is an admission condition (the PLC must refuse loading when it is false, and a test verifies that refusal), or (c) both, with the two roles distinguished in the test and contract text.
  3. Require that the decision names the process specification it comes from; if no specification exists, record the question OPEN with owner and evidence needed, and forbid any test from treating door-open as a verified interlock until then.
  4. Record the decision in the contract schema document and in the affected test scenarios.
- **Deliverable / output:** Door-precondition decision record.
- **Acceptance criteria / exit check:**
  - [ ] The record states the §9.3/§14.3 flag.
  - [ ] The record decides precondition vs admission vs both, or records OPEN with owner + evidence.
  - [ ] The record names the source process specification (or records its absence).
  - [ ] The record states the no-verified-interlock rule while OPEN.
- **Owner role:** Architect
- **Dependencies:** P4.09.
- **Verification method:** Reviewer check that no test scenario asserts door behaviour beyond the recorded decision.
- **Risks / failure modes:** A test "passes" because the door was open in setup, while the PLC would have permitted loading with the door unconfirmed. Mitigation: the decision record + the no-interlock rule.

## P4.11 — Freeze the test-scenario format (five parts, YAML + JSON Schema)

- **Objective:** Freeze the versioned test-scenario format: YAML, human-readable, validated by a versioned JSON Schema, with the five §9.3 parts.
- **Trace:** system_design §9.3; context 08 (§9.3); main.md §6C
- **Inputs / prerequisites:** P4.01.
- **Steps:**
  1. Record the §9.3 format decision: tests are version-controlled and human-readable YAML with a versioned JSON Schema for structural validation.
  2. Freeze the five parts: (1) initial conditions; (2) input stimulation; (3) execution control; (4) expected behaviour; (5) cleanup and reset.
  3. Freeze the schema identity: a test declares its schema version; the schema IDs `workcell-ci.test/v1` from §9.3 is illustrative (P4.01) and the frozen ID and versioning policy come from the registry defined in P4.01.
  4. Require that a test file failing JSON Schema validation is rejected before execution, never executed with a warning.
  5. Trigger the P3.10 re-execution for the Exercises/Asserts edges: once this format freezes (with P4.01), the Phase 3 owner re-executes P3.10; the Gate 2 placeholder status clears only then (verified by P4.33).
- **Deliverable / output:** Frozen test-scenario schema + format document.
- **Acceptance criteria / exit check:**
  - [ ] The document states the YAML + versioned JSON Schema decision.
  - [ ] The document defines all five §9.3 parts with fields.
  - [ ] The document defines the frozen schema ID and versioning policy.
  - [ ] The document states the validation-failure rejection rule, and the P3.10 re-execution trigger (with P4.01) is recorded.
- **Owner role:** Architect
- **Dependencies:** P4.01.
- **Verification method:** The §9.3 example test is checked against the frozen schema and either passes with named changes or is marked illustrative-only.
- **Risks / failure modes:** Tests are written against the illustrative sketch and later fail to validate. Mitigation: frozen ID + rejection rule.

## P4.12 — Validate test scenarios against the real controller signal mapping

- **Objective:** Specify the pre-execution check that a test specification matches the actual controller's signal mapping and process requirements.
- **Trace:** system_design §9.3; context 08 (§9.3)
- **Inputs / prerequisites:** P4.11, P4.09.
- **Steps:**
  1. Record the §9.3 rule verbatim in substance: "The names and conditions are illustrative. The test specification must be checked against the actual controller's signal mapping and process requirements before execution."
  2. Define the check: every signal a test references must exist in the contract (P4.09 cross-check) and in the controller's I/O mapping; every precondition must be achievable in the test environment; every expected behaviour must name a declared signal or property.
  3. Define the outcome: a test failing the check is not executed; the failure is recorded with the mismatched signal or condition named.
  4. Require the check to run on every execution, not only on first authoring (mappings change; P3.12 class 5).
- **Deliverable / output:** Pre-execution validation-check specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification states the §9.3 rule.
  - [ ] The specification defines the three-part check (contract, I/O mapping, achievability).
  - [ ] The specification defines the not-executed outcome with named mismatch.
  - [ ] The specification requires the check on every execution.
- **Owner role:** Test engineer
- **Dependencies:** P4.11, P4.09.
- **Verification method:** A test referencing a signal absent from the I/O mapping is rejected pre-execution with the signal named.
- **Risks / failure modes:** A test runs against a remapped controller and its assertions check the wrong signals. Mitigation: per-execution check.

## P4.13 — Freeze the stimulus model

- **Objective:** Freeze how input stimulation is expressed: timed steps that set signals, tied to a clock domain.
- **Trace:** system_design §9.3, §9.4; context 08 (§9.3)
- **Inputs / prerequisites:** P4.11, P4.16.
- **Steps:**
  1. Record the §9.3 stimulus example: `- at_cycle: 0, set: { robot.load_request: true }` and `- at_cycle: 2, set: { robot.grip_confirmed: true }`.
  2. Define the stimulus record: a step has a time (in the test's clock domain, P4.16), a set of signal assignments, and optionally a condition for conditional stimulation.
  3. Require that every stimulus signal is declared in the contract (P4.09) and that the stimulus time's clock domain matches the test's declared domain.
  4. Require that stimulus ordering is explicit (steps are ordered; simultaneous steps are explicitly marked, never implied by file order alone).
- **Deliverable / output:** Stimulus-model section of the test-scenario schema.
- **Acceptance criteria / exit check:**
  - [ ] The section reproduces the §9.3 stimulus example.
  - [ ] The section defines the stimulus record (time, assignments, optional condition).
  - [ ] The section states the declared-signal and clock-domain rules.
  - [ ] The section states the explicit-ordering rule.
- **Owner role:** Test engineer
- **Dependencies:** P4.11, P4.16.
- **Sequencing (v2, M-03):** complete P4.16 before this subtask; work in dependency order, not ID order.
- **Verification method:** A stimulus step with a time in a different clock domain than the test's declared domain fails validation.
- **Risks / failure modes:** Stimulus is applied at the wrong cycle because the clock domain was assumed. Mitigation: domain-match rule.

## P4.14 — Freeze the expectation types

- **Objective:** Freeze the expectation types a test may assert, and their exact evaluation semantics.
- **Trace:** system_design §9.3, §5.5; context 08 (§9.3)
- **Inputs / prerequisites:** P4.11, P4.18.
- **Steps:**
  1. Record the §9.3 example expectations: bounded_response (trigger `robot.load_request`, response `plc.load_permit`, max_cycles 10 — illustrative value); invariant (`plc.load_permit implies machine.ready`); forbidden (event `plc.start_machining`, until `robot.load_complete`).
  2. Define each expectation type's evaluation semantics against the execution trace: what counts as satisfied, what counts as violated, and what counts as unevaluable (missing evidence → INCONCLUSIVE, P4.20).
  3. Require that every expectation names its clock domain (P4.16) where it involves time.
  4. State that the expectation-type set is closed in v0.1 to the types defined here plus the P4.18 operators; a new type needs a recorded decision.
- **Deliverable / output:** Expectation-types section of the test-scenario schema.
- **Acceptance criteria / exit check:**
  - [ ] The section reproduces the three §9.3 example expectations.
  - [ ] The section defines satisfied/violated/unevaluable for each type.
  - [ ] The section states the clock-domain rule.
  - [ ] The section states the closed-type rule.
- **Owner role:** Test engineer
- **Dependencies:** P4.11, P4.18.
- **Sequencing (v2, M-03):** complete P4.18 before this subtask; work in dependency order, not ID order.
- **Verification method:** For each expectation type, a trace example is evaluated by hand and the verdict matches the defined semantics.
- **Risks / failure modes:** An expectation that cannot be evaluated from the trace is reported as passed. Mitigation: unevaluable → INCONCLUSIVE (P4.20).

## P4.15 — Freeze cleanup and reset semantics

- **Objective:** Freeze what cleanup and reset mean after a test, so tests do not leak state into each other.
- **Trace:** system_design §9.3, §10.1 (`reset_controller`); context 08 (§9.3)
- **Inputs / prerequisites:** P4.11; Phase 5 backend reset capability (P5.26) as a cross-reference.
- **Steps:**
  1. Record the §9.3 reset example: `restore_initial_state: true`.
  2. Define the reset record: whether initial state is restored, which signals/state are restored, and what "initial state" means for the test's target (controller + test doubles).
  3. Require that a test declares its reset behaviour; a test with no reset declaration is a schema-validation failure.
  4. State the consequence: if the backend cannot perform the declared reset (capability `reset` absent, Phase 5 P5.02), the test is not executed and the result is UNSUPPORTED, not a pass.
- **Deliverable / output:** Cleanup/reset section of the test-scenario schema.
- **Acceptance criteria / exit check:**
  - [ ] The section reproduces the §9.3 reset example.
  - [ ] The section defines the reset record.
  - [ ] The section states the missing-reset-declaration validation failure rule.
  - [ ] The section states the backend-cannot-reset consequence (not executed; UNSUPPORTED).
- **Owner role:** Test engineer
- **Dependencies:** P4.11.
- **Verification method:** A test with no reset declaration fails validation; a backend without the `reset` capability yields UNSUPPORTED for a reset-requiring test.
- **Risks / failure modes:** Retained FB state from one test leaks into the next and a failure is misattributed. Mitigation: mandatory reset declaration + capability check.

## P4.16 — Freeze the clock domains (plc_cycles, monotonic_time; simulation_time later)

- **Objective:** Freeze the two v0.1 clock domains and the rule for adding `simulation_time` later.
- **Trace:** system_design §9.4, §5.4; context 08 (§9.4); system_design §18 ADR-007
- **Inputs / prerequisites:** P3.30 (two-forms-of-time note).
- **Steps:**
  1. Record the §9.4 domains: `plc_cycles` (number of executions of a specified PLC task); `monotonic_time` (measured elapsed time from a defined runtime clock); `simulation_time` (time in a virtual plant/simulation environment — add later).
  2. Require that a test names its clock domain and the corresponding runtime profile (§9.4).
  3. Require that a `plc_cycles` deadline names the PLC task it counts executions of; a cycle count without a named task is a schema-validation failure.
  4. State the later-addition rule: `simulation_time` may be added only with a recorded decision defining its clock source and its relationship to the other two domains.
- **Deliverable / output:** Clock-domains section of the test-scenario schema.
- **Acceptance criteria / exit check:**
  - [ ] The section defines all three domains with the §9.4 meanings.
  - [ ] The section states the name-domain-and-runtime-profile rule.
  - [ ] The section states the named-task rule for `plc_cycles`.
  - [ ] The section states the later-addition rule for `simulation_time`.
- **Owner role:** Architect
- **Dependencies:** P3.30.
- **Verification method:** A test with a `plc_cycles` deadline and no named task fails validation; a test with no clock domain fails validation.
- **Risks / failure modes:** A deadline is evaluated against the wrong task's cycle count. Mitigation: named-task rule.

## P4.17 — Enforce the never-silent-cycle-to-millisecond-conversion rule

- **Objective:** Specify the prohibition on silently converting cycle-based requirements to milliseconds, with the exact failure mode it prevents.
- **Trace:** system_design §9.4; context 08 (§9.4); system_design §18 ADR-007
- **Inputs / prerequisites:** P4.16.
- **Steps:**
  1. Record the §9.4 rule verbatim in substance: "We will never silently convert cycle-based requirements to milliseconds."
  2. Record the §9.4 reasoning: a ten-cycle deadline on a 10 ms task is not automatically equivalent to a 100 ms wall-clock deadline — scheduling, execution overhead, missed cycles, other tasks, and runtime behaviour matter.
  3. Define the conversion rule: a cycle-based deadline may only be expressed in wall-clock time if a recorded conversion exists for the specific runtime profile (task cycle time, scheduling, overhead bounds), and the conversion and its assumptions are recorded with the test; otherwise the test is evaluated in `plc_cycles` or reported INCONCLUSIVE.
  4. Require that any tool performing a conversion records it in the evidence (which conversion, which assumptions, which profile) so it is auditable.
- **Deliverable / output:** Conversion-prohibition rule in the clock-domains section.
- **Acceptance criteria / exit check:**
  - [ ] The rule states the §9.4 prohibition.
  - [ ] The rule states the §9.4 reasoning (10 cycles ≠ 100 ms automatically).
  - [ ] The rule defines the recorded-conversion exception with its conditions.
  - [ ] The rule requires conversions to be recorded in the evidence.
- **Owner role:** Architect
- **Dependencies:** P4.16.
- **Verification method:** A test with a cycle deadline and no recorded conversion is evaluated in `plc_cycles`; a reviewer confirms no millisecond value appears in its evidence.
- **Risks / failure modes:** A 10-cycle deadline is checked as 100 ms on a loaded controller and a late response passes. Mitigation: prohibition + recorded-conversion exception.

## P4.18 — Freeze the temporal-property operator set (the design's six, NOT Lamport's)

- **Objective:** Freeze the six temporal operators with exact meanings, and record that they are the design's invention, not Lamport's.
- **Trace:** system_design §5.5; context 02 (§5.5), 08 (Temporal operators)
- **Inputs / prerequisites:** RESEARCH.md §1 (Lamport 1994 verified); system_design §5.5.
- **Steps:**
  1. Record the §5.5 operator table verbatim: `always` (condition must hold throughout the trace); `eventually_within` (an event must occur before a defined deadline); `never_until` (an event is forbidden until another condition occurs); `sequence` (events must occur in a specified order); `stable_for` (a condition must remain true for a specified interval); `rising_edge` (a signal must exhibit a valid low-to-high transition).
  2. Record the attribution flag (context 02, 08): these six operators are the design's own invention, NOT Lamport's. Lamport 1994 is the temporal-logic foundation; the operator set is proposed by the design ("For example, use a small supported set of operators").
  3. Define each operator's evaluation semantics against a trace, including its clock semantics (P4.16) and what counts as unevaluable.
  4. State that the operator set is closed in v0.1; a new operator needs a recorded decision.
- **Deliverable / output:** Temporal-operator set in the contract schema.
- **Acceptance criteria / exit check:**
  - [ ] The set reproduces all six §5.5 operators with the §5.5 meanings.
  - [ ] The set states the attribution flag (design's invention, not Lamport's).
  - [ ] The set defines evaluation semantics + clock semantics per operator.
  - [ ] The set states the closed-set rule.
- **Owner role:** Architect
- **Dependencies:** P4.01.
- **Sequencing (v2, M-03):** complete this subtask before P4.05 (behavioural properties are expressed with these operators); work in dependency order, not ID order.
- **Verification method:** Check against §5.5; a text search confirms no Phase 4 document attributes the operator set to Lamport.
- **Risks / failure modes:** The operator set is cited as Lamport's and a reviewer treats it as peer-reviewed formalism. Mitigation: explicit attribution flag.

## P4.19 — Specify the limited property monitor (not a general theorem prover)

- **Objective:** Specify the limited property-monitoring engine that evaluates temporal properties against recorded execution events.
- **Trace:** system_design §5.5; context 02 (§5.5)
- **Inputs / prerequisites:** P4.18; P4.14.
- **Steps:**
  1. Record the §5.5 scope verbatim in substance: build a limited property-monitoring engine for the initial release, not a general-purpose theorem prover.
  2. Define the monitor's inputs (execution trace + property set), its outputs (per-property satisfied/violated/unevaluable), and its limits (only the P4.18 operators; only the declared clock domains; no proof beyond the recorded trace).
  3. Record the §5.5 example properties the monitor must handle: a load permission must never be granted while the machine is not ready; every accepted load request must eventually be completed or explicitly rejected; a fault must prevent the normal process from progressing until the specified recovery conditions are met; a completion signal must not be interpreted as valid after the associated process has been cancelled.
  4. State that the monitor evaluates properties against the trace as recorded; it does not infer events the backend did not record.
- **Deliverable / output:** Property-monitor specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification states the limited-engine scope.
  - [ ] The specification defines inputs, outputs, and limits.
  - [ ] The specification lists the four §5.5 example properties as required coverage.
  - [ ] The specification states the recorded-trace-only rule.
- **Owner role:** Test engineer
- **Dependencies:** P4.18, P4.14.
- **Verification method:** Each of the four §5.5 example properties is evaluated by hand against a sample trace and the verdict matches the specification.
- **Risks / failure modes:** The monitor is presented as proving properties beyond the recorded trace. Mitigation: recorded-trace-only rule + limited-scope statement.

## P4.20 — Specify the missing-timing-evidence rule (UNSUPPORTED or INCONCLUSIVE, never PASS)

- **Objective:** Specify that when a backend cannot provide the timing evidence a property needs, the result is `UNSUPPORTED` or `INCONCLUSIVE`, not a pass.
- **Trace:** system_design §5.5, §8.5; context 02 (§5.5), 08 (Temporal operators)
- **Inputs / prerequisites:** P4.19; P3.23 (result/scope contract).
- **Steps:**
  1. Record the §5.5 rule: each property must specify its clock semantics; if an execution backend cannot provide the required timing evidence, the result must be `UNSUPPORTED` or `INCONCLUSIVE`, not a pass.
  2. Define the choice: `UNSUPPORTED` when the backend lacks the capability (e.g. no cycle counting for a `plc_cycles` property); `INCONCLUSIVE` when the evidence is insufficient for another reason (e.g. trace gaps); record the decision rule.
  3. Require that the property evaluation record names the missing evidence.
  4. Tie to P3.24: the CI interface must surface the `UNSUPPORTED`/`INCONCLUSIVE` result with its scope, never as a pass.
- **Deliverable / output:** Missing-timing-evidence rule in the property-monitor specification.
- **Acceptance criteria / exit check:**
  - [ ] The rule states the §5.5 requirement.
  - [ ] The rule defines the UNSUPPORTED vs INCONCLUSIVE choice.
  - [ ] The rule requires the missing evidence to be named.
  - [ ] The rule ties to the P3.24 CI reporting rule.
- **Owner role:** Test engineer
- **Dependencies:** P4.19, P3.23.
- **Verification method:** A property requiring cycle evidence run on a backend without cycle counting yields UNSUPPORTED with the missing evidence named.
- **Risks / failure modes:** A timing property passes because the backend silently supplied no timing data. Mitigation: the rule + the named-evidence requirement.

## P4.21 — Specify DES-based contract state testing

- **Objective:** Specify how the discrete-event state/event model is used to test contract state transitions.
- **Trace:** system_design §5.2, §9.1; context 02 (§5.2)
- **Inputs / prerequisites:** P4.03 (canonical state machine decision); P3.28.
- **Steps:**
  1. State the design use (§5.2): the DES approach gives the formal language for allowed and forbidden transitions and the basis for testing machine-state transitions and robot–PLC communication protocols.
  2. Define contract state testing: for the decided state machine (P4.03), tests must cover allowed transitions (each transition exercised) and forbidden transitions (each forbidden transition attempted and shown refused or absent).
  3. Require that a contract test names the state machine and version it tests against; a test naming no state machine is a schema-validation failure.
  4. State that if P4.03 records NO CANONICAL STATE MACHINE, contract state testing is blocked (recorded as blocked, not improvised from any one of the three lists).
- **Deliverable / output:** DES contract-testing rules in the test-scenario schema guidance.
- **Acceptance criteria / exit check:**
  - [ ] The rules state the §5.2 design use.
  - [ ] The rules define allowed- and forbidden-transition coverage.
  - [ ] The rules state the named-state-machine requirement.
  - [ ] The rules state the blocked-while-undecided consequence.
- **Owner role:** Test engineer
- **Dependencies:** P4.03, P3.28.
- **Verification method:** A contract test with no named state machine fails validation; a forbidden-transition test is present for each forbidden transition of the decided machine.
- **Risks / failure modes:** Forbidden transitions are never tested and an illegal transition goes unnoticed. Mitigation: forbidden-transition coverage rule.

## P4.22 — Freeze test-catalog versioning and the must-nots

- **Objective:** Freeze how the versioned test catalog is stored and versioned, and enforce the §6.2 `test-catalog` must-nots.
- **Trace:** system_design §6.2, §9.3, §18 ADR-008; context 08 (Traces)
- **Inputs / prerequisites:** P4.11.
- **Steps:**
  1. Record the §6.2 `test-catalog` definition: store versioned test scenarios and assertions; must NOT derive expected behaviour automatically from the code under test.
  2. Define catalog versioning: tests are version-controlled files; each version is immutable; a test version is identified by (test id, version, content hash); changing a test creates a new version, never edits the old one (ADR-008: tests and evidence are immutable and versioned).
  3. Define the catalog index: which tests exist, which contract each targets, which backend capabilities each requires (Phase 5 P5.02).
  4. Enforce the must-not: any tooling that generates expected behaviour from the code under test is prohibited; expected behaviour comes only from the contract/process specification and qualified review (main.md §2, ADR-010).
- **Deliverable / output:** Test-catalog versioning rules.
- **Acceptance criteria / exit check:**
  - [ ] The rules reproduce the §6.2 must-not.
  - [ ] The rules define immutable versioning with (id, version, hash).
  - [ ] The rules define the catalog index (tests, contracts, required capabilities).
  - [ ] The rules prohibit auto-derived expected behaviour.
- **Owner role:** Architect
- **Dependencies:** P4.11.
- **Verification method:** A test file edited in place (same version, different content) is detected by hash mismatch; a generated-expectation tool is absent from the catalog tooling list.
- **Risks / failure modes:** Expected behaviour is generated from the code under test and the test tautologically passes. Mitigation: the must-not + immutability rule.

## P4.23 — Freeze the contract-engine module boundary

- **Objective:** Freeze the `contract-engine` module boundary: what it defines, and what it must not do.
- **Trace:** system_design §6.2; context 08 (Traces)
- **Inputs / prerequisites:** P4.01, P4.11.
- **Steps:**
  1. Record the §6.2 `contract-engine` definition: define robot–PLC and machine-interface behaviour; must NOT generate safety logic.
  2. Define the module's responsibilities in this phase: contract schema validation, contract versioning, signal/semantics enforcement, property-type enforcement.
  3. Define its interfaces: it consumes contracts and the dependency graph (P3.10) and produces validated contracts for the selection engine (P3.18) and the execution planner (Phase 5).
  4. State that the module never executes PLC code and never generates safety logic; any safety-related logic in a contract is out of scope and must be rejected.
- **Deliverable / output:** Contract-engine boundary note.
- **Acceptance criteria / exit check:**
  - [ ] The note reproduces the §6.2 definition and must-not.
  - [ ] The note defines the module's responsibilities.
  - [ ] The note defines its interfaces (consumes/produces).
  - [ ] The note states the no-execution / no-safety-logic rules.
- **Owner role:** Architect
- **Dependencies:** P4.01, P4.11.
- **Verification method:** Check against §6.2; reviewer confirms no contract-engine deliverable executes code or generates safety logic.
- **Risks / failure modes:** Contract tooling drifts into generating interlock logic. Mitigation: explicit must-not + rejection rule.

## P4.24 — Tie contract evaluation to the §8.5 result/scope semantics

- **Objective:** Specify how contract-evaluation outcomes map to the §8.5 result values and scope records.
- **Trace:** system_design §8.5, §9; context 07 (§8.5); P3.23–P3.24
- **Inputs / prerequisites:** P4.14, P4.19–P4.20; P3.23.
- **Steps:**
  1. Map evaluation outcomes: all expectations satisfied → the test's contribution to the run result per §8.5 (PASS only if the declared full suite passed, P3.23); any expectation violated → FAIL; any expectation unevaluable → INCONCLUSIVE; any required capability absent → UNSUPPORTED; infrastructure failure → ERROR; run cancelled → CANCELLED.
  2. Require that a contract evaluation always carries the scope record (P3.23) and that a partial-scope pass is reported scoped (P3.24).
  3. Require that a violated invariant is reported with the property id, the trace position, and the offending signal values.
  4. State that a contract change between test authoring and execution invalidates the test until re-validated (P4.12).
- **Deliverable / output:** Contract-evaluation result mapping in the test-scenario schema guidance.
- **Acceptance criteria / exit check:**
  - [ ] The mapping covers all six §8.5 values.
  - [ ] The mapping requires the scope record on every evaluation.
  - [ ] The mapping requires violated-invariant reporting (property id, trace position, values).
  - [ ] The mapping states the contract-change invalidation rule.
- **Owner role:** Test engineer
- **Dependencies:** P4.14, P4.19, P3.23.
- **Verification method:** For each of the six values, a sample evaluation shows the correct mapping; a scoped partial pass is rendered with scope visible.
- **Risks / failure modes:** A violated invariant is reported as a generic FAIL with no trace position, making diagnosis impossible. Mitigation: reporting requirement.

## P4.25 — Freeze the CNC reference contract (cnc.load-handshake v1)

- **Objective:** Produce the frozen CNC load-handshake reference contract from the §9.1 sketch, with all decisions recorded.
- **Trace:** system_design §9.1, §14.2; context 08 (§9.1), 12
- **Inputs / prerequisites:** P4.01–P4.10.
- **Steps:**
  1. Take the §9.1 sketch as the starting point (id `cnc.load-handshake`, version 1, the four declared signals, the five illustrative states, the two example properties) and record that it is a sketch being frozen, not a frozen schema being copied.
  2. Apply P4.02–P4.10: complete all signal fields; apply the P4.03 state-machine decision (or record the contract as blocked if NO CANONICAL STATE MACHINE); replace the illustrative 10-cycle deadline per P4.04; resolve the §9.1/§9.3 signal set per P4.09; apply the door decision per P4.10.
  3. Add the handshake variants §9.1 requires to be modelled explicitly where the protocol needs them: request acknowledgement, request retention until acknowledgement, and a separate completion acknowledgement (P4.26).
  4. Validate the frozen contract against the frozen schema (P4.01) and record the validation result.
- **Deliverable / output:** Frozen reference contract `cnc.load-handshake` v1 (or a blocked-contract record if P4.03 is undecided).
- **Acceptance criteria / exit check:**
  - [ ] The contract is derived from the §9.1 sketch with the derivation recorded.
  - [ ] All P4.02–P4.10 decisions are applied (or the contract is recorded blocked with the blocking decision named).
  - [ ] The handshake variants are modelled (P4.26) or explicitly recorded as not required with rationale.
  - [ ] The contract validates against the frozen schema.
- **Owner role:** Test engineer
- **Dependencies:** P4.01–P4.10.
- **Verification method:** Schema validation run; reviewer check that no illustrative value (e.g. the 10-cycle deadline) survives unflagged.
- **Risks / failure modes:** The sketch is copied verbatim and its illustrative values become real requirements. Mitigation: per-decision application checklist.

## P4.26 — Model the handshake variants explicitly (acknowledgement, retention, completion acknowledgement)

- **Objective:** Specify how protocols requiring acknowledgement, retention, and separate completion acknowledgement are modelled in contracts.
- **Trace:** system_design §9.1; context 08 (§9.1)
- **Inputs / prerequisites:** P4.01, P4.03.
- **Steps:**
  1. Record the §9.1 requirement: the sketch "does not express every real industrial handshake. For example, if a protocol requires request acknowledgement, request retention until acknowledgement, and a separate completion acknowledgement, those transitions must be modeled explicitly."
  2. Define the modelling pattern: an acknowledgement is a named signal with owner, direction, and semantics; retention is a state/property (the request remains asserted until the acknowledgement is observed); completion acknowledgement is a distinct transition in the state model, not the same signal reused.
  3. Require that a contract states, for each request signal, whether acknowledgement is required, which signal acknowledges it, and whether the request is retained until acknowledged.
  4. Work the pattern through the `cnc.load-handshake` reference contract (P4.25) if the CNC protocol requires it, or record that it does not with the process specification cited.
- **Deliverable / output:** Handshake-variant modelling pattern in the contract schema guidance.
- **Acceptance criteria / exit check:**
  - [ ] The pattern states the §9.1 requirement.
  - [ ] The pattern defines acknowledgement, retention, and completion-acknowledgement modelling.
  - [ ] The pattern requires per-request acknowledgement declarations.
  - [ ] The pattern is applied to (or explicitly ruled out for) the reference contract.
- **Owner role:** Test engineer
- **Dependencies:** P4.01, P4.03.
- **Verification method:** A protocol with acknowledgement + retention is modelled and the model shows the retention property; a reviewer confirms the completion acknowledgement is a distinct transition.
- **Risks / failure modes:** A request is assumed acknowledged because the response arrived, while the protocol required an explicit acknowledgement. Mitigation: explicit modelling pattern.

## P4.27 — Map the §14.3 initial scenario suite to contracts and tests

- **Objective:** Map the ten §14.3 initial scenarios to contracts and frozen test scenarios, so the reference suite is fully specified.
- **Trace:** system_design §14.3; context 12
- **Inputs / prerequisites:** P4.11, P4.25; P3.19.
- **Steps:**
  1. Record the ten §14.3 scenarios: Normal — complete machine-tending cycle (all required state transitions occur); Admission — machine not ready (loading not permitted); Admission — door not confirmed open (loading not permitted); Handshake — missing acknowledgement (defined timeout response); Handshake — duplicate request (no unintended second cycle); Handshake — stale completion signal (previous completion not reused); Device failure — gripper confirmation absent (sequence does not falsely complete loading); Device failure — robot fault (correct fault response); Communication — delayed response (timing contract respected); Recovery — explicit reset after failure (valid recovery sequence).
  2. Record the §14.3 caveat: "Ten scenarios are sufficient to exercise the initial workflow, but they are not sufficient to claim broad industrial correctness."
  3. For each scenario, name the contract it exercises (P4.25 or a named contract), the test scenario file, and the expected behaviour it verifies.
  4. Record any scenario that cannot be specified yet (blocked by P4.03, P4.04, or P4.10) as blocked with the blocking decision named — never improvised.
- **Deliverable / output:** §14.3 scenario-to-contract/test map.
- **Acceptance criteria / exit check:**
  - [ ] The map lists all ten §14.3 scenarios with the §14.3 expected verifications.
  - [ ] The map states the §14.3 caveat.
  - [ ] Each scenario names its contract and test file (or is recorded blocked with the blocking decision).
- **Owner role:** Test engineer
- **Dependencies:** P4.11, P4.25.
- **Verification method:** Check against §14.3; every scenario traces to a contract and a test file or a named blocker.
- **Risks / failure modes:** A scenario is written without a contract and its expected behaviour is invented. Mitigation: the map + blocked rule.

## P4.28 — Record contracts as a change-analysis input (change-set class 9)

- **Objective:** Specify how contract (and test-scenario) changes enter the §8.1 change set and the impact analysis.
- **Trace:** system_design §8.1 (input 9), §8.2; context 07 (§8.1)
- **Inputs / prerequisites:** P3.12; P4.22.
- **Steps:**
  1. Record that test scenarios and contracts are change-set class 9 (§8.1): a contract change is a change like any other, not metadata.
  2. Define the effect: a changed contract re-derives its test edges (P3.10), marks attached tests for re-validation (P4.12), and invalidates prior evaluation results for those tests until re-executed (P4.24).
  3. Define the effect of a test-scenario change: the changed test is re-validated (P4.12) and its prior results are invalidated; other tests are unaffected unless they share the changed contract.
  4. Require that contract/test changes are included in the change-impact report (Phase 3 P3.12–P3.13) with their class recorded.
- **Deliverable / output:** Contract/test-change handling rules.
- **Acceptance criteria / exit check:**
  - [ ] The rules state the class-9 status.
  - [ ] The rules define the contract-change effects (re-derivation, re-validation, invalidation).
  - [ ] The rules define the test-change effects.
  - [ ] The rules require class-9 changes in the impact report.
- **Owner role:** Test engineer
- **Dependencies:** P3.12, P4.22.
- **Verification method:** A contract-only change produces a change set with a class-9 entry and re-validates the attached tests.
- **Risks / failure modes:** A contract is edited and old test results are still cited as current. Mitigation: invalidation rules.

## P4.29 — Specify contract validation against the controller signal mapping (pre-execution)

- **Objective:** Specify the contract-level pre-execution check (distinct from the test-level check P4.12): the contract's signals must exist in the controller's mapping before any test using the contract runs.
- **Trace:** system_design §9.3; context 08 (§9.3)
- **Inputs / prerequisites:** P4.01, P4.12.
- **Steps:**
  1. Define the check: every signal declared in a contract must map to a real controller signal / I/O point in the target controller profile; every state in the contract's state model must be reachable in the target's behaviour (or explicitly recorded as untestable on that target).
  2. Define the outcome: a contract failing the check is not used for execution; tests targeting it are not executed and are reported UNSUPPORTED with the unmapped signal named.
  3. Require the check to run per execution target (a contract valid on one controller profile is not assumed valid on another).
  4. Record the check's result in the evidence (which profile, which signals mapped, which unmapped).
- **Deliverable / output:** Contract pre-execution validation-check specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification defines the signal-mapping check.
  - [ ] The specification defines the not-used / UNSUPPORTED outcome.
  - [ ] The specification requires per-target checks.
  - [ ] The specification requires the check result in the evidence.
- **Owner role:** Test engineer
- **Dependencies:** P4.01, P4.12.
- **Verification method:** A contract declaring a signal absent from the target profile yields UNSUPPORTED with the signal named.
- **Risks / failure modes:** A contract is executed against a controller that lacks a declared signal and the test silently checks nothing. Mitigation: per-target check + UNSUPPORTED outcome.

## P4.30 — Specify contract traceability to the evidence manifest

- **Objective:** Specify what contract information the evidence manifest must carry so a result can be traced to the exact contract version tested.
- **Trace:** system_design §11.1; context 10
- **Inputs / prerequisites:** P4.01, P4.22; P3.23.
- **Steps:**
  1. Record the §11.1 manifest fields relevant here: contract hash (exact behaviour requirements), test-suite hash (exact test definitions), selection-algorithm version, clock profile.
  2. Define the contract-hash rule: the hash covers the frozen contract file (id, version, signals, states, timing, properties); a contract change produces a different hash and therefore a different evidence record (§11.1: the manifest is immutable per run; if the code or test definition changes, that is a different evidence record).
  3. Require that every test result names the contract id, contract version, and contract hash it was evaluated against.
  4. State that the manifest JSON schema itself is not defined in this phase (OQ-26, later phases); this subtask specifies the contract-side content only.
- **Deliverable / output:** Contract traceability rules for the evidence manifest.
- **Acceptance criteria / exit check:**
  - [ ] The rules list the §11.1 contract-relevant manifest fields.
  - [ ] The rules define the contract-hash coverage.
  - [ ] The rules require contract id/version/hash on every test result.
  - [ ] The rules state the OQ-26 boundary (manifest schema is later work).
- **Owner role:** Test engineer
- **Dependencies:** P4.01, P4.22.
- **Verification method:** Two runs against different contract versions show different contract hashes; a result record without a contract hash is rejected.
- **Risks / failure modes:** A result is cited without saying which contract version it tested. Mitigation: hash-on-every-result rule.

## P4.31 — Specify the contract review gate (integrator process specification required)

- **Objective:** Specify the human review gate for contracts: no contract is frozen without the integrator's process specification it comes from.
- **Trace:** system_design §5.2, §9.1; main.md §12 (go/no-go: representative project + test scenarios)
- **Inputs / prerequisites:** P4.01; P4.03.
- **Steps:**
  1. State the gate: a contract is frozen only when (a) its source process specification is named and on file, (b) it validates against the frozen schema (P4.01), (c) its signal set reconciles with the test suite (P4.09), and (d) its state machine and deadlines are decided (P4.03–P4.04) or explicitly recorded as illustrative.
  2. Require a named reviewer role (automation engineer / integrator) to sign off the contract; the sign-off is recorded with the contract version.
  3. State that a contract without a source process specification is a draft, never frozen, and no test result against it is cited as verification evidence.
  4. Record the gate as a human action: it cannot be satisfied by tooling alone.
- **Deliverable / output:** Contract review-gate specification.
- **Acceptance criteria / exit check:**
  - [ ] The gate lists the four freeze conditions.
  - [ ] The gate requires a named reviewer sign-off recorded with the version.
  - [ ] The gate states the draft-vs-frozen rule.
  - [ ] The gate states the human-action requirement.
- **Owner role:** Architect
- **Dependencies:** P4.01, P4.03.
- **Verification method:** A contract with no source specification is marked draft; a frozen contract shows its sign-off record.
- **Risks / failure modes:** A contract invented from the §9.1 sketch is cited as the verified behaviour of a real cell. Mitigation: the four-condition gate.

## P4.32 — Handover to Phase 5 (execution backends)

- **Objective:** Hand over Phase 4 outputs to Phase 5 with a complete, checkable pack, and record what Phase 5 must not assume.
- **Trace:** system_design §9, §10; context 08, 09
- **Inputs / prerequisites:** P4.01–P4.31, P4.33.
- **Steps:**
  1. List every Phase 4 deliverable with its location and status: frozen contract schema + registry (P4.01), signal rules (P4.02, P4.06–P4.08), state-machine decision (P4.03), timing rules (P4.04, P4.16–P4.17), property rules (P4.05, P4.18–P4.20), reconciliation records (P4.09–P4.10), test-scenario schema (P4.11–P4.15), validation checks (P4.12, P4.29), DES testing (P4.21), catalog + module boundaries (P4.22–P4.23), result mapping (P4.24), reference contract (P4.25–P4.26), scenario map (P4.27), change handling (P4.28), traceability (P4.30), review gate (P4.31), P3.10 re-execution verification note (P4.33).
  2. State the Phase 5 entry condition: Phase 5 may start when the Phase 4 exit gate (CHECKLIST.md) is met; Phase 5 consumes the frozen contract schema (P4.01), the test-scenario format (P4.11), the clock-domain rules (P4.16–P4.17), and the property-monitor contract (P4.18–P4.20).
  3. Record the open questions Phase 5 inherits: OQ-20 (contract schema — P4.01 decides or leaves OPEN with owner), OQ-21 (canonical state machine — P4.03), OQ-22 (deadline selection — P4.04), OQ-29 (door signal — P4.10), OQ-23/OQ-24 (first backend, coverage source — Phase 5 owns).
  4. Record what Phase 5 must NOT assume: no backend is selected; no contract is valid on a target until the P4.29 check passes; the §14.3 ten scenarios are sufficient only to exercise the initial workflow, not to claim broad industrial correctness (§14.3); no P3.10 edge is treated as re-derived until the P4.33 verification note says so — sketch-based edges must not be consumed as frozen.
- **Deliverable / output:** Handover pack index for Phase 5.
- **Acceptance criteria / exit check:**
  - [ ] The pack lists every P4.01–P4.31 deliverable and the P4.33 re-execution verification note, each with location + status.
  - [ ] The pack states the Phase 5 entry condition and the consumed outputs.
  - [ ] The pack lists the inherited open questions with owning phases.
  - [ ] The pack states what Phase 5 must not assume.
- **Owner role:** Architect
- **Dependencies:** P4.01–P4.31, P4.33.
- **Sequencing (v8, M-01 it-07):** P4.33 is numbered after the handover but executes before it — the handover lists the P4.33 verification note, so P4.32 depends on P4.33 (a forward same-phase edge, the 23rd in the ledger). Work in dependency order, not ID order.
- **Verification method:** Checklist walk: every P4 deliverable appears in the pack; every inherited OQ names an owner.
- **Risks / failure modes:** Phase 5 executes tests against a draft contract as if it were frozen. Mitigation: the must-not-assume list + the P4.31 gate.

## P4.33 — Verify the P3.10 re-execution and clear the Gate 2 PLACEHOLDER status

- **Objective:** Verify that the Phase 3 owner re-executed P3.10 against the frozen P4.01 contract schema and P4.11 test-scenario format, and record the Gate 2 PLACEHOLDER status as cleared — so no later phase consumes sketch-based contract/test edges as if they were frozen.
- **Trace:** system_design §9.1, §9.3; §16 Gate 2; MASTER_LEDGER.md §2 (Phase 3 exit)
- **Inputs / prerequisites:** P4.01 (frozen contract schema); P4.11 (frozen test-scenario format); P3.10 (the re-executed record — re-execution triggered by P4.01 step 5 and P4.11 step 5).
- **Steps:**
  1. Confirm the Phase 3 owner (analysis engineer — the P3.10 owner role) re-executed P3.10 after P4.01/P4.11 froze; record the re-executed record's location and date.
  2. Check every Implements contract / Exercises / Asserts edge in the re-executed record was re-derived against the frozen P4.01 schema and P4.11 format; any edge still carried over from the §9.1/§9.3 sketches is listed as a blocker, not accepted.
  3. Record the Gate 2 PLACEHOLDER status as cleared — the placeholder clears only by this re-execution (MASTER §2) — with the cleared status, location, and date in the Phase 4 record.
  4. Hand the cleared record to the Phase 4 handover (P4.32) so Phase 5 consumes re-derived edges, not sketch-based ones.
- **Deliverable / output:** P3.10 re-execution verification note (re-executed record location + date, edge check, cleared placeholder status).
- **Acceptance criteria / exit check:**
  - [ ] The re-executed P3.10 record exists, with its location and date recorded.
  - [ ] Every Implements contract / Exercises / Asserts edge in the re-executed record is re-derived against the frozen P4.01 schema and P4.11 format; no edge is carried over from the §9.1/§9.3 sketches.
  - [ ] The Gate 2 PLACEHOLDER status is recorded as cleared, with the cleared status, location, and date.
  - [ ] The cleared record is listed in the Phase 4 handover pack (P4.32) so Phase 5 consumes re-derived edges.
- **Owner role:** Analysis engineer (Phase 3 owner — the P3.10 owner role); the Phase 4 Architect confirms the record
- **Dependencies:** P4.01, P4.11, P3.10 (the re-executed record — P3.10 carries no dependency on this subtask, so no cycle; the PLACEHOLDER break is kept).
- **Verification method:** Read the re-executed P3.10 record against the frozen P4.01/P4.11 documents: check EVERY Implements contract / Exercises / Asserts edge in the record — every edge, not a sample — and confirm each cites the frozen schema/format, not a sketch section; any edge still carried over from the §9.1/§9.3 sketches is listed as a blocker. Record the number of edges checked.
- **Risks / failure modes:** The re-execution is assumed from the P4.01/P4.11 trigger records and never actually happens; a sketch-based edge is consumed downstream as frozen. Mitigation: this subtask's boxes assert the record exists and the placeholder cleared — the trigger-recording boxes (P4.01 box 4, P4.11 box 4) are not evidence of the re-execution.
