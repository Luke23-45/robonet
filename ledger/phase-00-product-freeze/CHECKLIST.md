# CHECKLIST — Phase 0: Product Freeze, Decisions, and Go/No-Go (Gate 0 entry)

Exit gate: *the product thesis, v0.1 scope, and safety boundary are frozen;
ADR-001–012 are recorded as proposed; every §17 decision and every go/no-go
item has an owner, a decision venue, and a date (or is explicitly unassigned);
the stop condition has been considered; and Phase 1 is authorised to start on
that basis — or the gate fails with recorded blockers.*

Each item needs **evidence** (a named artefact + location), not assertion.
Tick an item only when the evidence exists and is linked. All items are
unchecked: this is a planning ledger; nothing has been executed.

## Product thesis and scope

- [ ] Product thesis frozen (§4, four responsibilities, three levels, Level 3 out of v0.1) — Evidence: `01_product_thesis.md` (P0.01)
- [ ] v0.1 scope A–E frozen; all eight exclusions present, none softened — Evidence: `02_v01_scope.md` (P0.02)
- [ ] First buyer named as hypothesis; five §20 not-established items listed; market claim labelled UNVERIFIED — Evidence: `03_first_buyer.md` (P0.03)
- [ ] Name prohibition recorded; trademark claim labelled UNVERIFIED with a verification task — Evidence: `04_name_and_trademark.md` (P0.04)
- [ ] Competitive boundary recorded; seven not-defensible items listed; differentiation carries the not-verified-exclusive caveat; no SIMIT "regression workflows" claim — Evidence: `05_competitive_boundary.md` (P0.05)

## Research base and standards

- [ ] ISSRE 2023 precise figure (8h 07m 44s → 44m 11s, f7/FDC qualifications) recorded; rounded form not used as a result; no-novelty rule stated — Evidence: `06_research_base.md` §1 (P0.06)
- [ ] Dantas pinning rule recorded (never v1.2.0; pin by record/DOI; not a ready-made selection benchmark) — Evidence: `06_research_base.md` §2 (P0.07)
- [ ] TUM 2014 + LLM 2024 studies labelled UNVERIFIED as cited; Ulewicz candidate labelled candidate-only; 2010 retraction recorded — Evidence: `06_research_base.md` §3 (P0.08)
- [ ] Standards table frozen (7 standards, verified editions; IEC 61131-10 month precision; Rev. 4 DRAFT); no "IL removed" attribution to the foundations; no edition for IEC 61508/62061/ISO 13849 — Evidence: `07_standards.md` (P0.09)
- [ ] PLCopen XML limit recorded (CODESYS quote verbatim); no universal-neutrality claim anywhere — Evidence: `08_interchange_limit.md` (P0.10)
- [ ] Safety boundary frozen (six §12.3 "is NOT" items; four standards named in the no-claim rule) — Evidence: `09_safety_boundary.md` (P0.11)

## Selection, foundations, decisions

- [ ] Conservative principle + ten fallback conditions + six result values + scope record + three modes recorded; never-unqualified-PASS rule stated; 18/42/24 marked ILLUSTRATIVE — Evidence: `10_selection_principles.md` (P0.12)
- [ ] Six foundations cited with DOIs; attribution flags recorded; clock-domain rule stated — Evidence: `11_foundations.md` (P0.13)
- [ ] ADR-001–012 transcribed, all status Proposed, none accepted/scheduled/owned — Evidence: `12_adr_register.md` (P0.14)
- [ ] All eight §17 decisions have owner + venue + date (or explicitly unassigned); biggest-unresolved-decision statement recorded — Evidence: `13_open_decisions.md` (P0.15)
- [ ] OQ-01 recorded as OPEN with both positions and the resolution mechanism — Evidence: `13_open_decisions.md` §OQ-01 (P0.16)
- [ ] Spikes A/B/C defined with winner criteria and evidence standard; none recorded as run — Evidence: `14_gate0_spikes.md` (P0.17)
- [ ] Execution rules frozen (no-interpreter, 8 capabilities + rejection rule, 3 categories, simulation boundary, source/runtime distinction with UNVERIFIED flag) — Evidence: `15_execution_rules.md` (P0.18)

## Gate, licence, schedule

- [ ] Go/no-go gate carried in full (5 items + stop condition); §16 gap recorded; item (4) benchmark dependence recorded — Evidence: `16_go_no_go.md` (P0.19)
- [ ] Licence UNDECIDED; no open-source claim; Gate 5 circularity recorded — Evidence: `17_licence.md` (P0.20)
- [ ] Schedule recorded as stated (8–12 / 12 weeks, no commitment); roadmap gap recorded (0.2–1.0, no design trace) — Evidence: `18_schedule_and_roadmap.md` (P0.21)

## Security, gaps, audit

- [ ] Deployment model + all eleven §12.2 controls + HIL rule recorded — Evidence: `19_deployment_and_security.md` (P0.22)
- [ ] OQ-28, OQ-06, OQ-27 recorded; no-assumption rule for "qualified" stated — Evidence: `20_open_gaps.md` (P0.23)
- [ ] Three CNC state models recorded; NO-canonical ruling stated; OQ-29/OQ-22 recorded; §14.1 image marked illustrative/UNVERIFIED — Evidence: `21_cnc_state_models.md` (P0.24)
- [ ] Both metric sets recorded without equating; OQ-32/OQ-33 open; no numeric benchmark target set — Evidence: `22_metrics.md` (P0.25)
- [ ] OQ-25/OQ-26 recorded as Phase 1 inputs; no hash algorithm assumed; hash-limit + golden-trace rules stated — Evidence: `23_evidence_gaps.md` (P0.26)
- [ ] OQ-16/OQ-17 recorded; 13 modules vs 11 crates tabled; no invented mapping — Evidence: `24_architecture_gaps.md` (P0.27)
- [ ] OQ-01–OQ-35 coverage table complete; every ID has an owner; OQ-34/OQ-35 marked foundations-owner items — Evidence: `25_oq_coverage.md` (P0.28)
- [ ] Foundations audit recorded (destroyed diagrams, no main.md §1, orphan markers, no-edit rule) — Evidence: `26_foundations_audit.md` (P0.29)
- [ ] Research cut-off check complete; Rev. 4 re-check on the watch list; invalidation statement recorded — Evidence: `RESEARCH.md` §9 (P0.30)
- [ ] Foundations cross-check register complete (12 conflicts, each with a ruling) — Evidence: `27_foundations_crosscheck.md` (P0.31)

## Handover and gate

- [ ] Exit-gate review held; go/no-go statuses + stop-condition verdict recorded; outcome (pass / pass with conditions / fail) recorded with conditions/blockers/dissent; anti-scope audit passed — Evidence: `28_exit_gate_review.md` (P0.32)
- [ ] Handover pack lists every deliverable with location + status; all ten inherited open items listed; Phase 1 entry condition stated — Evidence: `29_handover_pack.md` (P0.33)

## Gate outcome

- Outcome: ☐ Pass ☐ Pass with conditions ☐ Fail → **NOT HELD — requires the human reviewer groups; see `28_exit_gate_review.md` (P0.32)**
- Conditions / blocking items: ______________________
- Reviewers (names + groups): ________ (to be recorded at the gate meeting)
- Date: ________ (date of the gate meeting)
