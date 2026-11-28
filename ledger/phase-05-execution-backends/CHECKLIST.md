# CHECKLIST — Phase 5: Execution Backends (Gate 3 exit gate, execution half)

Exit gate (system_design §16 Gate 3, weeks 7–8): *versioned contracts,
machine-readable tests, one runtime adapter, and the CNC machine-tending
reference scenario are defined; deliverable is executable regression tests
against a real supported program runtime.* This phase owns the execution
half; the contract half is Phase 4. If no actual PLC execution environment
can be obtained by Gate 0, the work is labelled a design/simulation
prototype, not a validated PLC regression-testing product (§16).

Each item needs **evidence** (a named artefact + location), not assertion.
Tick an item only when the evidence exists and is linked. All boxes are
unchecked (`- [ ]`) at creation.

## Adapter interface and capabilities

- [ ] Backend adapter-interface specification exists (twelve §10.1 operations with inputs/outputs/failure modes; not-every-operation rule; versioning rule) — Evidence: interface specification (P5.01)
- [ ] Capability-declaration table exists (eight §10.1 capabilities; declaration format; rejection rule; per-version re-verification) — Evidence: capability table (P5.02)
- [ ] Capability-mismatch rejection procedure exists (test-plan-time check; not-executed/UNSUPPORTED outcome; mismatch record; no silent substitution) — Evidence: rejection procedure (P5.03)

## Backend specifications

- [ ] Beremiz reference-backend specification exists (category-A purpose; verified properties + v1.6.2; operation/capability mapping; reference-vs-industrial distinction) — Evidence: Beremiz specification (P5.04)
- [ ] Beremiz result-labelling rule exists (per-result label; label alongside result in every report; extends to Spike C substitutes) — Evidence: labelling rule (P5.05)
- [ ] PLCSIM Advanced backend specification exists (category-B purpose; verified V8.0 bounds with Siemens IDs; V14–V21 qualifier; unverified earlier legs; operation/capability mapping) — Evidence: PLCSIM Advanced specification (P5.06)
- [ ] TIA Test Suite integration specification exists (Arrange–Wait–Assert for system test, AAA for application test; scenario mapping + result collection; V21/V8 bounds; integrate-don't-recreate) — Evidence: integration specification (P5.07)
- [ ] CODESYS Test Manager backend specification exists (verified CLI facts; `--runtest` invocation + report collection + exit code; version bounds; Professional Developer Edition licence; `--noUI` desktop-session caveat) — Evidence: CODESYS specification (P5.08)
- [ ] TwinCAT/TcUnit backend specification exists (community status; not a Beckhoff product; archived-runner fact; pin-or-alternative consequence; CI-path decision OPEN) — Evidence: TwinCAT specification (P5.09)
- [ ] No-interpreter rule exists (ADR-002, proposed; §10.3 rejection + alternative + value statement; enforcement) — Evidence: no-interpreter rule (P5.10)

## Runtime identity, doubles, boundary

- [ ] Runtime-identity record specification exists (nine §6.3 items; identity fields; per-run capture + manifest carriage; missing-identity → INCONCLUSIVE) — Evidence: identity specification (P5.11)
- [ ] Robot test-double specification exists (six §10.4 states; logical-states scope; transitions/responses; contract derivation) — Evidence: robot double specification (P5.12)
- [ ] CNC test-double specification exists (five §10.4 states; no-merge rule; transitions/responses; contract derivation) — Evidence: CNC double specification (P5.13)
- [ ] Simulation-boundary statement exists (§10.4 rule; out-of-scope physics list; out-of-scope recording; no physical-behaviour claims) — Evidence: boundary statement (P5.14)
- [ ] HIL-boundary statement exists (category-C definition; excluded from v0.1; four qualification prerequisites; communication-≠-safe rule) — Evidence: HIL boundary (P5.15)
- [ ] HIL prerequisite-requirements note exists (four §12.2 prerequisites; six §12.3 exclusions + ISO 10218-2:2025 rule; isolation rules; HIL OPEN/OQ-27) — Evidence: HIL prerequisites note (P5.16)

## Spikes and backend decision

- [ ] Spike A report exists (four §17 items with pass/fail/partial + versions; licensing facts; scored against P5.20 criteria; no winner declared) — Evidence: Spike A report (P5.17)
- [ ] Spike B report exists (four §17 items; `--runtest`/`--noUI` evidence + desktop-session requirement; licensing facts; scored; no winner) — Evidence: Spike B report (P5.18)
- [ ] Spike C report exists (repeatability, trace, I/O control, initialisation, limits; licensing/accessibility; scored; no winner; non-selection statement) — Evidence: Spike C report (P5.19)
- [ ] Spike comparison-criteria record exists (all eight §17 items; not-interchangeable rule; free-runtime warning; evidence-backed scoring) — Evidence: criteria record (P5.20)
- [ ] First-backend decision record exists (names the backend with criteria + evidence, or OPEN with owner + missing evidence; Gate 0/prototype rule; default-is-not-decision rule) — Evidence: decision record (P5.21)
- [ ] Per-backend coverage-source record exists (each backend: available with granularity + method, or UNVERIFIED; P5.02 updated; blocked-consequence stated) — Evidence: coverage record (P5.22)
- [ ] Gate 3 execution-half demonstration specification exists (scenarios + backend + contract + traces + results; prototype-labelling rule; reproducibility) — Evidence: demonstration specification (P5.23)

## Traces, lifecycle, licensing, isolation, results

- [ ] Trace-collection specification exists (nine §11.3 fields; §11.3 example; ordering + per-event domain; backend collection + NDJSON) — Evidence: trace specification (P5.24)
- [ ] Trace-provenance rule exists (no fabrication; per-event clock-source provenance; UNSUPPORTED consequence; example values flagged illustrative) — Evidence: provenance rule (P5.25)
- [ ] Execution-lifecycle specification exists (lifecycle order; deterministic initialisation; per-step failure handling; reset tie-in) — Evidence: lifecycle specification (P5.26)
- [ ] Per-backend deterministic-initialisation record exists (method + verification evidence per backend, or UNVERIFIED; INCONCLUSIVE consequence) — Evidence: initialisation record (P5.27)
- [ ] Per-backend licensing record exists (licence, CI-licence, redistribution, trial per backend; re-verification + no-unlicensed-CI rules) — Evidence: licensing record (P5.28)
- [ ] Backend version pins + re-verification rule exist (four verified versions with dates; UNVERIFIED items unpinned; run-time recording requirement) — Evidence: version pins (P5.29)
- [ ] Adapter-isolation and protocol specification exists (outside-the-core rule; JSON-RPC-over-stdio proposal; process isolation; OQ-17 OPEN) — Evidence: isolation specification (P5.30)
- [ ] Backend-failure result mapping exists (all six §8.5 values; failing step + backend on ERROR; omitted-not-passed rule; tied to P3.24) — Evidence: failure mapping (P5.31)

## Handover and gate

- [ ] Handover pack index lists every P5.01–P5.31 deliverable with location + status; next-phase entry condition stated; inherited open questions listed with owning phases; must-not-assume list present — Evidence: handover pack (P5.32)
- [ ] Exit-gate review held: executable regression tests exist against a real supported program runtime for the CNC reference scenario (or the work is recorded as a design/simulation prototype with the blocking decision named); outcome (pass / pass with conditions / fail) recorded with conditions or blocking items; dissent recorded — Evidence: ______________________ (review record; NOT HELD at ledger creation — requires human reviewers)
