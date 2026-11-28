# Workcell CI — docs/context/ v4 → v5 — Patch Log (iteration-04 findings)

**Patcher:** subagent (did not review v4, did not draft v1–v4)
**Date:** 28 Nov 2026
**Scope:** `~/workspace/workcell-ci/docs/context/` only. No foundations edited
(`docs/foundations/main.md`, `docs/foundations/system_design.md` untouched —
read/grep only in this round), no ledger, no code, no commits, no push.
**Result:** v5. All 4 findings applied (0 Critical, 0 High, 2 Medium, 2 Low).
**Nothing deferred.**
**Verification cut-off:** 28 Nov 2026 (same as v4). Every corrected fact below
was re-verified against a primary source online or against the foundations
by grep before being written.
**Note on severity:** v4 content itself carried only 1 Low finding (L-01,
Dantas v1.5.2 omission). The 2 Mediums (M-01, M-02) and the other Low (L-02)
are errors in the iteration-03 review record, not in v4 content; they are
corrected by dated erratum only — the original review text is kept verbatim
underneath each erratum note.

## Counts changed by this patch

| Count | v4 | v5 |
| --- | --- | --- |
| Context total lines (README + files 01–15) | 2,679 | **2,689** (+10: README +6 for the v5 patch note, file 05 +4 for the v1.5.2 addition) |
| File 05 lines | 158 | **162** |
| README lines | 124 | **130** |
| `UNVERIFIED` label occurrences in README + files 01–15 | 33 | **33** (unchanged) |
| Orphan citation markers (distinct strings / rows) | 17 / 17 | **17 / 17** (unchanged) |
| Bare domains (system_design / main.md) | 5 / 6 | **5 / 6** (unchanged) |
| OQ register | OQ-01–OQ-35, 35 rows | **OQ-01–OQ-35, 35 rows** (unchanged) |

## Low

### L-01 — APPLIED

**Finding:** file 05 §2 omitted Dantas Zenodo v1.5.2, published 27 Nov 2026,
inside the 28 Nov 2026 cut-off.

**Change:** `05-research-library.md`, §2 "Version warning" paragraph
(lines 71–76 after the patch; was lines 71–74). The version list now reads:
"v1.3.2 published 1 Nov 2026; v1.4.2 and v1.5.0 published 24 Nov 2026;
v1.5.2 published 27 Nov 2026 (record 24573176, DOI: 10.5281/zenodo.24573176),
all 117 benchmarks / 186 variants." A second sentence records a verified
complication found while checking the record: a second record also labelled
v1.5.0 was published 27 Nov 2026 (record 24573144, DOI:
10.5281/zenodo.24573144) — pin by record/DOI, not by version string alone.

**Verification (primary source, 28 Nov 2026):** Zenodo API
(`zenodo.org/api/records/24573176`) — version 1.5.2, published 2026-11-27,
DOI 10.5281/zenodo.24573176, description confirms "117 benchmarks over 186
program variants". Second v1.5.0 record verified the same way
(`zenodo.org/api/records/24573144`) — version 1.5.0, published 2026-11-27,
DOI 10.5281/zenodo.24573144.

**Pinning advice unchanged:** "v1.3.0 or later, never v1.2.0" still stands;
v1.5.2 does not change the 117/186 counts.

## Medium

### M-01 — APPLIED (by erratum only)

**Finding:** the iteration-03 iteration-log "Files reviewed" table
(lines 11–30, original numbering) is wrong in three ways: per-file counts do
not match `wc -l`; the 16 counts sum to 2,994, not the claimed 2,664; 10 of
16 filenames are v2-era names that do not exist in v3 or v4, and the OQ
ranges are shifted.

**Change:** dated erratum note added at the top of
`_review/iteration-03/iteration-log.md` (28 Nov 2026, v5 patch — iteration-04
M-01, M-02, L-02). The original table is kept verbatim underneath; the
erratum states the three errors and gives the correction:
- The 2,994 sum re-derived from the table itself
  (71+216+211+228+258+248+184+174+172+197+173+159+148+155+167+233).
- The v3 per-file counts cannot be recovered (v3 files not retained), so the
  per-file column is withdrawn; only the v3 total 2,664 stands (re-verified
  by `wc -l` in iteration-03 and iteration-04).
- Correct v4 per-file counts from `wc -l` (28 Nov 2026): README 124; 01: 202;
  02: 173; 03: 164; 04: 97; 05: 158; 06: 223; 07: 219; 08: 208; 09: 124;
  10: 145; 11: 116; 12: 156; 13: 164; 14: 193; 15: 213 — total 2,679.
  (These are the pre-patch v4 counts; the v5 counts are in the table above.)
- Correct filenames and OQ ranges, taken from the file 14 register (v4):
  02-foundational-theory.md OQ-06–OQ-07; 03-standards.md OQ-08–OQ-10;
  04-competitive-landscape.md OQ-11–OQ-13; 05-research-library.md
  OQ-14–OQ-15; 06-architecture-and-modules.md OQ-16–OQ-17;
  07-data-model-and-selection.md OQ-18–OQ-19; 08-contracts-and-tests.md
  OQ-20–OQ-22; 09-execution-backends.md OQ-23–OQ-24; 10-evidence-and-ci.md
  OQ-25–OQ-26; 11-security-and-safety-boundary.md OQ-27–OQ-28;
  12-cnc-machine-tending.md OQ-29–OQ-30; 13-verification-and-benchmarks.md
  OQ-31–OQ-33. (01 OQ-01–OQ-05, the file 14 register, and file 15
  OQ-34–OQ-35 were listed correctly.)

