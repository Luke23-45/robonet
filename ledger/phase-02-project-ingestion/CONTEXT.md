# CONTEXT — Phase 2: Project Ingestion / PLC Frontends

## Background

Phase 2 is the first phase that touches real PLC artefacts. Its job is narrow and load-bearing: import a project revision, fingerprint it, extract the supported symbols and program objects, and produce a normalised representation with source provenance — so that two revisions are comparable (Gate 1). Everything Phase 3 does (change analysis, dependency closure, test selection) stands on the importer being honest about what it saw, what it could not parse, and what it could not identify.

The importer parses for analysis only. Execution stays with existing runtimes (ADR-002). A translation-based approach (e.g. compiling PLC code to Python and running it) is not an execution path for Workcell CI (§3.3).

## Key foundation sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §3.1–§3.3 | Competitive landscape (iec-checker, PLCverif, ESBMC-PLC, RuSTy, MatIEC); no universal intermediate language |
| system_design §4 | PLCopen XML / IEC 61131-10; vendor subsets; task configuration |
| system_design §6.2 | 13 modules (`plc-frontends`, `normalizer`, `graph`) |
| system_design §7.1–§7.3 | Entities; identity rule; dependency graph; unknown-dependency rule |
| system_design §8.1–§8.5 | Ten change inputs; pipeline; modes; fallback; result/scope |
| system_design §9.1–§9.4 | Contract sketch; signal semantics; test format; clock domains |
| system_design §11.1–§11.4 | Manifest, bundle, trace, golden-trace rule |
| system_design §12.2 | Mandatory security controls |
| system_design §13.1–§13.2 | Adapters; process isolation; SQLite + filesystem storage |
| system_design §15.3 | Dantas benchmark as conformance input |
| system_design §16 Gate 1 | Comparable project snapshots |
| system_design §17 | Open decisions (OQ-01) |
| main.md §4, §6, §11 | PLCopen XML; v0.1 scope; ST recommendation |
| context 03 | Standards + interchange (IEC 61131-10, OQ-09 task-config sentences) |
| context 04 | Competitive landscape (iec-checker, PLCverif, ESBMC-PLC, RuSTy, MatIEC, ironplc, blark) |
| context 05 | Dantas benchmark (pinning rule, never v1.2.0) |
| context 07 | Data model, graph, selection (identity rule, provenance, ten inputs) |
| context 09 | Backends (no-interpreter rule, capabilities) |
| context 14 | OQ register (OQ-01, OQ-07, OQ-09, OQ-15, OQ-19) |

## Terminology

- **PLCopen XML / TC6:** the XML exchange format for IEC 61131-3 projects, standardised through IEC 61131-10 (Ed. 1, 2019-04, month precision). TC6 is the schema version the Rust `plcopen` crate targets (v2.01).
- **Supported subset:** the set of language constructs and PLCopen XML elements the importer handles. Everything outside it is reported (P2.19), never silently skipped.
- **Identity (Resolved/Unresolved):** whether an object in a new revision can be determined to correspond to its previous version. A rename is `Unresolved`, never guessed from a name (§7.1).
- **Fingerprint:** a content hash of the canonical serialisation (project hash) or of the configuration (configuration hash) — separate hashes, one algorithm (P1.15).
- **Snapshot:** an immutable, fingerprint-addressed directory holding the original imported files byte-for-byte plus `import.json`.
- **Comparable snapshots:** two snapshots of the same project, same importer version, same supported-subset definition — so their diff is the project's change, not importer noise.
- **Conformance input:** the Dantas corpus used to test the importer's parsing/verification behaviour — NOT a regression-selection benchmark (§15.3).

## Constraints

