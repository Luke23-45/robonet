# Phase 10 — Pilot Verification + Release Hardening: Plan

**Phase:** 10 (system_design §15.4, §16 Gates 4–5, §20; main.md §12)
**Release target:** v0.1 release candidate (`0.1.0-rc.N`; main.md §6). NOT v1.0.
**Ledger:** `ledger_phase_10.md` (P10.01–P10.33)

## 1. Scope

### In scope

- Gate 4 re-verification (end-to-end change-to-evidence workflow, re-run on the frozen toolchain) and the Gate 5 re-verification plan (P10.01–P10.02 — Phase 8 executed the evaluation; Phase 10 re-verifies it).
- The §15.4 success-criteria assessment (five aims, met/not-met with evidence) and the §20 change-to-evidence prototype milestone re-verification (five acceptance items) (P10.03–P10.04).
- The main.md §12 go/no-go gate in full: all five evidence items, the verdict, and the stop condition applied first (P10.05–P10.10). Note: system_design §16 Gate 0 does NOT carry the go/no-go gate or its stop condition — this phase restores them (context 14).
- The v0.1 scope freeze-check (main.md §6 A–E + exclusions), versioning/changelog/SemVer rules, reproducibility (pinned environment, hash algorithm OQ-25, manifest schema OQ-26), and the evidence-bundle audit (P10.11–P10.14).
- The full reference run (CNC §14.3 scenarios + §14.4 mutations) on the RC (P10.15).
- Static analysis + dependency audit, the licence audit with the licence-decision gate (OQ-04), the §12.2 security-controls audit, the IEC 62443-4-1:2018 alignment check, and the NIST SP 800-82 Rev. 3 baseline + Rev. 4 re-check (P10.16–P10.20).
- The safety-boundary statement, the known-limitations document, the external engineering review, and the threat-model gap record (OQ-28 — recorded, not invented) (P10.21–P10.24).
- The RC build procedure + checklist (for the human/implementing-agent build — this ledger is docs-only), the rollback/withdrawal procedure, the documentation-completeness check, the RC evidence-package assembly (draft P10.28, final P10.33), the release decision record, the post-RC open-items register, the exit-gate completion, and the v0.1 release-candidate handover (P10.25–P10.33).

### Non-goals (explicitly out of scope)

- **Finalization.** This phase does NOT write MASTER_LEDGER.md, README.md, or FINALIZATION.md. The coordinator assembles those (P10.32).
- **v1.0 or any 0.2–1.0 design.** The 0.2–1.0 roadmap (main.md §9) is NOT designed (OQ-03); no dates, no commitments (P10.30).
- **Any safety or certification claim.** No ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849 compliance from regression results (§1, §12.3). IEC 62443-4-1 alignment is a process check, not certification (P10.19).
- **Hardware-in-the-loop.** HIL is a later, separately qualified integration (§10.2 category C) with no qualification procedure in the foundations (OQ-27); it is not part of v0.1's evidence claim (P10.21).
- **A threat model.** OQ-28: the foundations propose a `docs/threat-model/` directory with no content. This phase records the gap and the future content checklist; it does not invent a threat model (P10.24).
- **Open-source publication without a licence decision.** OQ-04: the licence is UNDECIDED. No RC document, README, or package metadata may claim a licence or open-source status until a licence decision is recorded (P10.17).
- **Re-running Phases 0–9.** This phase consumes and re-verifies their outputs; it does not redo the product build. The RC build itself is a human/implementing-agent action governed by the P10.25 procedure, not by this ledger.
- **A universal vendor adapter or a second toolchain target.** The first toolchain target remains open (OQ-23); the RC is verified on the frozen toolchain only.

## 2. Decisions in play

