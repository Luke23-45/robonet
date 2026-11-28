# Ledger — Phase 0: Product Freeze, Decisions, and Go/No-Go

| Field | Value |
|---|---|
| Phase | Phase 0 — Product freeze + decisions + go/no-go |
| Foundations trace | main.md §3, §5, §6, §11, §12; system_design §1, §2, §4, §8.4, §8.5, §12, §16 Gate 0, §17, §18 ADR-001–012, §19, §20; context 01 + 14 (OQ register) |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Authority | `docs/foundations/system_design.md` (§§1–20) is the canonical baseline and wins on any conflict. `docs/foundations/main.md` (§§2–12) is the product/research decision (cut-off 18 Nov 2026). `docs/context/` v5 FINALIZED (28 Nov 2026) is working context only — it had NO fresh independent review, so every version/date/number acted on here was re-verified against a primary source in `RESEARCH.md`. This ledger adds no product promises |
| Safety boundary | Workcell CI is regression-testing infrastructure, not a functional-safety verification platform. No subtask may claim compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849 from regression results (system_design §1, §12.3) |
| Name | The product name is Workcell CI. Do not publish under the name "CellGuard" (main.md §11; context 01, trademark claim UNVERIFIED — see P0.04) |
| Spelling | "normalised" (UK spelling, as in the foundations); "authorisation" (noun) |

## How to use this ledger

- Every subtask has an ID (`P0.01`…), a trace to a REAL foundation section, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) — this is a planning ledger.
- ADR-001–012 are PROPOSED (system_design §18). A proposed ADR must never be written up as accepted, scheduled, or owned. When a decision is made, file it as an ADR under `docs/design-decisions/` and update the ledger.
- main.md §11 *recommends* ST + Beremiz + CNC machine tending; system_design §17 *reopens all three*. Do not freeze both (OQ-01). This phase records the contradiction and schedules its resolution; it does not resolve it by fiat.
- Cross-references: later phases consume P0 outputs listed in `CONTEXT.md`. Do not duplicate Phase 0 subtasks in later phases; later phases reference `P0.xx` IDs.

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person, until the project assigns names in P0.32.

---

## P0.01 — Freeze the product thesis, four responsibilities, and three testing levels

- **Objective:** Produce one authoritative product-thesis statement for v0.1 that every later phase can test scope creep against.
- **Trace:** system_design §4; system_design §4.1; system_design §2; main.md §3; context 01 ("Product thesis", "Testing levels")
- **Inputs / prerequisites:** system_design §§2, 4; main.md §3; context 01.
- **Steps:**
  1. Record the thesis verbatim in substance: "Workcell CI — a change-aware regression-testing and evidence-orchestration framework for PLC-controlled industrial systems" (system_design §4).
  2. Record the four responsibilities (§4.1): understand changes; understand test relevance; orchestrate existing execution environments; preserve evidence.
  3. Record the three testing levels (§2): Level 1 PLC program testing (establish in v0.1); Level 2 cell-interface testing (narrow form in v0.1); Level 3 integrated system validation (later, through existing simulation integrations).
  4. Record the central-product sentence (§4): the product is the connection between the engineering change, affected behaviour, execution, and resulting evidence — not the execution engine alone.
  5. Record the worked example from main.md §3 (CNC loading function-block change → dependency → selection → execution → report) as ILLUSTRATIVE, and correct its stale "CellGuard identifies the tests…" wording to Workcell CI in the freeze record (context 01).
- **Deliverable / output:** `01_product_thesis.md` in this phase folder: thesis, four responsibilities, three levels with v0.1 scope, worked example marked ILLUSTRATIVE.
- **Acceptance criteria / exit check:**
  - [ ] The thesis names change-aware regression testing and evidence orchestration; no wider claim (no universal test platform, no robot programming) appears.
  - [ ] All four §4.1 responsibilities are listed.
  - [ ] Level 3 is marked out of v0.1 scope.
  - [ ] The main.md §3 example is marked ILLUSTRATIVE and its stale name corrected.
- **Owner role:** Product
- **Dependencies:** None (first subtask).
- **Verification method:** Line-by-line comparison against system_design §§2, 4 and main.md §3.
- **Risks / failure modes:** Thesis paraphrased into a general-purpose test-runner claim (the form main.md itself rejects); Level 3 silently pulled into v0.1. Mitigation: this note is the scope-creep test at every later phase gate.

## P0.02 — Freeze the v0.1 scope (A–E) and the explicit exclusions

- **Objective:** Freeze what v0.1 contains and what it explicitly excludes, so no later phase can smuggle an exclusion back in.
- **Trace:** main.md §6; system_design §16 Gates 0–5; context 01 ("Scope — v0.1")
- **Inputs / prerequisites:** P0.01; main.md §6; system_design §16.
- **Steps:**
  1. Record scope items A–E from main.md §6: (A) project ingestion, (B) change-impact analysis, (C) test specification, (D) test execution through one existing PLC runtime or virtual-controller backend, (E) regression evidence.
  2. Record the full exclusion list from main.md §6 verbatim: no custom 3D simulator; no new PLC programming language; no RAPID/KRL/URScript compiler; no replacement for RobotStudio, SIMIT, RoboDK, or Visual Components; no autonomous machine programming; no safety PLC code generation or safety certification; no universal vendor adapter in the first release; no AI-generated expected results accepted without qualified review.
  3. Record the schedule as stated, not as a commitment: main.md §6 proposes 8–12 weeks "subject to access to a suitable test environment"; system_design §16 proposes 12 weeks (Gates 0–5, 2 weeks each). Record both (OQ-02, see P0.21).
  4. Record the first milestone from system_design §20 (change-to-evidence prototype) with its five acceptance conditions, as the definition of "real" for v0.1.
- **Deliverable / output:** `02_v01_scope.md`: scope A–E, full exclusion list, schedule as stated, first-milestone definition.
- **Acceptance criteria / exit check:**
  - [ ] All five scope items A–E are present with the main.md §6 wording in substance.
  - [ ] All eight exclusions are present; none dropped or softened.
  - [ ] The schedule is recorded as proposed (8–12 weeks / 12 weeks), not as a commitment.
  - [ ] The §20 change-to-evidence prototype and its five acceptance conditions are recorded.
- **Owner role:** Product
- **Dependencies:** P0.01
- **Verification method:** Comparison against main.md §6 and system_design §§16, 20.
- **Risks / failure modes:** An exclusion re-enters via a demo or adapter (e.g. a "universal adapter" claim); the 12-week proposal hardens into a commitment. Mitigation: P0.21 schedule record; anti-scope audit at the exit gate (P0.32).

## P0.03 — Freeze the first buyer and user hypothesis, with its validation status

- **Objective:** Name the primary users and the first-buyer hypothesis, and record honestly that the business hypothesis is NOT established.
- **Trace:** system_design §4.2; main.md §10; system_design §20 ("What is not yet established"); context 01 ("Primary users")
- **Inputs / prerequisites:** P0.01; system_design §§4.2, 20; main.md §10.
- **Steps:**
  1. Record the primary users (§4.2): industrial automation system integrators and machine builders who already use TIA Portal, CODESYS, TwinCAT, or another engineering environment; Workcell CI is an additional workflow around it, not a replacement.
  2. Record the first-buyer hypothesis from main.md §10 (maintains multiple versions of machine-control software; frequently modifies sequences/interfaces; growing regression suite; uses virtual PLCs or existing simulation infrastructure; wants to reduce repetitive validation work) and label it UNVERIFIED as a market claim (context 01).
  3. Record the five "not yet established" items from §20: integrators need another testing product; cross-vendor orchestration is an important unmet need; Workcell CI adds enough value over Siemens/CODESYS/TwinCAT tooling; change-aware selection retains fault detection across real mixed-language projects; customers will pay for an independent evidence layer.
  4. Record main.md's confidence split: high confidence the research problem and methods are legitimate; moderate confidence in commercial differentiation.
- **Deliverable / output:** "First buyer and user hypothesis" section in `02_v01_scope.md` or a standalone `03_first_buyer.md`, with the UNVERIFIED label on the market claim.
- **Acceptance criteria / exit check:**
  - [ ] Primary users are integrators/machine builders as in §4.2; no other buyer persona is named as decided.
  - [ ] The five §20 not-established items are listed verbatim in substance.
  - [ ] The market claim carries its UNVERIFIED label; no "proven market gap" language appears.
- **Owner role:** Product
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §§4.2, 20 and main.md §10.
- **Risks / failure modes:** The hypothesis presented as validated demand; a second buyer persona invented. Mitigation: the go/no-go gate (P0.19) is the validation mechanism.

## P0.04 — Record the name prohibition and the trademark verification task (OQ-05)

- **Objective:** Bar the forbidden name everywhere and turn the trademark claim into a verifiable task instead of a cited fact.
- **Trace:** main.md §11; context 01 ("Name — the one forbidden-name record"); context 14 OQ-05
- **Inputs / prerequisites:** P0.01; main.md §11; context 01.
- **Steps:**
  1. Record the prohibition: do not publish under the name "CellGuard" (main.md §11).
  2. Record the claim's status exactly as context 01 states it: UNVERIFIED — no registration number or link is given in either foundation file; the only marker is `ttabvue.uspto.gov+1`. Do not cite the Rockwell Automation CELLGUARD record as an established fact.
  3. Record the verification task: locate the USPTO record (registration number, status, goods/services) before any public branding; owner and target date to be assigned in P0.32.
  4. Sweep this ledger's Phase 0 files for the forbidden name: the only permitted occurrence is this record itself (and the quoted main.md §3 stale reference in P0.01, marked as stale).
- **Deliverable / output:** `04_name_and_trademark.md`: prohibition, UNVERIFIED status, verification task with owner/date fields left blank for the gate.
- **Acceptance criteria / exit check:**
  - [ ] The prohibition is stated.
  - [ ] The trademark claim is labelled UNVERIFIED with the reason (no registration number or link).
  - [ ] A verification task exists with owner and date fields (blank until assigned, not invented).
  - [ ] No Phase 0 file uses the forbidden name except this record and the marked stale quote.
- **Owner role:** Product + legal
- **Dependencies:** P0.01
- **Verification method:** Text search of Phase 0 files for the forbidden name; check against main.md §11 and context 01.
- **Risks / failure modes:** The claim repeated as fact in a later doc; the name used in a repo, package, or crate name. Mitigation: the sweep is repeated in the exit-gate audit (P0.32).

