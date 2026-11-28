# Workcell CI Ledger v9 — Independent Review, Iteration 09: Iteration Log

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Ledger under review:** v9 (patch log
`_iterations/iteration-08/patch-log.md`, 28 Nov 2026 09:49). **No ledger file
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
  passages cited in the findings ( §5.6, §7.2, §8.2, §9.1, §9.3, §9.4, §11.1,
  §14.4, §15.4, §16, §17, §20, main.md §2/§12).
- Prior rounds: `_iterations/iteration-01/` through `iteration-08/`
  (`findings.md` + `patch-log.md` each); iteration-08 `findings.md` and
  `patch-log.md` read in full, iterations 01–07 spot-checked per finding
  class against the file each patches.

## 2. Checks run (all scripts written fresh for this review; none reused from a prior round or from the patcher)

Scripts live in `/tmp` (ephemeral; reproduced here so the checks are
re-runnable from the description): `/tmp/verify-v9-it09.py` (subtask/box
counts, sequences, duplicate titles), `/tmp/graph-it09.py` (dependency graph,
Tarjan SCC, forward edges, None-form lines), `/tmp/sweep-it09.py`
(Dependencies/Inputs free-text sweep over all 716 lines),
`/tmp/template-it09.py` (subtask template fields, per-subtask box counts,
CHECKLIST mapping), `/tmp/trace-it09.py` (trace resolvability).

- **Subtask counts** (`/tmp/verify-v9-it09.py`, `## P<N>.<nn>` headings):
  358 total — 33/32/33/33/32/32/32/33/33/32/33; every phase sequence complete
  1..N, 0 duplicates, 0 gaps; 358 titles, 358 unique.
- **Acceptance boxes, line-start counting** (line whose stripped form starts
  with `- [ ]`): 1,520 total — per phase 130/133/132/119/131/128/137/148/136/
  160/166. Checked boxes (line-start `- [x]`): 0 in phase ledgers and
  CHECKLISTs (the single `- [x]` in the tree is `README.md:69`, inline
  documentation of the convention).
- **CHECKLIST boxes, line-start counting:** 361 total — per phase 33/32/33/32/
  34/33/33/33/33/32/33. Grand total 1,881.
