# Workcell CI Ledger v3 — Independent Review, Iteration 03: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
against `docs/foundations/main.md`, `docs/foundations/system_design.md`, and
`docs/context/` v5 (README + 01–15 + `_review/FINALIZATION.md`).
Prior round verified item by item: `_iterations/iteration-02/findings.md` (5 findings)
and `_iterations/iteration-02/patch-log.md` (the patcher's claims for all 5, plus its
three judgement calls) — and the patcher's verification script
`_iterations/iteration-02/verify-v3.py` was read but **not** relied on: every count
and graph result below was re-derived with my own scripts (see `iteration-log.md`).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The v3 patch is real, honest work: **all 5 iteration-02 findings are fully fixed as
claimed**, the counts reconcile exactly (357 subtasks, 1,538 acceptance boxes,
368 checklist boxes, all unchecked), the dependency graph is acyclic with zero
dangling refs and zero cross-phase forward edges, and the P10.23↔P10.28 cycle is
genuinely gone in both the Dependencies and the Inputs graphs. But it is not
ready to be finalized: the v3 patch's own judgement call on P10.31 is wrong in
substance — **the exit-gate subtask's Dependencies line (P10.01–P10.30) omits
P10.33, which its own steps require** (it must complete a CHECKLIST.md that
contains the P10.33 box, and verify P10.29, which depends on P10.33). The
patcher's stated justification — "mirrors P8.31" — gets the data flow backwards:
P8.31's audit feeds *into* the final pack, while P10.33's final package feeds
*into* the gate completion. The gate is not bypassed (P10.33 evidence still
reaches it three ways, and P10.31's own acceptance criteria prevent a false
PASS), so this is Medium, not High — but a wrong dependency declaration on the
gate subtask itself, contradicting the phase PLAN's own ordering, must be fixed
and re-reviewed before finalization. Two Low staleness findings accompany it.

## Counts by severity

| Severity | Count |
|---|---|
| Critical (would make a release decision unsafe) | 0 |
| High (a claim a subtask would act on, or a missing proof for a gate) | 0 |
| Medium (stale detail a re-verify rule would catch, or a wrong dependency on a gate subtask) | 1 |
| Low (precision polish or already-flagged open verification) | 2 |
| **Total** | **3** |

Severity per `README.md`: Critical = would make a release decision unsafe;
High = a claim a subtask would act on, or a missing proof for a gate;
Medium = stale detail a re-verify rule would catch;
Low = precision polish or an already-flagged open verification. (M-01 below is
rated Medium under the README's Medium wording — a wrong dependency
declaration — and explicitly not High, because no proof for the gate is missing
and no false PASS is possible; see the finding.)

