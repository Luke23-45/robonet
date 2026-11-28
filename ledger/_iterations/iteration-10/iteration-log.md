# Workcell CI Ledger v10 — Independent Review, Iteration 10: Iteration Log

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Ledger under review:** v10 (patch log
`_iterations/iteration-09/patch-log.md`, 28 Nov 2026 09:59). **No ledger file
was edited.** No `FINALIZATION.md` was written.

## 1. Files reviewed (read in full)

- `ledger/MASTER_LEDGER.md`, `ledger/README.md`,
  `ledger/_iterations/ITERATION_LOG.md`
- All 11 phase directories: `ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`,
  `RESEARCH.md`, `CHECKLIST.md` each (55 files). All 11 `ledger_phase_<N>.md`
  files read in full via scripts plus targeted block reads; PLAN/CONTEXT/
  RESEARCH/CHECKLIST read via targeted greps and the sweeps below.
- Sources: `docs/foundations/main.md` (518 lines, verified with `wc -l`),
  `docs/foundations/system_design.md` (2,110 lines), `docs/context/` v5
  (README + files 01–15, 2,689 lines) — section headings and the specific
  passages cited in the findings (§5.6, §7.2, §8.2, §9.1, §9.3, §9.4, §11.1,
  §14.4, §15.4, §16, §17, §20, main.md §2/§6/§12).
- Prior rounds: `_iterations/iteration-01/` through `iteration-09/`
  (`findings.md` + `patch-log.md` each); iteration-09 `findings.md` and
  `patch-log.md` read in full, iterations 01–08 spot-checked per finding
  class against the file each patches.

## 2. Checks run (all scripts written fresh for this review; none reused from a prior round or from the patcher)

Scripts live in `/tmp` (ephemeral; reproduced here so the checks are
re-runnable from the description): `/tmp/verify10_counts.py` (subtask/box
counts, sequences, duplicate titles), `/tmp/verify10_template.py` (subtask
template fields, per-subtask box counts, CHECKLIST mapping),
`/tmp/verify10_graph.py` (dependency graph, Tarjan SCC, forward edges,
None-form lines), `/tmp/verify10_trace.py` + inline Python (trace
resolvability), `/tmp/verify10_freetext.py` (Dependencies/Inputs free-text
sweep over all 716 lines).

- **Subtask counts** (`/tmp/verify10_counts.py`, `## P<N>.<nn>` headings):
  358 total — 33/32/33/32/33/32/32/33/33/32/33 (Phase 3: 32, last P3.32;
  Phase 4: 33, last P4.33); every phase sequence complete 1..N, 0 duplicates,
  0 gaps; 358 titles, 358 unique.
- **Acceptance boxes, line-start counting** (line whose stripped form starts
  with `- [ ]`): 1,520 total — per phase 130/133/132/119/131/128/137/148/136/
  160/166. Checked boxes (line-start `- [x]`): 0 in phase ledgers and
  CHECKLISTs (the single `- [x]` in the tree is `README.md:71`, inline
  documentation of the convention).
- **CHECKLIST boxes, line-start counting:** 361 total — per phase 33/32/33/32/
  34/33/33/33/33/32/33. Grand total 1,881.
- **Subtask template** (`/tmp/verify10_template.py`): 0 missing fields across all
  358 subtasks (objective, trace labelled `Trace:` or `Foundation trace:`,
  inputs, steps, deliverable, acceptance criteria, owner, dependencies,
  verification method, risks); per-subtask box counts min 3, max 6;
  distribution 3:25, 4:222, 5:109, 6:2; 0 zero-box subtasks. CHECKLIST mapping:
  every subtask named in at least one box of its phase CHECKLIST; exactly 3
  boxes naming no subtask (Phases 3/4/5 "Exit-gate review held").
