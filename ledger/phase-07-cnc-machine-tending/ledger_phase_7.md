# Ledger — Phase 7: CNC Machine Tending (Level 1 + Narrow Level 2)

| Field | Value |
|---|---|
| Phase | Phase 7 — CNC machine tending, Level 1 + narrow Level 2 (Gate 3, system_design §16) |
| Foundation trace | system_design §14 (§14.1 cell, §14.2 protocol, §14.3 scenarios, §14.4 mutations), §2 (test levels), §16 Gate 3, §9 (§9.1 contract, §9.2 signal semantics, §9.3 test format, §9.4 time), §10.4 (test doubles), §5.2/§5.5/§5.6; main.md §3, §6, §11; context 12, 08, 09 |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Simulation status | Logical process and I/O model only — NOT a physical robot simulator (§14). No kinematics, no physics, no collision/trajectory work (§10.4). Nothing in this phase authorises field control, production connectivity, or any safety/certification claim (system_design §12.3, §18 ADR-011/ADR-012) |
| Authority | `docs/foundations/system_design.md` (§§1–20) is canonical and wins on any conflict; `docs/foundations/main.md` second; `docs/context/` v5 (FINALIZED 28 Nov 2026, no fresh independent review — re-verify versioned claims before acting) is working context only. This ledger adds no product promises |
| Spelling | "license" (US spelling); "acknowledgement" (noun) |

## How to use this ledger

- Every subtask has an ID (`P7.01`…`P7.33`), a foundation trace, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) at creation.
- The three inconsistent state models (§5.2, §9.1, §14.2) have NO canonical winner in the foundations. No subtask may pick one silently (context 12). P7.01 is the reconciliation decision; every scenario subtask is blocked on it or on an explicitly recorded interim mapping.
- **Sequencing (v2, M-03; v9, M-01 it-08):** work in dependency order, not ID order — P7.01 cannot close until the Gate 0 representative project (P7.27) exists, P7.07 needs P7.27 for real deadlines (OPEN if none exists), and P7.24 needs P7.27.
- The §14.1 reference image is illustrative marketing material only (context 12, UNVERIFIED) — it is not a reference workcell and must not be cited as evidence for any technical claim.
- Cross-references: Phase 7 consumes Phase 4 (contracts, test specs), Phase 5 (execution backend + test doubles) and Phase 6 (evidence bundle — every CNC run must pass P6.31). Do not duplicate those subtasks; reference their IDs. Phase 8 consumes the Phase 7 CNC runs as its Level 2 baseline.
- Hard rules: conservative fallback everywhere; partial run must never become an unqualified PASS (§8.5, Phase 6 P6.16); results exactly `PASS` / `FAIL` / `INCONCLUSIVE` / `UNSUPPORTED` / `ERROR` / `CANCELLED`; no safety/certification claims; the 10-cycle deadline is NOT a requirement (§9.1); never silently convert cycle deadlines to milliseconds (§9.4); do not infer signal semantics from variable names (§9).

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person.

---

## P7.01 — Reconcile the three CNC state models into ONE canonical machine (OQ-21) — decision, not a pick

- **Objective:** Produce a single canonical CNC state machine decided from the integrator's process specification, with an explicit mapping from each of the three foundation models — or record the decision as still OPEN with owner, venue, and date.
- **Foundation trace:** system_design §5.2 (Model A, 6 states), §9.1 (Model B, 5 states), §14.2 (Model C, 10 rows); context 12 (Three inconsistent state models — NO CANONICAL STATE MACHINE); context 14 (OQ-21)
- **Inputs / prerequisites:** system_design §§5.2, 9.1, 14.2; context 12; the integrator's process specification (Gate 0 output — if unavailable, this subtask cannot close; record that).
- **Steps:**
  1. Record the three models verbatim: Model A (§5.2: IDLE → REQUESTED → LOADING → LOADED → PROCESSING → UNLOADING → IDLE, labelled ILLUSTRATIVE example); Model B (§9.1: idle, request_pending, loading, loaded, fault, ILLUSTRATIVE sketch); Model C (§14.2: 10-row table incl. PERMITTED and COMPLETE, IDLE twice, ILLUSTRATIVE sequence).
  2. Record the inconsistencies explicitly: PERMITTED/COMPLETE appear in neither A nor B; `request_pending` vs `requested`; `fault` present in B and C but absent from A; IDLE appears twice in C.
  3. Decide the canonical machine ONLY from the integrator's process specification (per §5.2's own rule: "The actual state machine must come from the integrator's process specification"), with an explicit mapping table from each model A/B/C state to the canonical state (or "no equivalent — dropped with reason").
  4. If no integrator specification is available, record the decision as OPEN (owner, decision venue, target date) and record the interim rule: scenario subtasks P7.10–P7.19 proceed ONLY against an explicitly named interim model, labelled interim, with the mapping table still to be decided — never against an unlabelled mixture of the three.
  5. Record the decision (or open status) as a proposed ADR update; do not record it as accepted until the Gate 3 review.
- **Deliverable / output:** Canonical-state-machine decision record + mapping table (or OPEN record with interim rule).
- **Acceptance criteria / exit check:**
  - [ ] All three models are reproduced verbatim with their ILLUSTRATIVE labels.
  - [ ] Every inconsistency in step 2 is listed.
  - [ ] The canonical machine (or OPEN status + interim rule) cites the integrator's process specification, not a preference among A/B/C.
  - [ ] The mapping table covers every state of A, B, and C.
  - [ ] No Phase 7 artefact builds a state machine from any single model without citing this decision.
- **Owner role:** Principal engineering + automation engineer (integrator)
- **Dependencies:** Gate 0 integrator process specification (OQ-30, P7.27); none within this phase.
- **Sequencing (v2, M-03):** this subtask cannot close until the Gate 0 representative project (P7.27) exists — start the reconciliation from the three models, but close only after P7.27; work in dependency order, not ID order.
- **Verification method:** Inspect the decision record against §§5.2/9.1/14.2 and context 12; grep Phase 7 artefacts for a state list that does not cite P7.01 — zero hits.
- **Risks / failure modes:** Silently adopting Model C because it is the longest; building scenarios against two different models at once; treating the §14.2 table as a prescription for factories (§14.2 says it is not). Mitigation: the mapping table is the only authorised source; the interim rule labels any provisional model.

## P7.02 — Record the reference cell configuration (§14.1) and retire the marketing image

- **Objective:** Freeze the reference cell as four logical components with roles — and formally retire the §14.1 image as evidence.
- **Foundation trace:** system_design §14.1; context 12 (FLAG — §14.1 reference image is NOT a reference workcell)
- **Inputs / prerequisites:** P7.01 (canonical machine, for component state ownership).
- **Steps:**
  1. Record the §14.1 component roles: PLC (machine sequence and handshake controller); robot controller (pick, load, unload, completion states); CNC machine (ready, door, machining states); gripper (grip request and confirmation).
  2. Record that the §14.1 image (SYNERGI Premier cell at a Fanuc Open House, via an `images.openai.com` ChatGPT proxy URL plus a `machinery-market.co.uk` article) is illustrative marketing material only: no PLC model, no robot model, no CNC model, no I/O list, no protocol is given. It is UNVERIFIED and must not be cited as evidence for any technical claim.
  3. State what a real reference workcell record needs (PLC model, robot model, CNC model, I/O list, protocol) and record each as missing until the Gate 0 representative project (P7.27) supplies it.
  4. Remove the image URL from any Phase 7 artefact that cites it as a reference; if the URL is retained anywhere, it carries the "illustrative marketing material only" label.
- **Deliverable / output:** Reference-cell configuration note.
- **Acceptance criteria / exit check:**
  - [ ] All four §14.1 component roles are recorded.
  - [ ] The image is labelled illustrative marketing material only, UNVERIFIED, with the reason (no models/I/O/protocol).
  - [ ] The five missing reference-workcell items are listed.
  - [ ] No Phase 7 artefact cites the image URL as technical evidence.
- **Owner role:** Principal engineering
- **Dependencies:** P7.01
- **Verification method:** Inspect the note against §14.1 and context 12; grep Phase 7 artefacts for the image URL without the label — zero hits.
- **Risks / failure modes:** A reader treating a trade-show photo as the cell under test; a scenario justified by "the photo shows…". Mitigation: the label travels with any mention of the image.

## P7.03 — Define the CNC protocol independently of the implementation (§14.2)

