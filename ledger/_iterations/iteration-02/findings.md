# Workcell CI Ledger v2 — Independent Review, Iteration 02: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
against `docs/foundations/main.md`, `docs/foundations/system_design.md`, and
`docs/context/` v5 (README + 01–15 + `_review/FINALIZATION.md`).
Prior round verified item by item: `_iterations/iteration-01/findings.md` (18 findings)
and `_iterations/iteration-01/patch-log.md` (the patcher's claims for all 18, plus five
extra dependency breaks the patcher says it found).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The v2 patch is real work, honestly done in most places: **16 of the 18
iteration-01 findings are fully fixed as claimed**, the counts reconcile exactly
(356 subtasks, 1,533 acceptance boxes, 367 checklist boxes, all unchecked), the
dependency graph over `Dependencies:` lines is acyclic with zero dangling refs
and zero cross-phase forward edges, and the H-01/H-02 invented §7.2 vocabulary,
the H-03 Gate 2 placeholder rule, the H-04 Gate 5 ownership ruling, and the
H-05 Phase 8/9 reuse rule all check out verbatim against the files. But it is
not ready to be finalized: **one new cycle survives in the Inputs-level graph
(P10.23 ↔ P10.28)** — the external review (a Gate 5 element) needs a
"P10.28 draft" package that no subtask defines, while P10.28 cannot be
assembled until P10.23 is done. The patcher's "CYCLES: none" claim was true
only for the `Dependencies:` lines its script parsed; it never checked
`Inputs:` lines, so this loop evaded it — the same shape of defect as the
P8.27↔P8.28 circle the v2 patch itself fixed by splitting draft from final.
That one High finding must be fixed and re-reviewed before finalization.

## Counts by severity

| Severity | Count |
|---|---|
| Critical (would make a release decision unsafe) | 0 |
| High (a claim a subtask would act on, or a missing proof for a gate) | 1 |
| Medium (stale detail a re-verify rule would catch) | 0 |
| Low (precision polish or already-flagged open verification) | 4 |
| **Total** | **5** |

Severity per `README.md`: Critical = would make a release decision unsafe;
High = a claim a subtask would act on, or a missing proof for a gate;
Medium = stale detail a re-verify rule would catch;
Low = precision polish or an already-flagged open verification.

