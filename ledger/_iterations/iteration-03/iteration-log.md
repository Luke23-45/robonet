# Workcell CI Ledger v3 — Independent Review, Iteration 03: Log

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Verdict:** NOT READY (see `findings.md`: 0 Critical,
0 High, 1 Medium, 2 Low — 3 findings).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Files reviewed (read in full or by targeted section)

- `ledger/MASTER_LEDGER.md`, `ledger/README.md`.
- All 11 phase directories, all five files each (55 files):
  `ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md`.
  Phase 10 ledger read in full (P10.01–P10.33, all 795 lines); the patched
  subtasks (P10.13, P10.23, P10.26, P10.28, P10.29, P10.31, P10.32, P10.33)
  and every subtask on the five union-graph cycles (P3.10, P3.18, P3.30,
  P4.01, P4.15, P4.16, P5.26, P8.21, P8.22, P8.23) read in full; every check
  below ran over all 55 files unless stated.
- Prior rounds, read in full: `_iterations/iteration-01/findings.md`,
  `_iterations/iteration-02/findings.md`, `_iterations/iteration-02/patch-log.md`.
  The patcher's script `_iterations/iteration-02/verify-v3.py` was read for
  its classification rule (to challenge it) but **not used**: counts and the
  graph were re-derived with my own scripts below.
- Sources, read in full or by targeted section:
  - `docs/foundations/main.md` (518 lines, verified by `wc -l`)
  - `docs/foundations/system_design.md` (2,110 lines, verified by `wc -l`;
    §7.2 lines 593+, §8.5, §11.1–§11.2, §12.2 table, §15.4, §16 Gate 5
    line 36, §17 lines 1842+, §20 milestone lines 2000–2080 read verbatim)
  - `docs/context/` v5: README + files 01–15 (2,689 lines total including
    README, verified by `wc -l`) and `_review/FINALIZATION.md` (read for the
    v5 honest limit: no fresh independent review; iteration-05 cancelled).

## Checks run

### 1. Subtask counts, IDs, checkboxes (my own script, `/tmp/it03_verify.py`)

| Check | Method | Result |
|---|---|---|
| `## P<N>.<nn>` headings per phase | `re.findall(r"^## (P\d+\.\d+) ")` per file | 33/32/33/32/32/32/32/33/33/32/33 = **357**, exactly as claimed |
| ID sequences | extracted IDs per phase | complete 01..33/32 per phase, **no duplicates, no gaps** |
| Acceptance boxes in phase ledgers | `count('- [ ]')` per file | 132/135/134/121/129/130/139/150/138/162/168 = **1,538**, exactly as claimed |
| Checked boxes | `count('- [x]')` over phase ledgers + checklists | **0** (the one `- [x]` in the tree is `README.md:64`, documentation of the convention) |
| CHECKLIST boxes | `count('- [ ]')` per file | 33/32/33/33/34/34/34/34/34/33/34 = **368**; grand total **1,906** |
| CHECKLIST-to-subtask mapping | script: every subtask ID named in its phase CHECKLIST | **all 357 named**; extra boxes remain the exit-gate-review items (11) |
| Template fields per subtask | split on `## P…`, searched each block for Objective / Trace-or-Foundation-trace / Inputs / Steps / Deliverable / Acceptance criteria / Owner / Dependencies / Verification / Risks | all present in **357/357** |
| Sequencing notes | `grep -c 'Sequencing (v2, M-03)'` / `grep -c 'Sequencing (v3, H-01 it-02)'` | v2-prefix lines: 30 (3/7/2/3/9/4/2 incl. the Phase 10 header variant `Sequencing (v2, M-03; v3, …)`); v3 notes: 5 subtask notes (P10.23, P10.28, P10.29, P10.32, P10.33) + header note. Note on method: an exact-substring count of `Sequencing (v2, M-03)` with closing paren gives 29, because the Phase 10 header line has no closing paren after M-03; the prefix count is 30, as the patch log claims. No discrepancy. |

### 2. Dependency graph — Dependencies lines AND Inputs lines (my own script, `/tmp/it03_graph.py`)

Parser written fresh for this review: every `**Dependencies:**` and
`**Inputs / prerequisites:**` line, ranges (`P8.01–P8.26`) expanded, a line
starting `None` treated as empty. No code shared with `verify-v3.py`.