- **Subtask template** (`/tmp/template-it09.py`): 0 missing fields across all
  358 subtasks (objective, trace, inputs, steps, deliverable, acceptance
  criteria, owner, dependencies, verification method, risks); per-subtask box
  counts min 3, max 6; distribution 3:25, 4:222, 5:109, 6:2; 0 zero-box
  subtasks. CHECKLIST mapping: every subtask named in at least one box of its
  phase CHECKLIST; exactly 3 boxes naming no subtask (Phases 3/4/5 "Exit-gate
  review held").
- **Dependency graph** (`/tmp/graph-it09.py`; ranges expanded, `None`-form =
  empty, slash notation read as both IDs): Dependencies-only 0 cycles, 0
  dangling refs, 0 self-loops, 0 cross-phase forward edges; forward same-phase
  Dependencies edges **24** (list in `findings.md` verified-and-passed; every
  one of the 22 sources read individually for its sequencing note); union
  (Dependencies + Inputs) exactly 4 SCCs — {P3.10, P4.01, P4.11}, {P3.30,
  P4.16}, {P4.15, P5.26}, {P8.21, P8.22, P8.23}; forward Inputs-only refs
  exactly 5 (P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16,
  P4.15→P5.26); None-form Dependencies lines 12 (P0.01, P3.01, P3.17, P3.29,
  P4.01, P4.08, P5.01, P6.01, P7.28, P8.04, P8.23, P9.10). Note: my first
  graph run had a script bug (double-`P` prefix on subtask IDs, `PP0.02`);
  it was caught by the impossible dangling-ref output, fixed, and re-run —
  the figures above are from the corrected run.
- **Free-text sweep** (`/tmp/sweep-it09.py`): all 716 Dependencies + Inputs
  lines dumped; P-IDs masked to `ID`, parentheticals stripped; 113 lines
  flagged on artefact keywords (Phase/Gate/record/subset/spec/project/RC/
  documentation/codebase/corpus/program/scenario/profile/environment/
  RESEARCH/context/manifest/bundle/crate/paper/test/§/Dantas/ISSRE/Zenodo/
  TIA/CODESYS/fingerprint/revision/licence/interview/run/report/result/
  taxonomy/method/finding/coverage/capability/artefact/output/input/pack/
  set/suite/harness/evidence/audit). Every flagged line was read unmasked and
  dispositioned in `findings.md` observation 1; the only lines that do not
  hold as justified are L-01 (P9.30) and L-02 (P10.17).
- **Iteration-08 fix verification:** each patched line read in its full
  subtask block; each claimed producer read in full (P2.19, P2.20, P3.20,
  P2.08, P5.12, P5.13, P5.23, P7.01, P7.27, P8.33, P0.20). Stale-string greps
  (excl. `_iterations/`): `P3.20, P5.02 (supported-subset`, `Gate 0 / Phase 3
  record`, `Gate 0 supported-subset record`, `Phases 5–6 outputs`,
  `RC documentation set; P10.21`, `RC deployment/configuration; P10.16`,
  `Gate 0 process spec/profile`, `spot-check three edges`, `Status: v8`,
  `it is v8` — 0 hits each. `Phases 8 and 10` — only the two fixed sentences.
  Patch-log line-number note: the v9 patch log cites the P7.12–P7.18
  Dependencies lines as 294/315/336/357/377/398/420; the current lines are
  295/316/337/358/378/399/421 (the P7.07 sequencing-note insertion in the same
  patch shifted lines below it by one). Ledger state verified correct; the
  patch-log citation is off by one, not the ledger.
- **Traces** (`/tmp/trace-it09.py`): extracted all `system_design §` refs
  (1,496) and `main.md §` refs (658) across all 55 phase files; 0 unresolvable
  `system_design §` refs; the only unresolvable `main.md §` refs are the 12
  `§1` mentions, all correct negative examples (no §1 exists; main.md
  sections are §2–§12). Every system_design section (§§1–20) cited at least
  once; bare `§3` and bare `§8` never cited in phase ledgers (content carried
  by subsections). Context files 01–15 all cited in phase ledgers. Semantic
  spot-checks read verbatim: §5.6 six operators, §14.4 seven mutations, §9.1
  `max_cycles: 10`, §9.3 five scenario parts, §7.2 nine node types + eight
  relations (counted from the §7.2 lists), §11.1 thirteen manifest fields
  (counted from the table: 13 rows), §15.4 five aims, §20 milestone (4 inputs,
  6 outputs, 5 acceptance items). Random trace sample (seed 20261128): P7.09,
  P1.26, P1.16, P0.08, P10.03, P6.07 — all resolve and match.
- **Hard rules (greps, excl. `_iterations/`):** CellGuard 27 hits (all read;
  all prohibition/negation/stale-quote contexts); `vendor.neutral` 25 hits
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
  subtasks`, `22 forward`, `23 forward`, `21 forward`, `20 forward`,
  `Status: v8`, `it is v8`, `in v7`, `P4.01–P4.32`, `P8.01–P8.32`,
  `P10.01–P10.32` — 0 hits each. `1,538` / `1,906` — 2 hits each, both the
  correction-history paragraphs (MASTER:37, README:75) recording the wrong
  v1–v4 figures as wrong. `TODO`/`FIXME`/`XXX` — 0 hits. No `FINALIZATION.md`
  anywhere in `ledger/` (`find -iname "*finalization*"` — no results).
- **Counts in MASTER/README vs files:** MASTER:37 and README:70–83 match the
  re-count exactly (358; 1,520/361/1,881; per-phase tables identical).
  README rule 3 "24 forward dependencies" matches the graph run; MASTER
  states no forward count (`forward` grep in MASTER: 0 hits).
- **Patch scope (mtimes):** the v9 patch touched only the files its patch log
  lists — phase-03 ledger (09:47:45), phase-04 (09:44:39), phase-07
  (09:45:29), phase-09 (09:44:30), phase-10 (09:44:30), MASTER (09:44:39),
  README (09:45:29). Phases 0/1/2/5/6/8 ledgers untouched (08:23). No
  `RESEARCH.md` touched by the v9 patch. Iteration-08 files unedited by the
  patch (findings 09:40:48, iteration-log 09:42:15, patch-log 09:49:08).
  `ITERATION_LOG.md` mtime 09:28:21 — predates the v9 patch; not updated by
  it (see L-03).

## 3. Dantas Zenodo pin — live verification (this round)

Iteration-08 could not re-verify the pin (record-number search returned no
record). I checked it directly against the Zenodo API with `curl`:

- `GET https://zenodo.org/api/records/24573176` → **HTTP 200**, 9,206 bytes.
  Observed fields: `id` 24573176, `doi` 10.5281/zenodo.24573176,
  `conceptrecid` 21642385, `metadata.version` **1.5.2**,
  `metadata.publication_date` **2026-11-27**, `metadata.doi`
  10.5281/zenodo.24573176, title "A Benchmark Suite with Semantics-Qualified
  Expected Verdicts for Formal Verification of IEC 61131-3 Programs",
  description confirming **117 benchmarks over 186 program variants**.
  The literal `is_last` field is **absent** from this response (no `is_last`
  key in the top-level object).
- `GET https://zenodo.org/api/records/24573176/versions/latest` → **HTTP 200**,
  resolves (after redirect) to record 24573176 itself: `id` 24573176,
  `version` 1.5.2, `publication_date` 2026-11-27, `doi`
  10.5281/zenodo.24573176.
- `GET https://zenodo.org/api/records/24573176/versions` → **HTTP 200**,
  `hits.total` **15 versions**; most recent first: 24573176 v1.5.2
  (2026-11-27), 24573144 v1.5.0 (2026-11-27), 24496492 v1.5.0 (2026-11-24),
  24494616 v1.4.2, 24494056 v1.4.1, 24493854 v1.4.0, 24493184 v1.3.4 (all
  2026-11-24), 23873079 v1.3.3 (2026-11-02), 23848846 v1.3.2 (2026-11-01),
  23783784 v1.3.1, 23762691 v1.3.0 (2026-10-29), 23447432 v1.2.0
  (2026-10-18), 22257881 / 22252807 v1.0.1 (2026-09-02), 21642386 v1.0.1
  (2026-07-28). No `is_last` key in any hit.
- **Ruling: CONFIRMED** — every pinned field (record, DOI, version, date,
  117/186) matches the live record, and the record is the latest version
  (proven by `/versions/latest` + the 15-version list, not by the absent
  `is_last` field). This closes iteration-08 observation 4. The duplicate
  v1.5.0 records (24573144 vs 24496492) corroborate the duplicate-version
  hazard the pin-by-record/DOI rule defends against.

## 4. What was NOT re-verified live this round

- NIST SP 800-82 Rev. 4, ISO 10218-2:2025, IEC 62443-4-1, rusqlite 0.43.0,
  Beremiz v1.6.2, TIA Test Suite v21: carried from iteration-08's live checks.
  No `RESEARCH.md` changed between v8 and v9, and the NIST post-30-Nov
  re-check is owned by Phase 10 and already flagged UNVERIFIED after 28 Nov
  2026 in Phase 6 RESEARCH.md. Re-verifying them would not change any v9
  finding (none of the three findings touches a research claim).
- The full 01–07 prior-round re-verification was a spot-check by finding
  class (see `findings.md`), not a re-run of every prior round's scripts.

## 5. Outcome

Verdict: **NOT READY** — 3 findings, all Low (L-01 P9.30 Inputs, L-02 P10.17
Inputs, L-03 stale `ITERATION_LOG.md`). 0 Critical, 0 High, 0 Medium.
Iteration-08 fixes: **3 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED** (M-01 in all
five parts, L-01, L-02). Dantas pin: **CONFIRMED** via the Zenodo API (HTTP
200; see §3).
