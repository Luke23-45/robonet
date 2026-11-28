# Workcell CI Ledger v7 — Independent Review, Iteration 07: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
against `docs/foundations/main.md`, `docs/foundations/system_design.md`, and
`docs/context/` v5 (README + 01–15).
Prior rounds verified item by item: `_iterations/iteration-06/findings.md` (1 finding)
and `_iterations/iteration-06/patch-log.md` (the patcher's claims for it) — and, by
spot-check, every finding from iterations 01–05 against the file it patches (see
"Prior-round fix verification" below). The v7 patcher's script `/tmp/verify-v7.py`
was not present on this machine and was not relied on: every count and graph result
below was re-derived with my own scripts (see `iteration-log.md`), written fresh for
this review.
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The iteration-06 fix is fully applied as claimed, carried to v7 correctly (see the
verification table below), and the counts, the dependency graph, the traces, and the
hard rules all re-verify. But a fresh review must return zero findings before
finalization, and this round returns three new ones — two Medium, one Low.

The most serious is M-01: the P3.10 re-execution — the step that re-derives the
contract/test edges against the frozen Phase 4 schema and clears the Gate 2
PLACEHOLDER status — has no closer anywhere in the ledger. P4.01 and P4.11 record
that the trigger "is recorded", but no subtask, acceptance box, verification method,
CHECKLIST item, or gate asserts that the re-execution ever happened or that the
placeholder cleared. The work is assigned to "the Phase 3 owner" with no owning
subtask, and no later phase consumes or checks the re-executed record, so the
re-execution can silently never happen while every gate still reads as met — and
downstream selection would keep running on sketch-based contract/test edges.

M-02 is systematic, not isolated: 55 Dependencies lines name a prior phase in free
text ("Phase 5 backend", "Phase 4 contracts/tests", "Phase 6") with no owning
subtask ID, so the dependency-graph verification the ledger claims — zero cycles,
zero dangling refs — does not cover them, and several name ambiguous artefacts.
L-01 is small: `README.md:159` points to `_iterations/ITERATION_LOG.md`, a summary
file that does not exist.

## Counts by severity

| Severity | Count |
|---|---|
| Critical (would make a release decision unsafe) | 0 |
| High (a claim a subtask would act on, or a missing proof for a gate) | 0 |
| Medium (stale detail a re-verify rule would catch, or a wrong declaration on a gate subtask) | 2 |
| Low (precision polish or an already-flagged open verification) | 1 |
| **Total** | **3** |

Severity per `README.md`: Critical = would make a release decision unsafe;
High = a claim a subtask would act on, or a missing proof for a gate;
Medium = stale detail a re-verify rule would catch;
Low = precision polish or an already-flagged open verification.

## Iteration-06 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| L-01 (it-06) | Stale "v5" version labels in MASTER §3, the README status, and the corrected-history ranges | **FIXED** | `MASTER_LEDGER.md:58` now reads "Until then it is v7 under review"; `README.md:71` reads "All 1,516 acceptance boxes and 360 checklist boxes (1,876 total) in v7"; the three history ranges in `MASTER_LEDGER.md:36` read "v3/v4/v5/v6/v7 1,516 / 360 / 1,876" and the three in `README.md:78/80/81` read "v3–v7 1,516 / 360 / 1,876". Counts unchanged and re-counted exactly this round (1,516 / 360 / 1,876 — see verified-and-passed). Status lines are v7 (`MASTER_LEDGER.md:3`, `README.md:8` v7 patch line). Whole-ledger sweep (excl. `_iterations/`): `it is v5` → 0 hits; `in v5` → 1 hit, and it is the Visual Components product version `v5.0/5.1` in `phase-05-execution-backends/RESEARCH.md:31`, not a ledger version; `v3–v5` → 0 hits; `v3/v4/v5 ` (range ending at v5) → 0 hits; `it is v6` / `in v6` / `Status: v6` → 0 hits. No remaining bare `v5`/`v6` anywhere in MASTER or README describes the current ledger version: the only bare `v5`/`v6` hits there are the v5/v6 patch-history lines and the `context v5` references, all correct as written. Bare `v7` hits in MASTER+README: 15 occurrences on 9 lines — `MASTER_LEDGER.md:3, :9 (×3 occurrences), :36 (×3 ranges), :58` and `README.md:8 (×3 occurrences), :71, :78, :80, :81` — exactly the intended lines (the patch log's "9 lines" counts lines, not occurrences). No phase file names a ledger version (grep for `ledger v[67]` / `version v[67]` / `it is v[67]` over `phase-*/`: 0 hits). |

**Iteration-06 tally: 1 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED.**

### Ruling on the patcher's deviation (carrying the fix to v7, not v6 as literally written)

**The deviation was correct.** The finding's fix text says "v5→v6" and "extend the six
history ranges to v6", written while the ledger was v6. The patch itself creates v7
(status lines + patch lines), so applying the literal v6 would have left the two
sentences and the six ranges stale again the moment the patch landed — exactly the
recurrence the finding warns about (and the third occurrence of this class:
iteration-02 L-02/L-03 flagged stale v1 labels; iteration-06 flagged stale v5
labels). The carry to v7 is legitimate because the counts are unchanged in both v6
and v7 (the v6 patch was verification-method wording only; the v7 patch is
label-only), so v6 and v7 both belong in the ranges. No count was changed, and no
other version label was touched except the status/patch lines. A re-review must not
"correct" the ranges back to v6.

---

## Verified-and-passed (so the findings below are read in proportion)

- **Subtask counts (my own scripts):** 357 subtasks by `## P<N>.<nn>` headings —
  33/32/33/32/32/32/32/33/33/32/33, exactly as claimed; sequences complete per phase,
  no duplicates, no gaps; no duplicate subtask titles anywhere in the ledger (357
  titles, 357 unique).
- **Acceptance boxes, true count (line-start):** **1,516 real checkboxes**, per phase
  130/133/132/119/127/128/137/148/136/160/166 — exactly the MASTER:36 / README:70–83
  table. Occurrence method reproduces **1,538**; the 22-difference is exactly 2 prose
  mentions per phase-ledger header. **0 boxes are checked** in all phase ledgers and
  checklists (line-start `- [x]`: 0; the single `- [x]` in the tree is `README.md:68`,
  inline documentation of the convention, not a line-start box).
- **CHECKLIST boxes, true count (line-start):** **360 real checkboxes**, per phase
  33/32/33/32/33/33/33/33/33/32/33; grand total of real checkboxes **1,876**. Occurrence
  method reproduces **368**; the 8-difference is exactly 1 header mention per CHECKLIST
  in Phases 3–10.
- **History arithmetic re-derived, not copied:** P8.33 carries exactly 5 boxes and
  P10.33 exactly 5 (counted from their subtask blocks); P8.28 keeps 4 boxes, P10.28
  keeps 5. v1 acceptance 1,506; v2 1,511; checklist v2 359; grand totals v2 1,870,
  v3/v4/v5/v6/v7 1,876 — all match MASTER:36 / README:77–81 as *values*; the ranges
  now also read correctly (see the it-06 table above).
- **CHECKLIST-to-subtask mapping (box level, re-run with a corrected script — my first
  run globbed the wrong file and is disregarded):** **every one of the 357 subtasks is
  named in at least one box of its phase CHECKLIST**; the only boxes naming no subtask
  are the 3 "Exit-gate review held" items in Phases 3/4/5 — confirming the corrected
  figure of 3.
- **Subtask template:** all 357 subtasks carry objective, trace (labelled `Trace:` or
  `Foundation trace:` — 259 + 98 = 357), inputs, steps, deliverable, acceptance
  criteria, owner, dependencies, verification, risks — script-checked with a fresh
  heading-position parser, 0 missing. (My first parser run reported P6/P7/P8 "Trace"
  missing: a parser artefact — those phases use lowercase `Foundation trace:` and my
  regex was case-sensitive. Re-checked case-insensitively: 0 missing.) No subtask has
  zero acceptance boxes (per-subtask box counts: min 3, max 6; P7.10 has 6, P10.32 has
  6, all others 3–5).
- **Dependency graph (my own parser, ranges expanded, `None` = empty, Tarjan SCC,
  markdown markers stripped before the `None` check so P3.17's
  "None (may run in parallel with P3.01–P3.16)" parses as empty):**
  Dependencies-only: **0 cycles, 0 dangling refs, 0 self-loops, 0 cross-phase forward
  edges, 22 forward same-phase edges, every source with a sequencing note** — the exact
  22-edge list iterations 05/06 recorded (P3.06→P3.17; P4.04→P4.16, P4.05→P4.18,
  P4.09→P4.11, P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27;
  P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33;
  P9.11→P9.14, P9.11→P9.15, P9.12→P9.13; P10.23→P10.28, P10.29→P10.33, P10.31→P10.33,
  P10.32→P10.33), matching README rule 3's "22 forward dependencies". Union
  (Dependencies + Inputs): exactly **4 strongly-connected groups** — {P8.21, P8.22,
  P8.23}, {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26} — the same groups
  iterations 03/04/05/06 ruled genuinely broken, re-read by me in full this round
  (P3.10's Inputs state P4.01/P4.11 "do not exist yet at Phase 3 time and are NOT
  dependencies", every edge PLACEHOLDER with mandatory re-execution, and P4.01 step 5 /
  P4.11 step 5 both record the trigger; P8.23 Dependencies `None`, its Inputs label
  the P8.21 population as during, not a prerequisite, and P8.21/P8.23 both carry
  sequencing notes; P3.30 and P4.15 label their forward refs "as a cross-reference,
  not a dependency"). Forward/later-phase Inputs-only refs: exactly the 5
  iteration-03/04/05/06 list (P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16,
  P4.15→P5.26), all labelled non-prerequisites; cross-phase Inputs refs total 92, all
  others pointing backwards or covered by a Dependencies edge. — **Caveat that is now
  M-02:** this graph covers ID-form refs only. 55 Dependencies lines name a phase in
  free text and are invisible to the parser (see M-02).
- **Final-step sweep (my own, the L-01 it-05 class, all 357 subtasks):** keyword scan
  over every subtask's last step (CHECKLIST / handover / notify / publish / archive /
  sign-off / hand to / send / upload / coordinator / reviewers / external), then every
  hit read with its acceptance boxes and verification method. Result: **no other
  L-01-class defect.** Every external final step is asserted by an acceptance box —
  P2.33 box 4 (receipt confirmed by the Phase 3 lead, verified also by its
  verification method); P6.32/P7.33/P8.32 box 4 (handover note exists and the
  coordinator / Phase 9 lead has been notified); P8.28 box 4 and P10.28 box 5 (draft
  pack "was handed to the reviewers"); P8.29 box 4 ("OQ-03 is carried forward");
  P9.15 box 5, P10.09 box 5, P10.16 box 5, P10.18 box 5, P10.24 box 5, P10.29 box 5,
  P10.30 box 5, P10.33 box 5 (each asserts its hand-to / file-into step) — or by a
  consumer-side check: P0.16 step 4 (cross-reference OQ-01 "via the handover, P0.33")
  is asserted by P0.33 box 2; P6.23's backup rule is "checked by P6.31". The remaining
  keyword hits are record-into-own-deliverable steps whose acceptance boxes assert
  the recording. The it-05 fix itself is intact (see the table above). — **Caveat
  that is now M-01:** the P3.10 re-execution trigger is a step-5 instruction in
  P4.01/P4.11, not a final step, so this sweep did not catch it; it is caught by the
  cross-phase obligation check in M-01 instead.
- **Other 9 phases' exit-gate subtasks (read in full):** P0.32/P1.31/P2.32 are exit-gate
  reviews recording a gate outcome, never "CHECKLIST.md is complete"; P3.32/P4.32/P5.32
  state only the entry condition; P6.31 defines the bundle-completeness check; P7.32 is
  a pre-check; P8.31 is an audit and P8.32's verification is a read ("Inspect the
  handover note against CHECKLIST.md"). None claims whole-checklist completion. The
  only "CHECKLIST.md is complete with evidence per item" boxes in the ledger are the
  two scoped P9.31/P10.31 boxes, and the only CHECKLIST "Exit-gate checklist complete"
  boxes (Phase 9, Phase 10) both carry "except the handover box".
- **Traces:** by my own extraction over all 55 phase files (ranges expanded):
  **805 `system_design §` refs and 349 `main.md §` refs** (my 805 differs from
  iteration-06's 719 by extraction method — I expand `§§1–20` ranges and count all 55
  files; the difference is method, not substance — and **every extracted section
  number resolves to a real heading**: 0 unresolvable `system_design §` refs; the only
  6 `main.md §1` mentions are the correct negative examples stating that no §1 exists
  (P0.29 steps, P2.30 risk line, Phase 0 PLAN/CONTEXT/CHECKLIST). Every system_design
  section (§§1–20 including all subsections) is cited at least once — bare §3 only via
  `§§1–20` ranges, its content carried by §3.1/§3.2/§3.3, all traced (P0.05/P0.06/
  P0.07). Context files 01–15 are all referenced; ADR-001–012 and OQ-01–OQ-35 are all
  mentioned in at least one phase ledger; handover subtasks present in all 11 phases.
  Source line counts re-checked with `wc -l`: main.md 518 lines, system_design.md
  2,110 lines, context 01–15 + README 2,689 lines — all as claimed.
- **Semantic spot-checks against the foundation text, all read verbatim by me this
  round:** §7.2 nine node types / eight relations (P2.16/P2.17 list them verbatim);
  §11.1 thirteen manifest fields (counted from the §11.1 table; P6.01 "all 13 fields"
  — note §11.1's Result lists five values, and P6.01 correctly points the result field
  at the §8.5 six-value vocabulary instead); §5.6 six mutation operators; §14.4 seven
  reference mutations (P9.07 step 1 lists exactly the seven); §12.2 eleven controls
  (counted from the §12.2 table; P10.18 box 1 "All eleven §12.2 controls"); §8.1 ten
  inputs (counted; P2.30 step 2 checks them verbatim); §15.4 three questions + five
  aims (P10.03 reproduces all five aims and all three questions verbatim, caveat
  included); §8.5 six result values + five scope fields (P6.16 reproduces the table
  verbatim); main.md §12 five go/no-go items + stop condition first (P10.05–P10.10);
  §16 Gates 0–5 (six gates); §17 eight winner criteria (P5.20 title "eight criteria");
  §9.1 four parts / §9.3 five parts (P4.01/P4.11); §15.2 four formal metrics
  (R_T, D_M, P_S, R_S) + seven additional measures, and main.md §8 seven metrics
  (both lists per context 13; P3.27 reconciles them with the non-equivalence rule);
  §20 first milestone — 4 inputs, 6 outputs, 5 acceptance items — all reproduced
  exactly in P10.04, including the "starts becoming a real engineering product"
  standard and the dashboard/adapters/AI exclusion; ADR-001–012 transcribed in P0.14
  step 1 with decisions matching the §18 table verbatim.
- **Hard rules:** CellGuard 27 hits (see observation 5 for the +1 vs iteration-06),
  each line read — all prohibition / negation / stale-quote-correction contexts; no
  CellGuard use as a product name. "70% faster" — all hits are prohibitions. "8 hours"
  / "44 minutes" — only the recorded main.md error and the precise "8h 07m 44s → 44m
  11s, f7, FDC-based only" figure, never as a target. Vendor-neutral(ity) 25 hits by
  the `vendor.neutral` regex (19 hyphenated + 6 "vendor neutrality" space forms) — all
  prohibitions, the §1 scoped rule, or non-goals (the three non-negated hyphenated
  hits are the P0 verification-method grep line, the P8.30 risk line quoting the false
  claim "OPC UA makes us vendor-neutral" as a failure mode, and the P9 PLAN non-goal
  "a universal vendor-neutral test runner"). `certif` targeted grep for "is certified
  / establishes compliance / proves compliance / certification achieved" returns 0
  non-negated hits (the only "certified" hits are the P9.32/P10.32 boxes "No Phase
  9/10 output is described as final, certified, or complete/v1.0" and README's "The
  product is not certified"). Reduced-time-proves-safe grep returns 0 non-negated
  hits. `UNVERIFIED` 155 lines in the ledger (excl. `_iterations/`) — sampled across
  phases, every case labels an open item as open, none presented as fact.
  "not independently verified": 1 hit remains — Phase 9 RESEARCH:88, the Ugarte et al.
  2025 paper's venue/article details, correctly labelled PARTIALLY VERIFIED with
  "background only" use. No unqualified PASS: every sampled hit is a scoped
  definition, a negation, or the §8.5 table; the P9.31/P10.31 "verdict PASS" is a gate
  verdict conditioned on every checklist item except the handover box evidenced, with
  a partial gate recorded as NOT MET.
- **Prior-round fix verification (spot-check of every iteration-01–05 finding against
  the file it patches):** H-01/H-02 it-01 (P2.16/P2.17 verbatim §7.2 — re-checked
  above); H-03 (P3.10 still PLACEHOLDER, re-execution triggers in P4.01/P4.11 step 5,
  no Phase 4 dependency — but see M-01 for what the triggers lack); H-04 (P8.32
  objective "Gate 5 is NOT closed here"; MASTER §2 "Phase 8 OWNS Gate 5 execution;
  Phase 10 re-verifies and verdicts"); H-05 (P8.18 step 6 "Phase 9 extends this
  harness with group E only (P9.11)"; P9.11 "Extend the Phase 8 harness … do not
  rebuild groups A–D"); M-01 it-01 (rusqlite 0.43.0 published 2026-11-15 recorded,
  pin stays 0.42.0); M-02 it-01 (Phase 3 CHECKLIST has individual P3.06–P3.09 boxes);
  L-03 it-01 (P5.20 title "eight criteria"); L-04 it-01 (P6.02 and P6.27 both carry a
  Deliverable field); L-05 it-01 (P0.28 step 1 attributes OQ-07/OQ-19/OQ-18 to "P0.28
  (this subtask)"); L-06 it-01 (P0.24: OQ-21 "owned by Phase 4 contract work", scenario
  suite "inputs to Phase 4"); L-07 it-01 (P9.32 title "Handover to Phase 10 (pilot
  verification + release hardening)"); L-08 it-01 (Phase 8 RESEARCH §5: "'regression
  workflows' wording NOT restored", SIMIT UNVERIFIED); L-09 it-01 (P2.16 step 4 cites
  P2.19, the supported subset); L-10 it-01 (TIA Test Suite links point at v21 docs
  pages — link targets not re-fetched this round); H-01 it-02 (P10.23 Dependencies
  include P10.28; P10.28 Dependencies are P10.01–P10.22, no P10.23 — no cycle); L-01
  it-02 (Beremiz "not independently verified" survives only at Phase 9 RESEARCH:88,
  correctly labelled); L-02 it-02 (README rule 3 states 22 forward dependencies —
  re-counted, correct); L-04 it-02 (Phase 8 header: "Every subtask has an ID
  (`P8.01`…`P8.33`)"); M-01 it-03 (P10.31 Dependencies `P10.01–P10.30, P10.33` —
  P10.33 present); L-01 it-03 ("last subtask" hits only the 3 Phase 3/4/5 RESEARCH.md
  lines describing the FlexCore template's *format*, explicitly excluded); L-02 it-03
  (P8.31 risk: "the audit is a Gate 5 input (carried into the handover, P8.32 — it is
  not a component of the P8.33 final pack)"); M-01/M-02 it-04 (re-verified in the
  iteration-05 table above; counts re-derived this round); L-01 it-05 (re-verified in
  the iteration-06 table above). The one residual from a prior round is it-06 L-01 —
  now FIXED (see the table above). No other prior-round residual survives.
- **Gaps checked and NOT found:** go/no-go five items (P10.05–P10.09 + verdict P10.10
  with stop condition first); Gate 0 spikes A/B/C (P0.17 plan; P5.17–P5.19 run; P5.20
  eight criteria; P5.21 decision); licence UNDECIDED (OQ-04) with the Gate 5 audit
  circularity recorded; main.md §11 three decisions recorded as reopened/contradictory
  (OQ-01, §17) rather than frozen; every system_design top-level section (§§1–20) is
  referenced at least once in a phase ledger; MASTER §2 Phase 8/9/10 exits consistent
  with the H-04 ownership ruling; iteration-01–06 files unedited by the v7 patch
  (mtimes 08:15–09:10, pre-dating the v7 patch-log at 09:10:47; the iteration-06
  patch-log post-dates the ledger edits, as a patch log should). No `FINALIZATION.md`
  exists anywhere in `ledger/`, correctly.
- **Stale-claim sweeps (whole ledger, excl. `_iterations/`):** `356 subtasks`, `1,533`,
  `1,528`, `21 forward`, `20 forward`, `18 forward`, stale `P8.01–P8.32` /
  `P10.01–P10.32` ranges, `mirrors P8.31`, `Gate 5 input (P8.33 final pack)` —
  **0 hits each**. The only `1,538` / `1,906` / `368` hits are the two correction-history
  paragraphs (MASTER:36, README:75) that record the wrong v1–v4 figures as wrong.
  The only `last subtask` hits are the three Phase 3/4/5 `RESEARCH.md` lines describing
  the FlexCore template's *format*. The only `TODO`-family hit is none (`TODO`/`FIXME`/
  `XXX`: 0 hits). The only `v4` hits are the v4 patch-history lines in MASTER/README
  and `actions/upload-artifact@v4` (a real GitHub Actions major version).
- **Research re-verified live by me (see iteration-log.md for URLs/statuses):** NIST SP
  800-82 Rev. 4 Initial Public Draft 21 Sep 2026, comments due 30 Nov 2026, Rev. 3 final
  Sep 2023 still in force — CONFIRMED (NIST CSRC drafts-open-for-comment listing);
  ISO 10218-2:2025, published 5 Feb 2025 — CONFIRMED (ISO catalogue entry via iTeh);
  IEC 62443-4-1 still 2018 Ed. 1.0, stability date 2027, next edition in preparation —
  CONFIRMED (multiple Oct/Nov 2026 sources; P10.19's handling of the secondary vendor
  "2026 edition" claim is correct in substance). Carried from prior rounds, not
  re-opened by me: Dantas Zenodo v1.5.2, rusqlite 0.43.0 (2026-11-15), Beremiz v1.6.2
  (2026-11-08), TIA Test Suite v21 pages, IEC 62443-4-1:2018 — except the Dantas pin,
  which I attempted to re-verify and could not: the Zenodo API fetch returned HTTP 403
  (see observation 6).

---

## MEDIUM

### M-01 (it-07) — The P3.10 re-execution has no closer: nothing evidences that the placeholder contract/test edges were ever re-derived or that the Gate 2 placeholder status cleared

- **Files:**
  - `ledger/phase-04-contracts-test-specification/ledger_phase_4.md:37` (P4.01 step 5)
    and `:43` (P4.01 acceptance box 4); `:251` (P4.11 step 5) and `:257` (P4.11
    acceptance box 4)
  - `ledger/phase-03-change-impact/ledger_phase_3.md:221` (P3.10 step 5), `:224`
    (P3.10 box 1), `:229` (P3.10 sequencing note); `ledger_phase_3.md` Phase 3
    CHECKLIST `:22`
  - `ledger/MASTER_LEDGER.md:45` (§2 Phase 3 exit)
  - Absent from: P4.31 (contract review gate), P4.32 (handover), Phase 4 CHECKLIST,
    `phase-05-execution-backends/ledger_phase_5.md`, `phase-06-evidence-pipeline/
    ledger_phase_6.md` (0 mentions of P3.10 or PLACEHOLDER in either), and
    `phase-07-cnc-machine-tending/ledger_phase_7.md` (0 references to any P3 subtask)
- **What is wrong:** Gate 2 may close with P3.10's Implements contract / Exercises /
  Asserts edges marked PLACEHOLDER, built on the §9.1/§9.3 illustrative sketches only.
  The ledger correctly records the obligation to re-execute P3.10 once P4.01/P4.11
  freeze — in P3.10 step 5, in P4.01 step 5, in P4.11 step 5, and in MASTER §2
  ("P3.10 MUST be re-executed once P4.01/P4.11 freeze … and the placeholder status
  clears only by that re-execution"). But the only assertions anywhere are that the
  trigger "is recorded": P4.01 box 4 reads "The document states the
  sketch-migration/invalidity rule, and the P3.10 re-execution trigger is recorded";
  P4.11 box 4 reads "The document states the validation-failure rejection rule, and
  the P3.10 re-execution trigger (with P4.01) is recorded." Recording a trigger is not
  evidence the re-execution happened. Nothing in the ledger asserts the re-executed
  P3.10 record exists: no subtask has an acceptance box for it, no verification method
  checks it, no CHECKLIST item names it (Phase 3 CHECKLIST:22 evidences the
  PLACEHOLDER status itself, not its clearing; Phase 4 CHECKLIST has no P3.10 item at
  all), P4.31's four freeze conditions do not include it, and P4.32's handover step 1
  lists only P4.01–P4.31 deliverables while its step 3 inherited open questions do not
  include the placeholder status. The work is assigned to "the Phase 3 owner" (P4.01
  step 5: "the Phase 3 owner re-executes P3.10") with no named owner role, venue, or
  date, and no owning subtask — P3.10 itself is already complete by then. No later
  phase consumes the re-executed record: Phases 5 and 6 never mention P3.10 or
  PLACEHOLDER, and Phase 7 references no P3 subtask at all (its only cross-phase
  subtask refs are to Phase 6). So the re-execution can silently never happen while
  every gate still reads as met — and the mapping rules built on P3.10's edges
  (P3.18 contract mapping, P3.19 contract-to-test mapping, and P4.28 step 2's
  "a changed contract re-derives its test edges (P3.10)") would keep operating on
  sketch-based edges.
- **Why it is Medium, not High:** the obligation is recorded in three places plus
  MASTER, so a careful worker following the subtasks sees the trigger; Gate 2
  explicitly permits closing with PLACEHOLDER, so no gate's own proof is missing; and
  no release decision is rendered on placeholder edges (Gate 5 re-verification is
  evidence-scoped). What is missing is the closure evidence — the same class as
  iteration-05's L-01 (a step with no asserting box), but with wider blast radius:
  this concerns the actual impact-analysis edges downstream selection acts on, not
  bookkeeping. It is not Low, because unlike the handover box (whose evidence is
  asserted by the handover subtask's own verification method), here *nothing* asserts
  it.
- **Fix:** add the closure to Phase 4: either a step + acceptance box in P4.01 or
  P4.11 asserting the re-executed P3.10 record (location + date + the cleared
  placeholder status), or a Phase 4 CHECKLIST item evidencing the re-executed record,
  or a P4.31/P4.32 check that the placeholder has cleared before the Phase 4 exit
  gate closes. Name the owner role for the re-execution. Do not renumber subtasks;
  do not present the trigger-recording boxes as evidence of the re-execution.

### M-02 (it-07) — 55 Dependencies lines name a prior phase in free text with no owning subtask ID, so the dependency-graph verification does not cover them

- **Files:** `ledger/phase-06-evidence-pipeline/ledger_phase_6.md` (10 lines),
  `ledger/phase-07-cnc-machine-tending/ledger_phase_7.md` (16 lines),
  `ledger/phase-08-multiple-backends-level-3/ledger_phase_8.md` (14 lines),
  `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md` (11 lines),
  `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md` (3 lines),
  `ledger/phase-01-rust-foundation/ledger_phase_1.md` (1 line, benign — see below).
  Total 55 lines matching `Dependencies: … Phase [0-9]` across the phase ledgers.
- **What is wrong:** the ledger's own rule is that cross-phase references name the
  owning subtask ID (README traceability rules: "cross-reference the owning subtask
  ID instead"; Phase 4 header: "later phases reference `P4.xx` IDs"). Fifty-four of
  the 55 lines break it. Examples, all verbatim from Dependencies lines:
  - P7.06: "Phase 4 contract schema" — P4.01 (frozen schema + registry)? P4.09
    (reconciliation)? P4.25–P4.26 (reference contract)? P7.09: "Phase 4 test schema"
    — P4.11? P7.21: "Phase 5 backend" — P5.21 (first-backend decision), P5.17–P5.19
    (spikes), or an adapter subtask (P5.01–P5.16)? P7.10–P7.19 scenarios: "Phase 5;
    Phase 6" with no subtask at all.
  - P8.01–P8.03: "Phase 5 adapter interface" — inferably P5.01 ("Freeze the backend
    adapter interface (twelve operations)"), but the line does not say P5.01, so a
    graph check cannot confirm it and a worker must infer it from a title.
  - P6.12/P6.22-class lines: "Phase 4 contracts/tests", "Phase 4 impact outputs",
    "Phase 4 selection outputs", "Phase 5 trace outputs", "Phase 1/2 snapshot
    outputs" — artefact names, not subtask outputs.
  - P9.08: "Phase 5/8 backend capability records"; P9.16: "Phase 1/3 importer";
    P9.11: "Phase 3/4 selection implementation"; P10.11: "Phases 0–9 outputs (verify
    at start which exist)"; P10.16: "RC codebase"; P8.04: "RESEARCH.md §6" as a
    Dependencies value — a research note, not a subtask output.
  - Thirteen subtasks have Dependencies lines containing **no P-ID at all**: P7.27
    ("Gate 0 (coordinator)"), P7.28 ("RESEARCH.md §2"), P8.01, P8.02, P8.03, P8.04,
    P9.08, P9.10 (ISSRE 2023 paper text), P9.16, P10.05 (Gate 0 interview work),
    P10.11, P10.16, P10.19.
  - P9.01's Dependencies line reads "None (first subtask). Consumes the Phase 7 CNC
    reference program and the Phase 3/5 supported-subset records — verify at start
    which subtasks…" — a "None" that then names consumed outputs, with the ledger
    itself admitting the IDs are not pinned there.
  Consequences: (a) the graph check's "0 dangling refs / 0 cycles / 0 cross-phase
  forward edges" covers ID-form refs only — a free-text dependency can neither be
  checked for a cycle nor resolved to a subtask, so the verification claim is
  overstated as written; (b) a worker cannot tell from the Dependencies line alone
  which subtask's output satisfies it, or whether that output is complete.
- **Why it is Medium, not High:** the phase-entry gates backstop ordering (MASTER §2:
  "Do not start a phase whose entry gate is not met"), so a worker cannot start
  Phase 7 before Phase 6's exit is met even though P7.21's "Phase 5 backend" names no
  subtask; and every free-text dependency sits alongside same-phase P-ID dependencies
  that *are* checkable. No wrong ordering is created — only unverifiability and
  ambiguity. It is not Low, because it is systematic (54 substantive lines across 5
  phases, including the whole of Phase 7's scenario execution), it weakens the
  ledger's central checkability claim, and several lines name genuinely ambiguous
  artefacts.
- **Fix:** replace each free-text phase dependency with the owning subtask ID(s)
  (e.g. P7.06 → P4.01; P8.01–P8.03 → P5.01; P7.21 → the specific backend-decision /
  adapter subtask(s); P10.11 → the specific outputs it verifies). Where the consumed
  thing really is a whole phase's exit, say so explicitly ("Phase 5 exit gate met",
  not "Phase 5") and point at the CHECKLIST. Re-run the graph check after the
  replacement and restate the forward-edge count if it changes. The one benign line
  (P1.01: "P0.33 (Phase 1 entry condition met)") needs no change — it already carries
  the ID.

---

## LOW

### L-01 (it-07) — README points to `_iterations/ITERATION_LOG.md`, which does not exist

- **File:** `ledger/README.md:159` — "…each with a `findings.md` recording missing
  subtasks, issues, suggestions, stale research, severity, the exact file + subtask ID
  each item patches, and an applied-vs-deferred log. `_iterations/ITERATION_LOG.md`
  summarises them."
- **What is wrong:** there is no `_iterations/ITERATION_LOG.md` anywhere in `ledger/`
  (`find . -name "ITERATION_LOG*"` returns nothing; `_iterations/` contains only the
  six `iteration-01` … `iteration-06` directories). A reader following README's
  audit-trail description looks for a summary file that was never written. The audit
  trail itself is intact — every iteration has `findings.md`, `iteration-log.md`, and
  `patch-log.md` — so nothing is lost; only the summary README promises is missing.
  No prior round flagged this (grep for `ITERATION_LOG` over all prior
  findings/patch-logs/iteration-logs: 0 hits).
- **Why it is Low:** documentation pointer only; no subtask, gate, count, or decision
  is affected.
- **Fix:** either write `_iterations/ITERATION_LOG.md` summarising iterations 01–07
  (verdict + counts + applied/deferred per round), or correct the sentence to point at
  the per-iteration files. Do not invent a summary that contradicts any iteration's
  `findings.md`.

---

## Observations, not findings

1. **Iteration-05 observation 1 / iteration-06 observation 1 — MASTER §3 states the
   phase-done rule without the handover scoping: ruled NOT a finding, a third time.**
   (`MASTER_LEDGER.md:55`: "A phase is done only when its `CHECKLIST.md` exit-gate
   items are each evidenced and its handover subtask … is complete.") Re-read fresh
   and agreed again: the sentence states an end-state condition, not an assignment of
   who evidences what — and as an end-state condition it is true: at phase completion
   every exit-gate item *is* evidenced, the handover box by the handover itself, and
   the handover subtask *is* complete. The assignment lives where a worker actually
   acts on it: P9.31/P10.31 step 1, step 5, deliverable, and acceptance box 1 (all
   scoped), README rule 4 (scoped), P9.32/P10.32 step 6 plus the verification methods
   that now assert it, and the Dependencies lines that exclude the handover with
   sequencing notes explaining the cycle. No worker following the subtasks can be
   misdirected by §3 into adding P9.32/P10.32 to the gate's Dependencies. Not flagged.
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
5. **CellGuard count: mine is 27, iteration-06's was 26.** I read all 27 lines: every one
   is a prohibition, negation, or stale-quote correction (the extra hit vs iteration-06
   is in the count, not in the ledger — the substance is unchanged, and no line uses
   CellGuard as a product name). Not a finding; recorded here so the next round does
   not treat the 27-vs-26 difference as a new discrepancy.
6. **Dantas Zenodo pin not re-verified by me.** Iteration-01 verified record 24573176 /
   DOI 10.5281/zenodo.24573176 (v1.5.2, 117 benchmarks / 186 variants) via the Zenodo
   API. My attempt to re-open the API record this round returned HTTP 403 (access
   denied on the fetch; see iteration-log §3). I did not retry it through another
   endpoint. The pin stands on iteration-01's check; this round's non-verification is
   a gap in *my* review, not a ledger finding. Not flagged.
7. **P9.32/P10.32 Inputs lines name the gate subtask twice** (P9.32: the "P9.01–P9.31
   outputs" range plus "the P9.31 exit-gate record"; P10.32 likewise for P10.31) — a
   range-expansion duplicate in my parser output, not a ledger defect: the Inputs line
   reads naturally and the duplicate carries no second meaning. Not flagged.
8. **P6.16 step 5** ("PASS is only available when scope type is `full` (or when the
   run's declared scope is explicitly carried with it — never bare)") is consistent
   with §8.5 as written, because the parenthetical carries the scope with the result.
   Not flagged.

---

## What a re-review must confirm

1. M-01 (it-07) resolved: the P3.10 re-execution has an evidencing box, verification
   method, CHECKLIST item, or gate check — somewhere that asserts the re-executed
   record exists and the Gate 2 placeholder status cleared — with a named owner role;
   P4.01/P4.11 trigger-recording boxes are not presented as that evidence.
2. M-02 (it-07) resolved: every Dependencies line names owning subtask IDs (or states
   explicitly that a whole phase's exit gate is the dependency); the graph check is
   re-run and the forward-edge count restated if it changes.
3. L-01 (it-07) resolved: `_iterations/ITERATION_LOG.md` exists and matches the
   per-iteration files, or README:159 no longer promises it.
4. L-01 (it-06) stays fixed: MASTER:58 reads v7 (or the then-current version),
   README status reads the current version, history ranges run through the current
   version; no other version label touched (patch-history lines, "context v5",
   sequencing-note tags stay).
5. No new subtask IDs renumbered; subtask count still 357; checkbox counts still
   1,516 / 360 / 1,876 unless a fix deliberately changes them (in which case MASTER:36,
   MASTER:9, and README:70–83 must all be restated together); dependency graph re-run
   over Dependencies **and** Inputs with zero real cycles; no `FINALIZATION.md` written
   before a fresh review returns zero findings.