## Iteration-02 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| H-01 | P10.23 ↔ P10.28 Inputs-level cycle | **FIXED** | P10.28 retitled "draft, pre-review", Dependencies `P10.01–P10.22`, Inputs same, step 1 assembles exactly eleven pre-review groups and names P10.23–P10.27 as NOT draft components; new P10.33 "final (post-review)", Dependencies `P10.23, P10.24–P10.28`, 5 boxes; P10.23 Dependencies now include P10.28; P10.29 Inputs/Dependencies include P10.33; P10.32 Inputs/Dependencies include P10.33, acceptance box 1 "Every P10.01–P10.33 output"; P10.13 step 5 and P10.26 step 3 now cite P10.33; PLAN (§1/§3/§4/§6/§7), CONTEXT (terminology table), CHECKLIST (new P10.33 box, 34 boxes) all updated. "P10.28 draft" occurs 4 times, all naming the defined draft. My own union-graph run (Dependencies + Inputs) finds 5 cycles, none involving P10.23/P10.28. Sequencing notes on P10.23, P10.28, P10.29, P10.32, P10.33 + header note. |
| L-01 | Beremiz "not independently verified" survives (2 places) | **FIXED** | P1 RESEARCH §8 now carries a "Closed in iteration-01 (stale claim removed in iteration-02)" line (v1.6.2 published 2026-11-08, GitHub releases API, VERIFIED); P2 CONTEXT open item 7 now reads VERIFIED with the P2.28 re-verify instruction deleted. Whole-ledger grep `not independently verified`: 1 hit remains — Phase 9 RESEARCH:88, about a paper's venue/article details, not Beremiz. I re-confirmed v1.6.2 / 2026-11-08 against the GitHub releases API myself (see log). The it-01 L-02 residual is now fully closed. |
| L-02 | README rule 3 v1 counts (M-03 residual) | **FIXED** | README rule 3 now reads "v3 (M-03; H-01 it-02): 21 forward dependencies … (no mutual-dependency pairs remain; the v2 count was 18 — the H-01 split adds P10.23→P10.28, P10.29→P10.33, P10.32→P10.33)". My independent Dependencies-graph parse returns exactly 21 forward same-phase edges, 0 cross-phase forward, every source subtask carrying a sequencing note (see judgement (a)). Grep `20 forward` / `5 unlisted`: 0 hits. The it-01 M-03 residual is now fully closed. |
| L-03 | MASTER status line and §3 say "v1" | **FIXED** | Status line reads "v3 — NOT FINALIZED. Under independent review."; v3 patch line added under the v2 line; §3 reads "it is v3 under review"; counts updated to 357 / 1,538 with the phase-10 row P10.01–P10.33 (33). Grep `Status: v1` / `it is v1`: 0 hits. |
| L-04 | Phase 8 header range P8.01…P8.32 | **FIXED** | `ledger_phase_8.md:14` now reads (`P8.01`…`P8.33`). I grepped all phase headers: only P6/P7/P8 state an explicit end-range, and all three are now correct (P6.01…P6.32, P7.01…P7.33, P8.01…P8.33). Grep for stale `P8.01–P8.32` / `P10.01–P10.32` ranges: 0 hits. |

**Iteration-02 tally: 5 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED.**

---

## Rulings on the v3 patcher's three judgement calls

### (a) Forward count is 21, not 18 — CONFIRMED

My own graph parser (written fresh for this review, `/tmp/it03_graph.py`;
ranges expanded, `None` lines treated as empty, no code shared with
`verify-v3.py`) returns, over `Dependencies:` lines only: **21 forward
same-phase edges, 0 cross-phase forward edges, 0 cycles, 0 dangling refs** —
the 18 from v2 plus exactly the three the H-01 split adds
(P10.23→P10.28, P10.29→P10.33, P10.32→P10.33). Every one of the 21 source
subtasks carries a sequencing note. README rule 3's "21 forward … the v2 count
was 18" is the honest v3 count; writing 18 into v3 would indeed have been
stale on arrival. **The patcher was right.**

### (b) The 5 union-graph cycles are each broken by a labelled non-prerequisite edge — CONFIRMED, all five

My parser's union graph (Dependencies + Inputs) finds exactly the same 5
cycles the patcher lists. I read the full text of every subtask on every
cycle — Inputs line, steps, acceptance boxes, Dependencies, sequencing note —
rather than trusting the patcher's classification table. Ruling per cycle:

