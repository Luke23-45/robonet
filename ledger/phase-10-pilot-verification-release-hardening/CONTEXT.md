# Phase 10 — Pilot Verification + Release Hardening: Context

**Phase:** 10 (system_design §15.4, §16 Gates 4–5, §20; main.md §12)
**Ledger:** `ledger_phase_10.md` (P10.01–P10.33)

## 1. Background

Phase 10 is the pilot-verification and release-hardening phase — but "pilot" here means something narrower than in the FlexCore template. Workcell CI v0.1 has no field deployment, no customer site, and no control authority over machinery: it is a local-first, CLI-first regression-testing tool that runs against a virtual PLC or an existing runtime in an isolated test environment (§12.1). "Pilot verification" therefore means: verify the change-to-evidence workflow end-to-end (Gate 4), re-verify the independent evaluation (Gate 5 — executed in Phase 8, extended in Phase 9), assess the §15.4 success criteria and the §20 prototype milestone, render the main.md §12 go/no-go verdict (including its stop condition, which §16 drops), and harden the result into an honest, reproducible v0.1 release candidate.

The phase's discipline is honesty: the deliverable is "an honest, reproducible 0.1 release candidate" (§16 Gate 5). Every verdict in this phase is met/not-met with evidence, every gap is recorded rather than filled by invention, and the handover (P10.32) is a release-candidate handover, not a finalization claim.

## 2. Sections to re-read before starting

| Source | Sections | Why |
|---|---|---|
| system_design | §16 | Gates 0–5, 12-week program; Gate 4 and Gate 5 deliverables |
| system_design | §15.4 | Success criteria: five aims + three questions; no arbitrary speedup claim |
| system_design | §20 | Final assessment: established / not yet established; change-to-evidence prototype milestone (inputs, outputs, five acceptance items) |
| system_design | §12.1–§12.3 | Deployment model; mandatory security controls; safety boundary (six "is not" items) |
| system_design | §11.1, §11.2 | Evidence manifest fields; bundle structure; hashing limit |
| system_design | §8.4, §8.5 | Fallback conditions; result/scope discipline |
| system_design | §10.2 (category C) | HIL is a later, separately qualified integration |
| system_design | §13.1 | Repository structure (proposes `docs/threat-model/` — no content exists) |
| system_design | §17, §18 | Open decisions; ADR-001–ADR-012 (proposed, not accepted) |
| system_design | §19 | Standards table (IEC 62443-4-1:2018; NIST SP 800-82 Rev. 3; Rev. 4 draft) |
| main.md | §6 | v0.1 scope A–E + exclusions |
| main.md | §9 | Roadmap 0.2–1.0 (NOT designed — OQ-03) |
| main.md | §10 | ISO 10218-2 boundary; on-premises/isolated-network note |
| main.md | §11 | Three decisions (ST + Beremiz + CNC recommended — reopened by §17) |
| main.md | §12 | Go/no-go gate: five evidence items + stop condition |
| context 11 | (whole file) | Security + safety boundary; HIL; OQ-27/OQ-28 |
| context 13 | (whole file) | Verification + benchmarks; §15.4 aims; D_M flag |
| context 14 | (whole file) | Decisions register: Gates 0–5, go/no-go (recorded in full), licence OQ-04, OQ-01–OQ-35 |
| context 03 | (whole file) | Standards: verified editions/dates; Rev. 4 draft; 62443-4-1:2018 |
| context 12 | (whole file) | CNC: three inconsistent state models; door-signal flag; OQ-21/OQ-29/OQ-30 |
| context 10 | (whole file) | Evidence pipeline: OQ-25 hash algorithm; OQ-26 manifest schema |

## 3. Terminology

| Term | Meaning here |
|---|---|
| Release candidate (RC) | `0.1.0-rc.N`: a versioned, reproducible build of the v0.1 scope, with its evidence package, released for evaluation — not a final release, not v1.0 |
| Gate 4 | §16 weeks 9–10: impact-based selection, full-suite fallback, trace capture, test-result semantics, evidence bundles; deliverable: end-to-end change-to-evidence workflow |
| Gate 5 | §16 weeks 11–12: baseline comparisons, controlled mutations, reproducibility tests, static analysis, dependency + licensing audits, external engineering review; deliverable: honest, reproducible 0.1 RC |
| Go/no-go gate | main.md §12: five evidence items + stop condition; verdict GO / CONDITIONAL GO / NO-GO / STOP |
| Stop condition | main.md §12: "If the prospective users already have adequate change-aware test selection in their existing tools, we stop rather than manufacture a market gap." |
| Change-to-evidence prototype | §20 first milestone: one revision pair + known suite + supported environment → diff, impact graph, selection decision, executed tests, traces, evidence package; five acceptance items |
| Pinned environment | Toolchain, runtime, backend, OS/image, clock profile — all versioned, so runs reproduce |
| Evidence package | The RC's complete evidence set (P10.28 draft: eleven pre-review groups; P10.33 final: sixteen input groups) + inventory + manifest with hashes |
| Blocking condition | A condition that prevents RC acceptance: unresolved Critical/High finding, NO-GO/STOP verdict, scope breach, licence gate (P10.29) |

