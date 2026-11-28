# Workcell CI Ledger v4 — Independent Review, Iteration 04: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
against `docs/foundations/main.md`, `docs/foundations/system_design.md`, and
`docs/context/` v5 (README + 01–15 + `_review/FINALIZATION.md`).
Prior round verified item by item: `_iterations/iteration-03/findings.md` (3 findings)
and `_iterations/iteration-03/patch-log.md` (the patcher's claims for all 3, plus its
P8.31 check and its P9.31 observation) — and the patcher's verification script
`/tmp/verify-v4.py` was not available to me and not relied on: every count and
graph result below was re-derived with my own scripts (see `iteration-log.md`),
including a fresh parser written after I caught a block-alignment bug in my first
attempt (see log §1).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The v4 patch is real, honest work: **all 3 iteration-03 findings are fully fixed as
claimed**, the P8.31 no-change call is correct, the dependency graph is acyclic
over Dependencies with zero dangling refs and zero cross-phase forward edges, and
the forward count is genuinely 22. But it is not ready to be finalized: two new
Medium findings survive. First, the v4 patch fixed only one leg of the
exit-gate self-reference — P10.31 can now depend on P10.33, but P9.31 and P10.31
both still claim "CHECKLIST.md is complete" while the checklist contains the
handover box, and the handover cannot run until the gate record exists; the
patcher's P9.31 observation is right that adding the handover to the gate's
Dependencies would cycle, and wrong that the pattern is therefore sound — the
fix is a rewording, not a dependency change. Second, the ledger's headline
checkbox counts have been inflated since v1 by the counting method itself:
`count('- [ ]')` counts prose mentions of the checkbox literal in the phase
headers, so the true counts are **1,516 acceptance boxes and 360 checklist
boxes (grand total 1,876), not 1,538 / 368 / 1,906**. Neither finding makes a
release decision unsafe and no false PASS is possible from either, so both are
Medium — but both sit in the master tracker / exit-gate text a worker follows,
and both must be fixed and re-reviewed before finalization.

## Counts by severity

| Severity | Count |
|---|---|
| Critical (would make a release decision unsafe) | 0 |
| High (a claim a subtask would act on, or a missing proof for a gate) | 0 |
| Medium (stale detail a re-verify rule would catch, or a wrong declaration on a gate subtask) | 2 |
| Low (precision polish or already-flagged open verification) | 0 |
| **Total** | **2** |

Severity per `README.md`: Critical = would make a release decision unsafe;
High = a claim a subtask would act on, or a missing proof for a gate;
Medium = stale detail a re-verify rule would catch;
Low = precision polish or an already-flagged open verification. (M-01 below is
rated Medium under the same reasoning as M-01 (it-03): a wrong declaration on a
gate subtask, with no false PASS possible — see the finding. M-02 is rated
Medium as a wrong headline count in the master tracker that a line-based
re-count catches.)

