# Ledger — Phase 8: Multiple Backends + Level 3 (Independent Evaluation)

| Field | Value |
|---|---|
| Phase | Phase 8 — Multiple backends + Level 3 integrated validation (Gate 5 evaluation owner, system_design §16 — executes the evaluation and assembles the RC; Phase 10 re-verifies and verdicts) |
| Foundation trace | system_design §10 (§10.1 adapter interface, §10.2 three backend categories, §10.3 no interpreter, §10.4 simulation boundary), §2 (Level 3), §16 Gate 5, §15 (§15.1 comparison groups, §15.2 metrics, §15.3 benchmark dataset, §15.4 success criteria), §17 (spikes A/B/C), §13.1 (adapter protocol); main.md §8, §9, §12; context 09, 13, 14 |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Simulation status | Level 3 is expanded through EXISTING simulation integrations (§2) — no Workcell CI simulator is built here. Hardware-in-the-loop is a later, separately qualified integration (§10.2), not a default. Nothing in this phase authorises field control, production connectivity, or any safety/certification claim (system_design §12.3, §18 ADR-011/ADR-012) |
| Authority | `docs/foundations/system_design.md` (§§1–20) is canonical and wins on any conflict; `docs/foundations/main.md` second; `docs/context/` v5 (FINALIZED 28 Nov 2026, no fresh independent review — re-verify versioned claims before acting) is working context only. This ledger adds no product promises |
| Spelling | "license" (US spelling); "acknowledgement" (noun) |

## How to use this ledger

- Every subtask has an ID (`P8.01`…`P8.33`), a foundation trace, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) at creation.
- The biggest unresolved decision (§20) is the first real PLC/toolchain target — it is NOT frozen here. Spikes A/B/C (§17) are evaluated, not assumed interchangeable; the winner is decided on measured import/execution/trace/licensing capability.
- Cross-references: Phase 8 consumes Phase 5 (adapter interface + first backend), Phase 6 (evidence bundle + comparisons + reproducibility), Phase 7 (CNC Level 1/2 baseline + mutation report). Do not duplicate those subtasks; reference their IDs. P8.32 hands over to Phase 9, which extends the Gate 5 evidence; Phase 10 re-verifies the evaluation and renders the go/no-go verdict — Phase 8 executes Gate 5, it does not close it.
- **Sequencing (v2, M-03):** work in dependency order, not ID order — P8.13 precedes P8.14; P8.18 needs P8.21; P8.19 needs P8.21/P8.23; P8.21 needs P8.23; P8.23 precedes P8.21; P8.27 needs the P8.28 draft report, and the final RC assembly (P8.33) follows P8.27 although it is numbered after the handover subtask P8.32 — P8.32 depends on P8.33.
- Hard rules: conservative fallback everywhere; partial run must never become an unqualified PASS (§8.5); results exactly `PASS` / `FAIL` / `INCONCLUSIVE` / `UNSUPPORTED` / `ERROR` / `CANCELLED`; no safety/certification claims; no universal vendor-neutrality claim (§1); a Beremiz result is never proof of Siemens/CODESYS/Beckhoff equivalence (§10.2); reduced test time never proves unselected tests safe (main.md §8); no "70% faster" or arbitrary speedup target (§15.4).

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person.

---

## P8.01 — Specify backend category A: the reference software runtime (Beremiz) — with the labelling rule

- **Objective:** Specify the category-A reference runtime adapter (Beremiz) and the rule that its results are labelled as results for that runtime only.
- **Foundation trace:** system_design §10.2 (category A); §10.1; context 09 (category A)
- **Inputs / prerequisites:** P5.01 (adapter interface); RESEARCH.md §1 (Beremiz, verified).
- **Steps:**
  1. Record the category-A purpose (§10.2): build and reproduce the test-orchestration architecture in an open environment.
  2. Record the candidate (Beremiz, v1.6.2 released 08 Nov 2026 per context 09 — re-verify at build time) and its properties (open-source IEC 61131-3 IDE/runtime, PLCopen TC6 XML storage, compiles to C then native code — RESEARCH.md §1).
  3. Specify the adapter against the §10.1 interface (P8.05–P8.06): which of the 12 operations Beremiz exposes, and which of the 8 capabilities it declares — verified by experiment, not assumed from documentation alone.
  4. State the labelling rule (§10.2): results are labelled as results for that runtime; they cannot be used as proof of Siemens, Beckhoff, or CODESYS runtime equivalence. Enforce the label in the Phase 6 manifest (runtime identity) and in every report.
  5. Record the licence note: Beremiz IDE is GPL, runtime LGPL (RESEARCH.md §1) — the Gate 5 licensing audit (P8.26) must cover it; no licence decision is made here (OQ-04).
- **Deliverable / output:** Category-A adapter specification + labelling rule.
- **Acceptance criteria / exit check:**
  - [ ] The category-A purpose and candidate are recorded with a re-verify-at-build-time version.
  - [ ] The 12 operations / 8 capabilities are specified from experiment, with gaps named.
  - [ ] The labelling rule is stated and enforced in manifest + reports.
  - [ ] The GPL/LGPL note is recorded for the P8.26 audit.
- **Owner role:** Platform engineering
- **Dependencies:** P5.01; RESEARCH.md §1
- **Verification method:** Capability experiment record vs the specification; grep a sample Beremiz bundle for the runtime label.
- **Risks / failure modes:** A Beremiz pass presented as a Siemens pass; a capability assumed from a README. Mitigation: the labelling rule + experiment-based capability declarations.

## P8.02 — Specify backend category B (Siemens): PLCSIM Advanced V8.0 / TIA Portal V21 adapter

- **Objective:** Specify the Siemens vendor-virtual-controller adapter against the §10.1 interface, on verified versions only.
- **Foundation trace:** system_design §10.2 (category B); §10.1; §17 Spike A; context 09
- **Inputs / prerequisites:** P5.01 (adapter interface); RESEARCH.md §2 (PLCSIM Advanced V8.0, verified).
- **Steps:**
  1. Record the verified facts: PLCSIM Advanced V8.0 (Siemens entry ID 109990051), TIA Portal projects V14–V21, CPU firmware V1.8–V4.1, S7-1200 G2 new in V8.0, 21-day trial licence (RESEARCH.md §2).
  2. Specify the adapter: project import via TIA Openness (Spike A scope: project import, PLC block identification, supported test-case handling, PLCSIM Advanced integration — §17), execution via PLCSIM Advanced, trace collection via its API, and the TIA Portal system-test interface (Arrange–Wait–Assert through OPC UA, §3.1) where it is the manufacturer's own interface.
  3. Declare capabilities by experiment (§10.1 table): `project_import`, `cycle_control`, `io_read_write`, `trace_collection`, `virtual_controller`, `system_test`, `coverage`, `reset` — each yes/no with the evidence (a run that exercised it).
  4. Record the pairing limit: V8.0 → V21 corroborated (Siemens ID 109997336); earlier pairing legs UNVERIFIED (context 09) — do not assert them.
  5. Record the access/licensing dependency: an authorised TIA environment is required (§17); without it, this adapter cannot be built or tested, and the gap is recorded, not worked around with an unlicensed copy.
- **Deliverable / output:** Siemens adapter specification + capability declarations.
- **Acceptance criteria / exit check:**
  - [ ] Versions are recorded as verified (entry 109990051); no earlier pairing leg is asserted.
  - [ ] Spike A scope items are each specified or marked untested.
  - [ ] All 8 capabilities are declared with experimental evidence.
  - [ ] The authorised-environment dependency is recorded.
- **Owner role:** Platform engineering + automation engineer
- **Dependencies:** P5.01; RESEARCH.md §2; Gate 0 authorised TIA environment
- **Verification method:** Capability experiment records; version check against Siemens entry 109990051.
- **Risks / failure modes:** An adapter specified from marketing pages; a trial licence expiring mid-evaluation with no record. Mitigation: experiment-based capabilities + the access dependency.

## P8.03 — Specify backend category B (CODESYS): runtime + Test Manager adapter (headless CI)

- **Objective:** Specify the CODESYS vendor-virtual-controller adapter, including its headless CI execution path.
- **Foundation trace:** system_design §10.2 (category B); §10.1; §17 Spike B; context 09
- **Inputs / prerequisites:** P5.01 (adapter interface); RESEARCH.md §3 (CODESYS Test Manager, verified).
- **Steps:**
  1. Record the verified facts: Test Manager CLI `--runtest` requires CODESYS V3.5 SP19 Patch 3+ and Test Manager 5.2.0.0+; `--noUI` requires V3.5 SP22+ and only with `--runtest`; reports as HTML and/or XML; exit code reports failures to the pipeline (RESEARCH.md §3).
  2. Specify the adapter: project handling + script execution via the `--runtest` CLI (repository location, script, version, report folder/format, progress channel), trace/report extraction from the XML/HTML reports, and the CODESYS runtime as the execution environment.
  3. Declare the 8 capabilities by experiment, including `coverage` (OQ-24: coverage availability/granularity varies by runtime — record exactly what CODESYS reports).
  4. Record the PLCopen XML limit (context 03, VERIFIED from CODESYS docs): "PLCopen XML defines a subset of the elements known in CODESYS. 100% compatibility is thus not guaranteed." — the adapter's supported subset is explicit (Phase 1/2 supported-subset work, referenced here).
  5. Record the access/licensing dependency: a CODESYS installation + Test Manager licence is required for the adapter; without it, record the gap.
