# 09 — Execution backends

## Purpose

Record how tests are executed: the backend adapter interface, the three backend
categories, the no-interpreter rule, and the discrete-event test-double boundary.
Execution is where Workcell CI's trustworthiness is ultimately determined
(system_design §10).

## Traces to

- system_design §10 (§10.1 adapter interface, §10.2 categories, §10.3 no
  interpreter, §10.4 robot/machine simulation boundary), §6.3 (runtime model),
  §17 (spikes A/B/C).
- main.md §7 (Beremiz, Siemens Openness).

## Adapter interface (system_design §10.1)

Each backend must implement a strict adapter interface. Conceptually:

```text
ExecutionBackend
  identify_runtime()
  identify_project()
  prepare_environment()
  load_project()
  reset_controller()
  start_controller()
  apply_input_stimulus()
  execute_cycles()
  read_process_state()
  collect_runtime_trace()
  stop_controller()
  restore_environment()
```

Not every runtime exposes every operation. **Each backend must declare its
capabilities**, and a test plan requiring capabilities the backend does not have
must be rejected:

| Capability | Description |
| --- | --- |
| `project_import` | Can import or identify the engineering project |
| `cycle_control` | Can step or control execution cycles |
| `io_read_write` | Can stimulate inputs and observe outputs |
| `trace_collection` | Can collect ordered execution evidence |
| `virtual_controller` | Executes the actual PLC program in a supported virtual runtime |
| `system_test` | Supports tests through an external interface |
| `coverage` | Provides usable program or function-block coverage |
| `reset` | Can return to a known initial state |

## Three backend categories (system_design §10.2)

| Category | Candidates | Status / rule |
| --- | --- | --- |
| **A. Reference software runtime** | Beremiz | For building/reproducing the test-orchestration architecture in an open environment. Results must be labelled as results *for that runtime*. **Cannot be used as proof of Siemens, Beckhoff, or CODESYS runtime equivalence.** Beremiz v1.6.2 released 08 Nov 2026 (v1.6.1 31 Oct) — VERIFIED, file 04. |
| **B. Vendor virtual controllers** | Siemens PLCSIM Advanced; CODESYS runtime + Test Manager; Beckhoff TwinCAT with supported test tooling | The primary industrial execution path. Use the target manufacturer's test/simulation interfaces whenever they offer access to the real control program. PLCSIM Advanced V8.0, TIA Portal V21-era release; S7-1500 / ET 200SP / ET 200pro / Drive Controller / Software-Open Controllers and the newly added S7-1200 G2 (new in V8.0); loads TIA projects V14–V21 — VERIFIED (Siemens ID 109990051; see file 04). Pairing: V8.0→V21 corroborated by Siemens ID 109997336; earlier pairing legs (V2.0→V15 … V7.0→V20) UNVERIFIED from a primary Siemens source — see file 04. CODESYS Test Manager requires V3.5 SP19 Patch 3+ and Test Manager 5.2.0.0+; `--noUI` requires SP22+ — VERIFIED. |
| **C. Hardware-in-the-loop** | Real hardware, isolated test environment | Later, **separately qualified** integration. Evidence involving real hardware only with human controls, access restrictions, and physical safeguards. See file 11 — HIL is not a default. |

Siemens documents PLCSIM Advanced as a virtual controller environment and TIA
Portal system tests using OPC UA; CODESYS documents command-line execution of its
Test Manager scripts (system_design §10.2). These are existing capabilities to
integrate, not replicate.

## Do not create a PLC interpreter (system_design §10.3 — ADR-002)

**Architecture rejection, FROZEN as proposed:** do not create our own interpreter
for IEC 61131-3 merely to support testing. An interpreter approximating
vendor-specific timers, task ordering, retained state, interrupts, and data types
would introduce an additional semantic implementation requiring its own validation.

Instead: parse supported source representations for analysis; use existing
compilers/runtimes for actual execution; use model-based test doubles for external
equipment; record the runtime identity and semantic profile; treat unsupported
constructs conservatively. "For nontrivial industrial projects, executing the
original program in the actual supported runtime is far more valuable than
executing a simplified translation."

This is the direct consequence of the Dantas et al. finding (file 05): front-ends
accept different serialisations and timer semantics vary, so a universal
intermediate language cannot be assumed semantics-preserving.

## Robot and machine simulation boundary (system_design §10.4)

The first release must **not** implement robot kinematics or physics. The test
environment needs only a discrete-event model of the external devices to exercise
PLC interfaces:

```text
Robot test double:
  initialized, ready, load_request, load_complete, fault, reset

CNC test double:
  ready, door_open, cycle_running, cycle_complete, fault
```

These are logical interface states. Robot movement simulation, collision
calculation, trajectory planning, and dynamic physical models belong to an
established robotics simulator or OEM tool. That keeps the project focused on
the software-integration problem.

**Note:** the test-double state lists above are logical interface states from
§10.4; they are not the same as the §5.2 / §9.1 / §14.2 state models, and the
three-way inconsistency recorded in file 12 applies to the protocol models, not
to these double enumerations. Do not merge the lists without a decision.

## Open questions

- **OQ-23 — First backend.** Undecided; spikes A (Siemens), B (CODESYS),
  C (open reference, e.g. Beremiz) in file 14. Winner is the environment with
  the best combination of real-source access, actual controller semantics,
  automated execution, I/O control, deterministic initialisation, trace
  collection, licensing/redistribution feasibility, and contributor accessibility.
- **OQ-24 — Coverage source.** Coverage availability/granularity varies by
  runtime; the `coverage` capability cannot be assumed present (system_design §17).

## What must NOT be claimed

- That a Beremiz result proves Siemens/CODESYS/Beckhoff equivalence.
- That Workcell CI implements (or will implement) its own PLC interpreter.
- That a test double's logical states are a robot kinematics/physics simulation.
- That HIL evidence is available by default, or that communication with physical
  equipment implies it is safe to operate (file 11).
- That every backend exposes every adapter operation.
