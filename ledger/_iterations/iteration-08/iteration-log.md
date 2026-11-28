# Workcell CI Ledger v8 — Independent Review, Iteration 08: Iteration Log

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Ledger reviewed:** v8 (patch log
`_iterations/iteration-07/patch-log.md`, 28 Nov 2026 09:30).
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(55 files: `ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`,
`CHECKLIST.md` each), `ledger/_iterations/ITERATION_LOG.md`, against
`docs/foundations/main.md`, `docs/foundations/system_design.md`, and
`docs/context/` v5 (README + 01–15). Prior rounds: `_iterations/iteration-01/`
through `iteration-07/` (`findings.md` + `patch-log.md` each; `iteration-log.md`
read for iteration-07).
**No ledger file was edited.** No `FINALIZATION.md` was written. All scripts below
were written fresh for this review (Python 3, `re`/`glob`/`collections`); no prior
round's script was reused and no patcher's script was relied on. The v8 patcher's
`/tmp/verify-v7.py`-style scripts were not present on this machine.

## 1. Files reviewed

- `ledger/MASTER_LEDGER.md` (103 lines), `ledger/README.md` (164 lines) — read in full.
- All 11 `ledger_phase_<N>.md` files — read in full for Phases 3, 4, 5, 7, 9, 10
  subtask blocks relevant to the iteration-07 fixes; all 358 subtask blocks
  parsed by script for counts, fields, boxes, Dependencies, Inputs, and traces.
- All 11 `PLAN.md` / `CONTEXT.md` / `RESEARCH.md` / `CHECKLIST.md` — read in full
  for Phase 4 (P4.33 wiring); parsed by script for traces and hard-rule sweeps
  across all phases.
- `_iterations/ITERATION_LOG.md` — verified line by line against the per-iteration
  `findings.md` / `patch-log.md` files (see §4).
- `_iterations/iteration-07/findings.md` (3 findings) and `patch-log.md` — read in
  full; `_iterations/iteration-07/iteration-log.md` — read.
- `_iterations/iteration-01/` through `iteration-06/` `findings.md` + `patch-log.md`
  — severity tables read; individual fixes spot-checked against the patched files
  (see §4).
- Sources: `docs/foundations/main.md` (518 lines, `wc -l`), `system_design.md`
  (2,110 lines, `wc -l`), `docs/context/` 01–15 + README (2,689 lines total,
  `wc -l` — sum verified: 202+173+164+97+162+223+219+208+124+145+116+156+164+193+
  213+130 = 2,689).

## 2. Checks run and results

