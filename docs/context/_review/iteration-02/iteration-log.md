# Workcell CI — docs/context/ v2 — Independent Review Iteration Log (iteration-02)

**Reviewer:** fresh independent reviewer (did not draft v1, did not patch v2)
**Date:** 28 Nov 2026
**Scope:** `~/workspace/workcell-ci/docs/context/` v2 (README.md + files 01–15,
2,615 lines, re-summed), `docs/foundations/system_design.md` (2,110 lines),
`docs/foundations/main.md` (518 lines), iteration-01 `findings.md` (17 findings)
and `patch-log.md`, plus primary sources online.
**Verdict: NOT READY**

## Files reviewed (16/16)

README.md, 01-product-and-users.md, 02-foundational-theory.md,
03-standards.md, 04-competitive-landscape.md, 05-research-library.md,
06-architecture-and-modules.md, 07-data-model-and-selection.md,
08-contracts-and-tests.md, 09-execution-backends.md, 10-evidence-and-ci.md,
11-security-and-safety-boundary.md, 12-cnc-machine-tending.md,
13-verification-and-benchmarks.md, 14-decisions-and-open-questions.md,
15-sources-and-provenance.md — read in full. Foundations read by targeted
grep + section reads (not re-read end to end; iteration-01 read them in full
and v2 did not change them).

## Iteration-01 re-check (17/17 checked)

| Finding | Result |
| --- | --- |
| H-01 SQLite | Fixed, re-verified from sqlite.org |
| M-01 4+8 | Fixed, re-counted §15.2 (7) |
| M-02 blob labels | Fixed, re-extracted blob (18 + 5) |
| M-03 URL/UTM count | Fixed, re-run grep (12 URLs, 11 UTM) |
| M-04 orphan markers | **Partially fixed** — framing + locations done; bare-domain list still omits one marker (new M-01) and double-counts one (new L-01) |
| M-05 §19/§20 mismatch | Fixed, verified against §§19–20 |
| M-06 IL attribution | Fixed, verified (zero "Instruction List" hits) |
| M-07 Dantas Zenodo | Fixed, re-verified from Zenodo records |
| M-08 OQ duplicates | Fixed, verified by grep (no stale refs) |
| M-09 PLCSIM V8.0 | Fixed, re-verified from Siemens 109990051 (see below); patcher's deviation from the reviewer is correct |
| M-10 TcUnit-Runner archived | Fixed, re-verified live on GitHub |
| L-01 SIMIT main.md §5 | Fixed, verified (main.md line 215) |
| L-02 ISO disposal | Fixed, re-verified from ISO abstract |
| L-03 PLCopen XML URL | Fixed; URL returns 200 |
| L-04 STAutoTester count | Fixed (downgraded to UNVERIFIED); count still unconfirmed after fresh searches |
| L-05 state count | Fixed, re-counted (7 entries, 6 distinct) |
| L-06 iec-checker version/fork | Fixed (unsourced specifics removed); releases page re-checked (4 untagged pre-releases) |

## M-09 flagged re-check (Siemens 109990051)

- Direct fetch of https://support.industry.siemens.com/cs/document/109990051/
  via browser.open failed with HTTP 403 (access denied) and was **not
  retried**, per the access-denial instruction (no repeat through another tool
  or endpoint).
- Verified instead from the search-indexed content of that exact page
  (support.industry.siemens.com, ID 109990051, crawled 13 days ago) plus
  corroborating Siemens page ID 109997336:
  - "newly added S7-1200 G2" — confirmed verbatim; six CPU families listed
    exactly as file 04 states.
  - "All article numbers of the S7-1200 G2 with firmware V4.1" and
    "Firmware version 1.0 … also supported" — confirmed.
  - "supports TIA Portal projects from versions V14 to V21 as well as CPU
    firmware levels V1.8 – V4.1" — confirmed; file 04's qualifier (project
    versions loadable, not paired TIA version) is the correct reading.
  - V8.0→V21 pairing corroborated by 109997336 (FW V4.1 only programmable
    with TIA V21) and TIA Test Suite V21 pages; the full chain V2.0→V15 …
    V7.0→V20 has no cited primary source (new Low L-03).

## URLs checked (with status)

Via curl HEAD/GET (Mozilla UA, follow redirects), 28 Nov 2026:

| URL | Status |
| --- | --- |
| https://arxiv.org/abs/2609.18994 | 200 |
| https://www.iso.org/standard/73934.html | 403 via curl (bot-block); read successfully via browser.open, scope text incl. disposal confirmed |
| https://www.plcopen.org/standards/logic/iec-61131-10/ | 200 |
| https://csrc.nist.gov/pubs/sp/800/82/r4/ipd | 200 |
| https://doi.org/10.6028/NIST.SP.800-82r3 | 200 |
| https://webstore.iec.ch/en/publication/68533 | 200 |
| https://help.plc.abb.com/AB270_en/_cds_project_export_import.html | 200 |
| https://iec-checker.github.io/docs/intro/ | 200 |
| https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ | 200 |
| https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf | 200 |
| https://www.nist.gov/publications/guide-operational-technology-ot-security | 200 |
| https://www.machinery-market.co.uk/news/35903/SYNERGI-Premier-automated-manufacturing-cell-at-Fanuc-Open-House | 200 |
| https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_f_test_manager.html | 200 |
| https://docs.tia.siemens.cloud/r/en-us/v20/tia-portal-test-suite/system-test/introduction-to-system-test | 200 |
| https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6290/Search-based%20Test%20Case%20Selection%20for%20PLC%20Systems%20using%20Functional%20Block%20Diagram%20Programs.pdf?isAllowed=n&sequence=1 | 200 (opened; ISSRE figure "FRTD first-order 08h 07m 44s 00h 44m 11s" found in text) |

