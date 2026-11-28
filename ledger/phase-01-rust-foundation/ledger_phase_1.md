# Ledger — Phase 1: Rust Foundation and Repository

| Field | Value |
|---|---|
| Phase | Phase 1 — Rust foundation + repo |
| Foundations trace | system_design §6 (modules), §13 (repo structure, Rust core, SQLite, JSON-RPC adapter protocol), §16 Gate 0/1; context 06 + 10 |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Authority | `docs/foundations/system_design.md` (§§1–20) is the canonical baseline and wins on any conflict. `docs/foundations/main.md` (§§2–12) is the product/research decision. `docs/context/` v5 is working context only (NO fresh independent review). This ledger adds no product promises |
| Safety boundary | Workcell CI is regression-testing infrastructure, not a functional-safety verification platform. No subtask may claim compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849 from regression results (system_design §1, §12.3) |
| Name | The product name is Workcell CI. Do not publish under the name "CellGuard" (main.md §11; Phase 0 P0.04) |
| Spelling | "normalised" (UK spelling, as in the foundations); "authorisation" (noun) |

## How to use this ledger

- Every subtask has an ID (`P1.01`…), a trace to a REAL foundation section, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) — this is a planning ledger.
- Phase 1 builds the foundation only: repo skeleton, workspace, domain contracts, storage, adapter-protocol decision, CI, and docs skeleton. It builds NO PLC parser, NO change/dependency algorithm, NO execution adapter, and runs NO test against a PLC. Those are Phases 2+.
- ADR-001–012 remain PROPOSED (Phase 0 P0.14) unless a decision is recorded in a venue and filed as an ADR under `docs/design-decisions/`. A proposed ADR must never be written up as accepted.
- OQ-01 (ST + Beremiz + CNC recommended by main.md §11, reopened by §17) is still OPEN. Nothing in this phase freezes a language, backend, or scenario.
- Cross-references: Phase 2 consumes P1 outputs listed in `CONTEXT.md`. Do not duplicate Phase 1 subtasks in later phases; later phases reference `P1.xx` IDs. Phase 0 outputs consumed here are listed in `CONTEXT.md`.

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person, until the project assigns names in P1.30.

---

## P1.01 — Create the repository skeleton per §13.1 (directories only, no empty crates)

- **Objective:** Create the proposed directory layout without creating crates that have no code, ownership, or stable dependency direction.
- **Trace:** system_design §13.1; context 06 ("Proposed repository structure")
- **Inputs / prerequisites:** Phase 0 handover (P0.33); system_design §13.1; context 06.
- **Steps:**
  1. Create the top-level directories from §13.1: `apps/`, `crates/`, `adapters/` (`plc/`, `runtime/`, `robot-cell/`), `schemas/` (`project/`, `contracts/`, `tests/`, `evidence/`), `examples/`, `benchmarks/` (`project-pairs/`, `regression-tests/`, `mutations/`, `expected-results/`), `integrations/` (`github-actions/`, `gitlab/`, `jenkins/`), `docs/` (`architecture/`, `standards/`, `design-decisions/`, `verification/`, `threat-model/`), `tests/` (`unit/`, `integration/`, `property/`, `conformance/`).
  2. Record that §13.1 is "a proposed decomposition, not a mandate to create every directory and crate immediately" — directories may exist empty; crates must not (see P1.04).
  3. Add a `README.md` at the repo root stating: Workcell CI, the product thesis (P0.01), the safety boundary (P0.11), the licence UNDECIDED status (P0.20), and that the repo is a work in progress with no release.
  4. Do not create any crate, source file, or binary in this subtask.
- **Deliverable / output:** Directory tree per §13.1 + root `README.md` with thesis, safety boundary, and licence status.
- **Acceptance criteria / exit check:**
  - [ ] All §13.1 top-level directories exist.
  - [ ] No crate directory contains a `Cargo.toml` yet (crate creation is P1.04–P1.10).
  - [ ] Root `README.md` states the thesis, the safety boundary, and licence UNDECIDED.
  - [ ] No safety/certification claim and no "CellGuard" name appear in the README.
- **Owner role:** Platform engineering
- **Dependencies:** P0.33 (Phase 1 entry condition met)
- **Verification method:** `find` the tree and compare against §13.1; text search for forbidden claims/names.
- **Risks / failure modes:** Eleven empty crates created "to fill the layout", each then needing ownership and a dependency direction. Mitigation: P1.04 gates every crate on a mapping decision.

## P1.02 — Create the virtual Cargo workspace (resolver, members, shared tables)

- **Objective:** Create the workspace root manifest following the Cargo Book's virtual-manifest pattern, with one shared source of truth for versions, metadata, and lints.
- **Trace:** system_design §13.1; context 06 ("Implementation languages"); `RESEARCH.md` §6 (Cargo workspaces — VERIFIED)
- **Inputs / prerequisites:** P1.01; Cargo Book workspaces reference (primary source, checked 28 Nov 2026).
- **Steps:**
  1. Create the root `Cargo.toml` as a virtual manifest: `[workspace]` with NO `[package]` section.
  2. Set `resolver = "3"` explicitly (required: a virtual workspace has no `package.edition` to infer the resolver from).
  3. Set `members = ["crates/*"]` (glob) with `default-members` naming only the crates that exist after P1.04 (do not list crates that do not exist yet).
  4. Add `[workspace.package]` (edition 2024, version 0.1.0, licence field left as the Phase 0 UNDECIDED status — record "licence: UNDECIDED, see P0.20" as a comment, not a licence identifier), `[workspace.dependencies]` (single source of truth for dependency versions), and `[workspace.lints]` (shared lint table).
  5. Verify the workspace resolves with `cargo metadata --no-deps` (or equivalent) once the first member exists; record the output.
- **Deliverable / output:** Root `Cargo.toml` (virtual manifest) + verification record.
- **Acceptance criteria / exit check:**
  - [ ] Root manifest has `[workspace]` and no `[package]`.
  - [ ] `resolver = "3"` is set explicitly.
  - [ ] `members` uses the `crates/*` glob; no non-existent member is listed.
  - [ ] `[workspace.package]`, `[workspace.dependencies]`, `[workspace.lints]` exist.
  - [ ] No licence identifier is asserted for Workcell CI (UNDECIDED, P0.20).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.01
- **Verification method:** Read the root manifest; run `cargo metadata --no-deps` after the first member is created and attach the output.
- **Risks / failure modes:** A root `[package]` added "for convenience", turning the virtual workspace into a root-package workspace and confusing tooling about which crate is primary; resolver left unset so Cargo assumes older behaviour. Mitigation: the manifest is reviewed against the Cargo Book page in `RESEARCH.md` §6.

## P1.03 — Pin the Rust toolchain (rust-toolchain.toml) and re-verify the version

- **Objective:** Pin the toolchain every contributor and CI job uses, on a version verified against the primary source at build time.
- **Trace:** system_design §13.1; context 10 ("Tool versions the evidence chain depends on"); `RESEARCH.md` §1
- **Inputs / prerequisites:** P1.02; `RESEARCH.md` §1 (Rust 1.100.1, 27 Nov 2026 — VERIFIED).
- **Steps:**
  1. Re-verify the latest stable Rust version against https://dev-doc.rust-lang.org/stable/releases.html at the time this subtask executes. If it has moved past 1.100.1, record the new version and the change; do not silently pin a different version.
  2. Create `rust-toolchain.toml` pinning the verified stable channel (expected: 1.100.1) with components `rustfmt` and `clippy`.
  3. Record why 1.100.1, not 1.100.0: 1.100.0 shipped with an `Iterator`-inference regression fixed by 1.100.1 one day before this ledger's cut-off (`RESEARCH.md` §1).
  4. Set edition 2024 in `[workspace.package]` (consistent with the P1.02 manifest).
- **Deliverable / output:** `rust-toolchain.toml` + version re-verification record (source URL + date checked).
- **Acceptance criteria / exit check:**
  - [ ] `rust-toolchain.toml` pins a stable version verified from the release notes on the execution date.
  - [ ] The record states the version, the check date, and the source URL.
  - [ ] `rustfmt` and `clippy` components are included.
  - [ ] Edition 2024 is set in the workspace package table.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.02
- **Verification method:** Read `rust-toolchain.toml`; compare the pinned version against the release-notes page on the execution date.
- **Risks / failure modes:** Pinning 1.100.0 (the regressed release) or an unpinned `stable` channel that drifts between contributors. Mitigation: the re-verification step is mandatory, not optional.

## P1.04 — Decide the module→crate mapping (resolve OQ-16, create no crate before this)