| Check | Result |
|---|---|
| Dangling refs (Dependencies; union) | **0** in both graphs |
| Cycles (Dependencies-only) | **none** |
| Cycles (union, Dependencies + Inputs) | **exactly 5**, each ruled on in findings.md §(b): P8.21↔P8.23 (+via P8.22), P3.10↔P4.01, P3.30↔P4.16, P4.15↔P5.26 — all genuinely broken by labelled non-prerequisite edges, verified against the full subtask text |
| Cross-phase forward edges (Dependencies) | **0** |
| Forward same-phase edges (Dependencies) | **21**: P3.06→P3.17; P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27; P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33; P9.11→P9.14, P9.11→P9.15, P9.12→P9.13; **P10.23→P10.28, P10.29→P10.33, P10.32→P10.33** (new in v3) — **every one with a sequencing note** |
| Forward/later-phase Inputs-only refs | **exactly 5**: P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26 — all labelled non-prerequisites |
| Cross-phase Inputs-only refs (any direction) | 21 total; all except the 5 above point backwards (earlier phase). P10.02's P8.28 mention is paired with P8.33 in both Inputs and Dependencies. |
| P10.28 draft group arithmetic | 11 draft groups counted from P10.28 step 1 + 5 post-review components (P10.23–P10.27) = 16; CONTEXT, P10.33 acceptance box 1, CHECKLIST P10.33 box all say 16 |

### 3. Trace resolution (my own script, `/tmp/it03_traces2.py`) + semantic spot-checks

- Extracted every `system_design §…` (**748** refs) and `main.md §…` (**331**
  refs) in all 55 ledger files and checked the section number against the
  real heading sets (system_design §§1–20 with subsections; main.md §§2–12).
  Result: **all section numbers resolve**. The only `main.md §1` mentions (6)
  are the correct negative examples stating that no §1 exists. (system_design
  is 2,110 lines by `wc -l`; a `splitlines` count of 2,111 is the missing
  trailing newline, not a content difference.)
- Semantic spot-checks against the foundation text, all read verbatim by me:
  §7.2 nine node types / eight relations (P2.16/P2.17, incl. the P2.19
  citation); §15.4 five aims + three questions (P10.03); §17 eight winner
  criteria (P5.20); §16 Gate 5 six elements (P10.02 step 1, system_design
  line 36); §8.5 six result values + five scope fields (P3.23); §12.2 eleven
  controls (P10.18 step 1 against the §12.2 table); §20 milestone four
  inputs / six outputs / five acceptance items (P10.04); the three
  inconsistent CNC state models (P7.01: Model A 6 states, Model B 5 states,
  Model C 10 rows).
- ADR-001–012 mentions in phase ledgers: 15/15/2/6/4/1/10/16/2/7/4/7 — all
  12 present. OQ-01–OQ-35: all 35 present in at least one phase ledger, none
  missing. Handover subtasks present in all 11 phases (P0.33, P1.32, P2.33,
  P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32, P10.32).

### 4. Iteration-02 fix verification (method per item in findings.md)

Each of the 5 findings was re-checked against the file it patches, not
against the patch log: P10.23/P10.28/P10.29/P10.31/P10.32/P10.33 read in full
(H-01); the two Beremiz lines read in place plus a whole-ledger grep (L-01);
README rule 3 read plus my own 21-edge count (L-02); MASTER status line and
§3 read plus a whole-ledger grep (L-03); Phase 8 header read plus a grep of
all phase headers (L-04). Result: **5 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED**
— see the table in `findings.md`. The patcher's three judgement calls were
challenged independently: (a) forward count 21 **confirmed**; (b) all five
union cycles **confirmed genuinely broken** (full subtask text read per
edge); (c) the P10.31 mirror justification **rejected** — see finding M-01.

### 5. Hard rules (grep across all ledger files, excl. `_iterations/`)

- `CellGuard`: 27 hits, each line read — all prohibition / negation /
  stale-quote contexts (headers, P0.04/P0.05, CONTEXT files, P0.29 conflict
  list). **Pass.**
