# PLAN — Phase 5: Execution Backends

| Field | Value |
|---|---|
| Phase | Phase 5 — Execution backends |
| Design trace | system_design §6.3, §10, §11.3, §12.2–§12.3, §13.1, §16 Gate 3 (execution half), §17, §18 ADR-002; context 09, 04, 11, 14; main.md §6D, §7, §11 |
| Ledger | `ledger_phase_5.md` (P5.01–P5.32) |
| Status | Planning only — no code, no implementation |

## 1. Scope

### In scope

- The strict backend adapter interface (twelve operations) and the eight-capability declaration table, with the capability-mismatch rejection procedure — P5.01–P5.03.
- Backend specifications: Beremiz reference (category A) with its result-labelling rule; Siemens PLCSIM Advanced + TIA Test Suite; CODESYS Test Manager (CLI `--runtest`/`--noUI`); TwinCAT/TcUnit with the archived-runner consequence — P5.04–P5.09.
- The no-PLC-interpreter rule (ADR-002) — P5.10.
- Runtime-identity and semantic-profile recording — P5.11.
- Robot and CNC test doubles (discrete-event models) and the simulation boundary (no kinematics/physics) — P5.12–P5.14.
- The HIL boundary (later, separately qualified) and its safety/human-control/isolation prerequisites — P5.15–P5.16.
- Spikes A (Siemens), B (CODESYS), C (open reference/Beremiz), the comparison criteria, and the first-backend decision record — P5.17–P5.21.
- Per-backend coverage source — P5.22.
- The Gate 3 execution-half demonstration — P5.23.
- Execution-trace collection and timestamp/cycle provenance — P5.24–P5.25.
- Execution lifecycle and deterministic initialisation — P5.26–P5.27.
- Backend licensing/redistribution facts and version pins with the re-verification rule — P5.28–P5.29.
- Adapter process-isolation and the JSON-RPC-over-stdio proposal — P5.30.
- Backend-failure mapping to the §8.5 result values — P5.31.
- Handover pack to the next phase (evidence and CI) — P5.32.

### Non-goals (must NOT be built or decided here)

- No PLC interpreter, translator-execution path, or simplified runtime (§10.3, ADR-002).
- No robot kinematics, physics, collision, trajectory, or dynamic model (§10.4).
- No HIL implementation or HIL execution (later, separately qualified; P5.15–P5.16 are boundary + prerequisites only).
- No evidence-bundle implementation or manifest JSON schema (OQ-26; later phases) — this phase specifies trace content and result mapping only.
- No contract-schema or test-scenario work (Phase 4) — Phase 5 consumes them.
- No backend frozen before the spikes are scored (P5.21); no claim that a Beremiz result proves vendor equivalence.
- No safety/certification claims; no "CellGuard" name; no universal vendor-neutrality claim.
- No edits to `docs/foundations/*` or `docs/context/*`, no commits or pushes from this ledger work.

## 2. Architecture decisions in play

| Decision | Status in Phase 5 | Design trace |
|---|---|---|
| Runtime adapters execute actual PLC programs (ADR-002) | Frozen as proposed; enforced in P5.10 | system_design §18 ADR-002; §10.3 |
| No production control path (ADR-011) | Frozen as proposed (production connectivity prohibited by default) | system_design §18 ADR-011; §12.2 |
| No safety-certification claims (ADR-012) | Frozen as proposed | system_design §18 ADR-012; §12.3 |
| Modular monolith; vendor adapters outside the core (ADR-001) | Frozen as proposed; P5.30 implements the isolation | system_design §18 ADR-001; §13.1 |
| First backend (OQ-23) | Decided in P5.21 on spike evidence, or left OPEN with owner + missing evidence | system_design §17, §20; context 14 |
| Coverage source (OQ-24) | Determined per backend in P5.22 (or UNVERIFIED) | system_design §17; context 09, 14 |
| Adapter-protocol versioning (OQ-17) | OPEN — P5.30 records it | system_design §13.1; context 14 |
| HIL / "qualified" procedure (OQ-27) | OPEN — P5.15–P5.16 record prerequisites only | system_design §10.2, §12.2; context 11, 14 |
| First language / first vendor / Siemens integration | OPEN — §17 decisions; spikes inform, do not freeze, them | system_design §17; context 14 |

## 3. Component breakdown

| Component | Subtasks | Consumed by |
|---|---|---|
| Adapter interface + capabilities + rejection | P5.01–P5.03 | All backend specs; next phase |
| Backend specifications (Beremiz, Siemens, CODESYS, TwinCAT) | P5.04–P5.09 | P5.17–P5.23; next phase |
| No-interpreter rule | P5.10 | Every backend spec (enforcement) |
| Runtime identity | P5.11 | P5.23–P5.25, P5.29; next phase |
| Test doubles + simulation boundary | P5.12–P5.14 | P5.23 (Gate 3 demo) |
| HIL boundary + prerequisites | P5.15–P5.16 | Future HIL decision (not this ledger) |
| Spikes + criteria + backend decision | P5.17–P5.21 | P5.22–P5.23; Gate 0 |
| Coverage source | P5.22 | Later verification phases |
| Gate 3 demonstration | P5.23 | Gate 3 exit |
| Trace collection + provenance | P5.24–P5.25 | Next phase (evidence) |
| Lifecycle + initialisation | P5.26–P5.27 | P5.23; next phase |
| Licensing + version pins | P5.28–P5.29 | P5.21; next phase |
| Adapter isolation + protocol | P5.30 | Implementation (later) |
| Failure mapping | P5.31 | Next phase (evidence/CI) |
| Handover pack | P5.32 | Next-phase entry |

