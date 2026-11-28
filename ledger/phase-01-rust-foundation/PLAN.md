# PLAN — Phase 1: Rust Foundation and Repository

| Field | Value |
|---|---|
| Phase | Phase 1 — Rust foundation + repo |
| Foundations trace | system_design §6, §13, §16 Gate 0/1; context 06 + 10 |
| Ledger | `ledger_phase_1.md` (P1.01–P1.32) |
| Status | Planning only — no code, no decisions recorded |

## 1. Scope

### In scope

- Repository skeleton per §13.1 (directories only, no empty crates).
- Virtual Cargo workspace (resolver 3, members glob, shared package/dependencies/lints tables) + pinned Rust toolchain (1.100.1, re-verified at execution).
- Module→crate mapping decision (OQ-16) and the creation of the crates it authorises: wci-domain, wci-project, wci-normalize, wci-change, wci-dependency, wci-contract, wci-test-spec, wci-selection, wci-execution, wci-trace, wci-evidence (+ the P1.04 homes for assertion-engine and ci-integrations).
- CLI skeleton (`apps/workcell-cli/`) with the command surface and a working `version` command; all other commands are explicit not-implemented stubs.
- Adapter-protocol decision (P1.12 — hand-roll vs jsonrpsee vs lsp-server pattern; jsonrpc-core rejected) and the v1 specification (P1.13) with a conformance test.
- SQLite storage (rusqlite 0.42.0, bundled SQLite 3.54.1) for metadata + run indexes; versioned migrations.
- Hash-algorithm decision (OQ-25) + single hashing function; evidence-manifest JSON schema (OQ-26); JSON Schema validation tooling for `schemas/`.
- Dependency rule (machine-checked) + CI (GitHub Actions: fmt, clippy -D warnings, tests, schema validation, dependency check).
- Licence audit preparation (inventory, no decision) + repeat audit with dispositions; security baseline as repo policy; process-isolation rule; audit-log format.
- Analysis-version scheme (OQ-18); result + scope types (§8.5); clock-domain types (§9.4).
- Test harness (unit/integration/property/conformance); docs skeleton with ADR-001–012 filed as proposed; gate re-check, exit-gate review, handover to Phase 2.

### Non-goals (must NOT be built or decided here)

- No PLC parser (no PLCopen XML parsing, no ST parsing) — Phase 2.
- No change/dependency algorithm (no diff, no closure, no selection logic) — Phases 3–4. Crates created here carry traits and types only; unimplemented methods return explicit errors, never plausible-looking empty results.
- No execution adapter, no backend, no test execution against any PLC — Phase 5.
- No PLC interpreter, ever (ADR-002).
- No language/backend/scenario freeze (OQ-01 still open); no spike verdicts (Gate 0 work, P0.17).
- No licence decision (OQ-04, UNDECIDED); no publication; no threat model (OQ-28 — the repo policy in P1.21 is policy, not the threat model).
- No safety/certification claims. No benchmark, no corpus, no mutation testing.
- No edits to `docs/foundations/*` or `docs/context/*`, no commits or pushes from this ledger work unless the coordinator orders it.

## 2. Decisions in play

| Decision | Status in Phase 1 | Trace |
|---|---|---|
| Module→crate mapping (OQ-16) | Decided here (P1.04) as Proposed ADR | §6.2 vs §13.1 |
| Adapter protocol implementation (OQ-17) | Decided here (P1.12/P1.13) as Proposed ADR; jsonrpc-core rejected | §13.1 |
| Hash algorithm (OQ-25) | Decided here (P1.15) | §11.1–§11.2 |
| Manifest JSON schema (OQ-26) | Defined here (P1.16) | §11.1 |
| Analysis-version scheme (OQ-18) | Defined here (P1.24) | §7.2 |
| Rust toolchain (1.100.1) | Pinned here (P1.03), re-verified at execution | §13.1 |
| rusqlite 0.42.0, bundled SQLite 3.54.1 | Pinned here (P1.14), re-verified at execution | §13.2 |
| ADR-001–012 | PROPOSED (filed as files, P1.29); none accepted | §18 |
| OQ-01 (language/backend/scenario) | OPEN — untouched by this phase | §17 vs main.md §11 |
| Licence | UNDECIDED | OQ-04 |
| Threat model | OPEN (OQ-28) | §13.1 |

## 3. Component breakdown

| Component | Subtasks | Consumed by |
|---|---|---|
| Repo skeleton + workspace + toolchain | P1.01–P1.03 | Every later phase (build environment) |
| Module→crate mapping | P1.04 | Every crate creation |
| Domain + project + normalise crates | P1.05–P1.07 | Phase 2 importers |
| Change + dependency contract crates | P1.08 | Phase 3 algorithms |
| Contract + test-spec schema crates | P1.09 | Phase 3 contracts/tests |
| Selection/execution/trace/evidence contract crates | P1.10 | Phases 4–5 |
| CLI skeleton | P1.11 | Every later command |
| Adapter protocol decision + v1 spec | P1.12–P1.13 | Phase 2 adapters, Phase 5 backends |
| SQLite storage + migrations | P1.14 | Phase 2 persistence |
| Hash algorithm + manifest schema + schema validation | P1.15–P1.17 | Phase 2 fingerprints, Phase 4 evidence |
| Dependency rule + CI | P1.18–P1.19 | Every later phase |
| Licence inventory + security policy + isolation + audit log | P1.20–P1.23 | Gate 5 audit; every adapter/subprocess |
| Analysis versions + result/scope + clocks | P1.24–P1.26 | Phases 2–5 (types used everywhere) |
| Audit repeat + test harness + docs skeleton | P1.27–P1.29 | Phase 1 gate; later phases |
| Gate re-check + exit review + handover | P1.30–P1.32 | Phase 2 entry |