| Decision | Status in this phase | Source |
|---|---|---|
| First PLC/toolchain target | OPEN — biggest unresolved decision; RC verified on the frozen toolchain only | §20; context 14 (OQ-23) |
| Gate 0 (requirements + toolchain qualification) | Assessed, not assumed: P10.01 re-verifies Gate 4; P10.05–P10.06 check the Gate 0 inputs (interviews, project) | §16; main.md §12 |
| Go/no-go gate (main.md §12) | Rendered by this phase (P10.10): GO / CONDITIONAL GO / NO-GO / STOP | main.md §12; context 14 |
| Stop condition | Applied FIRST in P10.10: if users already have adequate change-aware selection, STOP | main.md §12 |
| Licence | UNDECIDED (OQ-04); gate enforced in P10.17 | context 14 |
| Hash algorithm (OQ-25) | Decided by this phase (P10.13) or recorded as still open with per-artefact labelling | context 10/14 |
| Manifest schema (OQ-26) | Frozen by this phase (P10.13) from the §11.1 minimum | §11.1; context 10/14 |
| RC version | `0.1.0-rc.N` (SemVer pre-release); rebuild rule in P10.12 | P10.12; RESEARCH.md R-P10-04 |
| Release decision | Recorded by this phase (P10.29): ACCEPTED / ACCEPTED WITH CONDITIONS / NOT ACCEPTED | P10.29 |
| ADR-001–ADR-012 | PROPOSED, not accepted (§18) | context 14 |
| NIST SP 800-82 Rev. 4 | DRAFT (re-check after 30 Nov 2026 in P10.20); Rev. 3 is the baseline | §12; context 03 (OQ-10) |
| IEC 62443-4-1 | 2018 Ed. 1.0 current (IEC catalogue); "2026 edition" claim rejected | §12/§19; RESEARCH.md R-P10-02 |

No decision in this phase is recorded as made unless its status says so. A recommended default used for verification work must never be written up as decided, approved, or committed.

## 3. Component breakdown

| Component / workstream | Subtasks | Notes |
|---|---|---|
| Gate re-verification + evaluation plan | P10.01–P10.02 | Gate 4 re-run; Gate 5 six elements re-verified, with owner + evidence each |
| Success criteria + prototype milestone | P10.03–P10.04 | Five §15.4 aims; five §20 acceptance items |
| Go/no-go gate (5 items + verdict) | P10.05–P10.10 | Interviews; project + authorisation; baseline; selection benefit; evaluator; verdict + stop condition |
| Scope + versioning + reproducibility | P10.11–P10.14 | §6 A–E + exclusions; SemVer RC; pinned env + OQ-25/OQ-26; §11.2 bundle audit |
| Reference run | P10.15 | Ten §14.3 scenarios + seven §14.4 mutations; state-model + door-signal caveats |
| Audits | P10.16–P10.18 | Static analysis + dependencies; licence gate; §12.2 controls + negative scans |
| Standards checks | P10.19–P10.20 | IEC 62443-4-1:2018 alignment (not certification); NIST Rev. 3 baseline + Rev. 4 re-check |
| Boundary + limits + review + gap | P10.21–P10.24 | Safety boundary; known limitations; external review; threat-model gap (OQ-28) |
| Build + rollback + docs | P10.25–P10.27 | Build procedure for the human build; rollback/withdrawal; documentation completeness (OQ-06 gap) |
| Package + decision + open items | P10.28, P10.33, P10.29–P10.30 | Evidence package (draft P10.28; final P10.33) + inventory; release decision; post-RC register (0.2–1.0 NOT DESIGNED) |
| Gate + handover | P10.31–P10.32 | Exit-gate completion; v0.1 RC handover (NOT a finalization claim) |

## 4. Data contracts

| Contract | Definition | Owner |
|---|---|---|
| Go/no-go evidence table | Five items × (verdict + evidence location); stop-condition assessment; decision-maker + date | P10.10 |
| RC version | `0.1.0-rc.N` (SemVer pre-release); changelog with evidence per entry; rebuild rule | P10.12 |
| Pinned environment | Toolchain, runtime, backend, OS/image, clock profile — all with version strings | P10.13 |
| Evidence-manifest schema | Frozen JSON schema; §11.1 fields as minimum; versioned | P10.13 |
| Evidence bundle | §11.2 nine elements; hashes verified; manifest immutable | P10.14 |
| Reference-run report | Per-scenario + per-mutant §8.5 result + scope; state-model + door-signal caveats | P10.15 |
| Dependency inventory | Name, pinned version, license, vulnerability status (database + date) | P10.16 |
| Licence audit | Licence status; per-dependency compatibility; gate enforcement; circularity note | P10.17 |
| Security-controls audit | Eleven §12.2 controls × (verdict + evidence); negative scans | P10.18 |
| Release decision | ACCEPTED / ACCEPTED WITH CONDITIONS / NOT ACCEPTED; conditions with owner + target; blocking rules | P10.29 |
| RC evidence package | Sixteen input groups + inventory (item, location, version, status) + manifest with hashes | P10.28 (draft: eleven pre-review groups) + P10.33 (final: sixteen groups) |

## 5. Interfaces

