# PLAN — Phase 4: Contracts and Test Specification

| Field | Value |
|---|---|
| Phase | Phase 4 — Contracts + test specification |
| Design trace | system_design §5.2, §5.4, §5.5, §6.2, §8.1, §8.5, §9, §14.2, §14.3, §16 Gate 3 (contract half); context 08, 02, 12; main.md §6C, §8 |
| Ledger | `ledger_phase_4.md` (P4.01–P4.33) |
| Status | Planning only — no code, no implementation |

## 1. Scope

### In scope

- A frozen, versioned contract schema with a registry/versioning policy, replacing the illustrative `workcell-ci.io/v1` sketch — P4.01.
- Signal declarations (six fields), the six signal semantics, and the seven attribute areas (polarity, defaults, ownership, freshness, acknowledgement, reset, interruption) — P4.02, P4.06–P4.07.
- The canonical CNC state-machine decision (or a recorded NO CANONICAL STATE MACHINE) — P4.03.
- Timing requirements and the deadline-selection rule (no illustrative 10-cycle deadline) — P4.04.
- Behavioural properties, the six temporal operators (design's invention, not Lamport's), the limited property monitor, and the missing-timing-evidence rule — P4.05, P4.18–P4.20.
- The ABB "High active handshake" note, correctly termed and ABB-scoped — P4.08.
- Resolution of the §9.1/§9.3 signal-set inconsistency and the door-precondition question — P4.09–P4.10.
- The frozen test-scenario format (YAML + versioned JSON Schema, five parts), stimulus model, expectation types, and cleanup/reset semantics — P4.11, P4.13–P4.15.
- Pre-execution validation checks (test-level and contract-level) — P4.12, P4.29.
- Clock domains and the never-silent-cycle-to-millisecond-conversion rule — P4.16–P4.17.
- DES-based contract state testing — P4.21.
- Test-catalog versioning and the `contract-engine` module boundary — P4.22–P4.23.
- Contract-evaluation result mapping to §8.5 — P4.24.
- The frozen CNC reference contract `cnc.load-handshake` v1 and the handshake-variant modelling pattern — P4.25–P4.26.
- The §14.3 ten-scenario map — P4.27.
- Contract/test change handling (change-set class 9) and evidence-manifest traceability — P4.28, P4.30.
- The contract review gate — P4.31.
- The P3.10 re-execution verification: the re-executed P3.10 record exists with location + date, every edge re-derived against the frozen schema/format, and the Gate 2 PLACEHOLDER status recorded as cleared — P4.33.
- Handover pack to Phase 5 — P4.32.

### Non-goals (must NOT be built or decided here)

- No execution backend, adapter, test double, or spike (Phase 5). No backend selection (OQ-23).
- No evidence-bundle implementation or manifest JSON schema (OQ-26; later phases).
- No benchmark corpus, no metric reporting (Phase 3 defines the metrics; later phases report them).
- No general theorem prover, no full timed-automata verifier (§5.5 scope).
- No safety logic generation (§6.2 `contract-engine` must-not); no safety/certification claims.
- No claim that the ten §14.3 scenarios establish broad industrial correctness (§14.3 caveat).
- No edits to `docs/foundations/*` or `docs/context/*`, no commits or pushes from this ledger work.

## 2. Architecture decisions in play

| Decision | Status in Phase 4 | Design trace |
|---|---|---|
| Robot-cell protocols are modelled explicitly (ADR-006) | Frozen as proposed | system_design §18 ADR-006; §9 |
| Cycle and time clocks remain distinct (ADR-007) | Frozen as proposed | system_design §18 ADR-007; §9.4 |
| Tests and evidence are immutable and versioned (ADR-008) | Frozen as proposed | system_design §18 ADR-008; §9.3 |
| AI is optional and outside the trusted execution path (ADR-010) | Frozen as proposed (expected behaviour never auto-derived) | system_design §18 ADR-010; §6.2 |
| Contract schema (OQ-20) | Decided in P4.01 or left OPEN with owner | context 08, 14 |
| Canonical state machine (OQ-21) | Decided in P4.03 or recorded NO CANONICAL STATE MACHINE | context 08, 12, 14 |
| Deadline selection (OQ-22) | Decided in P4.04 (rule) — values need a process specification | context 08, 14 |
| Door signal (OQ-29) | Decided in P4.10 or left OPEN with owner | context 08, 12, 14 |

## 3. Component breakdown

| Component | Subtasks | Consumed by |
|---|---|---|
| Frozen contract schema + registry | P4.01 | All of Phase 4; Phase 5 |
| Signal rules (declaration, semantics, attributes, ABB note) | P4.02, P4.06–P4.08 | P4.05, P4.09, P4.25; Phase 5 |
| State-machine decision | P4.03 | P4.21, P4.25–P4.27 |
| Timing rules + clock domains | P4.04, P4.16–P4.17 | P4.05, P4.13–P4.14, P4.18–P4.20; Phase 5 |
| Property rules + monitor | P4.05, P4.18–P4.20 | P4.14, P4.24; Phase 5 |
| Reconciliation records | P4.09–P4.10 | P4.12, P4.25, P4.27 |
| Test-scenario schema (format, stimulus, expectations, reset) | P4.11, P4.13–P4.15 | P4.12, P4.22, P4.27; Phase 5 |
| Validation checks | P4.12, P4.29 | Phase 5 execution planning |
| DES testing, catalog, module boundary | P4.21–P4.23 | Phase 5 |
| Result mapping, change handling, traceability, review gate | P4.24, P4.28, P4.30–P4.31 | Phase 5; later evidence phases |
| P3.10 re-execution verification | P4.33 | Phase 5 (only re-derived edges are consumed) |
| Reference contract + scenario map | P4.25–P4.27 | Phase 5 (Gate 3 execution half) |
| Handover pack | P4.32 | Phase 5 entry |

