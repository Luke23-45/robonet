# Workcell CI Ledger v5 — Independent Review, Iteration 05: Log

**Reviewer:** independent reviewer (did not build the ledger and did not patch it).
**Date:** 28 November 2026. **Verdict:** NOT READY (see `findings.md`: 0 Critical,
0 High, 0 Medium, 1 Low — 1 finding).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Files reviewed (read in full or by targeted section)

- `ledger/MASTER_LEDGER.md`, `ledger/README.md`.
- All 11 phase directories, all five files each (55 files):
  `ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md`.
  Read in full: P9.31, P9.32, P10.31, P10.32, P10.33, P10.28, P10.29, P8.31, P8.32,
  P8.33, P8.28, P3.10, P3.18, P3.30, P4.01, P4.11, P4.15, P4.16, P5.26, P8.21, P8.22,
  P8.23, P0.32, P1.31, P2.32, P3.32, P4.32, P5.32, P6.31, P6.32, P7.32, P7.33, P2.29;
  Phase 9 and Phase 10 CHECKLIST.md read in full; every check below ran over all 55
  files unless stated.
- Prior rounds, read in full: `_iterations/iteration-04/findings.md`,
  `_iterations/iteration-04/patch-log.md`, `_iterations/iteration-04/iteration-log.md`,
  `_iterations/iteration-03/findings.md`, `_iterations/iteration-02/findings.md`,
  `_iterations/iteration-01/findings.md`. The v5 patcher's script `/tmp/verify-v5.py`
  was not present on this machine and was not used or relied on.
- Sources, read in full or by targeted section:
  - `docs/foundations/main.md` (518 lines, §§2–12; §12 read verbatim)
  - `docs/foundations/system_design.md` (2,110 lines, §§1–20; §5.6, §7.2, §8.1,
    §8.5, §9.1, §9.3, §11.1, §12.2, §14.3, §14.4, §15.4, §16, §17, §20 read verbatim)
  - `docs/context/` v5: README + files 01–15 (2,689 lines total including README, as
    stated) and `_review/FINALIZATION.md` (read for the v5 honest limit: no fresh
    independent review; iteration-05 cancelled).

## Checks run

### 1. Subtask counts, IDs, checkboxes — line-start counting

Fresh scripts written for this review (`/tmp/it05_verify.py`, `/tmp/it05_traces.py`,
`/tmp/it05_traces2.py`); headings located with `re.finditer` and blocks sliced by
position (the method iteration-04 settled on after its own first-script bug).

| Check | Method | Result |
|---|---|---|
| `## P<N>.<nn>` headings per phase | `re.findall(r"^## (P\d+\.\d+) ")` per file | 33/32/33/32/32/32/32/33/33/32/33 = **357**, exactly as claimed |
| ID sequences | extracted IDs per phase | complete 01..33/32 per phase, **no duplicates, no gaps**; no duplicate subtask titles |
| Acceptance boxes, line-start | lines whose stripped form starts with `- [ ]` | 130/133/132/119/127/128/137/148/136/160/166 = **1,516** |
| Acceptance boxes, occurrences | `count('- [ ]')` per file | 132/135/134/121/129/130/139/150/138/162/168 = **1,538** (reproduces the inflated figure; delta 22 = 2 header mentions per ledger) |
| Checked boxes | lines starting with `- [x]` over phase ledgers + checklists | **0** (the one `- [x]` in the tree is `README.md:66`, documentation of the convention) |
| CHECKLIST boxes, line-start | lines starting with `- [ ]` | 33/32/33/32/33/33/33/33/32/33 = **360** |
| CHECKLIST boxes, occurrences | `count('- [ ]')` per file | 33/32/33/33/34/34/34/34/34/33/34 = **368** (delta 8 = 1 header mention each in Phases 3–10) |
| Grand total, real | 1,516 + 360 | **1,876, not 1,906** |
| CHECKLIST-to-subtask mapping (box level) | every subtask ID named in ≥1 box of its phase CHECKLIST | **all 357 named**; only 3 boxes name no subtask (Phases 3/4/5 "Exit-gate review held" items) |
| Template fields per subtask | each block searched for Objective / Trace-or-Foundation-trace / Inputs / Steps / Deliverable / Acceptance criteria / Owner / Dependencies / Verification / Risks | all present in **357/357**, 0 missing; no subtask has 0 acceptance boxes |
| History arithmetic | P8.33/P10.33 boxes counted from blocks (5 each); P8.28 4, P10.28 5 | v1 acceptance 1,506; v2 1,511; checklist v2 359; grand totals v2 1,870, v3–v5 1,876 — all match MASTER:34 / README:69–83 |

