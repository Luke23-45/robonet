# Ledger — Phase 10: Pilot Verification + Release Hardening

| Field | Value |
|---|---|
| Phase | Phase 10 — Pilot verification + release hardening (system_design §15.4 success criteria, §16 Gates 4–5 + 12-week program, §20 final assessment + change-to-evidence prototype milestone; main.md §12 go/no-go gate, §12 security/OT, §12.3 safety boundary) |
| Traces | system_design §8.4, §8.5, §11.1, §11.2, §12.1–§12.3, §14.3, §14.4, §15.4, §16 Gates 4–5, §17, §18 ADR-001–ADR-012, §20; main.md §6, §8, §9, §10, §11, §12; context 03, 11, 13, 14 |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Authority | `docs/foundations/main.md` (518 lines) and `docs/foundations/system_design.md` (2,110 lines, §§1–20) govern; `docs/context/` v5 FINALIZED (28 Nov 2026) is the working context — v5 had NO fresh independent review, so every version/date/number acted on here must be re-verified against a primary source at the time of use |
| Safety boundary | Nothing in this phase authorises safety or certification claims. Workcell CI is regression-testing infrastructure, not a functional-safety verification platform (system_design §1, §12.3). Passing Workcell CI tests does not establish compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849. HIL is a later, separately qualified integration (§10.2 category C), not part of v0.1. A partial run must never become an unqualified PASS (§8.5). Results are exactly one of PASS / FAIL / INCONCLUSIVE / UNSUPPORTED / ERROR / CANCELLED (§8.5) |
| Release scope | The release candidate is v0.1 (main.md §6), not v1.0. The 0.2–1.0 roadmap (main.md §9) is NOT designed (context 14, OQ-03) and must not be claimed as designed in this phase |
| Naming | The product is **Workcell CI**. Do not publish under the name "CellGuard" (main.md §11; context 01). The name is not cleared |
| Spelling | "license" (US spelling); "acknowledgement" (noun) — per the FlexCore template convention carried into this ledger |

## How to use this ledger

- Every subtask has an ID (`P10.01`…), a trace to a real section, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence.
- All checkboxes are `- [ ]` (unchecked). Tick a box only with evidence attached.
- Decisions remain OPEN until recorded by their owner in a recorded venue. A recommended default used for verification work must never be written up as decided, approved, or committed. The first PLC/toolchain target, Gate 0, and the main.md §12 go/no-go gate are still open and are assessed in this phase, not assumed passed.
- The handover subtask (P10.32) is the v0.1 release-candidate handover. It is NOT a finalization claim: this phase does not write MASTER_LEDGER.md, README.md, or FINALIZATION.md — the coordinator assembles those. The final evidence package (P10.33) is numbered after P10.32 but executes before it (see the sequencing note).
- Cross-references: the coordinator and later work reference `P10.xx` IDs. Do not renumber; new subtasks continue the sequence.
- **Sequencing (v2, M-03; v3, H-01 it-02):** work in dependency order, not ID order — P10.09 precedes P10.23 (the review plan needs the team P10.09 records); P10.23 needs the P10.28 draft package although P10.28 is numbered after P10.23; the final package (P10.33) follows P10.23 and precedes P10.29/P10.32 although it is numbered after them — P10.29 and P10.32 depend on P10.33.

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person, until the project assigns names.

---

## P10.01 — Re-verify Gate 4: the end-to-end change-to-evidence workflow

