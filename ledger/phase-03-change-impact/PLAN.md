# PLAN — Phase 3: Change-Impact Analysis and Dependency Graph

| Field | Value |
|---|---|
| Phase | Phase 3 — Change-impact + dependency graph |
| Design trace | system_design §5, §6.2, §6.3, §7, §8, §15.2, §16 Gate 2; context 02, 07, 13; main.md §3, §8 |
| Ledger | `ledger_phase_3.md` (P3.01–P3.32) |
| Status | Planning only — no code, no implementation |

## 1. Scope

### In scope

- One authoritative dependency-graph schema: nine node types, eight relationship types, edge provenance (system_design §7.2) — P3.01–P3.04.
- Extraction rules for data, control, call-graph/FB-instance, task/scheduling, I/O-mapping, and contract/test edges — P3.05–P3.10.
- Object-identity resolution rules (stable IDs; unresolved, never name-guessed) — P3.11.
- The structured change set across all ten §8.1 input classes, and direct-change identification — P3.12–P3.13.
- Impact-closure computation as transitive graph reachability, with per-case expansion rules for the eight §7.3 unresolved-dependency cases — P3.14–P3.15.
- The theory basis, recorded with its limits: Weiser slicing (P3.16), Rothermel & Harrold controlled-regression qualification (P3.17), discrete-event systems (P3.28), Petri-net scope (P3.29), timed automata / two forms of time (P3.30).
- Contract mapping and test mapping (pipeline steps 5–6) — P3.18–P3.19.
- Completeness evaluation, the three selection modes, the ten fallback conditions, the result/scope semantics, and the never-unqualified-PASS rule — P3.20–P3.24.
- The §15.2 metrics defined formally before any selection result is judged (R_T, D_M, P_S, R_S), the D_M zero-denominator rule, and the main.md/§15.2 metric reconciliation — P3.25–P3.27.
- The mutation-operator set for validating selection — P3.31.
- Handover pack to Phase 4 — P3.32.

### Non-goals (must NOT be built or decided here)

- No contract schema freeze (Phase 4, P4.01; OQ-20). No canonical state machine (Phase 4, P4.03; OQ-21). No deadline values (Phase 4, P4.04; OQ-22).
- No execution backend, adapter, or test-double implementation (Phase 5). No backend selection — spikes A/B/C are Phase 5 (OQ-23).
- No evidence bundle, manifest schema, or CI integration (later phases; OQ-25, OQ-26).
- No Petri-net engine, general theorem prover, or full timed-automata verifier (§5.3, §5.5 scope limits).
- No benchmark corpus creation (context 13, OQ-31) — this phase defines the metrics and the validation operators; the corpus itself is later work.
- No claim that the selection algorithm is proven safe for arbitrary PLC programs; no claim that reduced test time proves unselected tests safe; no safety/certification claims; no "CellGuard" name; no universal vendor-neutrality claim.
- No edits to `docs/foundations/*` or `docs/context/*`, no commits or pushes from this ledger work.

## 2. Architecture decisions in play

| Decision | Status in Phase 3 | Design trace |
|---|---|---|
| Conservative dependency-based selection; unknown dependencies expand the suite | Frozen as proposed ADR-004 | system_design §18 ADR-004; §5.1; §7.3 |
| Full-suite execution is the initial baseline | Frozen as proposed ADR-005 | system_design §18 ADR-005; §8.3 |
| Normalized project model preserves provenance | Frozen as proposed ADR-003 (consumed, not re-decided) | system_design §18 ADR-003; §7 |
| Analysis versioning distinct from product version | OPEN — P3.03 decides or records OPEN with owner | context 07 OQ-18; §7.2 flag |
| Confidence scale for dependency edges | OPEN — P3.03 decides (define scale or remove field) | context 07 OQ-19; context 02 OQ-07 |
| "Qualified" / "supported" operationalisation | OPEN — recorded, not invented | context 02 OQ-06; context 14 OQ-06/OQ-27 |
| Pre-validation default selection scope | Decided in P3.21 (`PRIORITIZED_FULL` or `FULL`; `CONSERVATIVE_IMPACT` not default until validated) | system_design §8.3 |
| ADR-001–ADR-012 status | Proposed, not accepted (context 14) | system_design §18 |

All twelve ADRs are "proposed" until a recorded decision. None is "accepted" by this phase.

## 3. Component breakdown

Phase 3 produces documents only (specifications, rules, decision records). Components are the ledger's deliverables, each owned by the subtask that writes it:

| Component | Subtasks | Consumed by |
|---|---|---|
| Dependency-graph schema + provenance | P3.01–P3.03 | P3.04–P3.15; Phase 4 (graph nodes for contracts/tests) |
| Graph-construction specification | P3.04 | P3.05–P3.15 |
| Extraction rules (data/control/call/task/I/O/contract-test) | P3.05–P3.10 | P3.11–P3.15; Phase 5 (what the backend must expose for traceability) |
| Identity-resolution rules | P3.11 | P3.12–P3.13, P3.22 |
| Change-set specification | P3.12–P3.13 | P3.14–P3.22 |
| Closure + expansion specification | P3.14–P3.15 | P3.18–P3.22 |
| Theory notes (slicing, R&H, DES, Petri nets, timed automata) | P3.16–P3.17, P3.28–P3.30 | P3.21–P3.24 (qualification); Phase 4 (state/time) |
| Contract/test mapping rules | P3.18–P3.19 | Phase 4 (P4.01–P4.11) |
| Completeness, modes, fallback, result/scope, CI rules | P3.20–P3.24 | Phase 4 (P4.24); Phase 5 (P5.31); later evidence/CI phases |
| Metrics definitions + reconciliation | P3.25–P3.27 | Later verification/benchmark phases |
| Mutation-operator set | P3.31 | Later verification/benchmark phases |
| Handover pack | P3.32 | Phase 4 entry |

## 4. Data contracts

- **Dependency graph:** nodes and edges per P3.01; every edge carries the six provenance fields of P3.02 (with the analysis-version scheme of P3.03). A graph is versioned per project revision and never reused across revisions (P3.04).
- **Change set:** per §8.1, ten input classes, each object changed/added/removed/unchanged with identity references (P3.12). A class that cannot be compared is recorded as uncompared, never as unchanged.
- **Impact closure:** a list of reached tests, each with its reachability path (P3.14); unresolved dependencies listed with their expansion decisions (P3.15).
- **Selected suite:** a list of tests, each with its selection reason/path (P3.19); discarded entirely on fallback (P3.22).
- **Result + scope:** every result carries one of the six §8.5 values plus the five-field scope record (P3.23); a result without scope is malformed (P3.23–P3.24).
- **Completeness verdict:** per-item evidence, complete or incomplete, per run (P3.20).

## 5. Interfaces

- **Consumed:** normalized project model + supported-subset record + fingerprints (ingestion phase); contract schema and test-scenario format (Phase 4 — NOT Phase 3 inputs: P3.10 builds PLACEHOLDER edges from the §9.1/§9.3 sketches only and is re-executed once P4.01/P4.11 freeze).
- **Produced for Phase 4:** contract/test edge rules (P3.10), contract/test mapping rules (P3.18–P3.19), result/scope contract (P3.23–P3.24).
- **Produced for Phase 5:** selection modes + fallback conditions (P3.21–P3.22), result semantics (P3.23–P3.24).
- **Produced for later verification phases:** metrics definitions (P3.25–P3.27), mutation-operator set (P3.31).
- **No interface to any execution backend is defined here** — that is Phase 5 (§10.1).

## 6. Sequencing

1. Schema and provenance first (P3.01–P3.03) — everything else references them.
2. Graph construction and extraction rules (P3.04–P3.10) — in order; P3.10 builds PLACEHOLDER edges from the §9.1/§9.3 sketches, does not depend on Phase 4, and is re-executed once P4.01/P4.11 freeze.
3. Identity and change set (P3.11–P3.13).
4. Closure and expansion (P3.14–P3.15).
5. Theory notes may run in parallel (P3.16–P3.17, P3.28–P3.30), but P3.17's qualification must be in place before P3.21–P3.24 are finalised.
6. Mapping, completeness, modes, fallback, result/scope (P3.18–P3.24) — in order.
7. Metrics and mutation operators (P3.25–P3.27, P3.31) — after the selection rules they measure.
8. Handover (P3.32) last.

## 7. Roles

- **Architect:** P3.01–P3.04, P3.21–P3.24, P3.29, P3.32 (schema, modes, fallback, result/scope, handover).
- **Analysis engineer:** P3.05–P3.20, P3.25–P3.28, P3.30–P3.31 (extraction, closure, metrics, theory application).

## 8. Risks

| Risk | Mitigation (owning subtask) |
|---|---|
| An unresolved dependency is treated as absent | §7.3 invariant + per-case expansion table (P3.15); fallback (P3.22) |
| Identity guessed from a name merges two objects | Unresolved-identity rule (P3.11) |
| A configuration-only change is reported as "no change" | Ten-class change set + uncompared rule (P3.12) |
| `CONSERVATIVE_IMPACT` becomes the default before validation | Explicit pre-validation default (P3.21) |
| A partial PASS is reported as full verification | Scoped reporting form + gate check (P3.24) |
| P_S/R_S computed against selector-generated labels | Independent ground-truth rule (P3.25) |
| D_M = 0/0 reported as perfect retention | Undefined rule (P3.26) |
| The §5.2 state example is built as the real protocol | Illustrative flag + OQ-21 (P3.28) |
| Confidence read as a probability/guarantee | Provenance warning + P3.03 decision (P3.02–P3.03) |
| The §8.2 flowchart is cited as the original diagram | It is reconstructed from prose (context 07); this phase cites the prose steps, not the diagram |

## 9. What must NOT be built yet

- No selection-engine code, no graph-database implementation, no parser changes. This phase is specifications and decision records only.
- No contract schema, no test-scenario schema, no backend adapter, no evidence bundle, no benchmark corpus.
- No Petri-net engine, no theorem prover, no timed-automata verifier.
- No safety case, no certification claim, no performance/speedup target (no "70% faster" or any arbitrary figure — context 13).