- **Objective:** Specify the cell protocol as an independent definition the implementation is tested against — not as a description of what the implementation happens to do.
- **Foundation trace:** system_design §14.2; §9.1; context 12 (Model C)
- **Inputs / prerequisites:** P7.01 (canonical machine); P7.02.
- **Steps:**
  1. Take the §14.2 10-row table as the illustrative starting point (IDLE/REQUESTED/PERMITTED/LOADING/LOADED/PROCESSING/COMPLETE/UNLOADING/IDLE/FAULT with required conditions and expected actions) and restate it against the canonical machine from P7.01 — dropping, renaming, or adding states only via the P7.01 mapping table.
  2. For each protocol state, define: entry condition, required signals (by contract signal ID, P7.04), expected action, exit transitions, and the fault-handling transition for a defined failure condition.
  3. Record §14.2's own qualifier: "The real project may use different states or handshakes. This reference system is an example for testing our implementation, not a prescription for factories."
  4. State the independence rule: the protocol is the test oracle; if the PLC program and the protocol disagree, the disagreement is a finding (P7.20+ execution), never a reason to edit the protocol silently.
- **Deliverable / output:** CNC protocol definition (states, conditions, actions, transitions).
- **Acceptance criteria / exit check:**
  - [ ] Every protocol state traces to the P7.01 canonical machine via the mapping table.
  - [ ] Each state has entry condition, required signals, expected action, exits, and fault transition.
  - [ ] The §14.2 "not a prescription" qualifier is recorded.
  - [ ] The protocol-as-oracle rule is stated.
- **Owner role:** Principal engineering + automation engineer
- **Dependencies:** P7.01, P7.02
- **Verification method:** Trace each protocol state to the P7.01 mapping table; check the qualifier is present.
- **Risks / failure modes:** The protocol rewritten to match a buggy PLC program; a state with no fault transition. Mitigation: oracle rule + per-state fault transition requirement.

## P7.04 — Reconcile the contract signal set (§9.1) with the test signal set (§9.3) (OQ-20)

