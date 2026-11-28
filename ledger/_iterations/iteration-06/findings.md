# Workcell CI Ledger v6 — Independent Review, Iteration 06: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
against `docs/foundations/main.md`, `docs/foundations/system_design.md`, and
`docs/context/` v5 (README + 01–15 + `_review/FINALIZATION.md`).
Prior rounds verified item by item: `_iterations/iteration-05/findings.md` (1 finding)
and `_iterations/iteration-05/patch-log.md` (the patcher's claims for it) — and, by
spot-check, every finding from iterations 01–04 against the file it patches (see
"Prior-round fix verification" below). The v6 patcher's script `/tmp/verify-v6.py`
was not present on this machine and was not relied on: every count and graph result
below was re-derived with my own scripts (see `iteration-log.md`), written fresh for
this review — including one parser bug of my own, found and fixed during the run
(see iteration-log §2).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The v6 patch is exactly what iteration-05 asked for: **the single iteration-05
finding is fully fixed as claimed**. P9.32 and P10.32 both now require, in their
verification methods, that the handover's own CHECKLIST box be evidenced with the
handover record as its final act (step 6); no acceptance box was added, the checkbox
counts are unchanged and re-count exactly, and no dependency cycle was introduced.
My own sweep of all 357 subtasks' final steps finds no other subtask with the same
defect — every other external final step is asserted by an acceptance box or a
consumer-side check. But it is not ready to be finalized: one new Low finding
survives. The v6 patch updated the version in the status lines and patch history
but left stale "v5" labels behind in the two places that state what version the
ledger currently is — MASTER §3 still says "it is v5 under review" and the README
status still says the boxes are "in v5", and the corrected-history ranges in both
files still end at v5 although the counts are unchanged in v6. The counts
themselves are right; the labels are wrong. It is Low, not Medium — no subtask,
gate, or count is affected — but a fresh review must return zero findings before
finalization, and this is one finding. It is also a recurrence: iteration-02
flagged the same class (L-02/L-03 it-02, stale v1 labels in README rule 3 and
MASTER status/§3) as Low, and the v6 patch repeated the pattern by updating the
status lines without the §3 sentence and the history ranges.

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

## Iteration-05 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| L-01 (it-05) | P9.32 step 6 / P10.32 step 6 has no acceptance box and no verification-method line asserting it | **FIXED** | P9.32 verification method (`ledger_phase_9.md:767`) now reads in full: "Inventory check: every P9 subtask deliverable appears in the pack or in the missing list; confirm the gate verdict matches P9.31; confirm the handover's own CHECKLIST box (P9.32) is evidenced with the handover record as its final act (step 6)." P10.32 verification method (`ledger_phase_10.md:772`) mirrors it: "…; confirm the gate verdict and release decision match P10.31 and P10.29; confirm the handover's own CHECKLIST box (P10.32) is evidenced with the handover record as its final act (step 6)." Step 6 itself is unchanged at `ledger_phase_9.md:757` and `ledger_phase_10.md:760`. No new acceptance box was added: P9.32 still has 6 steps / 5 boxes, P10.32 still 6 steps / 6 boxes (counted from their subtask blocks), and my own line-start re-count reproduces 1,516 / 360 / 1,876 exactly (see verified-and-passed). No dependency change: P9.31 Dependencies are `P9.29, P9.30` (no P9.32); P10.31 Dependencies are `P10.01–P10.30, P10.33` (no P10.32) — no cycle introduced (see graph check below). The M-01 (it-04) scoping the fix rests on is intact: P9.31 step 1 (`:728`), step 5 (`:732`), acceptance box 1 (`:735`), sequencing note (`:742`) and P10.31 step 1 (`:731`), step 5 (`:735`), box 1 (`:738`), sequencing note (`:745`) all still carry "except the handover box". Whole-ledger grep `own CHECKLIST box` (excl. `_iterations/`): only P9.32/P10.32 step 6, the two verification methods, the two sequencing notes, and README rule 4 — no other subtask evidences a CHECKLIST box. |

**Iteration-05 tally: 1 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED.**

---

## Verified-and-passed (so the finding below is read in proportion)

- **Subtask counts (my own scripts):** 357 subtasks by `## P<N>.<nn>` headings —
  33/32/33/32/32/32/32/33/33/32/33, exactly as claimed; sequences complete per phase,
  no duplicates, no gaps; no duplicate subtask titles anywhere in the ledger.
- **Acceptance boxes, true count (line-start):** **1,516 real checkboxes**, per phase
  130/133/132/119/127/128/137/148/136/160/166 — exactly the MASTER:35 / README:70–83
  table. Occurrence method reproduces **1,538** (132/135/134/121/129/130/139/150/138/
  162/168); the 22-difference is exactly 2 prose mentions per phase-ledger header.
  **0 boxes are checked** in all phase ledgers and checklists (line-start `- [x]`: 0;
  the single `- [x]` in the tree is `README.md:67`, inline documentation of the
  convention, not a line-start box).
- **CHECKLIST boxes, true count (line-start):** **360 real checkboxes**, per phase
  33/32/33/32/33/33/33/33/32/33; grand total of real checkboxes **1,876**. Occurrence
  method reproduces **368** (33/32/33/33/34/34/34/34/34/33/34); the 8-difference is
  exactly 1 header mention per CHECKLIST in Phases 3–10.
- **History arithmetic re-derived, not copied:** P8.33 carries exactly 5 boxes and
  P10.33 exactly 5 (counted from their subtask blocks); P8.28 keeps 4 boxes, P10.28
  keeps 5. v1 acceptance 1,506; v2 1,511; checklist v2 359; grand totals v2 1,870,
  v3/v4/v5 1,876 — all match MASTER:35 / README:77–80 as *values*; only the version
  ranges are stale (see L-01 below), not the numbers.
- **CHECKLIST-to-subtask mapping (box level):** **every one of the 357 subtasks is named
  in at least one box of its phase CHECKLIST**; the only boxes naming no subtask are the
  3 "Exit-gate review held" items in Phases 3/4/5 — confirming the corrected figure of 3.
- **Subtask template:** all 357 subtasks carry objective, trace (labelled `Trace:` or
  `Foundation trace:`), inputs, steps, deliverable, acceptance criteria, owner,
  dependencies, verification, risks — script-checked with a fresh heading-position
  parser, 0 missing. No subtask has zero acceptance boxes.
- **Dependency graph (my own parser, ranges expanded, `None` = empty, Tarjan SCC):**
  Dependencies-only: **0 cycles, 0 dangling refs, 0 cross-phase forward edges, 22 forward
  same-phase edges, every source with a sequencing note** — the exact 22-edge list
  iteration-05 recorded (P3.06→P3.17; P4.04→P4.16, P4.05→P4.18, P4.09→P4.11,
  P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27; P8.18→P8.21,
  P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33; P9.11→P9.14,
  P9.11→P9.15, P9.12→P9.13; P10.23→P10.28, P10.29→P10.33, P10.31→P10.33,
  P10.32→P10.33), matching README rule 3's "22 forward dependencies". Union
  (Dependencies + Inputs): exactly **4 strongly-connected groups** — {P8.21, P8.22,
  P8.23}, {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26} — the same groups
  iterations 03/04/05 ruled genuinely broken, re-read by me in full this round
  (P8.23 Dependencies `None`, its Inputs label the P8.21 population as during, not a
  prerequisite; P3.10's Inputs state P4.01/P4.11 "do not exist yet at Phase 3 time and
  are NOT dependencies", every edge PLACEHOLDER with mandatory re-execution, and
  P4.01 step 5 / P4.11 step 5 both record the trigger; P3.30 and P4.15 label their
  forward refs "as a cross-reference, not a dependency"). Forward/later-phase
  Inputs-only refs: exactly the 5 iteration-03/04/05 list (P3.10→P4.01, P3.10→P4.11,
  P3.18→P4.01, P3.30→P4.16, P4.15→P5.26), all labelled non-prerequisites;
  cross-phase Inputs refs total 92, all others pointing backwards or covered by a
  Dependencies edge. P10.02's Dependencies are `P10.01; P8.33; P9.29` and its Inputs
  name both the P8.33 final RC and the P8.28 draft report. (Method note: my first
  graph run reproduced a phantom {P3.06, P3.16, P3.17} cycle because the parser
  treated P3.17's "None (may run in parallel with P3.01–P3.16)" line as a dependency
  — the leading `**` defeated the `startswith("None")` check. After stripping the
  markdown markers the cycle vanishes. This is the same trap the v6 patcher
  documented in its patch log; see iteration-log §2.)
- **Final-step sweep (my own, the L-01 class, all 357 subtasks):** keyword scan over
  every subtask's last step (CHECKLIST / handover / notify / publish / archive /
  sign-off / hand to / send / upload / coordinator / reviewers / external), then
  every hit read in full with its acceptance boxes and verification method. Result:
  **no other L-01-class defect.** Every other external final step is asserted by an
  acceptance box — P6.32/P7.33/P8.32 box 4 ("handover note exists and the coordinator
  [and Phase 9 lead] ha[s] been notified (record how)"); P2.33 box 4 ("Receipt is
  confirmed by the Phase 3 lead"); P8.28 box 4 and P10.28 box 5 (draft pack "was
  handed to the reviewers"); P9.15 box 5, P10.09 box 5, P10.10 box 5, P10.16 box 5,
  P10.18 box 5, P10.24 box 5, P10.29 box 5, P10.30 box 5, P10.33 box 5 (each asserts
  its hand-to / file-into step) — or by a consumer-side check: P0.16 step 4
  (cross-reference OQ-01 in the Phase 1/2 CONTEXT files "via the handover, P0.33")
  is asserted by P0.33 box 2 (OQ-01 listed first among the ten inherited open items)
  and P0.33's verification cross-check against the Phase 1 CONTEXT "Prior-phase
  outputs consumed" section; P6.23's backup rule is "checked by P6.31". The
  remaining keyword hits are record-into-own-deliverable steps ("Record X", "File
  … as a finding") whose acceptance boxes assert the recording. The patcher's
  sweep result stands.
- **Other 9 phases' exit-gate subtasks (read in full):** P0.32/P1.31/P2.32 are exit-gate
  reviews recording a gate outcome, never "CHECKLIST.md is complete"; P3.32/P4.32/P5.32
  state only the entry condition; P6.31 defines the bundle-completeness check; P7.32 is
  a pre-check; P8.31 is an audit and P8.32's verification is a read ("Inspect the
  handover note against CHECKLIST.md"). None claims whole-checklist completion. The
  only "CHECKLIST.md is complete with evidence per item" boxes in the ledger are the
  two scoped P9.31/P10.31 boxes (`:735`/`:738`), and the only CHECKLIST "Exit-gate
  checklist complete" boxes (Phase 9 `:54`, Phase 10 `:55`) both carry "except the
  handover box".
- **Traces:** by my single-`§` regex over all 55 phase files, **719 `system_design §`
  refs and 324 `main.md §` refs** (my 719 differs from iteration-05's 720 by one
  extraction-method artefact — a `§§`-range/table cell — and changes nothing, since
  **every extracted section number resolves to a real heading**: 0 unresolvable
  `system_design §` refs; the only 6 `main.md §1` mentions are the correct negative
  examples stating that no §1 exists (P0.29, P2.30 risk line, Phase 0
  PLAN/CONTEXT/CHECKLIST). Context files 01–15 are all referenced; ADR-001–012 and
  OQ-01–OQ-35 are all mentioned in at least one phase ledger; handover subtasks present
  in all 11 phases. The only uncited system_design section is bare §3 (only
  §3.1/§3.2/§3.3 plus `§§1–20` ranges) — §3's content is the competitive-landscape
  overview carried by its three subsections, all traced (P0.05/P0.06/P0.07). Source
  line counts re-checked with `wc -l`: main.md 518 lines, system_design.md 2,110 lines,
  context 01–15 + README 2,689 lines — all as claimed.
- **Semantic spot-checks against the foundation text, all read verbatim by me this
  round:** §7.2 nine node types / eight relations (P2.16/P2.17 list them verbatim —
  Project, POU, Function block instance, Variable, PLC task, Physical I/O, Robot
  signal, Interface contract, Test; Calls, Reads, Writes, Schedules, Maps to I/O,
  Implements contract, Exercises, Asserts); §11.1 thirteen manifest fields (counted
  from the §11.1 table; P6.31 step 1(a) "all 13 fields"); §5.6 six mutation operators
  (counted from the §5.6 list; P9.01–P9.02); §14.4 seven reference mutations (P9.07
  step 1 lists exactly the seven from §14.4: remove a machine-ready condition;
  reverse a comparison; modify a timeout; invert a permission output; remove a fault
  transition; accept a duplicate request; change a retained function-block state).
  Carried from prior rounds, not re-opened by me: §12.2 eleven controls, §15.4 five
  aims + three questions, §16 Gate 5 six elements, §17 eight winner criteria, §20
  milestone inputs/outputs/acceptance items, §8.1 ten inputs, §14.3 ten scenarios,
  §8.5 six result values + five scope fields, main.md §12 five go/no-go items + stop
  condition first, §9.1 four parts / §9.3 five parts.
- **Hard rules:** CellGuard 26 hits, each line read — all prohibition / negation /
  stale-quote-correction contexts; no CellGuard use as a product name. "70% faster"
  13 hits — all prohibitions. "8 hours" / "44 minutes" 6 hits each — all the recorded
  main.md error / the precise "8h 07m 44s → 44m 11s, f7, FDC-based only" figure, never
  as a target. Vendor-neutral(ity) 25 hits — all prohibitions, the §1 scoped rule, or
  non-goals (the three non-negated hits are the P0 verification-method grep line, the
  P8.30 risk line quoting the false claim "OPC UA makes us vendor-neutral" as a
  failure mode, and the P9 PLAN non-goal "a universal vendor-neutral test runner").
  `certif` targeted grep for "is certified / establishes compliance / proves
  compliance / certification achieved" returns 0 hits. Reduced-time-proves-safe grep
  ("proves … safe", "safe to omit", "faster … proves") returns 0 non-negated hits.
  `UNVERIFIED` 155 lines in the ledger (excl. `_iterations/`) — sampled across phases,
  every case labels an open item as open, none presented as fact. "not independently
  verified": 1 hit remains — Phase 9 RESEARCH:88, the Ugarte et al. 2025 paper's
  venue/article details, correctly labelled PARTIALLY VERIFIED with "background only"
  use. No unqualified PASS: every sampled hit is a scoped definition, a negation, or
  the §8.5 table; the P9.31/P10.31 "verdict PASS" is a gate verdict conditioned on
  every checklist item except the handover box evidenced, with a partial gate recorded
  as NOT MET.
- **Prior-round fix verification (spot-check of every iteration-01–04 finding against
  the file it patches):** H-01/H-02 (P2.16/P2.17 verbatim §7.2 — re-checked above);
  H-03 (P3.10 still PLACEHOLDER, re-execution triggers in P4.01/P4.11 step 5, no Phase 4
  dependency); H-04 (P8.32 objective "Gate 5 is NOT closed here"; MASTER §2 "Phase 8
  OWNS Gate 5 execution; Phase 10 re-verifies and verdicts"); H-05 (P8.18 step 6
  "Phase 9 extends this harness with group E only (P9.11)"; P9.11 "Extend the Phase 8
  harness … do not rebuild groups A–D"); M-01 it-01 (rusqlite 0.43.0 published
  2026-11-15 recorded, pin stays 0.42.0); M-02 it-01 (Phase 3 CHECKLIST has individual
  P3.06–P3.09 boxes); M-03 it-01 (22 forward edges, re-counted above); L-03 it-01
  (P5.20 title "eight criteria"); L-04 it-01 (P6.02 and P6.27 both carry a Deliverable
  field); L-05 it-01 (P0.28 step 1 attributes OQ-07/OQ-19/OQ-18 to "P0.28 (this
  subtask)"); L-06 it-01 (P0.24: OQ-21 "owned by Phase 4 contract work", scenario
  suite "inputs to Phase 4"); L-07 it-01 (P9.32 title "Handover to Phase 10 (pilot
  verification + release hardening)"); L-08 it-01 (Phase 8 RESEARCH §5: "'regression
  workflows' wording NOT restored", SIMIT UNVERIFIED); L-09 it-01 (P2.16 step 4 cites
  P2.19, the supported subset); L-10 it-01 (TIA Test Suite links point at v21 docs
  pages); H-01 it-02 (P10.23 Dependencies include P10.28; P10.28 Dependencies are
  P10.01–P10.22, no P10.23 — no cycle); L-01 it-02 (Beremiz "not independently
  verified" survives only at Phase 9 RESEARCH:88, correctly labelled); L-02 it-02
  (README rule 3 states 22 forward dependencies — re-counted, correct); L-04 it-02
  (Phase 8 header: "Every subtask has an ID (`P8.01`…`P8.33`)"); M-01 it-03 (P10.31
  Dependencies `P10.01–P10.30, P10.33` — P10.33 present); L-01 it-03 ("last subtask"
  hits only the 3 Phase 3/4/5 RESEARCH.md lines describing the FlexCore template's
  *format*, explicitly excluded); L-02 it-03 (P8.31 risk: "the audit is a Gate 5 input
  (carried into the handover, P8.32 — it is not a component of the P8.33 final pack)");
  M-01/M-02 it-04 (re-verified in the iteration-05 table above; counts re-derived
  this round). The one residual from a prior round is it-02 L-03 ("MASTER status line
  and §3 still say v1"): the status line is now v6, but §3 still names the wrong
  version — now v5 instead of v1 — which is this round's L-01.
- **Gaps checked and NOT found:** go/no-go five items (P10.05–P10.09 + verdict P10.10
  with stop condition first); Gate 0 spikes A/B/C (P0.17 plan; P5.17–P5.19 run; P5.20
  eight criteria; P5.21 decision); licence UNDECIDED (OQ-04) with the Gate 5 audit
  circularity recorded; main.md §11 three decisions recorded as reopened/contradictory
  (OQ-01, §17) rather than frozen; every system_design top-level section (§§1–20) is
  referenced at least once in a phase ledger; MASTER §2 Phase 8/9/10 exits consistent
  with the H-04 ownership ruling; iteration-01–05 files unedited by the v6 patch
  (mtimes 08:15–09:03, pre-dating the v6 ledger edits at 09:03:03–09:03:09; the
  iteration-05 patch-log at 09:03:53 post-dates the edits, as a patch log should).
  No `FINALIZATION.md` exists anywhere in `ledger/`, correctly.
- **Stale-claim sweeps (whole ledger, excl. `_iterations/`):** `356 subtasks`, `1,533`,
  `1,528`, `21 forward`, `20 forward`, `18 forward`, stale `P8.01–P8.32` /
  `P10.01–P10.32` ranges, `mirrors P8.31`, `Gate 5 input (P8.33 final pack)` —
  **0 hits each**. The only `1,538` / `1,906` / `368` hits are the two correction-history
  paragraphs (MASTER:35, README:74) that record the wrong v1–v4 figures as wrong.
  The only `last subtask` hits are the three Phase 3/4/5 `RESEARCH.md` lines describing
  the FlexCore template's *format*. The only `v4` hits are the v4 patch-history lines
  in MASTER/README and `actions/upload-artifact@v4` (a real GitHub Actions major
  version). The only `TODO`-family hit is P1's "hash algorithm TBD by P1.15, manifest
  JSON schema TBD by P1.16" — a legitimate forward reference to owning subtasks, not
  an open TODO. All other "v5" hits in phase files are legitimate (context v5, product
  versions v5.0/5.1, sequencing-note version tags such as "(v5, M-01 it-04)").
- **Research re-verified live by me (see iteration-log.md for URLs/statuses):** NIST SP
  800-82 Rev. 4 Initial Public Draft 21 Sep 2026, comments due 30 Nov 2026, Rev. 3 final
  Sep 2023 still in force — CONFIRMED (NIST CSRC drafts-open-for-comment listing);
  ISO 10218-2:2025 Ed. 2, published 5 Feb 2025 — CONFIRMED (DPS Albania entry).
  Carried from prior rounds, not re-opened by me: Dantas Zenodo v1.5.2, rusqlite 0.43.0
  (2026-11-15), Beremiz v1.6.2 (2026-11-08), TIA Test Suite v21 pages,
  IEC 62443-4-1:2018.

---

## LOW

### L-01 (it-06) — Stale "v5" version labels survive the v6 patch in MASTER §3, the README status, and the corrected-history ranges

- **Files:**
  - `ledger/MASTER_LEDGER.md:57` — "The ledger is done (FINALIZED) only when a fresh
    independent review returns zero findings. Until then it is v5 under review, however
    many findings have been patched."
  - `ledger/README.md:70–71` — "All 1,516 acceptance boxes and 360 checklist boxes
    (1,876 total) in v5 / are unchecked." (the "in v5" wraps across the line break)
  - `ledger/MASTER_LEDGER.md:35` — corrected history reads "v3/v4/v5 1,516" (acceptance),
    "v3/v4/v5 360" (checklist), "v3/v4/v5 1,876" (grand total) — three ranges on one line.
  - `ledger/README.md:77–80` — the same history reads "v3–v5 1,516", "v3–v5 360",
    "v3–v5 1,876" — three ranges.
- **What is wrong:** the ledger is v6 — MASTER:3 says "Status: v6 — NOT FINALIZED",
  MASTER:8 and README:7 carry the v6 patch line — but the sentence that states what
  version is under review still says v5, the sentence that states which version the
  boxes belong to still says v5, and the history ranges that say which versions share
  the true counts still end at v5. The counts themselves are correct and unchanged in
  v6 (the v6 patch was verification-method wording only, zero count cost — re-counted
  this round), so the ranges should read v3–v6 (MASTER: "v3/v4/v5/v6"; README: "v3–v6").
  A reader checking the current version against either file is told the wrong version.
- **Why it is Low, not Medium:** no subtask, gate, dependency, or count is affected —
  the numbers are right and the status lines are right; only the version labels in two
  sentences and the history ranges are stale. It is the same class iteration-02
  classified Low (L-02 it-02: README rule 3 still stating v1 counts; L-03 it-02:
  MASTER status line and §3 still saying v1), and the v6 patch repeated the pattern:
  it updated the status lines and patch history without the §3 sentence or the ranges.
- **Fix:** in MASTER:57 change "it is v5 under review" to "it is v6 under review"; in
  README:70–71 change "in v5 / are unchecked" to "in v6 / are unchecked"; extend the
  three history ranges in MASTER:35 ("v3/v4/v5" → "v3/v4/v5/v6") and the three in
  README:77–80 ("v3–v5" → "v3–v6"). No count changes anywhere. (The v6 patch lines
  themselves, the "context v5" references, and the "(v5, M-01 it-04)" sequencing-note
  tags are correct as written and must not be touched.)

---

## Observations, not findings

1. **Iteration-05 observation 1 — MASTER §3 states the phase-done rule without the
   handover scoping: ruled NOT a finding, again.** (`MASTER_LEDGER.md:55`: "A phase is
   done only when its `CHECKLIST.md` exit-gate items are each evidenced and its
   handover subtask … is complete.") I re-read it fresh and agree with iteration-05's
   ruling. The sentence states an end-state condition, not an assignment of who
   evidences what — and as an end-state condition it is true: at phase completion
   every exit-gate item *is* evidenced, the handover box by the handover itself, and
   the handover subtask *is* complete. The assignment lives where a worker actually
   acts on it: P9.31/P10.31 step 1, step 5, deliverable, and acceptance box 1 (all
   scoped, re-verified above), README rule 4 (`README.md:109–115`, scoped), P9.32/P10.32
   step 6 plus the verification methods that now assert it, and the Dependencies lines
   that exclude the handover with sequencing notes explaining the cycle. No worker
   following the subtasks can be misdirected by §3 into adding P9.32/P10.32 to the gate's
   Dependencies. The asymmetry with README rule 4 is real but is polish: a parenthetical
   in §3 would remove it, and it does not change any action, verdict, or count. Not
   flagged. (Note: this observation is independent of L-01 above — L-01 is the wrong
   version number in the *next* §3 bullet, line 57, not the scoping of line 55.)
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
5. **P9.32/P10.32 Inputs lines name the gate subtask twice** (P9.32: the "P9.01–P9.31
   outputs" range plus "the P9.31 exit-gate record"; P10.32 likewise for P10.31) — a
   range-expansion duplicate in my parser output, not a ledger defect: the Inputs line
   reads naturally and the duplicate carries no second meaning. Not flagged.

---

## What a re-review must confirm

1. L-01 (it-06) resolved: MASTER:57 reads v6, README:70–71 reads v6, and the history
   ranges in MASTER:35 and README:77–80 read v3–v6 (counts unchanged); no other
   version label touched (v6 patch lines, "context v5", sequencing-note tags stay).
2. No new subtask IDs renumbered; subtask count still 357; checkbox counts still
   1,516 / 360 / 1,876 unless a fix deliberately changes them (in which case MASTER:35,
   MASTER:9, and README:70–83 must all be restated together); dependency graph re-run
   over Dependencies **and** Inputs with zero real cycles; no `FINALIZATION.md` written
   before a fresh review returns zero findings.