- **Objective:** Resolve the 13-module vs 11-crate gap with an explicit, recorded mapping before any crate is created.
- **Trace:** system_design §6.2; system_design §13.1; context 06 ("Module→crate gap"); context 14 OQ-16; Phase 0 P0.27
- **Inputs / prerequisites:** P1.01–P1.03; system_design §§6.2, 13.1; context 06; Phase 0 `24_architecture_gaps.md` (P0.27).
- **Steps:**
  1. Tabulate the 13 modules (§6.2) against the 11 proposed crates (§13.1): wci-domain, wci-project, wci-normalize, wci-change, wci-dependency, wci-contract, wci-test-spec, wci-selection, wci-execution, wci-trace, wci-evidence.
  2. Decide and record the home of the two unmapped modules: `assertion-engine` and `ci-integrations` (new crate, folded into an existing crate with a named module, or deferred with an owner and a date — each option must be recorded with its reasoning).
  3. Decide and record how project-ingest / plc-frontends / project-model collapse into wci-project / wci-normalize (and possibly wci-domain), with the boundary between them stated in one sentence each.
  4. Record the dependency rule that the mapping must satisfy: domain depends on nothing infrastructure; adapters depend on ports; apps are composition roots (enforced in P1.18).
  5. Record the decision as a proposed ADR (ADR-001 modular monolith is the parent decision; this mapping is a new ADR or an ADR-001 amendment — record which, with status Proposed).
  6. Only after this decision is recorded may P1.05–P1.10 create crates.
- **Deliverable / output:** `docs/architecture/module-crate-mapping.md`: full 13→crate table, the two unmapped-module decisions, the collapse boundaries, the ADR reference.
- **Acceptance criteria / exit check:**
  - [ ] Every one of the 13 modules has exactly one recorded home (crate, or explicitly deferred with owner + date).
  - [ ] `assertion-engine` and `ci-integrations` are named explicitly, not absorbed silently.
  - [ ] The mapping decision is recorded as a Proposed ADR (or ADR-001 amendment).
  - [ ] No crate was created before this decision (check `crates/` history).
- **Owner role:** Principal engineering
- **Dependencies:** P1.01–P1.03; P0.27
- **Verification method:** Compare the table against system_design §§6.2, 13.1; check crate creation order.
- **Risks / failure modes:** The mapping invented ad hoc per crate, leaving assertion-engine homeless until Phase 4 needs it. Mitigation: this subtask gates all crate creation.

## P1.05 — Create wci-domain (pure domain types, no infrastructure dependencies)

- **Objective:** Create the first crate: the pure domain model with no dependency on infrastructure, storage, or adapters.
- **Trace:** system_design §6.2 (module boundaries); system_design §7.1 (main entities); context 06
- **Inputs / prerequisites:** P1.04 (mapping decision).
- **Steps:**
  1. Create `crates/wci-domain/` with a manifest inheriting edition, version, and lints from the workspace (`workspace = true`).
  2. Define the domain entity types from §7.1 as Rust types with no I/O: Workspace, SystemUnderTest, ControllerProject, ControllerProfile, ProgramObject, Symbol, InterfaceBinding, Contract, TestScenario, ExecutionBackend, TestRun, EvidenceArtifact.
  3. Define the result vocabulary as a Rust enum from §8.5 (P1.25 owns the full type; this subtask creates the crate and the entity types — coordinate so the enum lives in exactly one place).
  4. Add zero dependencies on rusqlite, serde_json for transport, or any adapter crate. (serde for data modelling is permitted only if the mapping decision in P1.04 allows it; record the choice.)
  5. Add unit tests for type construction and invariants (e.g. an entity cannot be constructed without its identity fields).
- **Deliverable / output:** `crates/wci-domain/` (manifest, entity types, unit tests).
- **Acceptance criteria / exit check:**
  - [ ] All twelve §7.1 entities exist as types.
  - [ ] The crate has no dependency on any infrastructure or adapter crate.
  - [ ] The manifest inherits workspace metadata/lints.
  - [ ] `cargo test -p wci-domain` passes (record output).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.04
- **Verification method:** `cargo tree -p wci-domain` (dependency check); `cargo test -p wci-domain`.
- **Risks / failure modes:** Domain types importing rusqlite or an adapter type, inverting the dependency direction from day one. Mitigation: P1.18's architecture test fails the build on such a dependency.

## P1.06 — Create wci-project (project model: entities, identity, provenance fields)

- **Objective:** Create the crate that owns the normalised project model types: objects, identity, and provenance.
- **Trace:** system_design §7.1; system_design §7.2; system_design §6.2 (`project-model`); context 07
- **Inputs / prerequisites:** P1.04, P1.05.
- **Steps:**
  1. Create `crates/wci-project/` per the P1.04 mapping (record which modules it hosts).
  2. Implement the project-model types: ControllerProject, ControllerProfile (vendor, runtime, version, semantic profile), ProgramObject (POU, function, function block, program, task, data block), Symbol (variable, input, output, constant, structured field).
  3. Implement the identity rule (§7.1): identifiers stable across compatible revisions where identity can be established; an `IdentityStatus` type with at least `Resolved` and `Unresolved` — never guess identity from a name.
  4. Implement edge provenance fields (§7.2): `origin`, `confidence`, `analysis_version` on dependency edges (confidence semantics are decided in P1.24/P2.17; this subtask creates the fields, not the scale).
  5. Add unit tests: an object with unresolvable identity is `Unresolved`, not matched by name.
- **Deliverable / output:** `crates/wci-project/` (manifest, model types, identity + provenance fields, unit tests).
- **Acceptance criteria / exit check:**
  - [ ] All §7.1 project entities exist as types.
  - [ ] `IdentityStatus::Unresolved` exists and is used wherever identity cannot be established.
  - [ ] No code path matches objects by name alone when identity is unresolved.
  - [ ] Provenance fields (`origin`, `confidence`, `analysis_version`) exist on edge types.
  - [ ] `cargo test -p wci-project` passes.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.04, P1.05
- **Verification method:** `cargo test -p wci-project`; grep for name-based matching in identity resolution.
- **Risks / failure modes:** A convenience fallback that matches by name and silently resolves identity — the exact error §7.1 forbids. Mitigation: the unit test in step 5 fails if such a fallback exists.

## P1.07 — Create wci-normalize (normalised model + fingerprint inputs)

- **Objective:** Create the crate that owns normalisation: turning imported project representations into the normalised model with source provenance.
- **Trace:** system_design §6.2 (`project-model`, `plc-frontends` boundary); system_design §7; context 06; context 07
- **Inputs / prerequisites:** P1.04, P1.06.
- **Steps:**
  1. Create `crates/wci-normalize/` per the P1.04 mapping.
  2. Define the normalised-model container type (the set of entities + relationships that a Phase 2 importer produces) with per-element provenance: source file/element, importer name + version, import timestamp.
  3. Define the fingerprint inputs: the normalised model must expose a canonical serialisation suitable for hashing (hash algorithm is P1.15; this subtask defines the byte-exact serialisation, not the algorithm).
  4. Record the normalisation limit (§1, §3.3): the normalised model preserves the identity and provenance of supported source elements; it must not pretend vendor semantics are universal and must not silently normalise away a semantic difference.
  5. Add unit tests: two imports of the same input produce byte-identical canonical serialisations; an unsupported element is reported, not dropped.
- **Deliverable / output:** `crates/wci-normalize/` (manifest, normalised-model types, canonical serialisation, unit tests).
- **Acceptance criteria / exit check:**
  - [ ] Every normalised element carries source provenance (source, importer name + version).
  - [ ] Canonical serialisation is deterministic (same input → identical bytes, tested).
  - [ ] The normalisation limit is recorded in the crate docs.
  - [ ] `cargo test -p wci-normalize` passes.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.04, P1.06
- **Verification method:** `cargo test -p wci-normalize`; determinism test output.
- **Risks / failure modes:** Non-deterministic serialisation (HashMap iteration order) making fingerprints unstable across runs. Mitigation: the determinism test runs the serialisation twice and compares bytes.

## P1.08 — Create wci-change and wci-dependency as contract crates (traits only, no algorithm)

- **Objective:** Create the change and dependency crates as trait/interface crates so later phases implement against stable contracts — without implementing any algorithm in this phase.
- **Trace:** system_design §6.2 (`change-engine`, `dependency-engine`); system_design §8.2 (pipeline steps); context 07
- **Inputs / prerequisites:** P1.04, P1.07.
- **Steps:**
  1. Create `crates/wci-change/` with the trait for structured project comparison: inputs (two normalised models + configuration), output type (structured change set), and the §8.1 ten-input list as a checklist type (PLC source; variable/data-type declarations; FB definitions + instances; task configuration; I/O mappings; hardware/communication configuration; library/runtime versions; controller/execution-environment configuration; test scenarios + contracts; build/compiler versions).
  2. Create `crates/wci-dependency/` with the graph trait: node types (Project, POU, FB instance, Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test — §7.2), relationship types (Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts — §7.2), and a reachability/closure query interface.
  3. Implement NO algorithm in either crate: no diff, no closure computation, no selection. Each trait method's default (if any) returns an explicit "not implemented" error, never an empty result that could be mistaken for "no changes" or "no impact".
  4. Add unit tests that the not-implemented behaviour is explicit (error, not empty success).
