# CONTEXT — Phase 5: Execution Backends

## Background

A testing platform is only as trustworthy as the environment in which it executes the program (system_design §10). Workcell CI owns the orchestration, selection, contracts, and evidence — not the PLC's execution engine. Existing execution systems remain authoritative for the program execution they actually provide.

Phase 5 is the execution half of system_design §16 Gate 3 (Test contracts and execution, weeks 7–8): one runtime adapter and the CNC machine-tending reference scenario, delivering executable regression tests against a real supported program runtime. The contract half is Phase 4. The phase also runs the §17 Gate 0 spikes (A: Siemens, B: CODESYS, C: open reference) that decide the first backend — the biggest unresolved engineering decision (system_design §20).

## Key design sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §6.3 | Source model vs runtime model; runtime configuration is not optional metadata |
| system_design §10.1 | Adapter interface (12 operations) + capability table (8 capabilities) |
| system_design §10.2 | Three backend categories (A reference, B vendor virtual controllers, C HIL) |
| system_design §10.3 | Do not create a PLC interpreter (ADR-002) |
| system_design §10.4 | Robot/machine simulation boundary; the two test-double state lists |
| system_design §11.3 | Execution trace (9 fields; no fabricated cycle precision) |
| system_design §12.1–§12.3 | Deployment model, mandatory security controls, safety boundary |
| system_design §13.1 | Repository structure; adapter process isolation; JSON-RPC over stdio proposal |
| system_design §16 Gate 3 | This phase's gate (execution half); the prototype-labelling rule |
| system_design §17 | Open decisions; spikes A/B/C; the eight winner criteria |
| system_design §18 ADR-002/011/012 | Proposed ADRs this phase consumes |
| system_design §20 | First milestone (change-to-evidence prototype); biggest unresolved decision |
| main.md §6D, §7 | Test execution (v0.1 scope); Beremiz / Siemens Openness / runtime choice |
| main.md §11 | Three decisions (ST, Beremiz, CNC) — reopened by §17 (OQ-01) |
| context 09 | Execution backends (interface, categories, no-interpreter rule, doubles) |
| context 04 | Competitive landscape (verified tool versions; TcUnit-Runner archived; SIMIT "regression workflows" NOT a named capability) |
| context 11 | Security and safety boundary (HIL, production connectivity, ISO 10218-2:2025) |
| context 14 | OQ-17, OQ-23, OQ-24, OQ-27; Gates 0–5 |

## Terminology

- **Execution backend:** a specific runtime or simulator integration (§7.1 `ExecutionBackend`).
- **Adapter interface:** the twelve §10.1 operations every backend implements (or declares unsupported).
- **Capability:** one of the eight §10.1 declared abilities (`project_import`, `cycle_control`, `io_read_write`, `trace_collection`, `virtual_controller`, `system_test`, `coverage`, `reset`).
- **Reference runtime (category A):** Beremiz — for building/reproducing the orchestration architecture; results labelled as for that runtime only.
- **Vendor virtual controller (category B):** Siemens PLCSIM Advanced, CODESYS runtime + Test Manager, Beckhoff TwinCAT — the primary industrial execution path.
- **HIL (category C):** hardware-in-the-loop — later, separately qualified; not a default.
- **Test double:** a discrete-event model of an external device (robot, CNC) exposing only logical interface states.
- **Spike:** a small experiment (§17) run before freezing a backend; spikes are not interchangeable and their winner is decided on evidence.
- **Runtime identity / semantic profile:** the recorded runtime name/version, task configuration, timer semantics, library versions, and toolchain identity for a run (§6.3, §11.1).

## Constraints

- Use the real target semantics; do NOT create a PLC interpreter.
- A Beremiz result must never be presented as proof of Siemens, Beckhoff, or CODESYS equivalence.
- No backend is frozen until the §17 spikes are scored (P5.21).
- HIL is a later, separately qualified integration; communication with physical equipment never implies it is safe to operate.
- The first release implements no robot kinematics or physics.
- Trace timestamps/cycles must come from the backend; never fabricate cycle precision by periodic sampling.
- Results are exactly the six §8.5 values, each with a scope record; a partial run must never become an unqualified PASS.
- No safety/certification claims; no "CellGuard" name; no universal vendor-neutrality claim.
- If no actual PLC execution environment can be obtained by Gate 0, the work is labelled a design/simulation prototype, not a validated PLC regression-testing product (§16).

## Prior-phase outputs consumed

- Phase 4: frozen contract schema (P4.01), test-scenario format (P4.11), clock-domain rules (P4.16–P4.17), property-monitor contract (P4.18–P4.20), reference contract + scenario map (P4.25, P4.27).
- Phase 3: selection modes/fallback/result rules (P3.21–P3.24), metrics definitions (P3.25–P3.27).
- Gate 0 prerequisites (outside this ledger): an authorised representative PLC project (OQ-30), an authorised TIA environment (Spike A), a licensed CODESYS environment (Spike B). If any is unavailable, the affected spike is recorded as blocked, not improvised.

## Open questions

- **OQ-23** — First backend (spikes A/B/C). (context 09, 14; P5.21)
- **OQ-24** — Coverage source varies by runtime. (context 09, 14; P5.22)
- **OQ-17** — Adapter-protocol versioning policy (JSON-RPC over stdio proposed). (context 06, 14; P5.30)
- **OQ-27** — HIL / "qualified" procedure or checklist. (context 11, 14; P5.15–P5.16)
- **OQ-13** — TcUnit / PLCverif / iec-checker latest versions UNVERIFIED. (context 04, 14; P5.29)
- **OQ-01** — main.md §11 recommends ST+Beremiz+CNC; §17 reopens all three. (context 01, 14)
- **OQ-30** — Authorised representative PLC project for CNC tending. (context 12, 14)
- **OQ-25 / OQ-26** — Hash algorithm for §11 hashes; evidence-manifest JSON schema. Later phases.