- **Objective:** Re-run and verify the Gate 4 deliverable — an end-to-end change-to-evidence workflow — on the frozen toolchain, so Phase 10's verification starts from a working pipeline rather than from earlier claims about one.
- **Trace:** system_design §16 Gate 4 (weeks 9–10; implement impact-based selection, full-suite fallback, trace capture, test-result semantics, evidence bundles; deliverable: an end-to-end change-to-evidence workflow); §8.2; §11
- **Inputs / prerequisites:** Phase 9 handover pack (P9.32); P6.31 (the Gate 4 implementation — Phase 6 outputs; verify at start which Gate 4 artefacts actually exist; if Gate 4 was never completed, record that as a blocker, do not assume it).
- **Steps:**
  1. Take one controlled change from the Phase 9 corpus (P8.21 corpus v1 as extended by P9.15 run #1) and run it through the full workflow: import → diff → dependency graph → impact → selection → execution → trace capture → evidence bundle.
  2. Verify each stage's output exists and is linked: project-diff, impact-analysis, selection decision with reasons, executed tests, traces, assertions, manifest.
  3. Verify the fallback fired correctly on at least one §8.4 condition in this run, or record that no fallback condition occurred in this run (and why that does not prove fallback works — P9.25 is the fallback evidence).
  4. Verify the §8.5 result + scope on the run (type, executed, available, omitted, selection_reason).
  5. Record the Gate 4 re-verification verdict: VERIFIED (workflow runs end-to-end on the frozen toolchain) or NOT VERIFIED (stage + missing evidence named).
- **Deliverable / output:** Gate 4 re-verification report (run evidence + per-stage check + verdict).
- **Acceptance criteria / exit check:**
  - [ ] One controlled change ran end-to-end through every workflow stage.
  - [ ] Every stage's output exists and is linked in the evidence bundle.
  - [ ] Fallback behaviour is verified or explicitly recorded as not exercised in this run.
  - [ ] The §8.5 result + scope is recorded for the run.
  - [ ] The verdict is VERIFIED or NOT VERIFIED with the missing stage/evidence named.
- **Owner role:** Test engineering + platform engineering
- **Dependencies:** P9.32 handover; P6.31 (Gate 4 implementation)
- **Verification method:** Independent re-run of the same change by a second engineer; stage-output inventory check against the §11.2 bundle structure.
- **Risks / failure modes:** Gate 4 assumed complete from Phase 8 claims without a re-run; a stage output missing but the run still called end-to-end. Mitigation: re-run + per-stage inventory.

## P10.02 — Write the Gate 5 re-verification plan (Phase 8 already executed the evaluation — this phase re-verifies, it does not re-run it)

- **Objective:** Write the Gate 5 re-verification plan covering every §16 Gate 5 element — baseline comparisons, controlled mutations, reproducibility tests, static analysis, dependency and licensing audits, external engineering review — with an owner and an evidence artefact per element, before any of it is re-verified.
- **Trace:** system_design §16 Gate 5 (weeks 11–12; deliverable: an honest, reproducible 0.1 release candidate); context 14 (Gates 0–5 table)
- **Inputs / prerequisites:** P10.01; Phase 8 RC (P8.33) + draft report (P8.28); Phase 9 benchmark report (P9.29); the §15.4 aims table.
- **Steps:**
  1. List the six Gate 5 elements verbatim from §16: baseline comparisons; controlled mutations; reproducibility tests; static analysis; dependency and licensing audits; external engineering review.
  2. For each element, name: the owner role, the input artefacts (the Phase 8/9 outputs that evidence it), the re-verification procedure (which later subtask re-verifies it), and the evidence artefact that will prove the re-verification ran.
  3. State explicitly that Phase 8 executed the evaluation (P8.18–P8.28, P8.33) and Phase 9 extended it (P9.28–P9.30); this phase re-verifies the evidence and renders the verdict — no element is re-run as a fresh evaluation.
  4. State the Gate 5 standard in writing: the deliverable is "an honest, reproducible 0.1 release candidate" (§16) — honesty is a criterion, so every element's report must carry its limits and failures, not only its passes.
  5. Sequence the elements (which must precede which) and record the sequencing in PLAN.md.
  6. Record the plan version and the condition for changing it (plan changes are recorded, not silent).
- **Deliverable / output:** `gate-5-evaluation-plan.md` (versioned): six elements × (owner, inputs, re-verification procedure, evidence artefact) + sequencing + honesty standard. (Filename kept: it is the Gate 5 evaluation plan; its content is the re-verification of the Phase 8 execution.)
- **Acceptance criteria / exit check:**
  - [ ] All six §16 Gate 5 elements are listed verbatim.
  - [ ] Every element has an owner, inputs, re-verification procedure subtask, and evidence artefact (re-verifying the Phase 8 execution — no element is re-run as a fresh evaluation).
  - [ ] The "honest, reproducible 0.1 release candidate" standard is stated with its limits-and-failures requirement.
  - [ ] Sequencing is recorded.
  - [ ] The plan is versioned with a change condition.
- **Owner role:** Phase lead
- **Dependencies:** P10.01; P8.33; P9.29.
- **Verification method:** Check each element against §16; confirm every element maps to a later subtask in this ledger (P10.03–P10.23).
- **Risks / failure modes:** An element with no owner or no evidence artefact (runs but proves nothing); honesty standard unstated (failures hidden); the Phase 8 evaluation re-run as if it never happened (duplicated work, divergent evidence). Mitigation: per-element ownership + evidence + honesty standard + the re-verification statement.

## P10.03 — Assess the §15.4 success criteria (five aims, met/not-met with evidence)

- **Objective:** Assess each of the five §15.4 success aims against the Phase 9 benchmark evidence and record met/not-met with the evidence cited — this is the honest first-research-result verdict, not a marketing summary.
- **Trace:** system_design §15.4 (no missed impacted tests in the ground-truth revision set; no false PASS when execution/analysis is incomplete; reproducible test selection; explicitly documented unsupported constructs; demonstrated execution-time savings on at least some nontrivial suites); context 13
- **Inputs / prerequisites:** P9.29 benchmark report; P9.30 independent-review record; P10.02.
- **Steps:**
  1. For each aim, cite the specific evidence (report section, run ID, corpus version) that supports or fails it.
  2. Mark each aim met / partially met / not met / not assessable (with the reason — e.g. corpus blocked, P9.15).
  3. Answer §15.4's three questions in writing (does dependency analysis correctly identify affected tests for the supported change classes? does selection retain mutation-detection capability relative to the full suite? does reduced cost outweigh overhead?) or mark each unanswered with the reason.
  4. State the §15.4 caveat with the verdict: the first aim is "a benchmark acceptance target, not a proof that the algorithm is safe for all industrial programs" (§15.4).
  5. Record that no arbitrary claim such as "70% faster testing" is set or claimed (§15.4).
- **Deliverable / output:** `success-criteria-assessment.md` — five aims × (verdict + evidence) + three questions + caveats.
- **Acceptance criteria / exit check:**
  - [ ] All five §15.4 aims have a verdict with cited evidence.
  - [ ] Any aim marked not assessable names the reason.
  - [ ] All three §15.4 questions are answered or marked unanswered with reasons.
  - [ ] The benchmark-target-not-proof caveat is stated with the verdict.
  - [ ] No arbitrary speedup claim appears.
- **Owner role:** Research + phase lead
- **Dependencies:** P9.29, P9.30; P10.02.
- **Verification method:** Independent check of one aim's evidence citation against the P9.29 report; confirm no speedup claim exists in the document.
- **Risks / failure modes:** Aims marked met on weak evidence; the benchmark-target caveat dropped. Mitigation: evidence citations + caveat as fixed text.

## P10.04 — Re-verify the §20 change-to-evidence prototype milestone (five acceptance items)

- **Objective:** Re-verify the §20 first-milestone acceptance items against the built system — the milestone that, per §20, is "the point at which Workcell CI starts becoming a real engineering product" — and record each item as met or not-met.
- **Trace:** system_design §20 (change-to-evidence prototype; acceptance: correctly identifies the controlled changes in our benchmark; does not omit a known impacted test in the supported test corpus; falls back to full execution whenever analysis is incomplete; detects deliberately injected faults covered by the full reference suite; reproduces the same results under the same pinned environment)
- **Inputs / prerequisites:** P10.01; P9.29; the prototype inputs (one PLC project revision, its modified revision, a known test suite, a supported execution environment — §20).
- **Steps:**
  1. Verify the prototype inputs exist and are recorded: one PLC project revision, its modified revision, a known test suite, a supported PLC execution environment. Any missing input is recorded as a milestone blocker, not worked around.
  2. Verify the prototype outputs exist: structured source/config diff; explainable dependency and impact graph; conservative test-selection decision; executed regression tests; captured execution traces; reproducible evidence package.
  3. Test each of the five §20 acceptance items in turn, with the evidence per item (run IDs, corpus version, backend).
  4. Record the milestone verdict: MET (all five items evidenced) or NOT MET (items listed with the missing evidence).
  5. Record §20's own standard in the verdict: the milestone is met by demonstrating, on an actual PLC program, that the system understands a change, selects the relevant tests, executes the real control software, and produces evidence another engineer can independently inspect — not by having a dashboard, multiple adapters, or an AI feature.
- **Deliverable / output:** `prototype-milestone-verification.md` — inputs check, outputs check, five acceptance items × (verdict + evidence), milestone verdict.
- **Acceptance criteria / exit check:**
  - [ ] All four prototype inputs are verified present or recorded as blockers.
  - [ ] All six prototype outputs exist and are linked.
  - [ ] All five acceptance items have a verdict with evidence.
  - [ ] The milestone verdict is MET or NOT MET with the missing items named.
  - [ ] The §20 standard (demonstration on an actual PLC program) is stated with the verdict.
- **Owner role:** Phase lead + test engineering
- **Dependencies:** P10.01; P9.29.
- **Verification method:** Independent engineer inspects the evidence package for one acceptance item without assistance from the implementers.
- **Risks / failure modes:** Milestone claimed met without the real-program demonstration; a missing input worked around with a synthetic substitute. Mitigation: input/output inventory + per-item evidence.

## P10.05 — Go/no-go evidence item 1: interview five qualified automation engineers or system integrators

- **Objective:** Record the status of main.md §12 go/no-go evidence item 1 — five qualified automation-engineer/system-integrator interviews — with the interviews themselves (or their absence) as the evidence.
- **Trace:** main.md §12 (go/no-go item 1); context 14 (go/no-go gate, LOST in §16 — recorded in full)
- **Inputs / prerequisites:** P0.19 (go/no-go item 1 assignment); any interview records from Gate 0 work — verify at start whether any exist; if none exist, record that.
- **Steps:**
  1. List the five interviews required: interviewee role/organisation (or "not yet interviewed"), date, and the record location for each.
  2. For each completed interview, record the substance relevant to the gate: the interviewee's existing test workflow, whether their tools already provide change-aware selection, and their willingness to evaluate.
  3. Record "qualified" as an open operationalisation gap (context 14, OQ-06): the foundations never define "qualified" — record the working definition this phase used, and label it as the phase's working definition, not a foundation definition.
  4. Mark the item met (five interviews recorded), partially met (count + missing named), or not met (zero interviews).
  5. Hand the "already have adequate change-aware selection" answers to P10.10 (stop condition).
- **Deliverable / output:** `go-nogo-item-1-interviews.md` — five interview records or the missing-interview list + working definition of "qualified".
- **Acceptance criteria / exit check:**
  - [ ] Five interview slots are listed with status each (done with record location, or not yet interviewed).
  - [ ] Each completed interview records workflow, existing change-aware selection, and evaluation willingness.
  - [ ] The "qualified" working definition is recorded and labelled as the phase's, not the foundations'.
  - [ ] The item verdict is met / partially met / not met with the count.
  - [ ] Existing-selection answers are handed to P10.10.
- **Owner role:** Product + research
- **Dependencies:** P0.19 (go/no-go evidence item 1 carried into Gate 0 — the assignment/owner record; the interviews themselves are an external input). If no interviews exist, this subtask records that — it does not conduct the interviews itself unless the plan assigns it.
- **Verification method:** Inspect the interview records (or their absence) at the locations named.
- **Risks / failure modes:** Interviews claimed without records; "qualified" used without a definition; stop-condition answers not carried forward. Mitigation: record-location rule + working definition + handover to P10.10.

## P10.06 — Go/no-go evidence item 2: one representative PLC project and its test scenarios, authorised

- **Objective:** Record the status of main.md §12 go/no-go evidence item 2 — one representative PLC project and its relevant test scenarios, with authorisation to use them — with the project and the authorisation as the evidence.
- **Trace:** main.md §12 (go/no-go item 2); context 14 (OQ-30); context 12 (OQ-30)
- **Inputs / prerequisites:** P7.27 (Gate 0 project record, if any); P8.21/P9.15 corpus record.
- **Steps:**
  1. Name the representative project (or record "none identified").
  2. Record the authorisation: who authorised use, for what scope, and where the authorisation is stored. An unauthorised project does not satisfy this item.
  3. List the relevant test scenarios obtained with the project and their coverage of the CNC reference scenarios (§14.3).
  4. Mark the item met (project + scenarios + authorisation all present), partially met (what is missing named), or not met.
  5. If not met, record the consequence for P10.04 (prototype inputs) and P10.08 (mutation benchmark) — both depend on this item.
- **Deliverable / output:** `go-nogo-item-2-project.md` — project identity, authorisation record, scenario list, verdict.
- **Acceptance criteria / exit check:**
  - [ ] The project is named or recorded as none identified.
  - [ ] The authorisation (who, scope, storage location) is recorded; no unauthorised project counts.
  - [ ] The test scenarios are listed with their §14.3 coverage.
  - [ ] The item verdict is met / partially met / not met.
  - [ ] The consequence for P10.04/P10.08 is recorded if not met.
- **Owner role:** Product + phase lead
- **Dependencies:** P7.27 (the Gate 0 project — the project itself is an external input; the record of it is P7.27's); P9.15.
- **Verification method:** Inspect the authorisation at its stored location; check the scenario list against §14.3.
- **Risks / failure modes:** An unauthorised or unrepresentative project counted as the item; scenarios assumed present. Mitigation: authorisation rule + scenario list.

## P10.07 — Go/no-go evidence item 3: existing test workflow and baseline execution time

- **Objective:** Record the status of main.md §12 go/no-go evidence item 3 — the existing test workflow and baseline execution time, established from the representative project — with measured numbers, not estimates.
- **Trace:** main.md §12 (go/no-go item 3); system_design §15.2 (T_full measured on the same backend); context 14
- **Inputs / prerequisites:** P10.06 (project); P9.11/P9.12 (full-suite timing method).
- **Steps:**
  1. Document the existing test workflow as the integrator actually runs it (steps, tools, frequency, who runs it) — from the P10.05 interviews and the project record, not from assumption.
  2. Measure the baseline: full-suite execution time T_full on the pinned backend under equivalent conditions (§15.2), with the run IDs and environment recorded.
  3. Record the baseline's scope: which tests, which project revision, which backend version — a baseline without scope is not a baseline.
  4. Mark the item met (workflow documented + baseline measured), partially met, or not met, with the missing piece named.
  5. Hand the baseline to P10.08 (selection must beat the baseline without losing detections) and P9.22 (overhead accounting).
- **Deliverable / output:** `go-nogo-item-3-baseline.md` — workflow description + measured T_full with scope + verdict.
- **Acceptance criteria / exit check:**
  - [ ] The workflow is documented from interview/project evidence, not assumption.
  - [ ] T_full is measured on the pinned backend with run IDs and environment recorded.
  - [ ] The baseline scope (tests, revision, backend version) is recorded.
  - [ ] The item verdict is met / partially met / not met.
  - [ ] The baseline is handed to P10.08 and P9.22.
- **Owner role:** Test engineering + research
- **Dependencies:** P10.06; P9.11/P9.12.
- **Verification method:** Re-run the baseline measurement and compare; check the workflow description against the interview records.
- **Risks / failure modes:** Baseline estimated instead of measured; baseline measured on a different backend than the selection runs. Mitigation: measured-only rule + same-backend rule.

## P10.08 — Go/no-go evidence item 4: selection reduces unnecessary execution without losing detections

- **Objective:** Record the status of main.md §12 go/no-go evidence item 4 — demonstrate that change-aware selection reduces unnecessary execution without losing detections in the agreed mutation benchmark — from the Phase 9 benchmark evidence, with the "agreed" benchmark named.
- **Trace:** main.md §12 (go/no-go item 4); system_design §15.4; §15.2 (D_M); context 13; context 14
- **Inputs / prerequisites:** P9.29 benchmark report; P10.07 baseline; the agreed mutation benchmark (P8.21/P9.15 corpus — name it).
- **Steps:**
  1. Name the agreed mutation benchmark (corpus version + revision pairs + mutant set) and record who agreed it and when; if no benchmark was ever agreed, record that — the item cannot be met on an unagreed benchmark.
  2. Extract from P9.29: execution-time reduction (R_T with counts and conditions) and detection retention (D_M with counts, per class per P9.23).
  3. Apply the honest-reading rules: R_T without overhead accounting (P9.22) does not demonstrate net reduction; D_M with a zero denominator is undefined (P9.06), not retention.
  4. Mark the item met (reduction demonstrated + no detection loss on the agreed benchmark), partially met, or not met, with the numbers cited.
  5. Record the limit: demonstration on the agreed benchmark is not a claim about all programs or all change classes (§15.4 caveat).
- **Deliverable / output:** `go-nogo-item-4-selection-benefit.md` — agreed benchmark identity + R_T/D_M evidence + verdict + limits.
- **Acceptance criteria / exit check:**
  - [ ] The agreed mutation benchmark is named with who agreed it and when (or recorded as never agreed).
  - [ ] R_T and D_M are cited with counts, conditions, and overhead accounting.
  - [ ] The zero-denominator and overhead rules are applied.
  - [ ] The item verdict is met / partially met / not met with numbers cited.
  - [ ] The benchmark-only limit is stated.
- **Owner role:** Research + test engineering
- **Dependencies:** P9.29; P10.07.
- **Verification method:** Re-derive R_T and D_M for one revision pair from raw run data; check the agreement record for the benchmark.
- **Risks / failure modes:** Item claimed met on an unagreed benchmark; R_T without overhead; D_M from a zero denominator. Mitigation: agreement record + honest-reading rules.

## P10.09 — Go/no-go evidence item 5: one external engineering team willing to evaluate the result

- **Objective:** Record the status of main.md §12 go/no-go evidence item 5 — one external engineering team willing to evaluate the result — with the team's commitment as the evidence.
- **Trace:** main.md §12 (go/no-go item 5); system_design §16 Gate 5 (external engineering review); context 14
- **Inputs / prerequisites:** P10.05 interview records (evaluation willingness).
- **Steps:**
  1. Name the external engineering team (or record "none secured").
  2. Record the commitment: who committed, what they will evaluate (scope), and where the commitment is stored. Willingness expressed in an interview (P10.05) counts only if it is confirmed as a commitment for this evaluation, not as a general expression of interest.
  3. Record the evaluation scope agreed with the team (which artefacts, which environment, what access) and any conditions they set.
  4. Mark the item met (team + confirmed commitment + scope), partially met, or not met.
  5. Hand the team and scope to P10.23 (external review execution).
- **Deliverable / output:** `go-nogo-item-5-evaluator.md` — team identity, commitment record, evaluation scope, verdict.
- **Acceptance criteria / exit check:**
  - [ ] The team is named or recorded as none secured.
  - [ ] The commitment is recorded with who, what scope, and storage location.
  - [ ] General interest is not counted as a commitment; the distinction is recorded.
  - [ ] The evaluation scope and conditions are recorded.
  - [ ] The item verdict is met / partially met / not met, and the team/scope are handed to P10.23.
- **Owner role:** Product + phase lead
- **Dependencies:** P10.05.
- **Sequencing (v2, M-03):** complete this subtask before P10.23 (the review plan needs the team this subtask records); work in dependency order, not ID order.
- **Verification method:** Inspect the commitment record at its stored location; confirm the scope with the team where possible.
- **Risks / failure modes:** General interest counted as a commitment; a team named without a scope. Mitigation: commitment-vs-interest rule + scope record.

## P10.10 — Go/no-go verdict and the stop condition

- **Objective:** Render the main.md §12 go/no-go verdict from the five evidence items (P10.05–P10.09) and apply the stop condition — if prospective users already have adequate change-aware test selection in their existing tools, we stop rather than manufacture a market gap.
- **Trace:** main.md §12 (go/no-go gate + stop condition, verbatim substance); context 14 (go/no-go gate recorded in full; §16 Gate 0 does NOT carry it)
- **Inputs / prerequisites:** P10.05–P10.09.
- **Steps:**
  1. Tabulate the five items with their verdicts and evidence locations.
  2. Apply the stop condition first: review the P10.05 answers on existing change-aware selection. If the evidence shows prospective users already have adequate change-aware test selection in their existing tools, record STOP with the evidence cited — the gate does not proceed to a GO on other grounds.
  3. If the stop condition does not trigger, render the verdict: GO (all five items met), CONDITIONAL GO (items partially met with the missing evidence and a date to close each), or NO-GO (any item not met with no credible close plan).
  4. Record the verdict, the evidence table, and the decision-maker (owner role + name where assigned) and date.
  5. Record the consequence: a NO-GO or STOP verdict means the v0.1 release candidate (P10.32) is not promoted as a go/no-go-passed release; the RC handover must carry the verdict verbatim.
- **Deliverable / output:** `go-nogo-verdict.md` — five-item table + stop-condition assessment + verdict + decision-maker + date + consequence.
- **Acceptance criteria / exit check:**
  - [ ] All five items are tabulated with verdicts and evidence locations.
  - [ ] The stop condition is assessed first, with the P10.05 evidence cited.
  - [ ] The verdict is GO / CONDITIONAL GO / NO-GO / STOP, with the missing evidence or close plan named.
  - [ ] The decision-maker and date are recorded.
  - [ ] The consequence for the RC handover (P10.32) is stated.
- **Owner role:** Phase lead + product (decision-maker)
- **Dependencies:** P10.05–P10.09.
- **Verification method:** Independent check that the five-item table matches P10.05–P10.09 verdicts; confirm the stop-condition assessment cites interview evidence.
- **Risks / failure modes:** Stop condition skipped because the other items look good; a CONDITIONAL GO with no close dates; the verdict not carried into the RC handover. Mitigation: stop-first rule + close-plan requirement + handover carry.

## P10.11 — Freeze-check the v0.1 scope (main.md §6 A–E) and its exclusions

- **Objective:** Verify the release candidate contains exactly the v0.1 scope (main.md §6 A–E) and none of its exclusions, so scope creep is caught before the RC is assembled.
- **Trace:** main.md §6 (v0.1 scope A–E; exclusions); system_design §4 (product definition); context 01
- **Inputs / prerequisites:** P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32 (the implementation outputs, Phases 0–9); the main.md §6 scope and exclusion lists.
- **Steps:**
  1. Check each scope element: (A) project ingestion — one defined IEC 61131-3 format or supported vendor export; (B) change-impact analysis — two-version comparison, dependency graph, signal/test mapping; (C) test specification — versioned YAML/JSON, preconditions/inputs/expected states/timeouts, contract association; (D) test execution — one existing runtime/virtual-controller backend, I/O peer simulation, traces, selected or full suite; (E) regression evidence — selected/skipped tests with reasons, selected-vs-full comparison, coverage + mutation-based fault detection, machine/human-readable export, Git-based CI integration.
  2. Check each exclusion is still excluded: no custom 3D simulator; no new PLC language; no RAPID/KRL/URScript compiler; no replacement for RobotStudio/SIMIT/RoboDK/Visual Components; no autonomous machine programming; no safety PLC code generation or safety certification; no universal vendor adapter; no AI-generated expected results without qualified review.
  3. Record any scope element that is partial (which part, with evidence) and any exclusion that has crept in (where, with evidence).
  4. Mark the scope verdict: COMPLETE (all A–E evidenced, no exclusions present), PARTIAL (elements listed), or SCOPE BREACH (exclusion present).
  5. Hand partial elements and breaches to P10.29 (release decision record) as conditions.
- **Deliverable / output:** `v01-scope-freeze-check.md` — per-element check + per-exclusion check + verdict.
- **Acceptance criteria / exit check:**
  - [ ] All five scope elements (A–E) are checked with evidence per sub-item.
  - [ ] All eight exclusions are checked as absent, with the check location named.
  - [ ] Partial elements and any breaches are listed with evidence.
  - [ ] The scope verdict is COMPLETE / PARTIAL / SCOPE BREACH.
  - [ ] Partials and breaches are handed to P10.29 as conditions.
- **Owner role:** Phase lead + product
- **Dependencies:** P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32 (verify at start which exist)
- **Verification method:** Spot-check two scope sub-items and two exclusions against the implementation/ledger evidence.
- **Risks / failure modes:** Scope claimed complete on partial evidence; an exclusion (e.g. a second adapter presented as universal) slipping in. Mitigation: per-sub-item evidence + explicit exclusion checks.

## P10.12 — Versioning, changelog, and release naming for the v0.1 release candidate

- **Objective:** Freeze the RC version, name, and changelog rules (SemVer, 0.1.0-rc, pre-1.0 meaning) following the release practice of top projects, so the RC is identifiable, reproducible, and not mistaken for a 1.0.
- **Trace:** main.md §6 (v0.1); main.md §9 (0.2–1.0 roadmap, NOT designed — OQ-03); RESEARCH.md R-P10-04 (Rust release process; SemVer 2.0.0)
- **Inputs / prerequisites:** P10.11 scope verdict; RESEARCH.md R-P10-04.
- **Steps:**
  1. Set the RC version as `0.1.0-rc.N` (N incrementing per RC rebuild), following SemVer 2.0.0 pre-release rules: `0.x` is initial development; breaking changes are expected and must be communicated, not hidden.
  2. Record the Rust release-process pattern as the reference (RESEARCH.md R-P10-04): version-bump commit, beta/pre-release testing period before promotion, release notes from the change list, promotion only after the pre-release period — adapted to Workcell CI's scale and recorded as an adaptation, not a copy.
  3. Write the changelog for the RC from the actual change list (phases 0–9 outputs + known limitations from P10.22); every entry cites its evidence.
  4. State the naming rule: the RC is "Workcell CI v0.1.0-rc.N", never "v1.0" and never "Workcell CI 1.0"; the roadmap items 0.2–1.0 are listed as not designed (OQ-03), with no dates.
  5. Record the RC rebuild rule: any change after rc.N requires rc.N+1 and a changelog entry; no silent patching of a released RC.
- **Deliverable / output:** `release-versioning-changelog.md` — version, naming rules, changelog, rebuild rule.
- **Acceptance criteria / exit check:**
  - [ ] The RC version follows SemVer pre-release form (`0.1.0-rc.N`).
  - [ ] The release-process reference (Rust) is recorded with its adaptations.
  - [ ] The changelog is written from the actual change list with evidence per entry.
  - [ ] The naming rule (never "v1.0"; 0.2–1.0 not designed, no dates) is stated.
  - [ ] The rebuild rule (new rc.N per change, changelog entry) is stated.
- **Owner role:** Phase lead + platform engineering
- **Dependencies:** P10.11.
- **Verification method:** Check the version string against SemVer pre-release rules; check every changelog entry has an evidence citation.
- **Risks / failure modes:** RC labelled as 1.0; changelog entries without evidence; silent RC patching. Mitigation: naming rule + evidence-per-entry + rebuild rule.

## P10.13 — Reproducibility: pinned environment, hash algorithm (OQ-25), manifest schema (OQ-26)

- **Objective:** Close the reproducibility loop for the RC: pin the environment, name the hash algorithm the foundations leave unspecified (OQ-25), and freeze the evidence-manifest schema the foundations leave undefined (OQ-26) — as decisions recorded here, not as silent assumptions.
- **Trace:** system_design §11.1 (evidence manifest fields); §11.2 (bundle structure); §20 (reproduces the same results under the same pinned environment); context 10 (OQ-25 hash algorithm; OQ-26 manifest schema); context 14
- **Inputs / prerequisites:** P10.01; P6.01, P6.02, P6.03, P6.05 (the Phase 6 evidence-pipeline outputs); context 10.
- **Steps:**
  1. Pin the RC environment: toolchain versions, runtime identity/version, backend version, OS/container image, and the clock profile — record each with its version string.
  2. Decide and record the hash algorithm for project/evidence hashes (OQ-25): name the algorithm (e.g. SHA-256), record the decision, the decision-maker, and the date. If no decision is made, record OQ-25 as still open and state that hashes in the RC are labelled with the algorithm actually used per artefact (never an unnamed hash).
  3. Freeze the manifest schema (OQ-26): take the §11.1 field list as the minimum (project hash, configuration hash, normalized-model hash, toolchain identity, runtime identity, backend version, contract hash, test-suite hash, selection-algorithm version, clock profile, random seed, execution trace, result) and define the exact JSON schema (field names, types, required/optional) — record it as the phase's frozen schema, versioned.
  4. Verify reproducibility: run the P10.01 workflow twice on the pinned environment and compare manifests field-for-field (hashes must match where inputs match).
  5. Record the schema and algorithm versions in the RC evidence package (P10.33).
- **Deliverable / output:** Pinned-environment record + hash-algorithm decision (or open status) + `evidence-manifest-schema.json` (versioned) + reproducibility check report.
- **Acceptance criteria / exit check:**
  - [ ] The environment is pinned with version strings for toolchain, runtime, backend, OS/image, clock profile.
  - [ ] The hash algorithm is decided (with decision-maker + date) or recorded as still open with per-artefact labelling.
  - [ ] The manifest schema is frozen (JSON schema, §11.1 fields as minimum, versioned).
  - [ ] Two runs on the pinned environment produce matching manifests where inputs match.
  - [ ] Schema and algorithm versions are recorded in the RC package.
- **Owner role:** Platform engineering
- **Dependencies:** P10.01; P6.01, P6.02, P6.03, P6.05
- **Verification method:** Diff the two run manifests; validate a sample manifest against the frozen schema.
- **Risks / failure modes:** Unnamed hash algorithm (hashes unverifiable); schema drift between runs; environment unpinned (results unreproducible). Mitigation: decision-or-open rule + schema freeze + two-run check.

## P10.14 — Audit the evidence bundle (§11.2 structure, hashes, no custody claim)

- **Objective:** Audit the RC evidence bundle against the §11.2 structure and verify its hashes — and record that hashing alone proves neither correctness nor a digitally signed chain of custody.
- **Trace:** system_design §11.2 (bundle structure: manifest.json, project-diff.json, impact-analysis.json, selection.json, tests/, traces/, assertions.json, test-results.junit.xml, report.html); §11.1; context 10
- **Inputs / prerequisites:** P10.13; one complete RC run bundle.
- **Steps:**
  1. Check the bundle contains every §11.2 element (manifest.json, project-diff.json, impact-analysis.json, selection.json, tests/, traces/, assertions.json, test-results.junit.xml, report.html) — missing elements are listed, not assumed present.
  2. Verify the cryptographic hashes of generated artifacts (P10.13 algorithm) against the manifest; any mismatch is a defect.
  3. Verify the manifest is immutable for the run (no post-hoc edits; if code or test definitions changed, the record is a different evidence record — §11.1).
  4. Record the §11.2 limit in the bundle README: hashing does not prove correctness and does not provide a digitally signed chain of custody.
  5. Verify the JUnit XML integrates with an established CI system (import test) and the HTML report renders for an engineer.
- **Deliverable / output:** Evidence-bundle audit report (per-element check + hash verification + immutability check + limits note).
- **Acceptance criteria / exit check:**
  - [ ] All nine §11.2 bundle elements are present or listed as missing.
  - [ ] All artifact hashes verify against the manifest.
  - [ ] Manifest immutability is verified (no post-hoc edits).
  - [ ] The hashing limit (no correctness proof, no signed chain of custody) is recorded in the bundle.
  - [ ] JUnit XML imports into CI and the HTML report renders.
- **Owner role:** Test engineering + platform engineering
- **Dependencies:** P10.13.
- **Verification method:** Recompute two artifact hashes by hand; check the manifest's immutability (modification timestamps / version control state).
- **Risks / failure modes:** Missing bundle elements unnoticed; hash mismatch ignored; hashing presented as proof of correctness. Mitigation: per-element audit + hash verification + limits note.

## P10.15 — Full reference run: CNC §14.3 scenarios + §14.4 mutations on the RC

- **Objective:** Execute the full CNC reference run on the RC — the ten §14.3 scenarios plus the seven §14.4 mutations — and record the results as the RC's reference evidence.
- **Trace:** system_design §14.3 (ten scenarios); §14.4 (mutation tests); §14.2 (protocol — illustrative); context 12
- **Inputs / prerequisites:** P10.01; P7.06, P7.10–P7.19, P7.27 (the CNC reference program, contracts, and scenario suite — Phase 7 outputs); P9.07 mutation run.
- **Steps:**
  1. Execute the ten §14.3 scenarios (complete cycle; machine not ready; door not confirmed open; missing acknowledgement; duplicate request; stale completion; gripper confirmation absent; robot fault; delayed response; explicit reset after failure) on the RC against the pinned backend.
  2. Execute the seven §14.4 mutations (P9.07) on the RC and record detection per mutant.
  3. Record the §14.2 state-model caveat with the results: the three CNC state models (§5.2, §9.1, §14.2) are mutually inconsistent and illustrative (context 12, OQ-21); the run used the model named in the run record — do not present the run as validating a canonical CNC protocol.
  4. Record the door-signal caveat (context 12, OQ-29): whether "door open" is an admission condition, a precondition, or both is unexplained; the "door not confirmed open" result is recorded as the scenario's defined outcome, not as a verified interlock.
  5. Produce the reference-run report with §8.5 result + scope per scenario/mutant and the evidence-bundle reference.
- **Deliverable / output:** `reference-run-rc.md` — per-scenario and per-mutant results + state-model and door-signal caveats + bundle reference.
- **Acceptance criteria / exit check:**
  - [ ] All ten §14.3 scenarios executed on the RC with §8.5 result + scope each.
  - [ ] All seven §14.4 mutations executed with detection recorded per mutant.
  - [ ] The run record names the state model used and states the three-model inconsistency (OQ-21).
  - [ ] The door-signal caveat (OQ-29) is stated; no interlock claim is made.
  - [ ] The report references the evidence bundle.
- **Owner role:** Test engineering
- **Dependencies:** P10.01; P7.06, P7.10–P7.19, P7.27; P9.07
- **Verification method:** Re-run two scenarios and one mutant; check the caveats appear in the report.
- **Risks / failure modes:** The run presented as validating a canonical CNC protocol; the door case presented as a verified interlock. Mitigation: caveats as fixed report text.

## P10.16 — Static analysis and dependency audit (pinned versions, licences per dependency)

- **Objective:** Run static analysis over the RC codebase and audit every third-party dependency (pinned version + license + known-vulnerability check), so the RC ships with a known dependency surface.
- **Trace:** system_design §16 Gate 5 (static analysis, dependency and licensing audits); §12.2 (dependency security: pin and audit third-party tooling); context 14
- **Inputs / prerequisites:** P8.33 (the RC codebase — Phases 0–9 implementation); the dependency manifests (Cargo.lock / equivalents).
- **Steps:**
  1. Run the static-analysis tooling for the RC languages (Rust: clippy; Python: the project's linter — name the actual tools and versions used) and record findings by severity with the file + line each patches.
  2. Inventory every third-party dependency: name, pinned version, license, source. Any unpinned dependency is a finding.
  3. Check each dependency for known vulnerabilities against the advisory database available at the time (record which database and its date); record findings with severity.
  4. Record the audit date and the tool/database versions — the audit is valid as of that date only.
  5. File Critical/High findings as RC blockers (P10.29) unless fixed or deferred with reason + owner.
- **Deliverable / output:** Static-analysis report + dependency inventory (name, version, license, vulnerability status) + findings list.
- **Acceptance criteria / exit check:**
  - [ ] Static analysis ran with tools + versions recorded; findings listed by severity with file + line.
  - [ ] Every third-party dependency is inventoried with pinned version and license.
  - [ ] Known-vulnerability check ran against a named database as of a recorded date.
  - [ ] Unpinned dependencies are findings, not silently accepted.
  - [ ] Critical/High findings are RC blockers or deferred with reason + owner.
- **Owner role:** Platform engineering + security
- **Dependencies:** P8.33 (RC codebase). (Docs-only note: this subtask is a procedure + checklist for the implementing agent/human build; the ledger itself runs no code.)
- **Verification method:** Re-run the inventory from the manifests and compare counts; check one vulnerability finding against the database.
- **Risks / failure modes:** Audit without a date (stale the next day); unpinned dependencies; findings without severity. Mitigation: dated audit + inventory completeness + blocker rule.

## P10.17 — Licence audit and the licence-decision gate (OQ-04: UNDECIDED)

- **Objective:** Audit the RC's licensing position and enforce the licence-decision gate: no repository may be published as open-source, and no licence may be claimed, until a licence decision is recorded — the Gate 5 licensing audit presupposes a licence to audit, and that circularity is recorded, not hidden.
- **Trace:** system_design §16 Gate 5 (licensing audits); main.md §10 (open-source core plus paid integrations — asserted, not decided); context 14 (OQ-04 licence UNDECIDED); context 01
- **Inputs / prerequisites:** P10.16 dependency inventory (licenses per dependency); P0.20 (the licence record — the UNDECIDED ruling in `17_licence.md`; if a licence decision is later recorded, that record).
- **Steps:**
  1. Record the licence status: UNDECIDED (context 14, OQ-04) unless a licence decision with decision-maker and date exists — check for one; if it exists, cite it.
  2. Audit every dependency license in the P10.16 inventory for compatibility with the (undecided or decided) project license; record incompatibilities as findings.
  3. Enforce the gate: if the licence is undecided, the RC must NOT be published as open-source and no licence may be claimed in any RC document, README, or package metadata. Record the gate as a release condition in P10.29.
  4. Record the circularity: the Gate 5 licensing audit presupposes a licence to audit; until a licence is decided, the audit can only report dependency licenses and incompatibilities, not project-license compliance.
  5. Name the licence-decision owner, venue, and target date (or record that none is set).
- **Deliverable / output:** `licence-audit.md` — licence status, dependency-license compatibility findings, gate enforcement, circularity note, decision owner/venue/date.
- **Acceptance criteria / exit check:**
  - [ ] The licence status is recorded as UNDECIDED or decided with decision-maker + date cited.
  - [ ] Every dependency license is checked for compatibility; incompatibilities are findings.
  - [ ] If undecided: no RC document, README, or package metadata claims a licence or open-source status.
  - [ ] The audit-presupposes-a-licence circularity is recorded.
  - [ ] The licence-decision owner, venue, and target date are named (or recorded as unset).
- **Owner role:** Product + legal
- **Dependencies:** P10.16.
- **Verification method:** Grep RC documents and package metadata for licence claims; check the decision record (or its absence).
- **Risks / failure modes:** RC published as open-source with no licence decision; dependency-license incompatibility unnoticed. Mitigation: gate enforcement + compatibility audit.

## P10.18 — Security-controls audit (§12.2 table; local-first; no default production path)

- **Objective:** Audit the RC against every §12.2 mandatory security control and the §12.1 local-first deployment model, with evidence per control — including the negative checks (no default production path, no secrets in fixtures).
- **Trace:** system_design §12.1 (deployment model); §12.2 (mandatory security controls); context 11
- **Inputs / prerequisites:** P8.33 (the RC deployment/configuration — the RC assembled by P8.33, not a Phase 5–6 output as such); P10.16 dependency audit.
- **Steps:**
  1. Check each §12.2 control: local execution without external cloud dependency; network access disabled unless explicitly required by a configured adapter; production connectivity prohibited by default; test environment explicitly identified and isolated; OS-level access controls initially; project/evidence hashing (P10.13 algorithm); no credentials in test fixtures or project repositories; pinned + audited third-party tooling; audit records (user, action, environment, execution result); restricted-permission execution of imported/external tools; remote reporting optional and separately configured.
  2. Verify the §12.1 model: no default network path from the ordinary CI runner to production machinery; the initial system does not need to connect to a live robot or PLC at all.
  3. Run the negative checks: scan test fixtures and repositories for credentials/secrets; scan configuration for default production endpoints; record the scan tools and results.
  4. Record each control as MET (with evidence location), NOT MET (with the gap), or NOT APPLICABLE (with the reason — and "not applicable" requires justification, not assertion).
  5. File NOT MET controls as RC conditions in P10.29.
- **Deliverable / output:** `security-controls-audit.md` — per-control verdict + evidence + negative-scan results.
- **Acceptance criteria / exit check:**
  - [ ] All eleven §12.2 controls are checked with a verdict and evidence location each.
  - [ ] The §12.1 no-default-production-path rule is verified, not assumed.
  - [ ] Credential/secret scans ran over fixtures and repositories with tools + results recorded.
  - [ ] No control is marked NOT APPLICABLE without a written justification.
  - [ ] NOT MET controls are handed to P10.29 as release conditions.
- **Owner role:** Security + platform engineering
- **Dependencies:** P8.33 (the RC deployment/configuration); P10.16.
- **Verification method:** Re-run the secret scan and compare; inspect one control's evidence at its named location.
- **Risks / failure modes:** Controls checked by assertion instead of evidence; a default production path hidden in a fixture. Mitigation: evidence-per-control + negative scans.

## P10.19 — IEC 62443-4-1:2018 secure-development-lifecycle alignment check (process, not certification)

- **Objective:** Check the RC's development process against the IEC 62443-4-1:2018 secure development lifecycle (SDL) practices as an alignment check — and record that alignment is not certification and not proof that a build is secure.
- **Trace:** system_design §12 (IEC 62443-4-1 defines SDL requirements); §19 (IEC 62443-4-1:2018); context 03 (IEC 62443-4-1:2018 Ed. 1, published 2018-01-15); context 11
- **Inputs / prerequisites:** RESEARCH.md R-P10-02 (IEC 62443-4-1:2018 verified via the IEC webstore catalogue, 28 Nov 2026; the "2026 edition" secondary claim contradicted by the catalogue); P8.33 (the RC development-process records).
- **Steps:**
  1. Record the standard's status from the primary source: IEC 62443-4-1:2018, Edition 1.0, published 2018-01-15, stability date 2027 (IEC webstore catalogue, https://webstore.iec.ch/en/publication/33615, checked 28 Nov 2026). Edition 2.0 is in preparation (forecast publication 21 Apr 2028 per a secondary source — UNVERIFIED, RESEARCH.md R-P10-02).
  2. Map the RC's process against the SDL practices the standard names (security requirements definition, secure design, secure implementation including coding guidelines, verification and validation, defect management, patch management, product end-of-life — per the IEC catalogue summary): for each, record what the RC process does, with the record location.
  3. Record the standard's scope limit: the requirements apply only to the developer and maintainer of the product, not to the integrator or user (IEC catalogue).
  4. State in writing: this is a process-alignment check, not a certification, not a conformance claim, and not proof that a Workcell CI build is secure (context 03/11).
  5. Record the "2026 edition" conflict: a secondary vendor source claims IEC 62443-4-1:2026 was published 5 May 2026; the IEC catalogue still lists 2018 Ed. 1.0 as the current edition — the catalogue governs; do not act on the 2026 claim (RESEARCH.md R-P10-02).
- **Deliverable / output:** `iec-62443-4-1-alignment-check.md` — standard status, per-practice mapping, scope limit, non-certification statement, 2026-claim conflict note.
- **Acceptance criteria / exit check:**
  - [ ] The standard's status (2018, Ed. 1.0, 2018-01-15, stability 2027) is recorded from the IEC catalogue.
  - [ ] Every SDL practice has a mapping to the RC process with a record location (or is recorded as absent).
  - [ ] The developer/maintainer-only scope limit is stated.
  - [ ] The non-certification / not-proof-of-security statement is present.
  - [ ] The "2026 edition" conflict is recorded with the catalogue governing.
- **Owner role:** Security
- **Dependencies:** P8.33 (RC process records); RESEARCH.md R-P10-02
- **Verification method:** Re-open the IEC catalogue URL and confirm the edition/date; check two practice mappings against their records.
- **Risks / failure modes:** The 2026-edition claim acted on; alignment presented as certification. Mitigation: primary-source status + non-certification statement.

## P10.20 — NIST SP 800-82 Rev. 3 baseline + Rev. 4 draft re-check (OQ-10)

- **Objective:** Confirm the RC's OT-security baseline against NIST SP 800-82 Rev. 3 (final) and re-check the Rev. 4 draft status after its comment period closed (30 Nov 2026), so no Rev. 4 requirement is treated as settled.
- **Trace:** system_design §12 (Rev. 3 final; Rev. 4 initial public draft 21 Sep 2026, comments due 30 Nov 2026 — treat as draft); context 03 (OQ-10); context 11
- **Inputs / prerequisites:** RESEARCH.md R-P10-01 (Rev. 4 still Initial Public Draft on CSRC, 28 Nov 2026); the §12.1/§12.2 deployment and controls (P10.18).
- **Steps:**
  1. Record the Rev. 3 baseline: NIST SP 800-82 Rev. 3, final, Sep 2023, DOI 10.6028/NIST.SP.800-82r3 — the current final reference for the RC.
  2. Re-check the Rev. 4 status at the CSRC publication page (https://csrc.nist.gov/pubs/sp/800/82/r4/ipd) on the day this subtask runs: record whether it is still an initial public draft, a further draft, or final. The comment period closed 30 Nov 2026; a status change after that date is possible and must be checked, not assumed.
  3. If Rev. 4 is still a draft: record it as DRAFT, list any Rev. 4 changes the RC should track (without adopting them as requirements), and set the next re-check date.
  4. If Rev. 4 has become final: record the final publication date, list the changes vs Rev. 3 that affect the RC, and file the adoption assessment as follow-up work (do not silently re-baseline the RC).
  5. State in writing: no Rev. 4 requirement is cited as settled while it is a draft (context 03/11).
- **Deliverable / output:** `nist-800-82-recheck.md` — Rev. 3 baseline, Rev. 4 status on the check date, tracked changes, next re-check date.
- **Acceptance criteria / exit check:**
  - [ ] Rev. 3 is recorded as the final baseline with its DOI.
  - [ ] Rev. 4's status is re-checked at the CSRC page on the run date and recorded (draft / further draft / final).
  - [ ] If draft: tracked changes are listed without being adopted as requirements; a next re-check date is set.
  - [ ] If final: the final date and the Rev. 3→Rev. 4 changes affecting the RC are listed, with adoption as follow-up work.
  - [ ] The no-settled-Rev.4-requirements statement is present while it is a draft.
- **Owner role:** Security
- **Dependencies:** RESEARCH.md R-P10-01; P10.18.
- **Verification method:** Re-open the CSRC Rev. 4 page and compare the status with the record.
- **Risks / failure modes:** Rev. 4 cited as final while it is a draft; a post-30-Nov status change missed. Mitigation: dated re-check at the primary source + next re-check date.

## P10.21 — Safety-boundary statement for the RC (§12.3; no ISO/IEC claims; HIL excluded)

- **Objective:** Write the RC's safety-boundary statement, restating §12.3 in full and naming what the RC is not — so the release candidate cannot be mistaken for safety verification.
- **Trace:** system_design §12.3 (the first release is not: a safety PLC verifier; an emergency-stop verifier; a protective-stop verification tool; a safety-system certification instrument; a replacement for machinery risk assessment; a means of changing safety-related logic automatically); §1 (passing tests does not establish compliance with ISO 10218, IEC 61508, IEC 62061, ISO 13849); §10.2 category C (HIL is a later, separately qualified integration); context 11; main.md §10
- **Inputs / prerequisites:** P10.15 reference run; P10.18 security audit.
- **Steps:**
  1. Reproduce the six §12.3 "is not" items verbatim in the statement.
  2. State the §1 rule: passing Workcell CI tests does not establish compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849. Note that no edition/date for IEC 61508, IEC 62061, or ISO 13849 was verified in the 28 Nov 2026 standards pass (context 03) — do not add edition claims.
  3. State the ISO 10218-2:2025 boundary from the verified source: 2nd edition, published 5 Feb 2025, scope includes design, integration, commissioning, operation, maintenance, decommissioning, and disposal of robot applications/cells (https://www.iso.org/standard/73934.html); Workcell CI results must not be represented as satisfying those requirements. (Note the foundation's §12.3 paraphrase omits "disposal" — context 11; the ISO abstract governs.)
  4. State the HIL exclusion: HIL testing is not part of v0.1's evidence claim; it requires a separate deployment qualification, physical safety assessment, human authorisation, and isolation procedure (OQ-27, context 11/14 — no such procedure exists in the foundations; do not invent one).
  5. Attach the statement to the RC (release notes, README, and evidence-package README) and record the attachment locations.
- **Deliverable / output:** `safety-boundary-statement.md` + attachment record (locations in the RC).
- **Acceptance criteria / exit check:**
  - [ ] All six §12.3 "is not" items appear verbatim.
  - [ ] The §1 no-compliance rule names all four standards without added edition claims.
  - [ ] The ISO 10218-2:2025 boundary (2nd ed., 5 Feb 2025, full scope incl. disposal) is stated.
  - [ ] The HIL exclusion is stated with the OQ-27 no-procedure note.
  - [ ] The statement is attached to the release notes, README, and evidence-package README (locations recorded).
- **Owner role:** Security + phase lead
- **Dependencies:** P10.15, P10.18.
- **Verification method:** Check the statement appears at all three attachment locations; verify the ISO 10218-2 facts against the ISO page.
- **Risks / failure modes:** A safety claim implied by omission (statement missing from the release notes); HIL implied as included. Mitigation: verbatim items + three-location attachment.

## P10.22 — Known-limitations document (§20 "not yet established" + confidence distinction)

- **Objective:** Write the RC's known-limitations document from §20's "not yet established" list and main.md's confidence distinction, so the RC is released with its limits visible.
- **Trace:** system_design §20 (what is not yet established); main.md §12 (confidence: high that the research problem is legitimate; moderate that commercial differentiation is verified); context 14
- **Inputs / prerequisites:** P10.03 (§15.4 assessment); P10.10 (go/no-go verdict); P10.11 (scope check).
- **Steps:**
  1. List §20's five unestablished items verbatim in substance: that integrators need another testing product; that cross-vendor orchestration is an important unmet need; that Workcell CI can provide enough additional value over Siemens, CODESYS, or TwinCAT tooling; that a change-aware selection approach can retain fault detection across real mixed-language projects; that customers will pay for an independent evidence layer.
  2. State main.md's confidence distinction: high confidence the technical problem and methods are worth investigating; moderate confidence in commercial differentiation (product-market fit not verified).
  3. State the differentiation limit (§20): the potential differentiation is the combination (source/config-aware change analysis; explicit robot–PLC contracts; conservative mapping; execution through existing qualified environments; reproducible traceable evidence) — an engineering hypothesis worth investigating, not an established market gap or proven novelty.
  4. Add the RC-specific limits: the supported subset and backend it was verified on; the corpus it was measured on; the open questions that remain (OQ-01–OQ-35 carry-forward from context 14, with the ones this phase touches marked).
  5. Attach the document to the RC (release notes + evidence package) and record the locations.
- **Deliverable / output:** `known-limitations.md` + attachment record.
- **Acceptance criteria / exit check:**
  - [ ] All five §20 unestablished items appear.
  - [ ] The high/moderate confidence distinction is stated.
  - [ ] The differentiation-as-hypothesis limit is stated.
  - [ ] RC-specific limits (subset, backend, corpus, open questions) are listed.
  - [ ] The document is attached to the release notes and evidence package (locations recorded).
- **Owner role:** Phase lead + research
- **Dependencies:** P10.03, P10.10, P10.11.
- **Verification method:** Check the five items against §20; confirm attachment locations.
- **Risks / failure modes:** Limits document omitted from the release (RC looks more proven than it is); differentiation presented as established. Mitigation: verbatim items + attachment rule.

## P10.23 — Execute the external engineering review (independent reviewer, findings log)

- **Objective:** Execute the external engineering review with the P10.09 team (or a named independent reviewer), covering the RC evidence end-to-end, and log every finding with severity and disposition.
- **Trace:** system_design §16 Gate 5 (external engineering review); §15 (independent evaluation); context 14
- **Inputs / prerequisites:** P10.09 (team + scope); P10.01–P10.22 outputs; the RC evidence package (P10.28 draft).
- **Steps:**
  1. Confirm the reviewing team and scope from P10.09; if no team was secured, record the review as NOT HELD with the consequence for the Gate 5 verdict (P10.29) — do not substitute an internal review and call it external.
  2. Give the reviewers: the evidence package, the benchmark report (P9.29), the §15.4 assessment (P10.03), the prototype verification (P10.04), the go/no-go verdict (P10.10), the scope check (P10.11), the audits (P10.16–P10.20), and the known limitations (P10.22).
  3. The reviewers record findings by severity (Critical / High / Medium / Low) with the exact file/subtask each patches, following the FlexCore iteration pattern.
  4. Every Critical/High finding is fixed, or deferred with a recorded reason, owner, and target — a deferred Critical finding blocks the RC (P10.29).
  5. Record the review iteration (findings + applied-vs-deferred log + reviewer names + dates).
- **Deliverable / output:** External-review record (reviewers, scope, findings by severity, applied-vs-deferred log).
- **Acceptance criteria / exit check:**
  - [ ] The reviewing team and scope match P10.09 (or the review is recorded as NOT HELD with its consequence).
  - [ ] Reviewers received the full evidence list (step 2 items).
  - [ ] Findings are recorded by severity with exact patch targets.
  - [ ] Every Critical/High finding is fixed or deferred with reason + owner + target.
  - [ ] The review iteration record exists (findings + applied-vs-deferred log).
- **Owner role:** Independent reviewer / external engineering team
- **Dependencies:** P10.09; P10.01–P10.22; P10.28.
- **Sequencing (v3, H-01 it-02):** the P10.28 draft package precedes this review although P10.28 is numbered after P10.23; work in dependency order, not ID order.
- **Verification method:** Check the reviewers' independence basis; confirm every Critical/High finding has a fix or deferral record.
- **Risks / failure modes:** Internal review labelled external; Critical findings deferred without a target; review scope narrower than the RC. Mitigation: team/scope match rule + severity + blocker rule.

## P10.24 — Threat-model record (OQ-28: proposed directory, no content — do not invent)

- **Objective:** Record the threat-model position honestly: system_design §13.1 proposes a `docs/threat-model/` directory, but no threat-model content exists in the foundations — so this subtask records the gap and the minimum content a future threat model must contain, without inventing the threat model itself.
- **Trace:** system_design §13.1 (repository structure proposes `docs/threat-model/`); context 11 (OQ-28); context 14
- **Inputs / prerequisites:** P10.18 security-controls audit; P10.19/P10.20 standards checks.
- **Steps:**
  1. Verify the gap: confirm no threat-model content exists in the foundations (grep `docs/` for threat-model content; record the result).
  2. Record OQ-28 as open with its current status and owner to be named.
  3. List the minimum content a future threat model must contain, derived only from existing sources: the §12.2 control set, the §12.1 deployment model and zone/flow implications, the FlexCore-template threat-table pattern adapted to Workcell CI (forged/replayed commands are FlexCore-specific — do NOT copy FlexCore threats; derive Workcell CI threats only from §12 and the audit findings).
  4. State explicitly that this subtask does NOT produce a threat model — it produces the gap record and the content checklist for the future work.
  5. File the gap as an RC condition in P10.29 (threat model absent) unless a threat model is produced by separate, owned work before the RC.
- **Deliverable / output:** `threat-model-gap-record.md` — gap verification, OQ-28 status, future content checklist, RC condition.
- **Acceptance criteria / exit check:**
  - [ ] The gap is verified (no threat-model content in the foundations) with the check recorded.
  - [ ] OQ-28 is recorded as open with an owner to be named.
  - [ ] The future content checklist is derived only from §12 and audit findings (no FlexCore threats copied).
  - [ ] The record states it is not a threat model.
  - [ ] The gap is filed as an RC condition in P10.29 unless separately closed.
- **Owner role:** Security
- **Dependencies:** P10.18.
- **Verification method:** Re-run the grep for threat-model content; check the checklist items trace to §12 or audit findings.
- **Risks / failure modes:** A threat model invented from generic templates and presented as the project's; FlexCore threats copied across. Mitigation: gap-record rule + trace-to-§12 rule.

## P10.25 — Release-candidate build and verification run (procedure + checklist for the human build)

- **Objective:** Define the RC build-and-verification procedure and checklist that the implementing agent/human build follows — the ledger is docs-only and runs no code, so this subtask is the build's specification and its evidence checklist, not the build itself.
- **Trace:** system_design §16 Gate 5 (honest, reproducible 0.1 release candidate); §13.1 (repository structure); §13.2 (storage); RESEARCH.md R-P10-04 (release process)
- **Inputs / prerequisites:** P10.11–P10.14 (scope, versioning, reproducibility, bundle audit); P8.33 (the RC codebase).
- **Steps:**
  1. Write the build procedure: clean checkout of the frozen commit, pinned environment (P10.13), build commands per component (Rust workspace, Python tooling, CLI), and the expected outputs with their locations.
  2. Write the verification run checklist: the P10.01 workflow re-run, the P10.15 reference run, the P10.16 static analysis, and the P10.14 bundle audit — each with its evidence artefact and the person/role who signs it off.
  3. State the build status vocabulary: UNRUN / PASS / FAIL / INCONCLUSIVE, recorded per step — a step that was not run is UNRUN, never assumed passed.
  4. State the failure rule: any FAIL or INCONCLUSIVE step blocks the RC; the build is fixed and re-run from the failed step, with the failure and fix recorded (P10.26 rollback/withdrawal procedure).
  5. Record that the build itself is a human/implementing-agent action outside this ledger; this subtask's deliverable is the procedure + checklist + the completed checklist once the build runs.
- **Deliverable / output:** `rc-build-procedure.md` + `rc-build-checklist.md` (procedure, per-step evidence, status vocabulary, failure rule) and, once run, the completed checklist.
- **Acceptance criteria / exit check:**
  - [ ] The build procedure names the frozen commit, pinned environment, build commands, and expected outputs.
  - [ ] The verification checklist covers the P10.01 workflow, P10.15 reference run, P10.16 analysis, and P10.14 bundle audit, each with evidence artefact + sign-off role.
  - [ ] The status vocabulary (UNRUN / PASS / FAIL / INCONCLUSIVE) is defined; UNRUN is never treated as passed.
  - [ ] The failure rule (FAIL/INCONCLUSIVE blocks the RC; fix + re-run from the failed step) is stated.
  - [ ] The ledger-only status of this subtask is recorded (procedure + checklist, build by human/implementing agent).
- **Owner role:** Platform engineering + phase lead
- **Dependencies:** P10.11–P10.14.
- **Verification method:** A second engineer follows the procedure from the written text alone on a clean checkout and reports any step that cannot be followed.
- **Risks / failure modes:** Build procedure that only the author can follow; UNRUN steps counted as passed; failures patched silently. Mitigation: follow-alone test + status vocabulary + failure rule.

## P10.26 — Rollback and withdrawal procedure for a defective RC

- **Objective:** Define what happens when the RC is found defective after assembly: fix list, rebuild as rc.N+1, re-verification scope, and withdrawal — so a defective RC is never silently patched or left in circulation.
- **Trace:** system_design §16 Gate 5; §18 ADR-008 (tests and evidence immutable and versioned); RESEARCH.md R-P10-04 (release process: reconciliation, backports)
- **Inputs / prerequisites:** P10.12 (rebuild rule); P10.25 (build procedure); P10.23 (review findings).
- **Steps:**
  1. Define the defect classes: build defect (fails P10.25), evidence defect (bundle/manifest mismatch, P10.14), scope defect (P10.11 breach), security defect (P10.18/P10.19 finding), review defect (P10.23 Critical/High).
  2. For each class, define: who declares the defect, the fix list format, the rebuild version (rc.N+1 per P10.12), and the re-verification scope (full re-run vs affected-part re-run, with the justification recorded).
  3. Define withdrawal: if a released RC (rc.N) is found defective after distribution, record the withdrawal notice (what is withdrawn, why, what replaces it), notify the recipients named in P10.33, and record the notice location.
  4. State the immutability rule (ADR-008): a released RC artefact is never edited in place; fixes go into rc.N+1 with a changelog entry.
  5. Record the procedure version and the owner who declares defects.
- **Deliverable / output:** `rc-rollback-withdrawal-procedure.md` — defect classes, fix/rebuild/re-verify rules, withdrawal notice format, immutability rule.
- **Acceptance criteria / exit check:**
  - [ ] All five defect classes are defined with declarer, fix-list format, rebuild version, and re-verification scope.
  - [ ] Withdrawal is defined (notice content, recipients, location).
  - [ ] The immutability rule (never edit a released RC in place; rc.N+1 + changelog) is stated.
  - [ ] The procedure version and defect-declaring owner are recorded.
  - [ ] No step in the procedure permits silent patching.
- **Owner role:** Phase lead + platform engineering
- **Dependencies:** P10.12, P10.25, P10.23.
- **Verification method:** Walk one hypothetical defect of each class through the procedure; confirm each reaches a rebuild or withdrawal outcome.
- **Risks / failure modes:** Silent patching of a released RC; withdrawal with no notice. Mitigation: immutability rule + withdrawal notice format.

## P10.27 — Documentation-completeness check (user docs, support matrix gap OQ-06)

- **Objective:** Check the RC's documentation is complete for a user to install, run, and interpret results — and record the known documentation gaps (notably the §1 support matrix the foundations promise but never deliver, OQ-06) rather than papering over them.
- **Trace:** system_design §1 (support matrix promised); §13.1 (repository structure); context 02 (OQ-06); context 14
- **Inputs / prerequisites:** P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32 (the RC documentation set — the Phases 0–9 handover packs); context 02 OQ-06 note.
- **Steps:**
  1. Inventory the RC documentation: installation, quickstart (one change → evidence), CLI reference, test-specification schema, contract schema, evidence-bundle guide, troubleshooting, known limitations (P10.22), safety boundary (P10.21).
  2. Check each document exists, matches the RC version (P10.12), and contains no instruction that contradicts the RC's actual behaviour (spot-check two procedures by following them).
  3. Record the support-matrix gap (OQ-06): §1 promises a support matrix ("qualified"/"supported" operationalisation) it never delivers — record it as a documentation gap with its consequence (users cannot tell from the docs which language/runtime/construct combinations are supported; the Phase 3 support profile is the interim source, and must be cited as such).
  4. Record any other documentation gap found (missing schema, missing procedure) with its owner and target.
  5. Mark the documentation verdict: COMPLETE (all documents present and checked), PARTIAL (gaps listed), and hand gaps to P10.29 as conditions.
- **Deliverable / output:** `documentation-completeness-check.md` — inventory, spot-check results, gap list (incl. OQ-06), verdict.
- **Acceptance criteria / exit check:**
  - [ ] All nine documentation items are inventoried with existence + version-match checks.
  - [ ] Two procedures are spot-checked by following them.
  - [ ] The OQ-06 support-matrix gap is recorded with its consequence and interim source.
  - [ ] Every other gap has an owner and target.
  - [ ] The verdict is COMPLETE or PARTIAL with gaps handed to P10.29.
- **Owner role:** Technical writing + phase lead
- **Dependencies:** P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32 (the RC documentation set — the Phases 0–9 handover packs); P10.21, P10.22.
- **Verification method:** Follow one documented procedure end-to-end; check the inventory against the RC file tree.
- **Risks / failure modes:** Docs that describe a different version; the support-matrix gap hidden. Mitigation: version-match check + explicit gap record.

## P10.28 — Assemble the v0.1.0-rc evidence package (draft, pre-review)

- **Objective:** Assemble the draft RC evidence package — the pre-review evidence set, in one versioned location, with an inventory — for the external reviewers (P10.23). The final package is P10.33, assembled only after the review.
- **Trace:** system_design §11.1–§11.2 (manifest + bundle); §16 Gate 5; §20 (reproducible evidence package)
- **Inputs / prerequisites:** P10.01–P10.22 outputs.
- **Steps:**
  1. Assemble the draft package contents (eleven pre-review groups): RC version record (P10.12), pinned environment + manifest schema (P10.13), evidence bundle (P10.14), reference run (P10.15), audits (P10.16–P10.20), safety boundary (P10.21), known limitations (P10.22), go/no-go verdict (P10.10), scope check (P10.11), §15.4 assessment (P10.03), prototype verification (P10.04). The external review (P10.23), threat-model gap record (P10.24), build checklist (P10.25), rollback procedure (P10.26), and documentation check (P10.27) are NOT draft components; they are added in P10.33.
  2. Write the package inventory: every item, its location, its version, and its status (complete / partial / missing with reason).
  3. Hash the package contents (P10.13 algorithm) and record the hashes in the package manifest.
  4. Verify the package independently: a second engineer checks the inventory against the package contents and confirms nothing is missing without a recorded reason.
  5. Hand the draft package to the external reviewers (P10.23) and record the handover; mark the package DRAFT — a draft package is not the RC evidence package, and no release claim is made from it.
- **Deliverable / output:** Draft RC evidence package (versioned location) + `package-inventory.md` (item, location, version, status) + package manifest with hashes.
- **Acceptance criteria / exit check:**
  - [ ] All eleven pre-review input groups (step 1) are present in the draft package or listed as missing with reason.
  - [ ] The inventory lists every item with location, version, and status.
  - [ ] Package contents are hashed and the hashes recorded in the manifest.
  - [ ] A second engineer verified the inventory against the contents.
  - [ ] The draft package was handed to the reviewers (P10.23) and is marked DRAFT; no release is claimed from it.
- **Owner role:** Phase lead
- **Dependencies:** P10.01–P10.22.
- **Sequencing (v3, H-01 it-02):** the draft package precedes the external review (P10.23) although P10.28 is numbered after P10.23; the final package is P10.33; work in dependency order, not ID order.
- **Verification method:** Independent inventory check by a second engineer; spot-verify two hashes.
- **Risks / failure modes:** Package assembled with missing items and no record; hashes not recorded; the draft mistaken for the final package. Mitigation: inventory + independent check + hashing + DRAFT marking.

## P10.29 — Release decision record (RC accepted / not accepted, with conditions)

- **Objective:** Record the release decision for the v0.1.0-rc: accepted, accepted with conditions, or not accepted — with every condition traced to its evidence and owner, and the decision-maker and date recorded.
- **Trace:** system_design §16 Gate 5; main.md §12 (go/no-go); context 14
- **Inputs / prerequisites:** P10.03, P10.04, P10.10, P10.11, P10.16–P10.18, P10.23, P10.27, P10.33.
- **Steps:**
  1. Collect the conditions: go/no-go verdict (P10.10), scope verdict (P10.11), §15.4 aims (P10.03), prototype verdict (P10.04), audit findings (P10.16–P10.18), licence gate (P10.17), review findings (P10.23), documentation gaps (P10.27).
  2. Render the decision: ACCEPTED (no blocking conditions), ACCEPTED WITH CONDITIONS (conditions listed with owner + target date each), or NOT ACCEPTED (blocking conditions listed).
  3. Define "blocking": any Critical/High review finding unresolved (P10.23), any NOT MET go/no-go item without a close plan (P10.10), a STOP verdict (P10.10), a scope breach (P10.11), or an undecided licence with a publication plan (P10.17).
  4. Record the decision-maker (owner role + name where assigned), the date, and the venue.
  5. State the consequence: an ACCEPTED WITH CONDITIONS RC carries its conditions in the handover (P10.32) and the release notes; a NOT ACCEPTED RC is not distributed as a release candidate.
- **Deliverable / output:** `release-decision-record.md` — conditions table, decision, blocking rules applied, decision-maker + date + venue.
- **Acceptance criteria / exit check:**
  - [ ] All eight condition sources are collected with their verdicts.
  - [ ] The decision is ACCEPTED / ACCEPTED WITH CONDITIONS / NOT ACCEPTED.
  - [ ] Every condition has an owner + target date (or is recorded as blocking).
  - [ ] The blocking rules are applied as written (STOP, unresolved Critical/High, scope breach, licence gate).
  - [ ] The decision-maker, date, and venue are recorded, and the consequence for distribution is stated.
- **Owner role:** Phase lead + product (decision-maker)
- **Dependencies:** P10.03, P10.04, P10.10, P10.11, P10.16–P10.18, P10.23, P10.27, P10.33.
- **Sequencing (v3, H-01 it-02):** the release decision needs the final package (P10.33) although P10.33 is numbered after P10.29; work in dependency order, not ID order.
- **Verification method:** Check each condition against its source subtask's verdict; confirm the blocking rules were applied.
- **Risks / failure modes:** Decision rendered without collecting all conditions; a STOP verdict overridden by enthusiasm. Mitigation: condition-collection rule + blocking rules.

## P10.30 — Post-RC open-items register (0.2–1.0 NOT designed; no claims)

- **Objective:** Register everything the RC leaves open — including the explicit statement that the 0.2–1.0 roadmap is not designed — so nothing post-RC is implied to be planned, scheduled, or promised.
- **Trace:** main.md §9 (roadmap 0.2 robot-cell integration, 0.3 multiple backends, 0.4 advanced test intelligence, 1.0 industrial workflow); context 14 (OQ-03 roadmap gap); context 01
- **Inputs / prerequisites:** P10.29; the OQ-01–OQ-35 register (context 14).
- **Steps:**
  1. State the roadmap position: main.md §9 lists 0.2–1.0 but the design never mentions them in §16, and no 0.2–1.0 design exists (OQ-03). Record each roadmap item as NOT DESIGNED with no date.
  2. Carry forward the OQ register: for OQ-01–OQ-35, record the status after Phase 10 (open / closed with evidence / carried forward) — any OQ closed here must cite its evidence.
  3. Register the post-RC work items: the items deferred from P10.23/P10.27/P10.29, the licence decision (OQ-04), the threat model (OQ-28), the support matrix (OQ-06), the canonical CNC state machine (OQ-21), the representative project (OQ-30), and the first toolchain target (OQ-23) — each with an owner to be named.
  4. State the non-promise rule: no post-RC item in this register carries a delivery date or a version commitment unless a decision-maker has recorded one.
  5. Hand the register to the coordinator (P10.32) as the input to the next planning cycle.
- **Deliverable / output:** `post-rc-open-items.md` — roadmap NOT DESIGNED statement + OQ status table + post-RC work items + non-promise rule.
- **Acceptance criteria / exit check:**
  - [ ] Each 0.2–1.0 roadmap item is recorded as NOT DESIGNED with no date.
  - [ ] OQ-01–OQ-35 each have a post-Phase-10 status; any closed OQ cites evidence.
  - [ ] Every deferred/condition item is registered with an owner to be named.
  - [ ] The non-promise rule is stated.
  - [ ] The register is handed to the coordinator via P10.32.
- **Owner role:** Phase lead
- **Dependencies:** P10.29; context 14 OQ register.
- **Verification method:** Check each OQ status against its evidence (or its absence); confirm no roadmap item carries a date.
- **Risks / failure modes:** Roadmap items implied as planned; OQs marked closed without evidence. Mitigation: NOT DESIGNED statement + evidence-per-closure rule.

## P10.31 — Phase 10 exit-gate checklist completion (evidence per item)

- **Objective:** Complete the Phase 10 exit-gate checklist with evidence per item (except the handover box, P10.32, which the handover subtask evidences after the gate), and record the gate verdict — the gate passes only on evidence, not on subtask count.
- **Trace:** system_design §16 Gates 4–5; §15.4; main.md §12; context 13; context 14
- **Inputs / prerequisites:** P10.01–P10.30 outputs; P10.33 (final evidence package); CHECKLIST.md for this phase.
- **Steps:**
  1. Complete CHECKLIST.md with evidence per item, except the handover box (P10.32), which the handover subtask evidences after the gate (evidence location named and inspected).
  2. Verify the Gate 4 re-verification (P10.01), Gate 5 plan execution (P10.02 + P10.16–P10.23), §15.4 assessment (P10.03), prototype verification (P10.04), go/no-go verdict (P10.10), scope check (P10.11), and release decision (P10.29) against their evidence.
  3. Verify every Critical/High finding (P10.16, P10.23) is fixed or deferred with reason + owner + target.
  4. List the open items the gate leaves open (by subtask ID) and carry them into P10.32.
  5. Record the gate verdict: PASS (every checklist item except the handover box evidenced) or NOT MET (items listed with the missing evidence). A partial gate is recorded as NOT MET with the open items named.
- **Deliverable / output:** Completed CHECKLIST.md (every item except the handover box, which P10.32 evidences) + exit-gate record (verdict + evidence per item + open-items carry-forward).
- **Acceptance criteria / exit check:**
  - [ ] CHECKLIST.md is complete with evidence per item, except the handover box (P10.32), which the handover subtask evidences.
  - [ ] Gate 4, Gate 5, §15.4, prototype, go/no-go, scope, and release-decision verdicts are verified against evidence.
  - [ ] Every Critical/High finding is fixed or deferred with reason + owner + target.
  - [ ] Open items are listed by subtask ID and carried into P10.32.
  - [ ] The gate verdict is PASS or NOT MET with the open items named.
- **Owner role:** Phase lead
- **Dependencies:** P10.01–P10.30, P10.33.
- **Sequencing (v4, M-01 it-03; v5, M-01 it-04):** numbered before P10.33 but executed after it — this subtask depends on P10.33 (step 1 completes CHECKLIST.md, which contains the P10.33 box; step 2 verifies P10.29, which depends on P10.33); work in dependency order, not ID order. The P10.32 handover box is the one CHECKLIST item this subtask does NOT evidence: P10.32 consumes the exit-gate record this subtask produces, so adding P10.32 to the Dependencies would create a genuine cycle; P10.32 evidences its own box as its final act (see P10.32 step 6).
- **Verification method:** Re-inspect one evidence item per checklist section; confirm the gate verdict matches the checklist state.
- **Risks / failure modes:** Gate passed on subtask count instead of evidence; open items dropped between the checklist and the handover. Mitigation: evidence-per-item rule + carry-forward list.

## P10.32 — v0.1 release-candidate handover (NOT a finalization claim)

- **Objective:** Hand over the v0.1 release candidate with a complete handover pack — the RC, its evidence package, its decisions, its conditions, and its open items — to the coordinator and the next phase of work. This is a release-candidate handover, NOT a finalization claim: this phase does not write MASTER_LEDGER.md, README.md, or FINALIZATION.md; the coordinator assembles those.
- **Trace:** system_design §16 Gate 5 (deliverable: an honest, reproducible 0.1 release candidate); §20 (first milestone); main.md §6 (v0.1); context 14
- **Inputs / prerequisites:** P10.01–P10.31 outputs; P10.33 (final evidence package); CHECKLIST.md; the P10.31 exit-gate record.
- **Steps:**
  1. Assemble the handover pack: RC version + changelog (P10.12), evidence package + inventory (P10.33), Gate 4 re-verification (P10.01), Gate 5 plan + execution records (P10.02, P10.16–P10.23), §15.4 assessment (P10.03), prototype verification (P10.04), go/no-go verdict (P10.10), scope check (P10.11), reproducibility records (P10.13–P10.14), reference run (P10.15), safety boundary (P10.21), known limitations (P10.22), threat-model gap record (P10.24), build procedure + checklist (P10.25), rollback procedure (P10.26), documentation check (P10.27), release decision (P10.29), post-RC open items (P10.30), exit-gate record (P10.31).
  2. List every item that is NOT handed over because it is blocked, missing, or not-met, with the reason and the owner who must resolve it.
  3. Carry forward the release conditions (P10.29) and the open items (P10.30–P10.31) verbatim — including a NOT MET gate verdict or a NO-GO/STOP verdict if that is the outcome.
  4. State the handover condition: the coordinator assembles MASTER_LEDGER.md, README.md, and FINALIZATION.md from this pack and the other phases' packs; no document in this phase claims finalization, certification, or v1.0 status.
  5. Record the handover (date, from-role, to-role, pack location, RC version, gate verdict, release decision).
  6. Evidence the handover's own CHECKLIST box (P10.32) with the handover record as its final act — this is the one box the exit-gate subtask (P10.31) could not evidence, because the handover runs after the gate.
- **Deliverable / output:** `handover-release-candidate.md` (pack inventory + blocked/missing list + conditions + open items + gate verdict + release decision + signatures).
- **Acceptance criteria / exit check:**
  - [ ] Every P10.01–P10.33 output is listed as handed over or explicitly missing/blocked with reason + owner.
  - [ ] Release conditions and open items are carried forward verbatim.
  - [ ] A NOT MET gate verdict or NO-GO/STOP verdict (if applicable) is carried verbatim, not softened.
  - [ ] The handover states that MASTER_LEDGER.md, README.md, and FINALIZATION.md are the coordinator's to assemble, not this phase's.
  - [ ] The handover record carries date, roles, pack location, RC version, gate verdict, and release decision.
  - [ ] No Phase 10 output is described as final, certified, or v1.0.
- **Owner role:** Phase lead
- **Dependencies:** P10.01–P10.31, P10.33.
- **Sequencing (v3, H-01 it-02):** numbered before P10.33 but executed after it — this subtask depends on P10.33; work in dependency order, not ID order.
- **Verification method:** Inventory check: every P10 subtask deliverable appears in the pack or in the missing list; confirm the gate verdict and release decision match P10.31 and P10.29; confirm the handover's own CHECKLIST box (P10.32) is evidenced with the handover record as its final act (step 6).
- **Risks / failure modes:** Handover that omits blocked items (coordinator assumes they exist); a NOT MET / NO-GO verdict softened in the handover; a finalization claim smuggled into the handover. Mitigation: complete inventory + verbatim carry-forward + explicit non-finalization statement.

## P10.33 — Assemble the final v0.1.0-rc evidence package (post-review)

- **Objective:** Assemble the final RC evidence package from the reviewed draft (P10.28) plus the external-review record (P10.23) and the remaining Phase 10 outputs — in one versioned location, with an inventory, so an independent engineer can verify the RC without asking the authors for missing pieces.
- **Trace:** system_design §11.1–§11.2 (manifest + bundle); §16 Gate 5; §20 (reproducible evidence package)
- **Inputs / prerequisites:** P10.28 (draft package); P10.23 (external-review record); P10.24–P10.27.
- **Steps:**
  1. Incorporate the P10.23 review findings into the draft package (P10.28): each finding is closed (with the fix) or recorded open with an owner — no finding is silently dropped.
  2. Add the five remaining components so the final package has sixteen input groups: the external-review record (P10.23), the threat-model gap record (P10.24), the build checklist (P10.25), the rollback procedure (P10.26), and the documentation check (P10.27).
  3. Finalise the package inventory: every item, its location, its version, and its status (complete / partial / missing with reason); re-hash the package contents (P10.13 algorithm) and record the hashes in the package manifest.
  4. Verify the final package independently: a second engineer checks the inventory against the package contents and confirms nothing is missing without a recorded reason.
  5. Record the package location, version, and the recipients it will be handed to (P10.32).
- **Deliverable / output:** Final RC evidence package (versioned location) + `package-inventory.md` (item, location, version, status) + package manifest with hashes.
- **Acceptance criteria / exit check:**
  - [ ] All sixteen input groups are present in the final package or listed as missing with reason (eleven draft groups + the five post-review components).
  - [ ] Every P10.23 finding is closed with its fix or recorded open with an owner.
  - [ ] The inventory lists every item with location, version, and status.
  - [ ] Package contents are re-hashed and the hashes recorded in the manifest.
  - [ ] A second engineer verified the inventory against the contents; the package location, version, and recipients are recorded.
- **Owner role:** Phase lead
- **Dependencies:** P10.23, P10.24–P10.28.
- **Sequencing (v3, H-01 it-02):** numbered after the handover subtask P10.32 but executed before it — P10.32 depends on this subtask; work in dependency order, not ID order.
- **Verification method:** Independent inventory check by a second engineer; spot-verify two hashes.
- **Risks / failure modes:** Package assembled with missing items and no record; hashes not recorded; a review finding dropped between draft and final. Mitigation: inventory + independent check + hashing + finding-by-finding incorporation record.
