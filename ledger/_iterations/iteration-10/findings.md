# Workcell CI Ledger v10 — Independent Review, Iteration 10: Findings

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
`ledger/_iterations/ITERATION_LOG.md`, against `docs/foundations/main.md`,
`docs/foundations/system_design.md`, and `docs/context/` v5 (README + 01–15).
Prior rounds verified item by item: `_iterations/iteration-09/findings.md` (3 findings)
and `_iterations/iteration-09/patch-log.md` (the patcher's claims for them) — and, by
spot-check, every finding from iterations 01–08 against the file it patches (see
"Prior-round fix verification" below). Every count and graph result below was
re-derived with my own scripts (see `iteration-log.md`), written fresh for this
review; no prior round's script was reused and no patcher's script was relied on.
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The iteration-09 patch is real work, correctly applied and complete where it
claims to be: P9.30's Inputs now name P9.15 (corpus run #1), P9.13
(relevance-set procedure), and P9.20–P9.23 (mutant records), after my own
full read of each of those subtasks confirms they own what is claimed;
P10.17's Inputs now name P0.20, the licence record holding the UNDECIDED
ruling in `17_licence.md`, with no licence presented as existing; and
`_iterations/ITERATION_LOG.md` now carries rows for iterations 01–09, status
v10, and count-history rows for v9 and v10. The counts, the dependency graph,
the traces, and the hard rules all re-verify, the forward-edge count is
genuinely 24, and MASTER_LEDGER.md:13 now states the correct per-phase split
33/32/33/32/33/32/32/33/33/32/33 (Phase 3 = 32, Phase 4 = 33) — the
transposition the v10 patch log flagged as NOT patched was corrected by the
coordinator after the patch log was written (MASTER mtime 09:59:37, 19 seconds
after the patch log at 09:59:18), confirmed by my own direct heading count.

But a fresh review must return zero findings before finalization, and this
round returns three new ones — all Low. One is a self-contradicting
Dependencies line of the same class iterations 08–09 policed (P7.01 names
P7.27 and then says "none within this phase", when P7.27 is in Phase 7). One
is audit-trail ordering: the v10 patch line sits above the v9 patch line in
both MASTER and README while v2–v8 ascend, so the header stack reads
v2…v8, v10, v9. One is citation precision on the Dantas pin: my live Zenodo
check this round proves iteration-09's "the `is_last` field is absent" caveat
wrong — the field IS returned, nested at
`metadata.relations.version[0].is_last` — but the ledger's five bare
"`is_last: true`" citations give no JSON path, and a top-level check (the
natural reading, and exactly the check iteration-09 ran) finds no such field.
None of the three is a wrong owner, a missing gate proof, a wrong count, or a
wrong execution order, which is why all three are Low; but this is the 10th
and final scheduled review round, and finalization is earned only by a fresh
review returning zero findings — these three Lows, patched, still need that
fresh zero-finding review.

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

## Dantas Zenodo pin — RULING: CONFIRMED (and iteration-09's `is_last` caveat corrected)

Checked by me this round, directly against the Zenodo API (see
`iteration-log.md` for the exact calls). `GET
https://zenodo.org/api/records/24573176` returned **HTTP 200** (9,206 bytes):
`id` 24573176, `doi` 10.5281/zenodo.24573176, `metadata.version` **1.5.2**,
`metadata.publication_date` **2026-11-27**, title "A Benchmark Suite with
Semantics-Qualified Expected Verdicts for Formal Verification of IEC 61131-3
Programs", description confirming **117 benchmarks over 186 program variants**
(25 textual Ladder Diagram, 88 graphical Ladder Diagram, 58 Structured Text,
7 Function Block Diagram, 5 Sequential Function Chart, 3 Instruction List —
25+88+58+7+5+3 = 186). Latest-ness: `GET
https://zenodo.org/api/records/24573176/versions/latest` returns **HTTP 301**
and resolves (after redirect) to record 24573176 itself, and `GET
https://zenodo.org/api/records/24573176/versions` lists **15 versions**, with
24573176 (v1.5.2, 2026-11-27) first/most recent — ahead of the duplicate
v1.5.0 records 24573144 (2026-11-27) and 24496492 (2026-11-24). The pin in
MASTER §4 and P9.16 (record 24573176, DOI 10.5281/zenodo.24573176, v1.5.2,
published 2026-11-27, 117/186) is therefore correct in every field, and the
record is the latest version.

Correction to iteration-09, established by this round's live check:
iteration-09 claimed the literal `is_last` JSON field "is not present in the
current Zenodo API responses — I checked the record response, the search-hit
response, and the versions-list response, and none carries an `is_last` key".
That is wrong. The field **is** present in the current API responses, nested
under `metadata.relations.version`: in the record response,
`metadata.relations.version[0]` is `{"index": 15, "is_last": true, "parent":
{"pid_type": "recid", "pid_value": "21642385"}}` (`conceptrecid` 21642385);
in the versions-list response the same nested field is `true` for 24573176
and `false` for all 14 older versions. Iteration-09 evidently checked only
top-level keys (the top-level object indeed has no `is_last` key — its keys
are `conceptdoi, conceptrecid, created, doi, doi_url, files, id, links,
metadata, modified, owners, recid, revision, state, stats, status,
submitted, swh, title, updated`). Iteration-02's narrower wording ("no
top-level `is_last` field") was accurate; iteration-09's unqualified
"absent" was not. The ledger's "`is_last: true`" citations are therefore
true statements, correctly attributed to iteration-01's check — but they
state the field bare, with no JSON path, so a re-checker reading the
citation at face value looks at the top level, finds nothing, and (as
iteration-09 did) concludes the field does not exist. That is L-03 below:
the pin is CONFIRMED, the citation path is what is missing.

## Iteration-09 fix verification (checked by me, not taken from the patch log)

| # | Finding | Verdict | Evidence (this review) |
|---|---|---|---|
| L-01 (it-09) | P9.30 Inputs name "the corpus; the relevance sets; the mutant records" with no owning subtask ID | **FIXED** | `phase-09-advanced-intelligence-mutation/ledger_phase_9.md:703` Inputs now read "P9.29 report; P9.15 (the corpus run #1, extending P8.21); P9.13 (relevance-set procedure — the sets built during the P9.29 run); P9.20–P9.23 (mutant records)." — the finding's suggested fix, verbatim. I read each claimed owner in full: P9.15 ("Create corpus run #1…") delivers "Corpus run #1 (additional revision pairs extending P8.21 corpus v1 + updated version record)" — the corpus the reviewer inspects, and P9.29's own Inputs name P9.15 for exactly that; P9.13 ("Define the ground-truth establishment procedure…") delivers `ground-truth-procedure.md` + the relevance-set record schema, and its verification method builds one relevance set — the procedure owner; P9.20 (false omissions + dependency-resolution coverage), P9.21 (repeatability protocol + report), P9.22 (overhead accounting), P9.23 (per-change-class mutation-detection table) produce the mutant records across all four, all inside P9.29's Dependencies ranges (P9.11–P9.15, P9.20–P9.23) — no single ID invented for the mutant records alone, as directed. Dependencies (`:718`, P9.29 only) unchanged, as the fix was Inputs-only. Stale string `the corpus; the relevance sets; the mutant records` — 0 hits in the ledger (excl. `_iterations/`). |
| L-02 (it-09) | P10.17 Inputs name "the licence record (if any)" with no owning subtask ID | **FIXED** | `phase-10-pilot-verification-release-hardening/ledger_phase_10.md:404` Inputs now read "P10.16 dependency inventory (licenses per dependency); P0.20 (the licence record — the UNDECIDED ruling in `17_licence.md`; if a licence decision is later recorded, that record)." — the finding's suggested fix. I read P0.20 in full ("Record the licence as UNDECIDED (OQ-04) and bar any open-source claim", `ledger_phase_0.md:441`): deliverable `17_licence.md` — the conflict, the UNDECIDED ruling, the circularity note, and the dependency-licence facts. That is the licence record the audit consumes: P10.17's objective is to "enforce the licence-decision gate" and record the circularity, both P0.20's contents. No licence is presented as existing anywhere in P10.17: step 1 records UNDECIDED "unless a licence decision with decision-maker and date exists", step 3 enforces "if the licence is undecided, the RC must NOT be published as open-source and no licence may be claimed", and the acceptance boxes require the UNDECIDED-or-decided-with-citation recording plus the circularity. Dependencies (`:419`, P10.16 only) unchanged, as the fix was Inputs-only. Stale string `the licence record (if any)` — 0 hits in the ledger (excl. `_iterations/`). |
| L-03 (it-09) | `_iterations/ITERATION_LOG.md` is one iteration stale (latest patch v8, table ends at iteration 07) | **FIXED** | The log now states "Ledger status after the latest patch: **v10 — NOT FINALIZED**", its summary table carries rows 01–09, and its count-history table carries v1, v2, v3–v7, v8, v9, v10. I checked every row against the per-iteration `findings.md` files: 01 v1 0/5/3/10 (18); 02 v2 0/1/0/4 (5); 03 v3 0/0/1/2 (3); 04 v4 0/0/2/0 (2); 05 v5 0/0/0/1 (1); 06 v6 0/0/0/1 (1); 07 v7 0/0/2/1 (3); 08 v8 0/0/1/2 (3); 09 v9 0/0/0/3 (3) — all match, verdicts all NOT READY, patch versions v2–v10 in order. The iteration-08 row's "what the patch fixed" text matches the it-08 patch log; the iteration-09 row matches the it-09 findings + this patch. Count-history rows v9 and v10 both read 358 / 1,520 / 361 / 1,881, matching the re-count. Notes 08 and 09 are present in the existing style (08: forward 23 → 24, new P7.07→P7.27; 09: no new subtask, no checkbox change, no dependency-graph change). |

**Iteration-09 tally: 3 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED.**

---

## Verified-and-passed (so the findings below are read in proportion)

- **Subtask counts (my own scripts):** 358 subtasks by `## P<N>.<nn>` headings —
  33/32/33/**32**/**33**/32/32/33/33/32/33 (Phase 3 = 32, last P3.32; Phase 4 =
  33, last P4.33), exactly as claimed in MASTER:13 and the MASTER phase map
  (P0.01–P0.33 … P10.01–P10.33); sequences complete per phase, no duplicates,
  no gaps; no duplicate subtask titles anywhere in the ledger (358 titles,
  358 unique). The transposed 33/32/33/**33/32** split survives only in
  closed historical files — it-07 patch-log:17, it-08 findings:84, it-08
  iteration-log:43,69, it-09 iteration-log:37 — which must not be edited; it
  is no longer stated anywhere in the live ledger (see observation 6).
- **Acceptance boxes, true count (line-start):** **1,520 real checkboxes**, per phase
  130/133/132/119/131/128/137/148/136/160/166 — exactly the MASTER:39 /
  README:70–85 table. **0 boxes are checked** in all phase ledgers and
  checklists (line-start `- [x]`: 0; the single `- [x]` in the tree is
  `README.md:71`, inline documentation of the convention, not a line-start
  box).
- **CHECKLIST boxes, true count (line-start):** **361 real checkboxes**, per phase
  33/32/33/32/34/33/33/33/33/32/33; grand total of real checkboxes **1,881**.
- **History arithmetic re-derived, not copied:** v1 acceptance 1,506; v2 1,511;
  checklist v2 359; grand totals v2 1,870, v3/v4/v5/v6/v7 1,876, v8 1,881 — all
  match MASTER:39 / README:77–85 as *values*, and the ranges now also read
  correctly (v3–v7 for the old figures, v8 for the new; v9 and v10 add no
  subtask and no box). The only `1,538` / `1,906` hits (2 each) are the two
  correction-history paragraphs (MASTER:39, README:78) recording the wrong
  v1–v4 figures as wrong; the only `1,516` / `1,876` hits (2 each) are the
  v3–v7 history ranges, correct as written.
- **CHECKLIST-to-subtask mapping (box level):** **every one of the 358 subtasks is
  named in at least one box of its phase CHECKLIST**; the only boxes naming no
  subtask are the 3 "Exit-gate review held" items in Phases 3/4/5 — confirming
  the corrected figure of 3.
- **Subtask template:** all 358 subtasks carry objective, trace (labelled `Trace:`
  or `Foundation trace:`), inputs, steps, deliverable, acceptance criteria, owner,
  dependencies, verification method, risks — script-checked with a fresh parser, 0
  missing. No subtask has zero acceptance boxes (per-subtask box counts: min 3,
  max 6; distribution 3:25, 4:222, 5:109, 6:2 — identical to it-08/it-09).
- **Dependency graph (my own parser, ranges expanded, `None` = empty, Tarjan SCC):**
  Dependencies-only: **0 cycles, 0 dangling refs, 0 self-loops, 0 cross-phase forward
  edges, 24 forward same-phase edges, every source with a sequencing note** — I
  verified each of the 24 sources carries a sequencing note in its own block
  (P3.06, P4.04, P4.05, P4.09, P4.13, P4.14, P4.32, P6.13, P7.01, P7.07, P7.24,
  P8.18, P8.19, P8.21, P8.27, P8.32, P9.11, P9.12, P10.23, P10.29, P10.31,
  P10.32; P8.19 and P9.11 carry two edges each). The 24 edges:
  P3.06→P3.17, P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16,
  P4.14→P4.18, P4.32→P4.33, P6.13→P6.16, P7.01→P7.27, P7.07→P7.27,
  P7.24→P7.27, P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23,
  P8.27→P8.28, P8.32→P8.33, P9.11→P9.14, P9.11→P9.15, P9.12→P9.13,
  P10.23→P10.28, P10.29→P10.33, P10.31→P10.33, P10.32→P10.33. README rule 3's
  "24 forward dependencies" (with the "v8 count was 23" history note) is
  correct; MASTER states no forward count (`forward` grep in MASTER: 0 hits).
  Union (Dependencies + Inputs): exactly **4 strongly-connected groups** —
  {P8.21, P8.22, P8.23}, {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26} —
  the same groups iterations 03–09 ruled genuinely broken, and P4.33 is in no
  SCC. Forward/later-phase Inputs-only refs: exactly the 5 iteration-03–09 list
  (P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26), all
  labelled non-prerequisites. None-form Dependencies lines: 12 (P0.01, P3.01,
  P3.17, P3.29, P4.01, P4.08, P5.01, P6.01, P7.28, P8.04, P8.23, P9.10), as
  recorded.
- **Free-text sweep (my own, all 716 Dependencies + Inputs lines):** keyword-masked
  dump (every P-ID masked to `ID`, parentheticals stripped) flagged 181 lines
  on a broader keyword set than it-09's (mine adds `§`, `test`, `set`, `run`;
  it-09 flagged 113). I read the unmasked text of every flagged line that
  could name an artefact without an ID. Result: **zero remaining free-text
  Dependencies/Inputs lines naming a subtask-produced record without an owning
  subtask ID, except the one line flagged as L-01 below** (P7.01's trailing
  clause). The 13 Inputs lines with no P-ID at all are all section / context /
  RESEARCH / named-paper refs (P0.01, P3.01, P3.17, P3.29, P4.08, P4.18,
  P5.01, P6.01, P7.01, P7.28, P8.04, P9.01, P9.10) — source documents or
  external papers, not subtask outputs; P7.01's process-specification text is
  covered by its Dependencies line carrying P7.27. Zero Dependencies lines
  with no P-ID (excluding the 12 None-form lines).
- **Traces:** fresh extraction over all 55 phase files: **748 `system_design §`
  refs** (grep `-o "system_design §"` gives 750 literal occurrences — the
  2-difference is two occurrences my section-number regex does not capture)
  and **324 `main.md §` refs** (grep `-o` gives 331); **0 unresolvable
  `system_design §` refs** (all 67 sections §§1–20 incl. subsections exist in
  `system_design.md`, 2,110 lines). The only unresolvable `main.md §` refs are
  the 6 `§1` mentions, all correct negative examples stating that no §1 exists
  (P0.29 steps, P2.30 risk line, Phase 0 PLAN/CONTEXT/CHECKLIST). Every
  system_design top-level section (§§1–20) is cited at least once in the phase
  ledgers; bare `system_design §3` and bare `§8` are never cited in the phase
  ledgers (their content is carried by §3.1/§3.2/§3.3 and §8.1–§8.5, all
  traced). Context files 01–15 are all referenced in the phase ledgers. The
  lettered `main.md §6B–§6E` refs (14 occurrences) resolve to §6's own
  lettered v0.1 scope parts (A. Project ingestion, B. Change-impact analysis,
  C. Test specification, D. Test execution, E. Regression evidence) — the
  lettering is the source's, and the CONTEXT files gloss each one. Zero
  unresolvable refs inside subtask Trace lines (both `Trace:` and `Foundation
  trace:` label forms). Note on prior-round totals (observation 7): it-02
  through it-09 all report 1,496 `system_design §` refs and 658 `main.md §`
  refs — about twice the grep-verifiable totals above. That is a
  double-count in those rounds' scripts, not a ledger defect; the
  resolvability conclusions are unaffected under my recount.
- **Semantic spot-checks, all read verbatim by me this round against the
  sources:** §5.6 six operators and §14.4 seven reference mutations
  reproduced exactly in P9.01; §9.1 `max_cycles: 10`
  (`system_design.md:1061`); §9.3 five scenario parts; §7.2 nine node types
  (Project, POU, Function block instance, Variable, PLC task, Physical I/O,
  Robot signal, Interface contract, Test) and eight relations (Calls, Reads,
  Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts)
  matching P2.16/P2.17; §11.1 thirteen manifest fields counted from the table
  (P6.01 "all 13 fields"); §15.4 five aims + three questions, including the
  "70% faster" prohibition; §17 Spike A/B/C present in the source
  (`system_design.md:1863–1871`); §20 first milestone — 4 inputs, 6 outputs,
  5 acceptance items — reproduced exactly in P10.04, including the "starts
  becoming a real engineering product" standard. Random trace sample (fresh
  this round, different from it-09's): P0.08 (main.md §2 TUM 2014 study,
  Ulewicz candidate identification, 2010 retraction — all as written),
  P1.26 (§9.4 clock domains), P5.17 (§17 Spike A), P6.07 (§11.2, §8.2,
  §7.2–§7.3, main.md §6B), P8.22 (§15.3 Dantas) — all resolve and match their
  cited sections.
- **Hard rules:** CellGuard **27 hits case-insensitive (26 case-sensitive)**,
  each line read — all prohibition / negation / stale-quote-correction
  contexts; no CellGuard use as a product name. (This resolves the it-08
  "26" vs it-09 "27" difference: it-08 counted case-sensitive, it-09
  case-insensitive. The 27th is `ledger_phase_0.md:97`, "CELLGUARD" in
  capitals — "Do not cite the Rockwell Automation CELLGUARD record as an
  established fact" — a prohibition, correctly labelled UNVERIFIED, not a
  product-name use.) "70% faster" — all hits are prohibitions. "8 hours" /
  "44 minutes" — only the recorded main.md error and the precise "8h 07m 44s
  → 44m 11s, f7, FDC-based only" figure, never as a target. Vendor-neutral(ity)
  25 hits by the `vendor.neutral` regex — all prohibitions, the §1 scoped
  rule, or non-goals (the three non-negated hyphenated hits are the P0
  verification-method grep line, the P8.30 risk line quoting the false claim
  "OPC UA makes us vendor-neutral" as a failure mode, and the P9 PLAN
  non-goal "a universal vendor-neutral test runner"). `certif` targeted grep
  for "is certified / establishes compliance / proves compliance /
  certification achieved" returns 0 non-negated hits (the only "certified"
  hits are the P9.32/P10.32 boxes "No Phase 9/10 output is described as
  final, certified, or complete/v1.0", the P10.32 CHECKLIST box "no
  final/certified/v1.0 claim", and README's "The product is not certified").
  Reduced-time-proves-safe grep returns 0 non-negated hits. `UNVERIFIED` 155
  lines in the ledger (excl. `_iterations/`) — sampled 8 lines across phases,
  every case labels an open item as open, none presented as fact. "not
  independently verified": 1 hit remains — Phase 9 RESEARCH:88, the Ugarte
  et al. 2025 paper's venue/article details, correctly labelled PARTIALLY
  VERIFIED with "background only" use. No unqualified PASS: every sampled hit
  is a scoped definition, a negation, or the §8.5 table; the P9.31/P10.31
  "verdict PASS" is a gate verdict conditioned on every checklist item except
  the handover box evidenced, with a partial gate recorded as NOT MET.
- **Prior-round fix verification (spot-check of every iteration-01–08 finding
  class against the file it patches):** M-01 it-07 (P4.33 + Phase 4 CHECKLIST
  item + P4.32 handover wiring `P4.01–P4.31, P4.33` + Phase 5 header consuming
  P4.33 + MASTER §2 Phase 4 exit) intact; P4.33's verification method still
  requires the every-edge check (`ledger_phase_4.md:725`); M-02 it-07 four
  wrong-phase corrections intact (P6.07 "Phase 4 impact outputs" → P3.04,
  P3.14, P3.18, P3.20; P6.08 "Phase 4 selection outputs" → P3.21, P3.22; P8.18
  → P3.21, P3.22 + P6.08, P6.31; P9.16 "Phase 1/3 importer" → P2.02, P2.23;
  P10.01 "Phase 8" → P6.31 — verified P6.07 and P9.16 in full this round, the
  rest by grep); M-01 it-08 in all five parts intact (P9.01's P2.19/P2.20
  pointer; P9.02 both lines; the six Dependencies + nine Inputs
  re-pointings; P5.12/P5.13 on P7.12–P7.18 — "P5.12, P5.13, P5.23" occurs
  **18** times in `ledger_phase_7.md`, as claimed); L-01/L-02 it-08 intact
  (MASTER §3 / README rule 4 parenthetical names Phase 4 / P4.33); it-02
  P10.23↔P10.28 draft/final split intact (P10.28 draft pre-review, P10.33
  final post-review; P8.28 draft, P8.33 final); it-03 P10.31 Dependencies
  carry P10.33 with its sequencing note; it-04 P9.31/P10.31 handover-box
  wording intact; it-05 P9.32/P10.32 verification methods still require the
  handover's own CHECKLIST box evidenced as step 6; it-06 no stale "v5"
  ledger-version labels remain in MASTER/README (the `v5` hits are the
  legitimate v5 patch line, context v5, and history ranges); it-01 P3.10
  PLACEHOLDER + re-execution rule intact, §7.2 vocabulary in P2.16/P2.17
  intact, Gate 5 ownership (Phase 8 executes, Phase 10 re-verifies and
  verdicts) intact in MASTER §2 and the Phase 8/10 headers. No prior-round
  residual survives except the three new L-01/L-02/L-03 lines below.
- **Gaps checked and NOT found:** go/no-go five items + verdict/stop
  (P10.05–P10.10 titles match main.md §12, verified verbatim against
  `main.md:478–495`); Gate 0 spikes A/B/C (P0.17 plan; P5.17–P5.19 run;
  P5.20 "eight criteria"; P5.21 decision); licence UNDECIDED (OQ-04) with the
  Gate 5 audit circularity recorded (P0.20, P10.17); main.md §11 three
  decisions recorded as reopened/contradictory rather than frozen; every
  system_design top-level section (§§1–20) referenced at least once in a phase
  ledger; OQ-01–OQ-35 each mentioned in the phase ledgers (min 3 mentions
  each; P0.28 verifies the register; OQ-06/OQ-27 owned by P0.23 as
  recorded-open gaps — see observation 5); NIST SP 800-82 Rev. 4 post-30-Nov
  re-check owned by P10.20, and flagged UNVERIFIED after 28 Nov 2026 in
  Phase 6 RESEARCH.md; no `FINALIZATION.md` exists anywhere in `ledger/`.
  Patch scope (mtimes): the v10 patch touched only the files its patch log
  lists — phase-09 ledger (09:57:24), phase-10 ledger (09:57:24), README
  (09:57:30), ITERATION_LOG (09:57:37), patch-log (09:59:18) — plus the
  coordinator's MASTER:13 correction (MASTER mtime 09:59:37). No
  iteration-01–09 file has a mtime after the v10 patch log; no `RESEARCH.md`
  was touched by the v10 patch.
- **Stale-claim sweeps (whole ledger, excl. `_iterations/`):** `357 subtasks`,
  `356 subtasks`, `22 forward`, `23 forward`, `Status: v9`, `it is v9`,
  `Status: v8`, `in v7`, stale `P8.01–P8.32` / `P10.01–P10.32` ranges,
  `P4.01–P4.32` — **0 hits each**. The only `v9` hits in live files are the
  two legitimate v9 patch-history lines (MASTER:12, README:11). The only
  `1,538` / `1,906` hits are the two correction-history paragraphs (MASTER:39,
  README:78) that record the wrong v1–v4 figures as wrong. The only `1,516` /
  `1,876` hits are the v3–v7 history ranges, correct as written. `TODO` /
  `FIXME` / `XXX`: 0 hits.
- **Research carried from iteration-09, not re-opened by me:** NIST SP 800-82
  Rev. 4 Initial Public Draft (comments due 30 Nov 2026 — still open at this
  28 Nov 2026 review date), ISO 10218-2:2025, IEC 62443-4-1 2018 Ed. 1.0,
  rusqlite 0.43.0 (2026-11-15), Beremiz v1.6.2 (2026-11-08), TIA Test Suite
  v21. No `RESEARCH.md` was touched by the v10 patch, so nothing in the
  research base changed between v9 and v10. The Dantas pin is the one
  research item I re-verified live, because the task required it and
  iteration-09's caveat needed correcting — see the ruling above.

---

## LOW

### L-01 (it-10) — P7.01 Dependencies name P7.27 and then say "none within this phase" — P7.27 is in Phase 7

- **File:** `ledger/phase-07-cnc-machine-tending/ledger_phase_7.md:47`
  (Dependencies: "Gate 0 integrator process specification (OQ-30, P7.27); none within this phase.")
- **What is wrong:** the trailing clause contradicts the ID in the same line.
  P7.27 ("Secure the Gate 0 authorised representative PLC project") is a
  Phase 7 subtask — it is, by definition, within this phase. The line as
  written simultaneously asserts a same-phase dependency (P7.27, correctly
  recorded — my graph run counts the P7.01→P7.27 forward edge, one of the 24)
  and denies that any same-phase dependency exists. A worker reading only the
  Dependencies line could conclude P7.01 has no same-phase dependency and miss
  the forward edge the sequencing note exists to flag. This is the only
  occurrence of "none within this phase" in the ledger (grep: 1 hit), and it
  is not one of the 12 None-form Dependencies lines (which start with "None").
- **Why it is Low:** the dependency itself is unambiguous — the P7.27 ID is
  named first in the line, the sequencing note (`:48`) states "this subtask
  cannot close until the Gate 0 representative project (P7.27) exists", and
  the Phase 7 header note (`:17`) states the same; no worker following the ID
  is misdirected, no gate proof is missing, and the graph is correct. It is a
  single misleading clause in one line, not a wrong owner or a missing edge.
- **Fix:** delete the trailing clause, e.g. "Gate 0 integrator process
  specification (OQ-30, P7.27)." — or, if the intent was "no other same-phase
  dependency", write exactly that: "Gate 0 integrator process specification
  (OQ-30, P7.27); no other subtask in this phase." Do not remove the P7.27
  ID. P7.01's Inputs line (`:32`, no ID, process-specification text) stays
  justified by sibling-line coverage, as iteration-09 ruled.

### L-02 (it-10) — Patch-line order: the v10 block sits above the v9 block in MASTER and README while v2–v8 ascend

- **Files:** `ledger/MASTER_LEDGER.md:11–12`, `ledger/README.md:10–11`
- **What is wrong:** the header patch stack reads v2, v3, v4, v5, v6, v7, v8,
  **v10, v9** — the last two entries are out of chronological order. The v10
  patch log documents the insertion ("v10 patch line added above the v9
  line"), so the inversion is deliberate at the point of insertion, but the
  stack as a whole then has no consistent convention: it is ascending for
  v2–v8 and descending for the newest two. A reader scanning top-down
  reconstructs the patch history as v8 → v10 → v9, which is wrong (v9 patched
  iteration-08's findings; v10 patched iteration-09's). The status lines
  themselves are correct (both files say v10, NOT FINALIZED); only the order
  of the two history lines is wrong.
- **Why it is Low:** both files' current-status statements are correct, the
  per-iteration files and `_iterations/ITERATION_LOG.md` carry the true order
  (rows 01–09, patch versions v2–v10 in order), and no count, gate, or
  dependency is affected. Same class as L-01 it-06 (stale version labels),
  which was Low.
- **Fix:** swap the two lines in both files so the stack ascends v2…v8, v9,
  v10 (i.e. the v9 block above the v10 block). Do not reverse the whole stack
  and do not touch the line contents.

### L-03 (it-10) — The five `is_last: true` citations give no JSON path, and a top-level check finds no such field

- **Files:** `ledger/MASTER_LEDGER.md:69` (§4 Dantas pin); `ledger/phase-00-product-freeze/RESEARCH.md:118`;
  `ledger/phase-08-multiple-backends-level-3/RESEARCH.md:60`;
  `ledger/phase-09-advanced-intelligence-mutation/RESEARCH.md:31`;
  `ledger/phase-10-pilot-verification-release-hardening/RESEARCH.md:55`
- **What is wrong:** all five citations state the Zenodo pin as including
  "`is_last: true`" with no JSON path. The field exists in the current API
  response — my live check this round proves it — but only nested, at
  `metadata.relations.version[0].is_last` (index 15, parent conceptrecid
  21642385); the top-level record object carries no `is_last` key. A bare
  field name in a JSON-record citation is naturally read as top-level, and
  that is exactly the check iteration-09 ran — concluding, wrongly, that the
  field "is not present in the current Zenodo API responses". The pin itself
  is CONFIRMED (see the ruling above) and does not depend on this field: the
  record/DOI pin plus `/versions/latest` resolution prove latest-ness without
  it. What is defective is only the citation's precision, and the defect has
  already misled one re-checker in practice.
- **Why it is Low:** the cited value is true; the record, DOI, version, date,
  and 117/186 counts are all correct; P9.16 re-verifies the pin at import
  time by record/DOI, not by `is_last`; no subtask acts on the field. It is
  precision polish on a corroborating citation, not a wrong pin.
- **Fix:** annotate the path in each of the five citations, e.g.
  "`is_last: true` (`metadata.relations.version[0].is_last`, index 15)" —
  or drop the bare field and cite "latest version per
  `/versions/latest`" instead, as iteration-09 suggested. Either form is
  currently observable; do not delete the pin or change any pinned value.

---

## Observations, not findings

1. **P10.04 Inputs — "the prototype inputs" — unchanged, iteration-09's
   borderline-justified ruling stands.** `ledger_phase_10.md:104`: "P10.01;
   P9.29; the prototype inputs (one PLC project revision, its modified
   revision, a known test suite, a supported execution environment — §20)."
   The four inputs are quoted verbatim from system_design §20 (verified
   against `system_design.md:2035–2078` this round: 4 inputs, 6 outputs, 5
   acceptance items), step 1 is precisely "verify the prototype inputs exist
   and are recorded", and P10.04's own boxes check all four inputs, all six
   outputs, and all five acceptance items. The project half has a clean owner
   (P7.27) and the environment half is genuinely external; no complete
   correct re-pointing exists without an interpretive judgement, so no new
   evidence justifies overturning iteration-09's ruling. Not flagged.
2. **P10.14 Inputs — "one complete RC run bundle" — unchanged, iteration-09's
   justified ruling stands.** `ledger_phase_10.md:335`. The bundle is produced
   by the human build following P10.25's procedure; no ledger subtask produces
   the bundle itself (the ledger is docs-only and runs no code). Not flagged
   — name P10.25 as the procedure opportunistically if the line is ever
   reworked.
3. **P2.19 in the P9.01/P9.02 pointer — imprecise label, not a wrong owner.**
   The lines read "P2.19, P2.20 (supported-subset record — the per-vendor
   coverage tables…)". Strictly, the per-vendor coverage tables are P2.20's
   deliverable alone; P2.19 consumes the subset definition (Inputs P2.02–
   P2.04) and produces unsupported-construct reporting. The pair is what
   iteration-08 prescribed, both IDs are in the right phase, and no worker is
   misdirected. Unchanged since iteration-09 observation 4. Not flagged.
4. **P4.33's Inputs name P3.10 for both the original and the re-executed
   record.** Steps 1–2 disambiguate ("the re-executed P3.10 record", "after
   P4.01/P4.11 froze"), so a worker can follow it, but the ID alone does not
   distinguish the two artefacts. Pre-existing (it-08 observation 9).
   Not flagged.
5. **MASTER §4's OQ-06 sentence overstates who produces the operational
   definition.** MASTER §4 says no subtask may claim "supported" "without the
   operational definition Phase 0 is required to produce". In fact no subtask
   produces that definition: P0.23 records OQ-06 as OPEN
   ("'qualified'/'supported' is never operationalised in the design… Record
   as OPEN", verified in full this round) and P0.28 verifies OQ-06's owner as
   P0.23. The operative rule as enforced — no "supported" claim until the
   definition exists — is clear and honest, and the definition itself cannot
   be produced from foundations that do not give it. The sentence is loose
   summary wording, not a ledger defect. Unchanged since iteration-09
   observation 8. Not flagged.
6. **The v10 patch log's MASTER:13 note is now stale — but the ledger is
   right and the patch log is a closed file.** The patch log (written
   09:59:18) says MASTER:13 stated the transposed split and was "left
   untouched because this patch's brief covers MASTER status only". The
   coordinator corrected MASTER:13 afterwards (MASTER mtime 09:59:37, 19
   seconds later; current text reads the correct split, confirmed by my
   direct heading count). The patch log's claim is therefore no longer true
   of the file — but patch logs are closed audit records and must not be
   edited to match later coordinator action; the live ledger state is
   correct, which is what matters. Recorded here so the next round does not
   treat the patch-log paragraph as a live discrepancy. Not a finding.
7. **Prior-round trace totals are double-counted in the closed review files.**
   Iterations 02–09 report 1,496 `system_design §` refs and 658 `main.md §`
   refs over the 55 phase files; my grep-verifiable totals are 750 literal
   `system_design §` occurrences (748 by section-number regex) and 331
   literal `main.md §` occurrences (324 by regex). Their resolvability
   conclusions (0 unresolvable `system_design §` refs; only `§1` main.md refs
   unresolvable, all negative examples) hold under my recount — my §1 count
   is 6 in the phase files, not their 12, but all 6 are the same negative
   examples. The double-count is a review-script error in closed files, not
   a ledger defect. Recorded so the next round does not treat the
   1,496-vs-750 difference as a new discrepancy. Not a finding.
8. **P4.32's sequencing note calls P4.32→P4.33 "the 23rd in the ledger".**
   `ledger_phase_4.md:703`, tagged "(v8, M-01 it-07)". At v8 it was the 23rd
   forward edge added; v9 added the 24th (P7.07→P7.27), and README rule 3
   carries the current count (24) with the history. Read as addition order
   the ordinal is still true; read as a current ordinal it is stale by one.
   The v8 tag makes the historical reading available. Not flagged — reword to
   "a forward same-phase edge (the 23rd added; 24 in v10)" only if the note
   is ever reworked.
9. **P7.23 (test doubles) is consumed by no scenario's Dependencies —
   pre-existing, not a v10 regression.** Unchanged since it-08 observation 2
   / it-09 observation 5. P7.19 step 2 executes "the scenario suite
   (P7.10–P7.19) through the backend with the §10.4 test doubles (P7.23)",
   but no P7.10–P7.19 Dependencies line names P7.23, and P7.23 is numbered
   after the scenarios, so adding it would create ten forward edges. Whether
   the scenarios should depend on P7.23 (the built doubles) in addition to
   P5.12/P5.13 (the double specs, now correctly named) is a sequencing-design
   question. Not flagged.
10. **P9.11's "P9.14/P9.15" slash notation.** Dependencies read "P9.10, P8.18,
    P9.14/P9.15; …". My parser treats the slash as both IDs (two forward
    edges, P9.11→P9.14 and P9.11→P9.15), as every prior round did, and the
    sequencing note ("complete P9.14/P9.15 before this subtask") reads the
    same way. The notation is ambiguous as written (both? either?), but it is
    pre-existing, consistently interpreted, and the sequencing note covers
    both. Not flagged.
11. **P9.21's "(pinned environment record)" label covers P5.11 as well as
    P5.29.** P5.29 ("Pin backend versions and the re-verification rule") is the
    pinned environment; P5.11 ("Specify runtime-identity and semantic-profile
    recording") is the per-run identity record. Both are genuinely consumed by
    the repeatability protocol (per-run versions + seeds), so the Dependencies
    are right; only the joint parenthetical label is imprecise. Pre-existing
    (it-08 observation 7). Not flagged.
12. **P8.26's "Phase 1–7 dependencies" → P1.20/P1.27 covers only the
    dependency/licence half.** P8.26 step 1 also runs static analysis over the
    Phase 1–7 implementation artefacts "as they exist at Gate 5", which have
    no owning subtask (they are future implementation, not ledger
    deliverables, and the ledger is docs-only). The mapping is the best
    available for what can be named; the residual is structural, not a patch
    error. Not flagged.

---

## What a re-review must confirm

1. L-01 (it-10) resolved: P7.01's Dependencies line no longer says "none
   within this phase" alongside the P7.27 ID — clause deleted or reworded to
   "no other subtask in this phase"; P7.27 ID and sequencing note intact;
   forward-edge count still 24.
2. L-02 (it-10) resolved: MASTER and README header patch stacks read
   v2…v8, v9, v10 in ascending order (v9 block above the v10 block); line
   contents unchanged.
3. L-03 (it-10) resolved: all five `is_last: true` citations carry the JSON
   path `metadata.relations.version[0].is_last` (or cite "latest version per
   `/versions/latest`" instead); no pinned value changed (record 24573176,
   DOI 10.5281/zenodo.24573176, v1.5.2, 2026-11-27, 117/186).
4. L-01/L-02/L-03 (it-09) stay fixed: P9.30 Inputs name P9.15 / P9.13 /
   P9.20–P9.23; P10.17 Inputs name P0.20 with the UNDECIDED ruling;
   ITERATION_LOG carries rows 01–09, status v10, count-history v9 + v10.
5. No new subtask IDs renumbered; subtask count still 358; checkbox counts
   still 1,520 / 361 / 1,881 unless a fix deliberately changes them (in which
   case MASTER:13, MASTER:39, and README:70–85 must all be restated
   together); dependency graph re-run over Dependencies **and** Inputs with
   zero real cycles; forward Dependencies edge count restated if it changes
   from 24; no `FINALIZATION.md` written before a fresh review returns zero
   findings.