## P0.05 — Record the competitive boundary and the not-defensible differentiators

- **Objective:** Freeze what Workcell CI must not claim as its own invention, and record the differentiation as proposed, not proven exclusive.
- **Trace:** system_design §3.1; main.md §5; context 04 ("The boundary in one sentence", "Not defensible as differentiators")
- **Inputs / prerequisites:** P0.01; system_design §3.1; main.md §5; context 04.
- **Steps:**
  1. Record the boundary sentence: the product should not compete on simulation quality; it should compete on making changes in industrial control software cheaper and easier to verify (main.md §5; system_design §3.1).
  2. Record the proposed differentiation points (change-to-test impact analysis; program-dependency-based regression selection; project-level impact and integration-test selection; versioned portable test specifications and change-aware selection; independent regression analysis and evidence interface) with main.md §5's honesty caveat: "These are proposed differentiation points, not verified exclusive capabilities. I have not established that no existing commercial product implements automated test selection or cross-tool test orchestration."
  3. Record the seven not-defensible differentiators from §3.1: running PLC tests automatically; generating JUnit reports; integrating tests with GitHub Actions; injecting a missing sensor signal; running a test against a virtual PLC; providing a generic visual testing dashboard; implementing basic program-diff functionality.
  4. Record the landscape-difference flag (context 04): main.md §5 includes Visual Components and Machineering iPhysics; system_design §3.1 omits both. Record both lists; do not merge silently.
  5. Record the SIMIT wording flag (OQ-11): "regression workflows" as a named SIMIT capability was NOT found in the context verification pass — reword any such claim; restore only on a primary source.
- **Deliverable / output:** `05_competitive_boundary.md`: boundary sentence, proposed differentiation with caveat, not-defensible list, landscape-difference flag, SIMIT wording flag.
- **Acceptance criteria / exit check:**
  - [ ] All seven not-defensible items are listed.
  - [ ] The differentiation carries the "not verified exclusive" caveat.
  - [ ] Both competitor lists (main.md §5 and §3.1) are recorded without silent merging.
  - [ ] No "regression workflows" claim for SIMIT appears.
- **Owner role:** Product
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §3.1, main.md §5, context 04.
- **Risks / failure modes:** A pitch deck or README claiming an existing vendor capability as novel. Mitigation: this note is cited in every later phase's scope check.

## P0.06 — Record the research base: ISSRE 2023 precise figure, scope limits, and the no-novelty rule

- **Objective:** Freeze the one direct precedent with its exact numbers and limits, so no later claim overstates it.
- **Trace:** system_design §3.2; main.md §2; context 05 §1
- **Inputs / prerequisites:** P0.01; system_design §3.2; context 05 §1.
- **Steps:**
  1. Record the citation: Ugarte Querejeta et al. (2023), "Search-based Test Case Selection for PLC Systems using Functional Block Diagram Programs", IEEE ISSRE 2023, pp. 228–239, DOI 10.1109/ISSRE59848.2023.00040 — VERIFIED (context 05).
  2. Record the precise figure with its qualifications: FRTD first-order mutants, 8h 07m 44s → 44m 11s, fitness f7 (FDC + CCC + TET), same fault detection for FDC-based combinations only (f4, CCC+TET alone, detected fewer), executed in TIA Portal + PLCSIM Advanced, two mutant sets, three reactor-protection case studies (two 29-block cases, FFTD/FRTD).
  3. Record the main.md error: main.md §2 rounds the figure to "8 hours → 44 minutes" and presents it as a headline. The rounded form must not be cited as the result.
  4. Record the scope limits (§3.2): three case studies, not a representative sample; small set of programs and I/O variables; specific coverage criteria and mutation operators; a particular simulation setup. "The paper does not demonstrate a universal safe reduction technique for arbitrary PLC software."
  5. Record the consequence (§3.2): "Our product cannot claim that PLC regression-test selection is a novel research contribution." The contribution must be the relationship between source changes, runtime semantics, robot-cell interfaces, existing vendor test suites, and reproducible evidence.
- **Deliverable / output:** `06_research_base.md` §1: ISSRE 2023 citation, precise figure, scope limits, no-novelty rule.
- **Acceptance criteria / exit check:**
  - [ ] The precise figure (8h 07m 44s → 44m 11s) with f7 / FDC-based-combination / FRTD qualifications is recorded.
  - [ ] The rounded "8 hours → 44 minutes" form appears nowhere as a result (only as the recorded main.md error, if mentioned).
  - [ ] The no-novelty rule is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §3.2 and context 05 §1; DOI resolves.
- **Risks / failure modes:** The rounded figure quoted in a paper, pitch, or benchmark target; a novelty claim for selection itself. Mitigation: the precise figure is the only citable form in this ledger.

## P0.07 — Record the Dantas et al. 2026 benchmark status and pinning rule

- **Objective:** Freeze how the 2026 verification benchmark may be used, and which versions must never be cited.
- **Trace:** system_design §3.3; system_design §15.3; context 05 §2; context 14 OQ-15
- **Inputs / prerequisites:** P0.01; system_design §§3.3, 15.3; context 05 §2.
- **Steps:**
  1. Record the citation: Dantas, Cordeiro & Junior (2026), "A Benchmark Suite and Ground-Truth Methodology for Formal Verification of IEC 61131-3 Ladder Diagram Programs", arXiv:2609.18994, submitted 17 Jul 2026 — VERIFIED (arXiv version).
  2. Record the content: 50 programs, 83 variants in the manuscript; PLCopen XML + ST; ground truth by construction / fault injection / audited cross-tool consensus; front-ends accept different serialisations; timer semantics vary.
  3. Record the design consequence (§3.3): this rules out translating every PLC program into a universal intermediate language and claiming the tests validate the original controller. Principle: analyse portable structure where possible; execute on the actual target runtime or an explicitly qualified virtual runtime; never silently substitute an approximate runtime.
  4. Record the version warning (context 05, VERIFIED 28 Nov 2026): Zenodo v1.2.0 (18 Oct 2026) contains 58 LLM-generated benchmarks the manuscript excludes and must NEVER be cited (authors: "Please cite v1.3.0 … and not this release"); v1.3.0 DOI 10.5281/zenodo.23762691; by the cut-off the suite had moved to v1.5.2 (27 Nov 2026, record 24573176, DOI 10.5281/zenodo.24573176), 117 benchmarks / 186 variants; a second record also labelled v1.5.0 was published 27 Nov 2026 (record 24573144) — pin by record/DOI, not by version string alone.
  5. Record the design's caveat as sound: the benchmark is useful as parser/import/verification conformance input, but is NOT a ready-made regression-selection benchmark (§15.3). A dedicated controlled revision-pair corpus must still be created (Phase 8 work, not Phase 0).
- **Deliverable / output:** `06_research_base.md` §2: Dantas citation, version/pinning rule, design consequence, conformance-use limit.
- **Acceptance criteria / exit check:**
  - [ ] The "never v1.2.0" rule is stated with the reason.
  - [ ] The pin-by-record/DOI rule is stated (two records labelled v1.5.0).
  - [ ] "50 programs, 83 variants" is marked as the manuscript corpus, not the current corpus size.
  - [ ] The no-universal-intermediate-language consequence is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against context 05 §2; arXiv abstract and Zenodo record/DOI checked in `RESEARCH.md`.
- **Risks / failure modes:** A benchmark run pinned to v1.2.0 (contaminated corpus) or to a bare version string that resolves to the wrong record. Mitigation: the pinning rule is an entry condition for any later benchmark subtask.

## P0.08 — Record the two UNVERIFIED main.md studies as open verification tasks (OQ-14)

- **Objective:** Prevent two unverified studies from entering the evidence base, while preserving the candidate identification for the TUM study.
- **Trace:** main.md §2; context 05 §5; context 14 OQ-14
- **Inputs / prerequisites:** P0.01; main.md §2; context 05 §5.
- **Steps:**
  1. Record the "2014 study from the Technical University of Munich" exactly as cited (no author, title, or venue; bare marker `portal.fis.tum.de`) with verdict UNVERIFIED as cited. Do not cite it as evidence.
  2. Record the candidate identification (context 05, v4): Ulewicz, Schütz & Vogel-Heuser, "Software changes in factory automation: Towards automatic change based regression testing", IECON 2014, pp. 2617–2623, DOI 10.1109/IECON.2014.7048875 — title, venue, year, pages, DOI, authorship and TUM affiliation verified against the OpenAlex record; the paper text itself has NOT been read, so this is a candidate identification, not a verified citation. The claims attributed to the study must still be checked against the paper text before any use as evidence.
  3. Record the retraction (context 05): the earlier v3 side observation dating the study to 2010 (Oliveira et al., ICIT 2010) was WRONG and is retracted — that paper is about standard-based formal validation via timed-automata extraction, a different topic.
  4. Record the "2024 LLM-generated test cases for PLC and DCS control logic" study exactly as cited (no author, title, or venue; bare marker `arxiv.org`) with verdict UNVERIFIED as cited. Do not cite it as evidence; locate the paper before any use. Note the position (LLM assertions need manual adaptation) is consistent with ADR-010, but the study itself is not verified.
  5. Record the research-base difference: main.md §2 cites these two studies; system_design §19 never mentions either. Record both lists; do not merge silently.
- **Deliverable / output:** `06_research_base.md` §3: both studies with UNVERIFIED verdicts, candidate identification with its limit, retraction note, locate-or-drop task (OQ-14).
- **Acceptance criteria / exit check:**
  - [ ] Both studies are labelled UNVERIFIED as cited, with the missing-citation reason.
  - [ ] The Ulewicz candidate is labelled candidate-only (paper text unread).
  - [ ] The 2010 retraction is recorded.
  - [ ] No Phase 0 file uses either study as evidence for a claim.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against context 05 §5 and main.md §2.
- **Risks / failure modes:** A later benchmark or paper draft citing "TUM 2014" or "LLM 2024" as established evidence. Mitigation: OQ-14 stays open until the paper text is read or the studies are dropped.

## P0.09 — Freeze the standards table with verified editions and scope limits