- **Deliverable / output:** `crates/wci-change/`, `crates/wci-dependency/` (manifests, traits, ten-input checklist type, node/relationship enums, unit tests).
- **Acceptance criteria / exit check:**
  - [ ] All nine §7.2 node types and all eight relationship types exist.
  - [ ] The §8.1 ten-input list exists as a checklist type.
  - [ ] No algorithm is implemented; unimplemented methods return an explicit error.
  - [ ] `cargo test -p wci-change -p wci-dependency` passes.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.04, P1.07
- **Verification method:** `cargo test`; grep for algorithm implementations (diff/closure logic) — zero hits required.
- **Risks / failure modes:** A "quick" diff or closure implemented here to unblock a demo, then treated as the real algorithm. Mitigation: the explicit-error rule and the grep check.

## P1.09 — Create wci-contract and wci-test-spec as schema crates (types only, no frozen schema)

- **Objective:** Create the contract and test-specification crates as type/schema crates, without freezing the contract schema (OQ-20 belongs to Phase 3).
- **Trace:** system_design §9.1; system_design §9.3; system_design §6.2 (`contract-engine`, `test-catalog`); context 08; context 14 OQ-20
- **Inputs / prerequisites:** P1.04, P1.05.
- **Steps:**
  1. Create `crates/wci-contract/` with the contract-shape types as proposed in §9.1 (signal declaration, state model, timing requirements, behavioural properties) marked as DRAFT types, not a frozen schema.
  2. Create `crates/wci-test-spec/` with the test-scenario-shape types from §9.3 (initial conditions, input stimulation, execution control, expected behaviour, cleanup/reset) marked as DRAFT types.
  3. Record on both crates: the §9.1 contract example and the §9.3 scenario example are ILLUSTRATIVE design sketches, not finalised schemas (context 08); the 10-cycle deadline is not a real deadline (OQ-22); the three CNC state models are inconsistent and none is canonical (OQ-21, P0.24). No canonical state machine may be encoded here.
  4. Add the signal-semantics enum from §9.2 (level, rising edge, falling edge, latched, pulse, state value) plus polarity, owner, direction, and reset-condition fields — as vocabulary, not as validated behaviour.
  5. Add unit tests for schema-shape serialisation round-trips (YAML/JSON) only.
- **Deliverable / output:** `crates/wci-contract/`, `crates/wci-test-spec/` (manifests, DRAFT types, semantics enum, unit tests).
- **Acceptance criteria / exit check:**
  - [ ] Both crates' types are marked DRAFT in docs and code comments.
  - [ ] No canonical state machine is encoded.
  - [ ] The signal-semantics enum covers all six §9.2 semantics.
  - [ ] The OQ-20/OQ-21/OQ-22 warnings are recorded in the crate docs.
  - [ ] `cargo test -p wci-contract -p wci-test-spec` passes.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.04, P1.05
- **Verification method:** `cargo test`; grep for a canonical state-machine encoding — zero hits required.
- **Risks / failure modes:** The §9.1 sketch (5 states, 10-cycle deadline) hard-coded as the schema and then treated as the process specification. Mitigation: DRAFT marking + the OQ warnings in the crate docs.

## P1.10 — Create wci-selection, wci-execution, wci-trace, wci-evidence as contract crates (traits only)

- **Objective:** Create the remaining four crates as trait/interface crates so later phases implement against stable contracts — without implementing selection, execution, tracing, or evidence logic in this phase.
- **Trace:** system_design §6.2 (`selection-engine`, `execution-adapters`, `trace-engine`, `assertion-engine`, `evidence-engine`, `ci-integrations`); system_design §§8.3, 10.1, 11; context 06, 07, 09, 10
- **Inputs / prerequisites:** P1.04 (incl. the assertion-engine and ci-integrations homes decided there).
- **Steps:**
  1. Create `crates/wci-selection/` with the selection-mode enum (`FULL`, `CONSERVATIVE_IMPACT`, `PRIORITIZED_FULL` — §8.3) and the selection trait: inputs (change set + dependency graph + test catalog), output type (selected suite + scope record + selection reason). Implement NO selection logic; unimplemented methods return an explicit error.
  2. Create `crates/wci-execution/` with the backend trait from the §10.1 conceptual interface (identify_runtime, identify_project, prepare_environment, load_project, reset_controller, start_controller, apply_input_stimulus, execute_cycles, read_process_state, collect_runtime_trace, stop_controller, restore_environment) and the eight capability flags (§10.1). Implement NO backend.
  3. Create `crates/wci-trace/` with the trace-event type from §11.3 (sequence, clock_domain, cycle, timestamp_monotonic_ns, source, signal, old_value, new_value, event_type) and the ordering/provenance rule: traces must not lose event ordering or timing provenance (§6.2 trace-engine must-not).
  4. Create `crates/wci-evidence/` with the manifest field list from §11.1 as a struct with all thirteen fields (project hash, configuration hash, normalised model hash, toolchain identity, runtime identity, backend version, contract hash, test-suite hash, selection algorithm version, clock profile, random seed, execution trace, result) — hash algorithm TBD by P1.15, manifest JSON schema TBD by P1.16.
  5. Place the assertion-engine and ci-integrations homes exactly as P1.04 decided (record the location in the crate docs); do not re-decide here.
- **Deliverable / output:** Four crates (manifests, traits/enums/structs, unit tests for construction only).
- **Acceptance criteria / exit check:**
  - [ ] All three §8.3 modes exist; no selection logic is implemented.
  - [ ] All twelve §10.1 backend operations and all eight capabilities exist as trait/flags.
  - [ ] The §11.3 trace-event fields and the §11.1 thirteen manifest fields exist.
  - [ ] assertion-engine and ci-integrations live where P1.04 put them.
  - [ ] `cargo test -p wci-selection -p wci-execution -p wci-trace -p wci-evidence` passes.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.04
- **Verification method:** `cargo test`; grep for implemented selection/execution logic — zero hits required.
- **Risks / failure modes:** A "minimal" selection implementation (e.g. select-all) shipped here and later mistaken for CONSERVATIVE_IMPACT. Mitigation: unimplemented methods return explicit errors, never a plausible-looking result.

## P1.11 — Create the workcell-cli skeleton (command surface only, no execution)

- **Objective:** Create the CLI application shell with its command surface defined, but no command that executes anything against a PLC.
- **Trace:** system_design §13.1 (`apps/workcell-cli/`); system_design §6.1 (CLI and orchestrator); system_design §18 ADR-009
- **Inputs / prerequisites:** P1.05–P1.10 (domain contracts exist to name).
- **Steps:**
  1. Create `apps/workcell-cli/` as a workspace member (binary crate) per the P1.04 mapping.
  2. Define the command surface (names only, each returning "not implemented" for now): `import`, `diff`, `select`, `run`, `evidence`, `version`. Record that `run` must not execute anything until Phase 5 (execution backends) exists.
  3. Implement `version` only (prints the product version 0.1.0, the toolchain identity, and the adapter-protocol version once P1.13 defines it — until then it prints "adapter protocol: undecided (P1.12)").
  4. Implement global flags: `--verbose`, `--json` (machine-readable output for CI), `--help` per command.
  5. Add the result/scope output shape for every command (P1.25): every command's JSON output carries a result + scope, even for not-implemented commands (result `ERROR` with a clear reason, never a silent success).
- **Deliverable / output:** `apps/workcell-cli/` (manifest, command definitions, working `version`, not-implemented stubs, unit tests).
- **Acceptance criteria / exit check:**
  - [ ] All six commands exist; only `version` does real work.
  - [ ] Every stub returns an explicit not-implemented error with result `ERROR`, never success.
  - [ ] `--json` output carries result + scope on every command.
  - [ ] `cargo test -p workcell-cli` passes.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.05–P1.10
- **Verification method:** `cargo test -p workcell-cli`; run each stub and check the exit code and output.
- **Risks / failure modes:** A stub that exits 0 (CI would read it as success). Mitigation: the exit-code check in the acceptance criteria.

## P1.12 — Spike the adapter protocol: hand-rolled JSON-RPC 2.0 vs jsonrpsee vs lsp-server pattern (decide, do not assume jsonrpc-core)