## 4. Data contracts

Contracts defined as code (types/traits) and schemas in this phase:

| Contract | Home | Format |
|---|---|---|
| Domain entities (§7.1, 12 types) | `crates/wci-domain/` (P1.05) | Rust types |
| Identity + provenance (Resolved/Unresolved; origin/confidence/analysis_version) | `crates/wci-project/` (P1.06) | Rust types |
| Normalised model + canonical serialisation | `crates/wci-normalize/` (P1.07) | Rust types |
| Change/dependency traits (9 node types, 8 relations, §8.1 ten inputs) | `crates/wci-change/`, `crates/wci-dependency/` (P1.08) | Rust traits |
| Contract/test-spec DRAFT shapes | `crates/wci-contract/`, `crates/wci-test-spec/` (P1.09) | Rust types (DRAFT) |
| Selection modes, backend trait (12 ops + 8 capabilities), trace event, manifest struct | `crates/wci-selection/`, `wci-execution/`, `wci-trace/`, `wci-evidence/` (P1.10) | Rust traits/types |
| Adapter protocol v1 | `schemas/adapter-protocol/v1.md` (P1.13) | Spec + conformance test |
| Evidence manifest v1 | `schemas/evidence/manifest-v1.json` (P1.16) | JSON Schema |
| Result + scope types | wci-domain (P1.25) | Rust types |
| Clock-domain types | wci-domain (P1.26) | Rust newtypes |

Rule: later phases implement against these contracts; they do not re-define them. A change to a frozen contract requires a new ADR and a re-run of the affected gate. Subtask deliverables named here (crates, schemas, docs) are created when the subtask executes; this ledger delivery itself contains exactly the five files `ledger_phase_1.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md`.

## 5. Interfaces

- **Inputs:** Phase 0 handover (P0.33) + gate outcome (P0.32); system_design §§6, 13, 16; context 06 + 10; `RESEARCH.md` (primary-source checks, cut-off 28 Nov 2026).
- **Outputs:** the workspace, crates, CLI skeleton, protocol spec, schemas, CI, docs skeleton — all under the repo root per §13.1 — plus the Phase 2 handover pack.
- **External interfaces defined here:** the adapter protocol v1 (core ↔ adapter processes over stdio); the CLI command surface; the manifest JSON schema; the SQLite schema (migration v1).

## 6. Sequencing

1. Skeleton + workspace + toolchain (P1.01–P1.03).
2. Mapping decision (P1.04) — gates ALL crate creation.
3. Crates in dependency order: wci-domain (P1.05) → wci-project (P1.06) → wci-normalize (P1.07) → contract crates (P1.08–P1.10) → CLI (P1.11).
4. Adapter protocol: spike decision (P1.12) → v1 spec + conformance (P1.13).
5. Storage (P1.14) → hash (P1.15) → manifest schema (P1.16) → schema validation (P1.17).
6. Guardrails in parallel: dependency rule (P1.18), CI (P1.19), licence inventory (P1.20), security policy (P1.21), isolation (P1.22), audit log (P1.23).
7. Cross-cutting types: analysis versions (P1.24), result/scope (P1.25), clocks (P1.26).
8. Verification: audit repeat (P1.27), test harness (P1.28), docs skeleton (P1.29).
9. Gate re-check (P1.30), exit review (P1.31), handover (P1.32).

Relative effort: this is a foundation-building phase. The dominant costs are the mapping decision (P1.04), the protocol spike (P1.12), and the schema work (P1.15–P1.17) — each is a decision, not just code. No calendar dates are asserted; dates are assigned at the Phase 1 gate.

## 7. Roles

| Role | Responsibilities |
|---|---|
| Platform engineering (Rust) | Workspace, crates, CLI, storage, schemas, CI, test harness |
| Principal engineering | Mapping decision, protocol decision, hash/manifest/analysis-version decisions, docs skeleton, gate chair, handover |
| Security | Security policy, isolation rule, audit-log format |
| Legal | Licence inventory (with platform engineering) |

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Crates created before the mapping decision | P1.04 gates all crate creation; crate order is checked |
| jsonrpc-core adopted (unmaintained) | P1.12 spike with the primary-source finding; rejection is explicit |
| A "quick" algorithm slipped into a contract crate | Unimplemented methods return explicit errors; grep checks in P1.08/P1.10/P1.31 |
| A stub CLI command exiting 0 | Exit-code checks in P1.11 acceptance criteria |
| Versions drifting between ledger and build | Re-verification steps in P1.03/P1.14; toolchain file is the source of truth |
| Domain depending on infrastructure | Machine-checked dependency rule (P1.18) running in CI |
| Scope invariant dropped in display | Display test in P1.25 (PASS always carries scope) |
| Cycles silently converted to milliseconds | Distinct newtypes (P1.26); no implicit conversion |

## 9. What must NOT be built yet

Anything in §1 of this plan's non-goals. In particular: no PLC parser, no diff/closure/selection algorithm, no execution adapter, no test execution, no PLC interpreter, no benchmark. The adapter protocol is specified and conformance-tested with stubs only.
