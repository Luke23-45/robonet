# CHECKLIST — Phase 1: Rust Foundation and Repository (Gate 1 entry)

Exit gate: *the repo builds and tests green on the pinned toolchain; every
crate from the P1.04 mapping exists with its specified contracts and no
algorithm implemented; the adapter protocol is decided and specified with a
passing conformance test; the hash algorithm is named; the manifest schema is
defined; and Phase 2 is authorised to start on that basis — or the gate fails
with recorded blockers.*

Each item needs **evidence** (a named artefact + location), not assertion.
Tick an item only when the evidence exists and is linked. All items are
unchecked: this is a planning ledger; nothing has been executed.

## Repository and workspace

- [ ] Repo skeleton per §13.1 exists; no crate contains a `Cargo.toml` before P1.04; root README states thesis, safety boundary, licence UNDECIDED — Evidence: repo tree + `README.md` (P1.01)
- [ ] Virtual manifest: `[workspace]` without `[package]`; `resolver = "3"` explicit; `members = ["crates/*"]`; shared package/dependencies/lints tables; no licence asserted — Evidence: root `Cargo.toml` (P1.02)
- [ ] Toolchain pinned (1.100.1, re-verified at execution from the release notes); `rustfmt` + `clippy`; edition 2024 — Evidence: `rust-toolchain.toml` + re-verification record (P1.03)

## Crates

- [ ] Module→crate mapping decided (13 modules → homes; assertion-engine + ci-integrations named); Proposed ADR filed; no crate created before the decision — Evidence: `docs/architecture/module-crate-mapping.md` (P1.04)
- [ ] wci-domain: 12 §7.1 entities; no infra/adapter dependency; tests pass — Evidence: `crates/wci-domain/` (P1.05)
- [ ] wci-project: project entities; `IdentityStatus::Unresolved`; provenance fields; no name-only matching — Evidence: `crates/wci-project/` (P1.06)
- [ ] wci-normalize: normalised model + provenance; deterministic canonical serialisation (tested); normalisation limit recorded — Evidence: `crates/wci-normalize/` (P1.07)
- [ ] wci-change + wci-dependency: 9 node types, 8 relations, §8.1 ten-input checklist; NO algorithm; unimplemented = explicit error — Evidence: `crates/wci-change/`, `crates/wci-dependency/` (P1.08)
- [ ] wci-contract + wci-test-spec: DRAFT types; no canonical state machine; six §9.2 semantics; OQ-20/21/22 warnings recorded — Evidence: `crates/wci-contract/`, `crates/wci-test-spec/` (P1.09)
- [ ] wci-selection/execution/trace/evidence: 3 modes; 12 backend ops + 8 capabilities; §11.3 trace fields; 13 manifest fields; assertion-engine + ci-integrations per P1.04; NO logic — Evidence: the four crates (P1.10)
- [ ] workcell-cli: 6 commands; only `version` works; stubs return explicit ERROR (non-zero exit); `--json` carries result + scope — Evidence: `apps/workcell-cli/` (P1.11)

## Protocol, storage, schemas

- [ ] Adapter protocol decided (jsonrpc-core rejected with primary-source reason; 3 options scored; jsonrpsee stdio resolved from a primary source); versioning policy states negotiation + fail-closed mismatch — Evidence: `docs/architecture/adapter-protocol-decision.md` (P1.12)
- [ ] Adapter protocol v1 specified (framing, messages, errors, 12 ops + `get_capabilities` + `get_version`, versioning, security); conformance test passes incl. mismatch case — Evidence: `schemas/adapter-protocol/v1.md` (P1.13)
- [ ] rusqlite 0.42.0 re-verified at execution; `bundled` for the CLI; migration v1 (metadata + run indexes); no bodies in SQLite; integration tests pass — Evidence: workspace deps + migrations (P1.14)
- [ ] Hash algorithm named (one, with evaluation + ADR); hash-limit rule recorded; single hashing function; known-answer tests pass — Evidence: decision record + function (P1.15)
- [ ] Manifest JSON schema v1: 13 §11.1 fields + required scope record; immutability rule; validation tests pass — Evidence: `schemas/evidence/manifest-v1.json` (P1.16)
- [ ] Schema validation tooling: validator choice recorded with maintenance status; every schema tested; examples exist — Evidence: validation suite + `schemas/evidence/examples/` (P1.17)

## Guardrails and types

- [ ] Dependency rule machine-checked (allow-list recorded; negative test passed; runs in CI) — Evidence: `docs/architecture/dependency-rule.md` + CI step (P1.18)
- [ ] CI green: fmt, clippy (-D warnings), tests, schema validation, dependency check; toolchain matches the pin — Evidence: workflow + green run (P1.19)
- [ ] Licence inventory complete (every direct dep + licence; findings flagged; no publication) — Evidence: `docs/verification/dependency-inventory.md` (P1.20)
- [ ] Security policy: local-first, no-network-by-default, no-production-connectivity; secrets check runs in CI; marked policy, NOT the threat model — Evidence: `docs/threat-model/repo-policy.md` (P1.21)
- [ ] Process-isolation rule stated (restricted permissions; fail-closed); no platform mechanism mandated unverified — Evidence: repo policy / companion file (P1.22)
- [ ] Audit-log format defined (all fields + redaction rule); CLI writes records; negative secret test passes — Evidence: format doc + CLI writer (P1.23)
- [ ] Analysis-version scheme defined (per-component, major/minor; 3 recording locations; recompute rule); `analysis_version: 0.1` nowhere valid — Evidence: scheme doc + ADR (P1.24)
- [ ] Result + scope types: 6 values, 5 scope fields, invariant enforced, display always includes scope (tested) — Evidence: wci-domain types (P1.25)
- [ ] Clock-domain types: distinct newtypes, no implicit conversion, deadlines carry domain + profile, no silent conversion — Evidence: wci-domain types (P1.26)

## Audit, harness, docs, gate

- [ ] Dependency audit repeated (diff vs P1.20; every finding dispositioned; no unmaintained dep without documented risk) — Evidence: inventory, second dated entry (P1.27)
- [ ] Test harness: 4 kinds with conventions; no-PLC/no-network rule; one example test per kind passing — Evidence: `tests/` + README (P1.28)
- [ ] Docs skeleton: 5 directories; ADR-001–012 filed as Proposed; P1.04 + P1.12 decisions as Proposed ADRs; OQ-28 open stated — Evidence: `docs/` tree (P1.29)
- [ ] Phase 0 gate re-check done (P0.32 outcome recorded; conditions listed; Gate 0 deliverables reported, not claimed) — Evidence: gate re-check note (P1.30)
- [ ] Exit-gate review held; build/test/clippy/fmt outputs attached (or "not verified"); no algorithm anywhere; outcome recorded — Evidence: `28_exit_gate_review.md` (P1.31)
- [ ] Handover pack lists every deliverable + inherited open items + Phase 2 entry condition — Evidence: `29_handover_pack.md` (P1.32)

## Gate outcome

- Outcome: ☐ Pass ☐ Pass with conditions ☐ Fail → **NOT HELD — requires the human reviewer groups; see `28_exit_gate_review.md` (P1.31)**
- Conditions / blocking items: ______________________
- Reviewers (names + groups): ________ (to be recorded at the gate meeting)
- Date: ________ (date of the gate meeting)