- **Objective:** Decide how JSON-RPC over stdio is implemented, given the verified finding that the obvious crate is unmaintained — and record the versioning policy (OQ-17).
- **Trace:** system_design §13.1 (adapter protocol); context 06 ("Adapter protocol"); context 14 OQ-17; `RESEARCH.md` §7
- **Inputs / prerequisites:** P1.01; `RESEARCH.md` §7 (jsonrpc-core 18.0.0, 2021, unmaintained — VERIFIED).
- **Steps:**
  1. Record the finding: jsonrpc-core 18.0.0 (20 Jul 2021) is no longer actively developed; its own notice directs users to jsonrpsee. **Do NOT adopt jsonrpc-core.** Record the Helix precedent (removed 2022 for the same reason).
  2. Evaluate three options in a spike: (a) hand-roll minimal JSON-RPC 2.0 framing on `serde_json` over stdio (request/response/notification, id handling, error codes, NDJSON framing); (b) adopt jsonrpsee with a custom stdio transport — first re-verify from the jsonrpsee repo whether a stdio transport exists (the "no stdio transport" claim in `RESEARCH.md` §7 is secondary and must be re-checked against the primary source before it is used to reject this option); (c) reuse the `lsp-server` crate's stdio transport pattern (Content-Length framing as in LSP).
  3. Score each option on: maintenance status (primary source), stdio fit, framing (NDJSON vs Content-Length), error handling, dependency weight, and testability.
  4. Record the decision (or the recommendation if the decision venue has not met) with the scoring table, and file it as a Proposed ADR (child of ADR-001).
  5. Record the versioning policy (OQ-17): adapter-protocol version negotiation (how core and adapter agree a version), backwards-compatibility rule, and what happens on version mismatch (fail closed with a clear error, never silently proceed).
- **Deliverable / output:** `docs/architecture/adapter-protocol-decision.md`: finding, spike scoring table, decision, versioning policy (OQ-17 resolved or explicitly deferred with owner + date).
- **Acceptance criteria / exit check:**
  - [ ] jsonrpc-core is recorded as rejected with the primary-source reason.
  - [ ] All three options are scored; the jsonrpsee stdio question is resolved from a primary source (not the secondary survey).
  - [ ] A decision (or a dated recommendation) is recorded with an ADR reference.
  - [ ] The versioning policy states negotiation, compatibility, and mismatch behaviour (fail closed).
- **Owner role:** Principal engineering + platform engineering (Rust)
- **Dependencies:** P1.01; `RESEARCH.md` §7
- **Verification method:** Read the decision record; verify the jsonrpsee stdio claim against the jsonrpsee repo (link + date in the record).
- **Risks / failure modes:** Adopting jsonrpc-core because it is the first search result, inheriting an unmaintained dependency in the adapter boundary; two adapters speaking different framings. Mitigation: this spike gates P1.13 (the protocol spec).

## P1.13 — Write the adapter-protocol v1 specification (framing, methods, errors, versioning)

- **Objective:** Write the versioned adapter-interface specification that P1.12's decision implements, so adapters and core can be built independently against it.
- **Trace:** system_design §13.1 ("The interface between adapters and the core should be versioned"); context 06 ("Adapter protocol")
- **Inputs / prerequisites:** P1.12 (protocol decision + versioning policy).
- **Steps:**
  1. Specify the transport: stdio, framing (NDJSON or Content-Length per P1.12), message size limits, and shutdown behaviour (EOF handling, child-process lifecycle).
  2. Specify the JSON-RPC 2.0 message shapes: request (method, params, id), response (result/error, id), notification; error codes (parse error, invalid request, method not found, invalid params, internal error, plus Workcell-specific codes for unsupported construct and capability-missing, each with a defined meaning).
  3. Specify the method set v1 (aligned with the §10.1 backend operations where they cross the adapter boundary): at minimum `identify_runtime`, `identify_project`, `prepare_environment`, `load_project`, `reset_controller`, `start_controller`, `apply_input_stimulus`, `execute_cycles`, `read_process_state`, `collect_runtime_trace`, `stop_controller`, `restore_environment`, plus `get_capabilities` (the eight §10.1 flags) and `get_version` (protocol negotiation).
  4. Specify versioning: protocol version string, negotiation handshake (`get_version` first), mismatch behaviour (fail closed), and the rule for v1→v2 changes (additive only within v1; breaking changes require a new major version).
  5. Specify the security rules: adapters run as child processes with restricted permissions (§12.2 process isolation); no adapter may bypass authorisation, tenant isolation, audit, or the command lifecycle (there is no command lifecycle in v0.1 — record that as a forward constraint); adapter stdout is protocol only (logs go to stderr).
  6. Validate the spec with a conformance test: a minimal stub adapter and a minimal core client that exchange `get_version` + `get_capabilities` and handle a version mismatch correctly.
- **Deliverable / output:** `schemas/adapter-protocol/v1.md` (or `docs/architecture/adapter-protocol-v1.md`): transport, message shapes, error codes, method set, versioning, security rules + conformance-test record.
- **Acceptance criteria / exit check:**
  - [ ] Framing, message shapes, and error codes are specified completely enough to implement against.
  - [ ] All twelve §10.1 operations plus `get_capabilities` and `get_version` are specified.
  - [ ] Version negotiation and fail-closed mismatch behaviour are specified.
  - [ ] The conformance test (stub adapter ↔ stub core, incl. mismatch case) passes with output attached.
  - [ ] The spec states adapters run with restricted permissions and stdout is protocol-only.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.12
- **Verification method:** Implement the stub pair from the spec alone (a second implementer, or the same implementer after a gap) and check the conformance test passes.
- **Risks / failure modes:** A spec that two implementers read differently (framing ambiguity is the classic failure); an adapter logging to stdout and corrupting the protocol stream. Mitigation: the conformance test is the spec's acceptance test.

## P1.14 — Implement SQLite storage (rusqlite 0.42.0, bundled SQLite 3.54.1) for metadata + run indexes

- **Objective:** Provide the local storage layer for project metadata and run indexes, on a pinned, verified SQLite version.
- **Trace:** system_design §13.2; context 06 ("Storage"); context 10 ("Tool versions"); `RESEARCH.md` §2
- **Inputs / prerequisites:** P1.02, P1.03; `RESEARCH.md` §2 (rusqlite 0.42.0, 11 Nov 2026, bundled SQLite 3.54.1 — VERIFIED).
- **Steps:**
  1. Re-verify the rusqlite version against crates.io/docs.rs at execution time. If it has moved past 0.42.0, record the new version; do not silently pin a different version. Note: rusqlite 0.43.0 was published 2026-11-15 (crates.io, confirmed in iteration-01 review) — the pin stays 0.42.0 because 0.43.0 was not evaluated in this pass. At execution time, adopt 0.43.0 (or newer) only after re-verifying it against crates.io and recording the change.
  2. Add `rusqlite` 0.42.0 with the `bundled` feature to `[workspace.dependencies]` (bundled SQLite 3.54.1, compiled from source via `cc` — avoids depending on the system SQLite version).
  3. Decide and record the bundled-vs-system choice: `bundled` is the default for the CLI (a program that controls its own database); library crates must not force `bundled` on consumers (per the rusqlite README guidance).
  4. Create the schema (versioned migrations, starting at v1): project metadata table (project id, fingerprint hashes once P1.15 names the algorithm, importer name + version, import time) and run-index table (run id, manifest reference, result + scope, timestamps). No test results, traces, or evidence bodies in SQLite — those live on the filesystem (§13.2).
  5. Add integration tests: open/create a database, run migrations, insert + query metadata and a run index, reopen and verify persistence.
  6. Record the storage rule (§13.2): SQLite for local project metadata and run indexes; filesystem for immutable source snapshots and evidence; JSON Schema for specification validation; content hashes for identifying exact inputs/outputs. PostgreSQL is unnecessary initially.
- **Deliverable / output:** rusqlite dependency (workspace table), migration v1, storage module + integration tests, version re-verification record.
- **Acceptance criteria / exit check:**
  - [ ] rusqlite version re-verified at execution time and recorded (source + date).
  - [ ] `bundled` feature enabled for the CLI; library crates do not force it.
  - [ ] Migration v1 creates the metadata + run-index tables; migrations are versioned.
  - [ ] No test results/traces/evidence bodies are stored in SQLite.
  - [ ] Integration tests pass (create → insert → reopen → verify).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.02, P1.03
- **Verification method:** `cargo test -p <storage crate>` (integration tests); read the migration files.
- **Risks / failure modes:** Pinning 0.43.0 (or newer) without evaluating it or re-verifying it at execution time; storing evidence bodies in SQLite and outgrowing the local-first model. Mitigation: the re-verification step and the storage-rule check.

## P1.15 — Name the hash algorithm (resolve OQ-25)