1. **P8.21 ↔ P8.23 (and the 3-cycle via P8.22) — genuinely broken.**
   P8.21 genuinely depends on P8.23 (Dependencies `P8.23`; sequencing note:
   "complete P8.23 before this subtask"). The reverse edge exists only in
   P8.23's Inputs parenthetical — "the per-item method/reviewer records are
   populated as corpus pairs are created in P8.21" — i.e. population *during*
   P8.21, not a prerequisite for *starting* P8.23; P8.23's Dependencies are
   `None` ("method definition precedes the corpus") and its sequencing note
   states the split completion explicitly ("complete this subtask before
   P8.21 … the per-item method/reviewer records are filled in during P8.21").
   The P8.23→P8.22 leg is explicitly labelled "the Zenodo pin itself is
   P8.22's job, not a prerequisite for defining the method". Execution order
   is real and executable: define the method (P8.23), build the corpus
   filling records as pairs are created (P8.21), pin the Zenodo record
   (P8.22, which depends on P8.21). This is a split-completion pattern, not
   a re-labeling that hides a deadlock — but note the pattern is carried by
   prose + sequencing notes, not by a formal draft/final split as in
   P8.28/P8.33. No finding; the notes are sufficient as written.
2. **P3.10 ↔ P4.01 — genuinely broken (H-03 placeholder).** P3.10's Inputs
   say the frozen P4.01/P4.11 "do not exist yet at Phase 3 time and are NOT
   dependencies of this subtask"; Dependencies are `P3.04` only; every edge
   is labelled PLACEHOLDER with mandatory re-execution; P4.01 step 5 records
   the re-execution trigger; MASTER §2 Gate 2 states the rule. The real flow
   is one-directional in time: P3.10 (placeholder) → P4.01 (freeze) →
   re-execute P3.10. Not a deadlock.
3. **P3.30 ↔ P4.16 — genuinely broken (cross-reference).** P3.30's Inputs
   label P4.16 "as a cross-reference, not a dependency to duplicate";
   Dependencies are `P3.08` only; none of P3.30's steps or acceptance boxes
   uses any P4.16 output (they cite §5.4, Alur & Dill 1994, P3.22, P4.17).
   P4.16 genuinely depends on P3.30 (its Inputs cite "P3.30 (two-forms-of-
   time note)"). One-directional.
4. **P4.15 ↔ P5.26 — genuinely broken (cross-reference).** P4.15's Inputs
   label P5.26 "as a cross-reference"; Dependencies are `P4.11` only; its
   steps define reset semantics from §9.3, and the backend-cannot-reset
   consequence cites the `reset` capability (P5.02), not P5.26. P5.26
   genuinely depends on P4.15 (Dependencies include P4.15; step 4 ties the
   lifecycle to P4.15's declared reset behaviour). One-directional.
5. **P3.18 → P4.01 (forward Inputs-only ref, not on any cycle) — genuinely
   non-prerequisite.** Labelled "consumed only after it freezes; this
   subtask's rules are written against P3.10's PLACEHOLDER edges, not
   against a frozen schema". Same H-03 pattern as (2).

**The patcher's classification rule is sound and its application to all five
holds.** No real prerequisite cycle survives in the union graph.

### (c) P10.31's Inputs/Dependencies range stays P10.01–P10.30 — REJECTED as justified; the outcome is sound, the declaration is not (finding M-01)

The patcher's stated justification — "mirroring P8.31 (which excludes the
final subtask P8.33)" — is wrong about the data flow, in opposite directions:

- **P8.31 → P8.33:** the anti-scope audit's output is an input *to* the
  final pack (P8.31 risk line: "the audit is a Gate 5 input (P8.33 final
  pack)"; Phase 8 PLAN §6 item 7 places the audit after the RC only in
  listing order). P8.31's steps never consume P8.33's output, so excluding
  P8.33 from P8.31's Dependencies is correct.
- **P10.33 → P10.31:** the final package's output is an input *to* the gate
  completion. P10.31 step 1 must complete CHECKLIST.md, which contains the
  P10.33 box (CHECKLIST.md:52); P10.31 step 2 must verify P10.29, whose
  Dependencies include P10.33. So P10.31 cannot complete before P10.33 —
  the reverse of the P8.31 shape. The mirror does not hold.