## 4. Data contracts

- **Contract:** frozen schema (P4.01); four parts (signal declaration, state model, timing requirements, behavioural properties); every signal declares six fields (P4.02); every property references only declared signals (P4.05); every timing requirement names its clock domain (P4.04).
- **Test scenario:** YAML + versioned JSON Schema (P4.11); five parts (initial conditions, input stimulation, execution control, expected behaviour, cleanup/reset); every stimulus step names its clock domain (P4.13); every expectation has satisfied/violated/unevaluable semantics (P4.14); reset is mandatory (P4.15).
- **Catalog:** immutable versions identified by (test id, version, content hash) (P4.22).
- **Evaluation result:** mapped to the six §8.5 values with a scope record (P4.24, P3.23); violated invariants report property id + trace position + values.

## 5. Interfaces

- **Consumed from Phase 3:** contract/test edge rules (P3.10), contract/test mapping rules (P3.18–P3.19), result/scope contract (P3.23–P3.24).
- **Produced for Phase 5:** frozen contract schema (P4.01), test-scenario format (P4.11), clock-domain rules (P4.16–P4.17), property-monitor contract (P4.18–P4.20), validation checks (P4.12, P4.29), reference contract + scenario map (P4.25, P4.27), P3.10 re-execution verification note (P4.33 — Phase 5 consumes only re-derived P3.10 edges).
- **Produced for later evidence phases:** contract traceability rules (P4.30), contract/test change handling (P4.28).

## 6. Sequencing

1. Schema first (P4.01) — everything else validates against it.
2. Signal rules + semantics (P4.02, P4.06–P4.08) and clock domains (P4.16) — the schema's building blocks.
3. State-machine decision (P4.03) and timing/deadline rules (P4.04) — block the reference contract until decided or recorded blocked.
4. Properties + operators + monitor (P4.05, P4.18–P4.20) and the conversion rule (P4.17).
5. Test-scenario format + stimulus/expectations/reset (P4.11, P4.13–P4.15).
6. Reconciliations (P4.09–P4.10) — need both the schema and the test format.
7. Validation checks, DES testing, catalog, module boundary (P4.12, P4.21–P4.23, P4.29).
8. Result mapping, reference contract, scenario map, change handling, traceability, review gate (P4.24–P4.28, P4.30–P4.31).
9. P3.10 re-execution verification (P4.33) — after P4.01/P4.11 freeze, before the handover.
10. Handover (P4.32) last.

## 7. Roles

- **Architect:** P4.01–P4.08, P4.16–P4.18, P4.22–P4.23, P4.31–P4.32 (schema, decisions, boundaries, handover).
- **Analysis engineer (Phase 3 owner):** P4.33 (P3.10 re-execution verification — the re-execution is the Phase 3 owner's work, verified in Phase 4).
- **Test engineer:** P4.09–P4.15, P4.19–P4.21, P4.24–P4.30 (scenarios, monitor, evaluation, reference contract).

## 8. Risks

| Risk | Mitigation (owning subtask) |
|---|---|
| The illustrative sketch is treated as frozen | Sketch status + migration rule (P4.01, P4.11) |
| A contract is built on one of three inconsistent state lists | Decision record blocks authoring (P4.03) |
| The illustrative 10-cycle deadline becomes real | Deadline-selection rule (P4.04) |
| A test asserts over an undeclared signal | Declared-signal-only rule + cross-check (P4.05, P4.09) |
| Door-open is treated as a verified interlock | Decision record + no-interlock rule (P4.10) |
| Cycle deadlines silently converted to milliseconds | Prohibition + recorded-conversion exception (P4.17) |
| The operator set is attributed to Lamport | Attribution flag (P4.18) |
| Missing timing evidence yields a pass | UNSUPPORTED/INCONCLUSIVE rule (P4.20) |
| Expected behaviour auto-derived from code under test | Catalog must-not (P4.22) |
| A contract is executed against a controller lacking its signals | Per-target check + UNSUPPORTED (P4.29) |
| A result is cited without its contract version | Hash-on-every-result rule (P4.30) |
| A sketch-derived contract is cited as verified behaviour | Four-condition review gate (P4.31) |

## 9. What must NOT be built yet

- No backend adapter, no test double, no execution code. This phase is schemas, rules, and decision records only.
- No general theorem prover, no timed-automata verifier, no safety-logic generation.
- No evidence-bundle implementation, no manifest JSON schema (OQ-26).
- No benchmark corpus, no metric reporting.
