# CHECKLIST — Phase 8: Multiple Backends + Level 3 (Gate 5)

Exit gate (system_design §16 Gate 5): *baseline comparisons, controlled
mutations, reproducibility tests, static analysis, dependency and licensing
audits, and external engineering review — delivering an honest, reproducible
0.1 release candidate.*

Each item needs **evidence** (a named artefact + location), not assertion.
All boxes are unchecked at creation (`- [ ]`).

Gate 5 owner (v2, H-04): Phase 8 executes the Gate 5 evaluation and assembles the RC (P8.28 draft, P8.33 final); Phase 9 extends the evidence; Phase 10 re-verifies and verdicts.

## Backends

- [ ] Category A (Beremiz) specified; capabilities by experiment; labelling rule enforced in manifest + reports; GPL/LGPL noted for audit — Evidence: spec (P8.01)
- [ ] Category B (Siemens) specified; versions verified (entry 109990051); Spike A items specified or untested; 8 capabilities declared; authorised-environment dependency recorded — Evidence: spec (P8.02)
- [ ] Category B (CODESYS) specified; `--runtest`/`--noUI` versions verified; 8 capabilities declared; PLCopen XML subset limit recorded — Evidence: spec (P8.03)
- [ ] TwinCAT spike done: per-item VERIFIED/UNVERIFIED verdicts; adapter specified or recorded as not specifiable; candidate label — Evidence: spike record (P8.04)
- [ ] Capability matrix frozen (8 capabilities); declarations required before test planning, versioned; rejection rule with UNSUPPORTED recording; Phase 7 cross-check — Evidence: matrix (P8.05)
- [ ] Adapter interface frozen (12 operations, required/optional + failure mode); unexposed → UNSUPPORTED; version manifest-recorded — Evidence: spec (P8.06)
- [ ] Adapter protocol specified (JSON-RPC over stdio, PROPOSED); version-mismatch → startup ERROR; message set covers operations + capabilities + errors — Evidence: spec (P8.07)
- [ ] No-interpreter rule enforced per backend (runtime named per execution path); ADR-002 cited as PROPOSED — Evidence: enforcement note (P8.08)
- [ ] Runtime identity + semantics profile defined; profiles cite vendor docs (OQ-09 noted); profile change invalidates silent comparability — Evidence: record format (P8.09)
- [ ] Conformance suite run on every backend (same tests); per-backend labelled bundles; matrix complete, no hiding aggregation; non-certification limits stated — Evidence: matrix report (P8.10)
- [ ] Cross-backend comparison defined; Beremiz-equivalence prohibition; differences dispositioned (4 cases); per-backend scope carried — Evidence: procedure + report (P8.11)
- [ ] HIL gate recorded (separately qualified; checklist exists or OPEN with owner/venue/date); no HIL evidence cited; no CI path to hardware — Evidence: gate note (P8.12)

## Level 3

- [ ] Level 3 defined (§2 + four classes); existing-simulation rule + exclusions; L2/L3 boundary; simulation named per scenario — Evidence: definition note (P8.13)
- [ ] Simulation evaluation done (Visual Components, SIMIT, iPhysics scored on six criteria against primary sources or UNVERIFIED); single recommendation or deferred record; non-build rule — Evidence: evaluation record (P8.14)
- [ ] Simulation adapter specified (or BLOCKED on P8.14); PLC-executes-in-runtime rule; evidence flow to Phase 6 traces — Evidence: spec (P8.15)
- [ ] `simulation_time` defined with time model; no-silent-conversion across three domains; missing timing → UNSUPPORTED/INCONCLUSIVE — Evidence: domain note (P8.16)
- [ ] Level 3 scenario set complete (four §2 classes); beyond-Level-2 content stated; simulation/version/domain/contract named; bundles pass P6.31 or BLOCKED — Evidence: scenarios + bundles (P8.17)

## Evaluation (Gate 5)

- [ ] Four-strategy comparison run (A/B/C/D) on the same corpus/backend/conditions; per-strategy selections + bundles — Evidence: comparison runs (P8.18)
- [ ] Metrics computed (R_T, D_M, P_S, R_S) with §15.2 conditions; D_M undefined rule applied (count shown); labels independent — Evidence: metric values (P8.19)
- [ ] Seven additional §15.2 quantities measured; main.md 7 metrics listed; non-equation stated; reconciliation table complete — Evidence: values + table (P8.20)
- [ ] Corpus created (§15.3 layout; seven requirements per pair; creator + runtimes recorded; corpus-precedes-metrics enforced; versioned + hashed) — Evidence: corpus (P8.21)
- [ ] Dantas pinned (arXiv + specific Zenodo release); conformance-only use; no Dantas-based selection metrics — Evidence: pinning note (P8.22)
- [ ] Ground truth per item (method + independent reviewer + date); not-from-the-selector prohibition — Evidence: method note + records (P8.23)
- [ ] §15.4 judgement recorded (three questions, five aims, met/not met/not assessable with evidence); no arbitrary target; R_T non-proof stated — Evidence: judgement record (P8.24)
- [ ] Reproducibility tested (≥2 re-runs, pinned environment, field-by-field diffs per strategy; failures → ERROR) — Evidence: reproducibility record (P8.25)
- [ ] Gate 5 audits recorded (static analysis; dependency list with licences; licensing circularity — audit not passed while OQ-04 open; candidate not called "audited") — Evidence: audit record (P8.26)
- [ ] External review obtained (team, scope, outcome, findings with severity + owners); five §12 evidences present or missing with owners; stop condition assessed with verdict — Evidence: review + go/no-go pack (P8.27)
- [ ] Draft 0.1 release-candidate pack assembled (seven components); draft cover note (results, non-claims, open items); pack reproducibility verified; draft verdict recorded as DRAFT — Evidence: draft pack (P8.28)
- [ ] Final 0.1 release-candidate pack assembled (eight components incl. the P8.27 review pack); every review finding closed or open with owner; cover note; pack reproducibility verified; verdict recorded (candidate / not a candidate) — Evidence: final pack (P8.33)
- [ ] Roadmap gap recorded (0.2–1.0 undesigned; partial coverage honest; no 0.2–1.0 dates; OQ-03 carried forward) — Evidence: gap note (P8.29)
- [ ] Future-adapter guidance written (§1 rule; seven-step checklist; eight §17 criteria; backend addition is a decision) — Evidence: guidance note (P8.30)
- [ ] Anti-scope audit done (eight §6 exclusions + §12.3/§1 limits checked; drift has severity + owner; repo state verified: foundations/context untouched, docs only, nothing committed/pushed) — Evidence: audit note (P8.31)
- [ ] Handover note lists every P8.01–P8.33 deliverable with location + status, all open decisions with owners, and the Phase 9 handover / Phase 10 re-verification condition — Evidence: handover note (P8.32)

## Gate outcome

- Outcome: ☐ Pass ☐ Pass with conditions ☐ Fail → **NOT HELD — requires the Gate 5 evidence above plus coordinator review**
- Conditions / blocking items: ______________________
- Reviewers: ______________________
- Date: ______________________
