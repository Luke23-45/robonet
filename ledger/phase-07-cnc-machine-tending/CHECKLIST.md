# CHECKLIST — Phase 7: CNC Machine Tending (Gate 3)

Exit gate (system_design §16 Gate 3): *executable regression tests against a
real supported program runtime.* Deliverable: versioned contracts,
machine-readable tests, one runtime adapter, the CNC machine-tending reference
scenario.

Each item needs **evidence** (a named artefact + location), not assertion.
All boxes are unchecked at creation (`- [ ]`).

## Decisions and definitions

- [ ] Canonical state machine decided from the integrator's process specification (or recorded OPEN with owner/venue/date + interim rule); mapping table covers Models A, B, and C — Evidence: decision record (P7.01)
- [ ] Reference cell recorded (four components + roles); SYNERGI image labelled illustrative marketing material only, UNVERIFIED; five missing items listed — Evidence: cell note (P7.02)
- [ ] Protocol defined independently of the implementation; every state traces to the canonical machine; "not a prescription" recorded — Evidence: protocol definition (P7.03)
- [ ] Declared-signal register complete (§9.1 + §9.3 sets reconciled); each §9.3-only signal declared or removed (or OPEN); ABB note labelled ABB-specific — Evidence: register (P7.04)
- [ ] Door signal decided (admission vs precondition; "not confirmed open" defined) or recorded OPEN with P7.12 blocked; never called a verified interlock — Evidence: door record (P7.05)
- [ ] `cnc.load-handshake` v1 frozen (four parts, both properties, deadline as parameter); invented schema IDs + open registry recorded; acknowledgement modelling addressed — Evidence: contract (P7.06)
- [ ] Deadlines sourced from process spec + execution profile per property (or OPEN with timing scenarios blocked); 10 cycles cited nowhere as a requirement — Evidence: deadline record (P7.07)
- [ ] Clock domains frozen; no-silent-conversion rule; every test names domain + profile; missing timing → UNSUPPORTED/INCONCLUSIVE — Evidence: clock note (P7.08)
- [ ] Scenario format frozen (five parts, YAML + Phase 4 JSON Schema, reset required) — Evidence: template (P7.09)

## Scenarios (each: scenario file + bundle passing P6.31)

- [ ] Scenario 1 normal cycle — all required transitions in order (trace evidence) — Evidence: bundle run ID: ______________ (P7.10)
- [ ] Scenario 2 machine not ready — no permit, full-window trace — Evidence: bundle run ID: ______________ (P7.11)
- [ ] Scenario 3 door not confirmed open — executed per P7.05, or BLOCKED record naming P7.05 — Evidence: bundle run ID / BLOCKED: ______________ (P7.12)
- [ ] Scenario 4 missing acknowledgement — timed per P7.07, or labelled untimed-only — Evidence: bundle run ID: ______________ (P7.13)
- [ ] Scenario 5 duplicate request — exactly one cycle counted from the trace — Evidence: bundle run ID: ______________ (P7.14)
- [ ] Scenario 6 stale completion — no reuse, full-window trace, or BLOCKED naming P7.04 — Evidence: bundle run ID / BLOCKED: ______________ (P7.15)
- [ ] Scenario 7 gripper confirmation absent — no false completion + defined fault handling — Evidence: bundle run ID: ______________ (P7.16)
- [ ] Scenario 8 robot fault — defined fault response, or BLOCKED naming P7.04 — Evidence: bundle run ID / BLOCKED: ______________ (P7.17)
- [ ] Scenario 9 delayed response — timed per P7.07, or labelled untimed-only; injection method recorded — Evidence: bundle run ID: ______________ (P7.18)
- [ ] Scenario 10 recovery — valid recovery sequence + clean canonical initial state after reset — Evidence: bundle run ID: ______________ (P7.19)
- [ ] Variation programme defined; §14.3 limit recorded in every scenario note; variations are named scenarios with bundles — Evidence: variation note (P7.20)

## Levels, doubles, mutations

- [ ] Level 1 executed through the supported backend (no interpreter); capabilities declared per test; coverage only as the backend supplies it — Evidence: Level 1 record (P7.21)
- [ ] Narrow Level 2 defined and executed; verdicts per scenario + scope, citing contract version + canonical machine; failures dispositioned — Evidence: Level 2 record (P7.22)
- [ ] Test doubles specified (robot + CNC logical states); no kinematics/physics; doubles not merged with the protocol machine — Evidence: double specs (P7.23)
- [ ] Seven mutation operators defined; each mutant a separate hash-recorded revision; survivors recorded with reasons — Evidence: operator definitions (P7.24)
- [ ] Mutation-detection report: per-mutant verdicts, raw detected/total count (no D_M here), weak detections labelled, survivors dispositioned — Evidence: report (P7.25)

## Gate, dependencies, boundaries

- [ ] Gate 3 pack assembled (contracts, tests, one runtime adapter, CNC runs, mutation report); runtime is real and supported; blocked/untimed items listed open with owners; verdict recorded — Evidence: Gate 3 pack + verdict (P7.26)
- [ ] Representative-project status recorded (identified/authorised, or pursuer + venue + date); dependent subtasks listed; §16 prototype fallback + §12 stop condition recorded — Evidence: status record (P7.27)
- [ ] OPC UA Robotics 1.02 scope recorded (asset/runtime only; v1.02 remote operation noted; no live server dependency) — Evidence: scope note (P7.28)
- [ ] Temporal operators mapped (six operators, not Lamport's; `forbidden`/`never_until` naming fixed; clock semantics per property) — Evidence: operator note (P7.29)
- [ ] Level 2/3 boundary recorded; Gate 3 not usable as Level 3 evidence — Evidence: boundary note (P7.30)
- [ ] Safety boundary restated for CNC (six §12.3 exclusions; ISO 10218-2 boundary; fault-vs-safety distinction; one-line statement on the summary) — Evidence: boundary note (P7.31)
- [ ] §15.4 pre-check done; each aim marked assessable (with evidence) or not-yet-assessable (corpus reason); none met without evidence — Evidence: pre-check note (P7.32)
- [ ] Handover note lists every P7.01–P7.32 deliverable with location + status, all open decisions/blockers with owners, and the Phase 8 entry condition — Evidence: handover note (P7.33)

## Gate outcome

- Outcome: ☐ Pass ☐ Pass with conditions ☐ Fail → **NOT HELD — requires the Gate 3 pack + coordinator review**
- Conditions / blocking items: ______________________
- Reviewers: ______________________
- Date: ______________________