- **Objective:** Decide the cryptographic hash algorithm for project, configuration, normalised-model, and artifact hashes — ending the unspecified-algorithm gap.
- **Trace:** system_design §11.1; system_design §11.2; context 10 (OQ-25); context 14 OQ-25; Phase 0 P0.26
- **Inputs / prerequisites:** P1.07 (canonical serialisation exists to hash); P1.14 (storage for hashes); Phase 0 `23_evidence_gaps.md` (P0.26).
- **Steps:**
  1. Evaluate candidates (at minimum SHA-256 and SHA3-256; BLAKE3 only if a primary-source case is made for it) on: availability in the Rust ecosystem (crate, maintenance, licence), output size, speed on project-sized inputs, and standardisation status.
  2. Record the decision with the evaluation table, and file it as a Proposed ADR (or record it in the evidence-schema ADR from P1.16 — record which).
  3. Record the hash-limit rule (§11.2) alongside the decision: hashing alone does not prove correctness and does not provide a digitally signed chain of custody.
  4. Implement a single `hash_bytes` / `hash_canonical` function in the crate P1.04 assigned it to (record which crate), used by every later hash site — no ad-hoc hashing elsewhere.
  5. Add unit tests: known-answer tests for the chosen algorithm (published test vectors), and a test that the same canonical serialisation always hashes identically.
- **Deliverable / output:** Hash-algorithm decision record + single hashing function + unit tests.
- **Acceptance criteria / exit check:**
  - [ ] Exactly one algorithm is named, with an evaluation table and an ADR reference.
  - [ ] The hash-limit rule is recorded with the decision.
  - [ ] One canonical hashing function exists; no other hash call sites exist in the workspace (grep check).
  - [ ] Known-answer tests pass.
- **Owner role:** Principal engineering + platform engineering (Rust)
- **Dependencies:** P1.07, P1.14; P0.26
- **Verification method:** Read the decision record; grep for hash-function call sites (exactly one implementation).
- **Risks / failure modes:** Two crates hashing with different algorithms, making fingerprints incomparable; a hash presented as proof of correctness. Mitigation: the single-function rule and the hash-limit rule.

## P1.16 — Define the evidence-manifest JSON schema (resolve OQ-26)