- **Objective:** Produce one declared signal set for the CNC contract, resolving the §9.1/§9.3 inconsistency — or record it as OPEN.
- **Foundation trace:** system_design §9.1 (declares 4 signals), §9.3 (uses 8 signals); context 08 (FLAG — §9.3 uses undeclared signals); context 14 (OQ-20)
- **Inputs / prerequisites:** P7.01–P7.03; P4.01, P4.02, P4.09 (contract schema, signal-declaration fields, signal-set reconciliation).
- **Steps:**
  1. List the §9.1 declared signals: `robot.load_request`, `robot.grip_confirmed`, `machine.ready`, `plc.load_permit` (each with type bool, owner, direction, polarity active_high, semantics level).
  2. List the §9.3 additional signals: `machine.door_open`, `robot.fault`, `plc.start_machining`, `robot.load_complete` — and record that none is declared in §9.1.
  3. For each additional signal, decide (with the integrator's signal mapping): declare it in the contract with full §9.1 fields (type, owner, direction, polarity, semantics, reset condition), or remove its use from the scenarios that depend on it — and record the decision per signal.
  4. Record the ABB note from §9.2/context 08 as background only: ABB's "High active handshake" (Application manual 3HAC046417-001, RobotWare 5.15, 2013, p. 15) is an ABB-specific recommendation, not a universal protocol; the contract format must allow documenting such behaviour, not impose it.
  5. If any signal cannot be decided, record it OPEN with owner/venue/date and mark every scenario depending on it as blocked (P7.12, P7.16–P7.17 carry the block explicitly).
- **Deliverable / output:** Declared-signal register + per-signal decisions.
- **Acceptance criteria / exit check:**
  - [ ] All 4 §9.1 signals and all 4 §9.3-only signals are listed with the inconsistency recorded.
  - [ ] Each §9.3-only signal has a declare-or-remove decision (or an OPEN record).
  - [ ] Declared signals carry full §9.1 fields.
  - [ ] The ABB "High active handshake" note is labelled ABB-specific, not universal.
  - [ ] Blocked scenarios are named where a signal is OPEN.
- **Owner role:** Principal engineering + automation engineer
- **Dependencies:** P7.01–P7.03; P4.01, P4.02, P4.09
- **Verification method:** Inspect the register against §§9.1/9.3 and context 08; check every scenario's signals appear in the register.
- **Risks / failure modes:** A scenario executed against a signal the contract never declares (untestable expectation); ABB guidance imposed as a universal handshake. Mitigation: declare-or-remove per signal + the ABB label.

## P7.05 — Define the door signal (OQ-29): admission condition, precondition, or both

- **Objective:** Decide what `machine.door_open` means before any scenario that depends on it can execute.
- **Foundation trace:** system_design §14.3 (door admission scenario), §9.3 (`machine.door_open == true` precondition); context 12 (FLAG — door precondition unexplained); context 14 (OQ-29)
- **Inputs / prerequisites:** P7.04 (door signal declaration); P7.01.
- **Steps:**
  1. Record the unexplained conflict: §14.3 says "Door not confirmed open → Loading is not permitted" (admission), while §9.3 uses `machine.door_open == true` as a precondition for the normal-load test — the relationship is unexplained in the foundations.
  2. Decide, from the integrator's process specification: is door-open an admission condition, a precondition, or both? And what does "not confirmed open" mean as a signal value (absent? false? unknown?) — record the answer per case.
  3. Record explicitly that the door condition is NOT a verified interlock until this decision is made and the signal is declared (P7.04).
  4. If undecided, record OPEN with owner/venue/date and block P7.12 (door admission scenario) explicitly.
- **Deliverable / output:** Door-signal decision record.
- **Acceptance criteria / exit check:**
  - [ ] The §14.3-vs-§9.3 conflict is recorded.
  - [ ] Admission vs precondition (or both) is decided, or recorded OPEN.
  - [ ] "Not confirmed open" is defined as a signal value/state.
  - [ ] The not-a-verified-interlock rule is stated.
  - [ ] P7.12 is blocked if the decision is OPEN.
- **Owner role:** Principal engineering + automation engineer
- **Dependencies:** P7.04, P7.01
- **Verification method:** Inspect the record against §14.3/§9.3 and context 12; check P7.12's status matches the decision.
- **Risks / failure modes:** Treating "door open" as a safety interlock on the basis of an unexplained precondition; a scenario that passes because the door signal was absent (not false). Mitigation: the definition covers absent/false/unknown explicitly.

## P7.06 — Freeze the `cnc.load-handshake` contract (v1) — schema IDs are illustrative until a registry exists

- **Objective:** Freeze version 1 of the CNC load-handshake contract from the §9.1 sketch, with its illustrative parts honestly labelled.
- **Foundation trace:** system_design §9.1; context 08 (ILLUSTRATIVE DESIGN SKETCH, NOT A FINALISED SCHEMA); context 14 (OQ-20)
- **Inputs / prerequisites:** P7.01, P7.03, P7.04, P7.05.
- **Steps:**
  1. Take the §9.1 four-part model: signal declaration, state model, timing requirements, behavioural properties — and fill each part from P7.01 (states), P7.04 (signals), P7.07 (timing).
  2. Include the §9.1 properties: `permit_requires_machine_ready` (invariant: `load_permit` implies `machine.ready`) and `request_has_bounded_response` (bounded response, trigger `robot.load_request`, response `plc.load_permit`) — with the deadline left as a named parameter, not the 10-cycle value (P7.07).
  3. Record that the schema IDs `workcell-ci.io/v1` and `workcell-ci.test/v1` are invented: no registry or versioning policy exists (context 08). Freeze the contract content under a versioned contract ID (`cnc.load-handshake`, version 1) and record the schema-ID/registry question as OPEN (owner/venue/date).
  4. Record the §9.1 limit: the sketch "does not express every real industrial handshake" — if the protocol needs request acknowledgement, request retention until acknowledgement, or a separate completion acknowledgement, those transitions must be modelled explicitly; record whether this contract needs them (P7.03 decides).
  5. Validate the contract against its JSON Schema (Phase 4 contract schema) and record the contract hash in the Phase 6 manifest for every run that uses it.
- **Deliverable / output:** `cnc.load-handshake` v1 contract + registry-open record.
- **Acceptance criteria / exit check:**
  - [ ] All four §9.1 parts are filled from P7.01/P7.04/P7.07.
  - [ ] Both §9.1 properties are present with the deadline as a parameter.
  - [ ] The invented-schema-ID status and the open registry question are recorded.
  - [ ] The acknowledgement-modeling limit is addressed explicitly.
  - [ ] The contract validates and its hash is manifest-recorded.
- **Owner role:** Principal engineering
- **Dependencies:** P7.01, P7.03, P7.04, P7.05; P4.01
- **Verification method:** Schema validation; trace each contract part to its source subtask.
- **Risks / failure modes:** Treating `workcell-ci.io/v1` as a registered identifier; a handshake with an acknowledgement the contract never models. Mitigation: the registry-open record + the explicit acknowledgement check.

## P7.07 — Select timing deadlines from a process specification + execution profile (OQ-22) — the 10-cycle value is NOT a requirement

- **Objective:** Replace the illustrative 10-cycle deadline with deadlines selected from a real process specification and execution profile — or record deadlines as OPEN.
- **Foundation trace:** system_design §9.1 (10-cycle deadline "cannot be selected without a process specification and execution profile"); §9.4; context 08 (OQ-22); context 14 (OQ-22)
- **Inputs / prerequisites:** P7.01, P7.03, P7.06; the integrator's process specification + execution profile (Gate 0 external input, held and applied by P7.01).
- **Steps:**
  1. Record that the §9.1/`§9.3` 10-cycle deadline is explicitly unselectable without a process specification and execution profile, and that the §9.3 `max_cycles: 10` is illustrative. No scenario may cite 10 cycles as a requirement.
  2. For each bounded-response / timeout property in the contract (P7.06), select a deadline from the process specification + the backend's execution profile (task period, scheduling, overhead), recording the source for each value.
  3. Record the deadline per clock domain (§9.4, P7.08): a deadline is stated in `plc_cycles` of a named task or in `monotonic_time`, never in both by silent conversion.
  4. If no process specification/profile exists, record deadlines OPEN (owner/venue/date) and mark the timing scenarios (P7.13, P7.18) as blocked — they may run only as untimed sequence checks, labelled as such, never as timing verification.
- **Deliverable / output:** Deadline-selection record (value + source + clock domain per property, or OPEN record).
- **Acceptance criteria / exit check:**
  - [ ] The 10-cycle non-requirement is stated with its §9.1 source.
  - [ ] Every deadline has a source (process spec + execution profile) or an OPEN record.
  - [ ] Every deadline names its clock domain.
  - [ ] Timing scenarios are blocked if deadlines are OPEN.
  - [ ] No Phase 7 artefact cites "10 cycles" as a requirement.
- **Owner role:** Principal engineering + automation engineer
- **Dependencies:** P7.01 (via P7.27 for the Gate 0 source), P7.03, P7.06 — the process specification + execution profile is the Gate 0 external input held and applied by P7.01.
- **Sequencing (v9, M-01 it-08):** complete P7.27 before closing this subtask with real deadlines — the process specification comes from the Gate 0 representative project via P7.01; if no specification exists, record deadlines OPEN per step 4. Work in dependency order, not ID order.
- **Verification method:** Grep Phase 7 artefacts for "10 cycles" as a requirement — zero hits outside the prohibition; inspect each deadline's source.
- **Risks / failure modes:** An invented deadline that the real cell cannot meet (false failures) or always meets (vacuous pass); a cycle deadline silently read as milliseconds. Mitigation: source-per-deadline + clock-domain rule + the OPEN block.

## P7.08 — Freeze deterministic time handling: clock domains, no silent conversion (ADR-007)

- **Objective:** Freeze the two clock domains and the no-conversion rule for every CNC test, so timing evidence is comparable.
- **Foundation trace:** system_design §9.4; §18 ADR-007; context 08 (Deterministic time handling)
- **Inputs / prerequisites:** P7.06, P7.07.
- **Steps:**
  1. Record the two clock domains: `plc_cycles` (number of executions of a specified PLC task) and `monotonic_time` (measured elapsed time from a defined runtime clock). `simulation_time` is a later addition (Phase 8) and is NOT available in this phase.
  2. State the §9.4 rule: "We will never silently convert cycle-based requirements to milliseconds" — a ten-cycle deadline on a 10 ms task is not automatically a 100 ms wall-clock deadline (scheduling, execution overhead, missed cycles, other tasks, runtime behaviour matter).
  3. Require every test to name its clock domain and the corresponding runtime profile (P7.07 deadlines carry this per property).
  4. Require the manifest's clock profile (§11.1, Phase 6) to record the PLC task and time model for every CNC run.
  5. Define the failure mode: if the backend cannot provide the timing evidence a property needs, the result is `UNSUPPORTED` or `INCONCLUSIVE` (Phase 6 P6.16), not a pass.
- **Deliverable / output:** Clock-domain rule note, referenced from every scenario.
- **Acceptance criteria / exit check:**
  - [ ] Both domains are defined; `simulation_time` is recorded as not-yet-available.
  - [ ] The no-silent-conversion rule is stated with the 10-cycle/10 ms example.
  - [ ] Every test names its clock domain + runtime profile.
  - [ ] The manifest clock-profile requirement is stated.
  - [ ] Missing timing evidence maps to UNSUPPORTED/INCONCLUSIVE.
- **Owner role:** Principal engineering
- **Dependencies:** P7.06, P7.07
- **Verification method:** Inspect the note against §9.4/ADR-007; check a sample scenario names its domain + profile.
- **Risks / failure modes:** A cycle deadline evaluated against wall-clock and passing vacuously; a timing property "verified" by a backend with no cycle counter. Mitigation: per-test domain naming + the non-pass failure mode.

## P7.09 — Freeze the CNC test-scenario format (§9.3, five parts, YAML + JSON Schema)

- **Objective:** Freeze the scenario format every P7.10–P7.19 scenario is written in, so scenarios are version-controlled, human-readable, and validatable.
- **Foundation trace:** system_design §9.3; §18 ADR-008; context 08 (Test scenario format — ILLUSTRATIVE)
- **Inputs / prerequisites:** P7.01, P7.04, P7.06, P7.08; P4.11 (test-scenario format).
- **Steps:**
  1. Adopt the §9.3 five parts: (1) initial conditions, (2) input stimulation, (3) execution control, (4) expected behaviour, (5) cleanup and reset.
  2. Require YAML with a versioned JSON Schema for structural validation (§9.3), reusing the Phase 4 test-spec schema — do not invent a second schema in this phase.
  3. Require each scenario to cite its target controller, contract ID + version (P7.06), clock domain + runtime profile (P7.08), and the canonical-machine states it exercises (P7.01).
  4. Require the §9.3 example (`cnc.load.normal`) to be treated as illustrative: its names/conditions must be checked against the actual controller's signal mapping and process requirements before execution — record the check as a step in every scenario subtask.
  5. Require `reset: restore_initial_state: true` (or an explicit alternative with reason) in every scenario, so scenarios are independent.
- **Deliverable / output:** Scenario-format note + a blank scenario template.
- **Acceptance criteria / exit check:**
  - [ ] The five §9.3 parts are the format; YAML + versioned JSON Schema required.
  - [ ] The Phase 4 schema is reused (no second schema).
  - [ ] Controller/contract/clock/state citations are required per scenario.
  - [ ] The illustrative status of the §9.3 example + the pre-execution check are stated.
  - [ ] Reset/restore-initial-state is required (or an explicit alternative).
- **Owner role:** Platform engineering
- **Dependencies:** P7.01, P7.04, P7.06, P7.08; P4.11
- **Verification method:** Validate the template against the Phase 4 schema; check a sample scenario cites controller/contract/clock/states.
- **Risks / failure modes:** Scenarios written in an ad-hoc format that no validator checks; the §9.3 example executed verbatim against a different controller. Mitigation: the reused schema + the pre-execution check.

## P7.10 — Scenario 1 (Normal): complete machine-tending cycle

- **Objective:** Specify and execute the normal complete cycle: every required state transition occurs, in order, under the canonical machine.
- **Foundation trace:** system_design §14.3 (Normal: complete machine-tending cycle); §9.3 (`cnc.load.normal` example); main.md §3 (CNC example)
- **Inputs / prerequisites:** P7.01, P7.03, P7.06, P7.08, P7.09; P5.12, P5.13, P5.23 (backend + test doubles); P6.31 (bundle — must pass for the run to count as evidence).
- **Steps:**
  1. Write the scenario in the P7.09 format: preconditions from the declared signals (P7.04 — do not use an undeclared signal), stimulus (load request, grip confirmation per the contract), expected behaviour (bounded response per P7.07 deadlines, invariant `load_permit` implies `machine.ready`, forbidden `plc.start_machining` until `robot.load_complete` — only if those signals are declared, P7.04).
  2. Check the scenario against the actual controller's signal mapping and process requirements before execution (§9.3 rule); record the check.
  3. Execute through the Phase 5 backend (one runtime adapter, Gate 3) with the §10.4 test doubles; collect the trace (Phase 6 P6.10) and the bundle (Phase 6).
  4. Evaluate with the three §11.4 comparisons (Phase 6 P6.18–P6.20) and record result + scope per Phase 6 P6.16–P6.17.
  5. Record the scenario's limits: passing this scenario does not claim broad industrial correctness (§14.3).
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded).
- **Acceptance criteria / exit check:**
  - [ ] The scenario is in the P7.09 format and validates against the schema.
  - [ ] Every signal it uses is in the P7.04 declared register.
  - [ ] The pre-execution signal-mapping check is recorded.
  - [ ] The run's bundle passes P6.31.
  - [ ] All required canonical-machine transitions occurred in order (trace evidence).
  - [ ] The "not broad correctness" limit is stated in the scenario note.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.01, P7.03, P7.06, P7.08, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Schema validation; trace inspection for the transition order; P6.31 bundle check.
- **Risks / failure modes:** A transition skipped but the scenario still "passing" on an aggregate verdict; an undeclared signal used in a precondition. Mitigation: per-transition trace evidence + the declared-signal rule.