## 4. Data contracts

- **Adapter interface:** twelve operations (P5.01); every backend declares its eight capabilities (P5.02); a test plan requiring a missing capability is rejected as UNSUPPORTED (P5.03).
- **Runtime identity:** per-run record covering the nine §6.3 runtime-model items (P5.11); carried in the evidence manifest.
- **Trace:** nine §11.3 fields per event, ordered, per-event clock domain, backend-collected, NDJSON (P5.24); timestamps/cycles from the backend only, never fabricated (P5.25).
- **Test doubles:** robot (6 states) and CNC (5 states) discrete-event models, derived from the contract (P5.12–P5.13).
- **Results:** backend failures mapped to the six §8.5 values with scope records (P5.31, P3.23).

## 5. Interfaces

- **Consumed from Phase 4:** frozen contract schema (P4.01), test-scenario format (P4.11), clock-domain rules (P4.16–P4.17), property-monitor contract (P4.18–P4.20), reference contract + scenario map (P4.25, P4.27).
- **Consumed from Phase 3:** selection modes/fallback/result rules (P3.21–P3.24).
- **Produced for the next phase (evidence/CI):** capability declarations (P5.02), trace schema (P5.24–P5.25), failure mapping (P5.31), runtime identity (P5.11).
- **Produced for Gate 0:** spike reports + criteria + backend decision (P5.17–P5.21).

## 6. Sequencing

1. Interface + capabilities + rejection first (P5.01–P5.03).
2. Backend specifications (P5.04–P5.09) — in any order, but each maps to P5.01/P5.02.
3. No-interpreter rule + runtime identity (P5.10–P5.11).
4. Test doubles + boundary + HIL (P5.12–P5.16).
5. Spikes (P5.17–P5.19) — need authorised/licensed environments; record as blocked if unavailable. Criteria (P5.20) must be frozen before final scoring; spike scores are re-recorded against them if the spikes ran first.
6. Backend decision (P5.21), coverage source (P5.22), Gate 3 demonstration (P5.23).
7. Trace, lifecycle, initialisation, licensing, versions, isolation, failure mapping (P5.24–P5.31).
8. Handover (P5.32) last.

## 7. Roles

- **Architect:** P5.01–P5.02, P5.10, P5.14–P5.16, P5.20–P5.21, P5.30, P5.32 (interface, rules, boundaries, decisions, handover).
- **Execution engineer:** P5.03–P5.09, P5.11–P5.13, P5.17–P5.19, P5.22–P5.29, P5.31 (backends, spikes, traces, lifecycle, failures).

## 8. Risks

| Risk | Mitigation (owning subtask) |
|---|---|
| A backend silently omits an adapter operation | Explicit declaration requirement (P5.01) |
| A test runs on a backend lacking a required capability | Rejection as UNSUPPORTED (P5.02–P5.03) |
| A Beremiz pass is cited as vendor-equivalence proof | Per-result labelling (P5.05) |
| An interpreter is built "for one test" | Enforcement rule (P5.10) |
| Two runs on different runtime versions are compared as identical | Per-run identity record (P5.11) |
| A test double invents an undeclared signal | Contract-derivation rule (P5.12–P5.13) |
| Test doubles presented as physical simulation | Boundary statement (P5.14) |
| HIL attempted without qualification | Exclusion + prerequisites (P5.15–P5.16) |
| A backend frozen on preference, not measurement | Evidence-cited decision (P5.21) |
| Coverage claimed from a backend that doesn't measure it | Evidence-backed declarations (P5.22) |
| A prototype presented as Gate 3 met | Explicit gate condition (P5.23) |
| Sampled wall-clock times presented as cycle counts | Provenance rule (P5.25) |
| Retained state leaks between tests | Lifecycle + initialisation rules (P5.26–P5.27) |
| CI runs a trial-licenced backend after expiry | Licensing record + gate (P5.28) |
| A version moves and old evidence is cited for it | Re-verification + per-run recording (P5.29) |
| Vendor SDK linked into the core | Process isolation (P5.30) |
| An aborted run reported PASS on the executed half | Omitted-count rule (P5.31) |

## 9. What must NOT be built yet

- No PLC interpreter, no kinematics/physics simulation, no HIL implementation. This phase is specifications, spike reports, and decision records only.
- No evidence-bundle implementation, no manifest JSON schema (OQ-26).
- No backend frozen before the spikes are scored.
- No safety case, no certification claim, no performance/speedup target.