That said, **P10.33 evidence does reach the exit gate** — through three
independent paths, so there is no gate bypass: (1) the CHECKLIST.md P10.33
box, which P10.31 step 1 / acceptance box 1 must evidence; (2) P10.29,
which depends on P10.33 and which P10.31 step 2 verifies; (3) P10.32, whose
Dependencies include P10.33 and whose acceptance box 1 covers
"Every P10.01–P10.33 output". And P10.31's own acceptance criteria prevent
a false PASS (box 1 requires the checklist complete with evidence per item;
box 5 is PASS *or* NOT MET with the open items named). The defect is
therefore Medium, not High: a wrong dependency declaration on the
gate-completion subtask, contradicting the phase PLAN's own ordering
(PLAN.md:98 orders "P10.33 … then P10.29, P10.30, P10.31 (gate), P10.32 in
order"), which can strand a worker who follows "the Dependencies line
governs" — start P10.31 after P10.30, find it unfinishable until P10.33
runs, with no sequencing note telling them to wait — or produce a premature
NOT MET. See M-01 (it-03).

---

## Verified-and-passed (so the findings below are read in proportion)

- **Counts (my own scripts):** 357 subtasks by `## P<N>.<nn>` headings —
  33/32/33/32/32/32/32/33/33/32/33, exactly as claimed; sequences complete
  per phase, no duplicates, no gaps. Acceptance checkboxes in phase ledgers:
  **1,538, all `- [ ]`, 0 `- [x]`** (the single `- [x]` in the tree is
  `README.md:64`, documentation of the convention, not a checked box).
  CHECKLIST boxes total **368** (33/32/33/33/34/34/34/34/34/33/34); grand
  total **1,906**. MASTER and README counts match the files; the only
  "1,533"/"1,528" mentions are labelled v-history notes.
- **Subtask template:** all 357 subtasks carry objective, trace (labelled
  `Trace:` or `Foundation trace:`), inputs, steps, deliverable, acceptance
  criteria, owner, dependencies, verification, risks — script-checked,
  0 missing (including new P10.33 and rewritten P10.28).
- **Dependency graph (my own parser):** Dependencies-only: 0 cycles,
  0 dangling, 0 cross-phase forward, 21 forward same-phase, every source
  with a sequencing note. Union (Dependencies + Inputs): exactly 5 cycles,
  each ruled on above. Forward/later-phase Inputs-only refs: exactly the 5
  the patcher lists (P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16,
  P4.15→P5.26), all labelled non-prerequisites. All other cross-phase
  Inputs-only refs point backwards (earlier phase), including P10.02's
  "Phase 8 RC (P8.33) + draft report (P8.28)" — both draft and final named,
  P8.33 already in its Dependencies.
- **P10.28/P10.33 arithmetic:** draft eleven groups (P10.12, P10.13, P10.14,
  P10.15, P10.16–P10.20, P10.21, P10.22, P10.10, P10.11, P10.03, P10.04 —
  counted from step 1) + five post-review components (P10.23–P10.27) =
  sixteen groups; CONTEXT, P10.33 acceptance box 1, and the CHECKLIST P10.33
  box all say sixteen. P10.29's "eight condition sources" counts out
  (P10.10, P10.11, P10.03, P10.04, P10.16–P10.18, P10.17, P10.23, P10.27).
- **Traces:** 748 `system_design §` refs + 331 `main.md §` refs extracted;
  every section number resolves to a real heading. The only `main.md §1`
  mentions (6) are the correct negative examples stating that no §1 exists.
  Semantic spot-checks done by me against the foundation text: §7.2 nine
  node types / eight relations verbatim (P2.16/P2.17, incl. the P2.19
  citation); §15.4 five aims + three questions verbatim (P10.03); §17
  eight winner criteria verbatim (P5.20); §16 Gate 5 six elements verbatim
  (P10.02 step 1, against system_design line 36); §8.5 six result values +
  five scope fields (P3.23); §12.2 eleven controls (P10.18 step 1 against
  the §12.2 table); §20 milestone four inputs / six outputs / five
  acceptance items verbatim (P10.04); the three inconsistent CNC state
  models (P7.01: Model A 6 states, Model B 5 states, Model C 10 rows).
  ADR-001–012 all mentioned in phase ledgers; OQ-01–OQ-35 all mentioned;
  handover subtasks present in all 11 phases.
- **Hard rules:** no safety/certification claim (every `certif` hit sampled
  is a prohibition, a non-goal, or a boundary statement); no CellGuard use
  except the prohibition itself (27 hits, each read — all prohibition /
  negation / stale-quote contexts); no universal vendor-neutrality claim
  (every hit is a prohibition, a scoped §1 rule, or a non-goal); no
  reduced-time-proves-safe claim (every hit is the prohibition); no
  "70% faster" target anywhere except as a prohibited example; no
  unqualified PASS (every hit sampled is a scoped definition, a negation,
  or the §8.5 table; the P9.31/P10.31 "verdict PASS" is a gate verdict
  conditioned on all checklist items evidenced). `UNVERIFIED` (56 lines in
  phase ledgers) labels open items as open in every case sampled; nothing
  UNVERIFIED is presented as fact.
- **Research re-verified live by me (see iteration-log.md for URLs/statuses):**
  Dantas Zenodo v1.5.2 (record 24573176, 2026-11-27, DOI resolves),
  rusqlite 0.43.0 (2026-11-15, crates.io; pin stays 0.42.0), Beremiz v1.6.2
  (2026-11-08, GitHub releases).
- **Gaps checked and NOT found:** go/no-go five items (P10.05–P10.09 +
  verdict P10.10 with stop condition first); Gate 0 spikes A/B/C (P0.17
  plan; P5.17–P5.19 run; P5.20 criteria — eight, verified; P5.21 decision);
  §15.4 five aims + three questions (P10.03); §8.5 result semantics
  (P3.23/P3.24, P5.31, P6.16/P6.17 — sampled, consistent); licence
  UNDECIDED (OQ-04) with the Gate 5 audit circularity recorded; MASTER §2
  Phase 8/9/10 exits consistent with the H-04 ownership ruling; P10.02
  correctly names both the P8.33 final RC and the P8.28 draft report.
  Iteration-01/02 files unedited by the patch (mtimes pre-date the v3
  patch-log; no v3 markers in them). No `FINALIZATION.md` exists, correctly.

---

## MEDIUM

### M-01 (it-03) — P10.31's Dependencies omit P10.33, which its own steps require; the "mirrors P8.31" justification is backwards

- **Files:**
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:729`
    (P10.31 Inputs: "P10.01–P10.30 outputs; CHECKLIST.md for this phase")
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:744`
    (P10.31 Dependencies: "P10.01–P10.30.")
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:98`
    (PLAN §6 item 9 ordering)
  - `ledger/phase-10-pilot-verification-release-hardening/CHECKLIST.md:52`
    (P10.33 box) and `:55` (P10.31 box)
- **What is wrong:** P10.31 is "Phase 10 exit-gate checklist completion". Its
  step 1 is "Complete CHECKLIST.md with evidence per item" — and CHECKLIST.md
  contains the P10.33 box ("RC evidence package (final) assembled … (P10.33)",
  line 52), which cannot be evidenced until P10.33 runs. Its step 2 verifies
  "the release decision (P10.29) against [its] evidence" — and P10.29's
  Dependencies include P10.33 (ledger_phase_10.md:697), so P10.29 cannot be
  complete before P10.33 either. Yet P10.31's Dependencies line says it needs
  only P10.01–P10.30, and unlike P10.29/P10.32 it carries **no sequencing
  note** telling the worker to wait for P10.33. The phase PLAN itself orders
  the work the other way: "P10.33 (final package) follows P10.23; then
  P10.29, P10.30, P10.31 (gate), P10.32 (handover) in order" (PLAN.md:98) —
  so the PLAN says P10.31 runs after P10.33 while the Dependencies line (which
  README rule 3 says governs) says P10.31 needs only P10.01–P10.30.
- **Why the patcher's justification fails:** the patch log says the range
  "intentionally UNCHANGED … mirroring P8.31 (which excludes the final
  subtask P8.33)". The two subtasks have opposite data flow. P8.31's steps
  never consume P8.33's output — the audit is an input *to* the final pack —
  so excluding P8.33 from P8.31 is correct. P10.31's steps *do* consume
  P10.33's output (via the checklist box and via P10.29), so excluding
  P10.33 from P10.31 is incorrect. The mirror is not a mirror.
- **Why it is Medium, not High:** the gate is not bypassed and no false PASS
  is possible. P10.33 evidence reaches the exit gate three ways (CHECKLIST
  P10.33 box; P10.29 → P10.31 step 2; P10.32 Dependencies + acceptance box 1
  covering P10.01–P10.33), and P10.31's acceptance box 1 ("CHECKLIST.md is
  complete with evidence per item") cannot be ticked while the P10.33 box is
  unevidenced. The failure mode is a worker following the governing
  Dependencies line, starting P10.31 after P10.30, finding it unfinishable,
  and either waiting on nothing that tells them to wait or recording a
  premature NOT MET — confusion at the exit gate, not an unsafe release
  decision.
- **Fix:** add P10.33 to P10.31's Dependencies (and to its Inputs line, which
  should read "P10.01–P10.30 outputs; P10.33; CHECKLIST.md"), or at minimum
  add a `Sequencing (v3, H-01 it-02)` note to P10.31 stating it completes
  after P10.33 although P10.33 is numbered later. Correct the patch log's
  mirror claim in the re-review record (the log itself is history; the
  ledger text is what must change).

---

## LOW

### L-01 (it-03) — "Handover is the last subtask" is now false for Phases 8 and 10

- **Files:**
  - `ledger/MASTER_LEDGER.md:53` (§3: "its handover subtask (last subtask of
    the phase) is complete")
  - `ledger/README.md:92–93` (rule 4: "hand over to the next phase using the
    handover subtask (the last subtask of each phase)")
- **What is wrong:** since v2, Phase 8's handover (P8.32) is followed by the
  final-assembly subtask P8.33; since v3, Phase 10's handover (P10.32) is
  followed by P10.33. The handover is last *in execution* in both phases, but
  it is not the last *numbered* subtask in either. The parentheticals state
  the numbering claim, which is false for 2 of the 11 phases. (The
  "handover as the last subtask" wording in Phase 3/4/5 RESEARCH.md describes
  the FlexCore template's format, not this ledger, and is not part of this
  finding.) This staleness dates from v2 for Phase 8 and was extended by v3
  to Phase 10; iteration-02 did not flag it.
- **Fix:** reword both places, e.g. "its handover subtask (last in execution;
  in Phases 8 and 10 the final-assembly subtask P8.33/P10.33 is numbered
  after the handover but executes before it)".

### L-02 (it-03) — P8.31 risk line claims the anti-scope audit is a P8.33 pack input; it is not a component of either pack

- **Files:**
  - `ledger/phase-08-multiple-backends-level-3/ledger_phase_8.md:703`
    (P8.31 Risks: "Mitigation: the audit is a Gate 5 input (P8.33 final pack).")
  - `ledger/phase-08-multiple-backends-level-3/ledger_phase_8.md:731`
    (P8.33 Inputs: "P8.28 (draft RC pack); P8.27 (external-review + go/no-go
    pack)"), `:746` (P8.33 Dependencies: "P8.27, P8.28")
- **What is wrong:** P8.33's eight components are the seven P8.28 draft
  components plus the P8.27 review pack — the P8.31 anti-scope audit is not
  among them, and neither is it among P8.28's seven draft components (the
  "audit record (P8.26)" in the draft is the Gate 5 audits subtask, a
  different subtask). The audit reaches the handover via P8.32 (Dependencies
  `P8.01–P8.31, P8.33`), not via the P8.33 final pack. Phase 8 PLAN §6 also
  lists the release candidate (item 6) before the anti-scope audit (item 7),
  contradicting the risk line's implied order. This is pre-existing v2 text,
  not introduced by the v3 patch — but the v3 patch's P10.31 mirror argument
  shows the same loose "input to the final pack" phrasing is now being used
  to justify decisions, so it is worth correcting rather than carrying.
- **Fix:** reword the mitigation, e.g. "the audit is a Gate 5 input (carried
  into the handover, P8.32)", or add the audit as a named P8.33 input if
  that was the intent (it is not currently one).

---

## What a re-review must confirm

1. M-01 (it-03) resolved: P10.31's Dependencies (and Inputs) include P10.33,
   or a sequencing note states P10.31 completes after P10.33; PLAN §6 item 9
   and the Dependencies line agree.
2. L-01 (it-03) applied: MASTER §3 and README rule 4 no longer call the
   handover "the last subtask" without the Phases 8/10 qualification.
3. L-02 (it-03) applied: P8.31's risk line no longer claims the audit is a
   P8.33 final-pack input (or P8.33 genuinely takes it as one).
4. No new subtask IDs renumbered; counts still 357 / 1,538 / 368 if nothing
   else changes; dependency graph re-run over Dependencies **and** Inputs
   with zero real cycles.
