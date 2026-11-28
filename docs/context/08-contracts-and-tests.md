# 08 — Contracts and tests

## Purpose

Record the robot–PLC interface contract model, signal semantics, test-scenario
format, deterministic time handling, and the temporal-property operators — with
explicit labelling of what is an illustrative sketch versus a frozen schema.

## Traces to

- system_design §5.5 (temporal operators), §9 (§9.1 contract, §9.2 signal
  semantics, §9.3 test scenario, §9.4 time handling), §6.2 (`contract-engine`,
  `test-catalog` must-nots).
- main.md §6C (test specification), §8 (research questions 4–5).

## Why contracts exist (system_design §9)

The PLC program can be tested in isolation, but the robot and PLC must agree on
the meaning of their shared signals. `RobotReady = TRUE` does not tell us:
whether the signal is level- or edge-triggered; whether it means initialised or
merely not moving; whether it is latched; whether it can become stale; which
component owns it; when it must be cleared; whether an acknowledgement is required.
**Workcell CI must not infer these details from variable names. They must be
specified.** (ADR-006, file 14.)

## Interface contract — ILLUSTRATIVE DESIGN SKETCH, NOT A FINALISED SCHEMA

system_design §9.1 proposes a versioned contract model with four parts — signal
declaration (identity, data type, direction, owner, polarity, semantics), state
model (allowed states/transitions), timing requirements (deadlines, timeouts,
stability intervals, clock interpretation), behavioural properties (conditions
that must hold throughout execution) — and gives this example (abridged; full
text in §9.1):

```yaml
schema: workcell-ci.io/v1
contract:
  id: cnc.load-handshake
  version: 1
signals:
  robot:
    load_request:   { type: bool, owner: robot_controller, direction: to_plc, polarity: active_high, semantics: level, reset_condition: robot_load_complete }
    grip_confirmed: { type: bool, owner: robot_controller, direction: to_plc, polarity: active_high, semantics: level }
  machine:
    ready: { type: bool, owner: cnc_controller, direction: to_plc, polarity: active_high, semantics: level }
  plc:
    load_permit: { type: bool, owner: plc_controller, direction: to_robot, polarity: active_high, semantics: level }
states: [idle, request_pending, loading, loaded, fault]
properties:
  - id: permit_requires_machine_ready
    type: invariant
    expression: load_permit implies machine.ready
  - id: request_has_bounded_response
    type: bounded_response
    trigger: robot.load_request
    response: plc.load_permit
    deadline: { value: 10, unit: plc_cycles }
```

**Status flags (system_design §9.1, stated in the design itself):**

- "This is an illustrative design sketch, not a finalized schema."
- **The 10-cycle deadline is explicitly unselectable without a process
  specification** (and execution profile). Do not treat 10 cycles as a real requirement.
- **Schema IDs `workcell-ci.io/v1` and `workcell-ci.test/v1` are invented; no
  registry or versioning policy exists.** Record as illustrative, not frozen.
- The sketch "does not express every real industrial handshake. For example, if
  a protocol requires request acknowledgement, request retention until
  acknowledgement, and a separate completion acknowledgement, those transitions
  must be modeled explicitly."

**State-model inconsistency — see file 12.** §9.1 lists 5 states
(`idle, request_pending, loading, loaded, fault`); §5.2 lists 6; §14.2 lists
10 rows. NO CANONICAL STATE MACHINE. Do not build from any one list.

## Signal semantics (system_design §9.2)

| Semantics | Meaning |
| --- | --- |
| Level | Remains asserted while a condition holds |
| Rising edge | A low-to-high transition triggers an event |
| Falling edge | A high-to-low transition triggers an event |
| Latched | Remains set until an explicit reset |
| Pulse | Asserted for a bounded duration |
| State value | Represents the current state in an enumerated protocol |

Also define: active-high/active-low polarity; default and invalid states; signal
ownership; freshness and sequence information where available; whether an
acknowledgment is required; how signals are cleared/reset; what happens after a
communication interruption.

**ABB handshake — VERIFIED, ABB-specific, do not generalise.**
ABB's term is **"High active handshake"** (not "positive, active handshake").
Source: ABB, *Application manual — RAPID development guidelines for handling
applications*, 3HAC046417-001, RobotWare 5.15, 2013, p. 15:
> "a 'High active handshake' must always be used… A non-existent OK signal is not
> to be evaluated automatically as an OK indication, since on account of wire
> breakage or defective sensors…"
Also ABB (same manual, 2013 handling-application rules): **only the edge of the
PLC signal is evaluated; pulse signals are not permissible to the robot.**
Both are ABB-specific engineering recommendations, not a universal protocol
specification. The contract format should allow engineers to document such
behaviour, not impose a universal handshake (system_design §9.2). The design's
own phrasing ("a positive, active handshake") is a paraphrase; use ABB's term
when citing ABB.

