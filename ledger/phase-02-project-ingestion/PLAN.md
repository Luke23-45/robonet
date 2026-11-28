# PLAN — Phase 2: Project Ingestion / PLC Frontends

| Field | Value |
|---|---|
| Phase | Phase 2 — Project ingestion / PLC frontends (Gate 1) |
| Foundations trace | system_design §6.2/§7, §13.1 adapters, §16 Gate 1, PLCopen XML / IEC 61131-10; context 03 + 07 + 09 |
| Ledger | `ledger_phase_2.md` (P2.01–P2.33) |
| Status | Planning only — no code, no decisions recorded |

## 1. Scope

### In scope

- First-language decision input (ST as spike priority, not a freeze — P2.01).
- PLCopen XML import definition (format identification, TC6 schema versions, vendor note — P2.02).
- Parser evaluations on evidence: PLCopen XML parsers (P2.03), ST parsers (P2.04), iec-checker (P2.05), PLCverif/ESBMC-PLC (P2.06) — each with primary-source version checks and a recorded decision or dated recommendation.
- Dantas benchmark pinning for parser/import conformance (never v1.2.0 — P2.07).
- Fingerprinting (project + configuration hashes) and immutable snapshots (P2.08–P2.09).
- Normalised-model entities, identity resolution, provenance/confidence (P2.10–P2.12).
- Task configuration, I/O mappings, library/runtime versions (P2.13–P2.15).
- Dependency graph nodes and edges with provenance/confidence (P2.16–P2.18).
- Unsupported-construct reporting and vendor-subset limits (P2.19–P2.20).
- Project-diff input (§8.1 ten inputs) and comparable snapshots — the Gate 1 deliverable (P2.21–P2.22).
- Import CLI, SQLite persistence, TC6 schema validation, error handling, XML hardening/process isolation (P2.23–P2.27).
- Golden fixtures, Gate 1 criteria, foundations audit, cut-off check, exit-gate review, handover to Phase 3 (P2.28–P2.33).

### Non-goals (must NOT be built or decided here)

- No change/dependency algorithm (no diff closure, no impact analysis, no test selection) — Phase 3. The project-diff input (P2.21) is the input to that algorithm, not the algorithm.
- No execution adapter, no test execution, no PLC execution — Phase 5.
- No PLC interpreter, ever (ADR-002).
- No language freeze (OQ-01 still open); no spike verdicts (Gate 0 work, P0.17).
- No FBD/LD/SFC parser claimed as verified — the graphical gap is recorded, not hidden (P2.04).
- No safety/certification claims. No benchmark claims (Dantas is conformance input, not a selection benchmark — P2.07).
- No edits to `docs/foundations/*` or `docs/context/*`, no commits or pushes from this ledger work unless the coordinator orders it.

## 2. Decisions in play

| Decision | Status in Phase 2 | Trace |
|---|---|---|
| First language | ST as spike priority, NOT frozen (P2.01) | main.md §11 vs §17 |
| PLCopen XML parser | Decided here (P2.03) or dated recommendation | §6.2, §13.1 |
| ST parser | Decided here (P2.04) or dated recommendation | §6.2, §3.3 |
| iec-checker use | Decided here (P2.05) | §3.1 |
| PLCverif / ESBMC-PLC use | Decided here (P2.06) | §3.1 |
| Dantas pin | Pinned here (P2.07), by record/DOI, never v1.2.0 | §15.3 |
| Supported subset | Defined here (P2.02, P2.18–P2.20) | §7.3 |
| OQ-01 (language/backend/scenario) | OPEN — untouched by this phase | §17 vs main.md §11 |
| OQ-09 (task-config sentences) | UNVERIFIED — spike recorded (P2.13) | context 03 |
| OQ-07/OQ-19 (confidence semantics) | OPEN — importer uses local values (P2.12, P2.18) | §7.2 |

## 3. Component breakdown

| Component | Subtasks | Consumed by |
|---|---|---|
| Language decision input + import definition | P2.01–P2.02 | Parser evaluations |
| Parser evaluations (PLCopen XML, ST, iec-checker, formal tools) | P2.03–P2.06 | Importer implementation |
| Dantas conformance pin | P2.07 | Fixtures (P2.28), conformance tests |
| Fingerprinting + snapshots | P2.08–P2.09 | Diff (P2.21), evidence (Phase 4) |
| Normalised model + identity + provenance | P2.10–P2.12 | Phase 3 (change analysis) |
| Config / I/O / library versions | P2.13–P2.15 | Diff (P2.21) |
| Dependency graph (nodes, edges, provenance) | P2.16–P2.18 | Phase 3 |
| Unsupported constructs + vendor subsets | P2.19–P2.20 | Diff (P2.21), Phase 3 fallback |
| Diff input + comparable snapshots (Gate 1) | P2.21–P2.22 | Phase 3 |
| CLI + persistence + validation + errors + hardening | P2.23–P2.27 | Every later phase (import surface) |
| Fixtures + gate + audit + handover | P2.28–P2.33 | Phase 3 entry |