### 2. Dependency graph — Dependencies lines AND Inputs lines (`/tmp/it05_verify.py`)

Ranges (`P8.01–P8.26`) expanded, a line starting `None` treated as empty,
Tarjan SCC for cycles. Inputs parsed from the single-line `Inputs / prerequisites:`
line (verified no Inputs line wraps: no Inputs line exceeds 400 chars and no
continuation line carries a subtask ref).

| Check | Result |
|---|---|
| Dangling refs (Dependencies; union) | **0** in both graphs |
| Cycles (Dependencies-only) | **none** |
| Cycles (union, Dependencies + Inputs) | **exactly 4 SCC groups**: {P8.21, P8.22, P8.23}, {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26} — the same groups iteration-03/04 ruled genuinely broken; each re-read in full this round (see findings.md) |
| Cross-phase forward edges (Dependencies) | **0** |
| Forward same-phase edges (Dependencies) | **22**: P3.06→P3.17; P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27; P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33; P9.11→P9.14, P9.11→P9.15, P9.12→P9.13; P10.23→P10.28, P10.29→P10.33, P10.31→P10.33, P10.32→P10.33 — **every one with a sequencing note** |
| Forward/later-phase Inputs-only refs | **exactly 5**: P3.10→P4.01, P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26 — all labelled non-prerequisites |
| Cross-phase Inputs refs (any direction) | 92 total; all except the 5 above point backwards (earlier phase) or are covered by a Dependencies edge. P10.02's Inputs name both the P8.33 final RC and the P8.28 draft report; its Dependencies are `P10.01; P8.33; P9.29` |
| P9.31/P9.32 and P10.31/P10.32 cycle check | P9.32 NOT in P9.31's Dependencies (`P9.29, P9.30`); P10.32 NOT in P10.31's Dependencies (`P10.01–P10.30, P10.33`) — no cycle introduced by the v5 patch |

### 3. Iteration-04 fix verification (method per item in findings.md)

Each finding re-checked against the file it patches, not against the patch log:
M-01 — P9.31/P10.31 read in full with line numbers (step 1 :728/:731, step 5 :732/:735,
deliverable :733/:736, acceptance box 1 :735/:738, sequencing notes :742/:745), P9.32
step 6 (:757) and P10.32 step 6 (:760), both CHECKLIST boxes (:54/:55), README rule 4
(:109–115), whole-ledger greps for the three unscoped phrases; the other 9 phases'
exit-gate/handover subtasks read in full (P0.32, P1.31, P2.32, P3.32, P4.32, P5.32,
P6.31, P6.32, P7.32, P7.33, P8.31, P8.32). M-02 — MASTER:8/:34 and README:69–83 read
in full; line-start and occurrence counts re-derived independently per phase (table in
§1); history arithmetic re-derived from the P8.33/P10.33/P8.28/P10.28 box counts.
Result: **2 FIXED, 0 PARTIALLY FIXED, 0 NOT FIXED** — see the table in `findings.md`.
Note: v5 line numbers shifted by 1 versus iteration-04's citations (the v5 patch line
added at the top of MASTER/README moved MASTER:7→:8, MASTER:33→:34, README:68→:69).

### 4. Trace resolution + semantic spot-checks

- Extracted every `system_design §…` (**720** refs, phase files only, single-`§` regex)
  and `main.md §…` (**324** refs) in all 55 phase files and checked the section number
  against the real heading sets (system_design §§1–20 with subsections; main.md §§2–12).
  Result: **all section numbers resolve**. The only `main.md §1` mentions (6) are the
  correct negative examples stating that no §1 exists. (My 720 differs from
  iteration-04's 719 by one extraction-method artefact — a `§§`-range/table cell — and
  changes nothing, since every extracted number resolves.)
- Context files 01–15 all referenced; ADR-001–012 and OQ-01–OQ-35 all present in at
  least one phase ledger.