## Iteration-03 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| M-01 | P10.31's Dependencies omit P10.33 | **FIXED** | `ledger_phase_10.md:729` Inputs now read "P10.01–P10.30 outputs; P10.33 (final evidence package); CHECKLIST.md for this phase."; `:744` Dependencies now read "P10.01–P10.30, P10.33."; `:745` new `Sequencing (v4, M-01 it-03)` note states the data flow correctly (P10.33's final package feeds *into* the gate completion via the CHECKLIST P10.33 box and via P10.29). The rejected "mirrors P8.31" justification is gone: grep `mirrors P8.31` over the ledger (excl. `_iterations/`): 0 hits. PLAN §6 item 9 ordering and the Dependencies line now agree. My own Dependencies graph returns 22 forward same-phase edges (21 + P10.31→P10.33), 0 cycles, 0 dangling — the new edge is acyclic (P10.33 Dependencies are P10.23, P10.24–P10.28; nothing leads back to P10.31). |
| L-01 | "Handover is the last subtask" false for Phases 8 and 10 | **FIXED** | `MASTER_LEDGER.md:54` (§3) now reads "its handover subtask (last in execution; in Phases 8 and 10 the final-assembly subtask P8.33/P10.33 is numbered after the handover but executes before it) is complete"; `README.md:95` rule 4 carries the same qualification. Whole-ledger grep `last subtask` (excl. `_iterations/`): only the three Phase 3/4/5 `RESEARCH.md` lines describing the FlexCore template's *format*, explicitly excluded from the finding. |
| L-02 | P8.31 risk line claims the audit is a P8.33 pack input | **FIXED** | `ledger_phase_8.md:703` now reads "Mitigation: the audit is a Gate 5 input (carried into the handover, P8.32 — it is not a component of the P8.33 final pack)." Grep `Gate 5 input (P8.33 final pack)`: 0 hits. P8.33's Inputs are still only P8.28 + P8.27 and its component count is still eight (step 2, acceptance box 1, CHECKLIST box all say eight); P8.32's Dependencies are still `P8.01–P8.31, P8.33`, so the audit genuinely reaches the handover, not the pack. |
| — | P8.31 needs no change (patcher's companion check) | **CONFIRMED** | P8.31's full text re-read (`ledger_phase_8.md:687–703`): step 1 checks main.md §6 exclusions, step 2 the §12.3/§1 limits, step 3 records drift, step 4 verifies repo state — all against P8.01–P8.30 and the Phase 6/7 ledgers (Dependencies/Inputs `P8.01–P8.30; Phase 6/7 ledgers`). No step consumes any P8.33 output. Excluding P8.33 from P8.31's Dependencies is correct as written. |

**Iteration-03 tally: 3 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED.**

---

## Ruling on the v4 patcher's P9.31 observation

The patch log flags, for the re-reviewer, that P9.31 has the same exit-gate shape
as P10.31 (its CHECKLIST contains the P9.32 handover box) but that adding P9.32
to its Dependencies would create a genuine cycle since P9.32 consumes P9.31's
exit-gate record, and concludes the handover-box-in-checklist pattern is uniform
and was left unchanged. **The patcher is right about the cycle and wrong about
the pattern.** Ruling in two parts:

### (a) The cycle claim is CORRECT — adding P9.32 to P9.31's Dependencies would cycle

P9.32's Inputs (`ledger_phase_9.md:749`) are "P9.01–P9.31 outputs; CHECKLIST.md;
the P9.31 exit-gate record", and its Dependencies (`:764`) are `P9.01–P9.31`.
P9.31's step 5 records the gate verdict in the exit-gate record that P9.32
consumes, and P9.32 step 3 carries the open questions "by ID (P9.31 step 4)".
So P9.31 → P9.32 is a real prerequisite edge, and P9.32 → P9.31 would close a
genuine cycle. Unlike P10.33 — which P10.31 can depend on acyclically because
P10.33's Dependencies (P10.23, P10.24–P10.28) never lead back to P10.31 — there
is **no** dependency fix available for P9.31. The patcher was right not to
"fix" it that way.

### (b) The "pattern is sound" conclusion is REJECTED — there is a real gap, and P10.31 shares it on the handover leg

The patcher treated the cycle as settling the question. It does not. The gap is
not in the Dependencies line — it is in the gate subtask's own step 1,
deliverable, and acceptance box 1, which assert CHECKLIST completeness while
the checklist contains a box whose evidence can only exist after the gate
subtask finishes. See finding M-01 (it-04). The same gap exists in P10.31 with
respect to P10.32: the v4 M-01 fix resolved the P10.33 leg only. The correct fix
is a rewording (scope the completion claim to every item except the handover
box, and assign the handover box's evidencing to the handover subtask), not a
dependency change. The pattern is sound in the other 9 phases precisely because
no subtask there claims to complete the whole CHECKLIST (see M-01).

---

## Verified-and-passed (so the findings below are read in proportion)

- **Subtask counts (my own scripts, corrected parser):** 357 subtasks by
  `## P<N>.<nn>` headings — 33/32/33/32/32/32/32/33/33/32/33, exactly as
  claimed; sequences complete per phase, no duplicates, no gaps; no duplicate
  subtask titles anywhere in the ledger.
- **Acceptance boxes, true count:** **1,516 real checkboxes** (lines whose
  stripped form starts with `- [ ]`), per phase
  130/133/132/119/127/128/137/148/136/160/166 — **not 1,538**; see M-02. The
  22-difference is the counting bug, not missing boxes: every subtask's
  acceptance boxes are present (template check below) and **0 boxes are
  checked** (`- [x]`: 0 in all phase ledgers and checklists; the single `- [x]`
  in the tree is `README.md` line 65, documentation of the convention).
- **CHECKLIST boxes, true count:** **360 real checkboxes**, per phase
  33/32/33/32/33/33/33/33/32/33 — **not 368**; grand total of real checkboxes
  **1,876, not 1,906**; see M-02. CHECKLIST-to-subtask mapping re-checked at
  box level: **every subtask is named in at least one box in its phase**; the
  only boxes naming no subtask are the 3 "Exit-gate review held" items in
  Phases 3/4/5 — **not 11 extra boxes** as iteration-02 stated (that figure
  was computed from the same inflated occurrence count).
- **Subtask template:** all 357 subtasks carry objective, trace (labelled
  `Trace:` or `Foundation trace:`), inputs, steps, deliverable, acceptance
  criteria, owner, dependencies, verification, risks — script-checked with the
  corrected parser, 0 missing.
- **Dependency graph (my own parser, ranges expanded, `None` = empty):**
  Dependencies-only: **0 cycles, 0 dangling refs, 0 cross-phase forward
  edges, 22 forward same-phase edges, every source with a sequencing note**
  (P3.06→P3.17; P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16,
  P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27; P8.18→P8.21,
  P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33;
  P9.11→P9.14, P9.11→P9.15, P9.12→P9.13; P10.23→P10.28, P10.29→P10.33,
  P10.31→P10.33, P10.32→P10.33). Union (Dependencies + Inputs): exactly
  **4 strongly-connected groups** — {P8.21, P8.22, P8.23}, {P3.10, P4.01,
  P4.11}, {P3.30, P4.16}, {P4.15, P5.26} — the same five cycles iteration-03
  ruled genuinely broken, with one grouping note: my SCC groups P4.11 with
  P3.10/P4.01 because the loop runs P3.10→P4.11 (Inputs) →P4.01 (Deps)
  →P3.10 (Inputs) as well as P3.10↔P4.01 directly; it is the same H-03
  placeholder break on both legs (P3.10's Inputs state P4.01/P4.11 "do not
  exist yet at Phase 3 time and are NOT dependencies"; P4.01 step 5 and
  P4.11 step 5 both trigger the P3.10 re-execution). Forward/later-phase
  Inputs-only refs: exactly the 5 iteration-03 lists (P3.10→P4.01,
  P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26), all labelled
  non-prerequisites. All other cross-phase Inputs refs (92 total) point
  backwards (earlier phase) or are covered by a Dependencies edge.
- **P10.28/P10.33 and P8.28/P8.33 arithmetic re-counted:** P10.28 step 1 lists
  eleven pre-review groups (P10.12, P10.13, P10.14, P10.15, P10.16–P10.20,
  P10.21, P10.22, P10.10, P10.11, P10.03, P10.04); P10.33 acceptance box 1
  says sixteen (eleven + five post-review components P10.23–P10.27); CONTEXT
  and both CHECKLIST boxes agree. P8.28 step 1 lists seven draft components;
  P8.33 step 2 / acceptance box 1 / CHECKLIST box all say eight (seven +
  the P8.27 review pack). P10.29 step 1 lists eight condition sources
  (P10.10, P10.11, P10.03, P10.04, P10.16–P10.18, P10.17, P10.23, P10.27);
  P2.29 states seven criteria (a)–(g) and lists all seven. P8.33 and P10.33
  each carry exactly 5 acceptance boxes. "P10.28 draft" occurs 4 times, all
  naming the defined draft.
- **Traces:** 719 `system_design §` refs + 324 `main.md §` refs extracted
  from the 55 phase files (iteration-03's 748/331 included MASTER + README);
  **every section number resolves to a real heading** except the 6 `main.md
  §1` mentions, which are all the correct negative examples stating that no
  §1 exists (P0.29, P0.32-adjacent, P2.30, PLAN/CONTEXT/CHECKLIST). Context
  files 01–15 are all referenced; ADR-001–012 and OQ-01–OQ-35 are all
  mentioned in at least one phase ledger; handover subtasks present in all
  11 phases.
- **Semantic spot-checks against the foundation text, all read verbatim by
  me:** §11.1 thirteen manifest fields (P6.31 step 1(a) "all 13 fields");
  §12.2 eleven controls (P10.18); §15.4 five aims + three questions (P10.03,
  P9.31, P7.32); §16 Gate 5 six elements — baseline comparisons, controlled
  mutations, reproducibility tests, static analysis, dependency and licensing
  audits, external engineering review (P10.02); §17 eight winner criteria
  (P5.20); §20 milestone four inputs / six outputs / five acceptance items
  (P10.04) and five unestablished items (P10.22); §8.1 ten inputs (P2.21);
  §5.6 six mutation operators and §14.4 seven reference mutations (P9.01,
  P9.07); §14.3 ten scenarios (P7.15, P10.15); §8.5 six result values + five
  scope fields (P3.23, P6.16/P6.17); main.md §12 five go/no-go items + stop
  condition first (P10.05–P10.10); §9.1 four parts / §9.3 five parts (P4.01,
  P4.11); §7.2 nine node types / eight relations (P2.16/P2.17, re-checked).
  P10.02 Dependencies are `P10.01; P8.33; P9.29` as the H-04 ruling requires,
  and its Inputs name both the P8.33 final RC and the P8.28 draft report.
- **Hard rules:** CellGuard 26 hits, each line read — all prohibition /
  negation / stale-quote contexts (headers, P0.04/P0.05, CONTEXT files, P0.29
  conflict list, MASTER §7); no CellGuard use as a product name. "70%
  faster" 13 hits — all prohibitions. "8 hours → 44 minutes" 6 hits — all
  the recorded main.md error / the precise "8h 07m 44s → 44m 11s, f7,
  FDC-based only" figure, never as a target. Vendor-neutral(ity) hits — all
  prohibitions, the §1 scoped rule, or non-goals (the three non-negated hits
  are the P0.32-adjacent verification-method line, the P8.30 risk line
  quoting the false claim "OPC UA makes us vendor-neutral" as a failure
  mode, and the P9 PLAN non-goal "a universal vendor-neutral test runner").
  `certif` 85 hits sampled — no positive certification claim; every hit is
  a prohibition, a boundary statement, or a verification-method grep.
  `UNVERIFIED` (155 lines in phase files) sampled across phases — every case
  labels an open item as open, none presented as fact. "not independently
  verified": 1 hit remains — Phase 9 RESEARCH:88, the Ugarte et al. 2025
  paper's venue/article details, correctly labelled PARTIALLY VERIFIED with
  "background only" use. No unqualified PASS: every sampled hit is a scoped
  definition, a negation, or the §8.5 table; the P9.31/P10.31 "verdict PASS"
  is a gate verdict conditioned on all checklist items evidenced, with a
  partial gate recorded as NOT MET.
- **Research re-verified live by me (see iteration-log.md for URLs/statuses):**
  IEC 62443-4-1:2018 Ed. 1.0, 15 Jan 2018, stability date 2027 (P10.19) —
  CONFIRMED; ISO 10218-2:2025 Ed. 2, published 5 Feb 2025 (P10.21) —
  CONFIRMED (one secondary source lists 04-Feb-2025; the ledger's date
  matches the ISO catalogue / Standard Norge entry); NIST SP 800-82 Rev. 4
  Initial Public Draft 21 Sep 2026, comments due 30 Nov 2026, Rev. 3 final
  Sep 2023 (P10.20, MASTER §4) — CONFIRMED. Carried from prior rounds, not
  re-opened by me: Dantas Zenodo v1.5.2, rusqlite 0.43.0 (2026-11-15),
  Beremiz v1.6.2 (2026-11-08), TIA Test Suite v21 pages.
- **Gaps checked and NOT found:** go/no-go five items (P10.05–P10.09 +
  verdict P10.10 with stop condition first); Gate 0 spikes A/B/C (P0.17
  plan; P5.17–P5.19 run; P5.20 eight criteria; P5.21 decision); licence
  UNDECIDED (OQ-04) with the Gate 5 audit circularity recorded; main.md §11
  three decisions (ST, Beremiz, CNC) recorded as reopened/contradictory
  (OQ-01, §17) rather than frozen; every system_design section (§§1–20,
  incl. §6.3, §10.4, §13.2, §3.3, §19) referenced at least once in a phase
  ledger; MASTER §2 Phase 8/9/10 exits consistent with the H-04 ownership
  ruling; iteration-01/02/03 files unedited by the v4 patch (mtimes 08:15–
  08:47, pre-dating nothing after the v4 patch-log at 08:47; the only "v4"
  string in the iteration-01/02 files is "OpenPLC Runtime v4.4.0" in the
  iteration-01 log — a version number, not a v4 marker). No `FINALIZATION.md`
  exists anywhere in `ledger/`, correctly.
- **Stale-claim sweeps (whole ledger, excl. `_iterations/`):** `21 forward`,
  `20 forward`, `18 forward`, `Status: v1/v2/v3`, `it is v1/v2/v3`, `in v3
  are unchecked`, `356 subtasks`, stale `P8.01–P8.32` / `P10.01–P10.32`
  ranges, `P10.01–P10.30.` as P10.31 Dependencies, `mirrors P8.31`,
  `Gate 5 input (P8.33 final pack)` — **0 hits each**. The only `1,533`
  mention is the labelled v2-history figure inside the wrong README:68
  sentence (see M-02).

---

## MEDIUM

### M-01 (it-04) — P9.31 and P10.31 claim "CHECKLIST.md is complete" while the checklist contains the handover box, which cannot be evidenced until after the gate record exists

- **Files:**
  - `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:728`
    (P9.31 step 1: "Complete CHECKLIST.md with evidence per item")
  - `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:735`
    (P9.31 acceptance box 1: "CHECKLIST.md is complete with evidence per item.")
  - `ledger/phase-09-advanced-intelligence-mutation/CHECKLIST.md:55`
    (P9.32 box: "Handover to Phase 10 complete … (P9.32). Evidence:
    `handover-phase-10.md`.")
  - `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:749`
    (P9.32 Inputs: "P9.01–P9.31 outputs; CHECKLIST.md; the P9.31 exit-gate
    record.")
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:731`
    (P10.31 step 1, same wording) and `:738` (acceptance box 1, same wording)
  - `ledger/phase-10-pilot-verification-release-hardening/CHECKLIST.md:56`
    (P10.32 box: "v0.1 release-candidate handover complete … (P10.32).
    Evidence: `handover-release-candidate.md`.")
  - `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:753`
    (P10.32 Inputs: "P10.01–P10.31 outputs; P10.33 …; CHECKLIST.md; the
    P10.31 exit-gate record.")
- **What is wrong:** P9.31 and P10.31 are the only two subtasks in the ledger
  whose step 1 is "Complete CHECKLIST.md with evidence per item", whose
  deliverable is "Completed CHECKLIST.md + exit-gate record", and whose
  acceptance box 1 is "CHECKLIST.md is complete with evidence per item."
  But each phase's CHECKLIST contains the handover box (P9.32 / P10.32),
  whose evidence is the handover note — and the handover subtask cannot run
  until the gate subtask finishes, because its Inputs include the gate
  subtask's exit-gate record (P9.32 Inputs line 749; P10.32 Inputs line 753)
  and its step 3/4 consumes the gate verdict and the gate's open-item list
  (P9.31 step 4 → P9.32 step 3; P10.31 step 4 → P10.32 step 3). So at the
  moment P9.31/P10.31 completes, the handover box is necessarily
  unevidenced, and acceptance box 1 is literally unachievable as written.
  The v4 M-01 fix resolved only the P10.33 leg of P10.31 (P10.33 executes
  before P10.31, so its box can be evidenced first); the handover leg of
  the same self-reference survives in P10.31, and the whole shape survives
  in P9.31, where no dependency fix is available at all (see the ruling
  above).
- **Why it is Medium, not High:** no false PASS is possible and no proof for
  a gate is missing in the end state. MASTER §3 requires *both* "CHECKLIST.md
  exit-gate items are each evidenced" *and* the handover subtask complete
  before a phase is done, and each handover's own acceptance box 1 covers
  every phase output, so the handover box does get evidenced — by the
  handover itself, after the gate. The failure mode is a worker following
  the gate subtask's own acceptance criterion strictly, finding box 1
  untickable and recording a spurious NOT MET, or following it loosely and
  ticking box 1 while the handover item is unevidenced — the exact
  tick-without-evidence pattern the checklist header forbids ("A checked
  item without evidence is not checked"). Confusion at the exit gate, not
  an unsafe release decision — the same class as M-01 (it-03).
- **Why the other 9 phases do NOT have this defect:** P0.32/P1.31/P2.32 are
  exit-gate *reviews* whose acceptance boxes record a gate outcome, never
  "CHECKLIST.md is complete"; Phases 3/4/5 have no subtask that claims to
  complete the checklist at all (their handovers only state the entry
  condition "Phase N may start when the exit gate (CHECKLIST.md) is met");
  P6.31 defines the bundle-completeness check the gate runs but does not
  claim to complete the checklist; P7.32 is a pre-check, not a verdict;
  P8.31 is an audit, and P8.32's verification is "Inspect the handover
  note against CHECKLIST.md" — a read, not a completion claim. The defect
  is confined to the two "Complete CHECKLIST.md" subtasks.
- **Fix:** do NOT add P9.32/P10.32 to the gate subtasks' Dependencies (that
  would create the genuine cycle the patcher identified). Reword step 1,
  the deliverable, and acceptance box 1 in both P9.31 and P10.31 to scope
  the completion claim to every CHECKLIST item *except* the handover box —
  e.g. "Complete CHECKLIST.md with evidence per item, except the handover
  box (P9.32/P10.32), which the handover subtask evidences" — and state in
  P9.32/P10.32 that each evidences its own CHECKLIST box as its final act.
  (P10.31's new `Sequencing (v4, M-01 it-03)` note should also name the
  handover leg, so the next reader does not re-derive it.)

### M-02 (it-04) — Headline checkbox counts are inflated: the counting method counts prose mentions of `- [ ]` in the phase headers, so the true counts are 1,516 / 360 / 1,876, not 1,538 / 368 / 1,906

- **Files:**
  - `ledger/MASTER_LEDGER.md:7` ("> 11 phases, **357 subtasks** …, 1,538
    acceptance checkboxes, all unchecked.")
  - `ledger/MASTER_LEDGER.md:33` ("Acceptance-checkbox count (1,538) is by
    `- [ ]` lines in the phase ledgers; all are unchecked, 0 checked. (v1:
    1,528; v2 adds 5 for new subtask P8.33; … v3 adds 5 for new subtask
    P10.33 …)")
  - `ledger/README.md:68` ("All 1,538 acceptance boxes in v4 are unchecked
    (unchanged from v3: 1,533 in v2 + 5 for new subtask P10.33 …)")
  - Every `ledger_phase_<N>.md` header (2 non-box `- [ ]` occurrences each)
    and 8 `CHECKLIST.md` headers (1 each, Phases 3–10) — exact lines in the
    table below.
- **What is wrong:** every prior round (and the v4 patch log) counted boxes
  with `count('- [ ]')` — substring occurrences, not checkbox lines. Each
  phase ledger's header contains exactly two prose mentions of the literal:
  "All checkboxes are `- [ ]` (unchecked) — this is a planning ledger."
  (e.g. Phase 0 lines 16) and "Each subtask uses checkboxes (`- [ ]`) for
  its acceptance criteria …" (e.g. Phase 0 line 23). Eight CHECKLIST.md
  headers contain one more each ("All boxes are unchecked at creation
  (`- [ ]`)" / "All checkboxes are `- [ ]` (unchecked)", Phases 3–10).
  Line-start counting (a line whose stripped form starts with `- [ ]`)
  gives the true numbers:

  | Phase | Claimed acceptance (occurrences) | Real boxes | Claimed checklist (occurrences) | Real boxes |
  |---|---|---|---|---|
  | 0 | 132 | 130 | 33 | 33 |
  | 1 | 135 | 133 | 32 | 32 |
  | 2 | 134 | 132 | 33 | 33 |
  | 3 | 121 | 119 | 33 | 32 |
  | 4 | 129 | 127 | 34 | 33 |
  | 5 | 130 | 128 | 34 | 33 |
  | 6 | 139 | 137 | 34 | 33 |
  | 7 | 150 | 148 | 34 | 33 |
  | 8 | 138 | 136 | 34 | 33 |
  | 9 | 162 | 160 | 33 | 32 |
  | 10 | 168 | 166 | 34 | 33 |
  | **Total** | **1,538** | **1,516** | **368** | **360** |

  Grand total of real checkboxes: **1,876, not 1,906**. The header-mention
  lines per ledger: P0 [16, 23], P1 [16, 24], P2 [16, 24], P3 [15, 23],
  P4 [15, 23], P5 [15, 22], P6 [15, 23], P7 [15, 24], P8 [15, 23], P9 [17,
  24], P10 [18, 26]; per CHECKLIST: P3:9, P4:11, P5:13, P6:10, P7:9, P8:9,
  P9:5, P10:5 (Phases 0–2 CHECKLIST headers contain no mention, which is
  why their occurrence counts happened to be right).
- **Why it is Medium, not Low:** no box is missing and none is checked — the
  substance (all real boxes unchecked) holds, and the +5 deltas for P8.33
  and P10.33 are real (each carries exactly 5 boxes, verified). But the
  wrong numbers are the ledger's headline counts, stated in MASTER_LEDGER.md
  and README.md and repeated in every patch log, and the method sentence in
  MASTER:33 ("is by `- [ ]` lines") misdescribes its own method — the count
  was by occurrences, not lines. A worker re-counting by lines gets
  1,516/360 and would conclude 22 acceptance boxes and 8 checklist boxes
  are missing. The corrected history, on the same method: v1 1,506 (not
  1,528), v2 1,511 (not 1,533), v3/v4 1,516 (not 1,538); checklist v2 359
  (not 367), v3/v4 360 (not 368); grand total v2 1,870 (not 1,900), v3/v4
  1,876 (not 1,906). The "368" figure appears nowhere outside the
  `_iterations/` patch logs; the "1,538" figure is in MASTER:7, MASTER:33,
  README:68.
- **Consequence for an earlier claim:** iteration-02's "11 extra CHECKLIST
  boxes" inventory (P3:1, P4:2, P5:2, P6:2, P7:1, P8:1, P9:1, P10:1) was
  computed from the same inflated count. On real boxes (360 vs 357
  subtasks) there are only **3** extra boxes — the "Exit-gate review held"
  items in Phases 3, 4, and 5. Phases 6–10 have exactly one box per subtask
  (cross-mentions of other subtasks inside a box's text are not extra
  boxes). The mapping itself (every subtask named in ≥1 box) still holds.
- **Fix:** restate MASTER:7, MASTER:33, and README:68 as 1,516 acceptance
  boxes / 360 checklist boxes / 1,876 total, with the corrected per-phase
  table and the corrected v-history (1,506 / 1,511 / 1,516), and correct
  the method sentence to line-start counting (e.g. "by lines whose stripped
  form starts with `- [ ]`"). No subtask content changes; no box is added
  or removed.

---

## What a re-review must confirm

1. M-01 (it-04) resolved: P9.31 and P10.31 step 1 / deliverable / acceptance
   box 1 no longer claim the whole CHECKLIST is complete, the handover box
   is explicitly assigned to the handover subtask, and no dependency cycle
   was introduced (P9.32/P10.32 must NOT be added to the gate subtasks'
   Dependencies).
2. M-02 (it-04) resolved: MASTER:7, MASTER:33, README:68 state 1,516 /
   360 / 1,876 with the corrected per-phase counts and v-history, and the
   counting method is described as line-start counting; a fresh line-start
   re-count reproduces the stated numbers exactly.
3. No new subtask IDs renumbered; subtask count still 357; dependency graph
   re-run over Dependencies **and** Inputs with zero real cycles; no
   `FINALIZATION.md` written before a fresh review returns zero findings.