## Iteration-01 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| H-01 | P2.16 invents §7.2 node types | **FIXED** | `ledger_phase_2.md` P2.16 trace/step 1/acceptance list the §7.2 nine verbatim (checked against `system_design.md` §7.2 lines 593+); CHECKLIST box spells all nine. Grep for `ProgramUnit`/`INSTANTIATES`/`USES_TYPE`/`SCHEDULED_IN`/`BOUND_TO`/`DEPENDS_ON` over the ledger (excl. `_iterations/`): 0 hits. |
| H-02 | P2.17 invents §7.2 relations | **FIXED** | P2.17 trace/step 1/acceptance list the §7.2 eight verbatim (Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts); CHECKLIST box spells all eight. Same 0-hit grep as H-01. |
| H-03 | P3.10 circular on Phase 4 | **FIXED** | P3.10 Dependencies now `P3.04` only; Inputs say P4.01/P4.11 "are NOT dependencies"; step 5 + acceptance boxes 1/3 label every edge PLACEHOLDER with mandatory re-execution; P4.01 step 5 and P4.11 step 5 record the trigger; MASTER §2 Gate 2 amended; `PLACEHOLDER` appears in all patched locations (P3 ledger/PLAN/CONTEXT/CHECKLIST, P4 ledger, MASTER). |
| H-04 | Gate 5 split; P8.32 "no Phase 9" | **FIXED** | P8.32 retitled/rewritten: hands to Phase 9, "Gate 5 is NOT closed here". Owner named in MASTER §1/§2, Phase 8 header + CHECKLIST ("Phase 8 executes… Phase 10 re-verifies and verdicts"). P10.02 rewritten as the Gate 5 re-verification plan (deps P10.01; P8.33; P9.29). Grep `no Phase 9` (case-insensitive, excl. `_iterations/`): 1 hit, the legitimate P9.32 acceptance box ("No Phase 9 output is described as final…"). |
| H-05 | Phases 8/9 rebuild benchmark core | **FIXED** | Both directions present: P8.18/P8.19/P8.21/P8.23 each carry a reuse-rule step + deliverable line naming P9.11/P9.12/P9.14/P9.15; P9.11–P9.15 titles/dependencies name P8.18/P8.19/P8.20/P8.21/P8.23; P9.15 deliverable is "extending P8.21 corpus v1", no longer "Corpus v1"; P9.29 states it "does not re-run the Gate 5 evaluation". One owner per product holds. |
| M-01 | rusqlite 0.43.0 "no confirmed date" | **FIXED** | All five listed places now state 0.43.0 published 2026-11-15 (crates.io, confirmed iteration-01) and record the decision: pin stays 0.42.0 (unevaluated at cut-off); P1.14 re-verifies at execution time. No-date-claim grep: 0 hits. I re-confirmed 0.43.0 / 2026-11-15 against the crates.io API myself (see log). The P1 RESEARCH:65 serde_json analogy was deliberately left unchanged, as the patch log says — it describes the error of pinning on a sighting alone and remains true. |
| M-02 | Phase 3 CHECKLIST bundles P3.05–P3.10 | **FIXED** | Phase 3 CHECKLIST now 33 boxes; lines 17–22 are six individual boxes (P3.05 data, P3.06 control, P3.07 call graph, P3.08 task/scheduling, P3.09 I/O mapping, P3.10 contract/test edges with the PLACEHOLDER note). Every P3.01–P3.32 subtask is named in the checklist (verified by script for all 11 phases). |
| M-03 | ID order ≠ work order; P8.27↔P8.28 circle | **PARTIALLY FIXED** | Dependencies graph: **0 cycles, 0 dangling, 0 cross-phase forward edges, 18 forward same-phase edges, every one with a `Sequencing (v2, M-03)` note** (30 notes total, as claimed). P8.27↔P8.28 split works (P8.28 draft, deps P8.01–P8.26; new P8.33 final, deps P8.27, P8.28; P8.32 deps P8.33). All five extra pairs the patcher found are now one-directional (P8.13→P8.14, P8.21→P8.23, P9.12→P9.13, P4.05→P4.18, P10.23→P10.09 — each verified). **Residual:** README rule 3 still states the v1 counts ("20 forward dependencies plus 5 unlisted mutual-dependency pairs") — see new finding L-02 below. The Inputs-level cycle P10.23↔P10.28 is a separate new finding (H-01 below), not one of M-03's listed items. |
| L-01 | Dantas Zenodo v1.5.2 UNVERIFIED | **FIXED** | R-P9-02, R-P10-05, Phase 8 RESEARCH §6–§7, Phase 0 RESEARCH all now VERIFIED with record 24573176 / DOI 10.5281/zenodo.24573176, published 2026-11-27, 117/186. Grep `v1.5.2.*UNVERIFIED` / `UNVERIFIED.*v1.5.2`: 0 hits. I re-confirmed the record via the Zenodo API myself (see log). |
| L-02 | Beremiz v1.6.2 date unconfirmed | **PARTIALLY FIXED** | P0 RESEARCH §3/§9/§10 and P2 RESEARCH §4/§11 corrected to VERIFIED (v1.6.2 published 2026-11-08, GitHub releases API); P2.28 carries no re-verification task. **Residual:** the stale "not independently verified" claim survives in two places the patcher's evidence grep did not cover — see new finding L-01 below. |
| L-03 | P5.20 "seven criteria"; §17 has eight | **FIXED** | P5.20 title, objective, step 1 all say "eight criteria". Remaining "seven criteria" hits are the legitimate P5 RESEARCH §3 prohibition and P2.29/P2 CHECKLIST's unrelated "seven Gate 1 criteria". |
| L-04 | P6.02/P6.27 lack Deliverable | **FIXED** | Script check over all 356 subtask blocks: **0 subtasks lack a `Deliverable` line**. (Note: Phases 6–8 use the label "Foundation trace" instead of "Trace" — a label variant, not a missing field; every subtask carries a trace in substance.) |
| L-05 | P0.28 attributes OQ-07/OQ-19/OQ-18 to "P0.29" | **FIXED** | P0.28 step 1 now reads "OQ-07/OQ-19 P0.28 (this subtask…)" and "OQ-18 P0.28 (step 2)". |
| L-06 | P0.24 routes OQ-21/scenarios to "Phase 3" | **FIXED** | P0.24 step 4 ("owned by Phase 4 contract work"), step 6 ("illustrative inputs to Phase 4"), risk line ("OQ-21 is a Phase 4 entry condition"). 0 "Phase 3" hits remain in the P0.24 block. |
| L-07 | P9.32 title parenthetical | **FIXED** | Title now "Handover to Phase 10 (pilot verification + release hardening)". |
| L-08 | Phase 8 RESEARCH §5 SIMIT "regression workflows" | **FIXED** | §5 Product row now reads "…controller coupling (per the foundations; 'regression workflows' wording NOT restored — see OQ-11)". Remaining "regression workflows" hits are all prohibitions, negations, or OQ-11 flags — none asserts it as a capability. |
| L-09 | P2.16 step 4 cites P2.18 for supported subset | **FIXED** | P2.16 step 4 and acceptance box 4 now cite P2.19 ("Report unsupported constructs explicitly"). P2.17 step 4's "(P2.18)" is correct (provenance/confidence) and was rightly left unchanged. |
| L-10 | TIA links point at v20 docs for V21 | **FIXED** | 0 `v20/tia-portal-test-suite` hits; 5 `v21/tia-portal-test-suite` occurrences (2 each in P3/P4 RESEARCH, 1 in P5 RESEARCH — the third link the patcher found). I opened both v21 pages myself: system test is Arrange–Wait–Assert via OPC UA; application test is Arrange–Act–Assert (AAA) with PLCSIM Advanced — the ledger's distinction is correct against v21, not only v20. |

