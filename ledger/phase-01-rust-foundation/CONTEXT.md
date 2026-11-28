# CONTEXT — Phase 1: Rust Foundation and Repository

## Background

Workcell CI is a modular local-first application with replaceable project and execution adapters — a modular monolith, not microservices, not a distributed platform, not a PLC simulator built from scratch (system_design §6). The isolation boundary matters more than the number of services (system_design §13). Existing execution systems remain authoritative for the program execution they actually provide; Workcell CI owns orchestration, selection, contracts, and evidence — not the PLC's execution engine (§6.1).

Phase 1 builds the foundation that everything else stands on: the repo, the workspace, the domain contracts, storage, the adapter protocol, and the guardrails (CI, dependency rule, security policy). It deliberately builds NO algorithm: the change/dependency/selection/execution crates created here carry traits and types only. A foundation that already contains a "quick" algorithm would be mistaken for the real one in every later phase.

## Key foundation sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §6 (§6.1–§6.3) | Modular monolith; 13 modules; source vs runtime model |
| system_design §7.1–§7.2 | Entities; identity rule; dependency graph + provenance |
| system_design §8.1–§8.5 | Change inputs; pipeline; modes; fallback; result/scope |
| system_design §9.1–§9.4 | Contract sketch; signal semantics; test format; clock domains |
| system_design §10.1–§10.4 | Backend interface, capabilities, categories, no-interpreter rule |
| system_design §11.1–§11.4 | Manifest, bundle, trace, comparisons, golden-trace rule |
| system_design §12.1–§12.2 | Deployment model; mandatory security controls |
| system_design §13.1–§13.2 | Repo structure; languages; adapter protocol; storage |
| system_design §16 Gate 0/1 | Gate 0 deliverable (toolchain decision + minimal test env); Gate 1 (comparable snapshots) |
| system_design §17 | Open decisions; spikes A/B/C |
| system_design §18 | ADR-001–012 (PROPOSED) |
| main.md §6E, §7 | Regression evidence; stack table (Rust + Python + YAML/JSON + PLCopen XML + Beremiz + GitHub Actions) |
| context 06 | Architecture, module→crate gap (OQ-16), adapter protocol (OQ-17), storage |
| context 07 | Data model, graph, selection (result/scope, fallback) |
| context 09 | Backends (capabilities, categories, no-interpreter) |
| context 10 | Evidence + CI (hash/manifest gaps, tool versions: Rust 1.100.1, SQLite 3.54.1) |
| context 14 | OQ register (OQ-16, OQ-17, OQ-18, OQ-25, OQ-26) |

## Terminology

- **Virtual manifest:** a root `Cargo.toml` with `[workspace]` but no `[package]`. A virtual workspace has no `package.edition` to infer the resolver from, so `resolver = "3"` must be set explicitly (Cargo Book).
- **Module vs crate:** §6.2 defines 13 conceptual modules; §13.1 proposes 11 crates. They are not the same list (OQ-16). The P1.04 mapping decides how modules map to crates.
- **Adapter protocol:** the versioned interface between adapters and the Rust core; proposed as JSON-RPC over stdio (§13.1). The implementation crate is genuinely undecided (jsonrpc-core is unmaintained — see `RESEARCH.md` §7).
- **Result + scope (§8.5):** every result carries `PASS | FAIL | INCONCLUSIVE | UNSUPPORTED | ERROR | CANCELLED` plus a scope record. A partial-suite PASS is never an unqualified overall PASS.
- **Clock domains (§9.4):** `plc_cycles` vs `monotonic_time` (plus later `simulation_time`). Distinct types; no silent conversion.
- **Analysis version (OQ-18):** the version of an analysis component, distinct from the product version. §7.2's `analysis_version: 0.1` conflates the two.
- **DRAFT types:** the wci-contract / wci-test-spec shapes from §9.1/§9.3 are illustrative sketches, not a frozen schema (OQ-20, Phase 3).

## Constraints

- No PLC parsing, no change/dependency algorithm, no execution adapter, no test execution in this phase. Unimplemented trait methods return explicit errors, never empty results.
- No language/backend/scenario freeze (OQ-01 OPEN). No spike verdicts — spikes are Gate 0 work.
- Licence UNDECIDED (P0.20): no licence identifier for Workcell CI, no publication.
- Threat model OPEN (OQ-28): the repo policy (P1.21) is policy, not the threat model.
- No safety/certification claims. No edits to `docs/foundations/*` or `docs/context/*`.
- Versions move: Rust 1.100.1 and rusqlite 0.42.0 were verified 28 Nov 2026; re-verify at execution time (P1.03, P1.14).
- The Cargo Book is the authority for workspace mechanics (virtual manifest, resolver, inheritance). The `resolver = "3"` requirement is a hard rule for a virtual workspace.

## Prior-phase outputs consumed

From Phase 0 (all under `ledger/phase-00-product-freeze/`):

| Output | Used by |
|---|---|
| `01_product_thesis.md` (P0.01) | Root README (P1.01) |
| `02_v01_scope.md` (P0.02) | Non-goals in PLAN.md |
| `04_name_and_trademark.md` (P0.04) | Name checks (P1.01) |
| `06_research_base.md` (P0.06–P0.08) | Research context for spikes |
| `07_standards.md` (P0.09) | `docs/standards/` reference (P1.29) |
| `09_safety_boundary.md` (P0.11) | Root README, every crate doc header |
| `10_selection_principles.md` (P0.12) | Result/scope types (P1.25) |
| `11_foundations.md` (P0.13) | Clock-domain types (P1.26) |
| `12_adr_register.md` (P0.14) | ADR files (P1.29) |
| `13_open_decisions.md` (P0.15–P0.16) | OQ-01 carried open |
| `14_gate0_spikes.md` (P0.17) | Spike status (P1.30) |
| `16_go_no_go.md` (P0.19) | Gate re-check (P1.30) |
| `17_licence.md` (P0.20) | Licence inventory (P1.20/P1.27) |
| `19_deployment_and_security.md` (P0.22) | Security policy (P1.21) |
| `20_open_gaps.md` (P0.23) | "Qualified" rule |
| `23_evidence_gaps.md` (P0.26) | Hash (P1.15), manifest (P1.16) |
| `24_architecture_gaps.md` (P0.27) | Mapping (P1.04), protocol (P1.12) |
| `25_oq_coverage.md` (P0.28) | Analysis version (P1.24) |
| `28_exit_gate_review.md` (P0.32) | Gate re-check (P1.30) |
| `29_handover_pack.md` (P0.33) | Phase 1 entry condition |

## Open questions

1. OQ-01: language/backend/scenario still open — Phase 2 spikes must not assume ST/Beremiz. (P0.16.)
2. OQ-16: resolved by P1.04 in this phase (mapping decision).
3. OQ-17: resolved by P1.12/P1.13 in this phase (protocol decision + versioning policy).
4. OQ-18: resolved by P1.24 in this phase (analysis-version scheme).
5. OQ-25: resolved by P1.15 in this phase (hash algorithm).
6. OQ-26: resolved by P1.16 in this phase (manifest schema).
7. OQ-24: coverage source varies by runtime — no coverage claim until measured (carried to Phase 3+).
8. OQ-04: licence UNDECIDED — carried forward.
9. OQ-28: threat model OPEN — carried forward.
10. Gate 0 spikes: run under Gate 0, not Phase 1 — what is their status at the Phase 1 gate? (P1.30.)
