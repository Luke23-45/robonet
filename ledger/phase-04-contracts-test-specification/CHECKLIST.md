# CHECKLIST — Phase 4: Contracts and Test Specification (Gate 3 exit gate, contract half)

Exit gate (system_design §16 Gate 3, weeks 7–8): *versioned contracts,
machine-readable tests, one runtime adapter, and the CNC machine-tending
reference scenario are defined; deliverable is executable regression tests
against a real supported program runtime.* This phase owns the contract and
test-specification half; the execution half is Phase 5.

Each item needs **evidence** (a named artefact + location), not assertion.
Tick an item only when the evidence exists and is linked. All boxes are
unchecked (`- [ ]`) at creation.

## Contract schema

- [ ] Frozen contract schema exists with all four §9.1 parts, a registry/versioning policy, and the sketch-migration rule — Evidence: contract schema document (P4.01)
- [ ] Signal-declaration fields frozen (six §9.1 fields; missing-field validation failure; stable-identity rule) with the four §9.1 example signals reproduced — Evidence: signal-declaration section (P4.02)
- [ ] Canonical state-machine decision recorded: one frozen machine with its source specification, or NO CANONICAL STATE MACHINE with owner + evidence needed, plus the no-contract-against-undecided-lists rule — Evidence: decision record (P4.03)
- [ ] Timing-requirements section frozen with the deadline-selection rule (process specification + execution profile + clock domain) and the 10-cycle flag — Evidence: timing section (P4.04)
- [ ] Behavioural-properties section frozen (id, type, expression/trigger-response, clock semantics; declared-signal-only; supported-type-only) — Evidence: properties section (P4.05)
- [ ] Signal-semantics table frozen (six §9.2 semantics, closed set, edge-assertion rule) — Evidence: semantics table (P4.06)
- [ ] Signal-attribute rules frozen (all seven §9.2 areas; post-interruption rule with INCONCLUSIVE consequence; undeclared-default failure) — Evidence: attribute rules (P4.07)
- [ ] ABB handshake note exists with ABB's term "High active handshake", the manual citation, the edge-only/no-pulse rule, and the ABB-specific scope — Evidence: ABB note (P4.08)
- [ ] Signal-set reconciliation exists: all four undeclared §9.3 signals dispositioned; contract/test cross-check required — Evidence: reconciliation record (P4.09)
- [ ] Door-precondition decision recorded (precondition vs admission vs both, or OPEN with owner + evidence; no-verified-interlock rule while OPEN) — Evidence: decision record (P4.10)

## Test specification

- [ ] Frozen test-scenario schema exists (YAML + versioned JSON Schema; five §9.3 parts; frozen schema ID; validation-failure rejection) — Evidence: test-scenario schema (P4.11)
- [ ] Pre-execution validation check specified (contract, I/O mapping, achievability; not-executed outcome; per-execution requirement) — Evidence: validation-check specification (P4.12)
- [ ] Stimulus model frozen (§9.3 example; time + assignments + optional condition; declared-signal and clock-domain rules; explicit ordering) — Evidence: stimulus section (P4.13)
- [ ] Expectation types frozen (three §9.3 examples with satisfied/violated/unevaluable semantics; clock-domain rule; closed-type rule) — Evidence: expectation-types section (P4.14)
- [ ] Cleanup/reset semantics frozen (§9.3 example; reset record; missing-declaration failure; backend-cannot-reset → UNSUPPORTED) — Evidence: reset section (P4.15)
- [ ] Clock domains frozen (`plc_cycles`, `monotonic_time`; `simulation_time` later with decision; named-task rule) — Evidence: clock-domains section (P4.16)
- [ ] Cycle-to-millisecond conversion prohibition recorded with the recorded-conversion exception and the evidence-recording requirement — Evidence: conversion rule (P4.17)
- [ ] Temporal-operator set frozen (six §5.5 operators; attribution flag; per-operator evaluation + clock semantics; closed set) — Evidence: operator set (P4.18)
- [ ] Property-monitor specification exists (limited engine; inputs/outputs/limits; four §5.5 example properties; recorded-trace-only rule) — Evidence: monitor specification (P4.19)
- [ ] Missing-timing-evidence rule exists (UNSUPPORTED vs INCONCLUSIVE choice; missing evidence named; tied to P3.24) — Evidence: missing-evidence rule (P4.20)

## Contracts in use

- [ ] DES contract-testing rules exist (allowed/forbidden coverage; named-state-machine requirement; blocked-while-undecided) — Evidence: DES testing rules (P4.21)
- [ ] Test-catalog versioning rules exist (immutable versions; (id, version, hash); catalog index; auto-derived-expectations prohibition) — Evidence: catalog rules (P4.22)
- [ ] Contract-engine boundary note exists (§6.2 definition + must-not; responsibilities; interfaces; no-execution/no-safety-logic rules) — Evidence: boundary note (P4.23)
- [ ] Contract-evaluation result mapping exists (all six §8.5 values; scope on every evaluation; violated-invariant reporting; contract-change invalidation) — Evidence: result mapping (P4.24)
- [ ] Frozen reference contract `cnc.load-handshake` v1 exists (or a blocked-contract record naming the blocking decision), validated against the frozen schema — Evidence: reference contract (P4.25)
- [ ] Handshake-variant modelling pattern exists (acknowledgement, retention, completion acknowledgement; per-request declarations; applied to the reference contract) — Evidence: modelling pattern (P4.26)
- [ ] §14.3 scenario map exists (all ten scenarios with contracts + test files, or recorded blocked with the blocking decision; §14.3 caveat stated) — Evidence: scenario map (P4.27)
- [ ] Contract/test change-handling rules exist (class-9 status; re-derivation, re-validation, invalidation; impact-report inclusion) — Evidence: change-handling rules (P4.28)
- [ ] Contract pre-execution validation check specified (per-target; not-used/UNSUPPORTED outcome; result in evidence) — Evidence: contract validation specification (P4.29)
- [ ] Contract traceability rules exist (§11.1 fields; contract-hash coverage; hash on every result; OQ-26 boundary) — Evidence: traceability rules (P4.30)
- [ ] Contract review gate specified (four freeze conditions; named reviewer sign-off; draft-vs-frozen rule; human-action requirement) — Evidence: review-gate specification (P4.31)
- [ ] P3.10 re-executed against the frozen P4.01 schema and P4.11 format: the re-executed record exists with its location and date, every Implements contract / Exercises / Asserts edge re-derived (none carried over from the §9.1/§9.3 sketches), and the Gate 2 PLACEHOLDER status recorded as cleared — Evidence: re-execution verification note (P4.33)

## Handover and gate

- [ ] Handover pack index lists every P4.01–P4.31 deliverable and the P4.33 verification note, each with location + status; Phase 5 entry condition stated; inherited open questions listed with owning phases; must-not-assume list present — Evidence: handover pack (P4.32)
- [ ] Exit-gate review held: versioned contracts and machine-readable tests exist for the CNC reference scenario (or are recorded blocked with named decisions); outcome (pass / pass with conditions / fail) recorded with conditions or blocking items; dissent recorded — Evidence: ______________________ (review record; NOT HELD at ledger creation — requires human reviewers)