- `vendor-neutral` / `vendor neutral`: only prohibitions ("No universal
  vendor-neutrality claim"), the §1 scoped rule, and the P9/P10 PLAN
  non-goals. **Pass.**
- Safety/certification (`certif`, `ISO 10218` / `IEC 61508` / `IEC 62061` /
  `ISO 13849`): only negations, boundary statements, non-goals, and the
  P10.19/P10.21 alignment/boundary subtasks. **Pass.**
- Unqualified `PASS`: every hit sampled is a scoped definition, a negation
  ("never become an unqualified PASS"), or the §8.5 table. The P9.31/P10.31
  "verdict PASS" is a gate verdict conditioned on all checklist items
  evidenced, with a partial gate recorded as NOT MET — not a test-run PASS.
  **Pass.**
- `70% faster`: only as a prohibited example. **Pass.**
- Reduced-time-proves-safe: every hit is the prohibition (main.md §8).
  **Pass.**
- `UNVERIFIED` occurrences: 56 lines in phase ledgers — all sampled uses
  label open items as open, not as fact. **Pass.**
- `not independently verified`: 1 hit remains (Phase 9 RESEARCH:88,
  paper venue/article details), not Beremiz. **Pass.**
- Invented §7.2 vocabulary (`ProgramUnit`/`INSTANTIATES`/`USES_TYPE`/
  `SCHEDULED_IN`/`BOUND_TO`/`DEPENDS_ON`): **0 hits**. **Pass.**
- Stale counts: `20 forward` / `5 unlisted` 0 hits; `Status: v1` /
  `it is v1` 0 hits; stale `P8.01–P8.32` / `P10.01–P10.32` ranges 0 hits;
  bare `356` 0 hits; bare `1,533` only as labelled v2 history (MASTER:32,
  README:67). **Pass.**

### 6. Research spot-checks against primary sources (live, this review)

| Claim | Source checked | Method / status | Result |
|---|---|---|---|
| Dantas Zenodo v1.5.2, 27 Nov 2026, record 24573176, DOI 10.5281/zenodo.24573176 | Zenodo API | `GET https://zenodo.org/api/records/24573176` — HTTP 200; `version: 1.5.2`, `publication_date: 2026-11-27`, DOI 10.5281/zenodo.24573176, title matches | **CONFIRMED** |
| rusqlite 0.43.0 released 2026-11-15; pin stays 0.42.0 | crates.io API | `GET https://crates.io/api/v1/crates/rusqlite` — `max_version: 0.43.0`; versions: 0.43.0 **2026-11-15**, 0.42.0 2026-11-11, 0.41.1 2026-10-28 | **CONFIRMED** (no newer version than 0.43.0 as of today) |
| Beremiz v1.6.2 (08 Nov 2026) | GitHub API | `Beremiz/Beremiz` releases: v1.6.2 published **2026-11-08**, v1.6.1 2026-10-31, v1.6.0 2026-09-13 | **CONFIRMED** |

Not re-verified by me in this round (carried from iteration-01/02, labelled
as such in the ledger): Rust 1.100.1, SQLite 3.54.1, CODESYS Test Manager
5.2.0.0, PLCSIM Advanced V8.0, TIA Test Suite V21 pages (opened by the
iteration-02 reviewer; not re-opened by me), NIST SP 800-82 Rev. 4 draft
status, arXiv:2609.18994 counts, ISSRE 2023 and other paper DOIs, IEC/ISO
standard texts (paywalled), MatIEC / iec-checker / PLCverif / TcUnit latest
versions (correctly labelled UNVERIFIED in the ledger).

## What was verified vs not verified

**Verified by me (primary source or foundation text):** all counts and ID
sequences; all trace section numbers (748 + 331 refs); the §7.2, §8.5, §12.2,
§15.4, §16, §17, §20 texts verbatim; the H-01 draft/final split in full
(P10.23/P10.28/P10.29/P10.31/P10.32/P10.33 + PLAN/CONTEXT/CHECKLIST); the
dependency graph over `Dependencies:` lines (0 cycles / 0 dangling /
0 cross-phase forward / 21 forward, all sequenced) **and** over
`Dependencies:` + `Inputs:` lines (exactly 5 cycles, each ruled on from the
full subtask text); CHECKLIST-to-subtask mapping for all 11 phases;
template-field completeness for all 357 subtasks; hard-rule compliance
(all hits in the categories above read); the version/date claims in the
table above marked CONFIRMED; the iteration-01/02 files unedited (mtimes:
iteration-02 findings.md / iteration-log.md 28 Nov 2026 08:32/08:33,
pre-dating the v3 patch-log at 08:39; no v3 markers in them).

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
audit circularity recorded (P0.20, P8.26); handover subtasks in all phases;
MASTER §2 Phase 8/9/10 exits consistent with the H-04 ownership ruling;
P8.19 step 5 / P8.20 step 5 / P8.24 step 5 / P8.26 step 4 / P8.31 risk line
all reference the P8.28 draft / P8.33 final split — except the P8.31 risk
line's "(P8.33 final pack)" parenthetical, which is finding L-02 (it-03).
