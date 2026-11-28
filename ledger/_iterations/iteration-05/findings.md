# Workcell CI Ledger v5 — Independent Review, Iteration 05: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
against `docs/foundations/main.md`, `docs/foundations/system_design.md`, and
`docs/context/` v5 (README + 01–15 + `_review/FINALIZATION.md`).
Prior round verified item by item: `_iterations/iteration-04/findings.md` (2 findings)
and `_iterations/iteration-04/patch-log.md` (the patcher's claims for both) — and the
patcher's verification script `/tmp/verify-v5.py` was not present on this machine and
was not relied on: every count and graph result below was re-derived with my own
scripts (see `iteration-log.md`), written fresh for this review.
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The v5 patch is real, honest work: **both iteration-04 findings are fully fixed as
claimed**. P9.31 and P10.31 no longer claim the whole CHECKLIST is complete — step 1,
deliverable, acceptance box 1, the step-5 PASS condition, the CHECKLIST boxes, and
README rule 4 are all scoped to every item except the handover box, the handover
subtasks evidence their own boxes as a new step 6, and no dependency cycle was
introduced. The headline checkbox counts are now the true line-start counts
(1,516 / 360 / 1,876) with the corrected history and method, and a fresh line-start
re-count reproduces them exactly. But it is not ready to be finalized: one new Low
finding survives. The v5 patch's own mechanism for closing the exit-gate loop — the
handover subtask evidencing its own CHECKLIST box as its final act (P9.32 step 6 /
P10.32 step 6) — has no acceptance box and no verification-method line asserting it,
so a worker can tick every acceptance box of the handover subtask without doing the
step the whole M-01 fix depends on. No false PASS is possible from it (the CHECKLIST
handover box itself stays visibly unchecked, and MASTER §3 still requires it evidenced
before a phase is done), so it is Low, not Medium — but a fresh review must return
zero findings before finalization, and this is one finding.

## Counts by severity

| Severity | Count |
|---|---|
| Critical (would make a release decision unsafe) | 0 |
| High (a claim a subtask would act on, or a missing proof for a gate) | 0 |
| Medium (stale detail a re-verify rule would catch, or a wrong declaration on a gate subtask) | 0 |
| Low (precision polish or an already-flagged open verification) | 1 |
| **Total** | **1** |

Severity per `README.md`: Critical = would make a release decision unsafe;
High = a claim a subtask would act on, or a missing proof for a gate;
Medium = stale detail a re-verify rule would catch;
Low = precision polish or an already-flagged open verification.

## Iteration-04 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| M-01 | P9.31/P10.31 claim whole-CHECKLIST completion | **FIXED** | P9.31 step 1 (`ledger_phase_9.md:728`) now reads "Complete CHECKLIST.md with evidence per item, except the handover box (P9.32), which the handover subtask evidences after the gate"; deliverable (`:733`) "Completed CHECKLIST.md (every item except the handover box, which P9.32 evidences)"; acceptance box 1 (`:735`) the same scoping; step 5 (`:732`) PASS condition "every checklist item except the handover box evidenced". P10.31 mirrors it exactly: step 1 (`ledger_phase_10.md:731`), step 5 (`:735`), deliverable (`:736`), box 1 (`:738`), objective (`:727`) all scoped to except the handover box (P10.32). New `Sequencing (v5, M-01 it-04)` note on P9.31 (`:742`) and the extended `Sequencing (v4, M-01 it-03; v5, M-01 it-04)` note on P10.31 (`:745`) both name the handover leg and the cycle reason. New step 6 in P9.32 (`:757`) and P10.32 (`:760`) evidences the handover's own CHECKLIST box as its final act. CHECKLIST boxes reworded: P9.31 box (`CHECKLIST.md:54`) "every item in this checklist except the handover box evidenced"; P10.31 box (`CHECKLIST.md:55`) the same. README rule 4 (`README.md:109–115`) carries the parenthetical "The handover box is the one CHECKLIST item the gate does not evidence — the handover subtask evidences its own box as its final act, after the gate (see P9.31/P10.31 and P9.32/P10.32)." Dependencies untouched: P9.31 Dependencies are `P9.29, P9.30` (no P9.32); P10.31 Dependencies are `P10.01–P10.30, P10.33` (no P10.32) — no cycle introduced (see graph check below). Whole-ledger grep `CHECKLIST.md is complete` (excl. `_iterations/`): 2 hits, both carrying "except the handover box"; `Complete CHECKLIST.md with evidence per item`: 2 hits, both scoped; `this checklist complete with evidence`: 0 hits. |
| M-02 | Headline checkbox counts inflated by occurrence counting | **FIXED** | MASTER status line (`MASTER_LEDGER.md:8`) now reads "1,516 acceptance checkboxes and 360 checklist boxes (1,876 checkboxes total)"; counts paragraph (`:34`) defines line-start counting ("a line whose stripped form starts with `- [ ]` is one box"), states the true counts and per-phase table, and records the old 1,538 / 368 / 1,906 figures only as the wrong v1–v4 occurrence-count figures. README status bullet (`README.md:69–83`) states the same true counts, method, corrected history (acceptance v1 1,506, v2 1,511, v3–v5 1,516; checklist v2 359, v3–v5 360; grand totals v2 1,870, v3–v5 1,876) and per-phase table. My own line-start re-count reproduces every number exactly (see verified-and-passed). The old occurrence method reproduces the inflated figures exactly (1,538 / 368 / 1,906), confirming the delta is the counting method (22 header mentions in phase ledgers + 8 in CHECKLIST headers, Phases 3–10), not missing boxes. The "11 extra CHECKLIST boxes" claim is corrected to 3 in both files, and my box-level mapping confirms exactly 3 boxes name no subtask (see below). (Line numbers here are v5 lines; the v5 patch line added at the top shifted MASTER:7→:8 and MASTER:33→:34 versus iteration-04's citations.) |

**Iteration-04 tally: 2 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED.**

---

## Verified-and-passed (so the finding below is read in proportion)

- **Subtask counts (my own scripts):** 357 subtasks by `## P<N>.<nn>` headings —
  33/32/33/32/32/32/32/33/33/32/33, exactly as claimed; sequences complete per phase,
  no duplicates, no gaps; no duplicate subtask titles anywhere in the ledger.
- **Acceptance boxes, true count (line-start):** **1,516 real checkboxes**, per phase
  130/133/132/119/127/128/137/148/136/160/166 — exactly the MASTER:34 / README:69–83
  table. Occurrence method reproduces **1,538** (132/135/134/121/129/130/139/150/138/
  162/168); the 22-difference is exactly 2 prose mentions per phase-ledger header.
  **0 boxes are checked** (`- [x]`: 0 in all phase ledgers and checklists; the single
  `- [x]` in the tree is `README.md:66`, documentation of the convention, line-shifted
  from 65 by the added v5 patch line).
- **CHECKLIST boxes, true count (line-start):** **360 real checkboxes**, per phase
  33/32/33/32/33/33/33/33/32/33; grand total of real checkboxes **1,876**. Occurrence
  method reproduces **368** (33/32/33/33/34/34/34/34/34/33/34); the 8-difference is
  exactly 1 header mention per CHECKLIST in Phases 3–10.
- **History arithmetic re-derived, not copied:** P8.33 carries exactly 5 boxes and
  P10.33 exactly 5 (counted from their subtask blocks); P8.28 keeps 4 boxes, P10.28
  keeps 5. v1 acceptance 1,516 − 5 − 5 = **1,506** (cross-check: stated v1 occurrence
  figure 1,528 − 22 header mentions = 1,506); v2 **1,511** (1,533 − 22); checklist v2
  360 − 1 (P10.33 box) = **359**; grand totals v2 **1,870**, v3/v4/v5 **1,876**. All
  match MASTER:34 / README:69–83.
- **CHECKLIST-to-subtask mapping (box level):** **every one of the 357 subtasks is named
  in at least one box of its phase CHECKLIST**; the only boxes naming no subtask are the
  3 "Exit-gate review held" items in Phases 3/4/5 — confirming the corrected figure of 3,
  not 11.
- **Subtask template:** all 357 subtasks carry objective, trace (labelled `Trace:` or
  `Foundation trace:`), inputs, steps, deliverable, acceptance criteria, owner,
  dependencies, verification, risks — script-checked with a fresh heading-position
  parser, 0 missing. No subtask has zero acceptance boxes.
- **Dependency graph (my own parser, ranges expanded, `None` = empty, Tarjan SCC):**
  Dependencies-only: **0 cycles, 0 dangling refs, 0 cross-phase forward edges, 22 forward
  same-phase edges, every source with a sequencing note** (P3.06→P3.17; P4.04→P4.16,
  P4.05→P4.18, P4.09→P4.11, P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27,
  P7.24→P7.27; P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28,
  P8.32→P8.33; P9.11→P9.14, P9.11→P9.15, P9.12→P9.13; P10.23→P10.28, P10.29→P10.33,
  P10.31→P10.33, P10.32→P10.33). Union (Dependencies + Inputs): exactly **4
  strongly-connected groups** — {P8.21, P8.22, P8.23}, {P3.10, P4.01, P4.11},
  {P3.30, P4.16}, {P4.15, P5.26} — the same groups iteration-03/04 ruled genuinely
  broken, re-read by me in full this round (P8.23 Dependencies `None`, its Inputs label
  the P8.21 population as during, not a prerequisite; P3.10's Inputs state P4.01/P4.11
  "do not exist yet at Phase 3 time and are NOT dependencies", every edge PLACEHOLDER
  with mandatory re-execution, and P4.01 step 5 / P4.11 step 5 both record the trigger;
  P3.30 and P4.15 label their forward refs "as a cross-reference, not a dependency").
  Forward/later-phase Inputs-only refs: exactly the 5 iteration-03/04 list
  (P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26), all labelled
  non-prerequisites; cross-phase Inputs refs total 92, all others pointing backwards or
  covered by a Dependencies edge. P10.02's Dependencies are `P10.01; P8.33; P9.29` and
  its Inputs name both the P8.33 final RC and the P8.28 draft report.
- **Other 9 phases' exit-gate subtasks (read in full):** P0.32/P1.31/P2.32 are exit-gate
  reviews recording a gate outcome, never "CHECKLIST.md is complete"; P3.32/P4.32/P5.32
  state only the entry condition; P6.31 defines the bundle-completeness check; P7.32 is
  a pre-check; P8.31 is an audit and P8.32's verification is a read ("Inspect the
  handover note against CHECKLIST.md"). None claims whole-checklist completion. Phase 9
  PLAN §6 orders P9.28–P9.32 (template, first run, review, gate, handover) in order,
  consistent with the reworded P9.31/P9.32.
- **P10.28/P10.33 and P8.28/P8.33 arithmetic re-counted:** P10.28 step 1 lists eleven
  pre-review groups (P10.12, P10.13, P10.14, P10.15, P10.16–P10.20, P10.21, P10.22,
  P10.10, P10.11, P10.03, P10.04); P10.33 acceptance box 1 says sixteen (eleven + five
  post-review components P10.23–P10.27); CONTEXT and both CHECKLIST boxes agree.
  P8.28 step 1 lists seven draft components; P8.33 step 2 / acceptance box 1 / CHECKLIST
  box all say eight (seven + the P8.27 review pack). P10.29 step 1 lists eight condition
  sources; P2.29 states seven criteria (a)–(g) and lists all seven. "P10.28 draft"
  occurs 4 times in the phase files, all naming the defined draft.
- **Traces:** by my single-`§` regex over all 55 phase files, **720 `system_design §`
  refs and 324 `main.md §` refs** (the 324 matches iteration-04 exactly; my 720 differs
  from its 719 by one extraction-method artefact — a `§§`-range/table cell — and changes
  nothing, since **every extracted section number resolves to a real heading**: 0
  unresolvable `system_design §` refs; the only 6 `main.md §1` mentions are the correct
  negative examples stating that no §1 exists (P0.29, P2.30 risk line, Phase 0
  PLAN/CONTEXT/CHECKLIST). Context files 01–15 are all referenced; ADR-001–012 and
  OQ-01–OQ-35 are all mentioned in at least one phase ledger; handover subtasks present
  in all 11 phases. Source line counts re-checked with `wc -l`: main.md 518 lines,
  system_design.md 2,110 lines, context 01–15 + README 2,689 lines — all as claimed.
- **Semantic spot-checks against the foundation text, all read verbatim by me:** §7.2
  nine node types / eight relations (P2.16/P2.17 list them verbatim); §11.1 thirteen
  manifest fields (counted from the §11.1 table; P6.31 step 1(a) "all 13 fields"); §12.2
  eleven controls (counted from the §12.2 table; P10.18 step 1 lists all eleven);
  §15.4 five aims + three questions; §16 Gate 5 six elements; §17 eight winner criteria
  (in the "My recommendation" subsection — P5.20 lists them verbatim); §20 milestone
  four inputs / six outputs / five acceptance items and five unestablished items;
  §8.1 ten inputs; §5.6 six mutation operators and §14.4 seven reference mutations;
  §14.3 ten scenarios; §8.5 six result values + five scope fields (18/42/24 example);
  main.md §12 five go/no-go items + stop condition first (P10.05–P10.10); §9.1 four
  parts / §9.3 five parts.
- **Hard rules:** CellGuard 26 hits, each line read — all prohibition / negation /
  stale-quote contexts; no CellGuard use as a product name. "70% faster" 13 hits — all
  prohibitions. "8 hours → 44 minutes" 6 hits each — all the recorded main.md error /
  the precise "8h 07m 44s → 44m 11s, f7, FDC-based only" figure, never as a target.
  Vendor-neutral(ity) 25 hits — all prohibitions, the §1 scoped rule, or non-goals (the
  three non-negated hits are the P0 verification-method grep line, the P8.30 risk line
  quoting the false claim "OPC UA makes us vendor-neutral" as a failure mode, and the
  P9 PLAN non-goal "a universal vendor-neutral test runner"). `certif` 85 hits sampled —
  no positive certification claim; every hit is a prohibition, a boundary statement, or
  a verification-method grep; the targeted grep for "is certified / establishes
  compliance / proves compliance / certification achieved" returns 0 hits.
  `UNVERIFIED` (155 lines in phase files) sampled across phases — every case labels an
  open item as open, none presented as fact. "not independently verified": 1 hit remains
  — Phase 9 RESEARCH:88, the Ugarte et al. 2025 paper's venue/article details, correctly
  labelled PARTIALLY VERIFIED with "background only" use. No unqualified PASS: every
  sampled hit is a scoped definition, a negation, or the §8.5 table; the P9.31/P10.31
  "verdict PASS" is now a gate verdict conditioned on every checklist item except the
  handover box evidenced, with a partial gate recorded as NOT MET.
- **Research re-verified live by me (see iteration-log.md for URLs/statuses):** NIST SP
  800-82 Rev. 4 Initial Public Draft 21 Sep 2026, comments due 30 Nov 2026, Rev. 3 final
  Sep 2023 still in force — CONFIRMED (NIST CSRC drafts-open-for-comment listing plus
  multiple secondary summaries); ISO 10218-2:2025 Ed. 2, published 5 Feb 2025 —
  CONFIRMED (Standard Norge entry + DPS Albania entry). Carried from prior rounds, not
  re-opened by me: Dantas Zenodo v1.5.2, rusqlite 0.43.0 (2026-11-15), Beremiz v1.6.2
  (2026-11-08), TIA Test Suite v21 pages, IEC 62443-4-1:2018.
- **Gaps checked and NOT found:** go/no-go five items (P10.05–P10.09 + verdict P10.10
  with stop condition first); Gate 0 spikes A/B/C (P0.17 plan; P5.17–P5.19 run; P5.20
  eight criteria; P5.21 decision); licence UNDECIDED (OQ-04) with the Gate 5 audit
  circularity recorded; main.md §11 three decisions recorded as reopened/contradictory
  (OQ-01, §17) rather than frozen; every system_design top-level section (§§1–20) is
  referenced at least once in a phase ledger (via its subsections where the bare number
  is not cited — see observation 3); MASTER §2 Phase 8/9/10 exits consistent with the
  H-04 ownership ruling; iteration-01/02/03/04 files unedited by the v5 patch (mtimes
  08:15–08:53, pre-dating the v5 ledger edits at 08:55–08:56; the iteration-04 patch-log
  at 08:57 post-dates the edits, as a patch log should). No `FINALIZATION.md` exists
  anywhere in `ledger/`, correctly.
- **Stale-claim sweeps (whole ledger, excl. `_iterations/`):** `21 forward`, `20 forward`,
  `18 forward`, `Status: v1/v2/v3/v4`, `it is v1/v2/v3/v4`, `in v3/v4 are unchecked`,
  `356 subtasks`, `1,533`, `1,528`, stale `P8.01–P8.32` / `P10.01–P10.32` ranges,
  `mirrors P8.31`, `Gate 5 input (P8.33 final pack)` — **0 hits each**. The only
  `last subtask` hits are the three Phase 3/4/5 `RESEARCH.md` lines describing the
  FlexCore template's *format*, explicitly excluded from L-01 (it-03). The only `v4`
  hits are the v4 patch-history lines in MASTER/README and `actions/upload-artifact@v4`
  (a real GitHub Actions major version). The only `TODO`-family hit is P1's "hash
  algorithm TBD by P1.15, manifest JSON schema TBD by P1.16" — a legitimate forward
  reference to owning subtasks, not an open TODO.

---

## LOW

### L-01 (it-05) — P9.32 step 6 / P10.32 step 6 has no acceptance box and no verification-method line asserting it

- **Files:**
  - `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:757`
    (P9.32 step 6: "Evidence the handover's own CHECKLIST box (P9.32) with the handover
    record as its final act — this is the one box the exit-gate subtask (P9.31) could not
    evidence, because the handover runs after the gate.")
  - `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:767`
    (P9.32 Verification method: "Inventory check: every P9 subtask deliverable appears
    in the pack or in the missing list; confirm the gate verdict matches P9.31." — no
    mention of the CHECKLIST box.)
  - `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:746–770`
    (P9.32 has 6 steps and 5 acceptance boxes; none of the 5 boxes asserts step 6.)
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:760`
    (P10.32 step 6, same wording for P10.31/P10.32.)
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:772`
    (P10.32 Verification method: "Inventory check: every P10 subtask deliverable appears
    in the pack or in the missing list; confirm the gate verdict and release decision
    match P10.31 and P10.29." — no mention of the CHECKLIST box.)
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:749–775`
    (P10.32 has 6 steps and 6 acceptance boxes; none of the 6 asserts step 6. Its box 1
    "Every P10.01–P10.33 output is listed as handed over…" and box 5 "The handover
    record carries date, roles, pack location, RC version, gate verdict, and release
    decision" concern the handover record existing, not the CHECKLIST box being
    evidenced with it.)
- **What is wrong:** the v5 M-01 fix makes the handover subtask's final act the load-bearing
  step of the whole exit-gate pattern: it is the only thing that evidences the handover
  CHECKLIST box, which is the only box the gate subtask cannot evidence. But that step is
  asserted nowhere in the subtask's own exit check. A worker can tick all 5 of P9.32's (or
  all 6 of P10.32's) acceptance boxes without doing step 6, and the handover subtask would
  read complete while its CHECKLIST box is still unevidenced. The patch log's stated reason
  for adding no box — "that would change the checkbox counts restated under M-02" — is a
  real constraint on adding a box, but it is not a reason to leave the step unasserted
  anywhere: the verification method could carry it at zero count cost.
- **Why it is Low, not Medium:** no false PASS is possible and no proof for a gate is
  missing in the end state. MASTER §3 still requires *both* "CHECKLIST.md exit-gate items
  are each evidenced" *and* the handover subtask complete before a phase is done, so the
  unevidenced handover box is caught by the CHECKLIST itself, which stays visibly unticked
  until step 6 is done. The defect is a missing exit check on one step of two subtasks,
  in the exact mechanism the v5 patch introduced — precision polish, in the README's Low
  wording.
- **Fix:** do NOT add an acceptance box without restating the headline counts (the patch
  log was right about the cost). Instead add the CHECKLIST-box evidencing to the
  verification method of P9.32 and P10.32 — e.g. "confirm the handover's own CHECKLIST
  box is evidenced with the handover record" — so the step is checked by the subtask's
  own verification, with the checkbox counts unchanged. (Alternatively add one box per
  handover subtask and restate 1,516 / 360 / 1,876 accordingly; that is the heavier fix
  and is not required.)

---

## Observations, not findings

1. **MASTER §3 still states the phase-done rule without the handover scoping**
   (`MASTER_LEDGER.md:55`: "A phase is done only when its `CHECKLIST.md` exit-gate
   items are each evidenced and its handover subtask … is complete."). Read alone it
   could suggest the gate must evidence every item including the handover box. I do not
   flag it: the sentence is about the phase-done end state, not about the gate subtask —
   at phase completion the handover box *is* evidenced, by the handover itself — and
   iteration-04's own text treated MASTER §3 this way ("MASTER §3 requires *both* …
   and the handover box does get evidenced — by the handover itself, after the gate").
   The asymmetry with the now-scoped README rule 4 is worth a re-read at the next patch,
   not a finding.
2. **Handover acceptance-box ranges are inconsistent in form** — P3.32/P4.32/P5.32/P6.32/
   P7.33 list "Every P<N>.01–P<N>.<last-before-handover>" (excluding the handover itself)
   while P8.32/P9.32/P10.32 list the full range including themselves. Harmless, as
   iteration-04 already observed: listing oneself is satisfied by the note existing.
   Not flagged.
3. **Bare `system_design §3` is never cited** (only §3.1/§3.2/§3.3, plus the `§§1–20`
   range mentions). Not a gap: §3's content is the competitive-landscape overview carried
   by its three subsections, all of which are traced (P0.05/P0.06/P0.07). Not flagged.
4. **P10.29's "eight condition sources" counts P10.17 twice as two aspects** — once inside
   "audit findings (P10.16–P10.18)" and once as the "licence gate (P10.17)". The eight are
   condition aspects, not distinct subtasks, and iterations 03/04 already counted the
   list out and passed it. Not flagged.

---

## What a re-review must confirm

1. L-01 (it-05) resolved: P9.32 and P10.32 assert step 6 somewhere in their own exit
   check — a verification-method line (counts unchanged) or an added acceptance box
   (counts restated) — and the CHECKLIST handover box is still evidenced only by the
   handover subtask, with no dependency cycle introduced.
2. No new subtask IDs renumbered; subtask count still 357; checkbox counts still
   1,516 / 360 / 1,876 unless a fix deliberately changes them (in which case MASTER:8,
   MASTER:34, and README:69–83 must all be restated together); dependency graph re-run
   over Dependencies **and** Inputs with zero real cycles; no `FINALIZATION.md` written
   before a fresh review returns zero findings.