Also opened live: https://github.com/TcUnit/TcUnit-Runner (archived status
confirmed), https://github.com/iec-checker/iec-checker/releases (4 untagged
pre-releases), https://zenodo.org/doi/10.5281/zenodo.23447432 (29 Oct 2026
notice verbatim). The §14.1 images.openai.com URL appears in the files only
as an ellipsis placeholder (`static-rsc-4/…?purpose=inline`) and was not
HEAD-checked as a literal URL; the full URL in system_design.md line 1547 was
HEAD-checked 200 in iteration-01.

Other primary-source checks via browser.search (28 Nov 2026): SQLite
chronology (3.54.1 / 3.53.6 / 3.51.3 / 3.51.2 dates); Rust 1.100.1 (27 Nov
2026); Zenodo v1.3.2 / v1.4.2 / v1.5.0 (117/186); Beremiz 1.6.2 (in existence
9 Nov 2026); OPC UA Robotics v1.02 (8 Sep 2025, remote operation added);
IEC 62443-4-1 Ed. 1.0 2018-01 (month only — exact day 15 unconfirmed);
Visual Components 5.0 FAQ ("Essentials no longer includes a OPC UA connector
in version 5.0 onward"); TIA Test Suite Arrange–Wait–Assert / .tst /
SaveToFile / LoadFromFile / HIL S7-1200+S7-1500; STAutoTester (no program
count found — only the different PLCAutoTester paper, 20 programs).

## Foundations spot-checks (grep, 28 Nov 2026)

- "Instruction List": 0 hits in either foundation file.
- §15.2 "I would also measure:" list: 7 items. §6.1 blob line 476: 8,267
  chars; §8.2 blob line 747: 8,153 chars; §8.2 blob labels match file 07's
  flow-order list verbatim.
- §6.2: 13 modules; §13.1: 11 crates; §7.1: 12 entities; §10.1: 12 operations
  + 8 capabilities; §11.1: 13 manifest fields; §14.2: 10 rows (IDLE twice);
  §9.3 undeclared signals confirmed; §5.1 "uncontrolled circumstances" is the
  design's wording (line 274).
- main.md §6 "Proposed 8–12 week engineering scope"; §8 five research
  questions + 7 metrics; §11 ST + Beremiz + CNC; §12 five go/no-go items +
  stop condition; §7 stack table; line 215 SIMIT "regression" wording;
  line 191 language list; line 155 "CellGuard identifies the tests…".
- §18 ADR table, §17 eight open decisions, §16 Gates 0–5 weeks, §20
  "engineering hypothesis worth investigating", §1 support-matrix promise,
  §6.3/§9.4 task sentences, §12.3 ISO scope sentence (omits "disposal",
  line 1413), §19 tables, §20 links 1–10 — all checked against files 01–15.
- Orphan-marker audit: all `+N` markers in both foundations re-grepped;
  file 15's table is complete for suffixed markers; bare-domain list is not
  (see findings M-01, L-01). Distinct marker strings total 16, not 15
  (see L-02).
- system_design.md distinct URLs re-counted: 12 (11 UTM + 1 non-UTM image URL).
- Context totals re-summed: 2,615 lines; UNVERIFIED occurrences: 30.

## Counts by severity

- Critical: 0
- High: 0
- Medium: 1 (M-01: file 15 bare-domain list omits bare `ebiltegia.mondragon.edu`, system_design line 1655 — M-04 fix incomplete)
- Low: 7 (L-01 main.md `iso.org` double-count; L-02 "15 markers" is a row
  count, distinct strings = 16; L-03 PLCSIM pairing chain uncited; L-04 file
  09 CPU list abbreviated vs file 04; L-05 exact days IEC 62443-4-1
  2018-01-15 / IEC 61131-10 2019-04-24 on month-level evidence only; L-06
  system_design §12.3 scope sentence omits "disposal", unflagged; L-07
  patch-log M-02 erratum "8,265 chars" vs actual 8,267)
- **Total: 8**

## Verdict: NOT READY

Reasoning: no Critical or High findings, and the highest-risk item (M-09,
PLCSIM V8.0 / S7-1200 G2) verified correct from the primary Siemens source —
the patcher's deviation from iteration-01's "secondary-only" note was right.
But the verdict is NOT READY under a strict standard because the one Medium
sits in file 15, the audit-trail file whose job is completeness: the M-04
bare-domain inventory the patch claims is "completed" still omits a marker,
and the same patch introduced a new double-count error (L-01) into that list.
An inventory that claims completeness while still being incomplete will
mislead the OQ-34 bibliography repair. The seven Lows are individually minor,
but three of them (L-01, L-02, L-07) are further count/provenance errors in
the same audit record. Fix M-01 (with a fresh full bare-domain sweep, not a
patch from the old list), L-01, and L-02, and the directory should be
re-reviewable as READY; L-03–L-07 are small, well-specified corrections that
can ride along.

## Open items / limitations of this round

- Siemens 109990051 could not be fetched directly (HTTP 403); verified via
  its search-indexed content + corroborating Siemens page 109997336. If the
  page content changes, re-check the V8.0 row.
- IEC 62443-4-1 exact day (15) and IEC 61131-10 exact day (24) remain
  month-level only after two rounds (L-05).
- STAutoTester program count remains UNVERIFIED (correctly labelled so).
- Items listed as "Not re-verified this round" in findings.md (six theory
  papers, Ovatman, PyLC+, ESBMC-PLC, ABB quotes, CODESYS Test Manager
  versions, PLCverif, iec-checker capabilities, IEC 61131-3 Ed. 4 date, NIST
  dates) were verified by iteration-01 and unchanged in v2.
