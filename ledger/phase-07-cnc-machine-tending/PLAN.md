# PLAN — Phase 7: CNC Machine Tending (Level 1 + Narrow Level 2)

| Field | Value |
|---|---|
| Phase | Phase 7 — CNC machine tending (Gate 3, system_design §16) |
| Foundation trace | system_design §14, §2, §9, §10.4, §16 Gate 3; main.md §3, §6, §11; context 12, 08, 09 |
| Ledger | `ledger_phase_7.md` (P7.01–P7.33) |
| Status | Planning only — no code, no implementation |

## 1. Scope

### In scope

- Reconciliation of the three inconsistent CNC state models (§5.2, §9.1, §14.2) into one canonical machine from the integrator's process specification (OQ-21), or a recorded OPEN decision with an interim rule.
- Reference cell configuration (§14.1) with the marketing image retired as evidence; protocol defined independently of the implementation (§14.2).
- Signal reconciliation (§9.1 vs §9.3, OQ-20), the door-signal decision (OQ-29), the `cnc.load-handshake` v1 contract, deadline selection from process spec + execution profile (OQ-22), clock domains with no silent conversion (ADR-007), and the five-part scenario format (§9.3).
- The ten §14.3 scenarios executed through one supported backend with §10.4 test doubles, plus a variation programme, Level 1 execution, narrow Level 2 execution, and the seven §14.4 mutation operators with a detection report.
- Gate 3 pack + verdict, the representative-project dependency (OQ-30), OPC UA Robotics 1.02 scope, temporal operators, the Level 2/3 boundary, the CNC safety boundary, and a §15.4 pre-check.

### Non-goals (must NOT be built or decided here)

- No Level 3 work (Phase 8): no production-cycle validation, no integrated-system validation, no simulation integration, no `simulation_time` domain.
- No robot kinematics, physics, collision calculation, trajectory planning, or dynamic physical model (§10.4) — test doubles are logical interface states only.
- No PLC interpreter (ADR-002, §10.3) — execution is through the actual supported runtime.
- No canonical state machine chosen by preference among the three models; no 10-cycle deadline treated as a requirement; no door condition treated as a verified interlock; no ABB handshake imposed as universal.
- No safety/certification claims (§12.3, ADR-012); no claim the ten scenarios prove broad industrial correctness (§14.3); no claim the SYNERGI image is a reference workcell.
- No edits to `docs/foundations/*`, no edits to `docs/context/*`, no commits or pushes.

## 2. Architecture decisions in play

| Decision | Status in Phase 7 | Foundation trace |
|---|---|---|
| Canonical CNC state machine | OPEN (OQ-21) until P7.01 decides from the integrator spec | §5.2/§9.1/§14.2; context 12 |
| Robot-cell protocols modelled explicitly | PROPOSED (ADR-006); operationalised in P7.03/P7.06 | §18 ADR-006; §9 |
| Cycle and time clocks remain distinct | PROPOSED (ADR-007); operationalised in P7.08 | §18 ADR-007; §9.4 |
| Tests and evidence immutable/versioned | PROPOSED (ADR-008); Phase 6 bundle per run | §18 ADR-008 |
| No PLC interpreter | FROZEN as proposed (ADR-002); execution via real runtime | §18 ADR-002; §10.3 |
| No production control path | Frozen boundary (ADR-011) | §18 ADR-011; §12.1–§12.2 |
| No safety-certification claims | Frozen boundary (ADR-012) | §18 ADR-012; §12.3 |
| First backend / first language / first vendor | OPEN (§17; spikes A/B/C) — Phase 5's backend decision is consumed, not re-decided here | §17; context 14 (OQ-23) |
| Representative project | OPEN (OQ-30) — P7.27 tracks it; blocks P7.01/P7.07/P7.24 from closing | §16 Gate 0; main.md §12 |

## 3. Component breakdown

| Component | Subtasks | Consumed by |
|---|---|---|
| Canonical machine + cell + protocol | P7.01–P7.03 | Every scenario; Phase 8 Level 3 |
| Signals, door, contract, deadlines, clocks, format | P7.04–P7.09 | Scenarios; Phase 8 |
| Ten scenarios | P7.10–P7.19 | Level 2 record (P7.22); Gate 3 (P7.26) |
| Variations | P7.20 | Phase 8 corpus inputs |
| Level 1 + narrow Level 2 | P7.21–P7.22 | Gate 3 (P7.26) |
| Test doubles | P7.23 | Scenarios; Phase 8 doubles |
| Mutations | P7.24–P7.25 | Phase 8 D_M inputs (raw counts only) |
| Gate 3 pack + project dependency | P7.26–P7.27 | Coordinator; Phase 8 entry |
| OPC UA Robotics, temporal operators, boundaries, pre-check | P7.28–P7.32 | Phase 8; Gate 3 verdict |
| Handover | P7.33 | Phase 8 |