- **Deliverable / output:** CODESYS adapter specification + capability declarations.
- **Acceptance criteria / exit check:**
  - [ ] CLI versions/requirements are recorded as verified (SP19 Patch 3+/5.2.0.0+; `--noUI` SP22+).
  - [ ] The `--runtest` invocation is specified with all options used.
  - [ ] All 8 capabilities are declared with experimental evidence.
  - [ ] The PLCopen XML subset limit is recorded.
  - [ ] The access/licensing dependency is recorded.
- **Owner role:** Platform engineering
- **Dependencies:** P5.01; RESEARCH.md §3; Gate 0 authorised CODESYS environment
- **Verification method:** CLI experiment records; version check against CODESYS help.
- **Risks / failure modes:** The old `--executecommand` syntax used where `--runtest` is required; a capability claimed without running it. Mitigation: the verified CLI spec + experiment-based declarations.

## P8.04 — Verification spike: backend category B (Beckhoff TwinCAT) — do not specify from memory

- **Objective:** Establish, by primary-source verification, what TwinCAT test tooling exists and whether a TwinCAT adapter is feasible — or record it as UNVERIFIED.
- **Foundation trace:** system_design §10.2 (category B: "Beckhoff TwinCAT with supported test tooling"); §17 (spikes); context 04/14 (OQ-13: TcUnit / PLCverif / iec-checker latest versions UNVERIFIED)
- **Inputs / prerequisites:** RESEARCH.md §6 (open verification tasks).
- **Steps:**
  1. Check, against Beckhoff's own documentation: the current TwinCAT version, the TcUnit version and its capabilities (unit testing for TwinCAT PLC), and the Automation Interface / test-execution route usable from CI.
  2. Check, against their own sources, the current versions of PLCverif and iec-checker (OQ-13) only insofar as they bear on a TwinCAT adapter (they are verification/static-analysis tools, not TwinCAT adapters — do not conflate them).
  3. Record the verdict per item (VERIFIED with URL + date, or UNVERIFIED) and, if VERIFIED, draft the TwinCAT adapter specification in the P8.02/P8.03 shape; if UNVERIFIED, record the adapter as not specifiable in this phase and name the owner + date for the re-check.
  4. State explicitly that TwinCAT is a candidate category-B backend, not a decided one (OQ-23); no Phase 8 benchmark may assume it.
- **Deliverable / output:** TwinCAT verification-spike record (+ draft adapter spec if VERIFIED).
- **Acceptance criteria / exit check:**
  - [ ] TwinCAT version, TcUnit version/capabilities, and the CI execution route each carry a VERIFIED or UNVERIFIED verdict with source + date.
  - [ ] PLCverif/iec-checker versions are checked or marked UNVERIFIED without conflation.
  - [ ] The adapter is specified (if VERIFIED) or recorded as not specifiable (if UNVERIFIED).
  - [ ] TwinCAT is labelled a candidate, not a decided backend.
- **Owner role:** Platform engineering
- **Dependencies:** None (verification spike — its only input is RESEARCH.md §6, a research note that exists at ledger creation, not a subtask output)
- **Verification method:** Inspect the spike record's sources (Beckhoff docs, TcUnit docs) — secondary summaries do not count as VERIFIED.
- **Risks / failure modes:** A TwinCAT adapter specified from a remembered TcUnit version; PLCverif cited as TwinCAT test tooling. Mitigation: the per-item verdict + the no-conflation rule.

## P8.05 — Freeze the backend capability-declaration matrix (§10.1, 8 capabilities)

- **Objective:** Freeze the rule that every backend declares its capabilities, and a test plan requiring an undeclared capability is rejected.
- **Foundation trace:** system_design §10.1 (capability table); context 09
- **Inputs / prerequisites:** P8.01–P8.04; P5.01 (adapter interface).
- **Steps:**
  1. Reproduce the §10.1 capability table: `project_import`, `cycle_control`, `io_read_write`, `trace_collection`, `virtual_controller`, `system_test`, `coverage`, `reset` — each with its §10.1 description.
  2. Require every backend (A, B, and later C) to publish a capability declaration (per capability: supported / not supported / partially supported with the limit stated) before any test plan may target it.
  3. State the rejection rule (§10.1): "We should reject a test plan requiring capabilities the backend does not have." The rejection is recorded in the run's evidence (Phase 6) as UNSUPPORTED, not as a silent skip.
  4. Require capability declarations to be versioned with the backend (a capability may change between backend versions; the declaration carries the backend version it was verified against).
  5. Cross-check the matrix against the Phase 7 needs (P7.21 `reset`, P7.19 `reset`, timing evidence for P7.13/P7.18) and list any Phase 7 test whose capability is undeclared on a given backend.
- **Deliverable / output:** Capability-declaration matrix + rejection rule.
- **Acceptance criteria / exit check:**
  - [ ] All 8 capabilities appear with §10.1 descriptions.
  - [ ] Per-backend declarations are required before test planning, versioned with the backend.
  - [ ] The rejection rule is stated with its UNSUPPORTED recording.
  - [ ] The Phase 7 cross-check lists capability gaps per backend.
- **Owner role:** Principal engineering
- **Dependencies:** P8.01–P8.04; P5.01
- **Verification method:** Inspect the matrix against §10.1; check a test plan against a backend missing a capability is rejected in a sample run.
- **Risks / failure modes:** A test plan executed on a backend that cannot reset, leaving state leaking between tests; a "partially supported" capability with no stated limit. Mitigation: the declaration-before-planning rule + versioning.

## P8.06 — Freeze the adapter interface: the 12 `ExecutionBackend` operations (§10.1)

- **Objective:** Freeze the strict adapter interface every backend implements, and record what "not every runtime exposes every operation" means in practice.
- **Foundation trace:** system_design §10.1; §13.1 (adapter protocol); context 09
- **Inputs / prerequisites:** P8.05; P5.01 (adapter interface).
- **Steps:**
  1. Reproduce the §10.1 operation list: `identify_runtime()`, `identify_project()`, `prepare_environment()`, `load_project()`, `reset_controller()`, `start_controller()`, `apply_input_stimulus()`, `execute_cycles()`, `read_process_state()`, `collect_runtime_trace()`, `stop_controller()`, `restore_environment()`.
  2. For each operation, record: required vs optional per backend category, its inputs/outputs in the adapter protocol (P8.07), and the failure mode if the runtime does not expose it (operation returns UNSUPPORTED for the affected tests — never a silent no-op that looks like success).
  3. State the §10.1 qualifier: "Not every runtime exposes every operation. Each backend must declare its capabilities." — the interface is strict (same operations, same names), the implementation is per-backend (operations may report unsupported).
  4. Require the adapter interface version to be recorded in every run's manifest (backend version field, Phase 6 P6.01).
- **Deliverable / output:** Adapter-interface specification (12 operations).
- **Acceptance criteria / exit check:**
  - [ ] All 12 operations appear with required/optional + I/O + failure mode.
  - [ ] An unexposed operation maps to UNSUPPORTED, never a silent no-op.
  - [ ] The strict-interface / per-backend-implementation distinction is stated.
  - [ ] The interface version is manifest-recorded.
- **Owner role:** Platform engineering
- **Dependencies:** P8.05; P5.01
- **Verification method:** Inspect the spec against §10.1; check an unsupported operation's failure mode in a sample run.
- **Risks / failure modes:** A backend that silently skips `reset_controller()` and contaminates the next test; two adapters naming the same operation differently. Mitigation: the strict names + the UNSUPPORTED failure mode.

## P8.07 — Specify the adapter protocol: versioned interface, JSON-RPC over stdio first (OQ-17)

- **Objective:** Specify the local process protocol between the Rust core and vendor-specific adapters, with a versioning policy.
- **Foundation trace:** system_design §13.1 (JSON-RPC over stdio proposed; versioned interface); context 06/14 (OQ-17: adapter-protocol versioning policy)
- **Inputs / prerequisites:** P8.06; context 06.
- **Steps:**
  1. Record the §13.1 proposal: a simple local process protocol such as JSON-RPC over standard input/output for the first release; a more elaborate RPC system only when there is a concrete requirement for it. Vendor-specific integrations stay outside the Rust core (e.g. Siemens TIA Portal Openness has its own environment/API/version constraints and must be an adapter process, not a core dependency).
  2. Define the versioning policy (OQ-17): the protocol carries a version; the core and each adapter declare the versions they speak; a mismatch is a startup ERROR (Phase 6 P6.16), never a silent fallback to an older interpretation.
  3. Define the message set minimally from P8.06 (one message per operation + capability declaration + error reporting), with JSON Schema validation (Phase 6 P6.24) on both sides.
  4. Record the policy as PROPOSED (the foundations propose, not freeze, JSON-RPC over stdio) and the trigger for revisiting it (a concrete requirement the simple protocol cannot meet, recorded with the requirement).
- **Deliverable / output:** Adapter-protocol specification + versioning policy.
- **Acceptance criteria / exit check:**
  - [ ] The JSON-RPC-over-stdio proposal + its "only when required" trigger are recorded as PROPOSED.
  - [ ] The version-mismatch → startup ERROR rule is stated.
  - [ ] The message set covers the 12 operations + capability declaration + errors.
  - [ ] The outside-the-core rule for vendor integrations is stated.
- **Owner role:** Platform engineering
- **Dependencies:** P8.06; context 06
- **Verification method:** Inspect the spec against §13.1; negative test: a version-mismatched adapter must fail at startup.
- **Risks / failure modes:** An adapter silently speaking an old protocol version; a vendor SDK linked into the core. Mitigation: the mismatch rule + the outside-the-core rule.

## P8.08 — Enforce the no-interpreter rule (ADR-002, §10.3) across all backends

