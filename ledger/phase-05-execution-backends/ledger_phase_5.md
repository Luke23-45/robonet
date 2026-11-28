# Ledger — Phase 5: Execution Backends

| Field | Value |
|---|---|
| Phase | Phase 5 — Execution backends |
| Design trace | system_design §6.3, §10 (§10.1–§10.4), §11.3, §12.2–§12.3, §13.1, §16 Gate 3 (execution half), §17 (spikes A/B/C), §18 ADR-002; context 09, 04, 11, 14; main.md §6D, §7, §11 |
| Gate | system_design §16 Gate 3 (Test contracts and execution, weeks 7–8) — this phase owns the execution half of Gate 3; the contract half is Phase 4. Gate 3's deliverable is executable regression tests against a real supported program runtime. |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Authority | `docs/foundations/main.md` (518 lines) and `docs/foundations/system_design.md` (2,110 lines, §§1–20) govern; `docs/context/` v5 FINALIZED 28 Nov 2026 is the working context, but v5 had NO fresh independent review, so every version/date/number acted on here was re-verified against a primary source in `RESEARCH.md`. Where the design and context disagree, the design wins; where the design is internally inconsistent, the inconsistency is recorded, not silently resolved. |
| Hard rules | Use the real target semantics: execute the actual PLC program in an existing runtime; do NOT create a PLC interpreter (§10.3, ADR-002). A Beremiz result must never be presented as proof of Siemens, Beckhoff, or CODESYS equivalence (§10.2). A partial run must never become an unqualified PASS (§8.5). Results are exactly `PASS` / `FAIL` / `INCONCLUSIVE` / `UNSUPPORTED` / `ERROR` / `CANCELLED`, each carrying a scope record (§8.5). No safety/certification claims. No "CellGuard" name anywhere. No universal vendor-neutrality claim. No HIL by default — HIL is a later, separately qualified integration (§10.2). |

## How to use this ledger

- Every subtask has an ID (`P5.01`…), a design trace, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) at creation.
- Subtask IDs are stable: `P5.<nn>`. New subtasks added in review continue the sequence; never renumber existing IDs, because other phases cross-reference them.
- Cross-references: Phase 5 consumes the frozen contract schema (P4.01), the test-scenario format (P4.11), the clock-domain rules (P4.16–P4.17), the property-monitor contract (P4.18–P4.20), and the selection modes/fallback/result rules (P3.21–P3.24). It also consumes the P3.10 re-execution verification (P4.33) — only re-derived P3.10 edges, never sketch-based ones. The next phase (evidence/CI, coordinator-owned) consumes the backend capability declarations (P5.02), the trace schema (P5.24–P5.25), and the result mapping (P5.31). Do not duplicate subtasks across phases; later phases reference `P5.xx` IDs.
- No backend is frozen by this phase until the §17 spikes (P5.17–P5.19) are run and the decision (P5.21) is recorded. Beremiz is the reference/development backend, not the selected industrial backend.

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person.

---

## P5.01 — Freeze the backend adapter interface (twelve operations)

