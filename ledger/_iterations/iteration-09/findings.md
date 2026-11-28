# Workcell CI Ledger v9 — Independent Review, Iteration 09: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
`ledger/_iterations/ITERATION_LOG.md`, against `docs/foundations/main.md`,
`docs/foundations/system_design.md`, and `docs/context/` v5 (README + 01–15).
Prior rounds verified item by item: `_iterations/iteration-08/findings.md` (3 findings)
and `_iterations/iteration-08/patch-log.md` (the patcher's claims for them) — and, by
spot-check, every finding from iterations 01–07 against the file it patches (see
"Prior-round fix verification" below). Every count and graph result below was
re-derived with my own scripts (see `iteration-log.md`), written fresh for this
review; no prior round's script was reused and no patcher's script was relied on.
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The iteration-08 patch is real work, correctly applied and complete where it
claims to be: P9.01's wrong P3.20 pointer is corrected to P2.19/P2.20 after the
patcher's own read of P2.19/P2.20/P3.20 (and my re-read agrees); P9.02 is
re-pointed in both lines; all six Dependencies lines and all nine Inputs lines
are re-pointed to the owning subtasks I verified by reading each producer;
P5.12/P5.13 are added to all fourteen P7.12–P7.18 lines; P4.33's verification
method now requires the every-edge check; the MASTER §3 / README rule 4
parenthetical now names Phase 4 / P4.33. The counts, the dependency graph, the
traces, and the hard rules all re-verify, and the forward-edge count is
genuinely 24 (the P7.07→P7.27 edge, with its sequencing note). The Dantas
Zenodo pin is CONFIRMED by direct API check this round — see the ruling below;
iteration-08's non-verification is closed.

But a fresh review must return zero findings before finalization, and this round
returns three new ones — all Low. Two are single Inputs lines of the same class
iteration-08's M-01 was closing (free-text record references without an owning
subtask ID) that the patcher's sweep classified as justified but that do not
hold up: P9.30's "the corpus; the relevance sets; the mutant records" (the
corpus has a clean single owner, P9.15, and the other two are recoverable only
by chasing P9.29's ranges) and P10.17's "the licence record (if any)" (the
record that exists is P0.20's UNDECIDED ruling). The third is audit-trail
staleness of the same class iteration-06 already fixed once: `_iterations/
ITERATION_LOG.md` still says the latest patch is v8 and its table ends at
iteration 07 — the v9 patch updated MASTER and README to v9 but never added
the iteration-08 row. None of the three is a wrong owner, a missing gate proof,
or a wrong execution order, which is why all three are Low; but the ledger's
central checkability claim is that every consumed record names its owning
subtask, and these two lines still do not, and the summary log now contradicts
the files it summarises.

## Counts by severity

| Severity | Count |
|---|---|
| Critical (would make a release decision unsafe) | 0 |
| High (a claim a subtask would act on, or a missing proof for a gate) | 0 |
| Medium (stale detail a re-verify rule would catch, or a wrong declaration on a gate subtask) | 0 |
| Low (precision polish or an already-flagged open verification) | 3 |
| **Total** | **3** |

Severity per `README.md`: Critical = would make a release decision unsafe;
High = a claim a subtask would act on, or a missing proof for a gate;
Medium = stale detail a re-verify rule would catch;
Low = precision polish or an already-flagged open verification.

## Dantas Zenodo pin — RULING: CONFIRMED

Checked by me this round, directly against the Zenodo API (see `iteration-log.md`
for the exact calls). `GET https://zenodo.org/api/records/24573176` returned
**HTTP 200**: `id` 24573176, `doi` 10.5281/zenodo.24573176,
`metadata.version` **1.5.2**, `metadata.publication_date` **2026-11-27**,
`metadata.doi` 10.5281/zenodo.24573176, title "A Benchmark Suite with
Semantics-Qualified Expected Verdicts for Formal Verification of IEC 61131-3
Programs", description confirming **117 benchmarks over 186 program variants**.
Latest-ness: `GET https://zenodo.org/api/records/24573176/versions/latest`
(HTTP 200) resolves to record 24573176 itself, and
`GET https://zenodo.org/api/records/24573176/versions` lists **15 versions**,
with 24573176 (v1.5.2, 2026-11-27) first/most recent — ahead of the duplicate
v1.5.0 records 24573144 (2026-11-27) and 24496492 (2026-11-24). The pin in
MASTER §4 and P9.16 (record 24573176, DOI 10.5281/zenodo.24573176, v1.5.2,
published 2026-11-27, 117/186) is therefore correct in every field, and the
record is the latest version.

One caveat, recorded precisely: the literal `is_last` JSON field that
iteration-01 cited is **not present** in the current Zenodo API responses — I
checked the record response, the search-hit response, and the versions-list
response, and none carries an `is_last` key. That field's absence does not
contradict the pin: the `/versions/latest` resolution plus the 15-version list
prove the same fact (this record is the latest version) by a route that does
not depend on the field. MASTER §4's "is_last: true" remains a true statement
about the record, correctly attributed to iteration-01's check; if the wording
is ever revisited, "latest version per `/versions/latest`" is the
currently-observable form. This closes iteration-08 observation 4 (and the
same gap in iteration-07 observation 6). Not a finding.

## Iteration-08 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| M-01 (it-08) §a | P9.01 names P3.20 as a "supported-subset record" | **FIXED** | `phase-09-advanced-intelligence-mutation/ledger_phase_9.md:48` Dependencies now read "P7.27 …; P2.19, P2.20 (supported-subset record — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04); P5.02 (backend capability-declaration table — backend capabilities only, not the language subset)". I read P2.19, P2.20, and P3.20 in full myself: P2.20's deliverable is `20_vendor_subsets.md` (per-vendor coverage tables) — the record; P2.19 consumes the subset (Inputs P2.02–P2.04) and reports what falls outside it; P3.20's deliverable is a completeness-check specification and verdict format and its own Inputs (`ledger_phase_3.md:425`) cite the subset record as consumed — a consumer, not a producer. The reviewer's ruling was right and the patch follows it exactly. Stale string `P3.20, P5.02 (supported-subset` — 0 hits in the ledger. P5.02's title verified: "Freeze the backend capability-declaration table (eight capabilities)". See observation 4 on the P2.19 label. |
| M-01 (it-08) §b | P9.02 left unpatched in both lines; "Gate 0 / Phase 3 record" misattribution | **FIXED** | Inputs (`ledger_phase_9.md:56`) now "P9.01; P2.19, P2.20 (the frozen supported-language subset — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04); P5.02 (backend capability-declaration table, for the backend-capability half); Dantas 2026 timer-semantics finding (§3.3)". Dependencies (`:71`) now "P9.01; P2.19, P2.20 (the supported-subset record); P5.02 (backend capability-declaration table)". Grep `Gate 0 / Phase 3 record` and `Gate 0 supported-subset record`: 0 hits. |
| M-01 (it-08) §c | Six further Dependencies lines with free-text artefact references | **FIXED** | All six verified in the files: P7.07 (`ledger_phase_7.md:180`) "P7.01 (via P7.27 for the Gate 0 source), P7.03, P7.06 — the process specification + execution profile is the Gate 0 external input held and applied by P7.01." plus a new sequencing note (v9, M-01 it-08) and the Phase 7 header note (`:17`) now naming P7.07 alongside P7.01/P7.24; P9.09 (`ledger_phase_9.md:232`) now "P9.08." (free text removed; Inputs `:217` reworded to state the test is run in step 1); P9.15 (`:373`) "P8.21, P9.14; P7.27 (the Gate 0 authorised project …)"; P10.06 (`ledger_phase_10.md:165`) "P7.27 (the Gate 0 project …); P9.15."; P10.18 (`:442`) "P8.33 (the RC deployment/configuration); P10.16."; P10.27 (`:650`) the ten handover subtasks P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32 + P10.21, P10.22 — identical to P10.11's pattern (`:266, :281`). The P7.07 edge adds a genuine forward same-phase edge P7.07→P7.27 (see graph section); P7.27's step 2 lists P7.07 among the subtasks that "cannot close without it". The two sweep extras are also in place: P7.07 Inputs (`:166`) now "P7.01, P7.03, P7.06; … (Gate 0 external input, held and applied by P7.01)" and P3.11 Inputs (`ledger_phase_3.md:237`) now "P3.04; P2.08 (ingestion-phase fingerprinting)" — P2.08's title verified ("Implement fingerprinting (project hash + configuration hash)"). |
| M-01 (it-08) §d | Nine Inputs lines with the same defect | **FIXED** | All nine verified in the files: P3.20 (`ledger_phase_3.md:425`) "P3.14–P3.19; P2.19, P2.20 (supported-subset record from the ingestion phase …)"; P3.31 (`:655`) "P3.25; P2.19, P2.20 (supported-language subset from the ingestion phase …)"; P9.02 (`:56`, see §b); P9.09 (`:217`, see §c); P9.15 (`:358`) "P9.14; P8.21 corpus v1 (extended by this run); P7.27 (the Gate 0 authorised representative PLC project, if it exists); P7.10–P7.19 (the CNC reference program and its §14.3 ten-scenario suite)"; P10.06 (`:150`) "P7.27 (Gate 0 project record, if any); P8.21/P9.15 corpus record."; P10.18 (`:427`) "P8.33 (the RC deployment/configuration — the RC assembled by P8.33, not a Phase 5–6 output as such); P10.16 dependency audit."; P10.25 (`:589`) "…; P8.33 (the RC codebase)."; P10.27 (`:635`) the ten handover subtasks + "context 02 OQ-06 note". Stale strings `Phases 5–6 outputs`, `RC documentation set; P10.21`, `RC deployment/configuration; P10.16`, `Gate 0 process spec/profile`, `backend capability test.` (as a Dependencies entry) — 0 hits each. |
| M-01 (it-08) §e | P7.12–P7.18 mapping narrows "Phase 5" to P5.23 alone, dropping P5.12/P5.13 | **FIXED** | "P5.12, P5.13, P5.23" occurs **18** times in `ledger_phase_7.md`: the 14 fixed lines (7 Dependencies + 7 Inputs for P7.12–P7.18) + the 4 pre-existing P7.10/P7.11 lines — exactly as the patch log claims. Spot-verified Dependencies lines :295, :316, :337, :358, :378, :399, :421 all carry the triple. Titles verified: P5.12 "Specify the robot test double (discrete-event model)", P5.13 "Specify the CNC test double (discrete-event model)", P5.23 "Deliver the Gate 3 execution half" — and P5.23's Dependencies are P4.25, P4.27, P5.01, P5.21 (read in full), so it does not transitively cover the doubles. No forward edge added (all three IDs are earlier-phase). P7.23 itself untouched, per it-08 observation 2. Minor patch-log citation imprecision (not a ledger defect): the patch log cites the Dependencies lines as 294/315/336/357/377/398/420, one less than the current 295/316/337/358/378/399/421 — the P7.07 sequencing-note insertion in the same patch shifted lines below it by one; the lines themselves are correct. |
| L-01 (it-08) | P4.33 verification method spot-checks three edges while box 2 asserts every edge | **FIXED** | `ledger_phase_4.md:725` verification method now reads: "check EVERY Implements contract / Exercises / Asserts edge in the record — every edge, not a sample — and confirm each cites the frozen schema/format, not a sketch section; any edge still carried over from the §9.1/§9.3 sketches is listed as a blocker. Record the number of edges checked." Box 2 and step 2 unchanged (every-edge). Grep `spot-check three edges` over the ledger (excl. `_iterations/`): 0 hits. P4.33 still carries exactly 4 boxes. |
| L-02 (it-08) | MASTER §3 / README rule 4 "Phases 8 and 10" parenthetical omits Phase 4 / P4.33 | **FIXED** | MASTER §3 (`MASTER_LEDGER.md:59`) and README rule 4 (`README.md:114–119`) now read "in Phases 4, 8, and 10 a subtask numbered after the handover — P4.33 in Phase 4, the final-assembly subtasks P8.33/P10.33 in Phases 8 and 10 — executes before it". Grep `Phases 8 and 10` returns only the two fixed sentences themselves (their final-assembly pair clause). No other incomplete enumeration found: `numbered after the handover` appears only in the P4.33 sequencing note, P8.33, P10.33, the Phase 8 header, and the two fixed sentences; `last in execution` elsewhere is the Phase-10-only PLAN statement, complete as written. P4.33 not renumbered. |

**Iteration-08 tally: 3 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED.**

---

## Verified-and-passed (so the findings below are read in proportion)

- **Subtask counts (my own scripts):** 358 subtasks by `## P<N>.<nn>` headings —
  33/32/33/**33**/32/32/32/33/33/32/33, exactly as claimed; sequences complete per phase,
  no duplicates, no gaps; no duplicate subtask titles anywhere in the ledger (358
  titles, 358 unique).
- **Acceptance boxes, true count (line-start):** **1,520 real checkboxes**, per phase
  130/133/132/119/131/128/137/148/136/160/166 — exactly the MASTER:37 / README:70–83
  table. **0 boxes are checked** in all phase ledgers and checklists (line-start
  `- [x]`: 0; the single `- [x]` in the tree is `README.md:69`, inline
  documentation of the convention, not a line-start box).
- **CHECKLIST boxes, true count (line-start):** **361 real checkboxes**, per phase
  33/32/33/32/34/33/33/33/33/32/33; grand total of real checkboxes **1,881**.
- **History arithmetic re-derived, not copied:** v1 acceptance 1,506; v2 1,511;
  checklist v2 359; grand totals v2 1,870, v3/v4/v5/v6/v7 1,876, v8 1,881 — all
  match MASTER:37 / README:77–83 as *values*, and the ranges now also read
  correctly (v3–v7 for the old figures, v8 for the new; v9 adds no subtask and
  no box, so no new history row is owed by the counts — but see L-03: the
  ITERATION_LOG's count-history table still ends at v8).
- **CHECKLIST-to-subtask mapping (box level):** **every one of the 358 subtasks is
  named in at least one box of its phase CHECKLIST**; the only boxes naming no
  subtask are the 3 "Exit-gate review held" items in Phases 3/4/5 — confirming
  the corrected figure of 3.
- **Subtask template:** all 358 subtasks carry objective, trace (labelled `Trace:`
  or `Foundation trace:`), inputs, steps, deliverable, acceptance criteria, owner,
  dependencies, verification method, risks — script-checked with a fresh parser, 0
  missing. No subtask has zero acceptance boxes (per-subtask box counts: min 3,
  max 6; distribution 3:25, 4:222, 5:109, 6:2 — identical to it-08).
- **Dependency graph (my own parser, ranges expanded, `None` = empty, Tarjan SCC):**
  Dependencies-only: **0 cycles, 0 dangling refs, 0 self-loops, 0 cross-phase forward
  edges, 24 forward same-phase edges, every source with a sequencing note** — I
  read each of the 22 sources' sequencing notes individually (P3.06, P4.04, P4.05,
  P4.09, P4.13, P4.14, P4.32, P6.13, P7.01, P7.07, P7.24, P8.18, P8.19, P8.21,
  P8.27, P8.32, P9.11, P9.12, P10.23, P10.29, P10.31, P10.32; P8.19 and P9.11
  carry two edges each). The 24th edge is the genuine P7.07→P7.27 added by the
  v9 patch, with its sequencing note and header update. README rule 3's "24
  forward dependencies" (with the "v8 count was 23" history note) is correct;
  MASTER states no forward count (grep `forward` in MASTER: 0 hits). Union
  (Dependencies + Inputs): exactly **4 strongly-connected groups** —
  {P8.21, P8.22, P8.23}, {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26} —
  the same groups iterations 03–08 ruled genuinely broken, and P4.33 is in no
  SCC. Forward/later-phase Inputs-only refs: exactly the 5 iteration-03–08 list
  (P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26), all
  labelled non-prerequisites. None-form Dependencies lines: 12 (P0.01, P3.01,
  P3.17, P3.29, P4.01, P4.08, P5.01, P6.01, P7.28, P8.04, P8.23, P9.10), as
  recorded.
- **Free-text sweep (my own, all 716 Dependencies + Inputs lines):** keyword-masked
  dump (every P-ID masked to `ID`, parentheticals stripped) flagged 113 lines; I
  read the unmasked text of every line that could name an artefact without an ID
  and dispositioned each (see the justified-lines challenge in observation 1).
  Result: **zero remaining free-text Dependencies/Inputs lines naming a phase or
  a record without an owning subtask ID, except the two lines flagged as L-01
  and L-02 below** — which the patcher's sweep classified as justified and which
  I rule do not hold (see the findings).
- **Traces:** fresh extraction over all 55 phase files: **1,496 `system_design §`
  refs and 658 `main.md §` refs; 0 unresolvable `system_design §` refs** (the
  §20 traces resolve: `# **20. My final principal-engineer assessment**`,
  `system_design.md:1970`, containing "What is not yet established", "My final
  recommendation" with the first milestone, and the "biggest unresolved
  engineering decision" sentence at :2111). The only unresolvable `main.md §`
  refs are the 12 `§1` mentions, all correct negative examples stating that no
  §1 exists (P0.29 steps, P2.30 risk line, Phase 0 PLAN/CONTEXT/CHECKLIST).
  Every system_design section (§§1–20) is cited at least once — bare
  `system_design §3` and bare `§8` are never cited in the phase ledgers; their
  content is carried by §3.1/§3.2/§3.3 and §8.1–§8.5, all traced. Context files
  01–15 are all referenced in the phase ledgers. Semantic spot-checks, all read
  verbatim by me this round: §5.6 six operators and §14.4 seven reference
  mutations reproduced exactly in P9.01; §9.1 `max_cycles: 10` (P7.07's
  non-requirement grounded); §9.3 five scenario parts (P7.09); §7.2 nine node
  types (Project, POU, Function block instance, Variable, PLC task, Physical
  I/O, Robot signal, Interface contract, Test) and eight relations (Calls,
  Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises,
  Asserts) matching P2.16/P2.17; §11.1 thirteen manifest fields counted from
  the table (P6.01 "all 13 fields"); §15.4 five aims (P10.03); §20 first
  milestone — 4 inputs, 6 outputs, 5 acceptance items — reproduced exactly in
  P10.04, including the "starts becoming a real engineering product" standard.
  Random sample of 6 subtask traces (P7.09, P1.26, P1.16, P0.08, P10.03,
  P6.07): all resolve and match their cited sections, including P0.08's two
  UNVERIFIED main.md §2 studies with the Ulewicz candidate identification and
  the retracted 2010 dating.
- **Hard rules:** CellGuard **27** hits, each line read — all prohibition /
  negation / stale-quote-correction contexts; no CellGuard use as a product
  name. (My 27 matches iteration-07's 27; iteration-08's 26 was a counting
  slip in that round — no v9 patch line touches CellGuard, and the v9 patch
  file list confirms no such edit. Recorded here so the next round does not
  treat the 26-vs-27 difference as a new discrepancy; see observation 3.)
  "70% faster" — all hits are prohibitions. "8 hours" / "44 minutes" — only the
  recorded main.md error and the precise "8h 07m 44s → 44m 11s, f7, FDC-based
  only" figure, never as a target. Vendor-neutral(ity) 25 hits by the
  `vendor.neutral` regex — all prohibitions, the §1 scoped rule, or non-goals
  (the three non-negated hyphenated hits are the P0 verification-method grep
  line, the P8.30 risk line quoting the false claim "OPC UA makes us
  vendor-neutral" as a failure mode, and the P9 PLAN non-goal "a universal
  vendor-neutral test runner"). `certif` targeted grep for "is certified /
  establishes compliance / proves compliance / certification achieved" returns
  0 non-negated hits (the only "certified" hits are the P9.32/P10.32 boxes "No
  Phase 9/10 output is described as final, certified, or complete/v1.0", the
  P10.32 CHECKLIST box "no final/certified/v1.0 claim", and README's "The
  product is not certified"). Reduced-time-proves-safe grep returns 0
  non-negated hits. `UNVERIFIED` 155 lines in the ledger (excl. `_iterations/`)
  — sampled 8 lines across phases, every case labels an open item as open, none
  presented as fact. "not independently verified": 1 hit remains — Phase 9
  RESEARCH:88, the Ugarte et al. 2025 paper's venue/article details, correctly
  labelled PARTIALLY VERIFIED with "background only" use. No unqualified PASS:
  every sampled hit is a scoped definition, a negation, or the §8.5 table; the
  P9.31/P10.31 "verdict PASS" is a gate verdict conditioned on every checklist
  item except the handover box evidenced, with a partial gate recorded as NOT
  MET.
- **Prior-round fix verification (spot-check of every iteration-01–07 finding
  class against the file it patches):** M-01 it-07 (P4.33 + Phase 4 CHECKLIST
  item + P4.32 handover wiring `P4.01–P4.31, P4.33` + Phase 5 header consuming
  P4.33 + MASTER §2 Phase 4 exit) intact; M-02 it-07 four wrong-phase
  corrections intact (P6.07 "Phase 4 impact outputs" → P3.04, P3.14, P3.18,
  P3.20; P6.08 "Phase 4 selection outputs" → P3.21, P3.22; P8.18 → P3.21,
  P3.22 + P6.08, P6.31; P9.16 "Phase 1/3 importer" → P2.02, P2.23; P10.01
  "Phase 8" → P6.31); L-01 it-07 (`_iterations/ITERATION_LOG.md` exists) —
  but see L-03 (it-09): the log is now one iteration stale. No prior-round
  residual survives except the two new L-01/L-02 lines below and L-03.
- **Gaps checked and NOT found:** go/no-go five items + verdict/stop
  (P10.05–P10.10 titles match main.md §12); Gate 0 spikes A/B/C (P0.17 plan;
  P5.17–P5.19 run; P5.20 "eight criteria"; P5.21 decision); licence UNDECIDED
  (OQ-04) with the Gate 5 audit circularity recorded (P0.20, P10.17); main.md
  §11 three decisions recorded as reopened/contradictory rather than frozen;
  every system_design top-level section (§§1–20) referenced at least once in a
  phase ledger; OQ-01–OQ-35 each with an owning Phase 0 subtask or named
  later-phase owner (P0.28 step 1 verifies the register; OQ-06/OQ-27 owned by
  P0.23 as recorded-open gaps — see observation 8); iteration-01–08 files
  unedited by the v9 patch (mtimes 09:40–09:49 for the it-08 files; the v9
  patch touched only the files its patch log lists — phases 3, 4, 7, 9, 10
  ledgers, MASTER, README — confirmed by mtime). No `FINALIZATION.md` exists
  anywhere in `ledger/`, correctly.
- **Stale-claim sweeps (whole ledger, excl. `_iterations/`):** `357 subtasks`,
  `356 subtasks`, `22 forward`, `23 forward`, `21 forward`, `20 forward`,
  `Status: v8`, `it is v8`, `in v7`, stale `P8.01–P8.32` / `P10.01–P10.32`
  ranges, `P4.01–P4.32` — **0 hits each**. The only `1,538` / `1,906` hits are
  the two correction-history paragraphs (MASTER:37, README:75) that record the
  wrong v1–v4 figures as wrong. The only `1,516` / `1,876` hits are the v3–v7
  history ranges, correct as written. The only `last subtask` hits are the three
  Phase 3/4/5 `RESEARCH.md` lines describing the FlexCore template's *format*,
  explicitly excluded. `TODO`/`FIXME`/`XXX`: 0 hits.
- **Research carried from iteration-08, not re-opened by me:** NIST SP 800-82
  Rev. 4 Initial Public Draft (comments due 30 Nov 2026), ISO 10218-2:2025,
  IEC 62443-4-1 2018 Ed. 1.0, rusqlite 0.43.0 (2026-11-15), Beremiz v1.6.2
  (2026-11-08), TIA Test Suite v21. No `RESEARCH.md` was touched by the v9
  patch (its file list contains no RESEARCH.md), so nothing in the research
  base changed between v8 and v9; the NIST post-30-Nov re-check is owned by
  Phase 10 and already flagged UNVERIFIED after 28 Nov 2026 in Phase 6
  RESEARCH.md. The Dantas pin is the one research item I re-verified live,
  because the task required it and iteration-08 could not — see the ruling
  above.

---

## LOW

### L-01 (it-09) — P9.30 Inputs name "the corpus; the relevance sets; the mutant records" with no owning subtask ID — the patcher's justification does not hold for the corpus

- **File:** `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:703`
  (Inputs: "P9.29 report; the corpus; the relevance sets; the mutant records.")
  Dependencies (`:718`) name P9.29 only.
- **What is wrong:** this is the same defect class iteration-08's M-01 closed
  everywhere else: three records named in an Inputs line with no owning subtask
  ID. The v9 patch log justifies leaving it: the corpus and relevance sets are
  "outputs of subtasks named in the depended-upon P9.29's Inputs", the mutant
  records "have no single owning subtask", and "naming one ID would repeat the
  M-01(a) wrong-owner error". That justification holds only for the mutant
  records. The corpus HAS a clean single owner: P9.15 (corpus run #1, extending
  P8.21) — P9.29's own Inputs name P9.15 for exactly that. The relevance sets
  have a procedure owner, P9.13 (its deliverable is the relevance-set record
  schema, and its verification method builds one relevance set) — and the sets
  the reviewer must inspect are the ones built during the P9.29 run under that
  procedure. Only the mutant records genuinely lack a single owner (produced
  across P9.14/P9.15/P9.20–P9.23, all inside P9.29's ranges). A worker doing an
  independent review must inspect the underlying records, not just the report —
  P9.30's own step 2 checks ground-truth independence (P9.13) and metric
  correctness (P9.12), IDs that appear in the steps but not in the Inputs line.
  Recovering the owners requires chasing one hop into P9.29's Inputs ranges,
  which the line itself does not state.
- **Why it is Low:** a single Inputs line; every artefact is recoverable in one
  hop through the named P9.29 (whose Dependencies carry P9.11–P9.15 and
  P9.20–P9.23); no wrong owner is asserted; no gate proof is missing (P9.30's
  review still happens, and P9.31 blocks the exit gate on Critical/High
  findings). It is not Medium because it is one line, not systematic, and the
  patcher's reasoning is right about the mutant records.
- **Fix:** re-point the Inputs line, e.g. "P9.29 report; P9.15 (the corpus run
  #1, extending P8.21); P9.13 (relevance-set procedure — the sets built during
  the P9.29 run); P9.20–P9.23 (mutant records)". Do not name a single ID for
  the mutant records alone.

### L-02 (it-09) — P10.17 Inputs name "the licence record (if any)" with no owning subtask ID — the record that exists is P0.20's

- **File:** `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md:404`
  (Inputs: "P10.16 dependency inventory (licenses per dependency); the licence
  record (if any).") Dependencies (`:419`) name P10.16 only.
- **What is wrong:** the v9 patch log justifies this as "licence record, if any
  — OQ-04 UNDECIDED, no producing subtask". That is wrong on the facts: a
  licence record DOES exist by Phase 10, and a subtask produces it. P0.20
  ("Record the licence as UNDECIDED (OQ-04) and bar any open-source claim")
  delivers `17_licence.md`: the conflict, the UNDECIDED ruling, the circularity
  note, and the dependency-licence facts. That is the licence record the audit
  consumes — the audit's own objective is to "enforce the licence-decision
  gate" and record the circularity, both of which are P0.20's contents. The
  "(if any)" hedge misleads: it suggests no record may exist, when the
  UNDECIDED ruling record necessarily exists (Phase 0 is done before Phase 10
  starts). If a licence decision is later recorded by a future subtask, that
  record would supersede P0.20's — but the line as written names neither.
- **Why it is Low:** a single Inputs line; the record is findable via OQ-04 /
  Phase 0 (P0.20 is the only licence subtask); no wrong owner is asserted; the
  audit can still be performed by reading `17_licence.md`. It is the same class
  as L-01: a named record with an identifiable owning subtask, left un-ID'd.
- **Fix:** "P10.16 dependency inventory (licenses per dependency); P0.20 (the
  licence record — the UNDECIDED ruling in `17_licence.md`; if a licence
  decision is later recorded, that record)". Do not drop the "(if any)" hedge
  without replacing it with the P0.20 pointer.

### L-03 (it-09) — `_iterations/ITERATION_LOG.md` is one iteration stale: it still says the latest patch is v8 and ends at iteration 07

- **File:** `ledger/_iterations/ITERATION_LOG.md` (mtime 2026-11-28 09:28:21 —
  before the v9 patch log at 09:49:08; the v9 patch touched MASTER, README, and
  the five phase ledgers but not this file).
- **What is wrong:** the log states "Ledger status after the latest patch: **v8
  — NOT FINALIZED**", its summary table ends at iteration 07 (reviewed v7,
  0/0/2/1, patched to v8), and its count-history table ends at v8
  (358 / 1,520 / 361 / 1,881). Iteration 08 happened: it reviewed v8, returned
  3 findings (0/0/1/2, NOT READY), and was patched to v9 — the per-iteration
  files (`iteration-08/findings.md`, `iteration-log.md`, `patch-log.md`) exist
  and are complete. The summary log now contradicts MASTER (`Status: v9`) and
  README (v9 patch line) and omits an entire iteration. The v9 patch log says
  the it-08 row is "the reviewer's / next round's record, not this patch's" —
  but the log's own purpose, established by L-01 it-07, is to be the
  patch-maintained summary that matches the per-iteration files, and the v8
  patch did create/maintain it for iteration 07. A worker relying on the log
  alone would conclude v8 is the latest patch and iteration 08 never happened.
- **Why it is Low:** the per-iteration files are complete and correct; only the
  summary is behind, and the counts are unchanged between v8 and v9 (358 /
  1,520 / 361 / 1,881), so no figure in the log is wrong as a value — the
  status line and the missing row are. Same class as L-01 it-06 (stale version
  labels), which was Low.
- **Fix:** add the iteration-08 row (reviewed v8; findings 0/0/1/2; verdict NOT
  READY; patched to v9; what the patch fixed: P9.01's P3.20→P2.19/P2.20,
  P9.02/P3.20/P3.31/P7.07/P9.09/P9.15/P10.06/P10.18/P10.25/P10.27 re-pointed,
  P5.12/P5.13 added to P7.12–P7.18, P4.33 verification method every-edge,
  MASTER §3 / README rule 4 parenthetical extended to Phase 4 / P4.33),
  update the status line to v9, and add a v9 count-history row (358 / 1,520 /
  361 / 1,881 — unchanged from v8). Do not backdate the it-08 files.

---

## Observations, not findings

1. **Justified free-text lines, re-challenged line by line — ruled NOT findings,
   except L-01/L-02 above.** My sweep covered all 716 Dependencies/Inputs
   lines (113 keyword-flagged; every one read unmasked). The patcher's
   "justified lines" list in the v9 patch log was checked against the files and
   holds in every case except the two flagged above:
   - P1.01 Dependencies "P0.33 (Phase 1 entry condition met)" — the benign
     parenthetical sanctioned by it-07 M-02; P1.01 Inputs carry the ID too
     ("Phase 0 handover (P0.33)").
   - Section / context / RESEARCH / paper references (source documents, not
     subtask outputs): all Phase 0 Inputs; first-subtask section-only Inputs
     (P3.01, P5.01, P6.01, P9.01); RESEARCH.md refs (P0.30, P1.03, P1.12,
     P1.14, P2.03–P2.05, P2.31, P3.16–P3.17, P3.28–P3.29, P4.08, P4.18,
     P5.04–P5.09, P5.19, P5.28–P5.29, P8.01–P8.04, P8.14, P8.22, P9.03, P9.10,
     P9.16, P10.12, P10.19–P10.20); context-file refs (P3.03, P3.25, P4.03,
     P4.10, P8.07 "context 06", P8.12 "context 11", P10.30 "context 14",
     P2.13, P6.02, P9.06, P9.12, P10.27 "context 02 OQ-06 note"); named-paper
     / methodology refs (P3.06 Rothermel & Harrold, P9.08/P9.10 ISSRE 2023,
     P9.13/P9.17 Dantas ground-truth method, P9.02 Dantas timer-semantics
     finding, P1.02 Cargo Book, P9.01 STMutants taxonomy, P8.23 Dantas
     methodology precedent — P8.23's Inputs name §15.3 methods "defined here"
     plus the paper precedent; no subtask produces a method); section refs
     (P3.05 §5.1, P3.07 §7.3, P3.08 §6.3, P3.09 §7.2, P3.21 §8.3, P9.25 §8.4,
     P10.11 main.md §6, P2.30 foundation documents, P0.31
     system_design/main.md/context files, P9.06/P9.12 §15.2 formulas, P9.21
     §11.1 manifest fields). I verified the "Phase 0 FILE" cluster individually
     (P1.04, P1.15, P1.16, P1.21, P1.24, P1.25, P1.26, P1.29, P2.01, P2.33):
     every file name carries its owning P-ID in parentheses in the same line.
   - Parenthetical labels attached to an ID in the same line: the patcher's
     list (P1.01 Inputs, P1.04, P1.15, P1.16, P1.21, P1.24–P1.26, P1.29, P2.01,
     P2.03, P2.05, P2.33, P3.04, P3.06, P3.13, P3.14, P3.18, P3.19, P3.30,
     P4.01, P4.15, P4.33, P5.03, P5.20, P5.22, P5.23, P5.27, P6.03, P6.06,
     P6.07, P6.08, P6.11, P6.12, P6.18, P6.29, P6.32, P7.10, P7.11, P7.21,
     P7.22, P7.24, P7.25, P7.33, P8.02, P8.03, P8.09–P8.11, P8.17, P8.18,
     P8.21, P8.31, P8.32, P8.33, P9.04, P9.05, P9.07, P9.11, P9.12, P9.14,
     P9.15, P9.19, P9.21, P9.23, P9.29, P9.31, P9.32, P10.01, P10.02, P10.03,
     P10.06, P10.07, P10.08, P10.09, P10.11, P10.12, P10.13, P10.15, P10.18,
     P10.20, P10.21, P10.22, P10.23, P10.24, P10.25, P10.27, P10.30, P10.32) —
     spot-verified in full for P3.15/P3.22 ("P3.05–P3.10/P3.05–P3.15 unresolved
     records" — the range IS the ID), P3.18 ("Phase 4 contract schema (P4.01
     …)"), P4.15 ("Phase 5 backend reset capability (P5.26) as a
     cross-reference"), P8.21 ("Phase 7 CNC project (… — P7.27)"), P9.29 ("the
     corpus" alongside the P9.11–P9.15 / P9.20–P9.23 ranges), P10.02 ("Phase 8
     RC (P8.33) + draft report (P8.28); Phase 9 benchmark report (P9.29)"),
     P10.08 ("the agreed mutation benchmark (P8.21/P9.15 corpus — name it)"),
     P10.23 ("the RC evidence package (P10.28 draft)"). All hold.
   - Genuinely external inputs with no producing subtask: P5.17/P5.18 Inputs
     and P8.02/P8.03 Dependencies (authorised/licensed TIA/CODESYS
     environments — I searched Phase 0 for any subtask producing an environment
     authorisation record: none exists; P0.17 defines the spike plan, P7.27
     secures the *project*, not the environment); P9.16 Dependencies (Zenodo
     release availability); P10.05 Inputs/Dependencies (interview records —
     Dependencies name P0.19, the assignment record); P1.27 Inputs ("all Phase
     1 dependencies" — the external crates themselves); P10.16 Inputs
     (dependency manifests, Cargo.lock / equivalents — artefacts of the future
     implementation, no owning subtask in a docs-only ledger); P3.12 Inputs
     ("two project revisions, baseline + candidate, with fingerprints" — the
     external project under analysis; P2.08/P2.21 produce the fingerprinting
     and the diff input, not the revisions themselves).
   - Sibling-line coverage: P7.01 Inputs (process-spec text covered by its
     Dependencies line carrying P7.27); P3.10 Inputs (the §9.1/§9.3 sketches
     are labelled PLACEHOLDER and explicitly NOT dependencies, with P4.01/P4.11
     IDs); P10.09 Inputs ("P10.05 interview records" — ID in the same line).
   - Hedge / condition sentences attached to ID'd lines: P9.01 "verify at start
     which subset is actually frozen…", P9.08 Dependencies "If no backend
     coverage capability is recorded…", P9.09 Inputs "run in step 1 of this
     subtask…", P10.05 "verify at start whether any exist…".
   - "All Phase N deliverables" alongside a P-ID range (handover subtasks —
     the range IS the ID): P0.32, P0.33, P1.31, P1.32; the handover CHECKLIST
     lines naming "CHECKLIST.md exit-gate evidence" with ID'd exit-gate records
     (P6.32, P7.33, P8.32, P9.32, P10.32).
2. **P10.04 Inputs — "the prototype inputs" — challenged, ruled
   borderline-justified, not flagged.** `ledger_phase_10.md:104`: "P10.01;
   P9.29; the prototype inputs (one PLC project revision, its modified
   revision, a known test suite, a supported execution environment — §20)."
   The four inputs are quoted verbatim from system_design §20, and step 1 is
   precisely "verify the prototype inputs exist and are recorded". The project
   half has a clean owner (P7.27, the Gate 0 project) and the environment half
   is genuinely external (same class as P5.17); but the "modified revision" is
   created by the pilot, not by any ledger subtask, and §20 does not say which
   test suite is "the known" one, so no complete correct re-pointing exists
   without an interpretive judgement. The §20 quote is complete and
   self-contained as a check. Fix opportunistically (add P7.27 for the project
   revisions; name the suite or record it as TBD) with L-01/L-02; do not invent
   a suite owner.
3. **P10.14 Inputs — "one complete RC run bundle" — challenged, ruled
   justified, not flagged.** The bundle is produced by the human build
   following P10.25's procedure (`rc-build-procedure.md` + completed
   checklist); no ledger subtask produces the bundle itself (the ledger is
   docs-only and runs no code — P10.25's own objective says so). The patcher's
   justification holds as stated. Fix opportunistically: name P10.25 as the
   procedure whose completed checklist evidences the bundle.
4. **P2.19 in the P9.01/P9.02 pointer — imprecise label, not a wrong owner.**
   The fixed lines read "P2.19, P2.20 (supported-subset record — the per-vendor
   coverage tables…)". Strictly, the per-vendor coverage tables are P2.20's
   deliverable alone; P2.19 consumes the subset definition (Inputs P2.02–P2.04)
   and produces unsupported-construct reporting. The pair is what iteration-08
   prescribed, both IDs are in the right phase, and no worker is misdirected —
   so this is FIXED as prescribed, not a residual. If the line is ever
   reworked, label P2.19 as the reporting side ("unsupported-construct
   reporting against the subset") and P2.20 as the record.
5. **P7.23 (test doubles) is consumed by no scenario's Dependencies —
   pre-existing, not a v9 regression.** Unchanged since it-08 observation 2.
   P7.19 step 2 executes "the scenario suite (P7.10–P7.19) through the backend
   with the §10.4 test doubles (P7.23)", but no P7.10–P7.19 Dependencies line
   names P7.23, and P7.23 is numbered after the scenarios, so adding it would
   create ten forward edges. Whether the scenarios should depend on P7.23 (the
   built doubles) in addition to P5.12/P5.13 (the double specs, now correctly
   named) is a sequencing-design question for a future round. Not flagged.
6. **P9.11's "P9.14/P9.15" slash notation.** Dependencies read "P9.10, P8.18,
   P9.14/P9.15; …". My parser treats the slash as both IDs (two forward edges,
   P9.11→P9.14 and P9.11→P9.15), as every prior round did, and the sequencing
   note ("complete P9.14/P9.15 before this subtask") reads the same way. The
   notation is ambiguous as written (both? either?), but it is pre-existing,
   consistently interpreted, and the sequencing note covers both. Not flagged.
7. **P8.26's "Phase 1–7 dependencies" → P1.20/P1.27 covers only the
   dependency/licence half.** P8.26 step 1 also runs static analysis over the
   Phase 1–7 implementation artefacts "as they exist at Gate 5", which have no
   owning subtask (they are future implementation, not ledger deliverables, and
   the ledger is docs-only). The mapping is the best available for what can be
   named; the residual is structural, not a patch error. Not flagged.
8. **MASTER §4's OQ-06 sentence overstates who produces the operational
   definition.** MASTER §4 says no subtask may claim "supported" "without the
   operational definition Phase 0 is required to produce". In fact no subtask
   produces that definition: P0.23 records OQ-06 as OPEN ("'qualified'/
   'supported' is never operationalised in the design… Record as OPEN") and
   P0.28 verifies OQ-06's owner as P0.23. The operative rule as enforced — no
   "supported" claim until the definition exists — is clear and honest, and
   the definition itself cannot be produced from foundations that do not give
   it. The sentence is loose summary wording, not a ledger defect. Consider
   rewording to "without the operational definition (OQ-06, OPEN, owned by
   P0.23)" if §4 is ever reworked. Not flagged.
9. **P4.33's Inputs name P3.10 for both the original and the re-executed
   record.** Steps 1–2 disambiguate ("the re-executed P3.10 record", "after
   P4.01/P4.11 froze"), so a worker can follow it, but the ID alone does not
   distinguish the two artefacts. Pre-existing (it-08 observation 9). Not
   flagged — consider naming the re-executed record distinctly if P4.33 is
   ever reworked.
10. **P9.21's "(pinned environment record)" label covers P5.11 as well as
    P5.29.** P5.29 ("Pin backend versions and the re-verification rule") is the
    pinned environment; P5.11 ("Specify runtime-identity and semantic-profile
    recording") is the per-run identity record. Both are genuinely consumed by
    the repeatability protocol (per-run versions + seeds), so the Dependencies
    are right; only the joint parenthetical label is imprecise. Pre-existing
    (it-08 observation 7). Not flagged — fix opportunistically with L-01/L-02.

---

## What a re-review must confirm

1. L-01 (it-09) resolved: P9.30 Inputs name P9.15 (corpus), P9.13
   (relevance-set procedure), and P9.20–P9.23 (mutant records) — or an
   explicitly justified equivalent; no single ID invented for the mutant
   records alone.
2. L-02 (it-09) resolved: P10.17 Inputs name P0.20 (the licence record — the
   UNDECIDED ruling in `17_licence.md`).
3. L-03 (it-09) resolved: `_iterations/ITERATION_LOG.md` carries the
   iteration-08 row, the status line reads v9, and the count-history table has
   a v9 row (358 / 1,520 / 361 / 1,881).
4. M-01/L-01/L-02 (it-08) stay fixed: P9.01's P2.19/P2.20 pointer, P9.02 both
   lines, the six Dependencies + nine Inputs re-pointings, P5.12/P5.13 on
   P7.12–P7.18, P4.33's every-edge verification method, the MASTER §3 / README
   rule 4 parenthetical.
5. M-01/M-02/L-01 (it-07) stay fixed: P4.33 + Phase 4 CHECKLIST item + P4.32
   handover wiring + later-gate check intact; P4.01/P4.11 boxes still
   trigger-recording only; the four wrong-phase corrections unchanged.
6. No new subtask IDs renumbered; subtask count still 358; checkbox counts
   still 1,520 / 361 / 1,881 unless a fix deliberately changes them (in which
   case MASTER:37, MASTER:9, and README:70–83 must all be restated together);
   dependency graph re-run over Dependencies **and** Inputs with zero real
   cycles; forward Dependencies edge count restated if it changes from 24;
   no `FINALIZATION.md` written before a fresh review returns zero findings.
