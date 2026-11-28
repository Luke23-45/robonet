# CONTEXT — Phase 0: Product Freeze, Decisions, and Go/No-Go

## Background

Workcell CI is a change-aware regression-testing and evidence-orchestration framework for PLC-controlled industrial systems (system_design §4). It connects source and configuration changes to the PLC tests and robot-cell interface tests that may be affected, then coordinates execution through existing runtimes and engineering tools. The central product is the connection between the engineering change, affected behaviour, execution, and resulting evidence — not the execution engine alone.

Phase 0 freezes the product and the decisions before any code exists. Its inputs are two foundation documents that disagree in places, and a context directory (v5 FINALIZED, 28 Nov 2026) that had NO fresh independent review. Phase 0's job is to record what is frozen, what is proposed, what is open, and what is unverified — without resolving disagreements by fiat and without editing the foundations.

## Key foundation sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §1 | Executive decision; no vendor neutrality at source level; not a safety platform; limited support matrix |
| system_design §2 | Three testing levels; Level 1 + narrow Level 2 in v0.1 |
| system_design §3.1–§3.3 | Competitive landscape; ISSRE 2023 precedent; Dantas benchmark warning |
| system_design §4, §4.1, §4.2 | Product definition, four responsibilities, primary users |
| system_design §5 (§5.1–§5.6) | Six theoretical foundations; conservative principle; clocks; mutation |
| system_design §6.2–§6.3 | Module boundaries; source vs runtime model |
| system_design §7.2–§7.3 | Dependency graph; "unknown dependency is not an absent dependency" |
| system_design §8.3–§8.5 | Selection modes; fallback conditions; result/scope semantics |
| system_design §9.1, §9.4 | Contract sketch (ILLUSTRATIVE); clock domains |
| system_design §10 (§10.1–§10.4) | Backend interface, capabilities, categories, no-interpreter rule |
| system_design §11 (§11.1–§11.4) | Evidence manifest, bundle, trace, comparisons, golden-trace rule |
| system_design §12 (§12.1–§12.3) | Deployment model, mandatory controls, safety boundary |
| system_design §13.1–§13.2 | Repo structure, languages, adapter protocol, storage |
| system_design §14.2–§14.4 | CNC protocol table, scenario suite, mutations (all ILLUSTRATIVE) |
| system_design §15 (§15.1–§15.4) | Comparison groups, metrics, benchmark dataset, success criteria |
| system_design §16 | Gates 0–5 (12-week programme); Gate 0 deliverable |
| system_design §17 | Open decisions; spikes A/B/C; winner criteria |
| system_design §18 | ADR-001–012 (PROPOSED) |
| system_design §19 | Research library; standards table |
| system_design §20 | Established vs not established; change-to-evidence prototype; biggest unresolved decision |
| main.md §2 | Research (incl. two UNVERIFIED studies) |
| main.md §3 | Product definition + worked example (stale "CellGuard" wording) |
| main.md §5 | Competitive boundary + honesty caveat |
| main.md §6 | v0.1 scope A–E + exclusions |
| main.md §7 | Technology decisions (stack table) |
| main.md §8 | Research contribution + metrics |
| main.md §9 | Roadmap 0.1–1.0 |
| main.md §10 | Commercial value; safety boundary (ISO 10218-2) |
| main.md §11 | Three decisions (recommendations, reopened by §17) |
| main.md §12 | Go/no-go criteria + stop condition |
| context 01 | Product thesis, users, scope, name, established vs not |
| context 03 | Standards table (verified editions) |
| context 04 | Competitive landscape (verified verdicts) |
| context 05 | Research library (ISSRE, Dantas, UNVERIFIED studies) |
| context 06 | Architecture + module→crate gap |
| context 07 | Data model + selection (result/scope, fallback) |
| context 09 | Execution backends (capabilities, categories) |
| context 10 | Evidence + CI (hash/manifest gaps, tool versions) |
| context 11 | Security + safety boundary |
| context 12 | CNC machine tending (three inconsistent state models) |
| context 13 | Verification + benchmarks (metric gaps) |
| context 14 | Decisions + OQ-01–OQ-35 register |
| context 15 | Sources/provenance (orphan markers, destroyed diagrams) |