- **Objective:** Freeze every standard the design relies on, with verified edition/date, scope, and what may not be claimed from it.
- **Trace:** system_design §19 ("Standards and engineering references"); main.md §4; context 03 (standards table)
- **Inputs / prerequisites:** P0.01; system_design §19; main.md §4; context 03; `RESEARCH.md`.
- **Steps:**
  1. Record the verified table (context 03, VERIFIED 28 Nov 2026): IEC 61131-3 Ed. 4, published 2025-05-22; IEC 61131-10 Ed. 1, published 2019-04 (month precision only — do not cite 2019-04-24 as an IEC-verified date); OPC UA Robotics v1.02 (OPC 40010-1), published 2025-09-08, namespace `http://opcfoundation.org/UA/Robotics/`; ISO 10218-2 2nd ed., published 5 Feb 2025; IEC 62443-4-1 Ed. 1, published 2018-01-15; NIST SP 800-82 Rev. 3 final, Sep 2023 (DOI 10.6028/NIST.SP.800-82r3); NIST SP 800-82 Rev. 4 initial public draft, 21 Sep 2026, comment period 21 Sep–30 Nov 2026 (DRAFT, not final).
  2. Record the IEC 61131-3 language-list limit: main.md §4 states Ed. 4 defines ST, LD, FBD, SFC; system_design never states the Ed. 4 language list; neither foundation mentions Instruction List (IL) at all — so no "IL removed" claim may be attributed to the foundations (the fact itself is correct per secondary sources, but it is a secondary-source fact, not a foundation claim). The IEC text is paywalled and was not read in full (OQ-08).
  3. Record the OPC UA Robotics correction (context 03): v1.02 DOES add remote operation (load/start/stop programs via state machines). Do not imply the interface is read-only, and do not claim it is a universal motion-programming or control-command interface.
  4. Record the NIST Rev. 4 re-check task (OQ-10): the comment period closed 30 Nov 2026, two days after the verification cut-off — re-check whether a final Rev. 4 or a further draft has been published before any later use.
  5. Record that IEC 61508, IEC 62061, ISO 13849 have no verified edition/date in the 28 Nov 2026 pass — do not add edition claims without a fresh check.
- **Deliverable / output:** `07_standards.md`: verified standards table, language-list limit, OPC UA Robotics correction, Rev. 4 re-check task.
- **Acceptance criteria / exit check:**
  - [ ] All seven standards carry edition + publication date as listed above, with the IEC 61131-10 month-precision qualifier.
  - [ ] Rev. 4 is labelled DRAFT with the comment-period dates.
  - [ ] No "IL removed" claim is attributed to the foundations.
  - [ ] No edition/date is given for IEC 61508, IEC 62061, or ISO 13849.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against context 03 and `RESEARCH.md` primary-source checks.
- **Risks / failure modes:** A conformance claim built on a secondary summary; Rev. 4 cited as final after its comment period closes. Mitigation: P0.30 cut-off re-check; OQ-08/OQ-10 stay open.

## P0.10 — Freeze the PLCopen XML compatibility limit and the no-universal-neutrality rule