## Test scenario format — ILLUSTRATIVE (system_design §9.3)

Tests are version-controlled, human-readable YAML with a versioned JSON Schema
for structural validation. A scenario has five parts: (1) initial conditions;
(2) input stimulation; (3) execution control; (4) expected behaviour;
(5) cleanup and reset. Example (abridged; full text in §9.3):

```yaml
schema: workcell-ci.test/v1
test:
  id: cnc.load.normal
  title: Normal CNC loading sequence
target: { controller: main_plc, contract: cnc.load-handshake }
preconditions:
  - machine.ready == true
  - machine.door_open == true
  - robot.fault == false
stimulus:
  - { at_cycle: 0, set: { robot.load_request: true } }
  - { at_cycle: 2, set: { robot.grip_confirmed: true } }
expect:
  - { type: bounded_response, trigger: robot.load_request, response: plc.load_permit, max_cycles: 10 }
  - { type: invariant, expression: "plc.load_permit implies machine.ready" }
  - { type: forbidden, event: plc.start_machining, until: robot.load_complete }
reset: { restore_initial_state: true }
```

**FLAG — §9.3 uses undeclared signals.** §9.1 declares `robot.load_request`,
`robot.grip_confirmed`, `machine.ready`, `plc.load_permit`. §9.3 additionally uses
`machine.door_open`, `robot.fault`, `plc.start_machining`, `robot.load_complete` —
**none of them declared in §9.1.** Record the inconsistency; do not treat §9.3's
signal set as the contract's signal set.

**FLAG — door precondition unexplained.** §9.3 requires `machine.door_open == true`
as a precondition, while §14.3 says "Door not confirmed open → Loading is not
permitted". The relationship between "door open" as a *precondition* and as an
*admission condition* is unexplained; do not treat it as a real interlock.
See file 12.

"The names and conditions are illustrative. The test specification must be
checked against the actual controller's signal mapping and process requirements
before execution." (§9.3)

## Temporal operators (system_design §5.5)

| Operator | Meaning |
| --- | --- |
| `always` | Condition must hold throughout the trace |
| `eventually_within` | An event must occur before a defined deadline |
| `never_until` | An event is forbidden until another condition occurs |
| `sequence` | Events must occur in a specified order |
| `stable_for` | A condition must remain true for a specified interval |
| `rising_edge` | A signal must exhibit a valid low-to-high transition |

**These six operators are the design's own invention, NOT Lamport's** (file 02).
Each property must specify its clock semantics; if a backend cannot provide the
required timing evidence, the result must be `UNSUPPORTED` or `INCONCLUSIVE`,
not a pass.

## Deterministic time handling (system_design §9.4)

A PLC may run a cyclic task, an event-triggered task, an interrupt task, and other
scheduled work. A test runner cannot safely interpret every deadline in wall-clock
milliseconds when the actual requirement depends on PLC cycles.

**Clock domains (ADR-007, file 14):**

| Domain | Meaning |
| --- | --- |
| `plc_cycles` | Number of executions of a specified PLC task |
| `monotonic_time` | Measured elapsed time from a defined runtime clock |
| `simulation_time` | Time in a virtual plant / simulation environment — add later |

A test must name its clock domain and the corresponding runtime profile. A
ten-cycle deadline on a 10 ms task is **not** automatically equivalent to a 100 ms
wall-clock deadline (scheduling, execution overhead, missed cycles, other tasks,
runtime behaviour matter). **"We will never silently convert cycle-based
requirements to milliseconds."** (§9.4) The CODESYS/Siemens task-type sentences
in §9.4 are UNVERIFIED from a primary source — see file 03.

## Open questions

- **OQ-20 — Contract schema.** Freeze a real schema (with registry/versioning
  policy) to replace the illustrative `workcell-ci.io/v1` sketch; resolve the
  §9.1/§9.3 signal-set inconsistency and the door-precondition question first.
- **OQ-21 — Canonical state machine.** See file 12. **Canonical ID for the
  state-machine question** (file 12's former OQ-29 merged into OQ-21 in v2 — see
  file 14 register); no canonical machine exists yet.
- **OQ-22 — Deadline selection.** The 10-cycle value needs a process specification
  and execution profile before any deadline can be selected.

## What must NOT be claimed

- That `workcell-ci.io/v1` / `workcell-ci.test/v1` are frozen schemas or registered identifiers.
- That the 10-cycle deadline is a real requirement.
- That §9.3's signals are all declared in §9.1, or that the door precondition is
  a verified interlock.
- That the six temporal operators come from Lamport, or that ABB's "High active
  handshake" is a universal protocol (it is ABB-specific; use ABB's term).
- That cycle-based deadlines can be silently converted to milliseconds.
- That expected behaviour can be derived automatically from the code under test
  (`test-catalog` must-not, §6.2).