- Semantic spot-checks against the foundation text, all read verbatim by me: §7.2 nine
  node types / eight relations (P2.16/P2.17 verbatim); §11.1 thirteen manifest fields
  (counted from the table; P6.31 step 1(a)); §12.2 eleven controls (counted from the
  table; P10.18 step 1 lists all eleven); §15.4 five aims + three questions; §16 Gate 5
  six elements; §17 eight winner criteria (in the "My recommendation" subsection; P5.20
  verbatim); §20 milestone four inputs / six outputs / five acceptance items and five
  unestablished items; §8.1 ten inputs; §5.6 six operators; §14.3 ten scenarios;
  §14.4 seven mutations; §8.5 six result values + five scope fields (18/42/24 example);
  main.md §12 five go/no-go items + stop condition first; §9.1 four parts / §9.3 five
  parts. Every system_design top-level section (§§1–20) is referenced at least once in
  a phase ledger (bare §3 only via §3.1–§3.3 and `§§1–20` ranges — see observation 3 in
  findings.md).
- Source line counts re-checked with `wc -l`: main.md 518, system_design.md 2,110,
  context 01–15 + README 2,689 — all as claimed.

### 5. Hard rules (grep across all ledger files, excl. `_iterations/`)

- `CellGuard`: **26 hits**, each line read — all prohibition / negation / stale-quote
  contexts (headers, P0.04/P0.05, CONTEXT files, P0.29 conflict list, MASTER §7). **Pass.**
- `vendor-neutral` / `vendor neutral`: 25 hits; all prohibitions, the §1 scoped rule,
  or non-goals. The three non-negated hits are the P0 verification-method grep line,
  the P8.30 risk line quoting the false claim "OPC UA makes us vendor-neutral" as a
  failure mode, and the P9 PLAN non-goal "a universal vendor-neutral test runner". **Pass.**