## 4. Data contracts

| Contract | Home | Format |
|---|---|---|
| Canonical state machine + mapping | Decision record (P7.01) | State/transition table + A/B/C mapping |
| CNC protocol | Protocol definition (P7.03) | Per-state conditions/actions/transitions |
| Declared-signal register | Register (P7.04) | §9.1 fields per signal |
| `cnc.load-handshake` v1 | Contract file (P7.06) | §9.1 four-part model; versioned, hashed |
| Deadlines | Deadline record (P7.07) | Value + source + clock domain per property |
| Scenario format | Template (P7.09) | YAML, five parts, Phase 4 JSON Schema |
| Test doubles | Specs (P7.23) | Logical state lists + signal/timing declarations |
| Evidence per run | Phase 6 bundle (P6.31 must pass) | See Phase 6 |

Rule: later phases cite these contracts by subtask ID; they do not re-define them.

## 5. Interfaces

- **Inputs:** Phase 4 (contracts, test specs, impact closure), Phase 5 (one runtime adapter, test-double harness, capability declarations), Phase 6 (evidence bundle + completeness check), Gate 0 (integrator process spec, representative project, execution profile).
- **Outputs:** CNC scenario runs + bundles, Level 1/2 records, mutation report, Gate 3 pack — consumed by Phase 8 as the Level 2 baseline.
- **External systems:** the supported PLC runtime (per Phase 5); OPC UA Robotics as an information source only (P7.28) — no live OPC UA server is required by any scenario.
- **Humans:** the automation engineer/integrator (process spec, signal mapping, deadline sources, baseline dispositions); the coordinator (Gate 3 verdict).

## 6. Sequencing

1. Decisions first: canonical machine (P7.01) → cell/protocol (P7.02–P7.03) → signals/door (P7.04–P7.05) → contract/deadlines/clocks/format (P7.06–P7.09). Scenarios are blocked where their inputs are OPEN.
2. Scenarios P7.10–P7.19 in order, each with its own bundle; blocked scenarios record BLOCKED, they do not run on invented inputs.
3. Variations (P7.20), Level 1 (P7.21), narrow Level 2 (P7.22), test doubles specified before the scenarios that use them in practice (P7.23 is written early in implementation order even though it sits after the scenarios in ID order — record the deviation if execution order differs).
4. Mutations (P7.24–P7.25) only after the unmutated baseline passes.
5. Gate 3 pack + verdict (P7.26), project dependency (P7.27), scope/boundary notes (P7.28–P7.32), handover (P7.33).

## 7. Roles

| Role | Responsibilities |
|---|---|
| Principal engineering | Canonical machine, protocol, contract, mutations, Gate 3, handover |
| Automation engineer (integrator) | Process spec, signal mapping, deadlines, scenario execution, fault dispositions |
| Platform engineering | Scenario format, test doubles, backend execution, bundles |
| Security | Safety-boundary note; no-custody/no-certification enforcement |

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Three state models silently mixed | P7.01 mapping table is the only authorised source; grep check |
| Scenario run on an undeclared signal | P7.04 declare-or-remove; blocked scenarios record BLOCKED |
| 10-cycle deadline treated as real | P7.07 prohibition; timed verdicts blocked until deadlines are sourced |
| Door condition read as a safety interlock | P7.05 definition + the not-a-verified-interlock rule |
| Ten scenarios presented as broad correctness | P7.20 limit recorded in every scenario note + the phase summary |
| Mutation survivors dropped | P7.24–P7.25 reconciliation + survivor dispositions |
| Gate 3 claimed while scenarios blocked | P7.26 open-item list; verdict requires blocked items named |

## 9. What must NOT be built yet

Anything in §1 non-goals. In particular: no Level 3 simulation integration, no kinematics/physics, no PLC interpreter, no live OPC UA dependency, no safety case.

## 10. How the Gate 3 deliverable lands here

System_design §16 Gate 3 ("Test contracts and execution", weeks 7–8) requires executable regression tests against a real supported program runtime. This phase supplies exactly that for CNC machine tending at Level 1 + narrow Level 2, with the mutation report as the self-test of the suite. Gate 4 (Phase 6) supplies the evidence the Gate 3 runs are recorded in; Gate 5 (Phase 8) evaluates the whole chain independently.
