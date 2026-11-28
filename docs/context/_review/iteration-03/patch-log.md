# Workcell CI — docs/context/ v3 → v4 — Patch Log (iteration-03 findings)

**Patcher:** subagent (did not review v3, did not draft v1–v3)
**Date:** 28 Nov 2026
**Scope:** `~/workspace/workcell-ci/docs/context/` only. No foundations edited
(`docs/foundations/main.md`, `docs/foundations/system_design.md` untouched —
read/grep only in this round), no ledger, no code, no commits, no push.
**Result:** v4. All 4 findings applied (0 Critical, 0 High, 2 Medium, 2 Low).
**Nothing deferred.**
**Verification cut-off:** 28 Nov 2026 (same as v3). Every corrected fact below
was re-verified against a primary source online or against the foundations
by grep before being written.

## Counts changed by this patch

| Count | v3 | v4 |
| --- | --- | --- |
| Context total lines (README + files 01–15) | 2,664 | **2,679** (+15: file 05 +2, file 14 +6, README v4 status block +7) |
| Open questions in the file 14 register | OQ-01–OQ-33 (33 rows) | **OQ-01–OQ-35 (35 rows)** — OQ-34/OQ-35 added (see L-02 below) |
| `UNVERIFIED` label occurrences in README + files 01–15 | 33 | **33** (unchanged — no UNVERIFIED label added or removed) |
| Orphan citation markers (distinct strings / rows) | 17 / 17 | 17 / 17 (unchanged) |
| Bare domains inventoried (system_design / main.md) | 5 / 6 | 5 / 6 (unchanged) |

## Medium

### M-01 — APPLIED

- **Change:** `01-product-and-users.md`, "Name" section (line 147):
  "(file 14, OQ-14)" changed to "(file 14, OQ-05)". The trademark
  verification task is OQ-05 (file 01 line 186; file 14 register line 148);
  OQ-14 is the TUM/LLM studies question and was the wrong pointer.
- **Sweep for other swapped references:** grep over all context files for
  `OQ-05` and `OQ-14` finds no other cross-reference between the two: the
  only OQ-14 mentions are file 05 line 126 (study table), file 05 line 140
  (OQ-14 definition), and file 14 register line 161; the only OQ-05 mentions
  are file 01 lines 147 and 186 and file 14 register line 148. No other
  OQ-05/OQ-14 reference was swapped.
- **Source verified against:** file 01 lines 147 vs 186; file 14 register
  lines 148 vs 161 (line numbers shifted by the L-02 rows added in this
  patch — register order unchanged).

### M-02 — APPLIED

- **Change 1 — erratum in the iteration-02 patch log:**
  `_review/iteration-02/patch-log.md`: a dated erratum note added at the top
  of the file (28 Nov 2026, v4 patch, iteration-03 M-02) stating that the
  side observation is WRONG and retracted, and why; the side observation
  itself is kept verbatim at the end of the file and marked "RETRACTED
  28 Nov 2026 (iteration-03 M-02; see the erratum at the top of this log).
  Do not act on this observation." The original note was not deleted
  silently — it is corrected in place with a dated erratum, following the
  iteration-01 L-07 erratum pattern.
- **Change 2 — candidate identification recorded in file 05:**
  `05-research-library.md`, TUM study table row (line 126) and OQ-14 entry
  (lines 140–145): Ulewicz, Schütz & Vogel-Heuser, "Software changes in
  factory automation: Towards automatic change based regression testing",
  IECON 2014 (40th Annual Conference of the IEEE Industrial Electronics
  Society), pp. 2617–2623, DOI 10.1109/IECON.2014.7048875, recorded as the
  **candidate identification** for OQ-14. The row also records the retraction
  of the v3 side observation (the ICIT 2010 paper is a different paper on a
  different topic). The study's verdict stays **UNVERIFIED as cited** —
  main.md gives no author, title, or venue — and the row states explicitly
  that the paper text has NOT been read, so the candidate must be verified
  against the paper text before any use as evidence.
- **Source verified against (this round, 28 Nov 2026):**
  - Ulewicz et al. 2014 — OpenAlex record
    (https://api.openalex.org/works/doi:10.1109%2FIECON.2014.7048875,
    opened 28 Nov 2026): title "Software changes in factory automation:
    Towards automatic change based regression testing", DOI
    10.1109/iecon.2014.7048875, publication year/date 2014 / 2014-10-01,
    venue "IECON 2014 - 40th Annual Conference of the IEEE Industrial
    Electronics Society", pages 2617–2623, authors Sebastian Ulewicz,
    Daniel Schütz, Birgit Vogel-Heuser, all affiliated to the Institute of
    Automation and Information Systems, Technische Universität München;
    keywords/topics include regression testing, programmable logic
    controller, IEC 61131-3, change identification. The title/venue/year/
    authorship match main.md's "2014 study from the Technical University
    of Munich … change-based regression testing in industrial PLC software"
    (main.md line 53). The paper itself is closed-access; no abstract or
    full text was read in this round, so the identification is recorded as
    a candidate, not a verified citation. The DOI landing page was not
    re-attempted (iteration-03 already reported it failing to load).
  - Oliveira et al. 2010 — TUM research portal record
    (portal.fis.tum.de, opened via search 28 Nov 2026): "Standard-based
    formal validation of programmable logic controller programs", ICIT
    2010, pp. 1655–1660, DOI 10.1109/ICIT.2010.5472509, authors Kézia
    Oliveira, Angelo Perkusich, Antonio Lima, Kyller Gorgônio. The record
    describes automatic extraction of timed automata for model-based
    testing — formal validation, a different topic from change-based
    regression testing — and says nothing about identifying/classifying
    changes to select tests. It therefore does not bear on main.md's 2014
    claim, and the v3 inference from it is invalid.