## P7.11 — Scenario 2 (Admission): machine not ready — loading is not permitted

- **Objective:** Specify and execute the admission case: with the machine not ready, loading must not be permitted.
- **Foundation trace:** system_design §14.3 (Admission: machine not ready); §9.1 (`permit_requires_machine_ready`)
- **Inputs / prerequisites:** P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23 (backend + doubles); P6.31 (bundle).
- **Steps:**
  1. Write the scenario: initial condition `machine.ready == false`, stimulus load request, expected behaviour: `plc.load_permit` never asserted (invariant holds) and no loading state entered.
  2. Check against the controller's signal mapping before execution; record the check.
  3. Execute, collect trace + bundle, evaluate per Phase 6.
  4. Record the negative-evidence rule: the verdict rests on the absence of `load_permit` across the whole trace — the trace must cover the full window the contract requires, or the result is INCONCLUSIVE (an empty/short trace is not proof of absence).
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded).
- **Acceptance criteria / exit check:**
  - [ ] The scenario validates and uses only declared signals.
  - [ ] The pre-execution check is recorded.
  - [ ] The bundle passes P6.31.
  - [ ] The trace shows no `load_permit` assertion and no loading-state entry for the full required window.
  - [ ] The negative-evidence rule (full-window trace or INCONCLUSIVE) is applied.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Trace inspection for absence over the full window; P6.31 check.
- **Risks / failure modes:** A short trace mistaken for proof that permission was never granted. Mitigation: the full-window rule.

## P7.12 — Scenario 3 (Admission): door not confirmed open — loading is not permitted [BLOCKED on P7.05]

- **Objective:** Specify and execute the door admission case — only when the door signal is defined (P7.05).
- **Foundation trace:** system_design §14.3 (Admission: door not confirmed open); §9.3; context 12 (door FLAG); context 14 (OQ-29)
- **Inputs / prerequisites:** P7.05 (door decision — BLOCKING), P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31.
- **Steps:**
  1. Do not write the executable scenario until P7.05 decides admission-vs-precondition and the meaning of "not confirmed open". Record the block here if P7.05 is OPEN.
  2. Once unblocked, write the scenario per P7.09 using the P7.05 definition (signal value for "not confirmed open", and whether it is an admission condition, a precondition, or both).
  3. Check against the controller's signal mapping; execute; collect trace + bundle; evaluate per Phase 6, with the P7.11 negative-evidence rule.
  4. Record that the door condition is an admission/precondition per P7.05 — never describe it as a verified interlock in the scenario, the report, or the bundle.
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded), or a BLOCKED record naming P7.05.
- **Acceptance criteria / exit check:**
  - [ ] Either the scenario exists per the P7.05 definition, or a BLOCKED record names P7.05 as the blocker.
  - [ ] The scenario validates and uses only declared signals.
  - [ ] The bundle passes P6.31 (if executed).
  - [ ] The trace shows no loading permission for the full required window (if executed).
  - [ ] The door condition is never described as a verified interlock.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.05 (BLOCKING), P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Check the P7.05 decision exists before the scenario is accepted; trace inspection; P6.31 check.
- **Risks / failure modes:** Executing the scenario on an undefined door signal and calling the result a door-interlock test. Mitigation: the hard block on P7.05.

## P7.13 — Scenario 4 (Handshake): missing acknowledgement — defined timeout response [BLOCKED on P7.07]

- **Objective:** Specify and execute the missing-acknowledgement case: the defined timeout response occurs.
- **Foundation trace:** system_design §14.3 (Handshake: missing acknowledgement); §9.1 (bounded response); §9.4
- **Inputs / prerequisites:** P7.07 (deadline — BLOCKING for the timed verdict), P7.01, P7.03, P7.06, P7.08, P7.09; P5.12, P5.13, P5.23; P6.31.
- **Steps:**
  1. Write the scenario: stimulus load request with no acknowledgement, expected behaviour the defined timeout response (state + signals per the protocol, P7.03) within the P7.07 deadline in the named clock domain (P7.08).
  2. If P7.07 is OPEN, the scenario may run only as an untimed sequence check (does the timeout response occur at all?), labelled as such — never as timing verification.
  3. Check against the controller's signal mapping; execute; collect trace + bundle; evaluate per Phase 6.
  4. Record the acknowledgement model explicitly: which acknowledgement is missing (request ack? completion ack?) per P7.06 step 4.
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded), or an untimed-only record if P7.07 is OPEN.
- **Acceptance criteria / exit check:**
  - [ ] The scenario validates and names the missing acknowledgement explicitly.
  - [ ] The deadline + clock domain come from P7.07/P7.08, or the run is labelled untimed-only.
  - [ ] The bundle passes P6.31.
  - [ ] The trace shows the defined timeout response (within deadline if timed).
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.07 (BLOCKING for timed verdict), P7.01, P7.03, P7.06, P7.08, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Trace inspection against the deadline; P6.31 check; label check for untimed runs.
- **Risks / failure modes:** A timeout "verified" against the illustrative 10 cycles; an untimed run reported as timing evidence. Mitigation: the P7.07 block + the untimed label.

## P7.14 — Scenario 5 (Handshake): duplicate request — no unintended second cycle

- **Objective:** Specify and execute the duplicate-request case: a second request while one is in flight must not start an unintended second cycle.
- **Foundation trace:** system_design §14.3 (Handshake: duplicate request); §9.2 (signal semantics: level vs edge vs latched)
- **Inputs / prerequisites:** P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31.
- **Steps:**
  1. Write the scenario: stimulus a load request, then a duplicate request while the first cycle is in progress (state per P7.03), expected behaviour: exactly one cycle (one `load_permit` assertion sequence, one load completion, no second cycle start).
  2. Record the signal semantics the scenario relies on (level/edge/latched per §9.2 for `robot.load_request` — from the P7.04 register, not inferred from the name).
  3. Check against the controller's signal mapping; execute; collect trace + bundle; evaluate per Phase 6.
  4. Count cycles from the trace (permit assertions + completions), not from the test's own stimulus log.
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded).
- **Acceptance criteria / exit check:**
  - [ ] The scenario validates; the relied-on signal semantics are cited from the register.
  - [ ] The bundle passes P6.31.
  - [ ] The trace shows exactly one cycle (counted from permit/completion events).
  - [ ] No second cycle start appears in the trace.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Trace event counting; P6.31 check.
- **Risks / failure modes:** Semantics inferred from the variable name (e.g. assuming edge-triggered); cycle-counting from the stimulus instead of the trace. Mitigation: register-cited semantics + trace counting.

## P7.15 — Scenario 6 (Handshake): stale completion signal — previous completion is not reused

- **Objective:** Specify and execute the stale-completion case: a completion signal from a previous cycle must not be reused for a new one.
- **Foundation trace:** system_design §14.3 (Handshake: stale completion signal); §9.2 (freshness, sequence, reset)
- **Inputs / prerequisites:** P7.01, P7.03, P7.04 (`robot.load_complete` declaration — BLOCKING if undeclared), P7.06, P7.09; P5.12, P5.13, P5.23; P6.31.
- **Steps:**
  1. Write the scenario: complete one cycle, then present the previous cycle's completion signal again without a new load (per the P7.04 declaration of `robot.load_complete`, incl. its reset condition), expected behaviour: no new cycle, no `plc.start_machining` (if that signal is declared), no load-permit for the stale signal.
  2. Record the freshness/sequence semantics relied on (from the P7.04 register).
  3. Check against the controller's signal mapping; execute; collect trace + bundle; evaluate per Phase 6, with the P7.11 negative-evidence rule.
  4. If `robot.load_complete` is still undeclared (P7.04 OPEN), record this scenario BLOCKED — do not execute it against an invented signal.
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded), or a BLOCKED record naming P7.04.
- **Acceptance criteria / exit check:**
  - [ ] The scenario validates; `robot.load_complete` is declared (or the scenario is BLOCKED).
  - [ ] Freshness/sequence semantics are cited from the register.
  - [ ] The bundle passes P6.31 (if executed).
  - [ ] The trace shows no reuse of the stale completion over the full window.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.04 (BLOCKING for the signal), P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Trace inspection; P6.31 check; declaration check.
- **Risks / failure modes:** Testing "staleness" with a signal that has no defined reset/freshness semantics. Mitigation: the P7.04 block.

## P7.16 — Scenario 7 (Device failure): gripper confirmation absent — sequence does not falsely complete loading