**Verification:** `wc -l` on the v4 files (this round); the 2,994 sum
recomputed by hand from the table; the 10 non-existent filenames confirmed
against `ls` of `docs/context/`; the corrected OQ ranges confirmed against
the file 14 register (lines 148–182).

### M-02 — APPLIED (by erratum only)

**Finding:** the iteration-03 iteration-log DOI-resolution table
(lines 78–87, original numbering) checked six DOIs that are not the DOIs in
the context files, and the claim it supports in iteration-03 `findings.md`
(lines 251–252, original numbering — "Six theory-paper DOIs resolve
(200/202; ACM/SIAM 403s are publisher bot-blocks, as in iteration-01). ISSRE
2023 DOI resolves (202)") rests on those wrong identifiers.

**Change:** dated erratum note added at the top of
`_review/iteration-03/iteration-log.md` (same note as M-01, covering M-02 and
L-02), plus a matching dated erratum note at the top of
`_review/iteration-03/findings.md` withdrawing the lines 251–252 claim as
stated. Both original texts are kept verbatim underneath. The errata state:
- The six wrong DOIs and what they actually resolve to (re-checked
  28 Nov 2026, `curl -I -L`, doi.org): 10.1007/s10664-025-10735-5 → 404;
  10.1145/3670796 → 404; 10.1109/TSE.2007.4 → 200, resolving to a 2007 IEEE
  Trans. Software Eng. article
  (computer.org/csdl/journal/ts/2007/01/e0014), NOT Rothermel & Harrold 1997;
  10.1137/0910011 → 403; Crossref identifies it as Gilquin, "Glimm's Scheme
  and Conservation Laws of Mixed Type", SIAM J. Sci. Stat. Comput. 10,
  133–153, 1989, NOT Ramadge–Wonham; 10.1145/800178.810033 → 404;
  10.1109/ISSRE59611.2023.00019 → 404.
- The correct DOIs actually in the context files, re-verified 28 Nov 2026:
  10.1109/compsac65507.2025.00085 (PyLC+) → 202; 10.1109/5.24143 (Murata) →
  202; 10.1145/248233.248262 (Rothermel & Harrold 1997) → 403 (ACM bot-block);
  10.1137/0325013 (Ramadge & Wonham) → 403 (SIAM bot-block; Crossref
  confirms the identity); 10.1145/177492.177726 (Lamport) → 403 (ACM
  bot-block); 10.1109/ISSRE59848.2023.00040 (ISSRE 2023) → 202;
  10.1109/TSE.1984.5010248 (Weiser) → 202; 10.1016/0304-3975(94)90010-8
  (Alur & Dill) → 200; 10.1016/j.scico.2021.102608 (STAutoTester) → 200;
  10.1007/s10270-014-0448-7 (Ovatman) → 200; 10.6028/NIST.SP.800-82r3
  (NIST Rev. 3) → 200.
- The error is in the review record, not in v4 content: every DOI actually
  in the context files resolves correctly; no context citation is impugned.

**Verification (primary sources, 28 Nov 2026):** all six wrong DOIs and all
eleven correct DOIs re-checked with `curl -I -L` against doi.org this round.
Two flakiness notes, recorded honestly: 10.1145/248233.248262 returned 000
once (curl failure) then 403 on two retries; 10.6028/NIST.SP.800-82r3
returned 404 twice then 200 on the third attempt (doi.org redirect
behaviour, not a dead DOI). Crossref API confirms 10.1137/0910011 is Gilquin
1989 (SIAM J. Sci. Stat. Comput. 10, 133–153) and 10.1137/0325013 is Ramadge
& Wonham, "Supervisory Control of a Class of Discrete Event Processes",
SIAM J. Control Optim. (1987).

## Low

### L-02 — APPLIED (by erratum only)

**Finding:** the iteration-03 iteration-log "Counts re-verified" table
(line 142, original numbering) mislabels the blob lengths "(§8.2, §9.1)".

**Change:** corrected in the same erratum note at the top of
`_review/iteration-03/iteration-log.md`. Correct labels are **§6.1**
(system_design.md line 476, 8,267 chars) and **§8.2** (line 747, 8,153
chars). The lengths themselves are correct; only the section labels were
wrong (§9.1 is the contract sketch, not a blob). Original row kept verbatim
underneath.

**Verification:** `system_design.md` headings by grep — "## **6.1 System
context**" at line 474 (blob line 476), "## **8.2 Proposed analysis
pipeline**" at line 745 (blob line 747).

## Other changes

- `README.md`: title and status line moved v4 → v5; v5 patch note added at
  the top of the status block (context total 2,679 → 2,689, +10). The v4/v3/v2
  patch notes are unchanged history. No other count in README or
  `15-sources-and-provenance.md` changed (no 2,679/2,664 total appears in
  file 15; UNVERIFIED count still 33).

## Deferred

None. No finding deferred; no Medium or above deferred.

## Method notes

- No context file other than file 05 and README was edited; no foundations
  file was edited; no earlier iteration record was silently edited — the
  iteration-03 corrections are errata on top, original text verbatim below.
- The iteration-04 findings file was NOT written — that is the next
  reviewer's job.
- Erratum line-number references in the iteration-03 notes cite the original
  numbering (before the errata were added at the top), stated explicitly in
  the notes.
