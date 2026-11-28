# CONTEXT — Phase 8: Multiple Backends + Level 3

## Background

Phase 8 is the independent-evaluation phase (Gate 5, §16) — it owns and executes the Gate 5 evaluation programme and assembles the 0.1 RC (draft P8.28, final P8.33); Phase 10 re-verifies the evaluation and renders the go/no-go verdict. It does two things
that must not be confused: it widens execution to multiple backends (so results
are labelled per runtime and never generalised across vendors), and it widens
testing to Level 3 (so the complete cell is validated under defined operating
scenarios, through existing simulation — never by building a simulator). Then
it evaluates the whole chain against the §15 methodology and assembles an
honest 0.1 release candidate. The biggest unresolved decision (§20) — the first
real PLC/toolchain target — stays open through this phase; spikes A/B/C (§17)
are evaluated on measured capability, not assumed interchangeable.

## Key foundation sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §10.1–§10.4 | Adapter interface, three backend categories, no interpreter, simulation boundary |
| system_design §2 | Test levels; Level 3 via existing simulation |
| system_design §15.1–§15.4 | Comparison groups, metrics, benchmark dataset, success criteria |
| system_design §16 Gate 5 | Baseline comparisons, mutations, reproducibility, audits, external review |
| system_design §17 | Open decisions + spikes A/B/C (Siemens / CODESYS / open reference) |
| system_design §18 ADR-002/004/005/008/010/011/012 | No interpreter; conservative selection; full-suite baseline; immutability; AI outside the trusted path; no production path; no safety claims |
| system_design §13.1 | Repository layout; JSON-RPC over stdio (proposed); versioned adapter interface |
| system_design §20 | First milestone (change-to-evidence prototype); biggest unresolved decision |
| main.md §8, §9, §12 | Research metrics/questions; roadmap 0.2–1.0; go/no-go gate + stop condition |
| main.md §6 | Exclusions (no 3D simulator, no new PLC language, no RAPID/KRL/URScript compiler…) |
| context 09 | Backend categories, capabilities, no-interpreter rule, double boundary |
| context 13 | Comparison groups, metrics (incl. D_M flag), corpus, success criteria |
| context 14 | ADR-001–012 (proposed); OQ-03/04/13/15/23/24/27/31/32/33; Gates 0–5; go/no-go record |

## Terminology

- **Backend categories** — A: reference software runtime (Beremiz); B: vendor virtual controllers (PLCSIM Advanced, CODESYS, TwinCAT); C: hardware-in-the-loop (later, separately qualified).
- **Capability declaration** — a backend's per-capability supported/not-supported/partially-supported statement (§10.1), versioned with the backend. A test plan needing an undeclared capability is rejected (UNSUPPORTED).
- **Conformance suite** — the same tests run unchanged on every backend, reported as a tests × backends matrix with no hiding aggregation.
- **Level 3** — integrated system validation of the complete cell under defined operating scenarios, via existing simulation (§2).
- **`simulation_time`** — time in a virtual plant/simulation environment (§9.4, added later — this phase).
- **R_T / D_M / P_S / R_S** — §15.2 formal metrics: execution reduction, mutation-detection retention, selection precision, selection recall. D_M is UNDEFINED when the full suite detects zero mutants (OQ-32).
- **Ground truth** — established by construction, fault injection, or audited cross-tool consensus — never by the selector under test (§15.2–§15.3).
- **Release candidate** — the Gate 5 pack (P8.28 draft; final P8.33). A candidate is not a release.

## Constraints

- No vendor neutrality at source-code level (§1): a common testing interface is achievable; identical semantics across vendors are not.
- No PLC interpreter (ADR-002, §10.3); no simulator/physics/kinematics built here (§10.4, main.md §6).
- HIL only as a separately qualified integration (§10.2, §12.2); no HIL evidence exists in this phase.
- No safety/certification claims (§12.3, ADR-012); no Beremiz-equals-vendor inference (§10.2); no reduced-time-proves-safe claim (main.md §8); no "70% faster" target (§15.4).
- Corpus precedes metrics (§15.3 → §15.4; context 13 FLAG); Dantas is conformance input only, not a selection benchmark (§15.3).
- Licence UNDECIDED (OQ-04): the Gate 5 licensing audit cannot close; the candidate must not be described as "audited" while it is open.
- The name "CellGuard" is forbidden. Do not use it anywhere in this phase.

## Prior-phase outputs consumed

- **Phase 5:** adapter interface + first backend, capability declarations, trace collection.
- **Phase 6:** evidence bundles, manifest schema, result/scope computation, the three comparisons, reproducibility definition, bundle-completeness check.
- **Phase 7:** CNC Level 1/2 baseline (scenarios + bundles), mutation report (raw counts), canonical machine, contract v1, test doubles.
- **Gate 0 (coordinator):** spike A/B/C verdicts, authorised environments, representative project status.

## Open questions

1. OQ-23 — First backend/toolchain target (§20, biggest unresolved decision). Spikes A/B/C evaluated here; not frozen.
2. OQ-13 — TcUnit / PLCverif / iec-checker latest versions UNVERIFIED (P8.04 spike).
3. OQ-31 — Who creates the controlled revision-pair corpus, against which runtime(s) (P8.21).
4. OQ-32 — D_M zero-denominator rule (P8.19 adopts: undefined, count shown).
5. OQ-33 — Reconcile main.md's 7 metrics with §15.2's 4+7 (P8.20; do not equate the two precisions).
6. OQ-15 — Pin Dantas arXiv + Zenodo release before benchmark use (P8.22).
7. OQ-04 — Licence UNDECIDED (P8.26; audit cannot close).
8. OQ-27 — HIL / "qualified" procedure (P8.12).
9. OQ-03 — Roadmap 0.2–1.0 undesigned in §16 (P8.29).
10. OQ-17 — Adapter-protocol versioning policy (P8.07).
11. OQ-09 — Siemens/CODESYS task sentences UNVERIFIED (P8.09 profiles must cite vendor docs).
12. OQ-10 — NIST SP 800-82 Rev. 4 status after 30 Nov 2026 — re-check before any later use.