- **Objective:** Define the manifest JSON schema from the §11.1 minimum field list, so Phase 4 evidence bundles validate against it.
- **Trace:** system_design §11.1; system_design §11.2; context 10 (OQ-26); context 14 OQ-26; Phase 0 P0.26
- **Inputs / prerequisites:** P1.15 (hash algorithm); P1.10 (wci-evidence struct); Phase 0 `23_evidence_gaps.md` (P0.26).
- **Steps:**
  1. Write the JSON Schema (draft 2020-12 or the version the schema tooling supports — record the choice) for the manifest: all thirteen §11.1 fields (project hash, configuration hash, normalised model hash, toolchain identity, runtime identity, backend version, contract hash, test-suite hash, selection algorithm version, clock profile, random seed, execution trace, result) with types, required/optional, and formats (hash fields use the P1.15 algorithm's hex format; result uses the §8.5 enum; clock profile names the clock domain).
  2. Add the scope record to the schema (§8.5): type, executed/available/omitted counts, selection reason — required on every manifest.
  3. Record the immutability rule (§11.1): the manifest is immutable per run; a changed code or test definition is a different evidence record (ADR-008).
  4. Add a schema-validation test: a valid example manifest validates; a manifest missing a required field fails; a manifest with an unknown result value fails.
  5. Place the schema under `schemas/evidence/` with a versioned filename (`manifest-v1.json`) and record the versioning rule (additive changes within v1; breaking changes require v2).
- **Deliverable / output:** `schemas/evidence/manifest-v1.json` + validation tests + versioning rule.
- **Acceptance criteria / exit check:**
  - [ ] All thirteen §11.1 fields are in the schema with types.
  - [ ] The §8.5 scope record is required.
  - [ ] The immutability rule is recorded.
  - [ ] Validation tests pass (valid passes; missing-field and bad-enum fail).
  - [ ] The schema is versioned and its versioning rule is stated.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.15, P1.10; P0.26
- **Verification method:** Run the validation tests against the schema file.
- **Risks / failure modes:** A manifest that validates while omitting the scope record (the exact hole §8.5 forbids). Mitigation: the scope record is required in the schema, tested by the missing-field test.

## P1.17 — Set up JSON Schema validation for schemas/ (project, contracts, tests, evidence)

- **Objective:** Provide the shared validation tooling so every schema in `schemas/` is checked the same way.
- **Trace:** system_design §13.1 (`schemas/`); system_design §13.2 ("JSON Schema for specification validation")
- **Inputs / prerequisites:** P1.16 (first schema exists).
- **Steps:**
  1. Choose the JSON Schema validation approach (Rust crate or a CLI check in CI — record the choice with its maintenance status from the primary source; do not adopt an unmaintained validator).
  2. Wire validation into the workspace: a `schemas` validation test (or CI step) that validates every `schemas/**/*.json` schema file against its meta-schema and validates the example documents against their schemas.
  3. Add example documents for the manifest schema (one valid, one invalid per P1.16) under `schemas/evidence/examples/`.
  4. Record the rule: no schema ships without an example document and a validation test.
- **Deliverable / output:** Validation tooling + CI step + example documents.
- **Acceptance criteria / exit check:**
  - [ ] The validator choice is recorded with its maintenance status.
  - [ ] Every schema file has a validation test; the suite passes.
  - [ ] Valid/invalid manifest examples exist and behave as specified.
  - [ ] The no-schema-without-example rule is recorded.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.16
- **Verification method:** Run the schema validation suite; add a deliberately broken schema and confirm the suite fails.
- **Risks / failure modes:** An unmaintained validator crate adopted silently; a schema edited without its example. Mitigation: the maintenance check and the negative test.

## P1.18 — Enforce the dependency rule (domain depends on nothing infrastructure)

- **Objective:** Make the architecture's dependency rule machine-checked, so it cannot rot silently.
- **Trace:** system_design §6 (modular monolith); system_design §13 (isolation boundary); context 06
- **Inputs / prerequisites:** P1.04–P1.10 (crates exist).
- **Steps:**
  1. State the rule: domain crates depend on nothing infrastructure; adapters depend on ports (traits); apps are composition roots; vendor-specific integrations stay outside the Rust core (§13.1).
  2. Implement the check: a test or CI step that inspects the workspace dependency graph (`cargo tree` / `cargo metadata`) and fails if wci-domain depends on rusqlite, any adapter crate, or any I/O crate beyond the allow-list recorded here (serde for data modelling only if P1.05 allowed it — record the allow-list explicitly).
  3. Add the check to CI (P1.19) so it runs on every change.
  4. Record the rule and the allow-list in `docs/architecture/dependency-rule.md`.
- **Deliverable / output:** `docs/architecture/dependency-rule.md` + machine-checked test/CI step.
- **Acceptance criteria / exit check:**
  - [ ] The rule and the explicit allow-list are recorded.
  - [ ] The check fails when a forbidden dependency is added (negative test: temporarily add one and confirm failure, then revert).
  - [ ] The check runs in CI.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.04–P1.10
- **Verification method:** Negative test (add a forbidden dep, watch the check fail, revert).
- **Risks / failure modes:** The check existing but not running in CI (rot within a month). Mitigation: the CI wiring is part of the acceptance criteria.

## P1.19 — Set up CI (GitHub Actions): fmt, clippy, test, schema validation, dependency rule

- **Objective:** Provide the CI pipeline that every later phase's work is checked against.
- **Trace:** system_design §13.1 (`integrations/github-actions/`); main.md §6E (Git-based CI workflow); main.md §7 (GitHub Actions initially)
- **Inputs / prerequisites:** P1.02, P1.03, P1.17, P1.18.
- **Steps:**
  1. Create `integrations/github-actions/` with a workflow that runs on every push/PR: `cargo fmt --check`, `cargo clippy --workspace -- -D warnings`, `cargo test --workspace`, the schema validation suite (P1.17), and the dependency-rule check (P1.18).
  2. Pin the CI runner OS and the Rust toolchain to the P1.03 pin (toolchain file is the source of truth; the workflow must not install a different Rust).
  3. Record that GitHub Actions is a hosted service with no installable version (context 10) — do not pin or cite a version number for it.
  4. Record the CI result rule: CI reports result + scope (P1.25) — a partial test run that passes is reported with its scope, never as an unqualified PASS (P0.12).
  5. Verify the workflow runs green on the Phase 1 tree (attach the run output or link).
- **Deliverable / output:** GitHub Actions workflow + green run record.
- **Acceptance criteria / exit check:**
  - [ ] The workflow runs fmt, clippy (-D warnings), tests, schema validation, and the dependency check.
  - [ ] The toolchain matches the P1.03 pin.
  - [ ] No version number is cited for GitHub Actions itself.
  - [ ] A green run on the Phase 1 tree is recorded.
- **Owner role:** Platform engineering
- **Dependencies:** P1.02, P1.03, P1.17, P1.18
- **Verification method:** Read the workflow file; inspect the green run record.
- **Risks / failure modes:** CI running a different Rust than the pinned toolchain (drift between local and CI results); clippy warnings tolerated. Mitigation: `-D warnings` and the toolchain-file rule.

## P1.20 — Prepare the licence audit (inventory, no publication decision)

- **Objective:** Build the dependency inventory the Gate 5 licensing audit will use, without deciding the licence (still UNDECIDED, P0.20).
- **Trace:** system_design §16 Gate 5 (licensing audits); context 14 OQ-04; Phase 0 P0.20
- **Inputs / prerequisites:** P1.02, P1.14 (dependencies exist to inventory).
- **Steps:**
  1. Generate the dependency inventory (`cargo tree` / `cargo metadata` output) with each dependency's licence (from its crates.io metadata), and store it under `docs/verification/dependency-inventory.md`.
  2. Flag any dependency whose licence is unknown, copyleft-incompatible with the (undecided) options, or unmaintained — as a finding, not a decision.
  3. Record the licence-relevant facts already known: rusqlite MIT; SQLite public domain; serde (Apache-2.0/MIT); RuSTy LGPLv3, MatIEC GPLv3, Beremiz GPLv2/LGPLv2.1/GPLv3 (only if adopted — record as not-yet-adopted).
  4. Record explicitly: this inventory does not decide the licence, and no repository may be published as open-source until the licence decision is recorded (P0.20).
- **Deliverable / output:** `docs/verification/dependency-inventory.md` + findings list.
- **Acceptance criteria / exit check:**
  - [ ] Every direct dependency appears with its licence.
  - [ ] Unknown/unmaintained licences are flagged as findings.
  - [ ] The no-publication-until-decided rule is stated.
  - [ ] No licence is claimed for Workcell CI.
- **Owner role:** Legal + platform engineering
- **Dependencies:** P1.02, P1.14; P0.20
- **Verification method:** Regenerate the inventory from the lockfile and compare.
- **Risks / failure modes:** A GPL dependency adopted casually and discovered at Gate 5. Mitigation: the inventory is regenerated at every phase gate (P1.27 repeats it).

## P1.21 — Implement the security baseline as repo policy (local-first, no network by default, no secrets)

- **Objective:** Turn the §12.2 mandatory controls into checked repo policy before any adapter exists to violate them.
- **Trace:** system_design §12.1; system_design §12.2; context 11; Phase 0 P0.22
- **Inputs / prerequisites:** P1.01; system_design §12; Phase 0 `19_deployment_and_security.md` (P0.22).
- **Steps:**
  1. Write the repo security policy (`docs/threat-model/` gets a `repo-policy.md` skeleton — the full threat model is still OPEN, OQ-28; this file is policy, not the threat model): local execution with no external cloud dependency; network access disabled unless explicitly required by a configured adapter; production connectivity prohibited by default; test environment explicitly identified and isolated.
  2. Add a secrets check: no credentials in test fixtures or project repositories (CI grep for common secret patterns in fixtures + a `.gitignore` rule for credential files; record the patterns checked).
  3. Add the audit-logging requirement to the CLI skeleton (P1.11): every command logs user, action, environment, and result (P1.23 implements the log format; this subtask makes it a requirement).
  4. Record the process-isolation requirement for adapters and external tools (restricted permissions) as a constraint on P1.13's protocol spec and on Phase 2's parser subprocesses.
- **Deliverable / output:** `docs/threat-model/repo-policy.md` + secrets check in CI + audit requirement.
- **Acceptance criteria / exit check:**
  - [ ] The policy states local-first, no-network-by-default, no-production-connectivity.
  - [ ] The secrets check runs in CI and passes on the current tree.
  - [ ] The audit-logging requirement is recorded.
  - [ ] The file is marked as policy, NOT as the threat model (OQ-28 still open).
- **Owner role:** Security + platform engineering
- **Dependencies:** P1.01; P0.22
- **Verification method:** Read the policy; run the secrets check; confirm the OQ-28 disclaimer is present.
- **Risks / failure modes:** The policy file mistaken for the threat model, closing OQ-28 by accident. Mitigation: the disclaimer is in the file's first paragraph.

## P1.22 — Define the process-isolation rule for external tools and adapters

- **Objective:** Define how imported or external tools execute (restricted permissions), so Phase 2's parser subprocesses inherit a rule instead of inventing one.
- **Trace:** system_design §12.2 (process isolation); system_design §13.1 (adapter processes)
- **Inputs / prerequisites:** P1.13 (adapter protocol), P1.21 (security policy).
- **Steps:**
  1. Specify the isolation rule: external tools and adapter processes run with restricted permissions (no write access outside their working directory and the declared output paths; no network access unless the adapter's declared capabilities require it and the configuration explicitly enables it).
  2. Specify the failure rule: an external tool that cannot run under the restriction fails with ERROR and a clear reason — it is never silently granted wider permissions to "make it work".
  3. Specify the Windows/Linux notes: the rule is platform-neutral in wording; platform-specific mechanisms (seccomp, AppArmor, Windows job objects) are NOT mandated here — record them as implementation options for the phase that needs them, with a note that the mechanism must be verified on the target platform.
  4. Record the rule in `docs/threat-model/repo-policy.md` (P1.21) or a companion file, and reference it from P1.13.
- **Deliverable / output:** Process-isolation rule (in the repo policy or companion file).
- **Acceptance criteria / exit check:**
  - [ ] The restricted-permissions rule is stated with its scope (directories, network).
  - [ ] The fail-closed rule for tools that cannot run restricted is stated.
  - [ ] No platform-specific mechanism is mandated without verification.
- **Owner role:** Security + platform engineering
- **Dependencies:** P1.13, P1.21
- **Verification method:** Read the rule; check P1.13 references it.
- **Risks / failure modes:** A parser subprocess given full filesystem access "temporarily" and never restricted. Mitigation: the fail-closed rule is an acceptance criterion for every Phase 2 subprocess subtask.

## P1.23 — Define the audit-log format (user, action, environment, result)

- **Objective:** Define what every audit record contains, so the CLI, adapters, and CI all log the same fields.
- **Trace:** system_design §12.2 (audit); system_design §11.1 (manifest fields)
- **Inputs / prerequisites:** P1.11 (CLI skeleton), P1.21 (audit requirement).
- **Steps:**
  1. Define the audit record fields: timestamp (UTC, monotonic where available — record which clock and why), user (OS user), action (command + arguments, with secrets redacted — record the redaction rule), environment (toolchain identity, adapter-protocol version, working directory), result + scope (P1.25 vocabulary).
  2. Define the format: NDJSON, one record per line, to the audit log file (path configurable; default under the workspace's local state directory — record the default).
  3. Define the redaction rule: secrets (tokens, passwords, keys) are never written to audit logs; arguments are logged in redacted form. Record the rule explicitly — a log that leaks a secret is a security failure, not a logging bug.
  4. Implement the audit writer in the CLI skeleton (P1.11) and add a test: run `version`, check the audit record exists with all fields and no secret leakage.
- **Deliverable / output:** Audit-log format definition + CLI audit writer + test.
- **Acceptance criteria / exit check:**
  - [ ] All fields (timestamp, user, action, environment, result + scope) are defined.
  - [ ] The redaction rule is stated.
  - [ ] The CLI writes an audit record for `version` with all fields present.
  - [ ] The test confirms no secret appears in the audit log (negative test with a secret-looking argument).
- **Owner role:** Security + platform engineering (Rust)
- **Dependencies:** P1.11, P1.21
- **Verification method:** Run `version`; inspect the audit record; run the negative test.
- **Risks / failure modes:** Secrets logged in plain text via command arguments. Mitigation: the redaction rule + negative test.

## P1.24 — Define the analysis-version scheme (resolve OQ-18)

- **Objective:** Give analysis versions their own versioning scheme, distinct from the product version, ending the §7.2 conflation.
- **Trace:** system_design §7.2 (`analysis_version: 0.1`); context 07 ("FLAG — §7.2 `analysis_version: 0.1` conflates product version with analysis version"); context 14 OQ-18; Phase 0 P0.28
- **Inputs / prerequisites:** P1.06 (provenance fields exist); Phase 0 `25_oq_coverage.md` (P0.28).
- **Steps:**
  1. Record the problem: §7.2's example edge carries `analysis_version: 0.1`, which is the product version, not an analysis version. Do not treat `0.1` as a meaningful analysis-version identifier.
  2. Define the scheme: analysis versions are named per analysis component (e.g. `dependency-analysis/v1`, `change-analysis/v1`) with SemVer-style major/minor semantics for the analysis logic (major = result-changing semantics; minor = additive detail), recorded independently of the product version.
  3. Specify where the version is recorded: on every dependency edge (`analysis_version` field, P1.06), in the evidence manifest (selection algorithm version field, P1.16), and in the normalised-model provenance (importer/analysis version).
  4. Specify the rule: a result is reproducible only under the same analysis version; changing the analysis version invalidates cached impact results (they must be recomputed, not reused).
  5. Record the decision as a Proposed ADR or in the evidence-schema record (state which).
- **Deliverable / output:** Analysis-version scheme definition + ADR reference.
- **Acceptance criteria / exit check:**
  - [ ] The scheme is defined per analysis component with major/minor semantics.
  - [ ] The three recording locations (edge, manifest, provenance) are named.
  - [ ] The recompute-on-version-change rule is stated.
  - [ ] `analysis_version: 0.1` appears nowhere as a valid analysis version.
- **Owner role:** Principal engineering
- **Dependencies:** P1.06; P0.28
- **Verification method:** Read the scheme; grep the workspace for `analysis_version` values that equal the product version.
- **Risks / failure modes:** An impact cache keyed on product version, silently reusing stale results after the analysis changed. Mitigation: the recompute rule is an acceptance criterion for the Phase 2 cache (if any).

## P1.25 — Implement the result + scope types (never an unqualified PASS)

- **Objective:** Implement the §8.5 result vocabulary and scope record as Rust types, so every command, CI job, and evidence bundle uses the same semantics.
- **Trace:** system_design §8.5; context 07 ("Result vs scope"); Phase 0 P0.12
- **Inputs / prerequisites:** P1.05 (wci-domain), P1.10 (wci-evidence); Phase 0 `10_selection_principles.md` (P0.12).
- **Steps:**
  1. Implement the `RunResult` enum in wci-domain (or the crate P1.04 assigned it to — record the location): `Pass`, `Fail`, `Inconclusive`, `Unsupported`, `Error`, `Cancelled`, with the §8.5 meanings in doc comments.
  2. Implement the `RunScope` struct: `scope_type` (`Full | Impacted | PrioritizedFull`), `executed_tests`, `available_tests`, `omitted_tests`, `selection_reason`. Enforce the invariant `executed + omitted == available` where both are known (record how unknown counts are represented — e.g. `Option<u32>` — and that an unknown count is never silently treated as zero).
  3. Implement the display rule: `Pass` may only be rendered with its scope attached (e.g. `PASS (full: 42/42)`); a bare `PASS` string without scope is a bug. Add a test asserting the display always includes scope.
  4. Implement the CI/CLI serialisation (JSON) for result + scope, used by P1.11's `--json` output and P1.19's CI reporting.
  5. Add unit tests: the invariant holds; `Pass` with `omitted > 0` and `scope_type == Impacted` displays as a scoped pass, never as an unqualified pass.
- **Deliverable / output:** `RunResult` + `RunScope` types with display/serialisation + unit tests.
- **Acceptance criteria / exit check:**
  - [ ] All six §8.5 result values exist with §8.5 meanings.
  - [ ] The scope struct carries all five §8.5 fields.
  - [ ] The executed + omitted == available invariant is enforced or explicitly unknown.
  - [ ] Display always includes scope (tested).
  - [ ] A scoped pass is never rendered as a bare PASS (tested).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.05, P1.10; P0.12
- **Verification method:** `cargo test`; inspect the display test.
- **Risks / failure modes:** A downstream formatter printing bare PASS for an impacted run (the exact error §8.5 exists to prevent). Mitigation: the display test fails the build if scope is ever dropped.

## P1.26 — Implement the clock-domain types (plc_cycles vs monotonic_time, never converted)

- **Objective:** Implement the two clock domains as distinct Rust types so a cycle count can never be silently treated as milliseconds.
- **Trace:** system_design §9.4; system_design §18 ADR-007; context 08 ("Deterministic time handling"); Phase 0 P0.13
- **Inputs / prerequisites:** P1.05 (wci-domain); Phase 0 `11_foundations.md` (P0.13).
- **Steps:**
  1. Implement `PlcCycles` (count of executions of a specified PLC task — the type carries the task identity) and `MonotonicTime` (measured elapsed time from a defined runtime clock) as distinct newtypes with no implicit conversion between them.
  2. Implement the deadline type: a deadline carries its clock domain + the runtime profile it belongs to (a test must name its clock domain and the corresponding runtime profile — §9.4).
  3. Implement the conversion rule: any conversion between domains requires an explicit, named function that takes the runtime profile (task period, scheduling) as input and records its assumptions — there is no `From<PlcCycles> for Duration` and no default conversion. A ten-cycle deadline on a 10 ms task is NOT automatically 100 ms.
  4. Record the third domain (`simulation_time`) as a future addition, not implemented here.
  5. Add unit tests: attempting the conversion without a profile does not compile (or fails explicitly — record which mechanism is used); a deadline without a named clock domain cannot be constructed.
- **Deliverable / output:** Clock-domain types + deadline type + unit tests.
- **Acceptance criteria / exit check:**
  - [ ] `PlcCycles` and `MonotonicTime` are distinct types with no implicit conversion.
  - [ ] Deadlines carry a clock domain + runtime profile.
  - [ ] No silent cycles→milliseconds conversion exists (grep for `Duration::from_millis` applied to a cycle count — zero hits).
  - [ ] `simulation_time` is recorded as future, not implemented.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.05; P0.13
- **Verification method:** `cargo test`; compile-fail test (or explicit-error test) for the unprofiled conversion.
- **Risks / failure modes:** A helper that multiplies cycles by a nominal period and calls it a deadline. Mitigation: the type system (or explicit error) blocks it; the grep check catches workarounds.

## P1.27 — Run the dependency + licence audit (repeat of P1.20, with findings dispositioned)

- **Objective:** Re-run the dependency inventory at the end of Phase 1 and disposition every finding from P1.20 — nothing carries silently into Phase 2.
- **Trace:** system_design §16 Gate 5 (licensing audits); system_design §12.2 (dependency security); Phase 0 P0.20
- **Inputs / prerequisites:** P1.20 (inventory + findings); all Phase 1 dependencies.
- **Steps:**
  1. Regenerate the dependency inventory from the lockfile and compare with P1.20's inventory; list added/removed/updated dependencies.
  2. For each P1.20 finding, record its disposition: fixed (dependency replaced/pinned), accepted as a documented risk (with owner + revisit date), or escalated to the licence decision (P0.20).
  3. Flag any dependency that is unmaintained (check the primary source — repo activity/releases page — for each new dependency added in this phase).
  4. Record the audit in `docs/verification/dependency-inventory.md` as a dated second entry (do not overwrite P1.20's entry).
- **Deliverable / output:** Updated inventory (dated second entry) + findings dispositions.
- **Acceptance criteria / exit check:**
  - [ ] The inventory is regenerated from the lockfile and diffed against P1.20.
  - [ ] Every P1.20 finding has a disposition.
  - [ ] No unmaintained dependency is adopted without a documented risk + owner + revisit date.
  - [ ] The licence is still UNDECIDED (no publication).
- **Owner role:** Legal + platform engineering
- **Dependencies:** P1.20
- **Verification method:** Diff the two inventory entries; check each disposition.
- **Risks / failure modes:** Findings carried forward without disposition until Gate 5. Mitigation: this subtask is a Phase 1 exit-gate item (P1.31).

## P1.28 — Set up the test harness (unit / integration / property / conformance)

- **Objective:** Provide the test directory structure and the conventions for the four test kinds §13.1 names.
- **Trace:** system_design §13.1 (`tests/`); system_design §15 (verification methodology)
- **Inputs / prerequisites:** P1.01; P1.19 (CI runs the tests).
- **Steps:**
  1. Create `tests/unit/`, `tests/integration/`, `tests/property/`, `tests/conformance/` with a `README.md` in `tests/` defining each kind: unit (single crate, no I/O); integration (multiple crates, local SQLite/filesystem allowed, no PLC); property (determinism, round-trip, invariant tests — e.g. serialisation determinism from P1.07, scope invariant from P1.25); conformance (spec-driven tests — e.g. the adapter-protocol conformance test from P1.13, schema validation from P1.17).
  2. Record the rule: no test in any kind may contact a PLC, a vendor tool, or the network. A test that needs a PLC is a Phase 5+ test, not a Phase 1 test.
  3. Add one example test per kind (using already-existing functionality) so the harness is proven to run.
  4. Wire the four kinds into CI (P1.19) or record the single `cargo test --workspace` invocation that covers them.
- **Deliverable / output:** `tests/` structure + conventions README + one example test per kind.
- **Acceptance criteria / exit check:**
  - [ ] All four directories exist with the conventions recorded.
  - [ ] The no-PLC/no-network rule is stated.
  - [ ] One example test per kind exists and passes in CI.
- **Owner role:** Platform engineering
- **Dependencies:** P1.01, P1.19
- **Verification method:** `cargo test --workspace`; CI run record.
- **Risks / failure modes:** A conformance test that shells out to a vendor tool and passes only on one engineer's machine. Mitigation: the no-PLC/no-network rule is enforced by the CI environment (no vendor tools installed).

## P1.29 — Create the docs skeleton (architecture, design-decisions, standards, verification, threat-model)

- **Objective:** Create the documentation structure §13.1 names, with the ADR register filed as proposed and the threat model explicitly still open.
- **Trace:** system_design §13.1 (`docs/`); system_design §18; context 14
- **Inputs / prerequisites:** P1.01; Phase 0 `12_adr_register.md` (P0.14), `19_deployment_and_security.md` (P0.22), `20_open_gaps.md` (P0.23).
- **Steps:**
  1. Create `docs/architecture/`, `docs/standards/`, `docs/design-decisions/`, `docs/verification/`, `docs/threat-model/` with a `README.md` in each stating its purpose and contents.
  2. File ADR-001–012 under `docs/design-decisions/` as proposed ADRs (one file each, `ADR-001.md` … `ADR-012.md`), transcribed from Phase 0 P0.14 with status Proposed. Add the P1.04 mapping decision and the P1.12 protocol decision as new Proposed ADRs (next numbers).
  3. Place the standards table (P0.09) under `docs/standards/` (as a reference copy that cites the Phase 0 freeze record — do not fork the content; record the Phase 0 file as authoritative).
  4. Place the dependency inventory (P1.20/P1.27) under `docs/verification/`.
  5. Place the repo security policy (P1.21) under `docs/threat-model/` with the explicit note that the threat model itself is OPEN (OQ-28) and this file is policy, not the threat model.
- **Deliverable / output:** `docs/` skeleton + 12 proposed ADR files + new Proposed ADRs + standards reference + inventory + policy.
- **Acceptance criteria / exit check:**
  - [ ] All five `docs/` directories exist with purpose READMEs.
  - [ ] ADR-001–012 exist as files, all status Proposed.
  - [ ] The P1.04 and P1.12 decisions exist as Proposed ADRs.
  - [ ] The threat-model directory states OQ-28 is open.
- **Owner role:** Principal engineering + platform engineering
- **Dependencies:** P1.01; P0.14, P0.22, P0.23
- **Verification method:** List the docs tree; read each ADR's status line.
- **Risks / failure modes:** A Proposed ADR file edited to "Accepted" without a decision venue. Mitigation: ADR status changes require a recorded venue (stated in each file's header).

## P1.30 — Re-check the Phase 0 gate outcome and assign Phase 1 owners

- **Objective:** Confirm Phase 1 is authorised to proceed and that every Phase 1 subtask has a named owner role (and, where the project assigns them, named people).
- **Trace:** system_design §16 Gate 0 → Gate 1; Phase 0 P0.32, P0.33
- **Inputs / prerequisites:** P0.32 (gate outcome), P0.33 (handover); P1.01–P1.29.
- **Steps:**
  1. Read the P0.32 gate record: if the outcome is fail, STOP — record the blockers and do not proceed to the exit-gate review (P1.31). If pass with conditions, list each condition and its owner here.
  2. Assign an owner role to every P1 subtask (the ledger already names roles; this step confirms or corrects them) and record named people where the project has assigned them (do not invent names).
  3. Confirm the Gate 1 entry condition: the supported-toolchain decision record and minimal executable test environment are Gate 0's deliverables — Phase 1 does not produce them (spikes are Gate 0 work, P0.17); record their status as reported by Gate 0 (done / in progress / blocked) without claiming Phase 1 did them.
- **Deliverable / output:** Gate re-check note + owner assignments + Gate 0 deliverable status.
- **Acceptance criteria / exit check:**
  - [ ] The P0.32 outcome is recorded (pass / pass with conditions / fail).
  - [ ] If fail, Phase 1 stops here (no exit-gate review is held).
  - [ ] Every P1 subtask has a confirmed owner role.
  - [ ] Gate 0 deliverables are reported with their status, not claimed as Phase 1 work.
- **Owner role:** Principal engineering
- **Dependencies:** P0.32, P0.33
- **Verification method:** Read the P0.32 record and this note side by side.
- **Risks / failure modes:** Proceeding after a failed gate; claiming Gate 0's toolchain decision as Phase 1 output. Mitigation: the stop rule is explicit in the acceptance criteria.

## P1.31 — Hold the Phase 1 exit-gate review

- **Objective:** Hold the review that authorises Phase 2, verifying the foundation is real (builds, tests pass, contracts exist) and the open items are carried, not dropped.
- **Trace:** system_design §16 Gate 1; context 06, 10
- **Inputs / prerequisites:** P1.01–P1.30; all Phase 1 deliverables.
- **Steps:**
  1. Verify the foundation builds: `cargo build --workspace`, `cargo test --workspace`, `cargo clippy --workspace -- -D warnings`, `cargo fmt --check` — attach the outputs. (Per the project's working mode, the implementing agent writes the code; the build/test run is the verification gate. If the run has not happened, the gate outcome is "not verified", not "pass".)
  2. Verify the contract inventory: all crates from P1.04 exist with the traits/types specified; no algorithm (diff, closure, selection, execution) is implemented anywhere (grep check, P1.08/P1.10).
  3. Verify the decisions: hash algorithm named (P1.15); manifest schema defined (P1.16); adapter protocol decided + specified (P1.12/P1.13); module→crate mapping decided (P1.04); analysis-version scheme defined (P1.24).
  4. Verify the audits: dependency inventory dispositions complete (P1.27); licence still UNDECIDED; no safety/certification claim; `docs/foundations/*` and `docs/context/*` untouched; nothing committed/pushed by this ledger work unless the coordinator ordered it.
  5. Record the outcome (pass / pass with conditions / fail) with conditions or blocking items, and any dissent.
- **Deliverable / output:** `28_exit_gate_review.md` (Phase 1): build/test outputs, contract inventory check, decision check, audit check, outcome.
- **Acceptance criteria / exit check:**
  - [ ] Build/test/clippy/fmt outputs are attached (or the gate records "not verified").
  - [ ] No algorithm is implemented anywhere in Phase 1 crates.
  - [ ] All five Phase 1 decisions (P1.04, P1.12, P1.15, P1.16, P1.24) are recorded.
  - [ ] The gate outcome is recorded with conditions/blockers/dissent.
- **Owner role:** Principal engineering (gate chair)
- **Dependencies:** P1.01–P1.30
- **Verification method:** Inspect the attached outputs and the decision records.
- **Risks / failure modes:** A gate passed on verbal assurance while the build was never run. Mitigation: the "not verified" outcome exists precisely for that case.

## P1.32 — Hand over to Phase 2 (project ingestion / PLC frontends)

- **Objective:** Deliver a handover pack that lets Phase 2 start from the foundation without re-deciding it.
- **Trace:** system_design §16 Gate 1 → Gate 2 (ingestion is Gate 1; dependency/change is Gate 2); `CONTEXT.md` (this phase)
- **Inputs / prerequisites:** P1.31; all Phase 1 deliverables.
- **Steps:**
  1. List every Phase 1 deliverable with location and status (crate, spec, decision, audit).
  2. List the open items Phase 2 inherits, in priority order: OQ-01 (language/backend/scenario still open — Phase 2 evaluation spikes must not assume ST/Beremiz); parser-evaluation verdicts not yet made (P2.03–P2.06); MatIEC / Rust `plcopen` / PLCverif / iec-checker versions UNVERIFIED (Phase 1 `RESEARCH.md` §5); licence UNDECIDED; Gate 0 spikes status (from P1.30); OQ-24 (coverage source varies by runtime — no coverage claim until measured).
  3. State the Phase 2 entry condition: the P1.31 gate outcome is pass or pass-with-conditions, with every condition listed here with its owner.
  4. State what Phase 2 must NOT do: no change/dependency algorithm (Phase 3), no execution adapter (Phase 5), no PLC interpreter (ADR-002 — never), no silent approximation of unsupported constructs.
- **Deliverable / output:** `29_handover_pack.md`: deliverable index, inherited open items, Phase 2 entry condition, must-not list.
- **Acceptance criteria / exit check:**
  - [ ] Every Phase 1 deliverable is listed with location and status.
  - [ ] All inherited open items above are listed.
  - [ ] The Phase 2 entry condition names the P1.31 gate outcome.
  - [ ] The must-not list is present.
- **Owner role:** Principal engineering
- **Dependencies:** P1.31
- **Verification method:** Cross-check the pack against `CHECKLIST.md` and the Phase 2 `CONTEXT.md` "Prior-phase outputs consumed" section.
- **Risks / failure modes:** An open item dropped in handover and rediscovered mid-Phase-2 as a blocking surprise. Mitigation: the pack is verified against the Phase 1 `RESEARCH.md` UNVERIFIED list.