- **Objective:** Freeze the interchange limit that shapes the whole adapter architecture.
- **Trace:** system_design §1; system_design §3.3; system_design §4; main.md §4; context 03 ("IEC 61131-10:2019 (PLCopen XML)")
- **Inputs / prerequisites:** P0.09; system_design §§1, 3.3; context 03.
- **Steps:**
  1. Record the verified CODESYS quote verbatim (context 03, verified 28 Nov 2026 from https://help.plc.abb.com/AB270_en/_cds_project_export_import.html): "PLCopen XML defines a subset of the elements known in CODESYS. 100% compatibility is thus not guaranteed."
  2. Record the consequence: do not claim PLCopen XML guarantees complete vendor-independent project compatibility. Architecture must use explicitly supported adapters with an explicit supported subset, and report unsupported constructs rather than silently approximating them (system_design §1).
  3. Record the source-code-level neutrality rule (§1): "We should not promise vendor neutrality at the source-code level. A common testing interface is achievable; identical semantics across every PLC vendor are not." IEC 61131-3 defines common language families, but execution tasks, vendor extensions, runtime libraries, and configuration still matter.
  4. Record the first-release rule: the first release must have a deliberately limited support matrix and report unsupported constructs rather than silently approximating their behaviour (§1).
- **Deliverable / output:** `07_standards.md` §PLCopen XML, or a standalone `08_interchange_limit.md`: quote, consequence, neutrality rule, support-matrix rule.
- **Acceptance criteria / exit check:**
  - [ ] The CODESYS quote is verbatim with its source URL.
  - [ ] No "PLCopen XML guarantees compatibility" claim appears anywhere in Phase 0.
  - [ ] No universal vendor-neutrality claim appears anywhere in Phase 0.
  - [ ] The limited-support-matrix + report-unsupported rule is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P0.09
- **Verification method:** Comparison against system_design §§1, 3.3 and context 03; text search of Phase 0 files for "vendor-neutral" and "100% compatib".
- **Risks / failure modes:** An adapter that silently approximates an unsupported construct; marketing copy claiming universal compatibility. Mitigation: Phase 2 acceptance criteria require an explicit supported-subset list per adapter (P2.19).

## P0.11 — Freeze the safety boundary (what Workcell CI is NOT)

- **Objective:** Freeze the safety boundary as a hard prohibition on certification claims, before any test or evidence work exists.
- **Trace:** system_design §1; system_design §12.3; main.md §10; context 11 ("Safety boundary")
- **Inputs / prerequisites:** P0.01; system_design §§1, 12.3; context 11.
- **Steps:**
  1. Record that Workcell CI is regression-testing infrastructure, not a functional-safety verification platform (§1). Passing its tests does not establish compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849.
  2. Record the §12.3 list of what the first release is NOT: a safety PLC verifier; an emergency-stop verifier; a protective-stop verification tool; a safety-system certification instrument; a replacement for machinery risk assessment; a means of changing safety-related logic automatically.
  3. Record the ISO 10218-2:2025 boundary (main.md §10; §12.3): Workcell CI must remain an engineering verification aid, not a substitute for the required safety engineering and conformity processes; its ordinary regression results must not be represented as satisfying ISO 10218-2 requirements.
  4. Record that a worker/equipment benefit from detecting functional defects before deployment must not be confused with proving functional safety (main.md §10).
- **Deliverable / output:** `09_safety_boundary.md`: boundary statement, §12.3 list, ISO 10218-2 rule, "not a safety case" qualifier.
- **Acceptance criteria / exit check:**
  - [ ] All six §12.3 "is NOT" items are listed.
  - [ ] All four standards (ISO 10218, IEC 61508, IEC 62061, ISO 13849) are named in the no-compliance-claim rule.
  - [ ] No Phase 0 file contains a safety/certification claim for Workcell CI.
- **Owner role:** Security + principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §§1, 12.3 and main.md §10; text search for "certif", "compliant with ISO", "safety-verified".
- **Risks / failure modes:** A report, README, or evidence template implying test passes satisfy a safety standard. Mitigation: this note is cited in the evidence-template review in every later phase.

## P0.12 — Freeze the conservative-selection principle and the result/scope semantics

- **Objective:** Freeze the rule that uncertainty expands the suite and a partial run is never an unqualified PASS, before any selection code exists.
- **Trace:** system_design §5.1; system_design §8.4; system_design §8.5; main.md §8; context 07 ("Result vs scope"); context 02 §5.1
- **Inputs / prerequisites:** P0.01; system_design §§5.1, 8.4, 8.5; main.md §8; context 07.
- **Steps:**
  1. Record the first principle (§5.1): test selection must be conservative, and uncertainty must expand the selected test suite rather than reduce it.
  2. Record the core invariant (§7.3, via context 07): "An unknown dependency is not an absent dependency." If a dependency is unresolved, the system must expand the test scope.
  3. Record the fallback rule (§8.4): default to a full test run on any of the ten listed conditions (unsupported language construct; unresolved/ambiguous object identity; change to an unsupported function block or library; unknown dynamic call or alias; task-priority or execution-schedule change; change to timer or clock semantics; compiler or runtime version change; changed global structure with incomplete dependency information; I/O mapping that cannot be resolved; importer or analysis-tool version not qualified for this project profile). "There is no reason to sacrifice coverage merely to advertise a smaller test suite."
  4. Record the six result values (§8.5) with their meanings: PASS (the declared full test suite passed); FAIL (at least one executed assertion failed); INCONCLUSIVE (required evidence/semantic information insufficient); UNSUPPORTED (project contains functionality outside the declared support profile); ERROR (test infrastructure/execution failed); CANCELLED (run cancelled).
  5. Record the scope record carried with every result (§8.5): `type: full | impacted | prioritized-full`, `executed_tests`, `available_tests`, `omitted_tests`, `selection_reason`. Record that the §8.5 numbers (18 executed / 42 available / 24 omitted) are ILLUSTRATIVE, not measured results (context 07).
  6. Record the hard rule (§8.5; main.md §8): a partial execution can pass its selected tests without establishing that every requirement remains verified — never convert that into an unqualified overall PASS. Never claim reduced test execution time proves unselected tests safe. Record the Rothermel & Harrold qualification: their proven safe-selection result applies to controlled regression testing under stated assumptions, not arbitrary uncontrolled circumstances (context 02).
  7. Record the three selection modes (§8.3): FULL, CONSERVATIVE_IMPACT, PRIORITIZED_FULL — with PRIORITIZED_FULL as the safe early optimisation (order by predicted relevance, execute the whole suite) until the selection engine is thoroughly validated.
- **Deliverable / output:** `10_selection_principles.md`: conservative principle, invariant, ten fallback conditions, six result values, scope record, three modes, hard rule.
- **Acceptance criteria / exit check:**
  - [ ] All ten §8.4 fallback conditions are listed.
  - [ ] All six §8.5 result values are listed with §8.5 meanings.
  - [ ] The scope record fields are listed; the 18/42/24 numbers are marked ILLUSTRATIVE.
  - [ ] The never-unqualified-PASS rule and the never-proves-unselected-safe rule are both stated.
  - [ ] PRIORITIZED_FULL is recorded as the safe early mode.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §§5.1, 8.3, 8.4, 8.5 and context 07.
- **Risks / failure modes:** A CI badge showing PASS for a partial run; a benchmark slide claiming time saved proves safety. Mitigation: Phase 1 implements the result/scope types from this note (P1.25); every later evidence template is checked against it.

## P0.13 — Record the theoretical foundations and their attribution limits

- **Objective:** Freeze which classical foundations the architecture rests on, and where the design's own wording overstates them.
- **Trace:** system_design §5 (§5.1–§5.6); system_design §19 ("Classical foundations"); context 02
- **Inputs / prerequisites:** P0.12; system_design §5; context 02.
- **Steps:**
  1. Record the six foundations with verified citations (context 02/05): Weiser 1984 (program slicing, DOI 10.1109/TSE.1984.5010248); Rothermel & Harrold 1997 (DOI 10.1145/248233.248262); Ramadge & Wonham 1987 (DOI 10.1137/0325013); Murata 1989 (DOI 10.1109/5.24143); Alur & Dill 1994 (DOI 10.1016/0304-3975(94)90010-8); Lamport 1994 (DOI 10.1145/177492.177726).
  2. Record the design-use of each (§5): slicing/dependency analysis; safe regression selection under stated assumptions; discrete-event state models; Petri nets for concurrency (later modelling component, NOT a first-release execution engine); timed automata for deadlines (PLC execution time vs observed elapsed time are distinct and must not be substituted); temporal-logic property monitoring with the six-operator supported set (always, eventually_within, never_until, sequence, stable_for, rising_edge).
  3. Record the attribution flags (context 02): the §5.5 operators are the design's invention, not Lamport's; "uncontrolled circumstances" is a paraphrase of Rothermel & Harrold, not a quote; the §5.2 CNC state diagram is an example, not a universal CNC protocol.
  4. Record the timing rule (§9.4, ADR-007): two clock domains, `plc_cycles` and `monotonic_time` (plus later `simulation_time`); never silently convert cycle-based requirements to milliseconds.
  5. Record the mutation-testing rule (§5.6): mutation detection is a central product-quality measurement, not a research appendix; mutation operators must reflect the supported PLC language and runtime semantics.
- **Deliverable / output:** `11_foundations.md`: six foundations with DOIs, design uses, attribution flags, clock-domain rule, mutation rule.
- **Acceptance criteria / exit check:**
  - [ ] All six foundations are cited with DOIs.
  - [ ] Petri nets are marked later-modelling, not first-release engine.
  - [ ] The §5.5 operator set is marked as the design's invention.
  - [ ] The never-convert-cycles-to-milliseconds rule is stated.
  - [ ] PLC execution time vs observed elapsed time are recorded as distinct.
- **Owner role:** Principal engineering
- **Dependencies:** P0.12
- **Verification method:** Comparison against system_design §5 and context 02; DOI resolution spot-check.
- **Risks / failure modes:** A later design doc attributing the six operators to Lamport, or a test that converts a 10-cycle deadline to 100 ms of wall clock. Mitigation: Phase 1 clock-domain types (P1.26) enforce the distinction.

## P0.14 — Record ADR-001–012 as PROPOSED (transcribe §18, decide nothing)

- **Objective:** Produce the proposed-ADR set exactly as §18 states it, with status Proposed and no owner, schedule, or acceptance implied.
- **Trace:** system_design §18; context 14 ("ADR-001–012 (system_design §18 — PROPOSED, not accepted)")
- **Inputs / prerequisites:** P0.01–P0.13; system_design §18; context 14.
- **Steps:**
  1. Transcribe all twelve ADRs with decision + rationale (§18): ADR-001 modular monolith; ADR-002 runtime adapters execute actual PLC programs; ADR-003 normalised project model preserves provenance; ADR-004 conservative dependency-based selection; ADR-005 full-suite execution is the initial baseline; ADR-006 robot-cell protocols are modelled explicitly; ADR-007 cycle and time clocks remain distinct; ADR-008 tests and evidence are immutable and versioned; ADR-009 CLI and local storage first; ADR-010 AI is optional and outside the trusted execution path; ADR-011 no production control path; ADR-012 no safety-certification claims.
  2. Record the filing location: `docs/design-decisions/` (per §13.1 repo layout and §18: "These should be recorded as proposed decisions in `docs/design-decisions/`, with implementation changes required to update the corresponding ADR"). No ADR files exist in the foundations.
  3. Record the status vocabulary (context 14, per the principal-engineer patterns in context 15): Proposed / Accepted / Superseded. Per the Rust RFC pattern, accepted ≠ scheduled/owned; per the Kubernetes KEP pattern, record status and graduation criteria per stage. Do not treat ADR-001–012 as scheduled work.
  4. State explicitly: none of the twelve is accepted, scheduled, or owned by this phase.
- **Deliverable / output:** `12_adr_register.md`: twelve proposed ADRs transcribed, filing location, status vocabulary, "none accepted" statement.
- **Acceptance criteria / exit check:**
  - [ ] All twelve ADRs appear with the §18 decision and rationale in substance.
  - [ ] Every ADR carries status Proposed.
  - [ ] No ADR names an owner, a date, or an implementation commitment.
  - [ ] The filing location `docs/design-decisions/` is recorded.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01–P0.13
- **Verification method:** Comparison against system_design §18 and context 14.
- **Risks / failure modes:** A later phase citing "ADR-004 (accepted)" to justify a selection shortcut. Mitigation: the register is re-checked at every phase gate; acceptance requires a recorded decision venue.

## P0.15 — Schedule the §17 open decisions with owners, venues, and evidence (decide none)

- **Objective:** Give each of the eight open decisions an owner, a decision venue, and the evidence it needs, without deciding any of them.
- **Trace:** system_design §17; context 14 ("§17 open decisions")
- **Inputs / prerequisites:** P0.14; system_design §17; context 14.
- **Steps:**
  1. Record the eight decisions with why each remains open and the evidence needed (§17): first PLC vendor (customer interviews and project access); first language (actual project sample); first execution backend (backend experiment); Siemens integration (authorised TIA environment); test coverage source (toolchain capability test); robot integration (interface specifications); test-selection default (actual baseline measurements); commercial packaging (user workflow research).
  2. For each, record an owner role, a decision venue, and a target date — or record explicitly that owner/venue/date are unassigned and must be assigned at the exit-gate review (P0.32). Do not invent names or dates.
  3. Record the biggest unresolved decision (§20): "The biggest unresolved engineering decision is the first real PLC/toolchain target. I would not freeze Siemens, CODESYS, TwinCAT or Beremiz as the primary backend until we have a representative project and have measured their actual import, execution, trace and licensing capabilities. That is the first gate in the implementation program."
- **Deliverable / output:** `13_open_decisions.md`: eight decisions with evidence needs and owner/venue/date fields (blank if unassigned, not invented).
- **Acceptance criteria / exit check:**
  - [ ] All eight §17 decisions are listed with their evidence needs.
  - [ ] No decision is recorded as decided.
  - [ ] The §20 biggest-unresolved-decision statement is recorded.
  - [ ] Owner/venue/date fields exist for each decision (filled or explicitly unassigned).
- **Owner role:** Product (coordinator)
- **Dependencies:** P0.14
- **Verification method:** Comparison against system_design §17 and context 14.
- **Risks / failure modes:** A default (e.g. Beremiz) treated as decided because it appears in main.md §11. Mitigation: P0.16 records the contradiction explicitly.

## P0.16 — Record the OQ-01 decision contradiction (main.md §11 vs system_design §17)

- **Objective:** Freeze the contradiction in the open instead of silently picking a side.
- **Trace:** main.md §11; system_design §17; context 01 OQ-01; context 14 OQ-01
- **Inputs / prerequisites:** P0.15; main.md §11; system_design §17.
- **Steps:**
  1. Record main.md §11's recommendations: initial PLC language IEC 61131-3 Structured Text (with explicitly limited Siemens SCL compatibility later); initial execution environment Beremiz for development with the actual industrial backend selected through customer discovery; initial manufacturing scenario CNC machine tending (provided a representative project or integrator supports it).
  2. Record system_design §17's position: all three are reopened (first PLC vendor, first language, first execution backend, plus Siemens integration), to be settled by spikes A/B/C and customer evidence.
  3. Record the ruling: OPEN. Do not freeze both. The Gate 0 spikes (P0.17) and the go/no-go evidence (P0.19) are the resolution mechanism. Any Phase 1/2 subtask that needs one of these three must cite the spike outcome or record the assumption as open — never cite main.md §11 as a freeze.
  4. Cross-reference OQ-01 in the Phase 1 and Phase 2 CONTEXT.md files (via the handover, P0.33).
- **Deliverable / output:** `13_open_decisions.md` §OQ-01: both positions, OPEN ruling, resolution mechanism.
- **Acceptance criteria / exit check:**
  - [ ] Both positions are recorded in substance.
  - [ ] The ruling is OPEN, not a freeze of either side.
  - [ ] The resolution mechanism (spikes + go/no-go evidence) is named.
  - [ ] No Phase 0 file cites main.md §11 as a frozen decision.
- **Owner role:** Principal engineering
- **Dependencies:** P0.15
- **Verification method:** Comparison against main.md §11, system_design §17, context 01/14 OQ-01.
- **Risks / failure modes:** A Phase 1/2 implementer building on "ST + Beremiz decided" and discovering at Gate 0 that the integrator uses TwinCAT. Mitigation: the handover (P0.33) carries OQ-01 as the first open item.

## P0.17 — Define the Gate 0 spike plan A/B/C (spikes, not selections)

- **Objective:** Define the three backend spikes so Gate 0 can be run as experiments with comparable verdicts.
- **Trace:** system_design §17 ("My recommendation for the first toolchain decision"); system_design §16 Gate 0; context 14 ("Gate 0 spikes A/B/C"); context 09 OQ-23
- **Inputs / prerequisites:** P0.15, P0.16; system_design §17.
- **Steps:**
  1. Define Spike A (Siemens): validate TIA Openness project import, PLC block identification, supported test-case handling, and PLCSIM Advanced integration.
  2. Define Spike B (CODESYS): validate Test Manager automation, project handling, script execution, and trace/report extraction.
  3. Define Spike C (open reference environment): evaluate Beremiz or another appropriately licensed open PLC runtime for repeatable reference tests.
  4. Record the non-interchangeability rule (§17): "We should not call any of these interchangeable."
  5. Record the winner rule (§17): the winner is the environment with the best combination of access to the target project's real source; actual controller semantics; automated test execution; I/O control; deterministic initialisation; trace collection; licensing and redistribution feasibility; accessibility for contributors. Record that a free runtime is useful for development but is not automatically the correct commercial integration target.
  6. Record that each spike's verdict must be evidenced (what was run, what version, what succeeded/failed), not asserted — and that spike results feed the Gate 0 toolchain decision record (system_design §16 Gate 0 deliverable).
- **Deliverable / output:** `14_gate0_spikes.md`: spike A/B/C definitions, non-interchangeability rule, winner criteria, evidence standard.
- **Acceptance criteria / exit check:**
  - [ ] All three spikes are defined with their validation items.
  - [ ] The eight winner criteria are listed.
  - [ ] The non-interchangeability rule is stated.
  - [ ] No spike is recorded as run, won, or lost in this phase.
- **Owner role:** Principal engineering
- **Dependencies:** P0.15, P0.16
- **Verification method:** Comparison against system_design §17 and context 14.
- **Risks / failure modes:** A spike run as a demo instead of an experiment (no verdict recorded); a winner picked on licence cost alone. Mitigation: the spike evidence standard is an entry condition for the Gate 0 decision record.

## P0.18 — Freeze the execution-architecture rules that constrain the spikes

- **Objective:** Freeze the no-interpreter rule, the backend capability contract, and the simulation boundary so spike verdicts are judged against them.
- **Trace:** system_design §10 (§10.1–§10.4); system_design §6.3; context 09; context 06 ("Source model vs runtime model")
- **Inputs / prerequisites:** P0.17; system_design §10; context 09.
- **Steps:**
  1. Record the no-interpreter rule (§10.3, ADR-002): do not create our own interpreter for IEC 61131-3 merely to support testing. Parse supported source representations for analysis; use existing compilers/runtimes for actual execution; use model-based test doubles for external equipment; record runtime identity and semantic profile; treat unsupported constructs conservatively.
  2. Record the backend adapter interface (§10.1, conceptual): identify_runtime, identify_project, prepare_environment, load_project, reset_controller, start_controller, apply_input_stimulus, execute_cycles, read_process_state, collect_runtime_trace, stop_controller, restore_environment. Record that not every runtime exposes every operation.
  3. Record the eight capability declarations (§10.1): project_import, cycle_control, io_read_write, trace_collection, virtual_controller, system_test, coverage, reset. Record the rejection rule: a test plan requiring capabilities the backend does not have must be rejected.
  4. Record the three backend categories (§10.2): A reference software runtime (Beremiz — results labelled as results for that runtime; cannot prove Siemens/Beckhoff/CODESYS equivalence); B vendor virtual controllers (PLCSIM Advanced, CODESYS runtime + Test Manager, TwinCAT with supported test tooling — the primary industrial execution path); C hardware-in-the-loop (later, separately qualified, isolated test environment with human controls).
  5. Record the robot/machine simulation boundary (§10.4): first release must NOT implement robot kinematics or physics; only a discrete-event model of external devices (robot test-double states: initialized, ready, load_request, load_complete, fault, reset; CNC test-double states: ready, door_open, cycle_running, cycle_complete, fault). These are logical interface states, not a kinematics simulation.
  6. Record the source-vs-runtime model distinction (§6.3): runtime configuration (task scheduling, scan cycles, input sampling, output updates, retained state, timer behaviour, interrupts, startup/restart, runtime/library versions) must be captured alongside the source — "This is not optional metadata. It is part of the test's technical identity." Flag the §6.3 Siemens execution-organisation sentence as UNVERIFIED from a primary source (context 03, OQ-09).
- **Deliverable / output:** `15_execution_rules.md`: no-interpreter rule, adapter interface, eight capabilities, three categories, simulation boundary, source/runtime distinction with the UNVERIFIED flag.
- **Acceptance criteria / exit check:**
  - [ ] The no-interpreter rule is stated with its five "instead" actions.
  - [ ] All eight capabilities and the rejection rule are listed.
  - [ ] The Beremiz non-equivalence rule is stated.
  - [ ] HIL is marked later and separately qualified, not a default.
  - [ ] The §6.3 Siemens sentence carries its UNVERIFIED flag.
- **Owner role:** Principal engineering
- **Dependencies:** P0.17
- **Verification method:** Comparison against system_design §§6.3, 10 and context 09.
- **Risks / failure modes:** A spike that builds a small ST interpreter "to unblock testing"; a Beremiz result presented as Siemens evidence. Mitigation: both are named prohibitions in the spike evidence standard (P0.17).

## P0.19 — Carry the main.md §12 go/no-go gate into Gate 0 in full (including the stop condition)

- **Objective:** Restore the five-evidence go/no-go gate that system_design §16 drops, and make its stop condition a Gate 0 entry item.
- **Trace:** main.md §12; system_design §16; context 14 ("Go / no-go gate — main.md §12, LOST in system_design §16")
- **Inputs / prerequisites:** P0.03, P0.15; main.md §12; context 14.
- **Steps:**
  1. Record the five evidence items (main.md §12) required before committing the full development effort: (1) interview five qualified automation engineers or system integrators; (2) obtain one representative PLC project and its relevant test scenarios, with authorisation to use them; (3) establish the existing test workflow and baseline execution time; (4) demonstrate that change-aware selection reduces unnecessary execution without losing detections in the agreed mutation benchmark; (5) secure one external engineering team willing to evaluate the result.
  2. Record the stop condition verbatim in substance (main.md §12): "If the prospective users already have adequate change-aware test selection in their existing tools, we stop rather than manufacture a market gap."
  3. Record the gap: system_design §16 Gate 0 does NOT carry these items. Their absence from §16 is a gap, not a decision to drop them (context 14).
  4. Assign (or leave explicitly unassigned for the gate review) an owner role, a venue, and a target date for each of the five items. Do not invent names or dates.
  5. Record that item (4) presupposes the agreed mutation benchmark — which does not exist yet (see P0.27) — so item (4) cannot be evidenced before the benchmark exists.
- **Deliverable / output:** `16_go_no_go.md`: five evidence items, stop condition, gap note, owner/venue/date fields.
- **Acceptance criteria / exit check:**
  - [ ] All five evidence items are listed.
  - [ ] The stop condition is recorded verbatim in substance.
  - [ ] The §16 gap is recorded as a gap, not a drop.
  - [ ] Item (4)'s dependence on a not-yet-existing benchmark is recorded.
  - [ ] No Phase 0 file claims the gate is passed.
- **Owner role:** Product
- **Dependencies:** P0.03, P0.15
- **Verification method:** Comparison against main.md §12 and context 14.
- **Risks / failure modes:** The stop condition forgotten and the project continuing into a market that already has the capability; item (4) claimed before any benchmark exists. Mitigation: the gate is the Phase 0 exit-gate review's first agenda item (P0.32).

## P0.20 — Record the licence as UNDECIDED (OQ-04) and bar any open-source claim

- **Objective:** Prevent any publication or licence claim until a licence decision is recorded.
- **Trace:** main.md §3, §10; system_design §16 Gate 5; context 01 OQ-04; context 14 ("Licence — UNDECIDED (OQ-04)")
- **Inputs / prerequisites:** P0.01; main.md §§3, 10; context 01/14.
- **Steps:**
  1. Record the conflict: main.md (§3/§10) asserts an open-source core plus paid engineering integrations, enterprise deployment, custom adapters, and support. system_design never says open-source, never names a licence — yet §16 Gate 5 requires licensing audits.
  2. Record the ruling: licence UNDECIDED. No licence may be claimed, and no repository may be published as open-source, until a licence decision is recorded.
  3. Record the circularity (context 14): the Gate 5 licensing audit presupposes a licence to audit; that circularity is part of the open question.
  4. Record the licence-relevant facts that constrain the decision (from `RESEARCH.md`, all VERIFIED): Beremiz IDE GPLv2-or-later / Python runtime LGPLv2.1-or-later / C++ runtime GPLv3-or-later; MatIEC GPLv3; RuSTy LGPLv3; rusqlite MIT; SQLite public domain. Note these are facts about dependencies, not a licence choice for Workcell CI.
- **Deliverable / output:** `17_licence.md`: conflict, UNDECIDED ruling, circularity note, dependency-licence facts.
- **Acceptance criteria / exit check:**
  - [ ] The ruling is UNDECIDED.
  - [ ] No Phase 0 file names a licence for Workcell CI or calls the core open-source as a decided fact.
  - [ ] The Gate 5 circularity is recorded.
  - [ ] Dependency licences are recorded as facts, not as a Workcell CI licence choice.
- **Owner role:** Legal + product
- **Dependencies:** P0.01
- **Verification method:** Comparison against context 01/14 OQ-04; text search for "Apache", "MIT license" (as a Workcell CI claim), "open-source core" stated as fact.
- **Risks / failure modes:** A public repo created under an assumed licence; a dependency with an incompatible licence adopted unnoticed. Mitigation: Phase 1 dependency audit (P1.20/P1.27) runs before any publication decision.

## P0.21 — Record the schedule as stated (OQ-02) and the roadmap gap (OQ-03)

- **Objective:** Prevent a proposed schedule and an undesigned roadmap from hardening into commitments.
- **Trace:** main.md §6; main.md §9; system_design §16; context 01 OQ-02, OQ-03; context 14 OQ-02, OQ-03
- **Inputs / prerequisites:** P0.02; main.md §§6, 9; system_design §16.
- **Steps:**
  1. Record OQ-02: main.md §6 says 8–12 weeks; system_design §16 says a proposed 12 weeks (Gates 0–5, 2 weeks each). 12 is within 8–12; present both, do not invent a commitment. Record that customer access and toolchain availability affect the schedule (§16).
  2. Record OQ-03: main.md §9 plans 0.1 (change-aware PLC regression) → 0.2 (robot-cell integration testing) → 0.3 (multiple engineering backends) → 0.4 (advanced test intelligence) → 1.0 (industrial engineering workflow). system_design §16 plans only the 0.1 gates and never mentions 0.2–1.0. Record the gap; the later milestones have no design trace.
  3. Record the consequence: no Phase 0/1/2 artefact may promise a 0.2–1.0 feature or date.
- **Deliverable / output:** `18_schedule_and_roadmap.md`: OQ-02 both figures, OQ-03 gap table (main.md §9 vs §16), no-promise rule.
- **Acceptance criteria / exit check:**
  - [ ] Both schedule figures are recorded without a commitment.
  - [ ] The 0.2–1.0 gap is recorded with the five main.md milestones listed.
  - [ ] No Phase 0 file promises a 0.2–1.0 feature or date.
- **Owner role:** Product
- **Dependencies:** P0.02
- **Verification method:** Comparison against main.md §§6, 9 and system_design §16.
- **Risks / failure modes:** A roadmap slide promising 0.3 multi-backend by a date. Mitigation: the no-promise rule is checked at the exit gate.

## P0.22 — Freeze the deployment model and mandatory security controls (§12.1–§12.2)

- **Objective:** Freeze the local-first deployment model and the mandatory controls before any code or adapter exists.
- **Trace:** system_design §12.1; system_design §12.2; context 11 ("Deployment model", "Mandatory security controls")
- **Inputs / prerequisites:** P0.01; system_design §12; context 11.
- **Steps:**
  1. Record the deployment model (§12.1, local-first): developer workstation / engineering network (source projects, version control, CLI); isolated test environment (virtual PLC, test adapters, device test doubles, test logs); evidence package and CI result (locally generated artifacts, selectively published through approved channels). Record: no default network path from the ordinary CI runner to production machinery; the initial system should not need to connect to a live robot or PLC at all.
  2. Record the mandatory controls table (§12.2): local execution (no external cloud dependency); network access disabled unless explicitly required by a configured adapter; production connectivity prohibited by default; test environment explicitly identified and isolated; authentication via OS-level access controls initially; project integrity (hash all imported projects and evidence — algorithm unspecified, OQ-25, see P0.28); secrets never stored in test fixtures or project repositories; dependency security (pin and audit third-party tooling); audit (record user, action, environment, execution result); process isolation (execute imported/external tools with restricted permissions); remote reporting optional and separately configured.
  3. Record the HIL rule (§12.2): for hardware-in-the-loop testing, the tool must not assume it can safely operate physical equipment merely because it can establish communication. A separate deployment qualification, physical safety assessment, human authorisation, and isolation procedure are required (OQ-27).
  4. Record the standards basis (§12): NIST SP 800-82 Rev. 3 (final) / Rev. 4 (draft) and IEC 62443-4-1:2018 (secure development lifecycle) — as process references, not as product certification (see P0.09).
- **Deliverable / output:** `19_deployment_and_security.md`: deployment model, controls table, HIL rule, standards basis.
- **Acceptance criteria / exit check:**
  - [ ] All eleven §12.2 controls are listed.
  - [ ] The no-default-path-to-production-machinery rule is stated.
  - [ ] The HIL separate-qualification rule is stated.
  - [ ] No control is presented as a certification.
- **Owner role:** Security + platform engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §12 and context 11.
- **Risks / failure modes:** An adapter that phones home by default; a CI runner with a route to a live cell. Mitigation: Phase 1 implements the controls as repo policy and checks (P1.21–P1.23).

## P0.23 — Record the threat-model gap (OQ-28) and the "qualified" operationalisation gap (OQ-06/OQ-27)

- **Objective:** Record two gaps that would otherwise be silently assumed away: the missing threat model and the undefined word "qualified".
- **Trace:** system_design §13.1; system_design §16 Gate 0; context 11 OQ-27, OQ-28; context 02 OQ-06; context 14 OQ-06, OQ-27, OQ-28
- **Inputs / prerequisites:** P0.22; system_design §§13.1, 16; context 11.
- **Steps:**
  1. Record OQ-28: system_design §13.1 proposes a `docs/threat-model/` directory, but no threat-model content exists in the foundations. Record as OPEN: the threat model must be authored (in a later phase) — do not invent one here.
  2. Record OQ-06: "qualified"/"supported" is never operationalised in the design. The design repeatedly says a runtime must be "qualified", an analysis must be "qualified for that change class", a tool version must be "qualified for this project profile" — without defining what qualifies. Record as OPEN.
  3. Record OQ-27: no HIL qualification procedure or checklist exists (same gap as OQ-06, applied to hardware-in-the-loop). Record as OPEN; do not invent a procedure.
  4. Record the consequence: no Phase 1/2 subtask may use "qualified" as if it were a defined predicate. Each subtask that needs it must either define its qualification criteria or mark the item as requiring a qualification definition.
- **Deliverable / output:** `19_deployment_and_security.md` §Gaps, or `20_open_gaps.md`: OQ-28, OQ-06, OQ-27 with the no-assumption rule.
- **Acceptance criteria / exit check:**
  - [ ] OQ-28, OQ-06, OQ-27 are each recorded with their source.
  - [ ] The no-assumption rule for "qualified" is stated.
  - [ ] No Phase 0 file invents a threat model or a qualification procedure.
- **Owner role:** Security + principal engineering
- **Dependencies:** P0.22
- **Verification method:** Comparison against context 11/14; text search for "qualified" used as a defined predicate in Phase 0 files.
- **Risks / failure modes:** A backend labelled "qualified" on the basis of a single demo run; a threat model assumed to exist because the directory is named in §13.1. Mitigation: the rule is enforced in Phase 1/2 acceptance criteria.

## P0.24 — Record the three inconsistent CNC state models; freeze NO canonical machine (OQ-21)

- **Objective:** Prevent any phase from building on one of three mutually inconsistent state models as if it were canonical.
- **Trace:** system_design §5.2; system_design §9.1; system_design §14.2; context 12 ("Three inconsistent CNC state models — NO CANONICAL STATE MACHINE"); context 14 OQ-21
- **Inputs / prerequisites:** P0.01; system_design §§5.2, 9.1, 14.2; context 12.
- **Steps:**
  1. Record Model A (§5.2, 6 states, ILLUSTRATIVE example): IDLE → REQUESTED → LOADING → LOADED → PROCESSING → UNLOADING → IDLE, with the note that the actual state machine must come from the integrator's process specification.
  2. Record Model B (§9.1 contract states, 5 states, ILLUSTRATIVE sketch): idle, request_pending, loading, loaded, fault.
  3. Record Model C (§14.2 protocol table, 10 rows, ILLUSTRATIVE sequence): IDLE, REQUESTED, PERMITTED, LOADING, LOADED, PROCESSING, COMPLETE, UNLOADING, IDLE (again), FAULT.
  4. Record the ruling: NO canonical state machine exists. The three models are inconsistent with each other; none may be built from without a new decision (OQ-21, owned by Phase 4 contract work, not Phase 0).
  5. Record the related gaps: OQ-29 (door signal definition — admission vs precondition); OQ-22 (the 10-cycle deadline in §9.1 cannot be selected without a process specification and execution profile); the §14.1 reference-cell image is illustrative marketing material only, UNVERIFIED — no PLC/robot/CNC model, I/O list, or protocol may be derived from it (context 12).
  6. Record the initial scenario suite (§14.3, 10 scenarios, ILLUSTRATIVE) and the mutation list (§14.4) as illustrative inputs to Phase 4 (consumed by Phase 4 contracts/test spec and Phase 7 CNC suite), not as frozen test cases.
- **Deliverable / output:** `21_cnc_state_models.md`: three models, NO-canonical ruling, OQ-29/OQ-22 notes, image warning, scenario suite marked ILLUSTRATIVE.
- **Acceptance criteria / exit check:**
  - [ ] All three models are recorded with their state lists and ILLUSTRATIVE labels.
  - [ ] The NO-canonical ruling is stated.
  - [ ] OQ-29 and OQ-22 are recorded.
  - [ ] The §14.1 image is marked illustrative marketing material, UNVERIFIED.
  - [ ] No Phase 0 file presents any one model as canonical.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §§5.2, 9.1, 14.2 and context 12.
- **Risks / failure modes:** A Phase 4 contract schema built on Model B while the reference tests assume Model C. Mitigation: OQ-21 is a Phase 4 entry condition, carried in the handover (P0.33).

## P0.25 — Record the metric reconciliation gap (OQ-33) and the D_M zero-denominator rule gap (OQ-32)

- **Objective:** Prevent benchmark work from starting on two inconsistent metric sets with an undefined edge case.
- **Trace:** main.md §8; system_design §15.2; context 13 ("Metrics difference", "Formal metrics"); context 14 OQ-32, OQ-33
- **Inputs / prerequisites:** P0.06; main.md §8; system_design §15.2; context 13.
- **Steps:**
  1. Record main.md §8's seven metrics: test execution time; fault-detection recall; mutation score; change-impact precision; change-impact recall; analysis overhead; reproducibility.
  2. Record system_design §15.2's metrics: four formal metrics (test execution reduction R_T = 1 − T_selected/T_full; mutation detection retention D_M = M_detected-by-selected / M_detected-by-full; selection precision P_S = TP/(TP+FP); selection recall R_S = TP/(TP+FN)) plus seven additional measurements (change-impact analysis time; dependency-resolution coverage; unsupported-feature detection; false test omissions; test runtime overhead; repeatability across multiple executions; mutation detection across different change classes).
  3. Record OQ-33: the two sets are RECORDED, NOT EQUATED. Reconcile them before any benchmark subtask uses them — do not assume the seven main.md metrics map 1:1 onto the §15.2 set.
  4. Record the labelling rule for P_S/R_S (§15.2): labels must refer to an independently established set of tests considered relevant to each known change, not labels generated by our own selection engine.
  5. Record OQ-32: D_M has a zero denominator when the full suite detects zero mutants. Adopt an explicit reporting rule (undefined, 1.0, excluded, or other) before any benchmark reports D_M — do not divide by zero or silently drop the case.
  6. Record the comparison groups (§15.1): A full suite; B random selection; C dependency-based selection; D proposed Workcell CI selection (plus an optional optimised search-based selector using the 2023 PLC study as methodological reference).
  7. Record the success criteria (§15.4) as benchmark acceptance targets, not proofs: no missed impacted tests in the defined ground-truth revision set; no false PASS when execution or analysis is incomplete; reproducible test selection; explicitly documented unsupported constructs; demonstrated execution-time savings on at least some nontrivial test suites. Record explicitly: "The first requirement is a benchmark acceptance target, not a proof that the algorithm is safe for all industrial programs."
- **Deliverable / output:** `22_metrics.md`: both metric sets, OQ-33 reconciliation task, OQ-32 reporting-rule task, comparison groups, §15.4 targets with the not-a-proof qualifier.
- **Acceptance criteria / exit check:**
  - [ ] Both metric sets are recorded without equating them.
  - [ ] The P_S/R_S independent-labelling rule is stated.
  - [ ] OQ-32 is recorded as an open reporting-rule task.
  - [ ] The §15.4 targets carry the not-a-proof qualifier.
  - [ ] No Phase 0 file sets a numeric benchmark target (e.g. "70% faster") — §15.4 forbids arbitrary claims.
- **Owner role:** Principal engineering
- **Dependencies:** P0.06
- **Verification method:** Comparison against main.md §8, system_design §15 and context 13.
- **Risks / failure modes:** A benchmark report computing D_M = 0/0 as 100%; a "70% faster" target invented for the release. Mitigation: OQ-32/OQ-33 are entry conditions for benchmark work (Phase 8).

## P0.26 — Record the hash-algorithm gap (OQ-25) and the manifest-schema gap (OQ-26) as Phase 1/2 inputs

- **Objective:** Hand Phase 1 two named decisions instead of silent assumptions about evidence identity.
- **Trace:** system_design §11.1; system_design §11.2; system_design §13.2; context 10 ("FLAG — §11 hash algorithm UNSPECIFIED", OQ-25, OQ-26); context 14 OQ-25, OQ-26
- **Inputs / prerequisites:** P0.01; system_design §11; context 10.
- **Steps:**
  1. Record OQ-25: the design requires "cryptographic hashes" of the project, configuration, normalised model, and artifacts (§11.1–11.2) but never names the hash algorithm. Do not assume SHA-256 or any other algorithm. The algorithm must be named before Gate 1 (Phase 1 decision, P1.15).
  2. Record the hash-limit rule (§11.2): include cryptographic hashes of generated artifacts, but do not claim hashing alone proves correctness or provides a digitally signed chain of custody.
  3. Record OQ-26: the §11.1 manifest field list (project hash; configuration hash; normalised model hash; toolchain identity; runtime identity; backend version; contract hash; test-suite hash; selection algorithm version; clock profile; random seed; execution trace; result) is a minimum — the manifest JSON schema itself is not defined in the foundations. Phase 1 must define it (P1.16).
  4. Record the immutability rule (§11.1): the manifest should be immutable for each run; if the code or test definition changes, that is a different evidence record (ADR-008).
  5. Record the golden-trace rule (§11.4): a baseline comparison must not automatically approve an unexpected change (e.g. a revised program no longer generating `RobotLoadPermit` must not update the golden trace simply because the new execution differs — that requires an explicit engineering decision).
- **Deliverable / output:** `23_evidence_gaps.md`: OQ-25, hash-limit rule, OQ-26, immutability rule, golden-trace rule.
- **Acceptance criteria / exit check:**
  - [ ] OQ-25 and OQ-26 are recorded as open Phase 1 inputs.
  - [ ] No hash algorithm is assumed anywhere in Phase 0.
  - [ ] The hash-limit and golden-trace rules are stated.
  - [ ] All thirteen §11.1 manifest fields are listed.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §11 and context 10.
- **Risks / failure modes:** A Phase 1 schema that hard-codes SHA-256 without a decision, or a CI job that auto-updates golden traces. Mitigation: P1.15/P1.16 own these decisions explicitly.

## P0.27 — Record the module→crate gap (OQ-16) and the adapter-protocol versioning gap (OQ-17)

- **Objective:** Hand Phase 1 the two architecture gaps that block crate creation, instead of letting it invent a mapping.
- **Trace:** system_design §6.2; system_design §13.1; context 06 ("Module→crate gap", "Adapter protocol"); context 14 OQ-16, OQ-17
- **Inputs / prerequisites:** P0.01; system_design §§6.2, 13.1; context 06.
- **Steps:**
  1. Record OQ-16: §6.2 defines 13 modules (project-ingest, plc-frontends, project-model, change-engine, dependency-engine, contract-engine, test-catalog, selection-engine, execution-adapters, trace-engine, assertion-engine, evidence-engine, ci-integrations); §13.1 proposes 11 crates (wci-domain, wci-project, wci-normalize, wci-change, wci-dependency, wci-contract, wci-test-spec, wci-selection, wci-execution, wci-trace, wci-evidence). `assertion-engine` and `ci-integrations` have NO crate; project-ingest / plc-frontends / project-model collapse unclearly into wci-project / wci-normalize (and possibly wci-domain). No mapping is given in the foundations. Do not invent a mapping.
  2. Record that §13.1 is a proposed decomposition, "not a mandate to create every directory and crate immediately" — and that §6.2's modules "do not all need to become separate Rust crates immediately".
  3. Record OQ-17: JSON-RPC over stdio is proposed as the adapter protocol (§13.1), but the versioning policy for the adapter interface is not specified.
  4. Record the adapter-isolation rule (§13.1): vendor-specific integrations stay outside the Rust core (e.g. TIA Portal Openness has its own supported environment/API/version constraints; it should be an adapter process, not a dependency contaminating the core). Record the language table (§13.1): Rust core; Python or Rust for specialised PLC parsing/analysis adapters; C#/.NET for a Siemens Windows engineering integration if selected; YAML/JSON for tests and contracts; CLI/JSON/JUnit XML for CI. Record the stack-drift flag (context 06): main.md §7 lists Rust + Python + YAML/JSON + PLCopen XML + Beremiz + GitHub Actions + CLI-first; §13 adds JSON-RPC over stdio, SQLite, C#/.NET, GitLab/Jenkins — proposed, not frozen.
- **Deliverable / output:** `24_architecture_gaps.md`: OQ-16 table (13 modules vs 11 crates), OQ-17, adapter-isolation rule, language table, stack-drift flag.
- **Acceptance criteria / exit check:**
  - [ ] The 13-module and 11-crate lists are both recorded in full.
  - [ ] The two unmapped modules (assertion-engine, ci-integrations) are named.
  - [ ] No invented module→crate mapping appears.
  - [ ] OQ-17 is recorded as open.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01
- **Verification method:** Comparison against system_design §§6.2, 13.1 and context 06.
- **Risks / failure modes:** Phase 1 creating eleven crates on day one (including empty ones) or silently deciding assertion-engine lives inside wci-evidence. Mitigation: P1.04 owns the mapping decision explicitly.

## P0.28 — Record the remaining OQ items that have no other owning subtask

- **Objective:** Make sure no open question from the OQ-01–OQ-35 register is dropped because no subtask owned it.
- **Trace:** context 14 (OQ register); context 02 OQ-06/OQ-07; context 03 OQ-08/OQ-09/OQ-10; context 04 OQ-11/OQ-12/OQ-13; context 07 OQ-18/OQ-19; context 08 OQ-20; context 09 OQ-23/OQ-24; context 12 OQ-30; context 13 OQ-31; context 15 OQ-34/OQ-35
- **Inputs / prerequisites:** P0.01–P0.27; context 14.
- **Steps:**
  1. Verify each OQ-01–OQ-35 has an owning Phase 0 subtask or a named later-phase owner: OQ-01 P0.16; OQ-02/OQ-03 P0.21; OQ-04 P0.20; OQ-05 P0.04; OQ-06/OQ-27 P0.23; OQ-07/OQ-19 P0.28 (this subtask — confidence semantics, see step 2); OQ-08/OQ-09/OQ-10 P0.09; OQ-11 P0.05; OQ-12/OQ-13 recorded in step 3; OQ-14 P0.08; OQ-15 P0.07; OQ-16/OQ-17 P0.27; OQ-18 P0.28 (step 2); OQ-20/OQ-21/OQ-22 P0.24; OQ-23 P0.17; OQ-24 recorded in step 4; OQ-25/OQ-26 P0.26; OQ-28 P0.23; OQ-29 P0.24; OQ-30 recorded in step 5; OQ-31 recorded in step 5; OQ-32/OQ-33 P0.25; OQ-34/OQ-35 recorded in step 6.
  2. Record OQ-07/OQ-19 (confidence semantics): §7.2's edge `confidence: exact` has no defined meaning for non-`exact` values; `confidence` "must not be treated as a mathematical guarantee. The important distinction is between supported, resolved relationships and unknown relationships." Record as open; Phase 2 must define the scale or drop the field (P2.17). Record OQ-18 (analysis versioning): §7.2's `analysis_version: 0.1` conflates product version with analysis version; the analysis version needs its own versioning scheme (Phase 1 decision, P1.24).
  3. Record OQ-12 (Visual Components tier boundaries post-v5.1 — confirm before promising any integration path) and OQ-13 (TcUnit / PLCverif / iec-checker latest versions UNVERIFIED — pin only after a primary-source check at implementation time; TcUnit-Runner repo is ARCHIVED, so the Jenkins/Azure DevOps runner is unmaintained upstream — pin a known-good release or plan an alternative before relying on it). Both are Phase 2 spike inputs (P2.05, P2.06).
  4. Record OQ-24 (coverage source varies by runtime — the `coverage` capability cannot be assumed present) as a Phase 3+ input: no coverage claim may be made until the chosen backend's capability is measured.
  5. Record OQ-30 (authorised representative PLC project for CNC tending — Gate 0 requires it; see P0.19 item 2) and OQ-31 (who creates the controlled revision-pair benchmark corpus — unassigned; owner to be named at the exit gate) as open.
  6. Record OQ-34 (bibliography repair: resolve the 17 distinct orphan marker strings and the §19/§20 mismatch in a future foundations revision — owners only) and OQ-35 (diagram recovery: the §6.1/§8.2 originals are unrecoverable from the CSS blobs; any future "original" diagram must be re-derived from prose and labelled as such, or redrawn as a new decision). Both are foundations-owner items, not ledger work — the ledger must not "fix" the foundations.
- **Deliverable / output:** `25_oq_coverage.md`: OQ-01–OQ-35 coverage table (each ID → owning subtask or later-phase owner), plus the OQ-07/OQ-18/OQ-12/OQ-13/OQ-24/OQ-30/OQ-31/OQ-34/OQ-35 records above.
- **Acceptance criteria / exit check:**
  - [ ] Every OQ-01–OQ-35 appears exactly once in the coverage table with an owner.
  - [ ] OQ-34/OQ-35 are marked foundations-owner items, not ledger work.
  - [ ] No OQ is recorded as resolved by this phase.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01–P0.27
- **Verification method:** Coverage check against the context 14 register (35 rows).
- **Risks / failure modes:** An OQ silently dropped because it had no natural subtask home. Mitigation: this subtask exists precisely to catch orphans.

## P0.29 — Record the foundations-audit findings (diagrams, headings, orphan markers) as owner items

- **Objective:** Preserve the context audit's findings about the foundations themselves without editing the foundations.
- **Trace:** context 15 ("Sources and provenance"); context 14 OQ-34, OQ-35
- **Inputs / prerequisites:** P0.28; context 15.
- **Steps:**
  1. Record that system_design §6.1 and §8.2 diagrams are destroyed artefacts (single-line ChatGPT Mermaid CSS blobs, node labels but no edges) and that the context reconstructions are RECONSTRUCTED FROM PROSE — edges and group membership are the reconstructor's inference, not recovered content (context 06/07; OQ-35).
  2. Record that main.md has no §1 heading (its sections run §2–§12 plus unnumbered headings) — traces must never cite "main.md §1".
  3. Record that 17 distinct orphan marker strings exist in the foundations (context 15 inventory) and the §19/§20 link mismatch — foundations-owner repair items (OQ-34).
  4. Record the rule: the ledger adds files only; it does not edit `docs/foundations/*`, does not rename or renumber foundation sections, and does not silently fix foundation errors. A foundation error is recorded and escalated, never patched in place.
- **Deliverable / output:** `26_foundations_audit.md`: destroyed-diagram note, missing-§1 note, orphan-marker count, no-edit rule.
- **Acceptance criteria / exit check:**
  - [ ] Both destroyed diagrams are recorded as reconstructed-from-prose, not recovered.
  - [ ] The "no main.md §1" rule is stated.
  - [ ] The no-edit rule is stated.
  - [ ] No Phase 0 file edits or renumbers a foundation section.
- **Owner role:** Principal engineering
- **Dependencies:** P0.28
- **Verification method:** Comparison against context 15; check no foundation file was modified (`git status` / file timestamps).
- **Risks / failure modes:** A later agent "fixing" a foundation heading and breaking every trace. Mitigation: the no-edit rule is in the exit-gate audit (P0.32).

## P0.30 — Run the research cut-off check and record post-cut-off changes

- **Objective:** Verify that nothing changed after the 28 Nov 2026 cut-off invalidates a Phase 0 freeze decision, and record what must be re-checked.
- **Trace:** context README ("Research / verification cut-off: 28 November 2026"); context 03 OQ-10; `RESEARCH.md`
- **Inputs / prerequisites:** P0.09; `RESEARCH.md` (this phase).
- **Steps:**
  1. Re-verify each versioned claim in `RESEARCH.md` against its primary source on the check date and record the outcome per claim (Rust 1.100.1, SQLite 3.54.1, rusqlite, RuSTy 1.0.5, matiec, Beremiz 1.6.2, iec-checker, PLCverif, PLCopen XML parsers, Cargo workspaces, jsonrpc-core status).
  2. Record the two after-cut-off events to re-check at the next gate: NIST SP 800-82 Rev. 4 comment period closes 30 Nov 2026 (two days after the cut-off — status must be re-checked); any Rust release after 1.100.1.
  3. Record that no Phase 0 freeze decision is invalidated by a post-cut-off change found in this check — or, if one is, name it and the affected subtask.
  4. Record the standing rule: versions move; re-verify before acting on a versioned claim (context README).
- **Deliverable / output:** `RESEARCH.md` §Cut-off check: per-claim re-verification table, post-cut-off watch list, invalidation statement.
- **Acceptance criteria / exit check:**
  - [ ] Every versioned claim in `RESEARCH.md` has a re-verification outcome.
  - [ ] The Rev. 4 re-check is on the watch list with its 30 Nov 2026 date.
  - [ ] The invalidation statement names zero invalidated decisions, or names each one.
- **Owner role:** Principal engineering
- **Dependencies:** P0.09; `RESEARCH.md`
- **Verification method:** Re-run the `RESEARCH.md` primary-source checks; compare dates.
- **Risks / failure modes:** A version pinned in Phase 1 that moved between the ledger build and the build. Mitigation: Phase 1 re-verifies versions at build time (P1.03, P1.14).

## P0.31 — Run the foundations cross-check (main.md vs system_design conflicts register)

- **Objective:** Produce the single conflict register so later phases never silently pick one foundation over the other.
- **Trace:** context README ("Sources of truth, in order"); context 01, 04, 05, 06, 10 (difference flags)
- **Inputs / prerequisites:** P0.01–P0.30; system_design; main.md; context files.
- **Steps:**
  1. Record the source-of-truth order: (1) system_design §§1–20 — wins on any conflict; (2) main.md §§2–12; (3) primary sources cited in context files 03/04/05/15; (4) docs/context/ — working context only, never authoritative over 1–3.
  2. Record each known conflict/difference: OQ-01 (ST+Beremiz+CNC recommended vs reopened); OQ-02 (schedule); OQ-03 (roadmap gap); OQ-04 (licence); SIMIT "regression workflows" wording (main.md §5 and §3.1); competitive lists (Visual Components/iPhysics in main.md §5, omitted from §3.1); research base (TUM/LLM studies in main.md §2, absent from §19); ISSRE figure rounding (main.md §2 vs §3.2); stack drift (main.md §7 vs §13.1); metric sets (main.md §8 vs §15.2); go/no-go gate (main.md §12, absent from §16); "CellGuard" stale reference (main.md §3).
  3. For each, record the ruling (which source wins, or OPEN with the resolution owner). Where system_design wins, say so; where the item is OPEN, say so — never silently resolve.
- **Deliverable / output:** `27_foundations_crosscheck.md`: source-of-truth order + conflict register with a ruling per row.
- **Acceptance criteria / exit check:**
  - [ ] The source-of-truth order is stated with system_design first.
  - [ ] All twelve conflicts/differences above appear with a ruling.
  - [ ] No row is silently resolved in favour of main.md where system_design governs.
- **Owner role:** Principal engineering
- **Dependencies:** P0.01–P0.30
- **Verification method:** Comparison against the context difference flags; spot-check each ruling against the cited sections.
- **Risks / failure modes:** A later phase implementing main.md §11 as a freeze because the conflict was never registered. Mitigation: the register is the first document in the Phase 1 handover pack (P0.33).

## P0.32 — Hold the Phase 0 exit-gate review (Gate 0 entry)

- **Objective:** Hold the review that authorises Phase 1, with the go/no-go evidence as its first agenda item.
- **Trace:** system_design §16 Gate 0; main.md §12; context 14 (Gates 0–5)
- **Inputs / prerequisites:** P0.01–P0.31; all Phase 0 deliverables.
- **Steps:**
  1. Convene engineering, product, and principal-engineering reviewers (names to be recorded at the meeting — not invented here).
  2. Agenda item 1: the main.md §12 go/no-go evidence (P0.19) — record the status of each of the five items and whether the stop condition triggers.
  3. Agenda item 2: the OQ-01 contradiction and the spike plan (P0.16, P0.17) — confirm Gate 0 will run spikes A/B/C before any backend freeze.
  4. Agenda item 3: licence UNDECIDED (P0.20) and name/trademark task (P0.04) — confirm no publication until decided.
  5. Agenda item 4: anti-scope audit — verify no code was written, no decision was recorded as made, no safety/certification claim was introduced, `docs/foundations/*` and `docs/context/*` are untouched, and nothing was committed or pushed.
  6. Record the outcome (pass / pass with conditions / fail) with conditions or blocking items, and any dissent. If the gate fails, record what must change before Phase 1 starts.
- **Deliverable / output:** `28_exit_gate_review.md`: attendees, agenda outcomes, gate outcome, conditions/blockers, dissent.
- **Acceptance criteria / exit check:**
  - [ ] The review was held with the three reviewer groups present (or recorded delegates).
  - [ ] All five go/no-go items have a recorded status; the stop condition has a recorded verdict.
  - [ ] The gate outcome (pass / pass with conditions / fail) is recorded with conditions or blockers.
  - [ ] The anti-scope audit passed: no code, no decided decisions, no safety claims, foundations/context untouched, nothing committed/pushed.
- **Owner role:** Principal engineering (gate chair)
- **Dependencies:** P0.01–P0.31
- **Verification method:** Inspect the review record; verify repo state (`git status` output attached to the record).
- **Risks / failure modes:** Phase 1 starting without the gate (the most expensive failure mode in this ledger — it would build on undecided foundations). Mitigation: Phase 1's first subtask (P1.30) re-checks the gate outcome before proceeding.

## P0.33 — Hand over to Phase 1 (Rust foundation + repo)

- **Objective:** Deliver a handover pack that lets Phase 1 start without re-reading the foundations, and without inheriting any undecided item as decided.
- **Trace:** system_design §16 Gate 0 → Gate 1; `CONTEXT.md` (this phase)
- **Inputs / prerequisites:** P0.32; all Phase 0 deliverables.
- **Steps:**
  1. List every Phase 0 deliverable with location and status (frozen / proposed / open).
  2. List the open items Phase 1 inherits, in priority order: OQ-01 (ST/Beremiz/CNC contradiction); OQ-16 (module→crate mapping, P1.04); OQ-17 (adapter protocol versioning, P1.12–P1.13); OQ-18 (analysis versioning, P1.24); OQ-25 (hash algorithm, P1.15); OQ-26 (manifest schema, P1.16); licence UNDECIDED (P1.20); trademark verification (P0.04); Gate 0 spikes not yet run (P0.17); go/no-go items not yet evidenced (P0.19).
  3. State the Phase 1 entry condition: the P0.32 gate outcome is pass or pass-with-conditions, and every condition is listed here with its owner.
  4. State what Phase 1 must NOT do: no PLC parsing implementation, no change/dependency algorithm, no execution adapter, no test execution (those are Phases 2+); no crate created without the P1.04 mapping decision; no jsonrpc-core adoption (see Phase 1 `RESEARCH.md` — the crate is unmaintained).
- **Deliverable / output:** `29_handover_pack.md`: deliverable index, inherited open items, Phase 1 entry condition, must-not list.
- **Acceptance criteria / exit check:**
  - [ ] Every Phase 0 deliverable is listed with location and status.
  - [ ] All ten inherited open items above are listed.
  - [ ] The Phase 1 entry condition names the P0.32 gate outcome.
  - [ ] The must-not list is present.
- **Owner role:** Principal engineering
- **Dependencies:** P0.32
- **Verification method:** Cross-check the pack against `CHECKLIST.md` and the Phase 1 `CONTEXT.md` "Prior-phase outputs consumed" section.
- **Risks / failure modes:** An open item dropped in handover and rediscovered mid-Phase-1 as a blocking surprise. Mitigation: the pack is verified against the OQ coverage table (P0.28).