- No change/dependency algorithm, no test selection, no execution adapter, no test execution in this phase.
- No PLC interpreter, ever (ADR-002).
- No language freeze (OQ-01 OPEN). ST is a spike priority, not a decision.
- No FBD/LD/SFC parser claimed as verified.
- No version pinned without a primary source (P2.03–P2.06, P2.31).
- Dantas pin: v1.3.0+ by record/DOI, never v1.2.0.
- Imported projects are untrusted input: no XXE, no path traversal, no execution of project code (P2.27).
- No safety/certification claims. No edits to `docs/foundations/*` or `docs/context/*`.
- Versions move: every parser/tool version in `RESEARCH.md` was verified 28 Nov 2026; re-verify at execution time (P2.31).

## Prior-phase outputs consumed

From Phase 0 (all under `ledger/phase-00-product-freeze/`):

| Output | Used by |
|---|---|
| `01_product_thesis.md` (P0.01) | Import scope |
| `06_research_base.md` (P0.06–P0.08) | ISSRE/Dantas/UNVERIFIED studies context |
| `07_standards.md` (P0.09) | IEC 61131-10 edition/date |
| `08_interchange.md` (P0.10) | CODESYS subset warning |
| `13_open_decisions.md` (P0.15–P0.16) | OQ-01 carried open |
| `14_gate0_spikes.md` (P0.17) | Spike status (Siemens/CODESYS/Beremiz) |
| `23_evidence_gaps.md` (P0.26) | Hash/manifest (already decided in Phase 1) |
| `24_architecture_gaps.md` (P0.27) | Mapping/protocol (already decided in Phase 1) |
| `28_exit_gate_review.md` (P0.32) | Gate pattern |
| `29_handover_pack.md` (P0.33) | Phase 1 entry |

From Phase 1 (all under `ledger/phase-01-rust-foundation/`):

| Output | Used by |
|---|---|
| wci-domain / wci-project / wci-normalize (P1.05–P1.07) | Importer output model (P2.10–P2.12) |
| wci-change / wci-dependency (P1.08) | Graph nodes/edges (P2.16–P2.18) |
| wci-contract / wci-test-spec (P1.09) | Reference-only entities (P2.10) |
| wci-selection/execution/trace/evidence (P1.10) | Reference-only entities (P2.10) |
| workcell-cli skeleton (P1.11) | Import CLI (P2.23) |
| Adapter protocol decision + v1 spec (P1.12–P1.13) | Subprocess parsers (P2.03, P2.27) |
| SQLite + migrations (P1.14) | Import persistence (P2.24) |
| Hash algorithm (P1.15) | Fingerprinting (P2.08) |
| Manifest schema (P1.16) | Evidence linkage (P2.09) |
| Dependency rule + CI (P1.18–P1.19) | Importer code (P2.08–P2.27) |
| Process isolation (P1.22) | Subprocess parsers (P2.27) |
| Analysis-version scheme (P1.24) | Provenance (P2.12, P2.18) |
| Result + scope types (P1.25) | Error mapping (P2.26) |
| Test harness (P1.28) | Fixture tests (P2.28) |
| `29_handover_pack.md` (P1.32) | Phase 2 entry condition |

## Open questions

1. OQ-01: language/backend/scenario still open — Phase 2 evaluates parsers, does not freeze.
2. OQ-07/OQ-19: confidence semantics undefined — the importer uses local values (P2.12, P2.18).
3. OQ-09: the two Siemens/CODESYS task-configuration sentences are UNVERIFIED — spike recorded (P2.13).
4. OQ-15: Dantas pinning — resolved in P2.07 (v1.3.0+ by record/DOI).
5. Graphical languages (FBD/LD/SFC): no verified parser for analysis — recorded as a gap (P2.04, P2.19).
6. Gate 0 spikes: run under Gate 0, not Phase 2 — what is their status at the Phase 2 gate? (P2.32.)
7. Beremiz 1.6.2 upstream release date: VERIFIED — v1.6.2 published 2026-11-08 (GitHub releases API, confirmed iteration-01; re-confirmed iteration-02). Closed; no re-verification task for P2.28 (P2.28 carries no such task).
