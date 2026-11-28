# Workcell CI — docs/context/ v2 → v3 — Patch Log (iteration-02 findings)

**Patcher:** subagent (did not review v2, did not draft v1/v2)
**Date:** 28 Nov 2026
**Scope:** `~/workspace/workcell-ci/docs/context/` only. No foundations edited
(`docs/foundations/main.md`, `docs/foundations/system_design.md` untouched —
read/grep only in this round), no ledger, no code, no commits, no push.
**Result:** v3. All 8 findings applied (0 Critical, 0 High, 1 Medium, 7 Low).
**Nothing deferred.**
**Erratum (28 Nov 2026, v4 patch — iteration-03 M-02):** the side observation at
the end of this log ("the TUM research-portal record … dates the TUM study to
2010, while main.md calls it 'a 2014 study'") is WRONG and is retracted. The
ICIT 2010 record (Oliveira, Perkusich, Lima & Gorgônio, "Standard-based formal
validation of programmable logic controller programs", DOI
10.1109/ICIT.2010.5472509) is a different paper on a different topic (formal
validation via timed-automata extraction) and does not bear on main.md's 2014
claim. Main.md's "2014 study" matches a real 2014 TUM paper: Ulewicz, Schütz &
Vogel-Heuser, "Software changes in factory automation: Towards automatic change
based regression testing", IECON 2014, pp. 2617–2623, DOI
10.1109/IECON.2014.7048875 (candidate identification for OQ-14, recorded in
file 05; paper text not yet read). The original side observation below is kept
verbatim and marked RETRACTED in place; do not act on it.
**Verification cut-off:** 28 Nov 2026 (same as v2). Every corrected fact below
was re-verified against a primary source online or against the foundations
by grep before being written.

## Counts changed by this patch

| Count | v2 | v3 |
| --- | --- | --- |
| Orphan citation markers (distinct strings / rows) | stated as "15 combined" (a row count) | **17 distinct marker strings, 17 rows** — 9 in system_design, 8 in main.md (see M-01 / L-02 below) |
| Bare domains inventoried (system_design / main.md) | 4 / 6 (one omission, one double-count) | **5 / 6** — system_design gains `ebiltegia.mondragon.edu` (line 1655); main.md gains `portal.fis.tum.de` (line 57) and loses the double-counted `iso.org` (§10) |
| `UNVERIFIED` label occurrences in README + files 01–15 | 30 | **33** (+3: PLCSIM pairing legs downgraded in files 04 and 09, TUM-study bare marker noted in file 15) |
| IEC 61131-10 publication date precision | exact day 2019-04-24 stated as VERIFIED | **2019-04 (month precision)** — exact day not confirmed from the IEC catalogue |
| IEC 62443-4-1 publication date | exact day 2018-01-15 stated as VERIFIED (no catalogue citation) | **2018-01-15, now confirmed from the IEC webstore catalogue** (publication/33615) |
| Context total lines (README + files 01–15) | 2,615 | **2,664** (+49) |

## Medium

### M-01 — APPLIED

- **Change:** `15-sources-and-provenance.md`, bare-domain list (lines 122–149):
  added `ebiltegia.mondragon.edu` (system_design line 1655, §15.1) to the
  system_design bare domains. The list was then rebuilt from a **fresh full
  bare-domain sweep** (method stated in the file), not patched from the v2 list.
  The sweep found one further bare marker v2 also missed — `portal.fis.tum.de`
  (main.md line 57, §2, TUM 2014 study passage; the study itself remains
  UNVERIFIED as cited, file 05) — which was added as well.
- **Source verified against:** grep over `system_design.md` — line 1655 is a
  bare `ebiltegia.mondragon.edu` line immediately after the §15.1
  comparison-groups table, before the §15.2 heading (confirmed in context);
  full sweep by grep for `^\s*[A-Za-z0-9._-]+\.[a-z]{2,}\s*$` plus bare-word
  lines (`^IEC$`), indented lines included, file/code names excluded
  (see L-01/L-02 for the full sweep result).

## Low

### L-01 — APPLIED

- **Change:** `15-sources-and-provenance.md`, bare-domain list: deleted
  "`iso.org` (§10)" from the main.md bare domains, with a note explaining why
  (it remains correctly listed in the orphan-marker table above).
- **Source verified against:** `main.md` line 456 is `iso.org+1` — a suffixed
  orphan marker, not a bare domain — and grep confirms no other bare `iso.org`
  line exists in main.md. The v2 bare entry was a patch-introduced
  double-count of the same marker.

### L-02 — APPLIED (with a correction to the reviewer's count: 17, not 16)

- **Change:** `15-sources-and-provenance.md`, orphan-marker section (heading
  line 91, intro lines 93–100, table lines 102–120, summary index line 197,
  OQ-34 line 201): total restated as **"17 distinct marker strings (17
  rows)"**; the two combined rows were split into separate rows
  (`ebiltegia.mondragon.edu+2` / `+1`; `TIAPortal+1` / `Beremiz+2`), each with
  line numbers; README.md status block updated to the same total.