**Iteration-01 tally: 16 FIXED, 2 PARTIALLY FIXED (M-03, L-02), 0 NOT FIXED.**

---

## Verified-and-passed (so the findings below are read in proportion)

- **Counts:** 356 subtasks by `## P<N>.<nn>` headings — 33/32/33/32/32/32/32/33/33/32/32,
  exactly as claimed; sequences complete per phase, no duplicates, no gaps.
  Acceptance checkboxes in phase ledgers: **1,533, all `- [ ]`, 0 `- [x]`**
  (the single `- [x]` in the tree is `README.md:63`, documentation of the
  convention, not a checked box). CHECKLIST boxes total **367**
  (33/32/33/33/34/34/34/34/34/33/33); grand total **1,900**. MASTER and README
  counts match the files; the only "1,528"/"355" mentions are labelled v1
  history notes.
- **Subtask template:** all 356 subtasks carry objective, trace (labelled
  `Trace:` or `Foundation trace:`), inputs, steps, deliverable, acceptance
  criteria, owner, dependencies, verification, risks — script-checked, 0 missing.
- **Dependency graph (`Dependencies:` lines only):** 0 cycles, 0 dangling refs,
  0 cross-phase forward edges, 18 forward same-phase edges, each with a
  sequencing note. The P8.27↔P8.28 split is coherent (P8.28 draft 4 boxes,
  P8.33 final 5 boxes; P8 ledger 138 boxes = v1 133 + 5).
- **Inputs lines:** every Inputs-line forward/cross-phase reference was checked
  individually. All are either in the subtask's Dependencies, labelled as a
  cross-reference (not a dependency), or covered by the H-03 placeholder rule —
  **except P10.23→P10.28** (finding H-01 below). No dangling Inputs refs.
- **Traces:** 747 `system_design §` refs + 331 `main.md §` refs extracted; all
  section numbers resolve to real headings. The only `main.md §1` mentions (6)
  are correct negative examples stating that no §1 exists. P2.16/P2.17
  re-checked verbatim against §7.2 text.
- **CHECKLIST mapping:** every subtask in every phase is named in its phase
  CHECKLIST (script-checked). The 11 extra boxes (P3:1, P4:2, P5:2, P6:2, P7:1,
  P8:1, P9:1, P10:1) are exit-gate-review items, not missing subtask boxes.