- **Dependency graph** (`/tmp/verify10_graph.py`; ranges expanded, `None`-form =
  empty, slash notation read as both IDs): Dependencies-only 0 cycles, 0
  dangling refs, 0 self-loops, 0 cross-phase forward edges; forward same-phase
  Dependencies edges **24** (list in `findings.md` verified-and-passed; every
  one of the 24 sources verified to carry a sequencing note in its own block);
  union (Dependencies + Inputs) exactly 4 SCCs — {P3.10, P4.01, P4.11},
  {P3.30, P4.16}, {P4.15, P5.26}, {P8.21, P8.22, P8.23}; forward Inputs-only
  refs exactly 5 (P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16,
  P4.15→P5.26); None-form Dependencies lines 12 (P0.01, P3.01, P3.17, P3.29,
  P4.01, P4.08, P5.01, P6.01, P7.28, P8.04, P8.23, P9.10).
- **Free-text sweep** (`/tmp/verify10_freetext.py`): all 716 Dependencies + Inputs
  lines dumped; P-IDs masked to `ID`, parentheticals stripped; 181 lines
  flagged on a broader keyword set than it-09's (adds `§`, `test`, `set`,
  `run` to it-09's set). Every flagged line that could name an artefact
  without an ID was read unmasked and dispositioned in `findings.md`
  observation 1 / verified-and-passed; the only line that does not hold is
  L-01 (P7.01 Dependencies trailing clause). Inputs lines with no P-ID at
  all: 13 (P0.01, P3.01, P3.17, P3.29, P4.08, P4.18, P5.01, P6.01, P7.01,
  P7.28, P8.04, P9.01, P9.10) — all section/context/RESEARCH/paper refs.
  Dependencies lines with no P-ID (excl. None-form): 0.
- **Iteration-09 fix verification:** each patched line read in its full
  subtask block; each claimed producer read in full (P9.13, P9.15, P9.20,
  P9.21, P9.22, P9.23, P0.20, P9.29). Stale-string greps (excl. `_iterations/`):
  `the corpus; the relevance sets; the mutant records`, `the licence record
  (if any)` — 0 hits each. New lines verified at `ledger_phase_9.md:703` and
  `ledger_phase_10.md:404`. ITERATION_LOG rows checked against the
  per-iteration `findings.md` files (counts 01: 0/5/3/10, 02: 0/1/0/4, 03:
  0/0/1/2, 04: 0/0/2/0, 05: 0/0/0/1, 06: 0/0/0/1, 07: 0/0/2/1, 08: 0/0/1/2,
  09: 0/0/0/3 — all match).
- **Traces** (inline Python; headings parsed with the sources' `**N. ...**`
  bold form): extracted all `system_design §` refs (748 by section-number
  regex; `grep -o "system_design §"` gives 750 literal occurrences) and
  `main.md §` refs (324 by regex; `grep -o` gives 331) across all 55 phase
  files; 0 unresolvable `system_design §` refs (67 sections §§1–20 exist);
  the only unresolvable `main.md §` refs are the 6 `§1` mentions, all correct
  negative examples (no §1 exists; main.md sections are §2–§12). Every
  system_design top-level section (§§1–20) cited at least once in the phase
  ledgers; bare `§3` and bare `§8` never cited in phase ledgers (content
  carried by subsections). Context files 01–15 all cited in phase ledgers.
  Lettered `main.md §6B–§6E` refs (14 occurrences) resolve to §6's own
  lettered v0.1 scope parts (A–E). Zero unresolvable refs inside subtask
  Trace lines (both label forms). Semantic spot-checks read verbatim: §5.6
  six operators, §14.4 seven mutations, §9.1 `max_cycles: 10`
  (`system_design.md:1061`), §9.3 five scenario parts (P7.09 reproduces all
  five), §7.2 nine node types + eight relations (counted from the §7.2
  lists), §11.1 thirteen manifest fields (counted from the table: 13 rows),
  §15.4 five aims + three questions, §17 Spike A/B/C
  (`system_design.md:1863–1871`), §20 milestone (4 inputs, 6 outputs, 5
  acceptance items, `system_design.md:2035–2078`). Random trace sample
  (fresh this round): P0.08, P1.26, P5.17, P6.07, P8.22 — all resolve and
  match.
