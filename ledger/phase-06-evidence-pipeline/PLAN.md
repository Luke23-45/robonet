# PLAN — Phase 6: Evidence Pipeline

| Field | Value |
|---|---|
| Phase | Phase 6 — Evidence pipeline (Gate 4, system_design §16) |
| Foundation trace | system_design §11, §13.2, §13.1, §8.5, §16 Gate 4, §18 ADR-008; main.md §6E, §7; context 10 |
| Ledger | `ledger_phase_6.md` (P6.01–P6.32) |
| Status | Planning only — no code, no implementation |

## 1. Scope

### In scope

- The evidence manifest (§11.1, 13 fields) as a versioned JSON Schema (draft 2020-12), including the open hash-algorithm decision (OQ-25) and the open manifest-schema question (OQ-26) handled as spikes, not assumptions.
- The evidence bundle layout (§11.2): `manifest.json`, `project-diff.json`, `impact-analysis.json`, `selection.json`, per-test `tests/<test>.json`, NDJSON traces, `assertions.json`, JUnit XML, HTML report — each with a schema and a cross-consistency rule.
- The trace format (§11.3) with the no-fabricated-precision rule, and the three comparisons (§11.4) including the golden-trace no-auto-update rule.
- The result/scope semantics (§8.5): six results, each carrying a scope; run-result computation; CI exit-code/status mapping.
- Storage (§13.2): SQLite for metadata/run indexes only, filesystem for immutable snapshots and evidence, JSON Schema validation, content-hash identification. PostgreSQL explicitly not introduced.
- CI integration (§13.1, main.md §7): GitHub Actions specified in full; GitLab/Jenkins specified as proposed integrations with a decision-first rule.
- Reproducibility definition + test, audit fields (§12.2), retention recorded as an open deployment decision, and the bundle-completeness check that gates the phase.

### Non-goals (must NOT be built or decided here)

- No selection algorithm (Phase 4), no execution backend or trace collection (Phase 5), no contract/test-specification authoring (Phase 4), no CNC scenarios (Phase 7), no multi-backend or benchmark work (Phase 8). This phase consumes those outputs by reference and specifies only the evidence that records them.
- No hash algorithm chosen by assumption (P6.02 is a spike; if undecided, it stays OPEN with owner/venue/date).
- No licence decision (OQ-04) — the Gate 5 licensing audit belongs to Phase 8, and it presupposes a licence to audit.
- No safety, certification, or compliance claims (system_design §12.3, §18 ADR-012); no claim that hashing proves correctness or provides a signed chain of custody (§11.2); no claim that a partial run is a full pass (§8.5); no golden-trace auto-update (§11.4).
- No central database, no server, no message broker, no Kubernetes, no remote orchestration (system_design §13, modular monolith, local-first §12.1).
- No edits to `docs/foundations/*`, no edits to `docs/context/*`, no commits or pushes from this ledger work.

## 2. Architecture decisions in play

| Decision | Status in Phase 6 | Foundation trace |
|---|---|---|
| Tests and evidence immutable and versioned | PROPOSED (ADR-008); operationalised in P6.04, never recorded as accepted | system_design §18 ADR-008 |
| Manifest is the 13-field §11.1 minimum | Frozen as the field list (P6.01); schema versioned (P6.03) | system_design §11.1 |
| Hash algorithm for §11 hashes | OPEN (OQ-25) — verification spike P6.02 | context 10, 14 (OQ-25) |
| Manifest JSON Schema | OPEN (OQ-26) until P6.03 defines it; draft 2020-12 chosen, not a foundation fact | context 10, 14 (OQ-26) |
| Bundle layout §11.2 | PROPOSED in the design; frozen as the layout here, changes need a decision | system_design §11.2 |
| Result vocabulary + scope | Frozen from §8.5 (P6.16–P6.17) | system_design §8.5 |
| Storage: SQLite + filesystem, no PostgreSQL | Frozen per §13.2 (P6.22–P6.23) | system_design §13.2 |
| CI: GitHub Actions first | Specified (P6.26); GitLab/Jenkins PROPOSED, decision-first (P6.27) | main.md §7; system_design §13.1 |
| No production control path | Frozen boundary (ADR-011); CI has no route to production machinery | system_design §18 ADR-011; §12.1–§12.2 |
| No safety-certification claims | Frozen boundary (ADR-012) | system_design §18 ADR-012 |

## 3. Component breakdown

| Component | Subtasks | Consumed by |
|---|---|---|
| Manifest field list + schema | P6.01–P6.04 | Every bundle; Phase 7/8 runs |
| Bundle layout + per-file schemas | P6.05–P6.10, P6.12 | Bundle check (P6.31); CI upload (P6.26) |
| Trace provenance rule | P6.11 | Bundle check; Phase 7/8 timing assertions |
| JUnit XML + HTML report | P6.13–P6.14 | CI consumers; engineers reading a run |
| Artifact hashing | P6.15, P6.25 | Bundle check; reproducibility (P6.29) |
| Result/scope semantics + computation | P6.16–P6.17 | CI mapping (P6.28); Phase 7/8 reporting |
| Three comparisons + golden-trace rule | P6.18–P6.21 | Phase 7 regression runs; Phase 8 benchmarks |
| SQLite index + filesystem storage | P6.22–P6.23 | Run lookup; archiving |
| Schema validation gate | P6.24 | Every artifact, write + read |
| CI integrations | P6.26–P6.28 | Phase 7/8 CI runs |
| Reproducibility + audit/retention | P6.29–P6.30 | Phase 8 Gate 5 evidence |
| Bundle-completeness check | P6.31 | Exit gate; Phase 7 entry condition |
| Handover | P6.32 | Phase 7 |