- **Hard rules:** no safety/certification claim, no CellGuard use except the
  prohibition itself (27 hits, all prohibition/negation/stale-quote contexts),
  no universal vendor-neutrality claim, no reduced-time-proves-safe claim, no
  unqualified PASS (every hit is a prohibition, a negation, or a scoped
  definition; the P9.31/P10.31 "verdict PASS" is a gate verdict conditioned on
  all checklist items evidenced, not a test-run PASS). No "70% faster" target
  anywhere except as a prohibited example. `UNVERIFIED` (66 occurrences in
  RESEARCH.md, 56 lines in phase ledgers) labels open items as open in every
  case sampled; nothing UNVERIFIED is presented as fact.
- **Research re-verified (see iteration-log.md for URLs/statuses):** Dantas
  Zenodo v1.5.2 (record 24573176, 2026-11-27, DOI resolves 200), rusqlite
  0.43.0 (2026-11-15, crates.io) with the 0.42.0 pin decision intact, Beremiz
  v1.6.2 (2026-11-08, GitHub releases), TIA Test Suite v21 system-test and
  application-test pages (both resolve; pattern distinction confirmed).
- **Gaps checked and NOT found:** go/no-go five items (P10.05–P10.09 + verdict
  P10.10 with stop condition first); Gate 0 spikes A/B/C (P0.17, P5.17–P5.21);
  §15.4 five aims (P10.03, all five with evidence + three questions + caveat);
  ADR-001–012 and OQ-01–OQ-35 all mentioned; licence UNDECIDED (OQ-04);
  handover subtask as last subtask of every phase (P8.32 now hands to Phase 9).
  Iteration-01 files (`findings.md`, `iteration-log.md`) unedited by the patch
  (mtimes pre-date the patch-log; no v2/patch markers). No `FINALIZATION.md`
  exists, correctly.

---

## HIGH

### H-01 (it-02) — P10.23 ↔ P10.28: Inputs-level cycle; the "P10.28 draft" no subtask defines

- **Files:**
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:542`
    (`## P10.23 — Execute the external engineering review…`, line 538; Inputs line 542)
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:653`
    (`## P10.28 — Assemble the v0.1.0-rc evidence package`; Dependencies line 672)
- **What is wrong:** P10.23's Inputs list "the RC evidence package
  **(P10.28 draft)**" — the external reviewers must be given the evidence
  package, and step 2 hands them "the evidence package" along with the
  benchmark report, the §15.4 assessment, the verdict and the audits. But
  P10.28's Dependencies are `P10.01–P10.27` — which **include P10.23** — and
  its step 1 assembles "external review (P10.23)" as a package component.
  So P10.23 cannot run until a P10.28 draft exists, and P10.28 cannot be
  assembled until P10.23 is done. Neither subtask has a sequencing note, and
  P10.23's Dependencies (`P10.09; P10.01–P10.22`) do **not** include P10.28,
  so the cycle is invisible to a Dependencies-only graph check. Worse, the
  "P10.28 draft" appears **exactly once in the whole ledger** — in P10.23's
  Inputs line. No subtask defines a draft stage for P10.28, so the artefact
  P10.23 needs does not exist as a defined work product at all.
- **Why it matters:** this is the same defect shape as the P8.27↔P8.28 circle
  iteration-01 flagged and the v2 patch fixed by splitting draft (P8.28) from
  final (P8.33) — except here it sits on the final gate artefacts: the Gate 5
  external review (§16) and the v0.1.0-rc evidence package cannot be executed
  as written. The patch log's verification claim — "dependency-graph script
  … **CYCLES: none**" — is false for the Inputs-level graph, because the
  script parsed `Dependencies:` lines only. The Dependencies graph is acyclic;
  the execution graph (Dependencies + Inputs prerequisites) is not.
- **Fix:** apply the same split the v2 patch used for P8.28/P8.33: define a
  P10.28 draft (pre-review package, depending on P10.01–P10.22 only) that
  P10.23 reviews, and a final P10.28 assembly that incorporates P10.23 — or
  remove "(P10.28 draft)" from P10.23's Inputs and have the reviewers work
  from the P10.01–P10.22 outputs + P9.29 directly. Either way, add a
  sequencing note to both subtasks and re-run the cycle check over
  Dependencies **and** Inputs lines.

---

## LOW

### L-01 (it-02) — L-02 residual: Beremiz "not independently verified" survives in two places the patcher's grep missed

