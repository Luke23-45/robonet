# PLAN — Phase 0: Product Freeze, Decisions, and Go/No-Go

| Field | Value |
|---|---|
| Phase | Phase 0 — Product freeze + decisions + go/no-go |
| Foundations trace | main.md §3, §5, §6, §11, §12; system_design §1, §2, §4, §8.4, §8.5, §12, §16 Gate 0, §17, §18, §19, §20 |
| Ledger | `ledger_phase_0.md` (P0.01–P0.33) |
| Status | Planning only — no code, no decisions recorded |

## 1. Scope

### In scope

- One authoritative product-thesis note (system_design §4, §4.1, §2) that later phases test scope creep against.
- v0.1 scope A–E and the full exclusion list (main.md §6), with the first milestone (system_design §20 change-to-evidence prototype).
- First buyer / user hypothesis with its NOT-established status (system_design §4.2, §20; main.md §10).
- Name prohibition + trademark verification task (main.md §11; OQ-05).
- Competitive boundary + not-defensible differentiators (system_design §3.1; main.md §5).
- Research base: ISSRE 2023 precise figure (system_design §3.2), Dantas benchmark pinning rule (§3.3, §15.3), two UNVERIFIED main.md studies (OQ-14).
- Standards freeze with verified editions (system_design §19; context 03), PLCopen XML compatibility limit (§1, §3.3), safety boundary (§1, §12.3).
- Conservative-selection principle + result/scope semantics (§5.1, §8.3–§8.5), theoretical foundations (§5).
- ADR-001–012 recorded as PROPOSED (§18); §17 open decisions scheduled (not decided); OQ-01 contradiction recorded as OPEN; Gate 0 spikes A/B/C defined (§17).
- Execution-architecture rules (§10, §6.3); go/no-go gate carried into Gate 0 in full (main.md §12, incl. the stop condition); licence UNDECIDED (OQ-04); schedule/roadmap as stated (OQ-02/OQ-03).
- Deployment model + mandatory security controls (§12.1–§12.2); threat-model gap (OQ-28) and "qualified" gap (OQ-06/OQ-27).
- Three inconsistent CNC state models with NO canonical machine (OQ-21); metric gaps (OQ-32/OQ-33); evidence gaps (OQ-25/OQ-26); architecture gaps (OQ-16/OQ-17); full OQ-01–OQ-35 coverage check.
- Foundations audit (destroyed diagrams, missing main.md §1, orphan markers); research cut-off check; foundations cross-check register; exit-gate review; handover pack for Phase 1.

### Non-goals (must NOT be built or decided here)

- No Rust workspace, crates, CLI, database, adapter, parser, or test execution. Phase 0 produces freeze records only.
- No backend, language, or scenario decision: main.md §11's ST + Beremiz + CNC recommendations are recorded as recommendations that §17 reopens (OQ-01). No spike is run here.
- No licence decision (OQ-04, UNDECIDED); no trademark claim as fact (OQ-05, UNVERIFIED); no publication of any kind.
- No safety, certification, or protocol-conformance claims. No benchmark target (no "70% faster" or any numeric target — system_design §15.4).
- No canonical CNC state machine (OQ-21); no contract schema (OQ-20); no hash algorithm (OQ-25); no manifest schema (OQ-26); no module→crate mapping (OQ-16); no adapter-protocol versioning policy (OQ-17). Each is recorded as open with a named later-phase owner.
- No edits to `docs/foundations/*` or `docs/context/*`, no edits to the foundations' sections or numbering, no commits or pushes from this ledger work.

## 2. Decisions in play

| Decision | Status in Phase 0 | Trace |
|---|---|---|
| Product thesis (change-aware regression testing + evidence orchestration) | Frozen as proposed (§4) | system_design §4; P0.01 |
| v0.1 scope A–E + exclusions | Frozen | main.md §6; P0.02 |
| First buyer (integrators / machine builders) | Frozen as hypothesis; market claim UNVERIFIED | system_design §4.2; P0.03 |
| Name: Workcell CI; "CellGuard" prohibited | Frozen (prohibition); trademark claim UNVERIFIED | main.md §11; P0.04 |
| ADR-001–012 | PROPOSED only; none accepted/scheduled/owned | system_design §18; P0.14 |
| §17 open decisions (vendor, language, backend, Siemens, coverage, robot, selection default, packaging) | OPEN — scheduled with owner/venue/evidence, decided none | system_design §17; P0.15 |
| OQ-01 (ST+Beremiz+CNC vs §17 reopen) | OPEN — resolution via spikes + go/no-go | main.md §11 vs §17; P0.16 |
| Gate 0 spikes A/B/C | Defined as experiments; none run | system_design §17; P0.17 |
| Go/no-go gate (five items + stop condition) | Carried into Gate 0 in full; not passed | main.md §12; P0.19 |
| Licence | UNDECIDED | context 14 OQ-04; P0.20 |
| Schedule (8–12 vs 12 weeks) | Recorded as stated, not a commitment | main.md §6 vs §16; P0.21 |
| Roadmap 0.2–1.0 | Gap recorded; no design trace | main.md §9 vs §16; P0.21 |
| Canonical CNC state machine | NONE — three inconsistent models recorded | §5.2 vs §9.1 vs §14.2; P0.24 |
| Hash algorithm / manifest schema / module→crate / adapter versioning | OPEN — Phase 1 inputs | OQ-25/26/16/17; P0.26–P0.27 |

## 3. Component breakdown

Phase 0 produces documents only. Components are freeze records, each owned by the subtask that writes it:

| Component | Subtasks | Consumed by |
|---|---|---|
| Product thesis + v0.1 scope | P0.01–P0.02 | Every later phase gate (scope-creep test) |
| First buyer / hypothesis | P0.03 | Go/no-go gate (P0.19) |
| Name + trademark task | P0.04 | Any publication decision |
| Competitive boundary | P0.05 | Phase 1+ scope checks |
| Research base (ISSRE, Dantas, UNVERIFIED studies) | P0.06–P0.08 | Benchmark work (Phase 8) |
| Standards + interchange limit + safety boundary | P0.09–P0.11 | Phases 1–2 (adapters, parsers) |
| Selection principles + foundations | P0.12–P0.13 | Phases 1, 4 (result types, clocks) |
| ADR register + open decisions + OQ-01 + spikes | P0.14–P0.17 | Gate 0 execution |
| Execution rules | P0.18 | Spike verdicts |
| Go/no-go gate | P0.19 | Exit-gate review (P0.32) |
| Licence + schedule/roadmap | P0.20–P0.21 | Publication + planning |
| Deployment/security + gaps | P0.22–P0.23 | Phase 1 repo policy |
| CNC models + metrics + evidence/architecture gaps | P0.24–P0.27 | Phases 1–3, 8 |
| OQ coverage + foundations audit | P0.28–P0.29 | Handover (P0.33) |
| Cut-off check + cross-check + gate + handover | P0.30–P0.33 | Phase 1 entry |

## 4. Data contracts

Phase 0 defines contracts as frozen text/tables, not as code. The contracts and their authoritative homes:

| Contract | Home | Format |
|---|---|---|
| Product thesis + four responsibilities | `01_product_thesis.md` (P0.01) | Statement + list |
| v0.1 scope A–E + exclusions | `02_v01_scope.md` (P0.02) | Lists |
| Standards table (7 standards, verified editions) | `07_standards.md` (P0.09) | Table |
| Safety boundary (§12.3 list) | `09_safety_boundary.md` (P0.11) | List + rule |
| Selection principles (modes, fallback, result/scope) | `10_selection_principles.md` (P0.12) | Tables + rules |
| ADR register (12 proposed) | `12_adr_register.md` (P0.14) | Table |
| Go/no-go gate (5 items + stop condition) | `16_go_no_go.md` (P0.19) | List |
| OQ-01–OQ-35 coverage table | `25_oq_coverage.md` (P0.28) | Table |

Rule: later phases cite these contracts by ID; they do not re-define them. A change to a frozen contract requires a new ADR and a re-run of the affected gate, not a quiet edit. Deliverable files named in subtasks (e.g. `01_product_thesis.md`) are created when the subtask executes; this ledger delivery itself contains exactly the five files `ledger_phase_0.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` — the subtask deliverables are future work products, not files created by this build.

## 5. Interfaces

- **Reviewers:** product, principal engineering, security (exit gate, P0.32). Decision venues are recorded per decision in P0.15/P0.19; names and dates are assigned at the gate, not invented here.
- **Inputs:** `docs/foundations/system_design.md` (§§1–20, canonical); `docs/foundations/main.md` (§§2–12); `docs/context/` v5 (README + files 01–15, working context, NO fresh independent review); `RESEARCH.md` (primary-source checks, cut-off 28 Nov 2026).
- **Outputs:** the freeze records listed in §3, the ADR register, the OQ coverage table, the cross-check register, the exit-gate review, and the Phase 1 handover pack — all under `ledger/phase-00-product-freeze/`.

## 6. Sequencing

1. Thesis + scope + buyer (P0.01–P0.03) — everything else hangs off these.
2. Name, boundary, research base (P0.04–P0.08) in parallel with standards, interchange, safety (P0.09–P0.11).
3. Selection principles + foundations (P0.12–P0.13) → ADR register + open decisions + OQ-01 + spikes (P0.14–P0.17) → execution rules (P0.18).
4. Go/no-go (P0.19), licence (P0.20), schedule/roadmap (P0.21), deployment/security + gaps (P0.22–P0.23) in parallel.
5. CNC models, metrics, evidence/architecture gaps, OQ coverage, foundations audit (P0.24–P0.29).
6. Verification: cut-off check (P0.30), cross-check (P0.31).
7. Gate (P0.32), handover (P0.33).

Relative effort: this is a review-and-writing phase, not a build phase. The dominant cost is reviewer time and the decision venues for the §17 decisions and the go/no-go items, not authoring. No calendar dates are asserted here; dates are assigned in P0.15/P0.19 and recorded at the gate.

## 7. Roles

| Role | Responsibilities |
|---|---|
| Product | Thesis, scope, buyer, name, competitive boundary, go/no-go, schedule |
| Principal engineering | Research base, standards, selection principles, foundations, ADR register, open decisions, spikes, cross-check, gate chair, handover |
| Security | Safety boundary, deployment/security controls, threat-model gap |
| Legal | Trademark verification task, licence decision (with product) |

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| A main.md §11 recommendation treated as a freeze | OQ-01 recorded as OPEN (P0.16); handover carries it first (P0.33) |
| The go/no-go stop condition forgotten | Carried in full into Gate 0 (P0.19); first agenda item at the gate (P0.32) |
| A frozen contract quietly re-defined later | Citation-by-ID rule (§4); Phase 1/2 acceptance criteria cite P0 contract IDs |
| Foundations/context conflict discovered late | Cross-check register (P0.31) before the exit gate; system_design governs |
| An OQ dropped because it had no natural home | OQ coverage table (P0.28) — every OQ-01–OQ-35 has an owner |
| Freeze mistaken for implementation | Anti-scope audit in the gate (P0.32); handover states entry conditions (P0.33) |

## 9. What must NOT be built yet

Anything in §1 of this plan's non-goals. In particular: no code, no crates, no database, no adapters, no parsers, no test execution, no benchmark, no publication. The Gate 0 spikes are defined, not run.
