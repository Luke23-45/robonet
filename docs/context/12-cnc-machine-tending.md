# 12 — CNC machine tending

## Purpose

Record the first test environment — PLC-controlled CNC machine tending — as the
reference scenario that drives the whole architecture, including the reference
cell, the protocol, the scenario suite, and the mutation tests — and record the
three inconsistent state models and the undeclared-signal / door-precondition
problems exactly as found, without picking a winner.

## Traces to

- system_design §14 (§14.1 cell, §14.2 protocol, §14.3 scenarios, §14.4 mutations),
  §5.2 (state example), §9.1/§9.3 (contract/test signals), §10.4 (test doubles).
- main.md §§3, 6 (CNC example and v0.1 scope), §11 (CNC as recommended scenario).

## Why CNC machine tending (system_design §14; main.md §11)

Retained because it naturally involves multiple discrete control components
(PLC, robot controller, CNC machine, gripper). The first simulation is a
**logical process and I/O model, not a physical robot simulator** (§14).
main.md §11 recommends it as the initial manufacturing scenario, "provided a
representative project or integrator supports it" — which is itself an open
Gate 0 dependency (file 14).

## Reference cell (system_design §14.1)

| Component | Role in the reference cell |
| --- | --- |
| PLC | Machine sequence and handshake controller |
| Robot controller | Pick, load, unload, and completion states |
| CNC machine | Ready, door, and machining states |
| Gripper | Grip request and confirmation |

**FLAG — the §14.1 reference image is NOT a reference workcell.**
The design links a SYNERGI Premier automated manufacturing cell image at a Fanuc
Open House via `images.openai.com/static-rsc-4/…` (a ChatGPT proxy URL, likely
ephemeral) plus a `machinery-market.co.uk` article (with a UTM parameter, stripped
here: https://www.machinery-market.co.uk/news/35903/SYNERGI-Premier-automated-manufacturing-cell-at-Fanuc-Open-House).
It is a marketing photo of a cell at a trade-show open house: **no PLC model, no
robot model, no CNC model, no I/O list, no protocol** is given. Record it as
**illustrative marketing material only, UNVERIFIED**; do NOT carry it as a
reference workcell, and do not cite the image URL as evidence for any technical claim.

## Three inconsistent CNC state models — NO CANONICAL STATE MACHINE

This is the most consequential internal inconsistency in the design for this
file. All three models are recorded verbatim; names do not line up; no canonical
machine is stated anywhere. **Do not pick one silently.**

### Model A — system_design §5.2 (6 states, ILLUSTRATIVE example)

```text
IDLE → REQUESTED → LOADING → LOADED → PROCESSING → UNLOADING → IDLE
```

"The actual state machine must come from the integrator's process specification.
This diagram is an example, not a universal CNC protocol."

### Model B — system_design §9.1 contract states (5 states, ILLUSTRATIVE sketch)

```text
idle, request_pending, loading, loaded, fault
```

Declared in the `cnc.load-handshake` contract sketch. No `processing`,
`unloading`, or `permitted` state; `fault` present; `request_pending` instead of
`requested`.

### Model C — system_design §14.2 protocol table (10 rows, ILLUSTRATIVE sequence)

| State | Required condition | Expected action |
| --- | --- | --- |
| `IDLE` | No active operation | Wait for request |
| `REQUESTED` | Valid loading request | Evaluate machine readiness |
| `PERMITTED` | Machine ready, required conditions satisfied | Grant loading permission |
| `LOADING` | Robot performs loading | Monitor completion |
| `LOADED` | Load confirmation received | Permit machine cycle |
| `PROCESSING` | Machine cycle active | Reject conflicting operations |
| `COMPLETE` | Machine signals completion | Request unloading |
| `UNLOADING` | Robot performs unloading | Verify completion |
| `IDLE` | Cycle complete | Reset process state |
| `FAULT` | Defined failure condition | Apply specified fault-handling transition |

§14.2 states: "The real project may use different states or handshakes. This
reference system is an example for testing our implementation, not a prescription
for factories." Note `IDLE` appears twice (start and end) and `PERMITTED` /
`COMPLETE` appear in neither Model A nor Model B.

**Reconciliation required before any state-machine code:** a single canonical
machine must be decided from the integrator's process specification (per §5.2's
own rule), with explicit mapping from each of the three models. Until then, all
three lists are illustrative and mutually inconsistent.

## Initial scenario suite (system_design §14.3 — ILLUSTRATIVE, 10 scenarios)

| Group | Scenario | Expected verification |
| --- | --- | --- |
| Normal | Complete machine-tending cycle | All required state transitions occur |
| Admission | Machine not ready | Loading is not permitted |
| Admission | Door not confirmed open | Loading is not permitted |
| Handshake | Missing acknowledgement | Defined timeout response |
| Handshake | Duplicate request | No unintended second cycle |
| Handshake | Stale completion signal | Previous completion is not reused |
| Device failure | Gripper confirmation absent | Sequence does not falsely complete loading |
| Device failure | Robot fault | Correct fault response |
| Communication | Delayed response | Timing contract is respected |
| Recovery | Explicit reset after failure | Valid recovery sequence |

"Ten scenarios are sufficient to exercise the initial workflow, but they are not
sufficient to claim broad industrial correctness. We should add variations as the
engineering model becomes more complete." (§14.3)

**FLAG — door precondition unexplained (cross-reference file 08).**
§14.3 says "Door not confirmed open → Loading is not permitted", while §9.3 uses
`machine.door_open == true` as a *precondition* for the normal-load test. Whether
"door open" is an admission condition, a precondition, or both — and what "not
confirmed open" means as a signal (absent? false? unknown?) — is unexplained.
Do not treat it as a real interlock.

**FLAG — undeclared signals (cross-reference file 08).** §9.3's test uses
`machine.door_open`, `robot.fault`, `plc.start_machining`, `robot.load_complete`;
§9.1 declares only `robot.load_request`, `robot.grip_confirmed`, `machine.ready`,
`plc.load_permit`. The scenario suite's "door", "fault", and "stale completion"
cases depend on signals the contract does not declare.

## Mutation tests (system_design §14.4)

Deliberately modify the reference PLC program — e.g. remove a machine-ready
condition; reverse a comparison; modify a timeout; invert a permission output;
remove a fault transition; accept a duplicate request; change a retained
function-block state — then evaluate whether the original regression suite
detects the injected defect. "This lets us test Workcell CI itself, rather than
merely demonstrate that it can execute YAML test scripts." (§14.4) Mutation
operators must reflect the supported PLC language and runtime semantics (file 02,
§5.6); metrics are in file 13.

## Open questions

- **OQ-21 — Canonical state machine.** Decide one canonical machine from the
  integrator's process specification; map Models A/B/C to it; record the decision.
  (Formerly OQ-29 in v1; merged into OQ-21 in v2 — see file 14 register.)
- **OQ-29 — Door signal.** Define `door_open` (declaration, owner, semantics,
  admission vs precondition) before the admission scenario can be executed.
- **OQ-30 — Representative project.** Gate 0 requires an authorised representative
  PLC project for CNC tending; none is identified in the foundations.

## What must NOT be claimed

- That any one of the three state models is the canonical CNC protocol.
- That the SYNERGI/Fanuc Open House photo is a reference workcell (marketing
  material only, UNVERIFIED; no PLC/robot/CNC model, I/O list, or protocol).
- That the 10 scenarios claim broad industrial correctness.
- That the door condition is a verified interlock, or that §9.3's signals are
  declared in §9.1.
- That a logical process/I/O model is a physical robot simulation.