- **Files:**
  - `ledger/phase-01-rust-foundation/RESEARCH.md:96` (§8, UNVERIFIED list:
    "Beremiz 1.6.2 upstream release date (corroborated via downstream build,
    not independently verified)")
  - `ledger/phase-02-project-ingestion/CONTEXT.md:100` (open item 7:
    "Beremiz 1.6.2 upstream release date: corroborated via a downstream build,
    not independently verified — re-verify if Beremiz is used as a fixture
    source (P2.28)")
- **What is wrong:** both statements are now false — the date (2026-11-08) was
  confirmed via the GitHub releases API in iteration-01, I re-confirmed it
  myself in this review, and the P0/P2 RESEARCH files were corrected. The
  patch log's evidence for L-02 was a grep scoped to
  `ledger/phase-0*/RESEARCH.md ledger/phase-02*/RESEARCH.md` only, which is
  why these two survived: one is in a Phase 1 RESEARCH file, the other in a
  Phase 2 CONTEXT file. The P2 CONTEXT item also instructs a re-verification
  for P2.28 that the patch log says was closed (P2.28 itself carries no such
  task — verified).
- **Fix:** correct both lines to VERIFIED (v1.6.2 published 2026-11-08, GitHub
  releases API, iteration-01) and delete the P2.28 re-verify instruction.
  Future patch evidence greps should cover all five file kinds, not a subset.

### L-02 (it-02) — README rule 3 still states the v1 dependency counts (M-03 residual)

- **File:** `ledger/README.md:86` (rule 3: "v2 (M-03): 20 forward dependencies
  plus 5 unlisted mutual-dependency pairs are recorded with per-subtask
  sequencing notes; the Dependencies line governs, not the ID number.")
- **What is wrong:** in v2 there are **18** forward same-phase edges (verified
  by my script), **0** cross-phase forward edges, and **0** mutual-dependency
  pairs — the 5 pairs were broken and the P3.10→P4.01/P4.11 edges removed.
  The sentence describes the v1 problem, not the v2 state, in the how-to rule
  a worker follows. The operative instruction ("the Dependencies line governs")
  is correct and all 18 edges do have sequencing notes, so nothing changes
  action — but the counts are wrong.
- **Fix:** rewrite as "v2 (M-03): 18 forward dependencies are recorded with
  per-subtask sequencing notes (no mutual-dependency pairs remain); the
  Dependencies line governs, not the ID number."

### L-03 (it-02) — MASTER status line and §3 still say "v1"

- **Files:**
  - `ledger/MASTER_LEDGER.md:3` ("> **Status: v1 — NOT FINALIZED. Under
    independent review.**")
  - `ledger/MASTER_LEDGER.md:53` (§3: "Until then it is v1 under review,
    however many findings have been patched.")
- **What is wrong:** the ledger is v2 — the patch line directly under the
  status line says so, and the patch log claims "MASTER_LEDGER.md … updated
  to the v2 counts (status line, …)". The status line itself was not updated,
  so the first line of the master tracker contradicts the second. §3's "v1"
  is the same staleness.
- **Fix:** change the status line to "v2 — NOT FINALIZED" and §3 to "it is
  v2 under review" (or version-neutral wording).

### L-04 (it-02) — Phase 8 ledger header still gives the range P8.01…P8.32

- **File:** `ledger/phase-08-multiple-backends-level-3/ledger_phase_8.md:14`
  ("Every subtask has an ID (`P8.01`…`P8.32`)…")
- **What is wrong:** Phase 8 now has 33 subtasks (P8.33 added in v2). The
  header range was not updated when P8.33 was added. The Phase 8 PLAN,
  CONTEXT and CHECKLIST all correctly use P8.33 (verified), so this is the
  only stale range — but it is the header every Phase 8 implementer reads first.
- **Fix:** change to (`P8.01`…`P8.33`).

---

## What a re-review must confirm

1. H-01 (it-02) resolved: P10.23↔P10.28 loop broken (draft/final split or
   Inputs correction), sequencing notes on both subtasks, and the cycle check
   re-run over Dependencies **and** Inputs lines with zero cycles.
2. L-01 (it-02) applied: both Beremiz stale lines corrected to VERIFIED.
3. L-02 (it-02) applied: README rule 3 counts corrected to 18 forward, 0 pairs.
4. L-03 (it-02) applied: MASTER status line and §3 say v2.
5. L-04 (it-02) applied: Phase 8 header range reads P8.01…P8.33.