- **Deviation from the reviewer's count, and why:** iteration-02 stated 16
  distinct strings (8 system_design + 8 main.md), counting only the
  TIAPortal/Beremiz split. A fresh grep in this round shows `ebiltegia` also
  has two suffix variants in system_design (`+2` at lines 113, 128;
  `+1` at line 456), so system_design has **9** distinct strings, not 8:
  9 + 8 = **17**. The file states this reasoning explicitly so the next
  reviewer can re-check it. All 17 strings and their line numbers were
  re-verified by grep in this round (system_design: IEC+2 lines 17/150,
  Test Suite+1 line 71, content.helpme-codesys.com+1 lines 75/560/1104,
  ebiltegia+2 lines 113/128, ebiltegia+1 line 456, cs.purdue.edu+1 lines
  276/856, developer.siemens.com+3 line 1189, CSRC+1 line 1350, IEC+1 lines
  1354/1960; main.md: cache.industry.siemens.com+5 line 29,
  blog.siemens.com+5 line 225, ttabvue.uspto.gov+1 line 474, TIAPortal+1
  line 330, Beremiz+2 line 334, OPC Foundation+1 line 205, iso.org+1
  line 456, doi.org bare line 97).

### L-03 — APPLIED (downgraded, not resolved)

- **Change:** `04-competitive-landscape.md`, PLCSIM Advanced row (line 44),
  design consequence: the chain claim "each Advanced version pairs with one
  TIA version: V2.0→V15 … V8.0→V21" is **deleted as a stated fact**. What
  remains: V8.0→V21 is corroborated by a primary Siemens source (ID 109997336);
  the earlier legs (V2.0→V15 … V7.0→V20) are **UNVERIFIED from a primary
  Siemens source** — the only pairing table found is the secondary linuxthai.org
  article, whose rows carry mixed source labels ("Manufacturer documentation"
  for V2.0→V15, "Secondary source" for V3.0→V16, …), and no earlier leg was
  verified against a Siemens primary source in this pass. The file now says
  "Do not cite the full chain as verified." `09-execution-backends.md`,
  category B row (line 57): same downgrade recorded in brief ("Pairing:
  V8.0→V21 corroborated by Siemens ID 109997336; earlier pairing legs
  UNVERIFIED from a primary Siemens source — see file 04"). File 15's summary
  index now lists the pairing legs under UNVERIFIED.
- **Source verified against:** Siemens page ID 109997336, found by search
  28 Nov 2026 (support.industry.siemens.com, "CPU firmware version 4.1 for the
  SIMATIC S7-1200 G2 controller generation"): "PLCSIM Advanced V8.0 Support
  S7-1200 G2 for simulation scenarios" and "The new firmware version of the
  SIMATIC S7-1200 G2 can only be programmed with the TIA Portal version V21
  (STEP 7 Basic STEP 7 Professional) and higher". Secondary pairing table:
  linuxthai.org, "Three PLCSIM Variants, Python and PID Limits — Which Should
  I Use?" (https://www.linuxthai.org/en/article/siemens-plcsim-variants-what-each-simulates),
  "each Advanced version pairs with a TIA version" table with per-row source
  labels. The V8.0→V21 leg is corroborated; the earlier legs are not presented
  as primary-sourced anywhere in v3.

### L-04 — APPLIED

- **Change:** `09-execution-backends.md`, category B row (line 57): simulated-CPU
  list expanded from "S7-1500 / ET 200SP / S7-1200 G2 (new in V8.0)" to the
  full six-family list matching file 04 — "S7-1500 / ET 200SP / ET 200pro /
  Drive Controller / Software-Open Controllers and the newly added S7-1200 G2
  (new in V8.0)".
- **Source verified against:** `04-competitive-landscape.md` PLCSIM row and the
  primary Siemens source behind it (download page ID 109990051, as verified in
  iteration-02: "S7-1500, ET 200SP, ET 200pro, SIMATIC Drive Controller,
  Software/Open Controllers, and the newly added S7-1200 G2").

### L-05 — APPLIED (one date verified, one downgraded)

- **Change:** `03-standards.md`:
  - IEC 62443-4-1 (table line 24; section lines 110–113): **exact day kept**
    (2018-01-15) — now verified from the IEC catalogue, with the citation
    changed from bare "IEC webstore" to the full catalogue URL
    https://webstore.iec.ch/en/publication/33615. File 11 line 53–55 carries
    the same citation.
  - IEC 61131-10 (table line 21; section lines 61–66): **downgraded to month
    precision, "2019-04"**. The exact day (24) is no longer stated as
    verified. The section notes that the IEC document itself gives "Edition
    1.0 2019-04", that AENOR's catalogue lists 2019-04-24 but that is a
    national-body mirror, not the IEC catalogue, and that 2019-04-24 must not
    be cited as an IEC-verified date.
- **Source verified against:** IEC webstore catalogue page for IEC 62443-4-1:2018
  (https://webstore.iec.ch/en/publication/33615, opened 28 Nov 2026):
  "Publication date 2018-01-15", "Edition 1.0". For IEC 61131-10: the IEC
  webstore catalogue page for that publication did not surface in three
  targeted searches (28 Nov 2026); the IEC document text itself (iTeh preview)
  gives only "Edition 1.0 2019-04"; AENOR (tienda.aenor.com) lists 2019-04-24
  in two separate crawls. Per the patch rule, the day was downgraded rather
  than left as a VERIFIED fact.

### L-06 — APPLIED

- **Change:** `11-security-and-safety-boundary.md`, ISO 10218-2 scope paragraph
  (lines 72–82): added a "Foundation paraphrase gap — RECORDED (v3)" note
  stating that the design's own §12.3 scope sentence (system_design.md line
  1413) reads "…maintenance and decommissioning of industrial robot
  applications and cells" and omits "disposal", while the ISO abstract includes
  "decommissioning and disposal"; the abstract governs, and the mismatch is a
  gap in the foundation's paraphrase, not in file 11.
- **Source verified against:** `system_design.md` line 1413, read directly
  ("ISO 10218-2:2025 addresses the integration, commissioning, operation,
  maintenance and decommissioning of industrial robot applications and cells."
  — no "disposal"); ISO abstract (iso.org/standard/73934.html) as re-verified
  in iteration-02: "the design, integration, commissioning, operation,
  maintenance, decommissioning and disposal".

### L-07 — APPLIED

- **Change:** `_review/iteration-01/patch-log.md`: the M-02 entry's "8,265 chars"
  corrected to "8,267" (line 70), with an erratum note added at the top of the
  file (lines 15–17) recording the correction and its date. No other number in
  that log was changed.
- **Source verified against:** `awk 'NR==476{print length}'` over
  `system_design.md` = 8267 (re-run 28 Nov 2026); files 06 and 15 already
  stated "~8,267-char" correctly.

## Other changes in v3 (consequential, no finding)

- `README.md`: status line updated v2 → v3 with a pointer to this patch log and
  the orphan-marker recount note. No other README content changed.
- `15-sources-and-provenance.md`: bare-domain list now states its sweep method
  (see M-01); the marker table now carries line numbers for every marker.

## Deferred

None. All 8 findings applied. No finding was deferred, including all 7 Lows.

## Verification notes for the iteration-03 reviewer

- Re-check the orphan-marker count independently: the v3 total is **17
  distinct strings**, not the 16 stated in iteration-02. The discrepancy is
  the `ebiltegia.mondragon.edu+2` / `+1` split (system_design lines 113, 128
  vs 456). All 17 strings with line numbers are in file 15's table.
- Re-check the bare-domain sweep: the method is stated in file 15. The two
  v3 additions are `ebiltegia.mondragon.edu` (system_design line 1655) and
  `portal.fis.tum.de` (main.md line 57). Note the sweep is line-based (a line
  that *is* a bare domain); bare domains embedded mid-sentence in prose were
  not swept.
- IEC 61131-10's exact day (24) is still open: AENOR lists 2019-04-24, but the
  IEC webstore catalogue page for that publication was not found in this round.
  If iteration-03 opens the IEC catalogue record, the month-precision date can
  be restored to the exact day with that citation.
- The PLCSIM pairing legs V2.0→V15 … V7.0→V20 remain UNVERIFIED from a primary
  Siemens source; the only table found is the secondary linuxthai.org article.
  The V8.0→V21 leg is corroborated by Siemens ID 109997336.
- Side observation, not a finding and not acted on — **RETRACTED 28 Nov 2026
  (iteration-03 M-02; see the erratum at the top of this log). Do not act on
  this observation.** The original text is kept verbatim below: the TUM
  research-portal record found during the L-05 searches
  (portal.fis.tum.de, "Standard-based formal validation of programmable logic
  controller programs", ICIT 2010) dates the TUM study to 2010, while main.md
  calls it "a 2014 study". The study remains UNVERIFIED as cited (file 05);
  the date question belongs to a future foundations-level check, not to this
  patch round.
