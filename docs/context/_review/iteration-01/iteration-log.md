# Workcell CI — docs/context/ v1 — Independent Review Iteration Log

**Iteration:** 01
**Reviewer:** fresh independent reviewer (did not draft v1)
**Date:** 28 Nov 2026
**Verdict: NOT READY**

## Files reviewed (in full)

### Context v1 — all 16 files (2,561 lines total)

| File | Lines | Reviewed |
| --- | --- | --- |
| README.md | — | Yes |
| 01-product-and-users.md | — | Yes |
| 02-foundational-theory.md | — | Yes |
| 03-standards.md | — | Yes |
| 04-competitive-landscape.md | — | Yes |
| 05-research-library.md | — | Yes |
| 06-architecture-and-modules.md | — | Yes |
| 07-data-model-and-selection.md | — | Yes |
| 08-contracts-and-tests.md | — | Yes |
| 09-execution-backends.md | — | Yes |
| 10-evidence-and-ci.md | — | Yes |
| 11-security-and-safety-boundary.md | — | Yes |
| 12-cnc-machine-tending.md | — | Yes |
| 13-verification-and-benchmarks.md | — | Yes |
| 14-decisions-and-open-questions.md | — | Yes |
| 15-sources-and-provenance.md | — | Yes |

### Foundations (read in full, used as the trace authority)

- `docs/foundations/system_design.md` — 2,110 lines, §§1–20
- `docs/foundations/main.md` — 518 lines

### Mechanical checks run

- URL extraction + HEAD/GET status for every URL in v1 and in the foundations'
  §20 list (see URL table below).
- `grep` counts: orphan-marker occurrences in both foundations; bare-domain
  occurrences; §15.2 "also measure" list items; §6.1 blob label strings;
  distinct URLs in system_design.md; "Instruction List" occurrences in both
  foundations (zero); "regression" occurrences in both foundations.
- Blob sizes: §6.1 line 476 = 8,267 chars; §8.2 line 747 = 8,153 chars.
- Duplicate-OQ scan across files 02/07/08/11/12/14.

## URLs checked (with status)

Method: `curl -I` (HEAD, following redirects, browser user-agent) for status;
`browser.open` (GET) where HEAD was inconclusive or content had to be read.
A 403 from a HEAD request on a publisher site (ACM, SIAM, ISO, Zenodo) is a
bot-block, not a broken link — each such DOI/URL was confirmed by GET or by
the source's own cross-reference where noted. "200" = resolves.

### URLs appearing in v1 (16 unique http(s) URLs)

| URL | Status | Note |
| --- | --- | --- |
| https://arxiv.org/abs/2609.18994 | 200 | Dantas et al. 2026 |
| https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_f_test_manager.html | 200 | Also opened the linked `--noUI` page (`_tm_command_line_noui.html`) — content read, version requirements verified verbatim |
| https://csrc.nist.gov/pubs/sp/800/82/r4/ipd | 200 | NIST SP 800-82 Rev 4 IPD |
| https://docs.tia.siemens.cloud/r/en-us/v20/tia-portal-test-suite/system-test/introduction-to-system-test | 200 | Siemens TIA system tests (Arrange–Wait–Assert, HIL/SIL) |
| https://doi.org/10.6028/NIST.SP.800-82r3 | HEAD 404 / **GET 200** | HEAD 404 is a doi.org HEAD artifact; browser.open GET returned the full Rev 3 text (Sep 2023). DOI is correct. |
| https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6290/… (ISSRE 2023 PDF) | 200 | Full text opened and searched within |
| https://help.plc.abb.com | 200 | Bare domain resolves; the PLCopen XML quote's actual page is `…/AB270_en/_cds_project_export_import.html` (see L-03) |
| https://iec-checker.github.io/docs/intro/ | 200 | Capability claims verified from this page |
| https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ | 200 | |
| https://webstore.iec.ch/en/publication/68533 | 200 | IEC 61131-3 Ed 4 |
| https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf | 200 | Full text opened; searched for "uncontrolled" — **no match** (paraphrase claim verified) |
| https://www.iso.org/standard/73934.html | HEAD 403 / **GET 200** | HEAD 403 is ISO bot-blocking; browser.open GET returned the full abstract (scope incl. disposal). |
| https://www.machinery-market.co.uk/news/35903/SYNERGI-Premier-automated-manufacturing-cell-at-Fanuc-Open-House | 200 | |
| https://www.nist.gov/publications/guide-operational-technology-ot-security | 200 | |
| https://www.plcopen.org/standards/logic/iec-61131-10/ | 200 | IEC 61131-10 |
| http://opcfoundation.org/UA/Robotics/ (and https variant) | 200 / 200 | OPC UA Robotics namespace URI (http is the canonical namespace string) |