- **Objective:** Specify and execute the gripper-failure case: without grip confirmation, the sequence must not falsely complete loading.
- **Foundation trace:** system_design §14.3 (Device failure: gripper confirmation absent); §9.1 (`grip_confirmed`)
- **Inputs / prerequisites:** P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31.
- **Steps:**
  1. Write the scenario: stimulus load request, grip confirmation withheld (per the §10.4 robot test double), expected behaviour: loading never completes (no `LOADED` state, no machine-cycle permit) and the defined fault/timeout handling occurs per the protocol (P7.03).
  2. Check against the controller's signal mapping; execute; collect trace + bundle; evaluate per Phase 6, with the P7.11 negative-evidence rule.
  3. Record the distinction: this scenario tests the PLC's handling of a missing confirmation — it does not test the gripper hardware.
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded).
- **Acceptance criteria / exit check:**
  - [ ] The scenario validates and uses only declared signals.
  - [ ] The bundle passes P6.31.
  - [ ] The trace shows no false load completion and the defined fault/timeout handling.
  - [ ] The PLC-vs-hardware distinction is stated.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Trace inspection; P6.31 check.
- **Risks / failure modes:** A missing confirmation that the PLC treats as confirmation (the exact defect this scenario exists to catch) being masked by a short trace. Mitigation: full-window negative evidence.

## P7.17 — Scenario 8 (Device failure): robot fault — correct fault response

- **Objective:** Specify and execute the robot-fault case: the correct fault response occurs.
- **Foundation trace:** system_design §14.3 (Device failure: robot fault); §10.4 (robot test double: fault state); §9.3 (`robot.fault == false` precondition)
- **Inputs / prerequisites:** P7.04 (`robot.fault` declaration — BLOCKING if undeclared), P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31.
- **Steps:**
  1. Write the scenario: stimulus robot fault (via the §10.4 test double's fault state) during a load sequence, expected behaviour: the protocol's defined fault transition (P7.03) — fault state entered, loading halted, no permit/completion asserted after the fault.
  2. Record what "correct fault response" means for this contract (state + signals + what must NOT happen), from the protocol (P7.03) — "correct" is not left to the reader.
  3. Check against the controller's signal mapping; execute; collect trace + bundle; evaluate per Phase 6.
  4. If `robot.fault` is undeclared (P7.04 OPEN), record BLOCKED — do not execute against an invented signal.
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded), or a BLOCKED record naming P7.04.
- **Acceptance criteria / exit check:**
  - [ ] The scenario validates; `robot.fault` is declared (or the scenario is BLOCKED).
  - [ ] "Correct fault response" is defined (state + signals + prohibitions) from the protocol.
  - [ ] The bundle passes P6.31 (if executed).
  - [ ] The trace shows the fault transition and no post-fault permit/completion.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.04 (BLOCKING for the signal), P7.01, P7.03, P7.06, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Trace inspection; P6.31 check.
- **Risks / failure modes:** "Correct fault response" left vague so any fault behaviour passes; a fault signal with no declared semantics. Mitigation: the explicit definition + the declaration block.

## P7.18 — Scenario 9 (Communication): delayed response — timing contract is respected [BLOCKED on P7.07 for the timed verdict]

- **Objective:** Specify and execute the delayed-response case: the timing contract is respected under delay.
- **Foundation trace:** system_design §14.3 (Communication: delayed response); §9.4; §9.1 (bounded response)
- **Inputs / prerequisites:** P7.07 (deadline — BLOCKING for the timed verdict), P7.01, P7.03, P7.06, P7.08, P7.09; P5.12, P5.13, P5.23; P6.31.
- **Steps:**
  1. Write the scenario: stimulus with a defined delay (value + clock domain from P7.07/P7.08) injected between request and response, expected behaviour per the timing contract (response within deadline, or the defined timeout/fault handling if the delay exceeds it — state which case the scenario tests).
  2. If P7.07 is OPEN, run only as an untimed sequence check, labelled as such (same rule as P7.13).
  3. Check against the controller's signal mapping; execute; collect trace + bundle; evaluate per Phase 6.
  4. Record the delay injection method (test double / backend stimulus) so the run is reproducible (Phase 6 P6.29).
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded), or an untimed-only record.
- **Acceptance criteria / exit check:**
  - [ ] The scenario validates; the delay value + clock domain come from P7.07/P7.08 (or the run is labelled untimed-only).
  - [ ] The tested case (within deadline vs exceeding it) is stated explicitly.
  - [ ] The bundle passes P6.31.
  - [ ] The trace shows the timing contract respected (or the defined timeout handling).
  - [ ] The delay injection method is recorded.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.07 (BLOCKING for timed verdict), P7.01, P7.03, P7.06, P7.08, P7.09; P5.12, P5.13, P5.23; P6.31
- **Verification method:** Trace timing inspection against the deadline; P6.31 check.
- **Risks / failure modes:** An arbitrary delay value chosen for convenience; a "delayed response" test that never actually delays anything. Mitigation: deadline from P7.07 + recorded injection method.

## P7.19 — Scenario 10 (Recovery): explicit reset after failure — valid recovery sequence