- **Hard rules (greps, excl. `_iterations/`):** CellGuard 27 hits
  case-insensitive (26 case-sensitive; the 27th is `ledger_phase_0.md:97`
  "CELLGUARD" in capitals — a prohibition, not a product-name use), all read;
  all prohibition/negation/stale-quote contexts. `vendor.neutral` 25 hits
  (3 non-negated: P0 verification-method grep line, P8.30 risk quoting the
  false "OPC UA makes us vendor-neutral" claim, P9 PLAN non-goal); "is
  certified / establishes compliance / proves compliance / certification
  achieved" 0 non-negated hits; "70% faster" only prohibitions; "8 hours /
  44 minutes" only the recorded main.md error + the precise "8h 07m 44s →
  44m 11s, f7, FDC-based only" figure; `UNVERIFIED` 155 lines (8 sampled, all
  label open items as open); "not independently verified" 1 hit (Phase 9
  RESEARCH:88, Ugarte et al. 2025, PARTIALLY VERIFIED, background only);
  "verdict PASS" 2 hits (P9.31/P10.31 gate verdicts, conditioned on every
  checklist item except the handover box).
- **Stale-claim sweeps (excl. `_iterations/`):** `357 subtasks`, `356
  subtasks`, `22 forward`, `23 forward`, `Status: v9`, `it is v9`, `Status: v8`,
  `in v7`, `P4.01–P4.32`, `P8.01–P8.32`, `P10.01–P10.32` — 0 hits each.
  `1,538` / `1,906` — 2 hits each, both the correction-history paragraphs
  (MASTER:39, README:78) recording the wrong v1–v4 figures as wrong.
  `1,516` / `1,876` — 2 hits each, the v3–v7 history ranges, correct as
  written. `TODO`/`FIXME`/`XXX` — 0 hits. No `FINALIZATION.md` anywhere in
  `ledger/` (`find -iname "*finalization*"` — no results). MASTER:13 split
  verified by direct heading count: 33/32/33/32/33/32/32/33/33/32/33
  (Phase 3 = 32, Phase 4 = 33); the transposed split survives only in closed
  historical files (it-07 patch-log:17, it-08 findings:84, it-08
  iteration-log:43,69, it-09 iteration-log:37). MASTER header stack order
  checked: v2–v8 ascend, then v10 (MASTER:11, README:10) above v9 (MASTER:12,
  README:11) — see findings L-02.
- **Counts in MASTER/README vs files:** MASTER:13 (358; split), MASTER:39 and
  README:70–85 match the re-count exactly (358; 1,520/361/1,881; per-phase
  tables identical). README rule 3 "24 forward dependencies" matches the graph
  run; MASTER states no forward count (`forward` grep in MASTER: 0 hits).
  MASTER §3 "it is v10 under review" and README "in v10 are unchecked" are
  current.
- **Patch scope (mtimes):** the v10 patch touched only the files its patch log
  lists — phase-09 ledger (09:57:24), phase-10 ledger (09:57:24), README
  (09:57:30), ITERATION_LOG (09:57:37), patch-log (09:59:18) — plus the
  coordinator's MASTER:13 correction (MASTER mtime 09:59:37, 19 seconds after
  the patch log). No iteration-01–09 file has a mtime after the v10 patch
  log. No `RESEARCH.md` touched by the v10 patch. Iteration-09 files
  unedited by the patch (findings/iteration-log mtimes 09:56, before the
  patch window).

## 3. Dantas Zenodo pin — live verification (this round)

Iteration-09 claimed the literal `is_last` field is absent from the current
Zenodo API responses. I re-checked it directly against the Zenodo API with
`curl`, and that claim is wrong — the field is present, nested. Full detail:

- `GET https://zenodo.org/api/records/24573176` → **HTTP 200**, 9,206 bytes.
  Observed fields: `id` 24573176, `doi` 10.5281/zenodo.24573176,
  `conceptrecid` 21642385, `metadata.version` **1.5.2**,
  `metadata.publication_date` **2026-11-27**, `metadata.doi`
  10.5281/zenodo.24573176, title "A Benchmark Suite with Semantics-Qualified
  Expected Verdicts for Formal Verification of IEC 61131-3 Programs",
  description confirming **117 benchmarks over 186 program variants** (25
  textual LD, 88 graphical LD, 58 ST, 7 FBD, 5 SFC, 3 IL). The `is_last`
  field is **present, nested**: `metadata.relations.version[0]` =
  `{"index": 15, "is_last": true, "parent": {"pid_type": "recid",
  "pid_value": "21642385"}}`. It is **not** a top-level key (top-level keys:
  `conceptdoi, conceptrecid, created, doi, doi_url, files, id, links,
  metadata, modified, owners, recid, revision, state, stats, status,
  submitted, swh, title, updated`) — which is what iteration-09 evidently
  checked.
- `GET https://zenodo.org/api/records/24573176/versions/latest` → **HTTP 301**,
  resolves (after redirect, `curl -L` → HTTP 200) to record 24573176 itself:
  `id` 24573176, `version` 1.5.2, `publication_date` 2026-11-27, `doi`
  10.5281/zenodo.24573176.
- `GET https://zenodo.org/api/records/24573176/versions` → **HTTP 200**,
  `hits.total` **15 versions**; most recent first: 24573176 v1.5.2
  (2026-11-27), 24573144 v1.5.0 (2026-11-27), 24496492 v1.5.0 (2026-11-24),
  then v1.4.2/v1.4.1/v1.4.0/v1.3.4 (all 2026-11-24) and older. The nested
  `is_last` is `true` for 24573176 and `false` for all 14 older versions.
- **Ruling: CONFIRMED** — every pinned field (record, DOI, version, date,
  117/186) matches the live record, and the record is the latest version
  (proven by `/versions/latest` + the 15-version list + the nested
  `is_last: true`). The ledger's five bare "`is_last: true`" citations are
  true but path-less — see findings L-03.

## 4. What was NOT re-verified live this round

- NIST SP 800-82 Rev. 4, ISO 10218-2:2025, IEC 62443-4-1, rusqlite 0.43.0,
  Beremiz v1.6.2, TIA Test Suite v21: carried from iteration-09's live
  checks / the ledger's 28 Nov 2026 cut-off (today is 28 Nov 2026; the NIST
  comment period is still open until 30 Nov 2026). No `RESEARCH.md` changed
  between v9 and v10, and the NIST post-30-Nov re-check is owned by Phase 10
  (P10.20) and already flagged UNVERIFIED after 28 Nov 2026 in Phase 6
  RESEARCH.md. Re-verifying them would not change any v10 finding (none of
  the three findings touches a research claim).
- The full 01–08 prior-round re-verification was a spot-check by finding
  class (see `findings.md`), not a re-run of every prior round's scripts.

## 5. Outcome

Verdict: **NOT READY** — 3 findings, all Low (L-01 P7.01 Dependencies
trailing clause, L-02 MASTER/README v10-above-v9 patch-line order, L-03
`is_last` citations without the JSON path). 0 Critical, 0 High, 0 Medium.
Iteration-09 fixes: **3 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED** (L-01 P9.30,
L-02 P10.17, L-03 ITERATION_LOG). Dantas pin: **CONFIRMED** via the Zenodo
API (HTTP 200; see §3), with iteration-09's "absent `is_last`" caveat
corrected — the field is present at
`metadata.relations.version[0].is_last`.
