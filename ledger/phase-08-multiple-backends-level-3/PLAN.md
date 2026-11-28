# PLAN — Phase 8: Multiple Backends + Level 3

| Field | Value |
|---|---|
| Phase | Phase 8 — Multiple backends + Level 3 integrated validation (Gate 5 evaluation owner, system_design §16) |
| Foundation trace | system_design §10, §2, §15, §16 Gate 5, §17, §13.1; main.md §8, §9, §12; context 09, 13, 14 |
| Ledger | `ledger_phase_8.md` (P8.01–P8.33) |
| Status | Planning only — no code, no implementation |

## 1. Scope

### In scope

- Backend categories A (Beremiz reference runtime) and B (Siemens PLCSIM Advanced V8.0, CODESYS runtime + Test Manager) specified against the §10.1 interface, with capability declarations by experiment; Beckhoff TwinCAT as a verification spike (P8.04), not a specification from memory.
- The capability matrix (P8.05), the 12-operation adapter interface (P8.06), the versioned JSON-RPC-over-stdio protocol (P8.07, OQ-17), the no-interpreter enforcement (P8.08), runtime identity + semantics profiles (P8.09).
- A backend conformance suite (same tests, labelled results) and honest cross-backend comparison (P8.10–P8.11); HIL as a separately qualified integration only (P8.12).
- Level 3 defined via existing simulation (P8.13), simulation evaluation spike (P8.14), simulation adapter (P8.15), the `simulation_time` domain (P8.16), and the four-class Level 3 scenario set (P8.17).
- Gate 5 evaluation: four-strategy comparisons (P8.18), formal metrics + D_M zero-denominator rule (P8.19), the seven additional quantities + main.md reconciliation (P8.20, OQ-33), the controlled revision-pair corpus (P8.21, OQ-31), Dantas conformance-only use (P8.22, OQ-15), independent ground truth (P8.23), §15.4 judgement (P8.24), reproducibility (P8.25), Gate 5 audits (P8.26, licence OQ-04 open), external review + go/no-go pack (P8.27), the 0.1 release-candidate pack (P8.28 draft; final P8.33), the roadmap gap (P8.29, OQ-03), future-adapter guidance (P8.30), and the anti-scope audit (P8.31).

### Non-goals (must NOT be built or decided here)

- No Workcell CI simulator, kinematics, physics, collision, or trajectory work (§10.4; main.md §6); Level 3 uses existing simulations only.
- No PLC interpreter (ADR-002); no HIL execution (separately qualified, later); no new PLC language; no RAPID/KRL/URScript compiler; no safety PLC code generation or safety certification.
- No first-backend/vendor/language freeze (§17/§20 — the biggest unresolved decision stays open; spikes are evaluated, not assumed interchangeable).
- No licence decision (OQ-04); no 0.2–1.0 design (OQ-03); no D_M computed on Dantas; no "70% faster" target.
- No safety/certification claims; no Beremiz-equals-Siemens inference; no universal vendor-neutrality claim; no reduced-time-proves-safe claim.
- No edits to `docs/foundations/*`, no edits to `docs/context/*`, no commits or pushes; no MASTER_LEDGER.md / README.md / FINALIZATION.md (coordinator assembles those).

## 2. Architecture decisions in play

| Decision | Status in Phase 8 | Foundation trace |
|---|---|---|
| Runtime adapters execute actual PLC programs | PROPOSED (ADR-002); enforced in P8.08 | §18 ADR-002; §10.3 |
| Conservative dependency-based selection | PROPOSED (ADR-004); strategy D in P8.18 | §18 ADR-004; §8 |
| Full-suite execution is the initial baseline | PROPOSED (ADR-005); strategy A in P8.18 | §18 ADR-005; §15.1 |
| Tests and evidence immutable/versioned | PROPOSED (ADR-008); Phase 6 bundles throughout | §18 ADR-008 |
| AI optional, outside the trusted execution path | PROPOSED (ADR-010); audit P8.31 | §18 ADR-010 |
| No production control path | Frozen boundary (ADR-011) | §18 ADR-011; §12.1–§12.2 |
| No safety-certification claims | Frozen boundary (ADR-012) | §18 ADR-012; §12.3 |
| First PLC/toolchain target | OPEN (§20 — biggest unresolved decision; spikes A/B/C) | §17, §20; context 14 (OQ-23) |
| Adapter protocol (JSON-RPC over stdio) | PROPOSED (§13.1); versioning policy P8.07 (OQ-17) | §13.1 |
| Licence | OPEN (OQ-04) — Gate 5 licensing audit cannot close | §16 Gate 5; context 14 |

## 3. Component breakdown

| Component | Subtasks | Consumed by |
|---|---|---|
| Backend A + B specs | P8.01–P8.03 | Conformance suite (P8.10); Gate 5 (P8.28 draft, P8.33 final) |
| TwinCAT spike | P8.04 | Future-adapter guidance (P8.30) |
| Capability matrix + interface + protocol | P8.05–P8.07 | All adapters; conformance suite |
| No-interpreter + identity/profile | P8.08–P8.09 | Adapter acceptance; comparisons |
| Conformance + cross-backend comparison | P8.10–P8.11 | Benchmark report (P8.28 draft; final pack P8.33) |
| HIL gate | P8.12 | Post-0.1 planning (not this release) |
| Level 3 definition + simulation | P8.13–P8.16 | Level 3 scenarios (P8.17) |
| Level 3 scenarios | P8.17 | Gate 5 evidence |
| Comparisons + metrics | P8.18–P8.20 | §15.4 judgement (P8.24); report (P8.28 draft; final pack P8.33) |
| Corpus + Dantas + ground truth | P8.21–P8.23 | Comparisons (P8.18); metrics (P8.19) |
| Judgement + reproducibility + audits + review | P8.24–P8.27 | Release candidate (P8.28) |
| Release candidate (draft P8.28, final P8.33) + roadmap + guidance + audit | P8.28–P8.31, P8.33 | Phase 9 (extends Gate 5 evidence); Phase 10 (re-verifies, verdicts) |
| Handover | P8.32 | Coordinator |