- **Consumes:** Phase 9 handover pack (P9.32: corpus, benchmark report, review record, metric definitions); Gates 0–4 outputs (Phases 0–8); the RC codebase; external inputs (interviews, representative project, external review team — each may be absent, and absence is recorded, not assumed).
- **Produces for the coordinator:** the v0.1 RC handover pack (P10.32) — the input to MASTER_LEDGER.md, README.md, and FINALIZATION.md, which the coordinator assembles.
- **External sources:** IEC webstore catalogue (62443-4-1:2018); NIST CSRC (SP 800-82 Rev. 3/Rev. 4); ISO (10218-2:2025); Rust Forge release process + SemVer 2.0.0 as release-practice references. All re-verified at time of use (RESEARCH.md).

## 6. Sequencing

1. P10.01–P10.02 (Gate 4 re-verification; Gate 5 re-verification plan) first — everything else hangs off them.
2. P10.03–P10.04 (§15.4 assessment; prototype verification) once the Phase 9 evidence is in hand.
3. P10.05–P10.10 (go/no-go items + verdict) — the five items may be gathered in parallel; the verdict (P10.10) comes last and applies the stop condition first.
4. P10.11–P10.14 (scope, versioning, reproducibility, bundle audit) — P10.13's pinned environment feeds P10.14/P10.15/P10.25.
5. P10.15 (reference run) on the RC once P10.13–P10.14 are in place.
6. P10.16–P10.20 (audits + standards checks) in parallel with P10.15 where inputs allow.
7. P10.21–P10.24 (boundary, limitations, external review, threat-model gap) — P10.23 needs the P10.09 team and the near-complete evidence set.
8. P10.25–P10.27 (build procedure, rollback, documentation check).
9. P10.28 (draft package) precedes P10.23 (external review); P10.33 (final package) follows P10.23; then P10.29 (release decision), P10.30 (open items), P10.31 (gate), P10.32 (handover) in order. P10.32 is last in execution although P10.33 is numbered after it.

## 7. Roles

| Role | Owns |
|---|---|
| Phase lead | P10.02, P10.10 (with product), P10.21–P10.22, P10.25–P10.26, P10.28–P10.33 |
| Test engineering | P10.01, P10.04, P10.07–P10.08, P10.14–P10.15 |
| Research | P10.03, P10.07–P10.08, P10.22 |
| Product | P10.05–P10.06, P10.09–P10.11, P10.17 (with legal), P10.29 (decision-maker) |
| Platform engineering | P10.13, P10.16, P10.18, P10.25–P10.26 |
| Security | P10.18–P10.21, P10.24 |
| Legal | P10.17 (with product) |
| Technical writing | P10.27 |
| Independent reviewer / external engineering team | P10.23 (must be external to the implementing team where possible) |

## 8. Risks

| Risk | Mitigation (owning subtask) |
|---|---|
| Gate 4 assumed complete without a re-run | P10.01 re-runs it end-to-end with a per-stage inventory |
| Go/no-go gate dropped (as §16 drops it) | P10.05–P10.10 restore all five items + stop condition |
| Stop condition skipped because other items look good | Stop-first rule in P10.10 |
| Scope creep / exclusion breach before RC | Per-sub-item freeze-check (P10.11) |
| RC labelled as 1.0 or as final | Naming rule + non-finalization statement (P10.12, P10.32) |
| Unreproducible RC (unpinned env, unnamed hash) | Pinned environment + OQ-25/OQ-26 decisions (P10.13) |
| RC published open-source with no licence | Licence gate (P10.17) |
| Safety claim implied by omission | Safety-boundary statement attached in three places (P10.21) |
| Rev. 4 cited as final while a draft | Dated re-check at CSRC + next re-check date (P10.20) |
| "2026 edition" of IEC 62443-4-1 acted on | IEC catalogue governs; conflict recorded (P10.19) |
| Internal review labelled external | Team/scope match rule (P10.23) |
| Threat model invented to fill the gap | Gap record only; no invented content (P10.24) |
| Defective RC silently patched | Immutability + rc.N+1 + withdrawal procedure (P10.26) |
| 0.2–1.0 implied as planned | NOT DESIGNED statement, no dates (P10.30) |

## 9. What must NOT be built yet

- MASTER_LEDGER.md, README.md, FINALIZATION.md (coordinator's; P10.32).
- Any 0.2–1.0 feature or design (OQ-03).
- A threat model (OQ-28), a HIL qualification procedure (OQ-27), or a support matrix (OQ-06) — all recorded as gaps, not built from invention.
- Any safety-certification artefact, any claim of ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849 compliance, any IEC 62443-4-1 certification claim.
- A second toolchain target or a universal vendor adapter.
- An open-source publication (until the licence decision is recorded, P10.17).