### DOIs cited in v1 (bare `10.…` identifiers — resolution checked)

| DOI | Status | Note |
| --- | --- | --- |
| 10.1109/TSE.1984.5010248 (Weiser 1984) | 202 | Resolves |
| 10.1145/248233.248262 (Rothermel & Harrold 1997) | 403 | ACM bot-block on HEAD; paper text verified directly from the Purdue PDF (TOSEM 6(2):173–210) |
| 10.1137/0325013 (Ramadge & Wonham 1987) | 403 | SIAM bot-block on HEAD; citation details standard |
| 10.1109/5.24143 (Murata 1989) | 202 | Resolves |
| 10.1016/0304-3975(94)90010-8 (Alur & Dill 1994) | 200 | Resolves |
| 10.1145/177492.177726 (Lamport 1994) | 403 | ACM bot-block on HEAD; citation details standard |
| 10.1109/ISSRE59848.2023.00040 (ISSRE 2023) | 202 | Resolves; paper text verified from the ebiltegia PDF |
| 10.1109/compsac65507.2025.00085 (PyLC+ 2025) | 202 | Resolves |
| 10.1016/j.scico.2021.102608 (STAutoTester 2021) | 200 | Resolves; **content fetch failed** and the "21 programs" count could not be confirmed elsewhere (see L-04) |
| 10.1007/s10270-014-0448-7 (Ovatman 2016) | 200 | Resolves |
| 10.5281/zenodo.23447432 (Dantas v1.2.0) | 403 via doi.org HEAD; **record opened 200** via zenodo.org | Zenodo bot-blocks doi.org HEAD; the record itself was read (incl. the 29 Oct 2026 notice — see M-07) |
| 10.5281/zenodo.23762691 (Dantas v1.3.0) | 403 | Zenodo bot-block; **do not re-fetch this URL** (HTTP 403 on 28 Nov 2026, both via doi.org and direct). Existence confirmed by the v1.2.0 record's own notice citing this DOI. |

### Foundations §20 list (12 distinct URLs — all resolve)