- **No foundations edited.** main.md's "2014 study" wording is untouched;
  the correction is to the context's reading of it, not to the foundations.

## Low

### L-01 — APPLIED

- **Change:** `04-competitive-landscape.md`, "Landscape-difference flag"
  bullet (line 62): "main.md §2/§5 also cite SIMIT, Visual Components, and
  iPhysics as the reason …" changed to "main.md preamble (lines 17–30) and
  §5 also cite …". The §5 attribution is unchanged (correct).
- **Source verified against:** `main.md` read directly — the "I would not
  release [the product] in the form we originally described" sentence is at
  line 17, the SIMIT / Visual Components / iPhysics / CODESYS list at lines
  21–27, and the passage closes at line 30; the §2 heading ("## **2. What
  the research says about the opportunity**") is at line 47. The passage
  sits in the unnumbered preamble, before §2. (The TUM 2014 study sentence
  itself is at main.md line 53, inside §2 — that is a different passage and
  is not what this bullet cites.)

### L-02 — APPLIED (rows added, claim kept)

- **Change:** `14-decisions-and-open-questions.md`:
  - Register heading (line 132) changed from "Consolidated open questions
    (OQ-01–OQ-33)" to "(OQ-01–OQ-35)", with a v4 note recording that
    OQ-34/OQ-35 were previously defined in file 15 only.
  - "Traces to" line (line 16) changed from "Open questions OQ-01–OQ-33
    from files 01–13" to "Open questions OQ-01–OQ-35 from files 01–13 and
    15".
  - Two register rows added (lines 181–182), sourced from file 15 lines
    201–205, wording kept as defined there:
    - OQ-34 — Bibliography repair: resolve the 17 distinct orphan marker
      strings and the §19/§20 mismatch in a future foundations revision
      (owners only) — source file 15.
    - OQ-35 — Diagram recovery: the §6.1/§8.2 originals are unrecoverable
      from the CSS blobs; any future "original" diagram must be re-derived
      from prose and labelled as such, or redrawn as a new decision —
      source file 15.
  - File 14's Purpose line ("The single register of everything undecided")
    is now true as written and is kept unchanged.
- **Consequential update:** `15-sources-and-provenance.md`, summary index
  (line 196): "All OQ-01–OQ-33 (file 14)" changed to "All OQ-01–OQ-35
  (file 14)". File 15's own OQ-34/OQ-35 definitions (lines 201–205) are
  unchanged; file 14's v2 consolidation note (lines 136–143) is a historical
  record of the v2 renumbering and is left as-is.
- **Source verified against:** file 15 lines 201–205 (OQ-34/OQ-35
  definitions); file 14 register (all 35 rows now present, OQ-01–OQ-35,
  verified by grep).

## Other changes in v4 (consequential, no finding)

- `README.md`: status line updated v3 → v4 with a pointer to this patch log
  and the new totals (2,679 lines, OQ-01–OQ-35). The v2/v3 historical patch
  notes are unchanged. No other README content changed.

## Deferred

None. All 4 findings applied, including both Lows. No finding was deferred.

## Verification notes for the iteration-04 reviewer

- Re-check the Ulewicz et al. 2014 candidate identification against the
  paper text itself (abstract/full text) — this patch verified
  title/venue/year/pages/DOI/authors/affiliation/topics from the OpenAlex
  record only, and deliberately records it as a candidate, not a verified
  citation. If the paper text confirms the claims main.md attributes to the
  study, OQ-14's TUM half can move from candidate to verified; if it does
  not, the candidate must be dropped, not stretched.
- Re-check the file 14 register: all 35 rows (OQ-01–OQ-35) should be present
  with the correct source file; OQ-34/OQ-35 source is file 15.
- Re-check the iteration-02 patch log: the erratum note at the top and the
  RETRACTED marker on the side observation should both be present, with the
  original side-observation text kept verbatim underneath.
- Flag (not a finding, not acted on): the iteration-03 `iteration-log.md`
  "Files reviewed" table lists per-file line counts that do not match the
  files as they stand (e.g. it lists file 05 as 248 lines and file 04 as 258
  lines; `wc -l` gives 158 and 97 respectively in v4, and the findings'
  own line citations — file 01 line 147/186, file 05 line 140 — match the
  `wc -l` figures, not the table). The table's counts sum to 2,994, not the
  2,664 total the same log re-verified by `wc -l`. The verified totals
  (2,664 in v3, 2,679 in v4) are consistent with `wc -l`; only the
  per-file table in the iteration-03 log appears inconsistent. Left for the
  next reviewer to confirm or correct in their own log; no review record
  was edited in this patch.
