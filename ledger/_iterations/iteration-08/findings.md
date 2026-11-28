# Workcell CI Ledger v8 — Independent Review, Iteration 08: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
`ledger/_iterations/ITERATION_LOG.md`, against `docs/foundations/main.md`,
`docs/foundations/system_design.md`, and `docs/context/` v5 (README + 01–15).
Prior rounds verified item by item: `_iterations/iteration-07/findings.md` (3 findings)
and `_iterations/iteration-07/patch-log.md` (the patcher's claims for them) — and, by
spot-check, every finding from iterations 01–06 against the file it patches (see
"Prior-round fix verification" below). Every count and graph result below was
re-derived with my own scripts (see `iteration-log.md`), written fresh for this
review; no prior round's script was reused and no patcher's script was relied on.
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The iteration-07 patch is real work, correctly applied where it is complete: P4.33
closes the P3.10 re-execution gap with a named owner, four asserting boxes, a
CHECKLIST item, handover wiring, and a later-gate check, and no cycle; 54 of the 55
free-text phase dependencies were re-pointed to owning subtask IDs, including all
four wrong-phase labels; `ITERATION_LOG.md` exists and matches the per-iteration
records. The counts, the dependency graph, the traces, and the hard rules all
re-verify. But a fresh review must return zero findings before finalization, and
this round returns three new ones — one Medium, two Low.

The most serious is M-01: M-02 (it-07) is only partially fixed. The v8 patch
re-pointed the lines it counted, but it left the same defect in lines its grep did
not catch — because it searched for the word "Phase", not for free-text artefact
references — and one of its re-pointings is wrong. P9.01's Dependencies now names
P3.20 as a "supported-subset record", but P3.20 is a *consumer* of that record
(its own Inputs cite the subset record "from the ingestion phase"); the record is
produced in Phase 2 (P2.19/P2.20). The graph now certifies a false dependency,
which is worse than the free text it replaced: a worker following it finds a
completeness-check specification, not a subset record. And P9.02 — the one line
the patcher flagged as out of scope — still carries free text in both its
Dependencies and its Inputs, misattributed to "Gate 0 / Phase 3", neither of
which produces a supported-subset record. Six more Dependencies lines and nine
Inputs lines of the same class survive across Phases 3, 7, 9, and 10, including
P10.27's "RC documentation set" in both lines, where the patcher's own P10.11
fix (the ten handover subtasks) already shows the correct pattern. L-01 and L-02
are narrow: P4.33's verification method spot-checks three edges while its box 2
asserts *every* edge re-derived, and the MASTER §3 / README rule 4 "Phases 8 and
10" parenthetical — the exact wording iteration-03 L-01 fixed — now omits Phase 4
and P4.33.

## Counts by severity

| Severity | Count |
|---|---|
| Critical (would make a release decision unsafe) | 0 |
| High (a claim a subtask would act on, or a missing proof for a gate) | 0 |
| Medium (stale detail a re-verify rule would catch, or a wrong declaration on a gate subtask) | 1 |
| Low (precision polish or an already-flagged open verification) | 2 |
| **Total** | **3** |

Severity per `README.md`: Critical = would make a release decision unsafe;
High = a claim a subtask would act on, or a missing proof for a gate;
Medium = stale detail a re-verify rule would catch;
Low = precision polish or an already-flagged open verification.

## Iteration-07 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| M-01 (it-07) | P3.10 re-execution has no closer | **FIXED** | New subtask P4.33 (`phase-04-contracts-test-specification/ledger_phase_4.md:707`, 4 boxes) asserts the re-executed record exists (location + date, box 1), every Implements/Exercises/Asserts edge re-derived against frozen P4.01/P4.11 with none carried over from the §9.1/§9.3 sketches (box 2), the Gate 2 PLACEHOLDER status recorded as cleared (status + location + date, box 3), and the cleared record listed in the P4.32 handover pack (box 4). Owner role named: "Analysis engineer (Phase 3 owner — the P3.10 owner role); the Phase 4 Architect confirms the record". Wired: Phase 4 CHECKLIST new item (`CHECKLIST.md:52`) evidencing the re-executed record + cleared status (P4.33); P4.32 Inputs/Dependencies now `P4.01–P4.31, P4.33`, step 1 lists the P4.33 note, box 1 lists it, step 4 forbids consuming sketch-based edges until P4.33 says so, sequencing note records the forward edge P4.32→P4.33 (`ledger_phase_4.md:689–703`); later gate: MASTER §2 Phase 4 exit now reads "P3.10 re-execution verified and the Gate 2 placeholder cleared (P4.33)" (`MASTER_LEDGER.md:47`) and Phase 5 entry is "Phase 4 exit met", with the Phase 5 header consuming "the P3.10 re-execution verification (P4.33) — only re-derived P3.10 edges, never sketch-based ones" (`ledger_phase_5.md:17`); trigger pointers updated in P4.01 step 5 (`:37`), P4.11 step 5 (`:251`), P3.10 step 5 + sequencing note (`ledger_phase_3.md:221, :229`), Phase 4 header (`:17`), MASTER §2 Phase 3 exit (`MASTER_LEDGER.md:46`); Phase 4 PLAN.md updated (range P4.01–P4.33, scope + component table + §5 + §6 sequencing "P4.33 — after P4.01/P4.11 freeze, before the handover" + §7 roles). P4.01 box 4 / P4.11 box 4 still read as trigger-recording only, not presented as evidence; P4.33's risks line states this explicitly. No cycle: my own Tarjan run over Dependencies + Inputs (ranges expanded) gives exactly the 4 genuinely-broken union SCCs iteration-07 recorded, and P4.33 is in no SCC; Dependencies-only graph has 0 cycles (see verified-and-passed). Caveat, new and narrower (not a failure of this fix as written): P4.33's verification method spot-checks 3 edges while box 2 asserts every edge — see L-01 (it-08). |
| M-02 (it-07) | 55 Dependencies lines name a prior phase in free text with no owning subtask ID | **PARTIALLY FIXED** | The phase-word grep now returns exactly 1 line: P1.01 ("P0.33 (Phase 1 entry condition met)"), the benign parenthetical the finding sanctions. Dependencies lines with no P-ID and not `None`-form: 0 (was 13). The four corrected wrong-phase labels verified correct in the files: P6.07 "Phase 4 impact outputs" → P3.04/P3.14/P3.18/P3.20 (graph, impact closure, contract mapping, completeness — Phase 4 produces no impact outputs; P6.07 steps 1–2 confirm the fields); P6.08 "Phase 4 selection outputs" → P3.21/P3.22 (selection modes, fallback); P8.18 "Phase 4 selection outputs" → P3.21/P3.22 + P6.08/P6.31 (steps confirm); P9.16 "Phase 1/3 importer" → P2.02/P2.23 (import format + `workcell import` CLI); P10.01 "Phase 8" → P6.31 (Gate 4 is Phase 6's exit, MASTER §2; P6.31 is "the Phase 6 gate check"). Spot-checked mappings against the consuming subtask's steps/objective for the
five wrong-phase corrections plus P6.07, P6.08, P6.10–P6.12, P6.29, P7.04, P7.23, P7.25, P8.09,
P8.18, P8.26, P9.08, P9.16, P9.21, P10.01 (full blocks read) — all name the
subtask that actually produces the consumed artefact. For the remaining mappings
I verified every added ID exists and is in the named phase (0 dangling refs in my
graph run) and checked each mapped ID's title against the free-text label — all
consistent. Graph re-run: 0 cycles Dependencies-only, 0 cross-phase forward Dependencies edges, forward same-phase edges 23 (the it-07 22 + P4.32→P4.33, with a sequencing note), forward Inputs-only refs exactly the 5 it-07 listed. **Residuals (the reason this is PARTIAL, not FIXED):** (1) P9.01's re-pointing is WRONG — P3.20 is a consumer of the supported-subset record, not a producer (see M-01 it-08 §a); (2) P9.02 was left unpatched in both lines (see M-01 it-08 §b); (3) six further Dependencies lines and nine Inputs lines of the same class survive because the patcher's grep matched the word "Phase" only (see M-01 it-08 §§c–d); (4) the P7.12–P7.18 mapping narrows "Phase 5" to P5.23 alone, dropping the P5.12/P5.13 test doubles that P7.10/P7.11 name for the same suite (see M-01 it-08 §e). The patch log's "63 lines changed" claim cannot be independently re-derived: no v7 copy survives (no git history; see iteration-log §5), so the count is taken as stated and the end state above is what was verified. |
| L-01 (it-07) | README points to `_iterations/ITERATION_LOG.md`, which does not exist | **FIXED** | `_iterations/ITERATION_LOG.md` exists (created 28 Nov 2026 09:28, before the v8 patch log at 09:30). Checked line by line against the per-iteration files: severity counts match every `findings.md` severity table (it-01 0/5/3/10=18; it-02 0/1/0/4=5; it-03 0/0/1/2=3; it-04 0/0/2/0=2; it-05 0/0/0/1=1; it-06 0/0/0/1=1; it-07 0/0/2/1=3); all 7 verdicts NOT READY; patch versions v2–v8 match the patch logs; the "what the patch fixed" descriptions match the findings/patch logs (spot-verified it-01 §7.2/P3.10/Gate 5/rusqlite/Phase 3 CHECKLIST/P8.33; it-02 P10.33 split + both it-01 residuals; it-03 P10.31+P10.33, "handover last subtask" wording, P8.31 risk; it-04–it-07 as stated); the it-01 note (16 FIXED + 2 PARTIALLY FIXED, both residuals closed by v3) matches `_iterations/iteration-02/findings.md:70` and its L-01/L-02; the count-history table (v1 355/1,506; v2 356/1,511/359/1,870; v3–v7 357/1,516/360/1,876; v8 358/1,520/361/1,881) matches MASTER:37 / README:77–83 and my own re-count. Nothing invented: every figure traces to a per-iteration file. |

**Iteration-07 tally: 2 FIXED, 1 PARTIALLY FIXED, 0 NOT FIXED.**

---

## Verified-and-passed (so the findings below are read in proportion)

- **Subtask counts (my own scripts):** 358 subtasks by `## P<N>.<nn>` headings —
  33/32/33/**33**/32/32/32/33/33/32/33, exactly as claimed; sequences complete per phase,
  no duplicates, no gaps; no duplicate subtask titles anywhere in the ledger (358
  titles, 358 unique).
- **Acceptance boxes, true count (line-start):** **1,520 real checkboxes**, per phase
  130/133/132/119/131/128/137/148/136/160/166 — exactly the MASTER:37 / README:70–83
  table. Occurrence method reproduces **1,542**; the 22-difference is exactly 2 prose
  mentions per phase-ledger header. **0 boxes are checked** in all phase ledgers and
  checklists (line-start `- [x]`: 0; the single `- [x]` in the tree is `README.md:69`,
  inline documentation of the convention, not a line-start box).
- **CHECKLIST boxes, true count (line-start):** **361 real checkboxes**, per phase
  33/32/33/32/34/33/33/33/33/32/33; grand total of real checkboxes **1,881**. Occurrence
  method reproduces **369**; the 8-difference is exactly 1 header mention per CHECKLIST
  in Phases 3–10.
- **History arithmetic re-derived, not copied:** P4.33 carries exactly 4 boxes; P8.33
  carries exactly 5 boxes and P10.33 exactly 5 (counted from their subtask blocks).
  v1 acceptance 1,506; v2 1,511; checklist v2 359; grand totals v2 1,870,
  v3/v4/v5/v6/v7 1,876, v8 1,881 — all match MASTER:37 / README:77–83 as *values*,
  and the ranges now also read correctly (v3–v7 for the old figures, v8 for the new).
- **CHECKLIST-to-subtask mapping (box level):** **every one of the 358 subtasks is
  named in at least one box of its phase CHECKLIST** (P4.33 named by the new Phase 4
  item); the only boxes naming no subtask are the 3 "Exit-gate review held" items in
  Phases 3/4/5 — confirming the corrected figure of 3.
- **Subtask template:** all 358 subtasks carry objective, trace (labelled `Trace:` or
  `Foundation trace:`), inputs, steps, deliverable, acceptance criteria, owner,
  dependencies, verification method, risks — script-checked with a fresh parser, 0
  missing. (My first parser run reported "Risks" missing everywhere: a parser
  artefact — the label is `Risks / failure modes:`, not `Risks:`. Re-checked with
  the correct label: 0 missing.) No subtask has zero acceptance boxes (per-subtask
  box counts: min 3, max 6; distribution 3:25, 4:222, 5:109, 6:2).
- **Dependency graph (my own parser, ranges expanded, `None` = empty, Tarjan SCC):**
  Dependencies-only: **0 cycles, 0 dangling refs, 0 self-loops, 0 cross-phase forward
  edges, 23 forward same-phase edges, every source with a sequencing note** — the
  exact 23-edge list (the it-07 22 + P4.32→P4.33), each source's sequencing note read
  in full. Union (Dependencies + Inputs): exactly **4 strongly-connected groups** —
  {P8.21, P8.22, P8.23}, {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26} — the
  same groups iterations 03–07 ruled genuinely broken, and P4.33 is in no SCC.
  Forward/later-phase Inputs-only refs: exactly the 5 iteration-03–07 list (P3.10→P4.01,
  P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26), all labelled
  non-prerequisites. — **Caveat that is now M-01 (it-08):** this graph covers ID-form
  refs only. Free-text artefact references without IDs survive in 7 Dependencies
  lines and 9 Inputs lines (see M-01), invisible to the parser.
- **Traces:** by my own extraction over all 55 phase files (ranges expanded):
  **877 `system_design §` refs and 329 `main.md §` refs** (my 877 differs from
  iteration-07's 805 by extraction method — I expand `§§A–B` ranges in PLAN/CONTEXT
  headers as well as subtask traces; the difference is method, not substance) and
  **every extracted section number resolves to a real heading**: 0 unresolvable
  `system_design §` refs; the only unresolvable `main.md §` refs are the 6 `§1`
  mentions, all correct negative examples stating that no §1 exists (P0.29 steps,
  P2.30 risk line, Phase 0 PLAN/CONTEXT/CHECKLIST). Every system_design section
  (§§1–20 including all subsections, 67 headings) is cited at least once — bare
  `system_design §3` is never cited (my 34 "bare §3" grep hits are all `main.md §3`
  / `RESEARCH.md §3` / `context §3`, not `system_design §3`); its content is carried
  by §3.1/§3.2/§3.3, all traced (P0.05/P0.06/P0.07). Context files 01–15 are all
  referenced; ADR-001–012 and OQ-01–OQ-35 are all mentioned in at least one phase
  ledger; handover subtasks present in all 11 phases. Source line counts re-checked
  with `wc -l`: main.md 518 lines, system_design.md 2,110 lines, context 01–15 +
  README 2,689 lines — all as claimed.
- **Semantic spot-checks against the foundation text, all read verbatim by me this
  round:** §7.2 nine node types / eight relations (P2.16/P2.17 list them verbatim
  against the §7.2 lists); §11.1 thirteen manifest fields (counted from the §11.1
  table; P6.01 "all 13 fields" — note §11.1's Result lists five values, and P6.01
  correctly points the result field at the §8.5 six-value vocabulary instead);
  §20 first milestone — 4 inputs, 6 outputs, 5 acceptance items — all reproduced
  exactly in P10.04, including the "starts becoming a real engineering product"
  standard and the dashboard/adapters/AI exclusion; main.md §12 five go/no-go items
  + stop condition (P10.05–P10.10 titles; stop condition first per P10.10); §12.2
  eleven controls (P10.18 box 1 "All eleven §12.2 controls"); Gate 0 spikes A/B/C
  (P0.17 plan; P5.17–P5.19 run; P5.20 "eight criteria"; P5.21 decision).
- **Hard rules:** CellGuard **26** hits, each line read — all prohibition / negation /
  stale-quote-correction contexts; no CellGuard use as a product name. (My 26 differs
  from iteration-07's 27 by one; the substance is unchanged and no v7 copy survives
  to say whether a v8 edit removed one or iteration-07 counted one extra — the
  patch log mentions no CellGuard change. Recorded here so the next round does not
  treat the 26-vs-27 difference as a new discrepancy; see observation 3.)
  "70% faster" — all hits are prohibitions. "8 hours" / "44 minutes" — only the
  recorded main.md error and the precise "8h 07m 44s → 44m 11s, f7, FDC-based only"
  figure, never as a target. Vendor-neutral(ity) 25 hits by the `vendor.neutral`
  regex — all prohibitions, the §1 scoped rule, or non-goals (the three non-negated
  hyphenated hits are the P0 verification-method grep line, the P8.30 risk line
  quoting the false claim "OPC UA makes us vendor-neutral" as a failure mode, and
  the P9 PLAN non-goal "a universal vendor-neutral test runner"). `certif` targeted
  grep for "is certified / establishes compliance / proves compliance / certification
  achieved" returns 0 non-negated hits (the only "certified" hits are the P9.32/P10.32
  boxes "No Phase 9/10 output is described as final, certified, or complete/v1.0",
  the P10.32 CHECKLIST box "no final/certified/v1.0 claim", and README's "The
  product is not certified"). Reduced-time-proves-safe grep returns 0 non-negated
  hits. `UNVERIFIED` 155 lines in the ledger (excl. `_iterations/`) — sampled across
  phases (6 random lines read), every case labels an open item as open, none
  presented as fact. "not independently verified": 1 hit remains — Phase 9
  RESEARCH:88, the Ugarte et al. 2025 paper's venue/article details, correctly
  labelled PARTIALLY VERIFIED with "background only" use. No unqualified PASS: every
  sampled hit is a scoped definition, a negation, or the §8.5 table; the P9.31/P10.31
  "verdict PASS" is a gate verdict conditioned on every checklist item except the
  handover box evidenced, with a partial gate recorded as NOT MET.
- **Prior-round fix verification (spot-check of every iteration-01–06 finding class
  against the file it patches):** L-01 it-06 (MASTER:59 reads "it is v8 under
  review"; README:72 reads v8; history ranges run through v8; `Status: v7` /
  `it is v7` / `in v7` → 0 hits — carried to v8 correctly); L-01 it-05 (P9.32/P10.32
  step 6 + verification methods intact); M-01 it-04 (P9.31/P10.31 box 1 scoped
  "except the handover box"); M-01 it-03 (P10.31 Dependencies `P10.01–P10.30, P10.33`
  — P10.33 present); L-02 it-03 (P8.31 risk: "the audit is a Gate 5 input (carried
  into the handover, P8.32 — it is not a component of the P8.33 final pack)");
  H-01 it-02 (P10.23 Dependencies include P10.28; P10.28 Dependencies are
  P10.01–P10.22, no P10.23 — no cycle); L-01/L-02 it-02 (Beremiz "not independently
  verified" survives only at Phase 9 RESEARCH:88; README rule 3 states 23 forward
  dependencies — re-counted, correct); H-03/H-04 it-01 (P3.10 PLACEHOLDER + triggers
  in P4.01/P4.11 step 5; P8.32 objective "Gate 5 is NOT closed here"; MASTER §2
  ownership); L-03 it-01 (P5.20 title "eight criteria"); M-01 it-01 (rusqlite 0.43.0
  published 2026-11-15 recorded, pin stays 0.42.0); M-02 it-01 (Phase 3 CHECKLIST has
  individual P3.06–P3.09 boxes); L-04 it-01 (P6.02 and P6.27 both carry a Deliverable
  field). No prior-round residual survives except M-02 it-07, now PARTIALLY FIXED
  (see the table above).
- **Gaps checked and NOT found:** go/no-go five items + verdict/stop (P10.05–P10.10);
  Gate 0 spikes A/B/C (P0.17/P5.17–P5.21); licence UNDECIDED (OQ-04) with the Gate 5
  audit circularity recorded; main.md §11 three decisions recorded as
  reopened/contradictory rather than frozen; every system_design top-level section
  (§§1–20) referenced at least once in a phase ledger; iteration-01–07 files
  unedited by the v8 patch (mtimes 08:15–09:17, pre-dating the v8 patch-log at
  09:30:49; Phase 4 CHECKLIST/PLAN mtimes 09:27, consistent with the patcher's file
  list; Phases 0–2 ledgers untouched at 08:23). No `FINALIZATION.md` exists anywhere
  in `ledger/`, correctly.
- **Stale-claim sweeps (whole ledger, excl. `_iterations/`):** `357 subtasks`,
  `356 subtasks`, `22 forward`, `21 forward`, `20 forward`, `18 forward`, stale
  `P8.01–P8.32` / `P10.01–P10.32` ranges, `P4.01–P4.32`, `Status: v7`, `it is v7`,
  `in v7` — **0 hits each**. The only `1,538` / `1,906` / `368` hits are the two
  correction-history paragraphs (MASTER:37, README:75) that record the wrong v1–v4
  figures as wrong. The only `1,516` / `1,876` hits are the v3–v7 history ranges,
  correct as written. The only `last subtask` hits are the three Phase 3/4/5
  `RESEARCH.md` lines describing the FlexCore template's *format*, explicitly
  excluded. The only `TODO`-family hit is none (`TODO`/`FIXME`/`XXX`: 0 hits).
- **Research re-verified live by me (see iteration-log.md for URLs/statuses):** NIST SP
  800-82 Rev. 4 Initial Public Draft 21 Sep 2026, comments due 30 Nov 2026, Rev. 3 final
  Sep 2023 still in force — CONFIRMED (NIST CSRC drafts-open-for-comment listing);
  ISO 10218-2:2025, published 5 Feb 2025 — CONFIRMED (ISO catalogue entry via the
  Albanian DPS mirror + multiple sources); IEC 62443-4-1 still 2018 Ed. 1.0, stability
  date 2027, next edition in preparation — CONFIRMED (multiple Oct/Nov 2026 sources;
  P10.19's handling of the secondary vendor "2026 edition" claim is correct in
  substance). Carried from prior rounds, not re-opened by me: rusqlite 0.43.0
  (2026-11-15), Beremiz v1.6.2 (2026-11-08), TIA Test Suite v21 pages. Except the
  Dantas pin, which I attempted to re-verify and could not: a targeted search for the
  record number returned no Zenodo record (see observation 4).

---

## MEDIUM

### M-01 (it-08) — M-02 (it-07) only partially fixed: one re-pointing is wrong, and free-text Dependencies/Inputs lines the patch missed survive in Phases 3, 7, 9, and 10

- **What is wrong, in five parts.** The v8 patch searched for the word "Phase" in
  Dependencies lines. That found the 55 lines iteration-07 counted, but free-text
  artefact references that do not contain the word "Phase" survived, and one
  re-pointing names the wrong owner. Each item below was read in its full subtask
  block, and the correct owner was established from the producing subtask's own
  objective/deliverable — not from the patch log.

  **(a) Wrong re-pointing: P9.01 names P3.20 as a "supported-subset record".**
  - File: `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:48` —
    Dependencies: "P7.27 (Gate 0 authorised project — source of the CNC reference
    program); P3.20, P5.02 (supported-subset records) — verify at start which subset
    is actually frozen; if none is frozen, record that as a blocker, do not invent
    one."
  - P3.20 ("Evaluate completeness (pipeline step 7)") does not produce a
    supported-subset record. Its deliverable is a completeness-check specification
    and verdict format, and its own Inputs line (`ledger_phase_3.md:425`) cites the
    subset record as something it consumes: "supported-subset record from the
    ingestion phase." P3.20 is a consumer, not a producer. The record is produced
    in Phase 2: P2.19 (unsupported-construct reporting; its Inputs cite "P2.02–P2.04
    (supported subset)") and P2.20 (`20_vendor_subsets.md`: per-vendor coverage
    tables). P5.02 (backend capability-declaration table) is defensible as the
    backend-capability half of the label, but it declares capabilities, not the
    language subset. A worker following P9.01's Dependencies to P3.20 finds a
    completeness spec, then must chase P3.20's own un-ID'd Inputs line (see §d)
    back to Phase 2. The graph now certifies a false dependency — worse than the
    free text it replaced, because free text at least did not assert a wrong owner.
  - Correct value: P2.19, P2.20 (subset definition P2.02–P2.04; P5.02 kept only for
    the backend-capability half, labelled as such).

  **(b) P9.02 was left unpatched in both lines — and its free text misattributes
  the artefact's producer. Ruling: this is a real issue, not out-of-scope trivia.**
  - Files: `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:56`
    (Inputs: "P9.01; the frozen supported-language subset (Gate 0 / Phase 3
    record); Dantas 2026 timer-semantics finding (§3.3)") and `:71` (Dependencies:
    "P9.01; Gate 0 supported-subset record."). The patch log flags these as "out of
    scope for it-07 M-02, which counts Dependencies lines naming a *phase*" and
    notes them "for a future round, not patched". That scoping is wrong on its own
    terms: the Inputs line names "Phase 3" explicitly, and the Dependencies line
    names "Gate 0 supported-subset record" — the same defect class (an artefact
    reference with no owning subtask ID), in the same phase, on the subtask
    immediately after P9.01, which the patch *did* re-point for the same artefact.
    It is also substantively wrong, not merely un-ID'd: neither Gate 0 nor Phase 3
    produces a supported-subset record. Gate 0 decides the first language/backend/
    scenario (OQ-01, still OPEN); Phase 3 consumes the subset (P3.20, P3.31). The
    producer is Phase 2 (P2.19/P2.20, see §a). A worker reading "Phase 3 record"
    would look in Phase 3 for a record that does not exist there.
  - Correct value: P2.19, P2.20 (and P5.02 for the backend-capability half, as in
    P9.01).

  **(c) Six further Dependencies lines with free-text artefact references and no
  P-ID** (my full dump of all 358 Dependencies lines; the patcher's `Phase [0-9]`
  grep could not see these because none contains the word "Phase"):
  - P7.07 (`ledger/phase-07-cnc-machine-tending/ledger_phase_7.md:180`):
    "P7.03, P7.06; Gate 0 process spec/profile". The process specification is an
    external Gate 0 input, but the Phase 7 subtask that holds and applies it is
    P7.01 (its decision record cites the spec; its Dependencies already carry
    "Gate 0 integrator process specification (OQ-30, P7.27)"). Correct value: add
    P7.01 (via P7.27 for the Gate 0 source), keeping the Gate 0 label as a note.
  - P9.09 (`ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:232`):
    "P9.08; backend capability test." No subtask produces a "capability test
    result" as a deliverable: P9.08's design *requires* a toolchain capability test
    (OQ-24 gate, §17) but does not run it, and P9.09's own step 1 *runs* the test
    ("Run the toolchain capability test for coverage on the frozen backend and
    record exactly what it exposes"). A subtask cannot depend on its own step-1
    output. Correct value: remove "backend capability test" from Dependencies
    (keep P9.08) and reword the Inputs line to state the test is run in step 1.
  - P9.15 (`ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:373`):
    "P8.21, P9.14; Gate 0 authorised project (external input)." The authorised
    project is secured by P7.27 — the patcher itself mapped "Phase 7 CNC reference
    program" to P7.27 in P9.01/P9.04/P9.07 for exactly this artefact. Correct
    value: add P7.27.
  - P10.06 (`ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:165`):
    "Gate 0 project (external input); P9.15." Same artefact as P9.15; the project
    record/authorisation is secured by P7.27 (whose deliverable is the authorised-
    project status record) and carried into Gate 0 by P0.19. Correct value: add
    P7.27 (the "external input" label stays — the project itself is external; the
    *record* of it is P7.27's).
  - P10.18 (`ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:442`):
    "RC deployment/configuration; P10.16." The RC is P8.33 — P10.16 already maps
    "RC codebase" to P8.33 and P10.19 maps "RC process records" to P8.33. Correct
    value: P8.33 (the "(Phases 5–6 outputs)" attribution in the Inputs line, see
    §d, is itself questionable: the RC deployment configuration is an RC artefact
    assembled by P8.33, not a Phase 5–6 output as such).
  - P10.27 (`ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:650`):
    "RC documentation set; P10.21, P10.22." The documentation set is the Phases
    0–9 docs outputs — the patcher's own P10.11 fix ("Phases 0–9 outputs" → the
    ten handover subtasks P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33,
    P8.32, P9.32) already shows the correct pattern. Correct value: the ten
    handover subtasks.

  **(d) Nine Inputs lines with the same defect** (same full dump; Inputs lines
  were only fixed for the 63 subtasks the patch touched, so the rest of the ledger
  was never swept):
  - P3.20 (`ledger/phase-03-change-impact/ledger_phase_3.md:425`): "P3.14–P3.19;
    supported-subset record from the ingestion phase." Correct value: P2.19, P2.20.
  - P3.31 (`ledger/phase-03-change-impact/ledger_phase_3.md:655`): "P3.25;
    supported-language subset from the ingestion phase." P3.31's objective ("tied
    to the supported PLC language and runtime semantics") and step 3 make the
    subset a genuine input. Correct value: P2.19, P2.20.
  - P9.02 (`ledger_phase_9.md:56`): see §b.
  - P9.09 (`ledger_phase_9.md:217`): "P9.08; the backend's coverage capability
    test result." See §c (P9.09): the result is produced in-step, not consumed.
  - P9.15 (`ledger_phase_9.md:358`): "P9.14; P8.21 corpus v1 (extended by this
    run); the Gate 0 authorised representative PLC project (if it exists); the CNC
    reference program and §14.3 scenarios." Correct value: P7.27 for the project;
    P7.10–P7.19 for the reference program/scenarios (as P9.07's Inputs already do).
  - P10.06 (`ledger_phase_10.md:150`): "Gate 0 project record (if any); P8.21/P9.15
    corpus record." Correct value: P7.27.
  - P10.18 (`ledger_phase_10.md:427`): "The RC deployment/configuration (Phases 5–6
    outputs); P10.16 dependency audit." Correct value: P8.33.
  - P10.25 (`ledger_phase_10.md:589`): "P10.11–P10.14 (scope, versioning,
    reproducibility, bundle audit); the RC codebase." Its Dependencies line
    (`:604`) is clean IDs, so this is Inputs-only — but P10.16 already maps "the RC
    codebase" to P8.33 in its own Dependencies line. Correct value: P8.33.
  - P10.27 (`ledger_phase_10.md:635`): "The RC documentation set (Phases 0–9 docs
    outputs); context 02 OQ-06 note." Correct value: the ten handover subtasks (as
    in P10.11).

  **(e) The P7.12–P7.18 mapping narrows "Phase 5" to P5.23 alone and drops the
  test doubles.**
  - Files: `ledger/phase-07-cnc-machine-tending/ledger_phase_7.md:294, :315, :336,
    :357, :377, :398, :420` — Dependencies "…; P5.23; P6.31" (P7.12–P7.18).
    The patch log justifies this as "P7.12–P7.18 name only 'Phase 5', so they map
    to the execution half P5.23 alone", while P7.10/P7.11 map to "P5.12, P5.13,
    P5.23". But the scenarios are the same kind of work: all ten execute through
    the backend with the §10.4 test doubles (P7.19 step 2 executes "the scenario
    suite (P7.10–P7.19) through the backend with the §10.4 test doubles (P7.23)"),
    and P7.16 step 1 and P7.17 step 1 invoke the robot test double's states
    directly ("per the §10.4 robot test double", "via the §10.4 test double's fault
    state"). P5.12/P5.13 are the robot/CNC test-double specifications. P5.23 does
    not transitively cover them (its Dependencies are P4.25, P4.27, P5.01, P5.21).
    The blanket "Phase 5" at least covered the doubles ambiguously; the precise
    list now excludes them. Correct value: P5.12, P5.13, P5.23 for P7.12–P7.18, as
    for P7.10/P7.11 (and see observation 2 on the related P7.23 question).
- **Why it is Medium, not High:** no gate's proof is missing and no ordering is
  wrong — every wrong or missing ID points backwards (earlier phase or earlier
  same-phase subtask) or at an external input, so no cycle and no wrong execution
  order is created; the phase-entry gates still backstop ordering; and the hedge
  in P9.01 ("verify at start which subset is actually frozen; if none is frozen,
  record that as a blocker") means a careful worker is told to check. What is
  broken is the ledger's central checkability claim — the graph verification the
  ledger advertises ("0 dangling refs / 0 cycles") does not cover these lines, a
  worker cannot tell from the Dependencies line alone which subtask's output
  satisfies them, and one line now points at the wrong subtask. It is not Low,
  because it is systematic (7 Dependencies lines + 9 Inputs lines + 1 wrong
  mapping + 7 narrowed mappings), it is a partial fix of a finding the ledger
  claims is applied, and the P3.20 error actively misdirects. It is the same
  severity iteration-07 gave the same class (M-02 it-07, Medium).
- **Fix:** finish the re-pointing with an artefact-reference sweep (not a
  phase-word grep) over all Dependencies *and* Inputs lines; correct P9.01's
  P3.20 to P2.19/P2.20; re-point P9.02, P3.20, P3.31, P7.07, P9.09, P9.15,
  P10.06, P10.18, P10.25, P10.27 as above; add P5.12/P5.13 to P7.12–P7.18;
  re-run the graph check and restate the forward-edge count if it changes
  (none of these fixes should add a forward edge: every correct owner is
  earlier-phase or earlier same-phase, except P9.09, where the fix *removes* a
  line). Do not "fix" the justified lines listed in observation 1.

---

## LOW

### L-01 (it-08) — P4.33's verification method spot-checks three edges while its box 2 asserts every edge re-derived

- **File:** `ledger/phase-04-contracts-test-specification/ledger_phase_4.md:725`
  (verification method) vs `:719`–`:722` (boxes 1–4) and step 2.
- **What is wrong:** box 2 reads "Every Implements contract / Exercises / Asserts
  edge in the re-executed record is re-derived against the frozen P4.01 schema and
  P4.11 format; no edge is carried over from the §9.1/§9.3 sketches." Step 2
  likewise says "Check every … edge in the re-executed record was re-derived".
  But the verification method — the check that the box was actually evidenced —
  reads: "Read the re-executed P3.10 record against the frozen P4.01/P4.11
  documents: spot-check three edges (one Implements contract, one Exercises, one
  Asserts) and confirm each cites the frozen schema/format, not a sketch section."
  A worker following the verification method could pass a record in which only 3
  of N edges were re-derived and the rest were carried over from the sketches —
  the exact failure P4.33 exists to prevent. The steps and the box are correct;
  the verification method under-implements them.
- **Why it is Low:** the box and the step state the right (every-edge) requirement,
  so a worker following the subtask in full does the full check; only the
  verification method is weaker than what it verifies. Same class as iteration-05
  L-01 (a verification-method gap), which was Low. It is not a NOT FIXED on
  M-01 it-07: that finding asked for an asserting box, verification method,
  CHECKLIST item, or gate check *somewhere*, and all four now exist.
- **Fix:** make the verification method require the every-edge check (or state a
  defined sampling rule with its coverage, if sampling is the intended method,
  and scope box 2 to match it). Do not weaken box 2 or step 2 to "three edges".

### L-02 (it-08) — MASTER §3 and README rule 4 "Phases 8 and 10" parenthetical now omits Phase 4 / P4.33

- **Files:** `ledger/MASTER_LEDGER.md:58` (§3: "its handover subtask (last in
  execution; in Phases 8 and 10 the final-assembly subtask P8.33/P10.33 is numbered
  after the handover but executes before it) is complete") and
  `ledger/README.md:114–117` (rule 4: "the handover subtask (last in execution in
  each phase; in Phases 8 and 10 the final-assembly subtask P8.33/P10.33 is numbered
  after the handover but executes before it)").
- **What is wrong:** P4.33 is numbered after its handover (P4.32) and executes
  before it — the same pattern the parenthetical enumerates for Phases 8 and 10 —
  but neither sentence mentions Phase 4 or P4.33. These are the exact two sentences
  iteration-03 L-01 fixed for Phases 8/10 ("handover is the last subtask" → "last
  in execution" with the Phases 8/10 qualification); the v8 patch re-introduces
  the same incompleteness for the new case. A worker reading MASTER §3 or README
  rule 4 alone could conclude that only Phases 8 and 10 have a subtask numbered
  after the handover, and run P4.33 after the handover (ID order) — which would
  invert the dependency (the handover lists the P4.33 note).
- **Why it is Low:** the local notes are correct — P4.32's sequencing note
  (`ledger_phase_4.md:703`) states the order explicitly, Phase 4 PLAN §6 sequences
  "9. P3.10 re-execution verification (P4.33) — after P4.01/P4.11 freeze, before
  the handover. 10. Handover (P4.32) last.", and "last in execution" remains true
  for the handover itself. Only the two general statements are incomplete. The
  "last subtask" hits in the Phase 3/4/5 RESEARCH.md files are unaffected — they
  describe the FlexCore template's *format*, explicitly excluded.
- **Fix:** extend the parenthetical in both sentences to Phase 4 / P4.33 (or reword
  to cover any subtask numbered after its handover). Do not renumber P4.33.

---

## Observations, not findings

1. **Justified free-text lines, ruled NOT findings.** The following Dependencies /
   Inputs lines carry free text without a P-ID and were checked individually; each
   is either a research/source reference (not a subtask output), a genuinely
   external input with no producing subtask, or already ID'd in the sibling line:
   P1.01 ("P0.33 (Phase 1 entry condition met)" — the benign parenthetical);
   P7.01 (Dependencies carry P7.27; Inputs' process-spec text is covered by it);
   P8.02/P8.03 ("Gate 0 authorised TIA/CODESYS environment" — an external
   authorisation; no subtask secures the environment, unlike the project, which
   P7.27 secures); P9.16 ("Zenodo release availability (external…)" — no subtask
   produces a Zenodo release); P10.05 (interviews stay labelled an external input;
   Dependencies name P0.19, the assignment record); P5.17 Inputs ("an authorised
   TIA environment (Gate 0 prerequisite…)" — same external-authorisation class as
   P8.02/P8.03); RESEARCH.md / context-file references in Dependencies lines
   (P0.30, P1.12, P8.01–P8.03, P8.07 "context 06", P8.12 "context 11", P8.14,
   P8.22, P10.19, P10.20 — source documents, not subtask outputs; a pre-existing
   pattern prior rounds accepted); first-subtask section-only Inputs (P0.01, P3.01,
   P5.01, P6.01, P9.01 — design sections, no subtask output consumed); "all Phase
   N deliverables" alongside a P-ID range (handover subtasks — the range IS the
   ID); P10.16 Inputs ("the dependency manifests (Cargo.lock / equivalents)" —
   artefacts of the future implementation, no owning subtask exists in a docs-only
   ledger); P1.27 Inputs ("all Phase 1 dependencies" — the external crates
   themselves, not a subtask output). The three justified `None`-form Dependencies
   lines (P7.28, P8.04, P9.10) are unchanged and correctly justified.
2. **P7.23 (test doubles) is consumed by no scenario's Dependencies — pre-existing,
   not a v8 regression.** P7.19 step 2 executes "the scenario suite (P7.10–P7.19)
   through the backend with the §10.4 test doubles (P7.23)", but no P7.10–P7.19
   Dependencies line names P7.23, and P7.23 is numbered after the scenarios, so
   adding it would create ten forward edges. The v8 patch did not create this
   (the P7.12–P7.18 narrowing in M-01 §e is the v8 part: it drops the P5.12/P5.13
   specs the blanket "Phase 5" used to cover). Whether the scenarios should depend
   on P7.23 (built doubles) in addition to P5.12/P5.13 (double specs) is a
   sequencing-design question for a future round, not a v8 defect. Not flagged.
3. **CellGuard count: mine is 26, iteration-07's was 27.** I read all 26 lines: every
   one is a prohibition, negation, or stale-quote correction, and no line uses
   CellGuard as a product name. The one-count difference is in the count, not in
   the ledger's substance; no v7 copy survives to determine whether a v8 edit
   removed one or iteration-07 counted one extra (the patch log mentions no
   CellGuard change). Not a finding; recorded here so the next round does not
   treat the 26-vs-27 difference as a new discrepancy.
4. **Dantas Zenodo pin not re-verified by me.** Iteration-01 verified record 24573176 /
   DOI 10.5281/zenodo.24573176 (v1.5.2, 117 benchmarks / 186 variants) via the Zenodo
   API. My attempt to re-open the record this round failed: a targeted search for
   the record number returned no Zenodo record (the number matched unrelated
   records), and I did not construct the record URL from the number. Corroboration
   from the same searches: the suite's current shape is 117 benchmarks / 186
   variants (v1.5.0, published 24 Nov 2026, record 24496492; v1.3.2, 1 Nov 2026),
   matching the ledger's counts, and the fast release cadence plus the duplicate
   v1.5.0 records (24496492 vs the ledger's 24573144) corroborate the duplicate-
   version hazard the pin-by-record/DOI rule defends against. P9.16 still
   re-verifies the pin at import time. The pin stands on iteration-01's check; this
   round's non-verification is a gap in *my* review, not a ledger finding. Not
   flagged.
5. **P9.11's "P9.14/P9.15" slash notation.** Dependencies read "P9.10, P8.18,
   P9.14/P9.15; …". My parser treats the slash as both IDs (two forward edges,
   P9.11→P9.14 and P9.11→P9.15), as every prior round did, and the sequencing note
   ("complete P9.14/P9.15 before this subtask") reads the same way. The notation
   is ambiguous as written (both? either?), but it is pre-existing, consistently
   interpreted, and the sequencing note covers both. Not flagged.
6. **P8.26's "Phase 1–7 dependencies" → P1.20/P1.27 covers only the
   dependency/licence half.** P8.26 step 1 also runs static analysis over the
   Phase 1–7 implementation artefacts "as they exist at Gate 5", which have no
   owning subtask (they are future implementation, not ledger deliverables, and the
   ledger is docs-only). The mapping is the best available for what can be named;
   the residual is structural, not a patch error. Not flagged.
7. **P9.21's "(pinned environment record)" label covers P5.11 as well as P5.29.**
   P5.29 ("Pin backend versions and the re-verification rule") is the pinned
   environment; P5.11 ("Specify runtime-identity and semantic-profile recording")
   is the per-run identity record. Both are genuinely consumed by the repeatability
   protocol (per-run versions + seeds), so the Dependencies are right; only the
   joint parenthetical label is imprecise. Not flagged — fix opportunistically
   with M-01.
8. **P4.31 was deliberately not changed by the v8 patch, and that is acceptable.**
   P4.31's four conditions are per-contract freeze conditions; the placeholder
   clearing is a phase-exit condition, asserted by P4.33 + the Phase 4 CHECKLIST
   item + the P4.32 handover (which depends on P4.33). MASTER §3 requires every
   CHECKLIST exit-gate item evidenced before a phase is done, so there is no path
   to a Phase 4 exit with P4.33 undone, even though P4.31 itself is not sequenced
   after P4.33. Not flagged.
9. **P4.33's Inputs name P3.10 "(the re-executed record …)"** — the same ID denotes
   both the original Phase 3 subtask (PLACEHOLDER edges) and the re-executed record
   P4.33 verifies. Steps 1–2 disambiguate ("the re-executed P3.10 record", "after
   P4.01/P4.11 froze"), so a worker can follow it, but the ID alone does not
   distinguish the two artefacts. Not flagged — consider naming the re-executed
   record distinctly if P4.33 is ever reworked.

---

## What a re-review must confirm

1. M-01 (it-08) resolved: P9.01's P3.20 corrected to P2.19/P2.20; P9.02, P3.20,
   P3.31, P7.07, P9.09, P9.15, P10.06, P10.18, P10.25, P10.27 re-pointed as
   specified (or explicitly justified as external/source with no owning subtask);
   P5.12/P5.13 added to P7.12–P7.18; graph re-run with the forward-edge count
   restated if it changes.
2. L-01 (it-08) resolved: P4.33's verification method requires the every-edge check
   (or states a defined sampling rule and box 2 is scoped to match it).
3. L-02 (it-08) resolved: MASTER §3 and README rule 4 name Phase 4 / P4.33 in the
   "numbered after the handover but executes before it" parenthetical (or reword
   it generally).
4. M-01 (it-07) stays fixed: P4.33 + Phase 4 CHECKLIST item + P4.32 handover wiring
   + later-gate check intact; P4.01/P4.11 boxes still trigger-recording only.
5. M-02 (it-07) stays fixed where it was fixed: the four wrong-phase corrections
   (P6.07, P6.08, P8.18, P9.16, P10.01) and the 54 re-pointed lines unchanged
   except as M-01 (it-08) directs.
6. L-01 (it-07) stays fixed: `_iterations/ITERATION_LOG.md` exists and matches the
   per-iteration files, including this round when it is added.
7. No new subtask IDs renumbered; subtask count still 358; checkbox counts still
   1,520 / 361 / 1,881 unless a fix deliberately changes them (in which case
   MASTER:37, MASTER:9, and README:70–83 must all be restated together);
   dependency graph re-run over Dependencies **and** Inputs with zero real cycles;
   no `FINALIZATION.md` written before a fresh review returns zero findings.