- **Objective:** Freeze the strict adapter interface every execution backend must implement.
- **Trace:** system_design §10.1; context 09 (Adapter interface)
- **Inputs / prerequisites:** system_design §10.1; context 09.
- **Steps:**
  1. Record the twelve §10.1 operations verbatim: `identify_runtime()`, `identify_project()`, `prepare_environment()`, `load_project()`, `reset_controller()`, `start_controller()`, `apply_input_stimulus()`, `execute_cycles()`, `read_process_state()`, `collect_runtime_trace()`, `stop_controller()`, `restore_environment()`.
  2. Define each operation's contract: inputs, outputs, and failure modes, in backend-neutral terms.
  3. Record the §10.1 rule: not every runtime exposes every operation — each backend must declare its capabilities (P5.02), and the interface must record which operations a given backend does not support.
  4. State that the interface is versioned (per §13.1's versioned adapter/core interface) and that breaking changes to it need a recorded decision.
- **Deliverable / output:** Backend adapter-interface specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification lists all twelve §10.1 operations.
  - [ ] Each operation has defined inputs, outputs, and failure modes.
  - [ ] The specification states the not-every-operation rule and the declaration requirement.
  - [ ] The specification states the interface-versioning rule.
- **Owner role:** Architect
- **Dependencies:** None (first subtask).
- **Verification method:** Check against §10.1; a backend implementing only a subset lists its unsupported operations explicitly.
- **Risks / failure modes:** A backend silently omits an operation and the orchestrator assumes it ran. Mitigation: explicit declaration requirement.

## P5.02 — Freeze the backend capability-declaration table (eight capabilities)

- **Objective:** Freeze the eight capabilities each backend must declare, so a test plan requiring a missing capability is rejected.
- **Trace:** system_design §10.1; context 09 (Adapter interface)
- **Inputs / prerequisites:** P5.01.
- **Steps:**
  1. Record the eight §10.1 capabilities verbatim: `project_import` (can import or identify the engineering project); `cycle_control` (can step or control execution cycles); `io_read_write` (can stimulate inputs and observe outputs); `trace_collection` (can collect ordered execution evidence); `virtual_controller` (executes the actual PLC program in a supported virtual runtime); `system_test` (supports tests through an external interface); `coverage` (provides usable program or function-block coverage); `reset` (can return to a known initial state).
  2. Define the declaration format: per backend, per capability, supported/unsupported + version + notes.
  3. Define the rejection rule (§10.1): "We should reject a test plan requiring capabilities the backend does not have."
  4. Require the declaration to be re-verified per backend version (a capability present in one version is not assumed present in the next).
- **Deliverable / output:** Capability-declaration table + rejection rule.
- **Acceptance criteria / exit check:**
  - [ ] The table lists all eight §10.1 capabilities with the §10.1 descriptions.
  - [ ] The declaration format is defined.
  - [ ] The rejection rule is stated.
  - [ ] The per-version re-verification rule is stated.
- **Owner role:** Architect
- **Dependencies:** P5.01.
- **Verification method:** Check against §10.1; a test plan requiring `cycle_control` on a backend without it is rejected in a review test.
- **Risks / failure modes:** A test runs on a backend that cannot control cycles and its timing assertions are meaningless. Mitigation: rejection rule.

## P5.03 — Specify the capability-mismatch rejection procedure

- **Objective:** Specify exactly what happens when a test plan requires a capability the selected backend lacks.
- **Trace:** system_design §10.1; context 09 (Adapter interface)
- **Inputs / prerequisites:** P5.02; P4.11 (test-scenario format), P4.22 (catalog index).
- **Steps:**
  1. Define the check point: capability matching runs at test-plan time (before any execution), using the catalog index's required capabilities (P4.22) against the backend's declaration (P5.02).
  2. Define the outcome: the test is not executed; the run result for that test is `UNSUPPORTED` with the missing capability named (per §8.5: the project/test contains functionality outside the declared support profile — here, outside the backend's declared capabilities).
  3. Require that the mismatch is recorded in the selection/execution record with the backend id, backend version, and the missing capability.
  4. State that the mismatch must never be worked around by silently substituting another backend or by dropping the requirement.
- **Deliverable / output:** Capability-mismatch rejection procedure.
- **Acceptance criteria / exit check:**
  - [ ] The procedure defines the check point (test-plan time).
  - [ ] The procedure defines the not-executed / UNSUPPORTED outcome with the capability named.
  - [ ] The procedure requires the mismatch record (backend id/version/capability).
  - [ ] The procedure forbids silent substitution or requirement-dropping.
- **Owner role:** Execution engineer
- **Dependencies:** P5.02.
- **Verification method:** A test requiring `coverage` on a backend without it yields UNSUPPORTED with `coverage` named; no execution occurs.
- **Risks / failure modes:** A test is silently run on a different backend and its results are attributed to the planned one. Mitigation: the no-substitution rule.

## P5.04 — Specify the Beremiz reference backend (category A)

- **Objective:** Specify the Beremiz reference software runtime backend: what it is for, what it must do, and its limits.
- **Trace:** system_design §10.2 (category A); context 09 (Three backend categories); main.md §7
- **Inputs / prerequisites:** P5.01–P5.02; RESEARCH.md §2 (Beremiz v1.6.2 verified).
- **Steps:**
  1. Record the §10.2 category-A definition: used to build and reproduce the test-orchestration architecture in an open environment; candidate Beremiz.
  2. Record Beremiz's verified properties (RESEARCH.md): open-source IEC 61131-3 IDE/runtime since 2007; PLCopen XML; CLI; compiles PLC to C then native; latest v1.6.2 released 08 Nov 2026 (v1.6.1 31 Oct 2026).
  3. Specify the backend's adapter implementation: which of the twelve P5.01 operations it implements, which of the eight P5.02 capabilities it declares, and how it maps Beremiz CLI/runtime behaviour to them.
  4. State that Beremiz is the development/reference backend for proving the orchestration architecture, and that its selection as reference does not select it as the industrial backend (P5.21).
- **Deliverable / output:** Beremiz reference-backend specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification states the §10.2 category-A purpose.
  - [ ] The specification records Beremiz's verified properties and version.
  - [ ] The specification maps Beremiz behaviour to the P5.01 operations and P5.02 capabilities.
  - [ ] The specification states the reference-vs-industrial distinction.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P5.02.
- **Verification method:** Check against §10.2 and RESEARCH.md; the operation/capability mapping is complete (every operation is implemented, unsupported, or explicitly out of scope with reason).
- **Risks / failure modes:** Beremiz is treated as the selected industrial backend by default. Mitigation: explicit distinction + P5.21 decision.

## P5.05 — Enforce the Beremiz result-labelling rule (no equivalence proof)

- **Objective:** Specify that every result produced on Beremiz is labelled as a result for that runtime, and must never be presented as proof of Siemens, Beckhoff, or CODESYS equivalence.
- **Trace:** system_design §10.2 (category A); context 09 (category A); main.md §7
- **Inputs / prerequisites:** P5.04; P3.23 (result/scope contract).
- **Steps:**
  1. Record the §10.2 rule verbatim in substance: Beremiz results must be labelled as results for that runtime; "We cannot use them as proof of Siemens, Beckhoff or CODESYS runtime equivalence."
  2. Define the labelling: every Beremiz result record carries the runtime identity (Beremiz + version), the backend version, and the label "reference runtime — not equivalent to [vendor runtime]".
  3. Require that any report, dashboard, or evidence bundle carrying Beremiz results shows the label alongside the result, not in a footnote the reader can miss.
  4. State that the same labelling discipline applies to any reference runtime substituted for Beremiz in Spike C (P5.19).
- **Deliverable / output:** Beremiz result-labelling rule.
- **Acceptance criteria / exit check:**
  - [ ] The rule states the §10.2 no-equivalence requirement.
  - [ ] The rule defines the per-result label (runtime identity + version + wording).
  - [ ] The rule requires the label alongside the result in every report.
  - [ ] The rule extends to any Spike C substitute runtime.
- **Owner role:** Execution engineer
- **Dependencies:** P5.04, P3.23.
- **Verification method:** A sample Beremiz result record shows the label; a reviewer confirms no report presents it as vendor-equivalent.
- **Risks / failure modes:** A Beremiz pass is cited as proof a Siemens program is correct. Mitigation: per-result labelling + the §10.2 rule.

## P5.06 — Specify the Siemens PLCSIM Advanced backend (category B)

- **Objective:** Specify the Siemens PLCSIM Advanced vendor virtual-controller backend: what it must do and its verified version bounds.
- **Trace:** system_design §10.2 (category B); context 09 (category B), 04 (PLCSIM Advanced)
- **Inputs / prerequisites:** P5.01–P5.02; RESEARCH.md §2 (PLCSIM Advanced V8.0 verified).
- **Steps:**
  1. Record the §10.2 category-B definition: the primary industrial execution path; use the target manufacturer's test/simulation interfaces whenever they offer access to the real control program.
  2. Record the verified version bounds (RESEARCH.md): PLCSIM Advanced V8.0, TIA Portal V21-era release; simulates S7-1500 / ET 200SP / ET 200pro / Drive Controller / Software-Open Controllers and newly added S7-1200 G2 (firmware V4.1; V1.0 also supported); loads TIA projects V14–V21, CPU firmware V1.8–V4.1 (Siemens ID 109990051).
  3. Record the version qualifier (context 04): V14–V21 is the range of project versions it can load, not the TIA version it pairs with (V21); the V8.0→V21 pairing is corroborated by Siemens ID 109997336; earlier pairing legs (V2.0→V15 … V7.0→V20) are UNVERIFIED from a primary Siemens source — do not cite the full chain as verified.
  4. Specify the adapter mapping: which P5.01 operations and P5.02 capabilities the backend declares, how TIA Portal projects are identified/loaded, and how instances are created and controlled.
- **Deliverable / output:** PLCSIM Advanced backend specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification states the §10.2 category-B purpose.
  - [ ] The specification records the verified V8.0 bounds with the Siemens IDs.
  - [ ] The specification states the V14–V21 qualifier and the unverified earlier legs.
  - [ ] The specification maps the backend to the P5.01 operations and P5.02 capabilities.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P5.02.
- **Verification method:** Check against §10.2, context 04, and RESEARCH.md; a text search confirms no unverified pairing leg is cited as verified.
- **Risks / failure modes:** An old TIA project is assumed loadable because "V8.0 supports V14–V21" was read as a pairing claim. Mitigation: explicit qualifier.

## P5.07 — Specify the TIA Portal Test Suite integration

- **Objective:** Specify how the Siemens TIA Portal Test Suite (application test + system test) is integrated as the test-execution path on the Siemens backend.
- **Trace:** system_design §3.1, §10.2; context 04 (TIA Test Suite); main.md §2
- **Inputs / prerequisites:** P5.06; RESEARCH.md §2 (Test Suite verified).
- **Steps:**
  1. Record the verified patterns (RESEARCH.md): system test uses Arrange–Wait–Assert via OPC UA (SIL with PLCSIM Advanced; HIL on S7-1200/S7-1500); application test uses Arrange–Act–Assert (AAA) with PLCSIM Advanced. Do NOT attribute AAA to system test.
  2. Specify the integration: how Workcell CI test scenarios (P4.11) map to Test Suite test cases (`.tst` import/export via Openness SaveToFile/LoadFromFile), and how results are collected back.
  3. Specify the version bounds: Test Suite Advanced V21 current; application tests execute only with SIMATIC S7-PLCSIM Advanced; S7-PLCSIM Advanced V8 supports the S7-1200 G2 family (SiePortal).
  4. State that the Test Suite is integrated, not recreated: Workcell CI does not reimplement its test-case editor or its OPC UA system-test execution.
- **Deliverable / output:** TIA Test Suite integration specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification states both patterns correctly (Arrange–Wait–Assert for system test; AAA for application test).
  - [ ] The specification defines the scenario-to-Test-Suite mapping and result collection.
  - [ ] The specification records the V21 / PLCSIM Advanced V8 bounds.
  - [ ] The specification states the integrate-don't-recreate rule.
- **Owner role:** Execution engineer
- **Dependencies:** P5.06.
- **Verification method:** Check against the Siemens TIA docs; a text search confirms AAA is never attributed to system test.
- **Risks / failure modes:** A system test is written in AAA form and its "Act" step has no meaning in the system-test pattern. Mitigation: correct pattern per test type.

## P5.08 — Specify the CODESYS Test Manager backend (category B)

- **Objective:** Specify the CODESYS runtime + Test Manager backend, including its CLI automation path.
- **Trace:** system_design §10.2 (category B); context 09 (category B), 04 (CODESYS Test Manager)
- **Inputs / prerequisites:** P5.01–P5.02; RESEARCH.md §2 (Test Manager 5.2.0.0 verified).
- **Steps:**
  1. Record the verified CLI facts (RESEARCH.md): new `--runtest` syntax; requires CODESYS V3.5 SP19 Patch 3+ and Test Manager 5.2.0.0+; `--noUI` requires SP22+ and only with `--runtest`; `--noUI` still requires a Windows desktop session and modal dialogs may still appear; Test Manager 5.2.0.0 released 11 Nov 2026.
  2. Specify the adapter mapping: how test scripts (in a test repository) are invoked via `--runtest --testscript=… --testscriptversion=… --testreportfolder=… --testreportformat=html,xml --testprogress=stdout`, how reports are collected, and how the exit code is interpreted.
  3. Specify the version bounds: Test Manager 5.2.0.0 requires CODESYS Development System V3.5.19.30 or higher; 64-bit support from 4.2.2.0; part of the CODESYS Professional Developer Edition bundle.
  4. Record the licensing consequence: Test Manager is a licensed component (Professional Developer Edition); the backend specification must record the licence requirement and that CI execution needs it.
- **Deliverable / output:** CODESYS Test Manager backend specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification records the verified CLI facts (SP19 Patch 3+, 5.2.0.0+, `--noUI` SP22+).
  - [ ] The specification defines the `--runtest` invocation, report collection, and exit-code interpretation.
  - [ ] The specification records the version bounds and the Professional Developer Edition licence requirement.
  - [ ] The specification states the `--noUI` Windows-desktop-session caveat.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P5.02.
- **Verification method:** Check against the CODESYS online help and release page; the example command line matches the documented options.
- **Risks / failure modes:** CI runs `--noUI` on SP19 and fails silently, or runs headless without a desktop session and hangs on a modal dialog. Mitigation: version gate + caveat.

## P5.09 — Specify the TwinCAT / TcUnit backend (category B)

- **Objective:** Specify the Beckhoff TwinCAT backend with supported test tooling, recording TcUnit's community status and the archived-runner consequence.
- **Trace:** system_design §10.2 (category B); context 09 (category B), 04 (TcUnit)
- **Inputs / prerequisites:** P5.01–P5.02; RESEARCH.md §2 (TcUnit status).
- **Steps:**
  1. Record the §10.2 candidate: Beckhoff TwinCAT with supported test tooling.
  2. Record the verified TcUnit facts (context 04): community open-source xUnit for TwinCAT 3 (FB_TestSuite, Runner for Jenkins/Azure DevOps, MIT licence); **NOT a Beckhoff product**; latest version UNVERIFIED — do not pin a version.
  3. Record the archived-runner consequence (context 04): the TcUnit-Runner repo (github.com/TcUnit/TcUnit-Runner) is ARCHIVED — GitHub shows "Archived: Yes" and the README begins "# Archived — This project is archived." The framework (TcUnit) is separate from the archived runner.
  4. Specify the backend accordingly: pin a known-good TcUnit release or plan an alternative Jenkins/Azure DevOps integration before relying on the CI path; record the decision as OPEN until the spike (P5.17–P5.19) or a TwinCAT-specific spike records it.
- **Deliverable / output:** TwinCAT/TcUnit backend specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification names TwinCAT with supported test tooling as the §10.2 candidate.
  - [ ] The specification states TcUnit's community status and that it is not a Beckhoff product.
  - [ ] The specification states the archived-runner fact and the pin-or-alternative consequence.
  - [ ] The specification records the CI-path decision as OPEN.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P5.02.
- **Verification method:** Check against context 04; a text search confirms TcUnit is never called a Beckhoff product and no version is pinned.
- **Risks / failure modes:** The CI path is built on the archived runner and breaks with no upstream. Mitigation: pin-or-alternative decision recorded OPEN.

## P5.10 — Enforce the no-PLC-interpreter rule (ADR-002)

- **Objective:** Record and enforce the architecture rejection: Workcell CI must not create its own PLC interpreter.
- **Trace:** system_design §10.3, §18 ADR-002; context 09 (ADR-002)
- **Inputs / prerequisites:** P5.01.
- **Steps:**
  1. Record the §10.3 rejection verbatim in substance: do not create our own interpreter for IEC 61131-3 merely to support testing; an interpreter approximating vendor-specific timers, task ordering, retained state, interrupts, and data types would introduce an additional semantic implementation requiring its own validation.
  2. Record the §10.3 alternative: parse supported source representations for analysis; use existing compilers/runtimes for actual execution; use model-based test doubles for external equipment; record the runtime identity and semantic profile; treat unsupported constructs conservatively.
  3. Record the §10.3 value statement: "For nontrivial industrial projects, executing the original program in the actual supported runtime is far more valuable than executing a simplified translation."
  4. Define the enforcement: any proposal to execute PLC logic outside a supported runtime must be rejected with reference to this subtask; the rejection is recorded.
- **Deliverable / output:** No-interpreter rule (ADR-002, proposed) in the backend specification.
- **Acceptance criteria / exit check:**
  - [ ] The rule states the §10.3 rejection and its reasoning.
  - [ ] The rule states the §10.3 alternative (parse for analysis; execute on real runtimes).
  - [ ] The rule states the value statement.
  - [ ] The rule defines the enforcement (reject + record).
- **Owner role:** Architect
- **Dependencies:** P5.01.
- **Verification method:** Check against §10.3; no Phase 5 deliverable describes an interpreter, translator-execution path, or simplified runtime.
- **Risks / failure modes:** A "quick" interpreter is built for one test and becomes the de facto execution path. Mitigation: enforcement rule.

## P5.11 — Specify runtime-identity and semantic-profile recording

- **Objective:** Specify what runtime identity and semantic profile every execution must record, so results are traceable to the exact execution semantics.
- **Trace:** system_design §10.3, §6.3, §11.1; context 09 (§10.3)
- **Inputs / prerequisites:** P5.01–P5.02; P4.30 (traceability).
- **Steps:**
  1. Record the §6.3 runtime-model contents: task scheduling, scan cycles, input sampling, output updates, retained state, timer behaviour, interrupts/event-triggered tasks, startup/restart behaviour, runtime/library versions.
  2. Define the runtime-identity record: runtime name + version, backend id + version, controller profile, task configuration, timer semantics, library versions, build/compiler versions.
  3. Require that the identity record is captured per run and carried in the evidence manifest (§11.1: runtime identity, toolchain identity, backend version, clock profile).
  4. State that a result without a runtime-identity record is incomplete evidence and must be reported INCONCLUSIVE, not PASS.
- **Deliverable / output:** Runtime-identity record specification.
- **Acceptance criteria / exit check:**
  - [ ] The record covers all nine §6.3 runtime-model items.
  - [ ] The record defines the identity fields (runtime, backend, profile, tasks, timers, libraries, toolchain).
  - [ ] The record requires per-run capture and manifest carriage.
  - [ ] The record states the missing-identity consequence (INCONCLUSIVE).
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P4.30.
- **Verification method:** A sample run's manifest shows all identity fields; a run without them is flagged INCONCLUSIVE in a review test.
- **Risks / failure modes:** Two runs on different runtime versions are compared as if identical. Mitigation: per-run identity record.

## P5.12 — Specify the robot test double (discrete-event model)

- **Objective:** Specify the robot test double as a discrete-event model of the robot's PLC-visible interface states.
- **Trace:** system_design §10.4; context 09 (§10.4)
- **Inputs / prerequisites:** P5.01; P4.01 (contract schema).
- **Steps:**
  1. Record the §10.4 robot test-double states: initialized, ready, load_request, load_complete, fault, reset.
  2. State that these are logical interface states, not a kinematics/physics simulation (P5.14).
  3. Define the double's behaviour: which transitions it supports, which signals it drives (per the contract, P4.01), and how it responds to PLC outputs (e.g. load_permit).
  4. Require that the double's state model is derived from the contract (P4.01), not invented independently; any signal the double drives must be declared in the contract.
- **Deliverable / output:** Robot test-double specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification lists the six §10.4 robot states.
  - [ ] The specification states the logical-interface-states scope.
  - [ ] The specification defines the double's transitions and PLC-output responses.
  - [ ] The specification requires contract derivation for every driven signal.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P4.01.
- **Verification method:** Check against §10.4; every signal the double drives appears in the contract with all P4.02 fields.
- **Risks / failure modes:** The double invents a signal the contract never declares and the test checks a fiction. Mitigation: contract-derivation rule.

## P5.13 — Specify the CNC test double (discrete-event model)

- **Objective:** Specify the CNC machine test double as a discrete-event model of the machine's PLC-visible interface states.
- **Trace:** system_design §10.4; context 09 (§10.4)
- **Inputs / prerequisites:** P5.01; P4.01.
- **Steps:**
  1. Record the §10.4 CNC test-double states: ready, door_open, cycle_running, cycle_complete, fault.
  2. State that these are logical interface states, not a physics simulation (P5.14), and that they are not the same as the §5.2/§9.1/§14.2 state models — do not merge the lists without a decision (context 09 note; P4.03 owns the protocol state machine).
  3. Define the double's behaviour: transitions, which signals it drives per the contract, and how it responds to PLC outputs (e.g. start_machining permission).
  4. Require that the double's state model is derived from the contract (P4.01); any signal it drives must be declared in the contract (P4.09 reconciliation applies).
- **Deliverable / output:** CNC test-double specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification lists the five §10.4 CNC states.
  - [ ] The specification states the no-merge rule for the state-model lists.
  - [ ] The specification defines the double's transitions and PLC-output responses.
  - [ ] The specification requires contract derivation for every driven signal.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P4.01.
- **Verification method:** Check against §10.4; the double's states are not presented as the protocol state machine.
- **Risks / failure modes:** The double's five states are mistaken for the canonical protocol machine. Mitigation: no-merge rule + P4.03 reference.

## P5.14 — Freeze the simulation boundary (no kinematics or physics)

- **Objective:** Freeze the first-release simulation boundary: discrete-event test doubles only; no robot kinematics, physics, collision, trajectory, or dynamic models.
- **Trace:** system_design §10.4; context 09 (§10.4)
- **Inputs / prerequisites:** P5.12–P5.13.
- **Steps:**
  1. Record the §10.4 rule verbatim in substance: the first release should not implement robot kinematics or physics; the test environment needs only a discrete-event model of the external devices to exercise PLC interfaces.
  2. List what belongs to an established robotics simulator or OEM tool, not Workcell CI: robot movement simulation, collision calculation, trajectory planning, dynamic physical models.
  3. State that any test requiring kinematics/physics evidence is out of scope for v0.1 and must be recorded as such, not approximated by the test double.
  4. Require that no Phase 5 deliverable claims the test doubles simulate physical behaviour.
- **Deliverable / output:** Simulation-boundary statement in the backend specification.
- **Acceptance criteria / exit check:**
  - [ ] The statement records the §10.4 rule.
  - [ ] The statement lists the out-of-scope physics items.
  - [ ] The statement requires out-of-scope tests to be recorded as such.
  - [ ] The statement forbids physical-behaviour claims for the doubles.
- **Owner role:** Architect
- **Dependencies:** P5.12, P5.13.
- **Verification method:** Check against §10.4; a text search confirms no Phase 5 deliverable claims kinematics/physics simulation.
- **Risks / failure modes:** A test double is presented as a robot simulation and its results are read as physical validation. Mitigation: explicit boundary + claim prohibition.

## P5.15 — Define the HIL boundary (later, separately qualified integration)

- **Objective:** Define hardware-in-the-loop as a later, separately qualified integration — not a default backend.
- **Trace:** system_design §10.2 (category C), §12.2; context 09 (category C), 11
- **Inputs / prerequisites:** P5.01.
- **Steps:**
  1. Record the §10.2 category-C definition: a later, separately qualified integration; it can provide evidence involving real hardware, but it must operate in an isolated test environment with appropriate human controls, access restrictions, and physical safeguards.
  2. State that HIL is NOT in v0.1 scope and no Phase 5 deliverable implements or assumes it.
  3. Define the qualification gate in outline (detail is P5.16): separate deployment qualification, physical safety assessment, human authorization, and isolation procedure (§12.2) must all exist before any HIL execution.
  4. Record that communication with physical equipment never implies it is safe to operate (context 11).
- **Deliverable / output:** HIL-boundary statement in the backend specification.
- **Acceptance criteria / exit check:**
  - [ ] The statement records the §10.2 category-C definition.
  - [ ] The statement excludes HIL from v0.1.
  - [ ] The statement lists the four qualification prerequisites.
  - [ ] The statement records the communication-≠-safe-to-operate rule.
- **Owner role:** Architect
- **Dependencies:** P5.01.
- **Verification method:** Check against §10.2 and §12.2; no Phase 5 deliverable implements HIL.
- **Risks / failure modes:** A demo connects to real hardware and is presented as a qualified HIL result. Mitigation: explicit exclusion + qualification gate.

## P5.16 — Specify HIL safety, human-control, and isolation requirements

- **Objective:** Specify the requirements that must be met before any future HIL execution, so the boundary in P5.15 is enforceable.
- **Trace:** system_design §10.2, §12.2, §12.3; context 09, 11
- **Inputs / prerequisites:** P5.15.
- **Steps:**
  1. Record the §12.2 HIL requirements: separate deployment qualification, physical safety assessment, human authorization, and isolation procedure — "the tool must not assume it can safely operate physical equipment merely because it can establish communication."
  2. Record the §12.3 safety boundary: the first release is NOT a safety PLC verifier, emergency-stop verifier, protective-stop verification tool, safety-system certification instrument, replacement for machinery risk assessment, or means of changing safety-related logic automatically. Workcell CI must not represent its ordinary regression results as satisfying ISO 10218-2:2025 requirements.
  3. Record the deployment requirements: isolated test environment, human controls, access restrictions, physical safeguards (§10.2); no default network path from an ordinary CI runner to production machinery (§12.1); production connectivity prohibited by default (§12.2).
  4. State that these requirements are prerequisites for a future HIL decision, not work authorised by this phase; the HIL decision itself (including OQ-27, the "qualified" procedure) remains OPEN.
- **Deliverable / output:** HIL prerequisite-requirements note.
- **Acceptance criteria / exit check:**
  - [ ] The note lists the four §12.2 prerequisites.
  - [ ] The note lists the six §12.3 exclusions and the ISO 10218-2:2025 rule.
  - [ ] The note states the isolation/production-connectivity rules.
  - [ ] The note states that HIL remains OPEN (OQ-27) and unauthorised by this phase.
- **Owner role:** Architect
- **Dependencies:** P5.15.
- **Verification method:** Check against §10.2, §12.2, §12.3; a text search confirms no Phase 5 deliverable claims any safety/certification status.
- **Risks / failure modes:** HIL is attempted without a safety assessment because "the tool connected successfully". Mitigation: prerequisite list + the communication rule.

## P5.17 — Run Spike A: Siemens (TIA Openness + PLCSIM Advanced)

- **Objective:** Run the §17 Spike A experiment: validate TIA Openness project import, PLC block identification, supported test-case handling, and PLCSIM Advanced integration.
- **Trace:** system_design §17 (Spike A); context 14 (Gate 0 spikes A/B/C)
- **Inputs / prerequisites:** P5.06–P5.07; an authorised TIA environment (Gate 0 prerequisite — if unavailable, record the spike as blocked, not improvised).
- **Steps:**
  1. Record the spike's scope from §17: validate TIA Openness project import, PLC block identification, supported test-case handling, and PLCSIM Advanced integration.
  2. Define the spike's evidence: for each of the four items, pass/fail/partial with the exact versions used (TIA Portal version, PLCSIM Advanced version, Test Suite version) and the observed behaviour.
  3. Record the licensing and access facts observed (TIA Openness version/licensing constraints; PLCSIM Advanced licence; Test Suite licence).
  4. Score the spike against the §17 winner criteria (P5.20) and record the score; do not declare a winner in this subtask.
- **Deliverable / output:** Spike A report.
- **Acceptance criteria / exit check:**
  - [ ] The report covers all four §17 Spike A items with pass/fail/partial + versions.
  - [ ] The report records licensing/access facts.
  - [ ] The report scores the spike against the P5.20 criteria.
  - [ ] The report does not declare a winner.
- **Owner role:** Execution engineer
- **Dependencies:** P5.06, P5.07.
- **Verification method:** The report's version numbers match the environment actually used; each item has evidence attached (log, screenshot, or export).
- **Risks / failure modes:** The spike is run in an unauthorised environment and its results are cited as vendor validation. Mitigation: authorised-environment prerequisite + blocked record.

## P5.18 — Run Spike B: CODESYS (Test Manager automation)

- **Objective:** Run the §17 Spike B experiment: validate Test Manager automation, project handling, script execution, and trace/report extraction.
- **Trace:** system_design §17 (Spike B); context 14 (Gate 0 spikes A/B/C)
- **Inputs / prerequisites:** P5.08; a licensed CODESYS environment (Professional Developer Edition — if unavailable, record the spike as blocked).
- **Steps:**
  1. Record the spike's scope from §17: validate Test Manager automation, project handling, script execution, and trace/report extraction.
  2. Define the spike's evidence: for each of the four items, pass/fail/partial with the exact versions used (CODESYS version incl. SP, Test Manager version) and the observed behaviour — including the `--runtest`/`--noUI` CLI path and its Windows-desktop-session requirement.
  3. Record the licensing and access facts observed (Professional Developer Edition requirement).
  4. Score the spike against the §17 winner criteria (P5.20) and record the score; do not declare a winner in this subtask.
- **Deliverable / output:** Spike B report.
- **Acceptance criteria / exit check:**
  - [ ] The report covers all four §17 Spike B items with pass/fail/partial + versions.
  - [ ] The report records the `--runtest`/`--noUI` CLI evidence and the desktop-session requirement.
  - [ ] The report records licensing/access facts.
  - [ ] The report scores the spike against the P5.20 criteria and does not declare a winner.
- **Owner role:** Execution engineer
- **Dependencies:** P5.08.
- **Verification method:** The report's version numbers match the environment actually used; each item has evidence attached.
- **Risks / failure modes:** The spike is run without the Professional Developer Edition licence and the CLI path is reported as working. Mitigation: licence prerequisite + blocked record.

## P5.19 — Run Spike C: open reference environment (Beremiz)

- **Objective:** Run the §17 Spike C experiment: evaluate Beremiz (or another appropriately licensed open PLC runtime) for repeatable reference tests.
- **Trace:** system_design §17 (Spike C); context 14 (Gate 0 spikes A/B/C)
- **Inputs / prerequisites:** P5.04–P5.05; RESEARCH.md §2 (Beremiz v1.6.2 verified).
- **Steps:**
  1. Record the spike's scope from §17: evaluate Beremiz or another appropriately licensed open PLC runtime for repeatable reference tests.
  2. Define the spike's evidence: repeatability (same project, same version, same result across runs), trace collection, I/O control, deterministic initialisation, and the limits observed (which vendor semantics it does NOT reproduce).
  3. Record the licensing facts (open-source licence; redistribution feasibility) and contributor accessibility.
  4. Score the spike against the §17 winner criteria (P5.20) and record the score; do not declare a winner in this subtask. Record explicitly that a good Spike C score does not make Beremiz the industrial backend (P5.05).
- **Deliverable / output:** Spike C report.
- **Acceptance criteria / exit check:**
  - [ ] The report covers repeatability, trace, I/O control, deterministic initialisation, and observed limits.
  - [ ] The report records licensing and accessibility facts.
  - [ ] The report scores the spike against the P5.20 criteria and does not declare a winner.
  - [ ] The report states that a good score does not select Beremiz as the industrial backend.
- **Owner role:** Execution engineer
- **Dependencies:** P5.04, P5.05.
- **Verification method:** Repeatability is demonstrated by at least two identical runs with identical results recorded; limits are named, not omitted.
- **Risks / failure modes:** Beremiz's repeatability is read as industrial-backend selection. Mitigation: explicit non-selection statement.

## P5.20 — Freeze the spike comparison criteria (eight criteria)

- **Objective:** Freeze the eight §17 criteria by which the spikes are compared, so the backend decision is made on recorded evidence.
- **Trace:** system_design §17; context 14 (Gate 0 spikes A/B/C)
- **Inputs / prerequisites:** P5.17–P5.19 (criteria must exist before scoring is finalised; scoring in the spike reports references this subtask's criteria — if the spikes ran first, their scores must be re-recorded against these criteria).
- **Steps:**
  1. Record the eight §17 winner criteria verbatim: access to the target project's real source; actual controller semantics; automated test execution; I/O control; deterministic initialisation; trace collection; licensing and redistribution feasibility; accessibility for contributors. (Eight items are listed in §17's bullet list; record all of them.)
  2. Record the §17 rule: "We should not call any of these interchangeable."
  3. Record the §17 warning: "A free runtime is useful for development but is not automatically the correct commercial integration target."
  4. Define the scoring format: per criterion, per spike, a rating + evidence reference; no criterion may be scored without evidence.
- **Deliverable / output:** Spike comparison-criteria record.
- **Acceptance criteria / exit check:**
  - [ ] The record lists all eight §17 bullet items (real-source access; controller semantics; automated execution; I/O control; deterministic initialisation; trace collection; licensing/redistribution; contributor accessibility).
  - [ ] The record states the not-interchangeable rule.
  - [ ] The record states the free-runtime warning.
  - [ ] The record defines the evidence-backed scoring format.
- **Owner role:** Architect
- **Dependencies:** P5.17–P5.19.
- **Verification method:** Check against §17; every spike report's score references a criterion in this record with evidence.
- **Risks / failure modes:** The backend is chosen on one criterion (e.g. free) while failing others. Mitigation: all-criteria scoring with evidence.

## P5.21 — Record the first-backend decision (not frozen until the spikes are scored)

- **Objective:** Record the first-backend decision on the basis of the three spike reports, or record it OPEN with owner and evidence needed.
- **Trace:** system_design §17, §20; context 14 (OQ-23, biggest unresolved decision)
- **Inputs / prerequisites:** P5.17–P5.20.
- **Steps:**
  1. Record the §20 statement: "The biggest unresolved engineering decision is the first real PLC/toolchain target. I would not freeze Siemens, CODESYS, TwinCAT or Beremiz as the primary backend until we have a representative project and have measured their actual import, execution, trace and licensing capabilities."
  2. Decide on the spike evidence: either name the first backend (with the winning criteria and the evidence references), or record the decision OPEN with the owner and the missing evidence (e.g. no representative project yet, OQ-30; no authorised environment for a spike).
  3. Record that the decision is a Gate 0 decision (system_design §16 Gate 0) and that, if no actual PLC execution environment can be obtained by Gate 0, the work is labelled a design/simulation prototype, not a validated PLC regression-testing product (§16).
  4. State that a recommended default (e.g. Beremiz for development) must never be written up as the backend decision.
- **Deliverable / output:** First-backend decision record.
- **Acceptance criteria / exit check:**
  - [ ] The record states the §20 biggest-unresolved-decision statement.
  - [ ] The record either names the first backend with criteria + evidence, or records OPEN with owner + missing evidence.
  - [ ] The record states the Gate 0 / prototype-labelling rule.
  - [ ] The record states that a development default is not the decision.
- **Owner role:** Architect
- **Dependencies:** P5.17–P5.20.
- **Verification method:** The decision cites spike-report evidence (or names the missing evidence); no backend is named without evidence.
- **Risks / failure modes:** A backend is frozen on preference rather than measured capability. Mitigation: evidence-cited decision record.

## P5.22 — Determine the coverage source per backend

- **Objective:** Determine, per backend, whether and how program/function-block coverage is available, and record it as a capability fact.
- **Trace:** system_design §17 (Test coverage source), §10.1 (`coverage` capability); context 09 (OQ-24), 14 (OQ-24)
- **Inputs / prerequisites:** P5.02; P5.17–P5.19 spike reports.
- **Steps:**
  1. Record the §17 open decision: test coverage source — coverage availability and granularity vary by runtime; the `coverage` capability cannot be assumed present (context 09).
  2. For each backend (Beremiz, PLCSIM Advanced/Test Suite, CODESYS Test Manager, TwinCAT/TcUnit), record from the spike evidence (or as UNVERIFIED if the spike did not establish it): whether coverage is available, at what granularity (program, function block, statement), and how it is collected.
  3. Update the P5.02 capability declarations with the coverage facts; a backend whose coverage is UNVERIFIED declares `coverage` as unsupported until verified.
  4. Record the consequence: any metric or claim depending on coverage (e.g. coverage-guided selection, later phases) is blocked for backends without a verified coverage source.
- **Deliverable / output:** Per-backend coverage-source record.
- **Acceptance criteria / exit check:**
  - [ ] The record states the §17 open decision and the cannot-be-assumed rule.
  - [ ] Each backend has a coverage entry (available with granularity + method, or UNVERIFIED).
  - [ ] The P5.02 declarations are updated accordingly.
  - [ ] The record states the blocked-consequence for coverage-dependent claims.
- **Owner role:** Execution engineer
- **Dependencies:** P5.02, P5.17–P5.19.
- **Verification method:** Each coverage entry cites spike evidence or is marked UNVERIFIED; no backend declares `coverage` without evidence.
- **Risks / failure modes:** A coverage number is reported from a backend that does not measure coverage. Mitigation: evidence-backed declarations.

## P5.23 — Deliver the Gate 3 execution half (executable tests on a real supported runtime)

- **Objective:** Specify what the Gate 3 execution half must demonstrate: executable regression tests against a real supported program runtime, using the Phase 4 contracts and tests.
- **Trace:** system_design §16 Gate 3; context 14 (Gates 0–5)
- **Inputs / prerequisites:** P4.25, P4.27 (reference contract + scenario map); P5.01–P5.02; P5.21 (first-backend decision or recorded OPEN).
- **Steps:**
  1. Record the Gate 3 deliverable (§16): executable regression tests against a real supported program runtime (with the contract half from Phase 4).
  2. Define the demonstration: the §14.3 scenario suite (P4.27) executed through the selected backend (P5.21) against the reference contract (P4.25), with traces collected (P5.24) and results mapped per §8.5 (P5.31).
  3. State the gate condition: if no backend is selected (P5.21 OPEN) or no real runtime is available, Gate 3 is not met and the work is labelled a design/simulation prototype (§16), not a validated product.
  4. Require the demonstration to be reproducible: same project revision, same backend version, same test versions → same results (recorded per P5.11).
- **Deliverable / output:** Gate 3 execution-half demonstration specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification states the §16 Gate 3 deliverable.
  - [ ] The specification defines the demonstration (scenarios + backend + contract + traces + results).
  - [ ] The specification states the prototype-labelling rule when no runtime is available.
  - [ ] The specification requires reproducibility.
- **Owner role:** Execution engineer
- **Dependencies:** P4.25, P4.27, P5.01, P5.21.
- **Verification method:** The demonstration is run and its results are recorded with full runtime identity; a reviewer confirms the prototype label if the gate is unmet.
- **Risks / failure modes:** A prototype is presented as Gate 3 met. Mitigation: explicit gate condition.

## P5.24 — Specify execution-trace collection (schema §11.3)

- **Objective:** Specify the execution-trace format and collection, so every run produces ordered, timestamped evidence.
- **Trace:** system_design §11.3, §10.1 (`collect_runtime_trace`); context 10
- **Inputs / prerequisites:** P5.01; P4.16 (clock domains).
- **Steps:**
  1. Record the §11.3 trace-event fields: `sequence`, `clock_domain`, `cycle`, `timestamp_monotonic_ns`, `source`, `signal`, `old_value`, `new_value`, `event_type`.
  2. Record the §11.3 example event (sequence 127, clock_domain `plc_cycles`, cycle 42, timestamp 420000000 ns, source `main_plc`, signal `RobotLoadPermit`, false → true, `value_change`) as the worked example, labelled a proposed schema example.
  3. Require that traces are ordered (sequence numbers) and carry their clock domain per event; a trace without ordering or domain is incomplete evidence.
  4. Require that the trace is collected by the backend (not reconstructed afterwards) and stored in the evidence bundle (§11.2: `traces/execution-0001.ndjson`).
- **Deliverable / output:** Trace-collection specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification lists all nine §11.3 fields.
  - [ ] The specification reproduces the §11.3 example event.
  - [ ] The specification requires ordering + per-event clock domain.
  - [ ] The specification requires backend collection and NDJSON storage.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P4.16.
- **Verification method:** A sample trace is checked field-by-field against §11.3; an unordered trace is rejected as incomplete.
- **Risks / failure modes:** Events are reordered or untimestamped and a timing property is evaluated against fiction. Mitigation: ordering + domain requirements.

## P5.25 — Enforce trace timestamp/cycle provenance (no fabricated precision)

- **Objective:** Specify that timestamp and cycle values must come from the execution backend, and must never be fabricated by periodic sampling.
- **Trace:** system_design §11.3; context 10
- **Inputs / prerequisites:** P5.24; P4.17.
- **Steps:**
  1. Record the §11.3 rule verbatim in substance: the actual timestamp and cycle values must come from the execution backend; Workcell CI must not fabricate cycle precision by sampling an external interface periodically.
  2. Define the provenance rule: each trace event records its source (which backend, which clock) for its timestamp/cycle values.
  3. Define the consequence: a backend that cannot provide cycle values for a `plc_cycles` test yields UNSUPPORTED for timing properties on that test (P4.20), not an estimated cycle count.
  4. State that the §11.3 example values (cycle 42, 420000000 ns) are illustrative, not measured.
- **Deliverable / output:** Trace-provenance rule in the trace-collection specification.
- **Acceptance criteria / exit check:**
  - [ ] The rule states the §11.3 no-fabrication requirement.
  - [ ] The rule requires per-event clock-source provenance.
  - [ ] The rule states the UNSUPPORTED consequence for missing cycle evidence.
  - [ ] The rule flags the §11.3 example values as illustrative.
- **Owner role:** Execution engineer
- **Dependencies:** P5.24, P4.17.
- **Verification method:** A trace from a backend without cycle counting shows no cycle values (not estimates); timing properties on it yield UNSUPPORTED.
- **Risks / failure modes:** Sampled wall-clock times are presented as PLC cycle counts. Mitigation: provenance rule + UNSUPPORTED consequence.

## P5.26 — Specify the execution lifecycle (prepare / load / reset / start / stop / restore)

- **Objective:** Specify the per-test execution lifecycle from the adapter operations, including deterministic initialisation.
- **Trace:** system_design §10.1; context 09 (Adapter interface)
- **Inputs / prerequisites:** P5.01–P5.02; P4.15 (reset semantics).
- **Steps:**
  1. Define the lifecycle order: `prepare_environment()` → `load_project()` → `reset_controller()` → `start_controller()` → (stimulus + `execute_cycles()` + `read_process_state()` + `collect_runtime_trace()`) → `stop_controller()` → `restore_environment()`.
  2. Define deterministic initialisation: the state after `reset_controller()` must be the same for every run of the same test (same project revision, same backend version); any nondeterminism is recorded.
  3. Define failure handling per step: a failure in any step aborts the test with result ERROR (P5.31) and the step that failed is recorded.
  4. Tie to P4.15: the lifecycle must honour the test's declared reset behaviour; if the backend lacks the `reset` capability, the test is not executed (UNSUPPORTED, P5.03).
- **Deliverable / output:** Execution-lifecycle specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification defines the lifecycle order from the P5.01 operations.
  - [ ] The specification defines deterministic initialisation and its recording.
  - [ ] The specification defines per-step failure handling (ERROR + step recorded).
  - [ ] The specification ties reset to P4.15 and P5.03.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P4.15.
- **Verification method:** Two runs of the same test show identical post-reset state; a reset failure aborts with ERROR and the step named.
- **Risks / failure modes:** Tests leak state because reset is skipped or nondeterministic. Mitigation: lifecycle order + deterministic-initialisation rule.

## P5.27 — Specify deterministic initialisation per backend

- **Objective:** Specify, per backend, how deterministic initialisation is achieved and verified.
- **Trace:** system_design §17 (winner criteria: deterministic initialisation); context 14
- **Inputs / prerequisites:** P5.26; P5.17–P5.19 spike reports.
- **Steps:**
  1. Record the §17 criterion: deterministic initialisation is one of the backend-selection criteria.
  2. For each backend, record from spike evidence how initialisation is performed (reset operation, startup behaviour, retained-state handling) and how it is verified (e.g. two consecutive runs produce identical initial state).
  3. Define the verification: a backend passes deterministic initialisation only if the verification is recorded with evidence; otherwise it is recorded as UNVERIFIED for that criterion.
  4. State the consequence: a backend without verified deterministic initialisation cannot be used for tests whose expected behaviour depends on initial state (which is most tests) — such tests are INCONCLUSIVE on that backend, not PASS.
- **Deliverable / output:** Per-backend deterministic-initialisation record.
- **Acceptance criteria / exit check:**
  - [ ] The record states the §17 criterion.
  - [ ] Each backend has an initialisation method + verification evidence (or UNVERIFIED).
  - [ ] The record defines the verification standard.
  - [ ] The record states the INCONCLUSIVE consequence.
- **Owner role:** Execution engineer
- **Dependencies:** P5.26, P5.17–P5.19.
- **Verification method:** Each backend's entry cites spike evidence; a backend without it is marked UNVERIFIED.
- **Risks / failure modes:** A test passes because retained state from a previous run happened to match. Mitigation: verification + INCONCLUSIVE consequence.

## P5.28 — Record backend licensing and redistribution facts

- **Objective:** Record, per backend, the licensing and redistribution facts that affect whether it can be used and shipped.
- **Trace:** system_design §17 (winner criteria: licensing and redistribution feasibility); context 14
- **Inputs / prerequisites:** P5.17–P5.19 spike reports; RESEARCH.md §2.
- **Steps:**
  1. Record the §17 criterion: licensing and redistribution feasibility is one of the backend-selection criteria.
  2. For each backend, record: licence type, whether a licence is required for CI execution (e.g. CODESYS Test Manager needs the Professional Developer Edition; PLCSIM Advanced needs its licence/trial), whether the backend can be redistributed, and any trial limitations (e.g. PLCSIM Advanced 21-day trial).
  3. Record the Beremiz facts: open-source licence; redistribution feasible (subject to its licence terms).
  4. State that licensing facts are re-verified per version (licences change) and that no backend is used in CI without its licence requirement being met and recorded.
- **Deliverable / output:** Per-backend licensing record.
- **Acceptance criteria / exit check:**
  - [ ] The record states the §17 criterion.
  - [ ] Each backend has licence, CI-licence, redistribution, and trial entries.
  - [ ] The Beremiz open-source facts are recorded.
  - [ ] The record states the per-version re-verification and no-unlicensed-CI rules.
- **Owner role:** Execution engineer
- **Dependencies:** P5.17–P5.19.
- **Verification method:** Each entry cites a primary source (vendor page, licence text, or spike evidence).
- **Risks / failure modes:** CI runs a trial-licenced backend after the trial expires and silently fails. Mitigation: trial-limitation recording + licence gate.

## P5.29 — Pin backend versions and the re-verification rule

- **Objective:** Pin the backend versions this ledger verified, and define the re-verification rule for when versions move.
- **Trace:** system_design §11.1 (toolchain/runtime identity); RESEARCH.md §2
- **Inputs / prerequisites:** P5.04–P5.09; RESEARCH.md §2.
- **Steps:**
  1. Record the pinned versions as of 28 Nov 2026: Beremiz v1.6.2 (08 Nov 2026); CODESYS Test Manager 5.2.0.0 (11 Nov 2026, requires CODESYS V3.5 SP19 Patch 3+, `--noUI` SP22+); PLCSIM Advanced V8.0 (TIA V21-era; loads TIA projects V14–V21); TIA Portal Test Suite Advanced V21.
  2. Record the UNVERIFIED items: TcUnit latest version; PLCverif latest version; iec-checker latest version (RESEARCH.md) — no version is pinned for these.
  3. Define the re-verification rule: at implementation time, re-check every pinned version against its primary source; if a version moved, update RESEARCH.md and the affected backend specification and record the change — do not silently pin a different version.
  4. Require that every run records the backend versions actually used (P5.11), which may differ from the pinned versions — and that a difference is recorded, not hidden.
- **Deliverable / output:** Backend version pins + re-verification rule.
- **Acceptance criteria / exit check:**
  - [ ] The pins list the four verified versions with dates.
  - [ ] The UNVERIFIED items are listed with no version pinned.
  - [ ] The re-verification rule is defined.
  - [ ] The run-time version-recording requirement is stated.
- **Owner role:** Execution engineer
- **Dependencies:** P5.04–P5.09.
- **Verification method:** Check against RESEARCH.md; a version change after 28 Nov 2026 is handled by the rule, not by silent editing.
- **Risks / failure modes:** A backend is used at a new version whose behaviour differs, and old evidence is cited for it. Mitigation: re-verification + per-run recording.

## P5.30 — Specify the adapter process-isolation and interface protocol

- **Objective:** Specify how vendor-specific adapters are isolated from the Rust core and which protocol they speak.
- **Trace:** system_design §13.1; context 06
- **Inputs / prerequisites:** P5.01; P5.06–P5.09 (vendor adapters).
- **Steps:**
  1. Record the §13.1 design: keep vendor-specific integrations outside the Rust core; e.g. Siemens TIA Portal Openness has its own supported environment, API model, and version constraints and should be an adapter process, not a dependency that contaminates the core.
  2. Record the §13.1 protocol proposal: a simple local process protocol such as JSON-RPC over standard input/output for the first release; introduce a more elaborate RPC system only when a concrete requirement exists.
  3. Define the isolation rules: adapters run as separate processes with restricted permissions (§12.2: execute imported/external tools with restricted permissions); the core never loads vendor code in-process; the interface between adapters and the core is versioned (P5.01).
  4. Record the adapter-protocol versioning question as OPEN (OQ-17, context 14) until a versioning policy is recorded; a proposed protocol is not a frozen one.
- **Deliverable / output:** Adapter-isolation and protocol specification.
- **Acceptance criteria / exit check:**
  - [ ] The specification states the §13.1 outside-the-core rule with the TIA Openness example.
  - [ ] The specification states the JSON-RPC-over-stdio proposal and the elaboration condition.
  - [ ] The specification defines the process-isolation rules.
  - [ ] The specification records OQ-17 as OPEN.
- **Owner role:** Architect
- **Dependencies:** P5.01.
- **Verification method:** Check against §13.1; no Phase 5 deliverable places vendor code in the core.
- **Risks / failure modes:** A vendor SDK is linked into the core and contaminates it with version/licence constraints. Mitigation: process-isolation rule.

## P5.31 — Map backend failures to the §8.5 result values

- **Objective:** Specify how backend and infrastructure failures map to `ERROR`, `CANCELLED`, `UNSUPPORTED`, and `INCONCLUSIVE`, so a failed run is never reported as a pass.
- **Trace:** system_design §8.5; context 07 (§8.5); P3.23–P3.24
- **Inputs / prerequisites:** P5.01–P5.03, P5.26; P3.23.
- **Steps:**
  1. Map the failure classes: test infrastructure or execution failed → `ERROR`; run cancelled → `CANCELLED`; required capability absent → `UNSUPPORTED` (P5.03); required evidence/semantic information insufficient → `INCONCLUSIVE` (P4.20, P5.25, P5.27); at least one executed assertion failed → `FAIL`; declared full suite passed → `PASS` (P3.23).
  2. Require that every `ERROR` record names the failing step (P5.26) and the backend id/version.
  3. Require that a run aborted by an infrastructure failure reports the tests not executed as not executed (omitted count in the scope record), never as passed.
  4. Tie to P3.24: the CI interface surfaces the result with its scope; a partial-scope pass is never an unqualified PASS.
- **Deliverable / output:** Backend-failure result mapping.
- **Acceptance criteria / exit check:**
  - [ ] The mapping covers all six §8.5 values with backend-failure examples.
  - [ ] The mapping requires the failing step + backend id/version on ERROR.
  - [ ] The mapping requires not-executed tests to be counted as omitted, never passed.
  - [ ] The mapping ties to P3.24.
- **Owner role:** Execution engineer
- **Dependencies:** P5.01, P3.23.
- **Verification method:** For each failure class, a sample run shows the correct result value and scope; an aborted run's omitted tests are counted, not passed.
- **Risks / failure modes:** An infrastructure failure aborts half the suite and the run is reported PASS on the executed half. Mitigation: omitted-count rule + P3.24.

## P5.32 — Handover to the next phase (evidence and CI)

- **Objective:** Hand over Phase 5 outputs to the next phase (evidence and CI, coordinator-owned) with a complete, checkable pack, and record what it must not assume.
- **Trace:** system_design §10, §11, §16 Gate 4; context 09, 10
- **Inputs / prerequisites:** P5.01–P5.31.
- **Steps:**
  1. List every Phase 5 deliverable with its location and status: adapter interface + capabilities (P5.01–P5.03), backend specifications (P5.04–P5.09), no-interpreter rule (P5.10), runtime identity (P5.11), test doubles + boundary (P5.12–P5.14), HIL boundary + prerequisites (P5.15–P5.16), spike reports + criteria + decision (P5.17–P5.21), coverage source (P5.22), Gate 3 demonstration (P5.23), trace collection + provenance (P5.24–P5.25), lifecycle + initialisation (P5.26–P5.27), licensing + versions (P5.28–P5.29), adapter isolation (P5.30), failure mapping (P5.31).
  2. State the next-phase entry condition: the next phase may start when the Phase 5 exit gate (CHECKLIST.md) is met; it consumes the backend capability declarations (P5.02), the trace schema (P5.24–P5.25), and the result mapping (P5.31).
  3. Record the open questions the next phase inherits: OQ-23 (first backend — P5.21 decides or leaves OPEN with owner), OQ-24 (coverage source — P5.22), OQ-25 (hash algorithm for §11 hashes — later phases), OQ-26 (evidence-manifest JSON schema — later phases), OQ-27 (HIL/"qualified" procedure — P5.15–P5.16), OQ-17 (adapter-protocol versioning — P5.30).
  4. Record what the next phase must NOT assume: no backend is selected until P5.21 decides it; no HIL evidence exists; Beremiz results prove no vendor equivalence; the §14.3 ten scenarios are sufficient only to exercise the initial workflow, not to claim broad industrial correctness (§14.3).
- **Deliverable / output:** Handover pack index for the next phase.
- **Acceptance criteria / exit check:**
  - [ ] The pack lists every P5.01–P5.31 deliverable with location + status.
  - [ ] The pack states the next-phase entry condition and the consumed outputs.
  - [ ] The pack lists the inherited open questions with owning phases.
  - [ ] The pack states what the next phase must not assume.
- **Owner role:** Architect
- **Dependencies:** P5.01–P5.31.
- **Verification method:** Checklist walk: every P5 deliverable appears in the pack; every inherited OQ names an owner.
- **Risks / failure modes:** The next phase builds evidence tooling assuming a selected backend that was never decided. Mitigation: the must-not-assume list.
