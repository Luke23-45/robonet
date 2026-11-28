# Workcell CI Ledger v2 — Independent Review, Iteration 02: Log

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Verdict:** NOT READY (see `findings.md`: 0 Critical,
1 High, 0 Medium, 4 Low — 5 findings).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Files reviewed (read in full or by targeted section)

- `ledger/MASTER_LEDGER.md`, `ledger/README.md`.
- All 11 phase directories, all five files each (55 files):
  `ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md`.
  Phase ledgers were read in full for the patched subtasks and spot-read
  elsewhere; every check below ran over all 55 files unless stated.
- Prior round, read in full: `_iterations/iteration-01/findings.md`,
  `_iterations/iteration-01/iteration-log.md`, `_iterations/iteration-01/patch-log.md`.
- Sources, read in full or by targeted section:
  - `docs/foundations/main.md` (518 lines, verified by `wc -l`)
  - `docs/foundations/system_design.md` (2,110 lines, verified by `wc -l`;
    §7.2 read verbatim, lines 593+)
  - `docs/context/` v5: README + files 01–15 (2,689 lines total including
    README, verified by `wc -l`) and `_review/FINALIZATION.md` (read for the
    v5 honest limit: no fresh independent review; iteration-05 cancelled).

## Checks run

### 1. Subtask counts, IDs, checkboxes (grep / python)

| Check | Command / method | Result |
|---|---|---|
| `## P<N>.<nn>` headings per phase | `grep -c '^## P'` per file (python recount) | 33/32/33/32/32/32/32/33/**33**/32/32 = **356**, exactly as claimed |
| ID sequences | extracted IDs per phase | complete 01..33/32 per phase, **no duplicates, no gaps** |
| Acceptance boxes in phase ledgers | python `count('- [ ]')` per file | 132/135/134/121/129/130/139/150/**138**/162/163 = **1,533**, exactly as claimed |
| Checked boxes | python `count('- [x]')` over phase ledgers + checklists | **0** (the one `- [x]` in the tree is `README.md:63`, documentation of the convention) |
| CHECKLIST boxes | python `count('- [ ]')` per file | 33/32/33/**33**/34/34/34/34/**34**/33/33 = **367**; grand total **1,900** |
| CHECKLIST-to-subtask mapping | script: every subtask ID named in its phase CHECKLIST | **all 356 named**; extra boxes P3:1, P4:2, P5:2, P6:2, P7:1, P8:1, P9:1, P10:1 are exit-gate-review items |
| Template fields per subtask | python split on `## P…`, searched each block for Objective / Trace-or-Foundation-trace / Inputs / Steps / Deliverable / Acceptance criteria / Owner / Dependencies / Verification / Risks | all present in **356/356** (Phases 6–8 use the label "Foundation trace" — a label variant, not a missing field) |
| Sequencing notes | `count('Sequencing (v2, M-03)')` per phase ledger | 3/7/2/3/9/4/2 = **30**, as the patch log claims; header bullet present in each affected phase (3, 4, 6, 7, 8, 9, 10) |

Note on method: a bare `grep -c '^- \[ \]'` returns 0 for the phase ledgers
because acceptance boxes are indented (`  - [ ]`); counts above use
substring counting / `grep -c '\- \[ \]'` without the `^` anchor. The
iteration-01 log's per-file numbers (132/135/…) reproduce exactly with the
unanchored pattern.

### 2. Dependency graph — Dependencies lines AND Inputs lines (python)

Parser: every `**Dependencies:**` line, ranges (`P8.01–P8.26`) expanded;
a line starting `None` treated as empty (this matters: P3.17's
"None (may run in parallel with P3.01–P3.16)" is not a dependency on
P3.01–P3.16 — a naive range expansion falsely reports a P3.06↔P3.17 cycle;
with the `None` rule the cycle disappears).