## 4. Data contracts

| Contract | Home | Format |
|---|---|---|
| Evidence manifest | `schemas/evidence/manifest.schema.json` (P6.03) | JSON Schema draft 2020-12; 13 required fields |
| Bundle layout | Bundle-layout note (P6.05) | `artifacts/run-<id>/` tree |
| project-diff / impact-analysis / selection | Schemas (P6.06–P6.08) | JSON, draft 2020-12 |
| Per-test result | Schema (P6.09) | JSON, one file per executed test |
| Trace event | Schema (P6.10) | NDJSON (one JSON value per line, UTF-8, `\n`) |
| Assertions | Schema (P6.12) | JSON |
| JUnit XML | Mapping note (P6.13) | Jenkins/Surefire `<testsuites>` shape (de-facto, no official XSD) |
| HTML report | Template (P6.14) | HTML rendering of the machine files (not authoritative) |
| SQLite run index | Schema (P6.22) | SQLite 3 (re-verify version at build time) |
| Scope block | `selection.json` (P6.08) | `type` + executed/available/omitted + reason |

Rule: later phases cite these contracts by subtask ID; they do not re-define them. A change to a frozen contract requires a recorded decision and a re-run of the affected gate, not a quiet edit.

## 5. Interfaces

- **Inputs:** Phase 4 outputs (selection decision, impact closure, contracts, test specs) and Phase 5 outputs (execution results, backend traces, capability declarations) — referenced by ID, not rebuilt.
- **Outputs:** the evidence bundle + index + CI workflows, consumed by Phase 7 (CNC runs) and Phase 8 (benchmarks, Gate 5).
- **External systems:** GitHub Actions (hosted service, no version); GitLab/Jenkins (proposed). No production machinery is reachable from any CI path (§12.1).
- **Humans:** the engineer reading `report.html`; the engineer dispositioning an unexplained difference (P6.20) or a baseline update (P6.21).

## 6. Sequencing

1. Manifest field list + hash spike (P6.01–P6.02) — everything else hangs off the algorithm decision or its recorded interim position.
2. Manifest schema + immutability rule (P6.03–P6.04), then bundle layout (P6.05).
3. Per-file schemas in dependency order: project-diff (P6.06) → impact-analysis (P6.07) → selection (P6.08) → per-test results (P6.09) → traces (P6.10–P6.11) → assertions (P6.12).
4. Exports: JUnit (P6.13) + HTML (P6.14), hashing (P6.15), result vocabulary + computation (P6.16–P6.17).
5. Comparisons + golden-trace rule (P6.18–P6.21) in parallel with storage (P6.22–P6.25).
6. CI integrations + exit-code mapping (P6.26–P6.28), reproducibility + audit (P6.29–P6.30).
7. Bundle-completeness check (P6.31) last — it verifies everything above — then handover (P6.32).

## 7. Roles

| Role | Responsibilities |
|---|---|
| Principal engineering | Manifest freeze, hash spike, result semantics, comparisons, bundle check, handover |
| Platform engineering | Schemas, bundle layout, traces, exports, storage, CI integrations, reproducibility |
| Security | Hashing procedure, audit fields, selective publication, no-custody rule |
| Automation engineer (user) | Baseline-update decisions, unexplained-difference disposition (human decisions, not automation) |

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Hash algorithm assumed in an example and baked into stored hashes | P6.02 spike; grep check for algorithm names outside the decision record |
| A partial run reported as an unqualified PASS | P6.16–P6.17 + P6.28; scope prominent in HTML (P6.14) and in every published status |
| Golden trace silently updated by CI | P6.21 prohibition + missing-baseline failure + old-baseline retention |
| Trace timestamps fabricated by sampling | P6.11 provenance rule; missing timing → INCONCLUSIVE/UNSUPPORTED |
| Bundle internally inconsistent but published | P6.31 check runs in CI before upload; inconsistency → ERROR |
| JUnit/HTML disagreeing with machine files | Precedence rule (machine files authoritative) + count cross-checks |
| SQLite index drifting from bundles | Append-only rows + rebuild-from-bundles check (P6.22) |

## 9. What must NOT be built yet

Anything in §1 non-goals. In particular: no selection algorithm, no backend, no test-double implementation, no CNC scenario execution, no benchmark corpus, no central database, no dashboard. The evidence pipeline records runs; it does not run the PLC program.

## 10. How the Gate 4 deliverable lands here

System_design §16 Gate 4 ("Conservative selection and evidence", weeks 9–10) requires an end-to-end change-to-evidence workflow. This phase supplies the evidence half: the bundle, the manifest, the comparisons, and the completeness check. The selection half belongs to Phase 4 and is consumed here by reference; the end-to-end workflow is demonstrated only when a Phase 4 selection + Phase 5 execution + Phase 6 bundle chain runs and passes P6.31. Gate 5 (Phase 8) then evaluates that workflow independently — it does not re-define it.
