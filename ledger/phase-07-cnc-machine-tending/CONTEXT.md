# CONTEXT — Phase 7: CNC Machine Tending (Level 1 + Narrow Level 2)

## Background

CNC machine tending is the first test environment because it naturally involves
multiple discrete control components — PLC, robot controller, CNC machine,
gripper (system_design §14). The first simulation is a logical process and I/O
model, not a physical robot simulator. The phase establishes Level 1 (PLC program
testing) and a narrow form of Level 2 (cell-interface testing) from system_design
§2; Level 3 (integrated system validation) is expanded through existing simulation
integrations in Phase 8. The phase's most consequential fact is an inconsistency,
not a design: the foundations contain three mutually inconsistent CNC state
models and no canonical machine (context 12). Nothing in this phase may pick a
winner silently.

## Key foundation sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §14.1–§14.4 | Cell, protocol, ten scenarios, mutations |
| system_design §2 | Test levels 1/2/3 and the first-release scope (L1 + narrow L2) |
| system_design §5.2 | Model A state example (6 states, ILLUSTRATIVE) |
| system_design §9.1–§9.4 | Contract sketch, signal semantics, test format, clock domains |
| system_design §10.4 | Robot/machine test doubles (logical states only) |
| system_design §10.1–§10.3 | Backend interface, categories, no-interpreter rule |
| system_design §5.5–§5.6 | Temporal operators; mutation testing |
| system_design §16 Gate 3 | "Executable regression tests against a real supported program runtime" |
| system_design §12.3 | Safety boundary (the first release is NOT …) |
| main.md §3, §6, §11 | CNC example; v0.1 scope; CNC as recommended scenario (provided a representative project or integrator supports it) |
| main.md §12 | Go/no-go gate incl. the stop condition |
| context 12 | The three state models, the image flag, the door flag, the undeclared-signal flag |
| context 08 | Contract/test-format flags (illustrative schema IDs, 10-cycle, undeclared signals, ABB note) |
| context 09 | Backend categories, no-interpreter rule, double boundary |
| context 14 | OQ-20/21/22/23/24/29/30; ADR-002/006/007; Gates 0–5 |

## Terminology

- **Level 1** — PLC program testing: individual programs/functions/function blocks under specified inputs (timers, state transitions, interlocks, reset logic).
- **Level 2 (narrow)** — cell-interface testing: PLC and robot agreement on the shared protocol (request/acknowledgement, machine-ready, busy, fault, recovery). "Narrow" = the §9.1 contract + the ten §14.3 scenarios, nothing wider.
- **Level 3** — integrated system validation: the complete cell under defined operating scenarios, via existing simulation (Phase 8).
- **Canonical machine** — the single CNC state machine decided from the integrator's process specification (P7.01). Models A (§5.2), B (§9.1), C (§14.2) are all ILLUSTRATIVE and mutually inconsistent.
- **Test double** — a discrete-event logical model of the robot/CNC (§10.4). Not a simulation of movement, physics, or trajectories.
- **"High active handshake"** — ABB's term (Application manual 3HAC046417-001, RobotWare 5.15, 2013, p. 15). ABB-specific; not a universal protocol.
- **Temporal operators** — `always`, `eventually_within`, `never_until`, `sequence`, `stable_for`, `rising_edge` (§5.5). The design's own invention, NOT Lamport's. §9.3 uses `forbidden` for the `never_until` idea — fix one name per property (P7.29).

## Constraints

- No kinematics, physics, collision, trajectory, or dynamic physical model (§10.4).
- No PLC interpreter (ADR-002, §10.3): execute the actual program in its supported runtime.
- Never silently convert cycle-based requirements to milliseconds (§9.4); the 10-cycle deadline is not a requirement (§9.1).
- Do not infer signal semantics from variable names (§9); do not treat the door condition as a verified interlock; do not treat the §14.1 image as a reference workcell.
- Ten scenarios exercise the initial workflow only; they do not claim broad industrial correctness (§14.3).
- Safety boundary (§12.3): results are engineering verification evidence, not compliance with ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849; fault scenarios test the PLC's defined fault response, not the cell's safety functions.
- Every run's bundle must pass the Phase 6 completeness check (P6.31) to count as evidence; partial runs never become unqualified PASSes (§8.5).
- The name "CellGuard" is forbidden. Do not use it anywhere in this phase.

## Prior-phase outputs consumed

- **Phase 4:** contract schema, test-spec schema (YAML + JSON Schema), impact closure (for variation prioritisation, P7.20).
- **Phase 5:** one runtime adapter (the supported backend), capability declarations (§10.1), test-double harness, trace collection.
- **Phase 6:** evidence bundle layout, manifest schema, result/scope computation, bundle-completeness check (P6.31), the three comparisons.
- **Gate 0 (coordinator):** integrator process specification, representative PLC project + authorisation, execution profile, backend/language/vendor decisions (spikes A/B/C).

## Open questions

1. OQ-21 — Canonical state machine (P7.01). Blocks the protocol and every scenario's state citations until decided or an interim rule is recorded.
2. OQ-29 — Door signal (P7.05). Blocks P7.12 until admission-vs-precondition and "not confirmed open" are defined.
3. OQ-20 — Contract schema (P7.04/P7.06): resolve the §9.1/§9.3 signal inconsistency; the `workcell-ci.io/v1` / `workcell-ci.test/v1` IDs are invented, with no registry/versioning policy.
4. OQ-22 — Deadline selection (P7.07). Blocks the timed verdicts of P7.13/P7.18.
5. OQ-30 — Representative project (P7.27). Without it, P7.01/P7.07/P7.24 cannot close and Gate 3 work is a prototype, not a validated product (§16).
6. OQ-23 — First backend (spikes A/B/C, §17). Consumed from Phase 5; not re-decided here.
7. OQ-24 — Coverage source varies by runtime; Level 1 coverage is reported only as the backend supplies it (P7.21).
8. OQ-10 — NIST SP 800-82 Rev. 4 status after 30 Nov 2026 (comment period closed two days after the 28 Nov 2026 cut-off) — re-check before any later use.