- **Objective:** Make the architecture rejection — do not create a PLC interpreter — enforceable per backend, so no adapter smuggles one in.
- **Foundation trace:** system_design §10.3; §18 ADR-002; context 09 (Do not create a PLC interpreter)
- **Inputs / prerequisites:** P8.01–P8.04, P8.06.
- **Steps:**
  1. State the §10.3 rejection: do not create our own interpreter for IEC 61131-3 merely to support testing — an interpreter approximating vendor timers, task ordering, retained state, interrupts, and data types would be an additional semantic implementation requiring its own validation.
  2. State the §10.3 positive rule: parse supported source representations for analysis; use existing compilers/runtimes for actual execution; use model-based test doubles for external equipment; record runtime identity + semantics profile; treat unsupported constructs conservatively.
  3. Define the enforcement check per backend: the adapter must name the existing compiler/runtime it invokes (with version) for every execution; any execution path that interprets PLC source in Workcell CI code is a violation, recorded as a finding against the adapter.
  4. Record the Dantas consequence (context 09): front-ends accept different serialisations and timer semantics vary, so a universal intermediate language cannot be assumed semantics-preserving — the no-interpreter rule is the consequence.
  5. Cite ADR-002 as PROPOSED (context 14), not accepted.
- **Deliverable / output:** No-interpreter enforcement note, referenced from every adapter spec.
- **Acceptance criteria / exit check:**
  - [ ] The §10.3 rejection + positive rule are stated.
  - [ ] The per-backend enforcement check (name the runtime invoked) is defined.
  - [ ] The Dantas consequence is recorded.
  - [ ] ADR-002 is cited as PROPOSED.
- **Owner role:** Principal engineering
- **Dependencies:** P8.01–P8.04, P8.06
- **Verification method:** Inspect each adapter spec for the named runtime per execution path; grep for an interpreter component — zero hits.
- **Risks / failure modes:** A "small" ST evaluator added for convenience that becomes the de-facto execution semantics. Mitigation: the per-backend check is part of adapter acceptance.

## P8.09 — Record runtime identity + semantics profile per run (§10.3)