| Check | Method | Result |
|---|---|---|
| Subtask headings `^## P<N>.` per phase | Python regex over 11 phase ledgers | 33/32/33/**33**/32/32/32/33/33/32/33 = **358**; sequences complete, 0 duplicates, 0 gaps; 358 titles, 358 unique |
| Acceptance boxes (line-start `- [ ]`) per phase | Lines whose stripped form starts with `- [ ]` | 130/133/132/119/**131**/128/137/148/136/160/166 = **1,520**; P4.33 = 4 boxes; per-subtask min 3, max 6, 0 with 0 boxes (dist 3:25, 4:222, 5:109, 6:2); P8.33 = 5, P10.33 = 5 |
| Acceptance boxes (occurrence count) | `count('- [ ]')` over phase ledgers | 1,542 (22 more than line-start = 2 header mentions per phase ledger) |
| CHECKLIST boxes (line-start) per phase | Same line-start method over 11 CHECKLISTs | 33/32/33/32/**34**/33/33/33/33/32/33 = **361**; grand total **1,881** |
| CHECKLIST boxes (occurrence count) | `count('- [ ]')` over CHECKLISTs | 369 (8 more = 1 header mention per CHECKLIST in Phases 3–10) |
| Checked boxes (line-start `- [x]`) | `grep -rn -E '^[[:space:]]*- \[x\]'` over phase dirs + MASTER + README | **0** (the single `- [x]` in the tree is `README.md:69`, inline documentation of the convention) |
| Subtask template fields | Parser requiring objective, trace (`Trace:`/`Foundation trace:`), inputs, steps, deliverable, acceptance criteria, owner, dependencies, verification method, risks/failure modes | 0 missing across all 358 (first run falsely reported "Risks" missing everywhere — the label is `Risks / failure modes:`; re-run with the correct label: 0 missing) |
| CHECKLIST→subtask mapping | Box-level: expand `P<N>.<aa>–P<N>.<bb>` ranges in CHECKLIST boxes, check every subtask named | Every one of the 358 subtasks named in ≥1 box of its phase CHECKLIST; only boxes naming no subtask are the 3 "Exit-gate review held" items in Phases 3/4/5 |
| Dependency graph (Dependencies-only) | Fresh parser: expand ranges, `None`-form = empty, Tarjan SCC | 0 cycles, 0 dangling refs, 0 self-loops, 0 cross-phase forward edges, **23** forward same-phase edges (the it-07 22 + P4.32→P4.33); every one of the 23 sources carries a sequencing note (each read in full) |
| Dependency graph (union: Dependencies + Inputs) | Same parser, union edges, Tarjan SCC | Exactly **4** SCCs >1: {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26}, {P8.21, P8.22, P8.23}; P4.33 in no SCC; forward Inputs-only refs exactly the 5 it-07 listed (P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26) |
| Dependencies lines naming a phase | `grep -E "Dependencies:.*Phase [0-9]"` over phase ledgers | **1 line**: P1.01 ("P0.33 (Phase 1 entry condition met)") — the benign parenthetical |
| Dependencies lines with no P-ID | Script over all 358 Dependencies lines | **0** non-`None` lines; **12** `None`-form lines (see note below) |
| Dependencies lines, full dump | All 358 lines printed and read | 7 free-text lines without a P-ID found beyond the phase-word grep: P7.07, P9.02, P9.09, P9.15, P10.06, P10.18, P10.27 (see findings M-01 §c) |
| Inputs lines, full dump | All 358 lines printed and read; filtered for `Phase`/`Gate`/`RESEARCH.md`/no-P-ID | 9 free-text artefact lines without a P-ID: P3.20, P3.31, P9.02, P9.09, P9.15, P10.06, P10.18, P10.25, P10.27 (see findings M-01 §d); all other flagged lines carry a P-ID or are section/RESEARCH/external-paper refs |
| M-02 mapping sample | Full blocks read for P6.07, P6.08, P6.10–P6.12, P6.29, P7.04, P7.23, P7.25, P8.09, P8.18, P8.26, P9.08, P9.16, P9.21, P10.01; titles checked for every mapped ID in the 63-row table | 5 wrong-phase corrections verified correct; sampled mappings verified correct except P9.01→P3.20 (wrong — see M-01 §a) and P7.12–P7.18→P5.23 (drops P5.12/P5.13 — see M-01 §e) |
| Traces | Extract `system_design §` + `main.md §` refs over all 55 phase files, ranges expanded; resolve against heading sets parsed from the sources (`^#{1,4} \*{0,2}(\d+(\.\d+)*)`) | **877** system_design § refs, **0** unresolvable; **329** main.md § refs, only §1 unresolvable (6 mentions, all correct negative examples); every system_design section (§§1–20 + subsections, 67 headings) and every main.md section (§§2–12) cited ≥1×; context 01–15 all referenced; ADR-001–012 and OQ-01–OQ-35 all mentioned. (My 877 differs from iteration-07's 805 by extraction method — range expansion in PLAN/CONTEXT headers included; substance identical: 0 unresolvable.) Bare `system_design §3`: 0 hits (34 "bare §3" grep hits are all `main.md §3` / `RESEARCH.md §3` / `context §3`) |
| CellGuard | `grep -rn "CellGuard"` over phase dirs + MASTER + README | **26** occurrences/lines, each read — all prohibition / negation / stale-quote-correction contexts; no product-name use (differs from it-07's 27 by one; see findings observation 3) |
| Vendor-neutral(ity) | `grep -rniE "vendor.neutral"` | **25** hits; the 3 non-negated hyphenated hits are the P0 verification-method grep line, the P8.30 risk line quoting the false claim, and the P9 PLAN non-goal — all as iteration-07 recorded |
| Certification claims | `grep -rniE "is certified\|establishes compliance\|proves compliance\|certification achieved"` + all `certified` hits | 0 non-negated hits; "certified" occurs only in the P9.32/P10.32 boxes, the P10.32 CHECKLIST box, and README's "The product is not certified" |
| Reduced-time-proves-safe | `grep -rniE "reduced test time proves\|reduced time proves\|proves.*unselected.*safe"` | 0 non-negated hits (all hits are prohibitions) |
| "70% faster" / "8 hours" | `grep -rn` | All hits are prohibitions, the recorded main.md error, or the precise "8h 07m 44s → 44m 11s, f7, FDC-based only" figure |
| UNVERIFIED | `grep -rn "UNVERIFIED"` | **155** lines; 6 random lines read, all label open items as open |
| "not independently verified" | `grep -rn` | **1** hit: Phase 9 RESEARCH:88 (Ugarte et al. 2025 venue details, PARTIALLY VERIFIED, background only) |
| Unqualified PASS | `grep -rn "unqualified PASS"` + sampled `PASS` hits | All hits are prohibitions / scoped definitions / the §8.5 table |
| TODO/FIXME/XXX | `grep -rn "TODO\|FIXME\|XXX"` | **0** hits |
| Stale-claim sweeps | `grep -rn` for `357 subtasks`, `356 subtasks`, `22/21/20/18 forward`, `Status: v7`, `it is v7`, `in v7`, `P4.01–P4.32`, `P8.01–P8.32`, `P10.01–P10.32` | **0** hits each. `1,538` / `1,906` / `368`: 2 hits each (the two correction-history paragraphs, MASTER:37 + README:75, recording the wrong v1–v4 figures as wrong). `1,516` / `1,876`: 2 hits each (the v3–v7 history ranges, correct). `last subtask`: 3 hits (Phase 3/4/5 RESEARCH.md template-format lines only) |
| MASTER + README counts | Read both files in full; compare §/rule lines against re-counts | MASTER:9 (358 subtasks, 33/32/33/33/32/32/32/33/33/32/33), MASTER:37 (1,520 / 361 / 1,881 + history + per-phase table), MASTER:59 ("it is v8 under review"), README:70–83 (same counts + history), README rule 3 (23 forward dependencies) — all match the re-counts. MASTER §3 / README rule 4 "Phases 8 and 10" parenthetical omits Phase 4/P4.33 — see findings L-02 |
| ITERATION_LOG.md accuracy | Each table row + note + count-history row checked against the per-iteration `findings.md` severity tables, verdicts, and `patch-log.md` patch versions/fix descriptions | All 7 rows match (counts, verdicts NOT READY, patch versions v2–v8, fix descriptions); it-01 note (16 FIXED + 2 PARTIALLY FIXED) matches `iteration-02/findings.md:70` and its L-01/L-02; count history matches MASTER:37 / README:77–83 and my re-count |
| Prior-round spot checks | Read the patched lines in the files | it-06 L-01 (v8 labels, ranges), it-05 L-01 (P9.32/P10.32 step 6 + verification), it-04 M-01 (P9.31/P10.31 box 1 scoped), it-03 M-01 (P10.31 deps incl. P10.33) + L-02 (P8.31 risk), it-02 H-01 (P10.23↔P10.28 split) + L-01/L-02 (Beremiz, README rule 3), it-01 H-03/H-04/L-03/M-01/M-02/L-04 (P3.10, P8.32, P5.20, rusqlite, Phase 3 CHECKLIST, P6.02/P6.27) — all hold |
| Semantic spot-checks | Read the foundation text + the subtask blocks | §7.2 (9 node types / 8 relations verbatim in P2.16/P2.17); §11.1 (13 manifest fields, P6.01); §20 milestone (P10.04: 4 inputs, 6 outputs, 5 items); main.md §12 (P10.05–P10.10); §12.2 (P10.18, 11 controls); Gate 0 spikes (P0.17, P5.17–P5.21) — all reproduce the source exactly |
| Iteration files unedited by v8 patch | `ls -l --time-style=full-iso` | iteration-01–06 files 08:15–09:10; iteration-07 findings/iteration-log 09:17; ITERATION_LOG.md 09:28:21; iteration-07 patch-log 09:30:49. No review file post-dates the patch. Phase 4 CHECKLIST/PLAN mtimes 09:27 (consistent with the patcher's file list); Phases 0–2 ledgers untouched at 08:23 |
| No FINALIZATION.md | `find ledger -name "FINALIZATION*"` | No file found |

Note on the `None`-form Dependencies lines: `grep -rhn "Dependencies:.*None"` over
the phase ledgers returns **12** lines — P0.01, P3.01, P3.17, P3.29, P4.01, P4.08,
P5.01, P6.01, P7.28, P8.04, P8.23, P9.10. Of these, 5 are first-subtask lines
(P0.01, P3.01, P4.01, P5.01, P6.01), 3 are parallel-work lines (P3.17, P3.29,
P4.08), 3 are the justified v8 rewrites (P7.28, P8.04, P9.10), and 1 is P8.23
(method definition precedes the corpus). No Dependencies line with no P-ID outside
these 12 exists.

## 3. Research re-verified live (28 Nov 2026)

| Claim in the ledger | Source checked | Status |
|---|---|---|
| NIST SP 800-82 Rev. 4 still Initial Public Draft at cut-off; comments due 30 Nov 2026; Rev. 3 (Sep 2023) still in force (MASTER §4; P10.20) | NIST CSRC drafts-open-for-comment listing (https://csrc.nist.gov/publications/drafts-open-for-comment) + multiple Nov 2026 sources (OT Security Wire, TrebSec, Wiley) | **CONFIRMED** — IPD published 21 Sep 2026, comments due 11/30/2026, Rev. 3 remains the final edition in force |
| ISO 10218-2:2025 published 5 Feb 2025 (context 03; P10.19 context) | ISO catalogue entry via Albanian DPS mirror (https://dps.gov.al/en/project/show/iso:proj:73934) + KEBA / IBF / Francis Okafor summaries | **CONFIRMED** — "Publication date: Feb 5, 2025", stage 60.60, ISO/TC 299 |
| IEC 62443-4-1 still 2018 Ed. 1.0, stability date 2027, next edition in preparation; P10.19's handling of the secondary "2026 edition" claim correct (context 03; P10.19) | Multiple Oct/Nov 2026 sources (softwsp.com guides, bdemerson.com, softwaresecurity.com) | **CONFIRMED** — Edition 1.0, 15 Jan 2018; stability date 2027; Edition 2.0 in preparation (forecast 21 Apr 2028 per IEC webstore project data) |
| Dantas Zenodo pin: v1.5.2, record 24573176, DOI 10.5281/zenodo.24573176, published 27 Nov 2026, `is_last: true`, 117 benchmarks / 186 variants (MASTER §4; P9.16; Phase 9 RESEARCH R-P9-02) | Targeted web search for the record number; general search for the benchmark suite | **NOT re-verified** — the record-number search returned no Zenodo record (the number matched unrelated records). Corroboration only: the suite is 117 benchmarks / 186 variants at v1.5.0 (published 24 Nov 2026, record 24496492, https://zenodo.org/records/24496492) and v1.3.2 (1 Nov 2026), matching the ledger's counts; the duplicate v1.5.0 records (24496492 vs the ledger's 24573144) corroborate the duplicate-version hazard. The pin stands on iteration-01's Zenodo API check; P9.16 still re-verifies the pin at import time. Same gap as iteration-07 observation 6. |

## 4. Iteration-07 fix verification (detail)

- **M-01 (it-07) — FIXED.** P4.33 read in full (`ledger_phase_4.md:707–726`):
  4 boxes (lines 719–722); owner "Analysis engineer (Phase 3 owner — the P3.10
  owner role); the Phase 4 Architect confirms the record" (line 723). Wiring
  verified: Phase 4 CHECKLIST new item (`CHECKLIST.md:52`); P4.32
  (`ledger_phase_4.md:689–703`); MASTER §2 Phase 4 exit (`MASTER_LEDGER.md:47`)
  + Phase 5 header (`ledger_phase_5.md:17`); trigger pointers (P4.01 `:37`, P4.11
  `:251`, P3.10 `:221`/`:229`, Phase 4 header `:17`, MASTER §2 Phase 3 exit
  `:46`); Phase 4 PLAN.md (6 hits for P4.33, incl. §6 sequencing). P4.01 box 4 /
  P4.11 box 4 still trigger-recording only. Graph: P4.33 in no SCC.
- **M-02 (it-07) — PARTIALLY FIXED.** Phase-word grep returns 1 line (P1.01,
  benign); no-P-ID Dependencies lines: 0 non-`None`; graph re-run clean (23
  forward, 0 dangling, 0 cycles Dependencies-only). Residuals: P9.01→P3.20 wrong
  mapping; P9.02 unpatched in both lines; 6 further Dependencies lines + 9 Inputs
  lines missed (full dumps of all 358 lines each); P7.12–P7.18 doubles narrowing.
  The patch log's "63 lines changed" claim could not be re-derived (no v7 copy;
  no git history — `git log` reports "your current branch 'main' does not have
  any commits yet"; the workcell-ci directory is uncommitted).
- **L-01 (it-07) — FIXED.** `_iterations/ITERATION_LOG.md` exists; every severity
  count, verdict, patch version, fix description, and count-history figure checked
  against the per-iteration files (see §2 row "ITERATION_LOG.md accuracy").

## 5. Limitations of this review

- No v7 copy of the ledger survives (no git history), so patch-log claims about
  *how many* lines changed (e.g. "63 Dependencies lines") could not be
  re-derived; the end state was verified instead, and it is the end state the
  verdict rests on.
- The Dantas Zenodo pin was not re-verified (see §3).
- Trace totals (877 system_design § refs) differ from iteration-07's 805 by
  extraction method (range expansion scope); the resolvable-check (0 unresolvable)
  is method-independent and is the result the verdict rests on.
- Live research checks were text searches + fetched search-result pages, not
  browser sessions; no sign-in, purchase, or form interaction was involved.