11 carry `?utm_source=chatgpt.com` (arXiv 2609.18994; CODESYS Test Manager help;
TIA system-test docs; ebiltegia ISSRE PDF; iec-checker docs; PLCverif docs;
Purdue Rothermel PDF; ISO 73934; machinery-market; NIST OT security page;
PLCopen IEC 61131-10 page) — each resolves 200 via its clean form above.
The 12th, the §14.1 image URL
`https://images.openai.com/static-rsc-4/…?purpose=inline`, carries **no UTM**
and returns **200**. (This is M-03: file 15's "all 11 URLs" is wrong as a total.)

### Other pages opened / searched for content verification

| Source | Result |
| --- | --- |
| github.com/Beremiz/beremiz/releases | Opened — v1.6.2 released 08 Nov 2026, v1.6.1 31 Oct 2026 (file 04/09 correct) |
| github.com/TcUnit/TcUnit-Runner | Opened — **Public archive, "Archived: Yes"**, README "# Archived" (see M-10) |
| github.com/iec-checker/iec-checker/releases | Opened — pre-releases shown without visible version tags in extraction; v0.4 not confirmed (see L-06) |
| ABB manual 3HAC046417-001 (library.e.abb.com) | Opened, searched within — handshake quotes exact, p. 15 |
| Zenodo v1.2.0 record | Opened — 29 Oct 2026 notice (58 LLM-generated benchmarks; "cite v1.3.0, not this release"); v1.4.2 record found in search (24 Nov 2026, 117/186) |
| Siemens PLCSIM Advanced compatibility docs + V8.0 Update 1 (support.industry.siemens.com 109997448) | Searched/opened — version pairing V8.0→V21; no S7-1200 mention (see M-09) |
| Siemens SIMIT material (case study, overview, press) | Searched — no "regression workflows" named capability (file 04's NOT-found verdict stands; main.md §5 instance unflagged — L-01) |
| IEC 61131-10 / IEC 62443-4-1 / ISO 10218-2 edition dates | Searched — Ed 1.0 2019-04 / Ed 1.0 2018-01 / 2nd ed. 5 Feb 2025 confirmed (exact days 24 / 15 not independently re-confirmed) |
| CODESYS Store / help (Test Manager CLI) | Opened `_tm_command_line_noui.html` — SP19 Patch 3 / 5.2.0.0 / SP22 `--noUI` verified verbatim |

### Checks that could not be completed

- **Zenodo v1.3.0 DOI** (`https://zenodo.org/doi/10.5281/zenodo.23762691`):
  HTTP 403 on 28 Nov 2026 — **not retried** per the earlier block. Existence
  confirmed only via the v1.2.0 record's notice.
- **STAutoTester "21 programs"**: DOI content fetch failed; targeted searches
  returned only the different PLCAutoTester paper (20 programs). Count remains
  unverified (L-04).
- **iec-checker v0.4 / Fortiphyd fork**: no confirming source found (L-06).
- **IEC 61131-10 (2019-04-24) and IEC 62443-4-1 (2018-01-15) exact days**:
  month confirmed; the specific day was not independently re-confirmed from a
  primary source. Not recorded as a finding (nothing contradicts them).

## Findings by severity

| Severity | Count | IDs |
| --- | --- | --- |
| Critical | 0 | — |
| High | 1 | H-01 (SQLite 3.51.3 "DRAFT only" — actually released 2026-03-13; pin stale) |
| Medium | 10 | M-01 (§15.2 4+8 miscount) · M-02 (§6.1 blob 18 vs ~23 node labels) · M-03 ("all 11 URLs carry UTM" — 12 URLs, 11 UTM) · M-04 (orphan-marker inventory misframed/incomplete) · M-05 (§19/§20 mismatch list incomplete) · M-06 (IL-removed misattributed to foundations) · M-07 (Dantas Zenodo notice + newer versions omitted) · M-08 (duplicate OQs OQ-21/OQ-29) · M-09 (PLCSIM V8.0 "TIA V14–V21" wrong; S7-1200 G2 secondary-only) · M-10 (TcUnit-Runner archived status omitted) |
| Low | 6 | L-01 (main.md §5 SIMIT "regression" unflagged) · L-02 (ISO 10218-2 scope: disposal omitted in file 11) · L-03 (PLCopen XML quote citation is a bare domain) · L-04 (STAutoTester "21 programs" unverified) · L-05 (§5.2 "(6 states)" wording) · L-06 (iec-checker v0.4 / Fortiphyd fork still unconfirmed) |
| **Total** | **17** | |

Full detail for every finding is in `findings.md` in this directory.

## Trace spot-checks

Sampled "Traces to" / section references were checked against the foundations
during the full reads; the following traces **fail** and are findings above:

- File 03's "design and main.md state … IL removed" trace fails (M-06) —
  neither foundation mentions IL.
- File 15's §19/§20 mismatch trace is incomplete (M-05).
- File 13/14's §15.2 metric-count trace is wrong by one (M-01).

All other sampled traces resolved (e.g. file 10's §16 Gate 5 audits, file 09's
§17 spikes, file 13's main.md §12 go/no-go, file 02's §5.1–§5.5 theory
sections, file 08's §14.2 handshake, file 12's §5.2/§9.1/§14.2 state-machine
models).

## Verdict: NOT READY

One High finding (a released version presented as DRAFT-only, with a stale pin)
plus ten Medium findings (three count errors, two inventory gaps, a
misattribution, a stale version warning, duplicate open questions, a wrong
compatibility range marked VERIFIED, and an omitted archived-status for a CI
dependency) mean v1 cannot be accepted as-is. The fixes are all bounded
corrections to specific lines — no structural rework is needed — but they must
be made and re-verified (notably the SQLite re-pin, the PLCSIM rewording, and
the file 15 inventory recount) before a READY verdict.

No v1 files were edited, no foundations were edited, no ledger/code/commits
were made. Findings only, as tasked.