- **Objective:** Specify exactly what runtime identity and semantics profile each run records, so cross-backend comparisons are honest.
- **Foundation trace:** system_design §10.3; §11.1 (runtime identity, toolchain identity); context 09
- **Inputs / prerequisites:** P8.01–P8.04, P8.06; P6.01 (Phase 6 manifest).
- **Steps:**
  1. Define the runtime-identity record: runtime name + version, engineering-tool version, compiler version, backend/adapter version, protocol version (P8.07), and the project/profile it executed.
  2. Define the semantics profile: the supported language subset, task model (cyclic/event/interrupt as the runtime documents it — the §6.3/§9.4 task sentences are UNVERIFIED, OQ-09, so profile claims must cite the vendor's own documentation, not the foundations), timer semantics, retained-state handling, and known deviations from the IEC 61131-3 text.
  3. Require the profile to travel in the manifest (Phase 6) so a Phase 7/8 run can be re-identified exactly.
  4. Require a profile change (new runtime version, new task model) to invalidate comparability with earlier runs: the regression comparison (Phase 6 P6.19) must record the profile change, not compare across it silently.
- **Deliverable / output:** Runtime-identity + semantics-profile record format.
- **Acceptance criteria / exit check:**
  - [ ] The identity fields and the profile fields are both defined.
  - [ ] Profile claims cite vendor documentation (OQ-09 noted for the §6.3/§9.4 sentences).
  - [ ] The profile is manifest-recorded.
  - [ ] A profile change invalidates silent comparability (recorded in the comparison).
- **Owner role:** Platform engineering
- **Dependencies:** P8.01–P8.04, P8.06; P6.01
- **Verification method:** Inspect a sample manifest for the identity + profile fields; check a profile-change run flags incomparability.
- **Risks / failure modes:** Two runs compared as "same backend" across a runtime upgrade; timer semantics assumed from the IEC text. Mitigation: the profile record + the comparability rule.

## P8.10 — Build the backend conformance suite: same tests, labelled results, per backend

- **Objective:** Specify one conformance suite run unchanged on every backend, so backends are compared on identical work.
- **Foundation trace:** system_design §10.1–§10.2; §16 Gate 5 (audits); §15.1
- **Inputs / prerequisites:** P8.01–P8.06, P8.09; P7.10–P7.19 (Phase 7 scenarios) + P7.21 (Level 1 tests).
- **Steps:**
  1. Define the suite: the Phase 7 CNC scenarios (P7.10–P7.19) + Level 1 tests (P7.21) as the conformance set, each with its contract version, so every backend runs the same tests against the same definitions.
  2. Require per-backend execution with per-backend bundles (Phase 6), each labelled with its runtime identity + semantics profile (P8.09).
  3. Define the conformance verdict per backend per test: PASS/FAIL/INCONCLUSIVE/UNSUPPORTED/ERROR/CANCELLED (§8.5) — a backend that cannot run a test reports UNSUPPORTED with the missing capability (P8.05), never a skip.
  4. Require the suite report to show the per-backend matrix (tests × backends) with no aggregation that hides a backend's UNSUPPORTED cells.
  5. State the non-goal: conformance here means "this backend runs these tests with these results" — it does not certify the backend, and it does not establish cross-backend equivalence.
- **Deliverable / output:** Conformance-suite specification + matrix report format.
- **Acceptance criteria / exit check:**
  - [ ] The suite is defined (Phase 7 tests + contract versions).
  - [ ] Per-backend bundles exist, labelled with runtime identity + profile.
  - [ ] UNSUPPORTED is used for missing capabilities, never a silent skip.
  - [ ] The matrix shows every cell; no hiding aggregation.
  - [ ] The non-certification, non-equivalence limits are stated.
- **Owner role:** Principal engineering
- **Dependencies:** P8.01–P8.06, P8.09; P7.10–P7.19, P7.21
- **Verification method:** Matrix completeness check (tests × backends, no empty cells without a verdict); P6.31 per bundle.
- **Risks / failure modes:** A backend's failures hidden by averaging across backends; a skipped test counted as passed. Mitigation: the full matrix + the UNSUPPORTED rule.

## P8.11 — Specify cross-backend result comparison — and its limits

- **Objective:** Specify how results from different backends are compared, and prohibit the comparison the foundations forbid.
- **Foundation trace:** system_design §10.2; §11.4 (regression comparison); §15.1
- **Inputs / prerequisites:** P8.09, P8.10; P6.18–P6.20 (Phase 6 comparisons).
- **Steps:**
  1. Define the legitimate comparisons: same test, same contract version, different backends — differences listed per test/per assertion, with each side's runtime identity + semantics profile cited.
  2. Prohibit the forbidden inference: a Beremiz result is never proof of Siemens/CODESYS/Beckhoff equivalence (§10.2); a difference between backends is a finding (different semantics? different capability? a defect in one adapter?), never an automatic verdict against either side.
  3. Require differences to be dispositioned per case: explained by a documented semantics difference (profile, P8.09), by a capability gap (P8.05), by an adapter defect, or unexplained (recorded as unexplained, P6.20 rule).
  4. Require the comparison report to carry the per-backend scope (§8.5) for each side, so a partial run on one backend is never compared as if full.
- **Deliverable / output:** Cross-backend comparison procedure.
- **Acceptance criteria / exit check:**
  - [ ] Legitimate comparisons are defined (same test/contract, profiles cited).
  - [ ] The Beremiz-equivalence prohibition is stated.
  - [ ] Differences have the four disposition cases.
  - [ ] Per-backend scope is carried in the comparison.
- **Owner role:** Principal engineering
- **Dependencies:** P8.09, P8.10; P6.18–P6.20
- **Verification method:** Apply to a sample two-backend matrix; check dispositions exist for every difference.
- **Risks / failure modes:** "It passes on Beremiz, so it passes on Siemens" in a report; an unexplained difference waved through. Mitigation: the prohibition + the disposition rule.

## P8.12 — Specify hardware-in-the-loop (category C) as a separately qualified integration only

- **Objective:** Specify the HIL boundary so no Phase 8 work assumes HIL evidence is available by default.
- **Foundation trace:** system_design §10.2 (category C); §12.1–§12.2 (HIL qualification); context 09/11 (OQ-27: HIL/"qualified" procedure)
- **Inputs / prerequisites:** P8.01–P8.06; context 11.
- **Steps:**
  1. Record the §10.2 rule: HIL is a later, separately qualified integration; it can provide evidence involving real hardware, but only in an isolated test environment with appropriate human controls, access restrictions, and physical safeguards.
  2. Record the §12.2 rule: the tool must not assume it can safely operate physical equipment merely because it can establish communication; HIL needs a separate deployment qualification, physical safety assessment, human authorization, and isolation procedure.
  3. Define the qualification gate (OQ-27): no HIL run is planned in this phase; the qualification procedure/checklist itself is the deliverable here (what must be evidenced before any HIL run: isolation, safeguards, human authorization, access restrictions), or it is recorded as OPEN with owner/venue/date.
  4. Prohibit any Phase 8 claim from citing HIL evidence (none exists in this phase) and any CI path from reaching physical equipment (§12.1).
- **Deliverable / output:** HIL qualification-gate note (procedure/checklist, or OPEN record).
- **Acceptance criteria / exit check:**
  - [ ] The separately-qualified rule and the §12.2 no-assumption rule are stated.
  - [ ] The qualification checklist exists (or is OPEN with owner/venue/date).
  - [ ] No Phase 8 claim cites HIL evidence; no CI path reaches hardware.
- **Owner role:** Security + principal engineering
- **Dependencies:** P8.01–P8.06; context 11
- **Verification method:** Inspect the note against §10.2/§12.2; grep Phase 8 artefacts for HIL evidence claims — zero hits.
- **Risks / failure modes:** A live PLC treated as "just another backend"; communication with hardware mistaken for permission to operate it. Mitigation: the qualification gate + the prohibition.

## P8.13 — Define Level 3: integrated system validation via existing simulation (§2)

- **Objective:** Define what Level 3 means for Workcell CI and what it explicitly does not mean, so the phase cannot drift into building a simulator.
- **Foundation trace:** system_design §2 (Level 3); §10.4; §14; main.md §6 (exclusions)
- **Inputs / prerequisites:** P7.30 (Level 2/3 boundary).
- **Steps:**
  1. Record the §2 definition: Level 3 asks whether the complete robot cell behaves correctly under defined operating scenarios — production cycles, device failures, delayed responses, process interruptions.
  2. Record the §2 expansion rule: Level 3 is expanded through existing simulation integrations — not by Workcell CI implementing robot kinematics or physics (§10.4) and not by building a custom 3D simulator (main.md §6 exclusion).
  3. Define the Level 3 test unit: a defined operating scenario executed with the PLC program in its supported runtime + the external devices represented by an existing simulation (evaluated in P8.14, after this definition) or by the §10.4 test doubles where the scenario needs only logical states.
  4. State the boundary with Level 2: Level 2 tests PLC↔robot agreement on the protocol; Level 3 tests the complete cell's behaviour under the scenario — a Level 3 pass does not subsume Level 2 evidence, and vice versa.
  5. Require every Level 3 scenario to name the simulation (or double) it ran against, with version, so the result is reproducible (Phase 6 P6.29).
  6. Record the sequencing: this definition is written from §2 first; the P8.14 evaluation may refine it afterwards (record refinements, do not treat the first definition as final) — P8.13 does not depend on P8.14.
- **Deliverable / output:** Level 3 definition note.
- **Acceptance criteria / exit check:**
  - [ ] The §2 definition + the four example scenario classes are recorded.
  - [ ] The existing-simulation rule and the two exclusions are stated.
  - [ ] The Level 3 test unit and the L2/L3 boundary are defined.
  - [ ] Every Level 3 scenario names its simulation + version.
- **Owner role:** Principal engineering
- **Dependencies:** P7.30
- **Sequencing (v2, M-03):** complete this subtask before P8.14; P8.14 evaluates against this definition. Work in dependency order, not ID order.
- **Verification method:** Inspect the note against §2/§10.4/main.md §6; check a sample Level 3 scenario names its simulation.
- **Risks / failure modes:** Level 3 quietly becoming a Workcell CI physics engine; a Level 3 result cited without naming the simulation. Mitigation: the definition + the naming rule.

## P8.14 — Evaluate existing simulation integrations for Level 3 (spike — do not build a simulator)

- **Objective:** Evaluate the existing simulation tools as Level 3 integrations and recommend (or defer) one — without building any simulation capability.
- **Foundation trace:** system_design §2; §10.4; §3.1 (Visual Components, SIMIT, iPhysics); main.md §5
- **Inputs / prerequisites:** P8.13; RESEARCH.md §4–§5 (Visual Components, SIMIT).
- **Steps:**
  1. Evaluate, against primary vendor sources, at least: Visual Components (5.1 — PLC connectivity incl. OPC UA, Beckhoff ADS, Siemens S7/PLCSIM Advanced, Allen-Bradley; RESEARCH.md §4), Siemens SIMIT (virtual commissioning, controller coupling — RESEARCH.md §5), and Machineering iPhysics (multi-environment virtual commissioning — UNVERIFIED in this pass, RESEARCH.md §6).
  2. Score each on the Level 3 criteria: PLC connectivity to the supported backends (P8.01–P8.04), discrete-event/logical I/O exchange (not just 3D rendering), deterministic/repeatable scenario execution, trace export usable as Phase 6 evidence, licensing/redistribution, and contributor accessibility.
  3. Record the verdict per tool (suitable / unsuitable with reason / UNVERIFIED) and recommend at most one integration target for the first Level 3 scenarios — or record the recommendation as deferred with owner/venue/date.
  4. State the non-build rule: the evaluation produces a recommendation + an adapter specification (P8.15), never a Workcell CI simulator, kinematics model, or physics engine.
- **Deliverable / output:** Simulation-evaluation record.
- **Acceptance criteria / exit check:**
  - [ ] At least the three tools are evaluated against primary sources (or marked UNVERIFIED).
  - [ ] The six Level 3 criteria are scored per tool.
  - [ ] A single recommendation (or a deferred record) exists.
  - [ ] The non-build rule is stated.
- **Owner role:** Principal engineering + platform engineering
- **Dependencies:** P8.13; RESEARCH.md §4–§6
- **Verification method:** Inspect the evaluation's sources (vendor docs, not summaries); check no simulator code/design is produced.
- **Risks / failure modes:** Choosing a simulator for its 3D rendering rather than its PLC/trace integration; building a physics model because "the evaluation needs a demo". Mitigation: the criteria + the non-build rule.

## P8.15 — Specify the Level 3 simulation adapter (integration, not implementation)

- **Objective:** Specify the adapter that connects a chosen existing simulation to the §10.1 execution architecture, reusing the adapter interface.
- **Foundation trace:** system_design §10.1; §10.4; §13.1; §2
- **Inputs / prerequisites:** P8.13, P8.14 (recommendation); P8.05–P8.07.
- **Steps:**
  1. Specify the adapter in the P8.06 shape: which of the 12 operations the simulation supports (stimulus via its I/O exchange, state observation, trace export), and which it does not (the PLC program still executes in its supported runtime — the simulation never executes PLC logic).
  2. Declare the simulation's capabilities in the P8.05 matrix (added rows for the simulation: scenario control, trace export, determinism/repeatability) with experimental evidence.
  3. Define the evidence flow: simulation traces become Phase 6 trace files (P6.10) with their timing provenance (P6.11) and the `simulation_time` clock domain (P8.16); simulation identity + version go in the manifest (P8.09 pattern).
  4. If P8.14 deferred the recommendation, record this subtask BLOCKED on P8.14 — do not specify an adapter for an unevaluated tool.
- **Deliverable / output:** Level 3 simulation-adapter specification, or a BLOCKED record naming P8.14.
- **Acceptance criteria / exit check:**
  - [ ] The adapter is specified in the §10.1 shape (or BLOCKED on P8.14).
  - [ ] The PLC-executes-in-its-runtime rule is stated.
  - [ ] Simulation capabilities are declared with evidence.
  - [ ] The evidence flow to Phase 6 traces is defined.
- **Owner role:** Platform engineering
- **Dependencies:** P8.13, P8.14 (BLOCKING if deferred), P8.05–P8.07
- **Verification method:** Inspect the spec against §10.1/§10.4; check the PLC-execution rule.
- **Risks / failure modes:** The simulation executing PLC logic (a hidden interpreter); an adapter specified for a tool nobody evaluated. Mitigation: the execution rule + the P8.14 block.

## P8.16 — Add the `simulation_time` clock domain for Level 3 (§9.4, later addition)

- **Objective:** Define `simulation_time` as the third clock domain for Level 3 runs, with the same no-silent-conversion discipline as the other two.
- **Foundation trace:** system_design §9.4 ("A third domain can be added later: `simulation_time`"); §18 ADR-007; context 08
- **Inputs / prerequisites:** P8.13, P8.15; P7.08 (clock-domain rules).
- **Steps:**
  1. Define `simulation_time`: time in a virtual plant/simulation environment, as reported by the simulation (P8.15), with the simulation's time model recorded (fixed-step? event-driven? scaled?).
  2. Extend the P7.08 rules: every Level 3 test names its clock domain (`plc_cycles`, `monotonic_time`, or `simulation_time`) + the runtime/simulation profile; never silently convert between domains (in particular, never convert `simulation_time` to wall-clock or to PLC cycles).
  3. Require the manifest clock profile (Phase 6) to record which domain each Level 3 assertion was evaluated in.
  4. Define the failure mode: if the simulation cannot supply the timing evidence a property needs, the result is UNSUPPORTED/INCONCLUSIVE, not a pass.
- **Deliverable / output:** `simulation_time` domain note (amendment to the P7.08 clock rules).
- **Acceptance criteria / exit check:**
  - [ ] `simulation_time` is defined with the simulation's time model recorded.
  - [ ] The no-silent-conversion rule covers all three domains.
  - [ ] Every Level 3 test names its domain + profile.
  - [ ] Missing timing evidence maps to UNSUPPORTED/INCONCLUSIVE.
- **Owner role:** Principal engineering
- **Dependencies:** P8.13, P8.15; P7.08
- **Verification method:** Inspect the note against §9.4/ADR-007; check a sample Level 3 scenario names its domain.
- **Risks / failure modes:** Simulation time read as wall-clock; a scaled-time simulation reported as real-time evidence. Mitigation: the time-model record + the conversion ban.

## P8.17 — Define the Level 3 scenario set: production cycles, failures, delays, interruptions

- **Objective:** Specify the Level 3 scenario set (one per §2 class) executed through the simulation adapter, each with its own bundle.
- **Foundation trace:** system_design §2 (Level 3 examples); §14.3 (scenario pattern); §9.3 (format)
- **Inputs / prerequisites:** P8.13, P8.15, P8.16; P7.10–P7.19, P7.22 (Phase 7 scenarios as the Level 2 baseline).
- **Steps:**
  1. Define one scenario per §2 class, in the P7.09 format: (a) production cycle (a complete production run through the simulated cell); (b) device failure (a simulated device failure during a cycle); (c) delayed response (a delayed simulated response against the timing contract); (d) process interruption (an interruption mid-cycle and the defined recovery).
  2. Require each scenario to state what it adds beyond Level 2: the complete-cell behaviour under the scenario, not just the protocol agreement (P8.13 boundary).
  3. Require each scenario to name its simulation + version (P8.13), clock domain (P8.16), and contract version.
  4. Execute through the P8.15 adapter (or record BLOCKED on P8.14/P8.15); collect Phase 6 bundles; evaluate per Phase 6.
  5. Record the limit: Level 3 scenarios validate the defined operating scenarios only — they do not validate every physical characteristic of an industrial cell (§2).
- **Deliverable / output:** Level 3 scenario set + executed run bundles (run IDs recorded).
- **Acceptance criteria / exit check:**
  - [ ] All four §2 classes have a scenario in the P7.09 format.
  - [ ] Each scenario states its beyond-Level-2 content.
  - [ ] Simulation + version, clock domain, and contract version are named per scenario.
  - [ ] Bundles pass P6.31 (if executed) or the scenarios are BLOCKED on P8.14/P8.15.
  - [ ] The defined-scenarios-only limit is stated.
- **Owner role:** Automation engineer + platform engineering
- **Dependencies:** P8.13, P8.15, P8.16; P7.10–P7.19, P7.22
- **Verification method:** Scenario inventory vs §2 classes; P6.31 per bundle.
- **Risks / failure modes:** A Level 3 scenario that merely repeats a Level 2 protocol check; a scenario run against an unnamed simulation. Mitigation: the beyond-Level-2 statement + the naming rule.

## P8.18 — Run the Gate 5 baseline comparisons: strategies A/B/C/D (§15.1)

- **Objective:** Run every benchmark comparison across the four §15.1 strategies on the same corpus, backend, and conditions.
- **Foundation trace:** system_design §15.1; §16 Gate 5; context 13
- **Inputs / prerequisites:** P8.21 (corpus — BLOCKING), P8.10 (conformance suite), P3.21, P3.22 (selection modes, fallback — Phase 3 outputs, not Phase 4), P6.08 (selection artifact), P6.31 (bundles).
- **Steps:**
  1. Define the four strategies exactly as §15.1: A. Full suite (execute all existing tests); B. Random selection (a comparable number of tests, randomly); C. Dependency-based selection (through the computed dependency graph); D. Proposed Workcell CI selection (dependency analysis + external interfaces + configuration + conservative fallback).
  2. Require all four to run on the same benchmark corpus (P8.21), the same execution backend, and under equivalent execution conditions — otherwise the comparison is invalid (cf. §15.2 R_T rule).
  3. Record, per strategy, the selection produced (test list + scope, Phase 6 P6.08) and the executed bundle (Phase 6), so the comparison is reproducible from the bundles alone.
  4. Optionally add the search-based selector comparison (§15.1: "where useful… using the 2023 PLC study as a methodological reference") — record it as optional, and do not present it as a Workcell CI strategy.
  5. State the design warning (§15, opening): a selection system can accidentally appear effective because the generated tests are weak or the injected mutations do not represent meaningful failures — independent evaluation is required, and this comparison is that evaluation.
  6. Record the reuse rule for Phase 9: Phase 9 extends this harness with group E only (P9.11) and does not rebuild groups A–D.
- **Deliverable / output:** Four-strategy comparison runs + per-strategy bundles + the Phase 9 reuse rule (P9.11 extends with group E only).
- **Acceptance criteria / exit check:**
  - [ ] All four strategies are defined per §15.1.
  - [ ] Same corpus, backend, and conditions are enforced and recorded.
  - [ ] Per-strategy selections + bundles exist.
  - [ ] The optional search-based comparison is labelled optional.
  - [ ] The §15 warning is recorded.
- **Owner role:** Principal engineering
- **Dependencies:** P8.21 (BLOCKING), P8.10; P3.21, P3.22; P6.08, P6.31
- **Sequencing (v2, M-03):** complete P8.21 (corpus, BLOCKING) before this subtask; work in dependency order, not ID order.
- **Verification method:** Corpus/backend/conditions equality check across the four bundles; selection-list inspection.
- **Risks / failure modes:** Strategies run on different corpora and compared as if equivalent; a weak test suite making every strategy look good. Mitigation: the equality rule + the §15 warning.

## P8.19 — Define and compute the formal metrics R_T, D_M, P_S, R_S (§15.2) — with the D_M zero-denominator rule (OQ-32)

- **Objective:** Define the four formal metrics exactly as §15.2 does, compute them from the P8.18 runs, and handle the zero-denominator case explicitly.
- **Foundation trace:** system_design §15.2; context 13 (FLAG — D_M undefined if the full suite detects zero mutants; OQ-32); context 14 (OQ-32)
- **Inputs / prerequisites:** P8.18; P8.21 (ground truth, P8.23).
- **Steps:**
  1. Define R_T = 1 − (T_selected / T_full), both times measured on the same execution backend under equivalent conditions (§15.2).
  2. Define D_M = M_detected_by_selected_suite / M_detected_by_full_suite, with the §15.2 caveat: it does not prove either suite detects all possible defects.
  3. Adopt the D_M zero-denominator rule (OQ-32): if the full suite detects zero mutants, D_M is UNDEFINED — report it as undefined with the full-suite detection count (0) shown; never report it as 1 or 0, and never claim retention where the full suite itself detected nothing.
  4. Define P_S = TP/(TP+FP) and R_S = TP/(TP+FN), with labels from the independently established relevance set (P8.23) — never from labels generated by the selector under test (§15.2).
  5. Compute all four from the P8.18 bundles and record them in the benchmark report (P8.28 draft report; carried into the final pack P8.33) with the corpus, backend, and conditions cited.
  6. Record the reuse rule for Phase 9: P9.12 implements these definitions (it does not redefine the metrics).
- **Deliverable / output:** Metric definitions + computed values in the benchmark report + the Phase 9 reuse rule (P9.12 implements these definitions).
- **Acceptance criteria / exit check:**
  - [ ] All four formulas are reproduced with their §15.2 conditions/caveats.
  - [ ] The D_M undefined rule (with the count shown) is adopted.
  - [ ] P_S/R_S labels come from the independent relevance set.
  - [ ] Values are computed from the P8.18 bundles with corpus/backend/conditions cited.
- **Owner role:** Principal engineering
- **Dependencies:** P8.18; P8.21, P8.23
- **Sequencing (v2, M-03):** complete P8.21 and P8.23 before this subtask (corpus and ground truth are numbered later); work in dependency order, not ID order.
- **Verification method:** Recompute from the bundles; check the zero-denominator case is handled (or recorded as not-arisen, with the count shown).
- **Risks / failure modes:** D_M reported as 1 when the denominator is zero; precision/recall computed from the selector's own labels (circular). Mitigation: the undefined rule + the independent-labels rule.

## P8.20 — Measure the seven additional §15.2 quantities + reconcile with main.md §8 (OQ-33)

- **Objective:** Measure the seven additional §15.2 quantities and reconcile them with main.md's seven metrics, without equating quantities that differ.
- **Foundation trace:** system_design §15.2; main.md §8; context 13 (Metrics difference — RECORDED, NOT EQUATED); context 14 (OQ-33)
- **Inputs / prerequisites:** P8.18, P8.19.
- **Steps:**
  1. Measure the seven §15.2 additional quantities: change-impact analysis time; dependency-resolution coverage; unsupported-feature detection; false test omissions; test runtime overhead; repeatability across multiple executions; mutation detection across different change classes.
  2. Record main.md §8's seven metrics (test execution time; fault-detection recall; mutation score; change-impact precision; change-impact recall; analysis overhead; reproducibility) alongside them.
  3. Record the non-equation (context 13): do NOT equate main.md's change-impact precision/recall with §15.2's selection precision/recall (P_S/R_S) — different quantities, different denominators, different ground-truth requirements. Use the §15.2 definitions for any benchmark.
  4. Produce the reconciliation table (OQ-33): per main.md metric, the §15.2 quantity (or quantities) that corresponds, or "no §15.2 equivalent — reported separately", with the definition used for each reported number.
  5. Record all values in the benchmark report (P8.28 draft report; carried into the final pack P8.33) with the reconciliation table attached.
- **Deliverable / output:** Additional-metrics values + reconciliation table.
- **Acceptance criteria / exit check:**
  - [ ] All seven §15.2 quantities are measured (or recorded as not measurable, with reason).
  - [ ] All seven main.md metrics are listed.
  - [ ] The non-equation is stated.
  - [ ] The reconciliation table covers every main.md metric.
- **Owner role:** Principal engineering
- **Dependencies:** P8.18, P8.19
- **Verification method:** Inspect the table against §15.2/main.md §8 and context 13; recompute one value per quantity from the bundles.
- **Risks / failure modes:** Two different precisions reported as one number; a main.md metric silently dropped. Mitigation: the reconciliation table is required, not advisory.

## P8.21 — Create the controlled revision-pair benchmark corpus (§15.3) (OQ-31)

- **Objective:** Create the controlled revision-pair benchmark corpus v1 the metrics depend on — because the §15.4 targets cannot be evaluated until it exists.
- **Foundation trace:** system_design §15.3; context 13 (FLAG — §15.4 targets presuppose a corpus §15.3 says must still be created); context 14 (OQ-31)
- **Inputs / prerequisites:** P2.09, P2.22 (snapshots — Phase 2 outputs; no Phase 1 subtask produces snapshots); Phase 7 CNC project (as the first corpus project, if the representative project exists — P7.27); P8.23 (ground-truth method).
- **Steps:**
  1. Record the §15.3 layout per revision pair: `baseline/` (plc-project, contracts, tests, environment-profile) and `revision-001/` / `revision-002/` (changed-project, `expected-impact.json`, `mutations.json`).
  2. Ensure each pair has the seven §15.3 requirements: (1) known original program; (2) controlled modification; (3) independently reviewed expected behaviour change; (4) test suite; (5) known mutations; (6) execution environment + runtime profile; (7) ground-truth records + the method used to establish them.
  3. Record who creates the corpus and against which runtime(s) (OQ-31) — owner, venue, date; the corpus is a deliverable with an owner, not an assumption.
  4. Record the sequencing rule (context 13 FLAG): corpus creation precedes all metric reporting (P8.18–P8.20); no metric target is reported as if a corpus already existed.
  5. Version and hash the corpus (Phase 6) so benchmark runs are reproducible from it.
  6. Record the reuse rule for Phase 9: P9.14 builds the corpus builder on this corpus v1 (same §15.3 layout, same seven elements), and P9.15 adds run #1 to it — Phase 9 does not rebuild the corpus.
- **Deliverable / output:** Benchmark corpus v1 (revision pairs) + corpus-creation record + the Phase 9 reuse rule (P9.14 builder on corpus v1; P9.15 run #1).
- **Acceptance criteria / exit check:**
  - [ ] The §15.3 layout is followed per pair.
  - [ ] All seven per-pair requirements are met (or the pair is marked incomplete).
  - [ ] The creator + runtime(s) are recorded (OQ-31).
  - [ ] The corpus-precedes-metrics rule is stated and enforced (P8.18 is blocked on this subtask).
  - [ ] The corpus is versioned + hashed.
- **Owner role:** Principal engineering + automation engineer
- **Dependencies:** P2.09, P2.22; P7.27; P8.23
- **Sequencing (v2, M-03):** complete P8.23 before this subtask (the ground-truth method is numbered later); work in dependency order, not ID order.
- **Verification method:** Per-pair checklist against the seven requirements; hash verification.
- **Risks / failure modes:** Metrics reported against an ad-hoc project pair with no ground truth; a corpus with no owner that nobody maintains. Mitigation: the seven-requirement gate + the owner record.

## P8.22 — Use the Dantas et al. 2026 benchmark ONLY as parser/import/verification conformance input (not as a selection benchmark)

- **Objective:** Pin the Dantas benchmark correctly and prohibit its misuse as a regression-selection benchmark.
- **Foundation trace:** system_design §15.3; context 05/13; context 14 (OQ-15)
- **Inputs / prerequisites:** RESEARCH.md §7 (Dantas, verified); P8.21.
- **Steps:**
  1. Record the verified facts: Dantas, Cordeiro & Junior (2026), 50 programs, 83 variants, ST + LD representations, known verification properties, recorded ground truth (arXiv version; Zenodo has since grown — RESEARCH.md §7).
  2. Pin, before use, the arXiv identifier (arXiv:2609.18994) AND a specific Zenodo release (OQ-15) — record both; do not use an unpinned "latest".
  3. State the §15.3 use: parser, import, and verification conformance input — and the §15.3 caveat: it is NOT a ready-made benchmark for the regression-selection algorithm (the design's caveat is sound, context 13).
  4. Prohibit reporting Dantas results as selection-benchmark results (no R_T/D_M/P_S/R_S computed on Dantas and presented as selection evidence).
- **Deliverable / output:** Dantas pinning + use-limitation note.
- **Acceptance criteria / exit check:**
  - [ ] The 50-program/83-variant facts are recorded with their source.
  - [ ] arXiv + a specific Zenodo release are both pinned.
  - [ ] The conformance-only use and the not-a-selection-benchmark caveat are stated.
  - [ ] The prohibition on Dantas-based selection metrics is stated.
- **Owner role:** Principal engineering
- **Dependencies:** RESEARCH.md §7; P8.21
- **Verification method:** Check the pin against arXiv:2609.18994 and the named Zenodo release.
- **Risks / failure modes:** Dantas cited as the selection benchmark (inflating the evidence); an unpinned Zenodo "latest" that moves under the results. Mitigation: the pin + the use limitation.

## P8.23 — Establish ground truth by construction, fault injection, or audited cross-tool consensus (never from the selector)

- **Objective:** Freeze the ground-truth method for the corpus so P_S/R_S labels are independent of the selector under test.
- **Foundation trace:** system_design §15.2–§15.3; context 13 (Ground truth); context 05 (Dantas methodology)
- **Inputs / prerequisites:** The §15.3 ground-truth methods (defined here, before the corpus is built — the per-item method/reviewer records are populated as corpus pairs are created in P8.21); the Dantas methodology precedent (context 05/13 — the Zenodo pin itself is P8.22's job, not a prerequisite for defining the method).
- **Steps:**
  1. Adopt the §15.3 ground-truth methods: construction, fault injection, or audited cross-tool consensus (the Dantas methodology precedent) — record which method establishes each corpus item's ground truth, per item.
  2. State the prohibition (§15.2): labels must refer to an independently established set of tests considered relevant to each known change, NOT labels generated by the selection engine under test.
  3. Require the expected-impact records (`expected-impact.json`, P8.21) to be independently reviewed (per §15.3 requirement 3) before they are used as labels — record the reviewer + date per pair.
  4. Record the method + reviewer in the corpus as pairs are created (P8.21 step 2), so any P_S/R_S value can be traced to its labels.
  5. Record the reuse rule for Phase 9: P9.13 applies this procedure (it does not define a second ground-truth procedure).
- **Deliverable / output:** Ground-truth method note + per-pair method/reviewer records + the Phase 9 reuse rule (P9.13 applies this procedure).
- **Acceptance criteria / exit check:**
  - [ ] The three methods are adopted; each corpus item names its method.
  - [ ] The not-from-the-selector prohibition is stated.
  - [ ] Expected-impact records are independently reviewed (reviewer + date per pair).
  - [ ] Method + reviewer are recorded in the corpus.
- **Owner role:** Principal engineering
- **Dependencies:** None (method definition precedes the corpus).
- **Sequencing (v2, M-03):** complete this subtask before P8.21 (the corpus needs the method first); the per-item method/reviewer records are filled in during P8.21. Work in dependency order, not ID order.
- **Verification method:** Audit a sample pair's labels back to its method + reviewer.
- **Risks / failure modes:** Labels generated by the selector and then used to "prove" the selector (circularity); an unreviewed expected-impact file treated as truth. Mitigation: the prohibition + the per-pair review record.

## P8.24 — Judge the §15.4 success criteria honestly (no arbitrary targets)

- **Objective:** Apply the §15.4 success criteria to the P8.18–P8.20 results without inventing a target the design never set.
- **Foundation trace:** system_design §15.4; context 13 (What counts as a successful first research result)
- **Inputs / prerequisites:** P8.18–P8.21, P8.23.
- **Steps:**
  1. List the §15.4 questions: (1) does dependency analysis correctly identify affected tests for the supported change classes? (2) does selection retain mutation-detection capability relative to the full suite for those experiments? (3) does reduced test cost outweigh analysis/orchestration overhead?
  2. List the §15.4 aims for the supported corpus: no missed impacted tests in the defined ground-truth revision set; no false PASS when execution/analysis is incomplete; reproducible test selection; explicitly documented unsupported constructs; demonstrated execution-time savings on at least some nontrivial suites.
  3. Judge each aim against the measured results (P8.19–P8.20) and record met / not met / not assessable, with the evidence cited per aim.
  4. Record the §15.4 prohibitions: no arbitrary claim such as "70% faster testing" as a target or a result; and the qualifier that the first aim is a benchmark acceptance target, not a proof the algorithm is safe for all industrial programs.
  5. Record that reduced execution time, even when demonstrated, does not prove unselected tests safe (main.md §8) — the report (P8.28 draft; final pack P8.33) states this wherever R_T is quoted.
- **Deliverable / output:** §15.4 judgement record.
- **Acceptance criteria / exit check:**
  - [ ] The three questions and five aims are listed.
  - [ ] Each aim is judged met/not met/not assessable with cited evidence.
  - [ ] The no-arbitrary-target rule and the benchmark-target qualifier are stated.
  - [ ] The R_T non-proof rule is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P8.18–P8.21, P8.23
- **Verification method:** Inspect the judgement against §15.4 and the measured values; check no aim is marked met without a cited bundle.
- **Risks / failure modes:** "70% faster" in a headline; a benchmark-target pass presented as a general safety proof. Mitigation: the prohibitions are in the judgement record itself.

## P8.25 — Run reproducibility tests (Gate 5): same pinned environment, same results

- **Objective:** Test reproducibility across multiple executions in the pinned environment, as Gate 5 requires.
- **Foundation trace:** system_design §15.2 (repeatability); §16 Gate 5; Phase 6 P6.29
- **Inputs / prerequisites:** P8.18, P8.21; P6.29.
- **Steps:**
  1. Re-run the P8.18 comparison (or a defined subset, recorded) at least twice more in the same pinned environment (same corpus hash, toolchain/runtime/backend versions, seeds, clock profiles — Phase 6 P6.29 definition).
  2. Compare manifests field by field per P6.29; only the listed non-deterministic fields may differ.
  3. Record reproducibility per strategy (A/B/C/D): reproducible / not reproducible, with the differing fields listed for any failure.
  4. Map a reproducibility failure to ERROR with the differing fields listed (P6.29 rule) — not to a "flaky" label.
- **Deliverable / output:** Reproducibility test record.
- **Acceptance criteria / exit check:**
  - [ ] At least two re-runs exist in the pinned environment.
  - [ ] Field-by-field manifest comparison is recorded per strategy.
  - [ ] Failures list differing fields and map to ERROR.
- **Owner role:** Platform engineering
- **Dependencies:** P8.18, P8.21; P6.29
- **Verification method:** Manifest diffs across the re-runs; check the non-deterministic-field list is respected.
- **Risks / failure modes:** Re-runs in a different environment counted as reproducibility evidence; a differing seed hidden. Mitigation: the pinned-environment rule + the field diff.

## P8.26 — Run the Gate 5 audits: static analysis, dependency audit, licensing audit (licence UNDECIDED — OQ-04)

- **Objective:** Run the three Gate 5 audits and record honestly that the licensing audit presupposes a licence decision that does not yet exist.
- **Foundation trace:** system_design §16 Gate 5 ("static analysis, dependency and licensing audits"); context 14 (OQ-04: licence UNDECIDED; the Gate 5 licensing audit presupposes a licence to audit)
- **Inputs / prerequisites:** P8.01–P8.04 (dependency/licence inputs, incl. Beremiz GPL/LGPL); P1.20, P1.27 (dependency/licence inventories).
- **Steps:**
  1. Run static analysis over the Phase 1–7 implementation artefacts (as they exist at Gate 5) and record findings by severity with owning subtasks — or record the analysis as not runnable (with reason) if there is no implementation to analyse.
  2. Run the dependency audit: list every third-party dependency (tool, library, runtime, adapter SDK) with version + licence, and flag any licence that conflicts with the (undecided) project licence.
  3. Record the circularity (context 14): the licensing audit presupposes a licence to audit, and no licence is decided (OQ-04) — so the audit's verdict is "cannot close until a licence decision is recorded (owner/venue/date)", not a pass.
  4. Record the audit results (or the cannot-close record) in the release-candidate pack (P8.28 draft; final pack P8.33); a release candidate must not be described as "audited" while OQ-04 is open.
- **Deliverable / output:** Gate 5 audit record (static analysis + dependency + licensing).
- **Acceptance criteria / exit check:**
  - [ ] Static-analysis findings are listed (or the analysis is recorded as not runnable, with reason).
  - [ ] The dependency list (version + licence per dependency) exists.
  - [ ] The licensing circularity is recorded; the audit is not marked passed while OQ-04 is open.
  - [ ] The release candidate is not described as "audited" while the licence is undecided.
- **Owner role:** Security + legal + principal engineering
- **Dependencies:** P8.01–P8.04; P1.20, P1.27
- **Verification method:** Inspect the dependency list for completeness against the adapter specs; check the licence verdict matches OQ-04's status.
- **Risks / failure modes:** A licensing audit that "passes" with no licence to audit against; a dependency list missing the Beremiz GPL/LGPL note. Mitigation: the circularity record + the dependency list.

## P8.27 — Obtain the external engineering review + the main.md §12 go/no-go evidence (incl. the stop condition)

- **Objective:** Secure the independent external review Gate 5 requires and assemble the five main.md §12 go/no-go evidences — including the stop condition the design dropped.
- **Foundation trace:** system_design §16 Gate 5 ("external engineering review"); main.md §12 (five evidences + stop condition); context 14 (Go/no-go gate — LOST in §16, RECORDED IN FULL)
- **Inputs / prerequisites:** P8.18–P8.26, P8.28 (draft report for reviewers).
- **Steps:**
  1. Commission the external engineering review: an external team (main.md §12 evidence 5: one external engineering team willing to evaluate the result) reviews the draft report (P8.28), the bundles, and the corpus — record the team, the scope, and the review outcome (findings with severity + owning subtasks).
  2. Assemble the five §12 evidences: (1) interviews with five qualified automation engineers/system integrators; (2) one representative PLC project + relevant test scenarios, with authorisation; (3) the existing test workflow + baseline execution time; (4) demonstration that change-aware selection reduces unnecessary execution without losing detections in the agreed mutation benchmark; (5) the external team from step 1.
  3. Record each evidence as present (with its artefact) or missing (with owner/venue/date) — a missing evidence is a gap, not a silent assumption.
  4. Apply the stop condition (main.md §12, verbatim substance): "If the prospective users already have adequate change-aware test selection in their existing tools, we stop rather than manufacture a market gap." Record the stop-condition assessment explicitly (evidence for/against, and the verdict) — do not drop it because §16 omits it.
- **Deliverable / output:** External-review record + go/no-go evidence pack.
- **Acceptance criteria / exit check:**
  - [ ] The external team, scope, and outcome are recorded.
  - [ ] All five §12 evidences are present (with artefacts) or missing (with owners).
  - [ ] The stop condition is assessed explicitly with a verdict.
  - [ ] Review findings have severity + owning subtasks.
- **Owner role:** Principal engineering (coordinator) + product
- **Dependencies:** P8.18–P8.26, P8.28
- **Sequencing (v2, M-03):** the P8.28 draft report precedes this review although P8.28 is numbered after P8.27; work in dependency order, not ID order.
- **Verification method:** Inspect the evidence pack against main.md §12 and context 14; confirm the stop-condition verdict exists.
- **Risks / failure modes:** Gate 5 "passing" with no external review; the stop condition dropped because §16 does not carry it. Mitigation: the evidence pack + the explicit stop-condition verdict.

## P8.28 — Assemble the draft 0.1 release-candidate report for external review (Gate 5 draft)

- **Objective:** Assemble the draft 0.1 release-candidate pack for the external reviewers (P8.27) — with its limits stated on the cover, not buried. The final pack is P8.33, assembled only after the review.
- **Foundation trace:** system_design §16 Gate 5 ("an honest, reproducible 0.1 release candidate"); §15.4; §20 (first milestone: change-to-evidence prototype)
- **Inputs / prerequisites:** P8.01–P8.26.
- **Steps:**
  1. Assemble the draft pack: the benchmark report (P8.19–P8.20 values + P8.24 judgement), the corpus (P8.21), the conformance matrix (P8.10), the cross-backend comparison (P8.11), the reproducibility record (P8.25), the audit record (P8.26), and the per-run Phase 6 bundles — seven components (the external-review + go/no-go pack is NOT a draft component; it is added in P8.33).
  2. Write the draft cover note stating, in plain words: what was tested (corpus, backends, strategies), what the results were (metrics with scope), what is NOT claimed (no safety/certification, no vendor equivalence, no unselected-tests-safe, no broad industrial correctness, no licence decision), and what remains open (OQ list carried forward).
  3. Verify reproducibility of the draft pack itself: a second engineer following the pack (corpus hash + pinned environment + report) reproduces the headline metrics — or the failure is recorded.
  4. Hand the draft pack to the external reviewers (P8.27) and record the handover; record the draft verdict (candidate / not a candidate, with reasons) as DRAFT — a draft verdict is not a release, and no release claim is made in this phase.
- **Deliverable / output:** Draft 0.1 release-candidate pack + draft cover note.
- **Acceptance criteria / exit check:**
  - [ ] All seven draft pack components are present with locations.
  - [ ] The draft cover note states results, non-claims, and open items in plain words.
  - [ ] The draft pack's own reproducibility is verified (or its failure recorded).
  - [ ] The draft verdict (candidate / not a candidate) is recorded as DRAFT; the pack was handed to the reviewers (P8.27); no release is claimed.
- **Owner role:** Principal engineering (coordinator)
- **Dependencies:** P8.01–P8.26
- **Verification method:** Pack inventory; independent reproduction of the headline metrics from the pack alone.
- **Risks / failure modes:** A "release candidate" that is actually a slide deck; limits buried in an appendix. Mitigation: the cover note + the independent reproduction check.

## P8.29 — Record the roadmap gap (main.md 0.2–1.0 never mentioned in §16) — do not design it here (OQ-03)

- **Objective:** Record that the foundations' roadmap (main.md §9: 0.2 robot-cell integration, 0.3 multiple backends, 0.4 advanced test intelligence, 1.0 industrial workflow) is not designed in §16, and do not design it in this phase.
- **Foundation trace:** main.md §9 (roadmap); system_design §16; context 01/14 (OQ-03)
- **Inputs / prerequisites:** P8.28.
- **Steps:**
  1. Record the gap: main.md §9 defines 0.2–1.0, but system_design §16's six gates cover only the 0.1 programme; 0.2–1.0 have no gates, no designs, and no dates in the foundations.
  2. Record what this phase does cover of the roadmap: 0.3's "multiple engineering backends" is partially addressed (adapters specified here), and 0.2's "robot-cell integration testing" is partially addressed (Level 2 + Level 3 scenarios) — partial means specified/evaluated, not delivered as a release.
  3. Prohibit any Phase 8 artefact from presenting 0.2–1.0 as designed, scheduled, or dated.
  4. Carry OQ-03 forward to the coordinator as an open question for the post-0.1 plan.
- **Deliverable / output:** Roadmap-gap note.
- **Acceptance criteria / exit check:**
  - [ ] The gap (0.2–1.0 undesigned in §16) is recorded.
  - [ ] The partial coverage is stated honestly (specified/evaluated, not delivered).
  - [ ] No 0.2–1.0 design/schedule/date appears in any Phase 8 artefact.
  - [ ] OQ-03 is carried forward.
- **Owner role:** Principal engineering
- **Dependencies:** P8.28
- **Verification method:** Inspect the note against main.md §9/§16 and context 14; grep Phase 8 artefacts for 0.2–1.0 dates — zero hits.
- **Risks / failure modes:** A roadmap slide implying 1.0 is planned; partial adapter work presented as "0.3 delivered". Mitigation: the gap note + the prohibition.

## P8.30 — Specify multi-backend selection guidance for future adapters (explicitly supported only)

- **Objective:** Write the guidance a future adapter author follows, so the multi-backend set grows by explicit support decisions, never by a universality claim.
- **Foundation trace:** system_design §1 (no vendor neutrality at source-code level); §10.2; §17 (spikes A/B/C criteria); §20 (biggest unresolved decision)
- **Inputs / prerequisites:** P8.01–P8.07, P8.10.
- **Steps:**
  1. Record the §1 rule: do not promise vendor neutrality at the source-code level — a common testing interface is achievable; identical semantics across every PLC vendor are not (execution tasks, vendor extensions, runtime libraries, configuration still matter).
  2. Write the adapter-author checklist: capability declaration by experiment (P8.05), the 12-operation interface (P8.06), the versioned protocol (P8.07), the no-interpreter check (P8.08), runtime identity + semantics profile (P8.09), conformance-suite run (P8.10), and the labelling rule (P8.01).
  3. Record the spike criteria (§17) as the backend-selection criteria for any future backend: access to the target project's real source; actual controller semantics; automated test execution; I/O control; deterministic initialisation; trace collection; licensing/redistribution feasibility; accessibility for contributors — and the warning that a free runtime is useful for development but is not automatically the correct commercial integration target.
  4. State that adding a backend is a decision (recorded, with the criteria scored), not a configuration change.
- **Deliverable / output:** Future-adapter guidance note.
- **Acceptance criteria / exit check:**
  - [ ] The §1 no-universal-neutrality rule is stated.
  - [ ] The seven-step author checklist is defined.
  - [ ] The eight §17 selection criteria are recorded with the free-runtime warning.
  - [ ] Backend addition is recorded as a decision.
- **Owner role:** Principal engineering
- **Dependencies:** P8.01–P8.07, P8.10
- **Verification method:** Inspect the note against §1/§17/§20; check a hypothetical new backend against the checklist.
- **Risks / failure modes:** A new adapter added on the claim "OPC UA makes us vendor-neutral"; a backend chosen because it is free. Mitigation: the §1 rule + the criteria + the decision rule.

## P8.31 — Run the anti-scope audit for Phase 8 (and the whole ledger's Phase 6–8 scope)

- **Objective:** Audit Phases 6–8 against the foundations' exclusions and record any drift, so the release candidate cannot smuggle in a new product promise.
- **Foundation trace:** main.md §6 (exclusions); system_design §1, §12.3, §14, §18; context 01
- **Inputs / prerequisites:** P8.01–P8.30; P6.32, P7.33 (Phase 6/7 ledgers, read-only reference).
- **Steps:**
  1. Check each exclusion from main.md §6: no custom 3D simulator; no new PLC programming language; no RAPID/KRL/URScript compiler; no replacement for RobotStudio/SIMIT/RoboDK/Visual Components; no autonomous machine programming; no safety PLC code generation or safety certification; no universal vendor adapter in the first release; no AI-generated expected results accepted without qualified review (ADR-010: AI is optional and outside the trusted execution path).
  2. Check the safety list (§12.3) and the §1 limits (no ISO 10218/IEC 61508/IEC 62061/ISO 13849 compliance from regression results; no universal vendor neutrality).
  3. Record each item as clean (with the artefact that proves it) or as drift (with the artefact, the severity, and the owning subtask to fix it). Drift is fixed or recorded as an open finding — never silently edited away.
  4. Verify the repo state for this ledger work: `docs/foundations/*` and `docs/context/*` untouched, no code written, nothing committed or pushed (docs only, per the task).
- **Deliverable / output:** Anti-scope audit note.
- **Acceptance criteria / exit check:**
  - [ ] All eight main.md §6 exclusions are checked with evidence or drift records.
  - [ ] The §12.3/§1 limits are checked.
  - [ ] Drift (if any) has severity + owning subtask.
  - [ ] The repo-state verification (foundations/context untouched, docs only, nothing committed/pushed) is recorded.
- **Owner role:** Principal engineering
- **Dependencies:** P8.01–P8.30; P6.32, P7.33 (ledgers, read-only reference)
- **Verification method:** Grep the Phase 6–8 ledgers for the excluded terms (simulator, RAPID, KRL, URScript, safety certification) — each hit must be a prohibition, not a promise.
- **Risks / failure modes:** A Level 3 evaluation drifting into a simulator design; an AI-generated assertion accepted without review. Mitigation: the audit is a Gate 5 input (carried into the handover, P8.32 — it is not a component of the P8.33 final pack).

## P8.32 — Handover to Phase 9 (Gate 5 evaluation executed; RC assembled — Phase 10 re-verifies and verdicts)

- **Objective:** Hand over the complete Phase 8 work to Phase 9, with open items named. Gate 5 is NOT closed here: Phase 9 extends the Gate 5 evidence and Phase 10 re-verifies the evaluation and renders the go/no-go verdict.
- **Foundation trace:** system_design §16 Gate 5; §20 (first milestone: change-to-evidence prototype)
- **Inputs / prerequisites:** P8.01–P8.31, P8.33; CHECKLIST.md exit-gate evidence.
- **Steps:**
  1. List every Phase 8 deliverable with its location and status (done with evidence / open with owner / blocked with blocker).
  2. List the open decisions carried forward: first PLC/toolchain target (§20, OQ-23 — spikes A/B/C verdicts), TwinCAT verification (P8.04), licence (OQ-04), HIL qualification (P8.12, OQ-27), roadmap 0.2–1.0 (OQ-03), and any verification spike still open (RESEARCH.md §6).
  3. State the handover condition: Phase 9 is next — it extends the Gate 5 evidence (benchmark report P9.28–P9.29, independent review P9.30) on this phase's corpus (P8.21) and harness (P8.18). Gate 5 is NOT closed here: Phase 10 re-verifies the evaluation (P10.02 plan, P10.03 assessment) and renders the go/no-go verdict (P10.10). The coordinator assembles MASTER_LEDGER.md (which this phase does NOT write) and decides whether the 0.1 release candidate (P8.28 draft / P8.33 final) proceeds.
  4. Record the handover (deliverables, open items, condition) in the phase handover note and notify the Phase 9 lead and the coordinator.
- **Deliverable / output:** Phase 8 → Phase 9 handover note.
- **Acceptance criteria / exit check:**
  - [ ] Every P8.01–P8.33 deliverable is listed with location + status.
  - [ ] All open decisions/blockers are listed with owners.
  - [ ] The Phase 9 handover / Phase 10 re-verification condition is stated.
  - [ ] The handover note exists and the Phase 9 lead and the coordinator have been notified (record how).
- **Owner role:** Principal engineering (coordinator)
- **Dependencies:** P8.01–P8.31, P8.33
- **Sequencing (v2, M-03):** numbered before P8.33 but executed after it — this subtask depends on P8.33; work in dependency order, not ID order.
- **Verification method:** Inspect the handover note against CHECKLIST.md; confirm every deliverable path resolves.
- **Risks / failure modes:** The release candidate mistaken for a release; an open spike (e.g. TwinCAT) discovered after Phase 10 verdicts. Mitigation: the open-item list + the Phase 10 re-verification condition.

## P8.33 — Assemble the final honest, reproducible 0.1 release candidate (Gate 5 deliverable)

- **Objective:** Assemble the final 0.1 release candidate from the reviewed draft (P8.28) plus the external-review record (P8.27) — with its limits stated on the cover, not buried.
- **Foundation trace:** system_design §16 Gate 5 ("an honest, reproducible 0.1 release candidate"); §15.4; §20 (first milestone: change-to-evidence prototype)
- **Inputs / prerequisites:** P8.28 (draft RC pack); P8.27 (external-review + go/no-go pack).
- **Steps:**
  1. Incorporate the P8.27 review findings into the draft pack (P8.28): each finding is closed (with the fix) or recorded open with an owner — no finding is silently dropped.
  2. Add the external-review + go/no-go pack (P8.27) as a pack component, so the final pack has eight components: the seven draft components plus the review pack.
  3. Finalise the cover note stating, in plain words: what was tested (corpus, backends, strategies), what the results were (metrics with scope), what is NOT claimed (no safety/certification, no vendor equivalence, no unselected-tests-safe, no broad industrial correctness, no licence decision), and what remains open (OQ list carried forward).
  4. Verify reproducibility of the final pack itself: a second engineer following the pack (corpus hash + pinned environment + report) reproduces the headline metrics — or the failure is recorded.
  5. Record the release-candidate verdict (candidate / not a candidate, with reasons) — a candidate is not a release, and no release claim is made in this phase.
- **Deliverable / output:** Final 0.1 release-candidate pack + cover note.
- **Acceptance criteria / exit check:**
  - [ ] All eight pack components are present with locations (seven draft components + the P8.27 review pack).
  - [ ] Every P8.27 finding is closed with its fix or recorded open with an owner.
  - [ ] The cover note states results, non-claims, and open items in plain words.
  - [ ] The pack's own reproducibility is verified (or its failure recorded).
  - [ ] The verdict (candidate / not a candidate) is recorded; no release is claimed.
- **Owner role:** Principal engineering (coordinator)
- **Dependencies:** P8.27, P8.28
- **Sequencing (v2, M-03):** numbered after the handover subtask P8.32 but executed before it — P8.32 depends on this subtask; work in dependency order, not ID order.
- **Verification method:** Pack inventory; independent reproduction of the headline metrics from the pack alone.
- **Risks / failure modes:** A "release candidate" that is actually a slide deck; limits buried in an appendix; a review finding dropped between draft and final. Mitigation: the cover note + the independent reproduction check + the finding-by-finding incorporation record.