## 4. Data contracts

Contracts consumed (defined in Phase 1) and produced here:

| Contract | Home | Format |
|---|---|---|
| Normalised model entities (§7.1) | wci-domain / wci-project / wci-normalize (P1.05–P1.07) | Rust types — populated by the importer (P2.10) |
| IdentityStatus (Resolved/Unresolved) | wci-project (P1.06) | Rust type — applied (P2.11) |
| Provenance (origin/confidence/analysis_version) | wci-project / wci-normalize (P1.06–P1.07) | Rust types — applied (P2.12, P2.18) |
| Graph nodes (9 types) + edges (8 relations) | wci-change / wci-dependency (P1.08) | Rust types — populated (P2.16–P2.18) |
| Result + scope (§8.5) | wci-domain (P1.25) | Rust types — error mapping (P2.26) |
| Project-diff input (§8.1 ten inputs) | Importer output (P2.21) | Rust types + CLI output |
| Import report | CLI output (P2.23) | Human-readable + `--json` |
| Golden fixtures | `tests/fixtures/` (P2.28) | Versioned, hashed, immutable |

Rule: the importer populates Phase 1 contracts; it does not re-define them. A change to a frozen contract requires a new ADR and a re-run of the affected gate. Subtask deliverables named here are created when the subtask executes; this ledger delivery itself contains exactly the five files `ledger_phase_2.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md`.

## 5. Interfaces

- **Inputs:** Phase 1 handover (P1.32) + gate outcome (P1.31); system_design §§3–4, 6–9, 11–13, 16; context 03 + 07 + 09; `RESEARCH.md` (primary-source checks, cut-off 28 Nov 2026).
- **Outputs:** the importer (PLCopen XML + ST), the dependency graph builder, the diff input, comparable snapshots, the import CLI, golden fixtures — plus the Phase 3 handover pack.
- **External interfaces defined here:** the import CLI (`workcell import`, `workcell import --diff`); the import report format; the snapshot layout; the fixture contract.

## 6. Sequencing

1. Decision input + import definition (P2.01–P2.02).
2. Parser evaluations (P2.03–P2.06) — in parallel where independent; P2.04 after P2.03 (the ST choice depends on the PLCopen XML choice's process decision).
3. Dantas pin (P2.07) — any time after P2.01.
4. Fingerprinting + snapshots (P2.08–P2.09).
5. Model + identity + provenance (P2.10–P2.12).
6. Config / I/O / versions (P2.13–P2.15) — in parallel with step 5 where independent.
7. Graph nodes → edges → edge provenance (P2.16–P2.18).
8. Unsupported constructs + vendor subsets (P2.19–P2.20).
9. Diff input → comparable snapshots (P2.21–P2.22).
10. CLI + persistence + validation + errors + hardening (P2.23–P2.27) — hardening (P2.27) as early as the parser choice allows.
11. Fixtures (P2.28) → Gate 1 criteria (P2.29) → foundations audit (P2.30) → cut-off check (P2.31) → exit-gate review (P2.32) → handover (P2.33).

No calendar dates are asserted; dates are assigned at the Phase 2 gate.

## 7. Roles

| Role | Responsibilities |
|---|---|
| Platform engineering (Rust) | Importer, graph builder, diff, CLI, persistence, hardening, fixtures |
| Principal engineering | Parser evaluations, Dantas pin, supported-subset decision, Gate 1 criteria, gate chair, handover |
| Security | XML hardening, process isolation (with platform engineering) |

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| ST silently frozen because the first parser is ST | P2.01 freeze condition; P2.32 gate item |
| A parser version pinned without a primary source | P2.03–P2.06 mandatory re-verification per option; P2.31 cut-off check |
| Graphical bodies assumed covered | P2.04 graphical-limit record; P2.19 fixture test |
| A construct silently skipped | P2.19 reporting + fixture test; P2.30 audit |
| Name-based identity matching | P2.11 grep check + renamed-POU test |
| Dantas v1.2.0 pinned | P2.07 pin-by-record/DOI rule; P2.32 gate item |
| Importer non-determinism → spurious diffs | P2.22 determinism test |
| XXE / oversized XML | P2.27 payload tests |
| OQ-09 sentences used as import rules | P2.13 note + spike; P2.32 gate item |

## 9. What must NOT be built yet

Anything in §1 of this plan's non-goals. In particular: no change/dependency algorithm, no test selection, no execution adapter, no test execution, no PLC interpreter, no FBD/LD/SFC parser claimed as verified, no safety/certification claims.