## Terminology

- Use "normalised" (UK spelling, as in the foundations); "authorisation".
- "Workcell CI" is the product name. The name "CellGuard" is prohibited (main.md §11); its trademark claim is UNVERIFIED.
- "Proposed" means a design decision the foundations propose to freeze (e.g. ADR-001–012) — it still needs recording as an ADR; it is not a shipped fact.
- "ILLUSTRATIVE" means an example, sketch, or invented number. Do not build a schema, state machine, or benchmark from it without a new decision.
- "OPEN" means explicitly undecided in the foundations (see context 14).
- "VERIFIED / PARTIALLY VERIFIED / UNVERIFIED / ASSUMPTION" are the 28 Nov 2026 check verdicts for external claims. UNVERIFIED means do not use it as a fact.
- "RECONSTRUCTED FROM PROSE" means a diagram rebuilt from surrounding prose because the original artefact was destroyed (§6.1, §8.2). Edges and group membership are the reconstructor's inference, not recovered content.
- Result vocabulary (§8.5): `PASS`, `FAIL`, `INCONCLUSIVE`, `UNSUPPORTED`, `ERROR`, `CANCELLED` — always with a scope record (`full | impacted | prioritized-full`, executed/available/omitted counts, selection reason). A partial-suite PASS is never an unqualified overall PASS.
- Selection modes (§8.3): `FULL`, `CONSERVATIVE_IMPACT`, `PRIORITIZED_FULL`.
- Clock domains (§9.4): `plc_cycles` (executions of a specified PLC task) vs `monotonic_time` (measured elapsed time). Never silently convert one to the other.

## Constraints

- system_design §§1–20 is canonical and wins on any conflict with main.md. The ledger adds files only; it does not edit `docs/foundations/*` or `docs/context/*`, does not rename or renumber foundation sections, and does not silently fix foundation errors.
- No safety/certification claims: passing Workcell CI tests does not establish compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849.
- No universal vendor-neutrality claim at source-code level; no claim PLCopen XML guarantees complete compatibility; no claim reduced test time proves unselected tests safe; no claim a Beremiz result proves Siemens/CODESYS equivalence.
- main.md has no §1 heading — never cite "main.md §1".
- Context v5 had NO fresh independent review (iteration-05 cancelled). Treat any versioned claim in it as re-verify-before-acting; this phase re-verified every version/date/number it acts on in `RESEARCH.md`.
- The 12-week programme and the 8–12-week scope are proposals, not commitments. The 0.2–1.0 roadmap has no design trace.

## Prior-phase outputs consumed

None — Phase 0 is the first phase. Its inputs are the two foundation documents, `docs/context/` v5, and `RESEARCH.md` (this phase).

## Open questions

1. OQ-01: main.md §11 recommends ST + Beremiz + CNC; §17 reopens all three. (P0.16.)
2. OQ-02/OQ-03: schedule and roadmap gaps. (P0.21.)
3. OQ-04: licence UNDECIDED. (P0.20.)
4. OQ-05: trademark verification for the forbidden name. (P0.04.)
5. OQ-14: locate or drop the TUM 2014 and LLM 2024 studies. (P0.08.)
6. OQ-15: pin Dantas arXiv + Zenodo release before benchmark use. (P0.07.)
7. All other OQ-01–OQ-35 items: see `25_oq_coverage.md` (P0.28) for the full coverage table.
8. Is anything in `RESEARCH.md` invalidated by a post-cut-off change? (P0.30 — notably NIST SP 800-82 Rev. 4, comment period closing 30 Nov 2026.)