- Safety/certification (`certif`, 85 hits; targeted grep for "is certified / establishes
  compliance / proves compliance / certification achieved": 0 hits): sampled — only
  negations, boundary statements, non-goals, and verification-method greps. **Pass.**
- Unqualified `PASS`: sampled across phases — all scoped definitions, negations ("never
  become an unqualified PASS"), or the §8.5 table. The P9.31/P10.31 "verdict PASS" is
  now a gate verdict conditioned on every checklist item except the handover box
  evidenced, with a partial gate recorded as NOT MET. **Pass.**
- `70% faster`: 13 hits, all prohibitions. **Pass.**
- `8 hours` / `44 minutes`: 6 hits each — all the recorded main.md rounding error or
  the precise "8h 07m 44s → 44m 11s, f7, FDC-based only" figure, never as a target. **Pass.**
- `UNVERIFIED`: 155 lines in phase files — sampled across phases; all label open items
  as open, none presented as fact. **Pass.**
- `not independently verified`: 1 hit remains (Phase 9 RESEARCH:88, Ugarte et al. 2025
  venue/article details), correctly labelled PARTIALLY VERIFIED with "background only"
  use. **Pass.**
- Stale counts/phrases: `21 forward` / `20 forward` / `18 forward` / `Status: v1/v2/v3/v4` /
  `it is v1/v2/v3/v4` / `in v3/v4 are unchecked` / `356 subtasks` / `1,533` / `1,528` /
  stale `P8.01–P8.32` / `P10.01–P10.32` ranges / `mirrors P8.31` /
  `Gate 5 input (P8.33 final pack)` — **0 hits each** (excl. `_iterations/`). The only
  `last subtask` hits (3) are the Phase 3/4/5 RESEARCH.md lines describing the FlexCore
  template's *format*. The only `v4` hits are the v4 patch-history lines and
  `actions/upload-artifact@v4` (a real version). The only `TODO`-family hit is P1's
  "hash algorithm TBD by P1.15, manifest JSON schema TBD by P1.16" — a forward reference
  to owning subtasks, not an open TODO.

### 6. Research spot-checks against primary sources (live, this review)

| Claim | Source checked | Method / status | Result |
|---|---|---|---|
| NIST SP 800-82 Rev. 4 Initial Public Draft, comments due 30 Nov 2026; Rev. 3 final Sep 2023 still in force (P10.20, MASTER §4) | Web search, NIST CSRC drafts-open-for-comment listing + multiple secondary summaries | IPD published 21 Sep 2026; CSRC lists "11/30/2026 — SP 800-82 Rev. 4 — Comments Due: 11/30/2026"; Rev. 3 (Sep 2023) remains in force | **CONFIRMED** |
| ISO 10218-2:2025, 2nd ed., 5 Feb 2025, incl. disposal (P10.21) | Web search, Standard Norge entry + DPS Albania entry | Ed. 2, published 5 Feb 2025 | **CONFIRMED** |

Not re-verified by me in this round (carried from iteration-01/02/03/04, labelled
as such in the ledger): Dantas Zenodo v1.5.2 (record 24573176), rusqlite 0.43.0
(2026-11-15, crates.io), Beremiz v1.6.2 (2026-11-08, GitHub releases), TIA Test
Suite v21 pages, IEC 62443-4-1:2018, arXiv:2609.18994 counts, ISSRE 2023 and other
paper DOIs, IEC/ISO standard texts (paywalled), MatIEC / iec-checker / PLCverif /
TcUnit latest versions (correctly labelled UNVERIFIED in the ledger).

URLs used (verbatim from search results):
- https://csrc.nist.gov/publications/drafts-open-for-comment
- https://online.standard.no/en/iso-10218-2-2025-2
- https://dps.gov.al/en/project/show/iso:proj:73934

## What was verified vs not verified

**Verified by me (primary source or foundation text):** all counts and ID
sequences (line-start and occurrence methods, both reproduced); all trace section
numbers (720 + 324 refs); the §5.6, §7.2, §8.1, §8.5, §9.1, §9.3, §11.1, §12.2,
§14.3, §14.4, §15.4, §16, §17, §20, main.md §12 texts verbatim; the iteration-04
fixes in full (P9.31/P10.31 step 1 / deliverable / box 1 / step 5, sequencing notes,
P9.32/P10.32 step 6, both CHECKLIST boxes, README rule 4, MASTER:8/:34, README:69–83)
and the other-9-phases exit-gate pattern (every exit-gate and handover subtask read in
full); the dependency graph over `Dependencies:` lines (0 cycles / 0 dangling / 0
cross-phase forward / 22 forward, all sequenced) **and** over `Dependencies:` +
`Inputs:` lines (exactly 4 SCC groups, each ruled on from the full subtask text);
the P9.31/P10.31 exit-gate pattern across all 11 phases; CHECKLIST-to-subtask mapping
for all 11 phases at box level; template-field completeness for all 357 subtasks;
hard-rule compliance (all hits in the categories above read or sampled as stated);
the version/date claims in the table above marked CONFIRMED; the iteration-01/02/03/04
files unedited by the v5 patch (mtimes 08:15–08:53, pre-dating the v5 ledger edits at
08:55–08:56; the iteration-04 patch-log at 08:57 post-dates the edits, as a patch log
should); the P8.28/P8.33 and P10.28/P10.33 arithmetic; the P10.29 eight-source and
P2.29 seven-criterion counts.

**Not verified by me (carried, labelled as such in the ledger):** the items in the
last row of §6 above; full texts of the cited papers (DOIs checked for resolution where
possible in iteration-01; paper texts not read); IEC/ISO standard texts beyond the
catalogue metadata in §6; the CODESYS Test Manager `--noUI` help page content beyond
iteration-01's corroboration.

**Observations, not findings:** (1) MASTER §3 states the phase-done rule without the
handover scoping README rule 4 now carries — end-state true, per iteration-04's own
ruling; re-read at the next patch. (2) Handover acceptance-box ranges are inconsistent
in form (P3.32/P4.32/P5.32/P6.32/P7.33 exclude the handover itself; P8.32/P9.32/P10.32
include it) — harmless, as iteration-04 observed. (3) Bare `system_design §3` is never
cited; its content is carried by §3.1–§3.3. (4) P10.29's "eight condition sources"
counts P10.17 twice as two aspects — the accepted convention from iterations 03/04.

## Gaps checked (no finding)

Go/no-go five items (P10.05–P10.09 + verdict P10.10 with stop condition first); Gate 0
spikes A/B/C (P0.17, P5.17–P5.21); §15.4 five aims + three questions (P10.03, P9.31,
P7.32); §8.5 result semantics (P3.23/P3.24, P5.31, P6.16/P6.17 — sampled, consistent);
ADR and OQ coverage (see §4); licence UNDECIDED with the Gate 5 audit circularity
recorded (P0.20, P8.26, P10.17); main.md §11 three decisions recorded as
reopened/contradictory (OQ-01, §17) rather than frozen; handover subtasks in all
phases; MASTER §2 Phase 8/9/10 exits consistent with the H-04 ownership ruling; P10.02
correctly names both the P8.33 final RC and the P8.28 draft report; P8.19 step 5 / P8.20
step 5 / P8.24 step 5 / P8.26 step 4 all reference the P8.28 draft / P8.33 final split.