| Check | Result |
|---|---|
| Dangling refs (Dependencies) | **0** (all 356 nodes resolve) |
| Cycles (Dependencies) | **none** — the patch log's "CYCLES: none" is TRUE for this graph |
| Cross-phase forward edges (Dependencies) | **0** (P3.10→P4.01/P4.11 gone) |
| Forward same-phase edges (Dependencies) | **18**: P3.06→P3.17; P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27; P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33; P9.11→P9.14, P9.11→P9.15, P9.12→P9.13 — **every one with a sequencing note** |
| Five extra pairs (patcher's claim) | all one-directional now: P8.13→P8.14 (P8.13 deps P7.30 only), P8.21→P8.23 (P8.23 deps None), P9.12→P9.13 (P9.13 deps P8.23 only), P4.05→P4.18 (P4.18 deps P4.01 only), P10.23→P10.09 (P10.09 deps P10.05 only) |
| P8.27↔P8.28 split | P8.28 draft deps P8.01–P8.26 (4 boxes); P8.33 final deps P8.27, P8.28 (5 boxes); P8.32 deps P8.01–P8.31 + P8.33 |
| Inputs-line refs | **0 dangling**; forward/cross-phase Inputs refs checked one by one — all in Dependencies, labelled cross-references, or covered by the H-03 placeholder rule — **except P10.23→P10.28** (finding H-01, it-02) |
| Inputs-level cycle | **P10.23 ↔ P10.28**: P10.23 Inputs cite "the RC evidence package (P10.28 draft)" (`ledger_phase_10.md:542`); P10.28 Dependencies are P10.01–P10.27 (line 672), i.e. include P10.23; "P10.28 draft" occurs exactly once in the whole ledger. No sequencing note on either subtask |

### 3. Trace resolution (automated + manual)

- Extracted every `system_design §…` (747 refs) and `main.md §…` (331 refs)
  in all 55 ledger files and checked the section number against the real
  heading sets (system_design §§1–20 with subsections; main.md §§2–12 —
  main.md has no §1). Result: **all section numbers resolve**. The only
  `main.md §1` mentions (6) are correct negative examples stating that no
  §1 exists (P0.29, P2.30, Phase 0 PLAN/CONTEXT/CHECKLIST).
- Semantic spot-checks: §7.2 read verbatim — nine node types (Project, POU,
  Function block instance, Variable, PLC task, Physical I/O, Robot signal,
  Interface contract, Test) and eight relations (Calls, Reads, Writes,
  Schedules, Maps to I/O, Implements contract, Exercises, Asserts) match
  P2.16/P2.17, P1.08 and P3.01 exactly. §15.4 five aims (P10.03) and three
  questions verified against the trace. §9.1/§9.3 four-signal inconsistency
  handling (P3.10 placeholder, P4.01/P4.11 triggers) verified in place.
- ADR-001–012 mentions in phase ledgers: 15/15/2/6/4/1/10/16/2/7/4/7 — all
  12 present. OQ-01–OQ-35: all 35 present, none missing.

### 4. Iteration-01 fix verification (method per item in findings.md)

Each of the 18 findings was re-checked against the file it patches, not
against the patch log: P2.16/P2.17 read in full against §7.2; P3.10/P4.01/
P4.11/P3.32/MASTER §2 read for H-03; P8.32/P10.02/MASTER §1/§2 read for
H-04; P8.18/P8.19/P8.21/P8.23 and P9.11–P9.15/P9.28/P9.29 read both ways
for H-05; rusqlite, Dantas, Beremiz, TIA claims re-checked by grep and by
live primary-source checks (§5). Result: **16 FIXED, 2 PARTIALLY FIXED
(M-03, L-02), 0 NOT FIXED** — see the table in `findings.md`. Two patch-log
evidence claims did not survive re-check: the L-02 grep was scoped to
`phase-0*/RESEARCH.md` and `phase-02*/RESEARCH.md` only (missed the Phase 1
RESEARCH and Phase 2 CONTEXT leftovers), and the "CYCLES: none" claim
covered `Dependencies:` lines only (missed the P10.23↔P10.28 Inputs cycle).

### 5. Hard rules (grep across all ledger files, excl. `_iterations/`)

- `CellGuard`: 27 hits, all prohibition/negation/stale-quote contexts
  (headers, P0.04/P0.05, CONTEXT files, P0.29 conflict list). **Pass.**
- `vendor-neutral` / `vendor neutral`: only prohibitions ("No universal
  vendor-neutrality claim"), the §1 scoped rule, and the P9/P10 PLAN
  non-goals. **Pass.**
- Safety/certification (`ISO 10218` / `IEC 61508` / `IEC 62061` / `ISO 13849` /
  `certif`): only negations, boundary statements, the P10.19/P10.21
  alignment/boundary subtasks, and the P10 RESEARCH R-P10-03/R-P10-07
  verification records (ISO 10218-2:2025 VERIFIED; IEC 61508/62061/ISO 13849
  editions explicitly NOT verified, no edition given). **Pass.**
- Unqualified `PASS`: every hit sampled is a scoped definition, a negation
  ("never become an unqualified PASS"), or the §8.5 table. The P9.31/P10.31
  "verdict PASS" is a gate verdict conditioned on all checklist items
  evidenced, with a partial gate recorded as NOT MET — not a test-run PASS.
  **Pass.**
- `70% faster`: only as a prohibited example. **Pass.**
- `UNVERIFIED` occurrences: 66 in RESEARCH.md files, 56 lines in phase
  ledgers — all sampled uses label open items as open, not as fact.
- `regression workflows` (SIMIT): remaining hits are prohibitions/negations/
  OQ-11 flags; the Phase 8 RESEARCH §5 row now carries the NOT-restored note.
  **Pass.**
- "no Phase 9": 1 hit (case-insensitive), the legitimate P9.32 acceptance
  box. **Pass.**
- Invented §7.2 vocabulary (`ProgramUnit`/`INSTANTIATES`/`USES_TYPE`/
  `SCHEDULED_IN`/`BOUND_TO`/`DEPENDS_ON`): **0 hits**. **Pass.**
- rusqlite no-date claims: **0 hits**. `v1.5.2.*UNVERIFIED`: **0 hits**.
  `v20/tia-portal-test-suite`: **0 hits**; v21 links: 5 occurrences.

### 6. Research spot-checks against primary sources (live, this review)

| Claim | Source checked | Method / status | Result |
|---|---|---|---|
| Dantas Zenodo v1.5.2, 27 Nov 2026, record 24573176, DOI 10.5281/zenodo.24573176 | Zenodo API | `GET https://zenodo.org/api/records/24573176` — HTTP 200; `version: 1.5.2`, `publication_date: 2026-11-27`, DOI 10.5281/zenodo.24573176, title matches; concept query (`conceptrecid:21642385`) returns 24573176 as the most recent; `links.latest` points at 24573176; DOI resolves (200) | **CONFIRMED**. Note: today's API response carries no top-level `is_last` field (iteration-01 reported `is_last: true`); the latest-link + concept query corroborate that v1.5.2 is the latest as of today |
| rusqlite 0.43.0 released 2026-11-15; pin stays 0.42.0 | crates.io API | `GET https://crates.io/api/v1/crates/rusqlite` (with UA header) — `max_version: 0.43.0`; versions: 0.43.0 **2026-11-15**, 0.42.0 2026-11-11, 0.41.1 2026-10-28 | **CONFIRMED** (no newer version than 0.43.0 as of today) |
| Beremiz v1.6.2 (08 Nov 2026) | GitHub API | `Beremiz/Beremiz` releases: v1.6.2 published **2026-11-08**, v1.6.1 2026-10-31, v1.6.0 2026-09-13 | **CONFIRMED** |
| TIA Test Suite V21 system-test pattern | Siemens docs | `browser.open https://docs.tia.siemens.cloud/r/en-us/v21/tia-portal-test-suite/system-test/introduction-to-system-test` (crawled 28 Nov 2026 08:20 UTC) — Arrange–Wait–Assert via OPC UA | **CONFIRMED** |
| TIA Test Suite V21 application-test pattern | Siemens docs | `browser.open https://docs.tia.siemens.cloud/r/en-us/v21/tia-portal-test-suite/application-test/introduction` (crawled 28 Nov 2026 08:20 UTC) — Arrange–Act–Assert (AAA) with PLCSIM Advanced | **CONFIRMED** |

Not re-verified by me in this round (carried from iteration-01 / context v5,
labelled as such in the ledger): Rust 1.100.1, SQLite 3.54.1, CODESYS Test
Manager 5.2.0.0, PLCSIM Advanced V8.0, NIST SP 800-82 Rev. 4 draft status,
arXiv:2609.18994 counts, ISSRE 2023 and other paper DOIs (resolution only),
IEC/ISO standard texts (paywalled), MatIEC / iec-checker / PLCverif /
TcUnit latest versions (correctly labelled UNVERIFIED in the ledger).

## What was verified vs not verified

**Verified by me (primary source or foundation text):** all counts and ID
sequences; all trace section numbers (747 + 331 refs); the §7.2 vocabulary
verbatim; the H-03/H-04/H-05 rewrites in full; the dependency graph over
`Dependencies:` lines (0 cycles / 0 dangling / 0 cross-phase forward /
18 forward, all sequenced) **and** over `Inputs:` lines (0 dangling; one
cycle, P10.23↔P10.28); the five extra dependency breaks (all one-directional
now); CHECKLIST-to-subtask mapping for all 11 phases; hard-rule compliance
(sampled greps, all hits in the categories above); the version/date claims
in the table above marked CONFIRMED; the iteration-01 files unedited
(mtimes: findings.md / iteration-log.md 28 Nov 2026 08:15, pre-dating the
patch-log at 08:26; no v2/patch markers in them).

**Not verified by me (carried, labelled as such in the ledger):** the items
in the last row of §6 above; full texts of the cited papers (DOIs checked
for resolution where possible in iteration-01; paper texts not read);
IEC/ISO standard texts; the CODESYS Test Manager `--noUI` help page content
beyond iteration-01's corroboration.

## Gaps checked (no finding)

Go/no-go five items (P10.05–P10.09 + verdict P10.10 with stop condition
first); Gate 0 spikes A/B/C (P0.17 plan; P5.17–P5.19 run; P5.20 criteria —
eight, verified; P5.21 decision); §15.4 five aims + three questions
(P10.03); §8.5 result semantics (P3.23/P3.24, P5.31, P6.16/P6.17 — sampled,
consistent); ADR and OQ coverage (see §3); licence UNDECIDED with the Gate 5
audit circularity recorded (P0.20, P8.26); handover subtasks in all phases
(P8.32 now hands to Phase 9); MASTER §2 Phase 8/9/10 exits consistent with
the H-04 ownership ruling; P8.19 step 5 / P8.20 step 5 / P8.24 step 5 /
P8.26 step 4 / P8.31 risk line all reference the P8.28 draft / P8.33 final
split correctly.
