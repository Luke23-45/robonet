# CONTEXT — Phase 4: Contracts and Test Specification

## Background

The PLC program can be tested in isolation, but the robot and PLC must agree on the meaning of their shared signals (system_design §9). `RobotReady = TRUE` does not tell us whether the signal is level- or edge-triggered, whether it means initialised or merely not moving, whether it is latched, whether it can become stale, which component owns it, when it must be cleared, or whether an acknowledgement is required. Workcell CI must not infer these details from variable names. They must be specified.

Phase 4 is the contract and test-specification half of system_design §16 Gate 3 (Test contracts and execution, weeks 7–8): versioned contracts, machine-readable tests, and the CNC machine-tending reference scenario. The execution half is Phase 5. Together they deliver executable regression tests against a real supported program runtime.

## Key design sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §5.2 | DES; the illustrative CNC state example (not a protocol) |
| system_design §5.4 | Timed automata; two forms of time |
| system_design §5.5 | Temporal logic; the six operators are the design's invention, not Lamport's |
| system_design §6.2 | `contract-engine` and `test-catalog` boundaries and must-nots |
| system_design §8.1 (input 9) | Contracts and test scenarios are a change-analysis input class |
| system_design §8.5 | Result vs scope; the never-unqualified-PASS rule |
| system_design §9.1 | Interface contract — ILLUSTRATIVE sketch, not a finalised schema |
| system_design §9.2 | Signal semantics; the ABB handshake paraphrase flag |
| system_design §9.3 | Test scenario format — ILLUSTRATIVE; the undeclared-signal flag |
| system_design §9.4 | Deterministic time handling; two clock domains; never silently convert cycles to ms |
| system_design §11.1 | Evidence manifest fields (contract hash, test-suite hash, clock profile) |
| system_design §14.2 | Reference workcell protocol — illustrative 10-row sequence |
| system_design §14.3 | Initial scenario suite (10 scenarios) + the sufficiency caveat |
| system_design §16 Gate 3 | This phase's gate (contract half) |
| system_design §18 ADR-006/007/008/010 | Proposed ADRs this phase consumes |
| main.md §6C | Test specification (v0.1 scope) |
| main.md §8 (Q4) | Research question 4: can interface contracts identify integration regressions unit tests miss? |
| context 08 | Contracts and tests (all flags: sketch status, 10-cycle deadline, signal-set inconsistency, door question, ABB term, operator attribution) |
| context 02 | Foundations (DES, timed automata, temporal logic attribution) |
| context 12 | CNC machine tending (the three state models; the scenario suite) |
| context 07 | Data model and selection (result/scope; change-set class 9) |

## Terminology

- **Contract:** a versioned specification of an interface's expected behaviour — signal declaration, state model, timing requirements, behavioural properties (§9.1).
- **Signal semantics:** level, rising edge, falling edge, latched, pulse, state value (§9.2).
- **Test scenario:** a version-controlled, human-readable YAML file with a versioned JSON Schema — five parts: initial conditions, input stimulation, execution control, expected behaviour, cleanup/reset (§9.3).
- **Clock domain:** `plc_cycles` (executions of a named PLC task) or `monotonic_time` (a defined runtime clock); `simulation_time` is a later addition (§9.4).
- **Temporal operator:** one of the design's six (`always`, `eventually_within`, `never_until`, `sequence`, `stable_for`, `rising_edge`) — NOT Lamport's (§5.5).
- **Property monitor:** the limited engine evaluating properties against recorded traces — not a general theorem prover (§5.5).
- **"High active handshake":** ABB's term (ABB manual 3HAC046417-001, RobotWare 5.15, 2013, p. 15); ABB-specific, not universal (§9.2).

## Constraints

- Contracts must be specified, never inferred from variable names.
- The §9.1 and §9.3 sketches are illustrative; schema IDs `workcell-ci.io/v1` / `workcell-ci.test/v1` are invented, with no registry.
- The 10-cycle deadline is illustrative and unselectable without a process specification and execution profile.
- §9.3 uses four signals never declared in §9.1 (`machine.door_open`, `robot.fault`, `plc.start_machining`, `robot.load_complete`).
- The door precondition (§9.3) vs admission condition (§14.3) relationship is unexplained; do not treat door-open as a verified interlock.
- Three state models disagree (§5.2: 6 states; §9.1: 5 states; §14.2: 10 rows) — NO CANONICAL STATE MACHINE.
- Never silently convert cycle-based requirements to milliseconds.
- Expected behaviour must never be derived automatically from the code under test.
- Results are exactly the six §8.5 values, each with a scope record; a partial run must never become an unqualified PASS.
- No safety/certification claims; no "CellGuard" name; no universal vendor-neutrality claim.

## Prior-phase outputs consumed

- Phase 3: contract/test edge rules (P3.10), contract/test mapping rules (P3.18–P3.19), result/scope contract (P3.23–P3.24), metrics definitions (P3.25–P3.27 — for evaluation reporting, not redefined here).
- Ingestion phase: controller profiles and I/O mappings (for the P4.12/P4.29 pre-execution checks).

## Open questions

- **OQ-20** — Freeze a real contract schema; resolve the §9.1/§9.3 signal inconsistency. (context 08, 14; P4.01, P4.09)
- **OQ-21** — Canonical CNC state machine. (context 08, 12, 14; P4.03)
- **OQ-22** — Deadline selection needs a process specification + execution profile. (context 08, 14; P4.04)
- **OQ-29** — Door signal definition (admission vs precondition). (context 12, 14; P4.10)
- **OQ-26** — Evidence-manifest JSON schema not defined (later phases; P4.30 records the boundary).
- **OQ-23 / OQ-24** — First backend, coverage source. Owned by Phase 5.