- **Objective:** Specify and execute the recovery case: after a failure, an explicit reset leads to a valid recovery sequence.
- **Foundation trace:** system_design §14.3 (Recovery: explicit reset after failure); §10.4 (robot test double: reset); §10.1 (`reset` capability)
- **Inputs / prerequisites:** P7.01, P7.03, P7.06, P7.09; P5.02, P5.23 (backend `reset` capability declared); P6.31.
- **Steps:**
  1. Write the scenario: drive the cell into a fault state (via P7.16 or P7.17's fault), then apply an explicit reset, expected behaviour: the valid recovery sequence per the protocol (P7.03) — return to IDLE (canonical) with no leftover state (no stale permit, no stale completion reused — cf. P7.15).
  2. Require the backend's `reset` capability (§10.1) to be declared before execution; if the backend cannot return to a known initial state, the result is UNSUPPORTED (Phase 6 P6.16), not a pass.
  3. Check against the controller's signal mapping; execute; collect trace + bundle; evaluate per Phase 6.
  4. Verify from the trace that the post-reset state is the canonical initial state (all relevant signals at their defined defaults), not merely "no fault visible".
- **Deliverable / output:** Scenario file + executed run bundle (run ID recorded).
- **Acceptance criteria / exit check:**
  - [ ] The scenario validates; the recovery sequence comes from the protocol (P7.03).
  - [ ] The backend `reset` capability is declared (or the result is UNSUPPORTED).
  - [ ] The bundle passes P6.31.
  - [ ] The trace shows the recovery sequence and a clean canonical initial state after reset.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.01, P7.03, P7.06, P7.09; P5.02, P5.23; P6.31
- **Verification method:** Trace inspection of post-reset state; P6.31 check.
- **Risks / failure modes:** A reset that clears the fault display but leaves a stale permit asserted; a backend without reset capability reported as recovered. Mitigation: post-reset state verification + the capability rule.

## P7.20 — Scenario variations beyond the initial ten (§14.3: ten are not enough for broad correctness)

- **Objective:** Specify the variation programme that extends the ten scenarios, and record honestly that ten scenarios cannot claim broad industrial correctness.
- **Foundation trace:** system_design §14.3 ("Ten scenarios are sufficient to exercise the initial workflow, but they are not sufficient to claim broad industrial correctness. We should add variations as the engineering model becomes more complete."); §5.6 (mutation)
- **Inputs / prerequisites:** P7.10–P7.19.
- **Steps:**
  1. Record the §14.3 limit verbatim in substance in every scenario note and in the Phase 7 summary: ten scenarios exercise the initial workflow only.
  2. Define variation dimensions: signal-timing variations (within the P7.07 deadlines), order variations (request before ready vs after), repeated-cycle variations, combined-fault variations (two faults at once — only where the protocol defines the combination), and boundary variations (deadline-edge delays).
  3. Require each variation to be a named scenario in the P7.09 format (not an ad-hoc tweak to an existing scenario file) with its own run bundle.
  4. Prioritise variations by the impact closure (Phase 4): variations covering contracts/branches the ten scenarios never exercise come first; record the coverage gap the variations close.
  5. State the non-claim: even with variations, the suite does not claim broad industrial correctness — that claim would need the representative project (P7.27) and the Phase 8 benchmark corpus.
- **Deliverable / output:** Variation programme note + the first variation scenarios.
- **Acceptance criteria / exit check:**
  - [ ] The §14.3 limit is recorded in the phase summary and every scenario note.
  - [ ] Variation dimensions are defined.
  - [ ] Each variation is a named P7.09 scenario with its own bundle.
  - [ ] Prioritisation by impact closure is recorded.
  - [ ] The non-claim (no broad correctness) is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P7.10–P7.19
- **Verification method:** Inspect the variation note against §14.3; check variation scenarios validate.
- **Risks / failure modes:** Ten scenarios presented as "the cell is verified"; variations added ad hoc without bundles. Mitigation: the recorded limit + the named-scenario rule.

## P7.21 — Execute Level 1: PLC program testing through the supported backend

- **Objective:** Establish Level 1 execution for the CNC PLC program: individual programs, functions, and function blocks behave as expected under specified inputs.
- **Foundation trace:** system_design §2 (Level 1); §10.1 (backend responsibilities); §16 Gate 3
- **Inputs / prerequisites:** P7.01–P7.09; P5.23 (backend — one runtime adapter); P4.11 (test specs); P6.31 (bundle).
- **Steps:**
  1. Define the Level 1 test set from the CNC PLC program: timer behaviour, state transitions, interlocks, and reset logic (§2 examples) — each as a P7.09-format scenario or a unit-style test in the Phase 4 test format, citing the program unit under test.
  2. Execute through the supported backend (the actual PLC program in its runtime — §10.3 no-interpreter rule; no Workcell CI interpreter is built in this phase or any other).
  3. Require the backend to declare the capabilities each test needs (§10.1: `cycle_control`, `io_read_write`, `reset`, `trace_collection`, `coverage` where available); a test needing an undeclared capability is UNSUPPORTED, not skipped silently.
  4. Collect traces + bundles per Phase 6; evaluate per Phase 6 P6.16–P6.17.
  5. Record coverage honestly: what the backend's `coverage` capability actually reports (OQ-24 — coverage source varies by runtime); do not invent a coverage number the backend did not supply.
- **Deliverable / output:** Level 1 test set + executed run bundles (run IDs recorded).
- **Acceptance criteria / exit check:**
  - [ ] Level 1 tests cover timers, state transitions, interlocks, reset logic (each cited to a program unit).
  - [ ] Execution is through the supported backend (no interpreter).
  - [ ] Required capabilities are declared per test; undeclared → UNSUPPORTED.
  - [ ] Bundles pass P6.31.
  - [ ] Coverage is reported only as the backend supplies it (OQ-24 noted).
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P7.01–P7.09; P5.23; P4.11; P6.31
- **Verification method:** Backend capability declarations vs test requirements; trace/bundle inspection; P6.31 check.
- **Risks / failure modes:** Level 1 tests run against a translation instead of the real program; a coverage figure invented for the report. Mitigation: the no-interpreter rule + the coverage honesty rule.

## P7.22 — Execute narrow Level 2: cell-interface testing (PLC ↔ robot agreement on the shared protocol)

- **Objective:** Establish narrow Level 2 execution: the PLC and robot agree on the shared operating protocol (request/acknowledgement, machine-ready, busy, fault handling, recovery).
- **Foundation trace:** system_design §2 (Level 2); §9.1–§9.2; §16 Gate 3; main.md §6
- **Inputs / prerequisites:** P7.06 (contract), P7.10–P7.19 (scenarios), P7.21 (Level 1 green or its failures dispositioned).
- **Steps:**
  1. Define "narrow" explicitly: Level 2 in this phase covers exactly the §9.1 contract's signals/properties and the P7.10–P7.19 scenarios — nothing wider. Record the boundary: full cell-interface coverage (every handshake variant, every timing edge) is Phase 8 / later work.
  2. Execute the scenario suite (P7.10–P7.19) through the backend with the §10.4 test doubles (P7.23); each scenario's contract properties are evaluated from the trace (P6.12 assertions).
  3. Require every Level 2 verdict to cite the contract version (P7.06) and the canonical machine (P7.01) it was evaluated against.
  4. Record the Level 2 result as a per-scenario result + scope (Phase 6), never as a single "Level 2 passed" badge without the scenario list.
  5. Carry failures forward: a failed Level 2 scenario is a finding against the PLC program and/or the contract — disposition it (fix the program, fix the contract via P7.06, or record as an open finding) before Gate 3 can close.
- **Deliverable / output:** Narrow Level 2 execution record (scenario list + per-scenario bundles).
- **Acceptance criteria / exit check:**
  - [ ] "Narrow" is defined (contract + ten scenarios, nothing wider).
  - [ ] All unblocked scenarios executed with contract properties evaluated from traces.
  - [ ] Every verdict cites contract version + canonical machine.
  - [ ] Results are per-scenario + scope, never a bare badge.
  - [ ] Failures are dispositioned or recorded as open findings.
- **Owner role:** Automation engineer + principal engineering
- **Dependencies:** P7.06, P7.10–P7.19, P7.21
- **Verification method:** Scenario-list vs bundle-list reconciliation; verdict citation check; P6.31 per bundle.
- **Risks / failure modes:** "Level 2 passed" claimed on the basis of the normal scenario alone; a contract change mid-suite invalidating earlier verdicts. Mitigation: per-scenario results + version citations.

## P7.23 — Build the discrete-event test doubles (robot + CNC, §10.4) — logical states only

- **Objective:** Specify the robot and CNC test doubles as discrete-event logical models that exercise PLC interfaces — and nothing more.
- **Foundation trace:** system_design §10.4; §9.1; context 09 (Robot and machine simulation boundary)
- **Inputs / prerequisites:** P7.01, P7.03, P7.06; P5.01, P5.26 (execution architecture — adapter interface, execution lifecycle).
- **Steps:**
  1. Define the robot test double states (§10.4): initialized, ready, load_request, load_complete, fault, reset — as logical interface states.
  2. Define the CNC test double states (§10.4): ready, door_open, cycle_running, cycle_complete, fault — as logical interface states.
  3. State the boundary (§10.4): robot movement simulation, collision calculation, trajectory planning, and dynamic physical models belong to an established robotics simulator or OEM tool — none is built here.
  4. Record that the double state lists are NOT the protocol state models (context 09): do not merge them with the P7.01 canonical machine without a decision.
  5. Require each double to declare which PLC signals it drives/observes and its timing model (instant vs delayed response, per P7.08 clock domains), so a double's behaviour is itself testable.
- **Deliverable / output:** Test-double specifications (robot + CNC).
- **Acceptance criteria / exit check:**
  - [ ] Both §10.4 state lists are reproduced as logical interface states.
  - [ ] The no-kinematics/no-physics boundary is stated.
  - [ ] The doubles-vs-protocol non-merge rule is stated.
  - [ ] Each double declares its signals + timing model.
- **Owner role:** Platform engineering
- **Dependencies:** P7.01, P7.03, P7.06; P5.01, P5.26
- **Verification method:** Inspect the specs against §10.4 and context 09; check no kinematics/physics content appears.
- **Risks / failure modes:** A double that quietly grows a trajectory model; double states confused with protocol states in a scenario. Mitigation: the boundary + non-merge rules.

## P7.24 — Introduce mutation tests (§14.4): seven operators against the reference PLC program

- **Objective:** Define the seven §14.4 mutation operators and the procedure for applying them to the reference PLC program.
- **Foundation trace:** system_design §14.4; §5.6 (mutation testing); context 12 (Mutation tests)
- **Inputs / prerequisites:** P7.21 (Level 1 baseline — the unmutated suite must pass first, or mutations are uninterpretable); P7.27 (representative project).
- **Steps:**
  1. Define the seven §14.4 operators: remove a machine-ready condition; reverse a comparison; modify a timeout; invert a permission output; remove a fault transition; accept a duplicate request; change a retained function-block state.
  2. For each operator, define: the exact program change, the supported-language precondition (the operator must reflect the supported PLC language and runtime semantics — context 12/§5.6), and the expected detection (which scenario(s) should fail on the mutant).
  3. Require each mutant to be a separate, versioned revision of the reference program (hash-recorded per Phase 6), executed with the same suite, backend, and profile as the baseline.
  4. Require the mutation procedure to record mutants the suite does NOT detect (survivors) as findings with the reason (weak test? equivalent mutant? unsupported construct?) — survivors are never deleted from the record.
  5. State the purpose (§14.4): "This lets us test Workcell CI itself, rather than merely demonstrate that it can execute YAML test scripts."
- **Deliverable / output:** Mutation-operator definitions + mutation procedure.
- **Acceptance criteria / exit check:**
  - [ ] All seven §14.4 operators are defined with program change + language precondition + expected detection.
  - [ ] Each mutant is a separate hash-recorded revision.
  - [ ] Survivors are recorded with reasons, never deleted.
  - [ ] The §14.4 purpose is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P7.21, P7.27
- **Sequencing (v2, M-03):** complete P7.27 before this subtask (the representative project is numbered later); work in dependency order, not ID order.
- **Verification method:** Inspect the operator definitions against §14.4/§5.6; check mutant revisions are hash-recorded.
- **Risks / failure modes:** A mutant that is not actually a defect (equivalent mutant) counted as a survivor against the suite; mutations applied to a baseline that never passed. Mitigation: language preconditions + the baseline-first rule + survivor reasons.

## P7.25 — Evaluate mutation detection: does the original suite detect the injected defects?

- **Objective:** Run the mutation set from P7.24 and report, per mutant, whether the original regression suite detects it — honestly, including survivors.
- **Foundation trace:** system_design §14.4; §15.2 (mutation detection retention D_M — defined in Phase 8, not computed here); §15.4
- **Inputs / prerequisites:** P7.24; P7.10–P7.19, P7.21–P7.22 (baseline suite); P6.31 (bundle per mutant).
- **Steps:**
  1. Execute the full baseline suite against each mutant (same backend/profile), recording a bundle per mutant (Phase 6).
  2. For each mutant, record: detected (which scenario failed, with trace evidence) or survived (with the P7.24 reason).
  3. Report the detection count as a raw count (detected / total mutants), NOT as a D_M ratio — D_M's denominator (full-suite detections) and its zero-denominator rule belong to Phase 8 (P8.19); do not compute D_M here.
  4. Require any mutant the suite detects only by accident (e.g. a timeout rather than the intended assertion) to be recorded as weakly detected, with the assertion that should have caught it named.
  5. Feed survivors back as test-improvement findings: each survivor gets a disposition (add/strengthen a scenario, accept as equivalent mutant with justification, or record as an open gap).
- **Deliverable / output:** Mutation-detection report (per-mutant verdicts + survivor dispositions).
- **Acceptance criteria / exit check:**
  - [ ] Every P7.24 mutant has a bundle and a detected/survived verdict.
  - [ ] Detections cite the failing scenario + trace evidence.
  - [ ] The count is raw (detected/total); no D_M ratio is computed here.
  - [ ] Weak detections are labelled; survivors have dispositions.
- **Owner role:** Principal engineering
- **Dependencies:** P7.24; P7.10–P7.19, P7.21–P7.22; P6.31
- **Verification method:** Mutant-by-mutant reconciliation (mutant list vs bundle list); survivor disposition check.
- **Risks / failure modes:** A survivor quietly dropped from the report; D_M computed with a zero denominator and reported as 1. Mitigation: the reconciliation + the no-D_M-here rule.

## P7.26 — Meet the Gate 3 exit: executable regression tests against a real supported program runtime

- **Objective:** Assemble the Gate 3 deliverable and test it against the §16 Gate 3 exit condition.
- **Foundation trace:** system_design §16 Gate 3 ("Test contracts and execution", weeks 7–8); §2; context 14 (Gates 0–5)
- **Inputs / prerequisites:** P7.01–P7.25.
- **Steps:**
  1. Assemble the Gate 3 pack: versioned contracts (P7.06), machine-readable tests (P7.09–P7.20), one runtime adapter (Phase 5), the CNC reference scenario runs (P7.10–P7.19, P7.21–P7.22), and the mutation report (P7.25) — each with its Phase 6 bundle.
  2. Test the pack against the Gate 3 exit: "executable regression tests against a real supported program runtime" — the runtime must be a supported runtime (Phase 5 backend decision), not a translation or an interpreter.
  3. List what is NOT in the pack (blocked scenarios P7.12/P7.15/P7.17 if their blockers are OPEN; untimed-only runs P7.13/P7.18 if deadlines are OPEN; Level 3 — Phase 8) and record each as an open item with an owner.
  4. Record the Gate 3 verdict (met / met with conditions / not met) with the evidence per item; a verdict of "met" requires every unblocked scenario executed and every blocked item named.
- **Deliverable / output:** Gate 3 pack + verdict record.
- **Acceptance criteria / exit check:**
  - [ ] The pack contains contracts, tests, one runtime adapter, CNC runs, and the mutation report.
  - [ ] The runtime is a real supported runtime (no interpreter/translation).
  - [ ] Blocked/untimed items are listed as open with owners.
  - [ ] The verdict is recorded with evidence per item.
- **Owner role:** Principal engineering (coordinator)
- **Dependencies:** P7.01–P7.25
- **Verification method:** Pack inventory vs the Gate 3 exit wording; P6.31 per bundle.
- **Risks / failure modes:** Gate 3 claimed met while scenarios sit blocked and unnamed; a "runtime" that is actually a translator. Mitigation: the open-item list + the real-runtime test.

## P7.27 — Secure the Gate 0 dependency: an authorised representative PLC project for CNC tending (OQ-30)

- **Objective:** Record the status of the authorised representative PLC project the whole phase depends on, and the consequences if it never arrives.
- **Foundation trace:** system_design §16 Gate 0; main.md §11 (CNC "provided a representative project or integrator supports it"), §12 (go/no-go evidence 2); context 12 (OQ-30); context 14 (OQ-30)
- **Inputs / prerequisites:** P0.19 (Gate 0 go/no-go gate record, incl. evidence item 2); main.md §12.
- **Steps:**
  1. Record the requirement: Gate 0 needs an authorised representative PLC project and its relevant test scenarios, with authorisation to use them (main.md §12 evidence 2).
  2. Record the current status: project identified? authorisation obtained? If not, record who is pursuing it, the venue, and the date — and record that P7.01 (canonical machine), P7.07 (deadlines), and P7.24 (mutations) cannot close without it.
  3. Record the §16 fallback honestly: if no actual PLC execution environment can be obtained by Gate 0, the importer/graph/specification/orchestration work can still proceed, but it must be labelled a design or simulation prototype, not a validated PLC regression-testing product.
  4. Record the main.md §12 stop condition (context 14): if prospective users already have adequate change-aware test selection in their existing tools, we stop rather than manufacture a market gap — carried into Gate 0, not dropped.
- **Deliverable / output:** Representative-project status record.
- **Acceptance criteria / exit check:**
  - [ ] The main.md §12 requirement is recorded.
  - [ ] Current status + pursuer + venue + date are recorded (or the project is named).
  - [ ] The dependent subtasks (P7.01, P7.07, P7.24) are listed as blocked without it.
  - [ ] The §16 prototype-labelling fallback and the §12 stop condition are both recorded.
- **Owner role:** Principal engineering (coordinator) + product
- **Dependencies:** P0.19 (Gate 0 go/no-go gate record — evidence item 2, the authorised representative PLC project; the project itself is coordinator work, an external input)
- **Verification method:** Inspect the record against §16/main.md §12 and context 14.
- **Risks / failure modes:** Building the whole CNC phase against an invented project and calling it validated; dropping the stop condition. Mitigation: the status record + the fallback/stop-condition text.

## P7.28 — Record OPC UA Robotics 1.02 as robot information (asset/runtime only) — verification spike

- **Objective:** Record what OPC UA Robotics 1.02 may and may not supply to the CNC cell, verified against the specification.
- **Foundation trace:** system_design §19 (OPC UA Robotics 1.02); main.md §4; context 03 (OPC UA Robotics 1.02)
- **Inputs / prerequisites:** RESEARCH.md §2 (OPC UA Robotics 1.02, verified 28 Nov 2026).
- **Steps:**
  1. Record the verified facts: OPC 40010-1 v1.02, published 2025-09-08, namespace `http://opcfoundation.org/UA/Robotics/`; an information model for a complete motion device system as an interface for higher-level control and evaluation systems (RESEARCH.md §2).
  2. Record the scope honestly: asset configuration and runtime information (MotionDeviceSystemType, MotionDeviceType, ControllerType, AxisType, TaskControlType, SafetyStateType) — NOT a universal robot motion-programming or control-command interface.
  3. Record the v1.02 correction (context 03): v1.02 DOES add remote operation (load/start/stop programs via state machines) — do not imply the interface is read-only; and do not imply remote operation makes it a motion-programming interface.
  4. Specify the Phase 7 use narrowly: OPC UA Robotics may supply robot asset/runtime information to the cell record and to evidence (runtime identity); it does not supply the handshake protocol (P7.03) or the test doubles (P7.23), and no Phase 7 scenario depends on a live OPC UA server.
  5. If an OPC UA integration is wanted later, record it as a Phase 8 / later decision, not as Phase 7 work.
- **Deliverable / output:** OPC UA Robotics scope note.
- **Acceptance criteria / exit check:**
  - [ ] Version/date/namespace are recorded as verified (RESEARCH.md §2).
  - [ ] The asset/runtime scope and the not-a-motion-interface limit are stated.
  - [ ] The v1.02 remote-operation addition is recorded (not read-only, not motion programming).
  - [ ] The narrow Phase 7 use is specified; no scenario depends on a live OPC UA server.
- **Owner role:** Platform engineering
- **Dependencies:** None (verification spike — its only input is RESEARCH.md §2, a research note that exists at ledger creation, not a subtask output)
- **Verification method:** Check the note against the OPC Foundation reference page (RESEARCH.md §2).
- **Risks / failure modes:** OPC UA Robotics cited as the robot control interface; a scenario that needs a live server nobody runs. Mitigation: the scope note + the no-live-server rule.

## P7.29 — Record the temporal operators (§5.5) with clock semantics per property

- **Objective:** Freeze the six temporal operators for CNC properties, each with its clock semantics, so a property without timing evidence cannot pass.
- **Foundation trace:** system_design §5.5; §9.1 (properties); context 08 (Temporal operators)
- **Inputs / prerequisites:** P7.06, P7.08.
- **Steps:**
  1. Record the six operators (the design's own invention, NOT Lamport's — context 08): `always`, `eventually_within`, `never_until` (the §9.3 example uses `forbidden` for the same idea — record the naming: `forbidden` in §9.3 vs `never_until` in §5.5, and fix one name per property with a mapping), `sequence`, `stable_for`, `rising_edge`.
  2. Require each property to specify its clock semantics (P7.08 domain + the runtime profile it is evaluated in).
  3. Require the evaluation rule: if the backend cannot provide the timing evidence a property needs, the result is `UNSUPPORTED` or `INCONCLUSIVE`, not a pass (context 08).
  4. Map each §9.1/§9.3 property to its operator: `permit_requires_machine_ready` → `always` (invariant); `request_has_bounded_response` → `eventually_within`; the `plc.start_machining` prohibition → `never_until`/`forbidden` (with the naming fixed in step 1).
- **Deliverable / output:** Temporal-operator note + property→operator map.
- **Acceptance criteria / exit check:**
  - [ ] All six operators are listed with the not-Lamport's label.
  - [ ] The `forbidden`/`never_until` naming is fixed with a mapping.
  - [ ] Clock semantics are required per property.
  - [ ] Missing timing evidence maps to UNSUPPORTED/INCONCLUSIVE.
  - [ ] All contract properties are mapped to operators.
- **Owner role:** Principal engineering
- **Dependencies:** P7.06, P7.08
- **Verification method:** Inspect the note against §5.5 and context 08; check every property has a clock semantic.
- **Risks / failure modes:** A property evaluated in the wrong clock domain; Lamport cited as the source of the operators. Mitigation: per-property clock semantics + the not-Lamport label.

## P7.30 — Apply the Level 2 vs Level 3 boundary: what stays out of this phase

- **Objective:** Draw the boundary between narrow Level 2 (this phase) and Level 3 (Phase 8) so no Level 3 claim leaks into Gate 3.
- **Foundation trace:** system_design §2 (Level 3: integrated system validation via existing simulation); §10.4; §16 Gate 3 vs Gate 5
- **Inputs / prerequisites:** P7.22; P7.26.
- **Steps:**
  1. Record the §2 Level 3 definition: does the complete robot cell behave correctly under defined operating scenarios (production cycles, device failures, delayed responses, process interruptions) — expanded through existing simulation integrations.
  2. Record what this phase does NOT do: no production-cycle validation, no integrated-system validation, no simulation integration (Visual Components/SIMIT/iPhysics evaluation is Phase 8), no `simulation_time` clock domain (P7.08).
  3. Require every Phase 7 artefact that mentions Level 3 to label it as Phase 8 work, with the Phase 8 subtask that owns it (P8.13–P8.17) once Phase 8 exists.
  4. Record the consequence: Gate 3 (P7.26) cannot be used as evidence for Level 3 — the Gate 3 pack is Level 1 + narrow Level 2 only.
- **Deliverable / output:** Level 2/3 boundary note.
- **Acceptance criteria / exit check:**
  - [ ] The §2 Level 3 definition is recorded.
  - [ ] The Phase 7 exclusions (production cycles, simulation integration, `simulation_time`) are listed.
  - [ ] Level 3 mentions are labelled as Phase 8 work.
  - [ ] The Gate 3 non-evidence-for-Level-3 rule is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P7.22, P7.26
- **Verification method:** Inspect the note against §2; grep Phase 7 artefacts for Level 3 claims — zero unlabelled hits.
- **Risks / failure modes:** Gate 3 presented as "the cell is validated"; a simulation integration started here without the Phase 8 evaluation. Mitigation: the boundary note + the labelling rule.

## P7.31 — Restate the safety boundary for the CNC cell (§12.3)

- **Objective:** Restate, for the CNC phase specifically, that Workcell CI is not a safety verifier — so no CNC result can be read as one.
- **Foundation trace:** system_design §12.3; §1; §18 ADR-012; main.md §10 (ISO 10218-2 boundary)
- **Inputs / prerequisites:** P7.10–P7.22.
- **Steps:**
  1. Reproduce the §12.3 list for the CNC context: the first release is NOT a safety PLC verifier, an emergency-stop verifier, a protective-stop verification tool, a safety-system certification instrument, a replacement for machinery risk assessment, or a means of changing safety-related logic automatically.
  2. State the ISO 10218-2:2025 boundary (main.md §10; §12.3): Workcell CI must not represent its ordinary regression results as satisfying ISO 10218-2 requirements for robot applications/cells; passing tests does not establish compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849 (§1).
  3. Require the one-line safety-boundary statement in the Phase 6 HTML report (P6.14) to appear on the CNC summary as well.
  4. Record that a fault-handling scenario (P7.16–P7.17) tests the PLC's defined fault response, not the cell's safety functions — the two must never be conflated in any report.
- **Deliverable / output:** CNC safety-boundary note.
- **Acceptance criteria / exit check:**
  - [ ] All six §12.3 exclusions are reproduced.
  - [ ] The ISO 10218-2 boundary + the four standards (§1) are stated.
  - [ ] The one-line statement appears on the CNC summary.
  - [ ] The fault-scenario vs safety-function distinction is stated.
- **Owner role:** Security + principal engineering
- **Dependencies:** P7.10–P7.22
- **Verification method:** Inspect the note against §12.3/§1; check the CNC summary carries the one-line statement.
- **Risks / failure modes:** A passed fault scenario cited as proof the cell is safe; a report that drops the boundary line. Mitigation: the note + the summary-line requirement.

## P7.32 — Verify the phase against the §15.4 success criteria (pre-check, not a verdict)

- **Objective:** Test the Phase 7 outputs against the §15.4 success criteria as a pre-check, recording honestly which criteria can and cannot yet be judged.
- **Foundation trace:** system_design §15.4; §15.3 (benchmark corpus — Phase 8); context 13
- **Inputs / prerequisites:** P7.21–P7.26.
- **Steps:**
  1. List the §15.4 aims: no missed impacted tests in the defined ground-truth revision set; no false PASS when execution/analysis is incomplete; reproducible test selection; explicitly documented unsupported constructs; demonstrated execution-time savings on at least some nontrivial suites.
  2. For each aim, record: assessable in this phase (with the evidence), or NOT assessable yet (because the §15.3 corpus does not exist until Phase 8 — context 13 FLAG) — and never record a not-yet-assessable aim as met.
  3. Record the §15.4 qualifier: the first aim is a benchmark acceptance target, not a proof the algorithm is safe for all industrial programs.
  4. Feed the assessable results (e.g. no-false-PASS per Phase 6 P6.17, reproducibility per Phase 6 P6.29) into the Gate 3 verdict (P7.26) as supporting evidence, labelled as such.
- **Deliverable / output:** §15.4 pre-check note.
- **Acceptance criteria / exit check:**
  - [ ] All five §15.4 aims are listed.
  - [ ] Each aim is marked assessable (with evidence) or not-yet-assessable (with the corpus reason).
  - [ ] No not-yet-assessable aim is recorded as met.
  - [ ] The benchmark-target-not-proof qualifier is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P7.21–P7.26
- **Verification method:** Inspect the note against §15.4 and context 13; check no aim is marked met without evidence.
- **Risks / failure modes:** §15.4 claimed met before the corpus exists; a benchmark target presented as a safety proof. Mitigation: the assessable/not-yet-assessable split + the qualifier.

## P7.33 — Handover to Phase 8 (multiple backends + Level 3)

- **Objective:** Hand over the complete, checkable Phase 7 CNC work to Phase 8, with open items named, not hidden.
- **Foundation trace:** system_design §16 (Gate 3 → Gate 5; Level 3 expands through existing simulation integrations); context 12
- **Inputs / prerequisites:** P7.01–P7.32; CHECKLIST.md exit-gate evidence.
- **Steps:**
  1. List every Phase 7 deliverable with its location and status (done with evidence / open with owner / blocked with blocker).
  2. List the open decisions carried forward: canonical machine (P7.01, if OPEN), door signal (P7.05), deadlines (P7.07), undeclared signals (P7.04), schema registry (P7.06), representative project (P7.27).
  3. State the Phase 8 entry condition: Phase 8's Level 3 work builds on the Phase 7 Level 2 baseline (per-scenario bundles + mutation report); a Level 3 claim that contradicts a Phase 7 Level 2 result must be dispositioned, not ignored.
  4. Record the handover (deliverables, open items, entry condition) in the phase handover note and notify the coordinator (no MASTER_LEDGER.md is written by this phase).
- **Deliverable / output:** Phase 7 → Phase 8 handover note.
- **Acceptance criteria / exit check:**
  - [ ] Every P7.01–P7.32 deliverable is listed with location + status.
  - [ ] All open decisions/blockers are listed with owners.
  - [ ] The Phase 8 entry condition (Level 2 baseline + contradiction disposition) is stated.
  - [ ] The handover note exists and the coordinator has been notified (record how).
- **Owner role:** Principal engineering (coordinator)
- **Dependencies:** P7.01–P7.32
- **Verification method:** Inspect the handover note against CHECKLIST.md; confirm every deliverable path resolves.
- **Risks / failure modes:** An open blocker (e.g. door signal) discovered by Phase 8 mid-build; a Level 3 result contradicting Level 2 with no disposition. Mitigation: the open-item list + the entry condition.