## 4. Data contracts

| Contract | Home | Format |
|---|---|---|
| Capability declaration | Matrix (P8.05) | 8 capabilities × backend, versioned |
| Adapter interface | Spec (P8.06) | 12 named operations |
| Adapter protocol | Spec (P8.07) | JSON-RPC over stdio (proposed), versioned |
| Runtime identity + semantics profile | Record format (P8.09) | Manifest fields (Phase 6) |
| Conformance matrix | Report format (P8.10) | Tests × backends, no hiding aggregation |
| Level 3 scenario | P7.09 format + simulation/version/domain (P8.17) | YAML + JSON Schema |
| Benchmark corpus | Layout (P8.21) | `baseline/` + `revision-*/` per §15.3 |
| Metrics | Report values (P8.19–P8.20) | R_T, D_M, P_S, R_S + 7 additional + reconciliation |

Rule: later work cites these contracts by subtask ID; it does not re-define them.

## 5. Interfaces

- **Inputs:** Phase 5 (adapter interface + first backend), Phase 6 (bundles, comparisons, reproducibility), Phase 7 (CNC Level 1/2 baseline, mutation report), Gate 0 (spike verdicts, authorised environments).
- **Outputs:** multi-backend specs + conformance matrix, Level 3 scenarios + bundles, benchmark report, 0.1 release-candidate pack — consumed by Phase 9 (which extends the Gate 5 evidence) and Phase 10 (which re-verifies it and renders the verdict).
- **External systems:** Beremiz, PLCSIM Advanced, CODESYS Test Manager, candidate simulations (Visual Components/SIMIT/iPhysics — evaluated, not built); no production machinery is reachable (§12.1).
- **Humans:** external engineering review team (P8.27); Phase 10 (Gate 5 re-verification + go/no-go verdict); the coordinator (release-candidate decision, MASTER assembly).

## 6. Sequencing

1. Backend specs A + B (P8.01–P8.03) + TwinCAT spike (P8.04) in parallel.
2. Capability matrix → interface → protocol → no-interpreter → identity/profile (P8.05–P8.09).
3. Conformance suite + cross-backend comparison (P8.10–P8.11); HIL gate (P8.12) in parallel.
4. Level 3: definition → simulation evaluation → adapter → `simulation_time` → scenarios (P8.13–P8.17).
5. Corpus + ground truth first (P8.21–P8.23, P8.22) — they block the comparisons (P8.18), which block the metrics (P8.19–P8.20) and the judgement (P8.24).
6. Reproducibility (P8.25), audits (P8.26), external review + go/no-go (P8.27), release candidate (P8.28 draft, P8.33 final).
7. Roadmap gap, future-adapter guidance, anti-scope audit (P8.29–P8.31), handover (P8.32).

## 7. Roles

| Role | Responsibilities |
|---|---|
| Principal engineering | Backend specs, comparisons, metrics, corpus, judgement, release candidate, handover |
| Platform engineering | Adapter interface/protocol, conformance suite, simulation adapter, reproducibility |
| Automation engineer | Level 3 scenarios, corpus creation, backend experiments |
| Security + legal | HIL gate, Gate 5 audits (incl. the licence circularity) |
| External engineering team | Independent review (P8.27) |

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Beremiz results presented as Siemens equivalence | P8.01/P8.11 labelling + prohibition; per-backend scope in comparisons |
| Metrics computed before the corpus exists | P8.21 blocks P8.18; the corpus-precedes-metrics rule |
| D_M with a zero denominator reported as 1/0 | P8.19 undefined rule (report undefined + count shown) |
| P_S/R_S labels from the selector itself (circular) | P8.23 independent ground truth + per-pair review |
| Licensing audit "passing" with no licence | P8.26 circularity record; candidate not described as "audited" |
| Stop condition dropped (absent from §16) | P8.27 explicit stop-condition verdict |
| Level 3 drifting into a built simulator | P8.13–P8.14 non-build rule; P8.31 anti-scope audit |
| First backend frozen by assumption | §20/§17 kept OPEN; spikes evaluated on measured capability |

## 9. What must NOT be built yet

Anything in §1 non-goals. In particular: no simulator, no interpreter, no HIL runs, no 0.2–1.0 design, no release (the release candidate is a pack for the coordinator's decision, not a release).

## 10. How the Gate 5 deliverable lands here

System_design §16 Gate 5 ("Independent evaluation", weeks 11–12) requires baseline comparisons, controlled mutations, reproducibility tests, static analysis, dependency and licensing audits, and external engineering review — delivering an honest, reproducible 0.1 release candidate. This phase executes every element of that list, in the order above, and assembles the RC (P8.28 draft, P8.33 final), with the corpus preceding the metrics and the stop condition carried from main.md §12. Gate 5 is re-verified in Phase 10 (P10.02–P10.03) and the verdict rendered there (P10.10) — this phase executes Gate 5, it does not close it. The first engineering milestone (§20, change-to-evidence prototype) is the standard the candidate is judged against: one real change, mapped to the right tests, executed in its actual supported runtime, with reproducible evidence another engineer can inspect.