## 4. Constraints

- **Local-first, no production path.** No default network path from the ordinary CI runner to production machinery; the initial system must not need to connect to a live robot or PLC at all (§12.1).
- **Conservative fallback everywhere.** §8.4 conditions force FULL runs; a partial run must never become an unqualified PASS (§8.5). Results are exactly one of PASS / FAIL / INCONCLUSIVE / UNSUPPORTED / ERROR / CANCELLED.
- **No safety/certification claims.** No ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849 compliance from regression results (§1, §12.3). No IEC 62443-4-1 certification claim from the alignment check (P10.19).
- **No CellGuard name.** The product is Workcell CI (main.md §11).
- **No universal vendor-neutrality claim.** Explicitly supported adapters; PLCopen XML does not guarantee 100% compatibility (context 03).
- **No claim that reduced test time proves unselected tests safe** (main.md §8).
- **Licence UNDECIDED (OQ-04).** No open-source publication and no licence claim until a licence decision is recorded (P10.17).
- **NIST SP 800-82 Rev. 4 is a draft** until a re-check proves otherwise (P10.20; OQ-10). Rev. 3 is the baseline.
- **IEC 62443-4-1:2018 Ed. 1.0 is current** per the IEC catalogue; the "2026 edition" secondary claim is not acted on (P10.19).
- **This phase writes no MASTER_LEDGER.md, README.md, or FINALIZATION.md.** The coordinator assembles those (P10.32).
- **This ledger is docs-only.** It runs no code and performs no build; P10.25 is the build procedure + checklist for the human/implementing-agent build.

## 5. Prior-phase outputs consumed

| Phase (folder) | Output consumed | Verification at start |
|---|---|---|
| phase-09-advanced-intelligence-mutation | Handover pack (P9.32): corpus, benchmark report, review record, metric definitions, exit-gate record | Confirm the pack inventory; note any NOT MET gate verdict verbatim |
| phase-03-change-impact | Dependency graph; impact report; selection implementation | Confirm Gate 4 artefacts exist (P10.01) |
| phase-04-contracts-test-specification | Test catalog; contract schemas | Confirm catalog version |
| phase-05-execution-backends | Backend adapter; pinned environment | Confirm backend identity/version |
| phase-06-evidence-pipeline | Manifest + bundle implementation | Confirm bundle structure vs §11.2 |
| phase-07-cnc-machine-tending | CNC reference program; §14.3 scenarios | Confirm program revision |
| phase-08-multiple-backends-level-3 | Additional backend capability records (if any) | Confirm which backends exist; do not assume Level 3 is complete |
| Gate 0 (Phases 0–2) | Interviews; representative project; supported-subset record | Confirm each exists or record it as missing (P10.05–P10.06) |
| External inputs | External engineering review team; licence decision (if any) | Confirm commitment / decision record or record absence |

Phase numbers and folder names above are as found in `ledger/` at build time (28 Nov 2026). This phase does not own those phases' contents; if a consumed output does not exist as documented, record that as a blocker in the affected subtask, do not invent it.

## 6. Open questions (carried in; see context 14 for the full register)

- **OQ-23** — First PLC/toolchain target (biggest unresolved decision, §20). The RC is verified on the frozen toolchain only.
- **OQ-04** — Licence / open-source status UNDECIDED. Gate enforced in P10.17.
- **OQ-25 / OQ-26** — Hash algorithm; manifest schema. Decided/frozen in P10.13.
- **OQ-10** — NIST SP 800-82 Rev. 4 status after 30 Nov 2026. Re-checked in P10.20.
- **OQ-27** — HIL qualification procedure (none exists). HIL excluded from v0.1 (P10.21).
- **OQ-28** — Threat model (proposed directory, no content). Gap recorded in P10.24.
- **OQ-06** — "Qualified"/"supported" never operationalised; §1 support matrix never delivered. Recorded as a documentation gap (P10.27).
- **OQ-30** — Authorised representative PLC project. Checked in P10.06.
- **OQ-21 / OQ-29** — Canonical CNC state machine; door-signal definition. Caveats carried in P10.15.
- **OQ-03** — Roadmap gap: 0.2–1.0 never mentioned in §16. Recorded as NOT DESIGNED (P10.30).
- **OQ-01 / OQ-02** — Decision contradiction (main.md §11 vs §17); schedule (8–12 vs 12 weeks). Both remain open; this phase records them in the post-RC register (P10.30) and does not resolve them.
