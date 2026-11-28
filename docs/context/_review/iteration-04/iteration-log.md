# Iteration-04 log — docs/context v4 independent review

- **Date:** 28 Nov 2026
- **Reviewer:** fresh independent reviewer (did not draft v1 or patch v2/v3/v4)
- **Verdict: NOT READY** — 0 Critical, 0 High, 2 Medium, 2 Low. The 2 Mediums are
  errors in the iteration-03 review record (per-file table; DOI-resolution
  table); they must be corrected by erratum before the review record can be
  relied on. v4 content itself carries only 1 Low finding (Dantas v1.5.2
  omission, file 05).

## Files reviewed

### Context (all 16, v4 as patched — 2,679 lines total, `wc -l`)

| File | Lines | What was checked |
| --- | --- | --- |
| README.md | 124 | Status block, count claims, historical notes, OQ-29 note |
| 01-product-and-users.md | 202 | Mission, scope A–E, exclusions, first-milestone criteria, Name section, OQ-01–OQ-05, iteration-03 M-01 patch |
| 02-foundational-theory.md | 173 | §5 trace, §7 graph, §8 analysis, DOIs (Weiser, Rothermel, Ramadge–Wonham, Murata, Alur & Dill, Lamport) |
| 03-standards.md | 164 | IEC/ISO/OPC/NIST dates and editions, IL deprecation, OQ-08–OQ-13 |
| 04-competitive-landscape.md | 97 | Tool table, SIMIT/iPhysics/Visual Components, PLCSIM chain, TIA Test Suite `.tst`/Openness detail, iteration-03 L-01 patch |
| 05-research-library.md | 158 | TUM/LLM studies, Zenodo versions (incl. v1.5.2), ISSRE, STAutoTester, PyLC/PyLC+, iteration-03 M-02 patch |
| 06-architecture-and-modules.md | 223 | Diagram reconstruction, module/crate lists, blob §6.1 check |
| 07-data-model-and-selection.md | 219 | Flowchart reconstruction, blob §8.2 check |
| 08-contracts-and-tests.md | 208 | ABB quotes, contract sketch trace, OQ-29 |
| 09-execution-backends.md | 124 | Category A/B/C lists, PLCSIM families, Beremiz versions |
| 10-evidence-and-ci.md | 145 | Evidence bundle, trace example |
| 11-security-and-safety-boundary.md | 116 | §12.1/12.2/12.3, ISO 10218-2 scope gap note |
| 12-cnc-machine-tending.md | 156 | CNC scope, OQ-29 note |
| 13-verification-and-benchmarks.md | 164 | Comparison groups, corpus requirements, benchmark targets |
| 14-decisions-and-open-questions.md | 193 | OQ-01–OQ-35 register, traces, iteration-03 L-02 patch |
| 15-sources-and-provenance.md | 213 | Orphan-marker table (17 rows), bare-domain list, summary index, OQ-34/OQ-35 |
| **Total** | **2,679** | |

### Foundations (read in full)

| File | Lines |
| --- | --- |
| `docs/foundations/system_design.md` | 2,110 |
| `docs/foundations/main.md` | 518 |
| **Total** | **2,628** (matches README's "2,628 lines of foundations") |

### Iteration-03 records (read in full)

- `_review/iteration-03/findings.md` — all 4 findings re-checked against v4
  (M-01, M-02, L-01, L-02: all FIXED as claimed; see findings.md §1)
- `_review/iteration-03/patch-log.md` — patch claims re-checked
- `_review/iteration-03/iteration-log.md` — per-file table, DOI-resolution
  table, and counts re-verified; 3 errors found (findings M-01, M-02, L-02)
- `_review/iteration-02/patch-log.md` — M-02 erratum note and RETRACTED marker
  verified present (lines 22, 210)

## Counts

| Severity | Count |
| --- | --- |
| Critical | 0 |
| High | 0 |
| Medium | 2 |
| Low | 2 |
| **Total** | **4** |

## Counts re-verified this round

| Item | Claimed (v4) | Re-verified |
| --- | --- | --- |
| Context lines (README + 01–15) | 2,679 | **2,679** (`wc -l`) |
| Foundations lines | 2,628 | **2,628** (2,110 + 518) |
| UNVERIFIED occurrences | 33 | **33** (`grep -rho \| wc -l`; per-file: README 3, 01: 2, 03: 2, 04: 4, 05: 8, 06: 1, 08: 1, 09: 1, 12: 2, 14: 3, 15: 6) |
| Orphan markers | 17 distinct strings / 17 rows | **17 / 17** (system_design 9, main.md 8, plus bare `doi.org` main.md line 97, indented; line numbers in file 15's table match grep) |
| Bare domains | 5 (system_design) / 6 (main.md) | **5 / 6** (re-ran the sweep: system_design `arxiv.org` 140/1708/1753, `iso.org` 1415/1964, `IEC` 1968, `library.e.abb.com` 1007, `ebiltegia.mondragon.edu` 1655; main.md `portal.fis.tum.de` 57, `ebiltegia.mondragon.edu` 79, `arxiv.org` 93, `plcopen.org` 197, `help.plc.abb.com` 201, `IEC` 193; `doi.org` line 97 tabulated in the marker table, not the bare-domain list) |
| Blob lengths | 8,267 / 8,153 | **8,267 (§6.1, line 476) / 8,153 (§8.2, line 747)** — note: iteration-03 log mislabels these "(§8.2, §9.1)"; see finding L-02 |
| OQ register | OQ-01–OQ-35, 35 rows | **35 rows** (file 14 lines 148–182); every OQ mention across files 01–15 grepped; OQ-29's 9 mentions are the current door-signal question plus clearly-labelled historical "former OQ-29" references; OQ-36 appears once, historically (file 14 line 142) |
| system_design URLs | 12 distinct | **12 distinct**, 11 carrying `?utm_source=chatgpt.com`; the 12th is the §14.1 `images.openai.com/...?purpose=inline` URL (no UTM) |
| §20 link list | 10 URLs | **10** |

## URLs checked (curl HEAD -L, 28 Nov 2026, unless noted)

19 of 20 returned 200. Only the ISO 10218-2 page returned 403 via curl
(bot-block); it was read successfully via `browser.open`.

| URL | Status | Note |
| --- | --- | --- |
| https://webstore.iec.ch/en/publication/68533 (IEC 61131-3:2025) | 200 | Ed. 4.0, published 2025-05-22; abstract confirms ST + LD + FBD suite plus SFC; IL absent |
| https://webstore.iec.ch/en/publication/33615 (IEC 62443-4-1:2018) | 200 | Ed. 1.0, published 2018-01-15 |
| https://plcopen.org/iec-61131-10 (PLCopen XML) | 200 | IEC 61131-10:2019 page |
| https://csrc.nist.gov/pubs/sp/800/82/ipd (NIST Rev. 4 IPD) | 200 | Date Published 21 Sep 2026; comment period open through 30 Nov 2026 |
| https://doi.org/10.6028/NIST.SP.800-82r3 | 200 | NIST Rev. 3 |
| https://arxiv.org/abs/2609.18994 (Dantas et al.) | 200 | Submitted 17 Jul 2026; "50 programs in 83 variants" |
| https://help.plc.abb.com/AB270_en/_cds_project_export_import.html | 200 | CODESYS PLCopen XML quote verbatim ("100% compatibility is thus not guaranteed") |
| nist.gov OT security guide (SP 800-82) | 200 | — |
| cs.purdue.edu Rothermel PDF | 200 | Rothermel & Harrold 1997 |
| docs.tia.siemens.cloud system-test intro | 200 | System test = Arrange–Wait–Assert via OPC UA; HIL/SIL |
| content.helpme-codesys.com Test Manager | 200 | Requirements verbatim (V3.5 SP19 Patch 3+, Test Manager 5.2.0.0+, `--noUI` needs SP22+) |
| plcverif-oss.gitlab.io userdocs | 200 | PLCverif docs |
| iec-checker.github.io docs/intro | 200 | 28 built-in detectors (26 PLCopen + 2 general) |
| machinery-market.co.uk SYNERGI article | 200 | — |
| ebiltegia.mondragon.edu ISSRE 2023 PDF | 200 | Downloaded (765 KB), text extracted: 08h 07m 44s → 00h 44m 11s; pp. 228–239; f7 = CCC+FDC+TET |
| https://zenodo.org/records/24496492 (Dantas v1.5.0) | 200 | 117 benchmarks / 186 variants; change notes confirm 58 LLM benchmarks removed, v1.3.0 benchmarks unchanged |
| https://zenodo.org/records/23848846 (Dantas v1.3.2) | 200 | 117 / 186 |
| https://api.openalex.org/works/doi:10.1109/IECON.2014.7048875 (Ulewicz et al. 2014) | 200 | Abstract read this round; see findings.md §3 |
| §14.1 `images.openai.com` full URL | 200 | — |
| https://www.iso.org/standard/73934.html (ISO 10218-2:2025) | **403 via curl** | Bot-block; page read via `browser.open` — 2nd ed., published 5 Feb 2025; scope incl. "decommissioning and disposal" confirmed |

Not HEAD-checked: `http://opcfoundation.org/UA/Robotics/` — a namespace URI,
not a document URL. (OPC UA Robotics v1.02, published 2025-09-08, confirmed
from OPC Foundation reference material via search.)

### DOI resolutions (curl -I -L, 28 Nov 2026)

Context-file DOIs — all resolve correctly:

| DOI | Status | Paper |
| --- | --- | --- |
| 10.1109/compsac65507.2025.00085 | 202 | PyLC+ (COMPSAC 2025) |
| 10.1109/5.24143 | 202 | Murata (1989) |
| 10.1145/248233.248262 | 403 | Rothermel & Harrold 1997 (ACM bot-block) |
| 10.1137/0325013 | 403 | Ramadge & Wonham (SIAM bot-block; Crossref confirms identity) |
| 10.1145/177492.177726 | 403 | Lamport (ACM bot-block) |
| 10.1109/ISSRE59848.2023.00040 | 202 | ISSRE 2023 (IEEE doc 10301223) |
| 10.1109/TSE.1984.5010248 | 202 | Weiser (1984) |
| 10.1016/0304-3975(94)90010-8 | 200 | Alur & Dill (1994) |
| 10.1016/j.scico.2021.102608 | 200 | STAutoTester |
| 10.1007/s10270-014-0448-7 | 200 | Ovatman et al. |
| 10.6028/NIST.SP.800-82r3 | 200 | NIST Rev. 3 |

DOIs listed in the iteration-03 log's DOI table — **not** the context-file DOIs;
re-checked 28 Nov 2026 (see finding M-02): 10.1007/s10664-025-10735-5 → 404;
10.1145/3670796 → 404; 10.1109/TSE.2007.4 → resolves to a 2007 TSE article,
not Rothermel 1997; 10.1137/0910011 → Crossref: Gilquin 1989, not
Ramadge–Wonham; 10.1145/800178.810033 → 404; 10.1109/ISSRE59611.2023.00019 →
404.

### Zenodo versions (Dantas suite, Zenodo API, 28 Nov 2026)

| Version | Published | Benchmarks / variants | Record |
| --- | --- | --- | --- |
| v1.2.0 | 18 Oct 2026 | 175 / 302 (58 LLM-generated) | 23447432; notice "Please cite v1.3.0" |
| v1.3.0 | 29 Oct 2026 | 117 / 186 | 23762691; DOI 10.5281/zenodo.23762691 |
| v1.3.2 | 1 Nov 2026 | 117 / 186 | 23848846 |
| v1.4.2 | 24 Nov 2026 | 117 / 186 | 24494616 |
| v1.5.0 | 24 Nov 2026 | 117 / 186 | 24496492 |
| **v1.5.2** | **27 Nov 2026** | **117 / 186** | **24573176; DOI 10.5281/zenodo.24573176 — omitted from file 05; see finding L-01** |
| v1.5.0 (second record) | 27 Nov 2026 | — | 24573144 |

## External facts verified this round (primary sources, 28 Nov 2026)

- **ISSRE 2023 paper text** (ebiltegia PDF, 765 KB, pdftotext): "08h 07m 44s" →
  "00h 44m 11s"; "from 8 hours and 7 minutes to 44 minutes in the FRTD case";
  f7 = combination of CCC, FDC, and TET; f4 = CCC+TET; citation Ugarte
  Querejeta et al., ISSRE 2023, Florence, Italy, pp. 228–239, DOI
  10.1109/ISSRE59848.2023.00040 (confirmed in PDF header).
- **Dantas arXiv:2609.18994**: submitted 17 Jul 2026; Dantas/Cordeiro/Junior;
  "50 programs in 83 variants"; "front-ends accept different serializations,
  and timer semantics vary".
- **ESBMC-PLC arXiv:2606.15461v2**: submitted 13 Jun 2026, revised 28 Oct 2026;
  "241 labeled LD variants... returns no wrong verdict... proves 127 variants
  safe"; explicit subset, rejects outside subset.
- **IEC 61131-3:2025**: Ed. 4.0, published 2025-05-22; IL deprecated Ed. 3
  (2013), removed Ed. 4 (2025) — confirmed via IEC webstore + secondary
  summaries; file 03 correctly labels this a secondary-source fact.
- **IEC 61131-10:2019**: Ed. 1.0 2019-04 (iTeh preview "Edition 1.0 2019-04");
  EN adoption July 2019, CENELEC approved 2019-05-29. The exact day
  2019-04-24 remains unconfirmed from the IEC catalogue; file 03's month
  precision remains correct.
- **IEC 62443-4-1:2018**: Ed. 1.0, published 2018-01-15 (IEC webstore).
- **ISO 10218-2:2025**: 2nd ed., published 5 Feb 2025; abstract scope "design,
  integration, commissioning, operation, maintenance, decommissioning and
  disposal".
- **OPC UA Robotics v1.02 (OPC 40010-1)**: published 2025-09-08; namespace
  `http://opcfoundation.org/UA/Robotics/`; NamespacePublicationDate 2025-09-08;
  remote operation confirmed (state machines for upload/download/load/unload/
  start/stop of robot programs).
- **NIST SP 800-82 Rev. 4 IPD**: Date Published 21 Sep 2026; comment period
  open through 30 Nov 2026.
- **Rust**: 1.100.1 released 27 Nov 2026; 1.100.0 12 Nov 2026.
- **SQLite**: 3.54.1 released 2026-10-16; 3.53.6 released 2026-11-13;
  3.51.3 2026-03-13; 3.51.2 2026-01-09.
- **Beremiz**: v1.6.2 GitHub release published 2026-11-08T21:46:16Z ("1.6.2 -
  Bugfix release", tag v1.6.2); v1.6.1 published 2026-10-31T08:32:38Z. File
  04/09's "v1.6.2 released 08 Nov 2026 (v1.6.1 31 Oct)" now directly confirmed
  from GitHub.
- **Siemens PLCSIM Advanced V8.0**: six CPU families S7-1500 / ET 200SP /
  ET 200pro / Drive Controller / Software-Open Controllers / newly added
  S7-1200 G2; S7-1200 G2 firmware V4.1, V1.0 also supported; "supports TIA
  Portal projects from versions V14 to V21 as well as CPU firmware levels
  V1.8 – V4.1". File 04's qualifier (V14–V21 is loadable project range, not
  the paired TIA version) is correct; earlier pairing legs V2.0→V15 …
  V7.0→V20 remain UNVERIFIED from a primary Siemens source (only pairing
  table is the linuxthai.org secondary article, which itself labels
  V8.0→V21 "Secondary source").
- **TIA Portal Test Suite**: system test = Arrange–Wait–Assert via OPC UA;
  application test = Arrange–Act–Assert (AAA) with PLCSIM Advanced; HIL
  S7-1200/S7-1500, SIL with PLCSIM Advanced. Import/export of system test
  cases via Openness `SaveToFile()` / `LoadFromFile()`, `.tst` file extension
  (Siemens docs, re-checked this round) — file 04's row is verbatim correct;
  application test sets use `.TTST`. File 04's precision note (do not attribute
  AAA to system test) is exactly right.
- **CODESYS Test Manager**: requirements verified verbatim from CODESYS help
  (`_tm_command_line_noui.html`): "CODESYS V3.5 SP19 Patch 3 or newer",
  "CODESYS Test Manager 5.2.0.0 or newer", "`--noUI`... requires CODESYS
  V3.5 SP22 or newer", only with new `--runtest` CLI syntax. Basics page
  confirms unit/integration/system tests, HTML reports, CLI/CI integration.
- **CODESYS PLCopen XML quote**: fetched
  `help.plc.abb.com/AB270_en/_cds_project_export_import.html` — "PLCopen XML
  defines a subset of the elements known in CODESYS. 100% compatibility is
  thus not guaranteed." verbatim.
- **ABB manual** (3HAC046417-001, "RAPID development guidelines for handling
  applications", published 2013-02-01; PDF downloaded 1.5 MB): p. 15 — 'a
  "High active handshake" must always be used'; "A non-existent OK signal is
  not to be evaluated automatically as an OK indication, since on account of
  wire breakage or defective sensors..."; "When communicating with a PLC, only
  the edge of a signal from the PLC must be evaluated... Sending pulse signals
  is not permissible." All file 08 quotes verified verbatim.
- **TcUnit-Runner archived**: corroborated — 2026 guide states "the companion
  TcUnit-Runner for Jenkins is archived"; TcUnit 1.3 released Dec 2023; TcUnit
  is MIT-licensed xUnit for TwinCAT 3 (FB_TestSuite).
- **Visual Components 5.0**: vendor FAQ verbatim — "Essentials no longer
  includes a OPC UA connector in version 5.0 onward"; new robot/PLC connectors
  in Premium / Premium OLP.
- **iPhysics** (machineering.com): virtual commissioning; OPC UA interface;
  PROFINET / Ethernet/IP / EtherCAT / ADS / REST; controllers Siemens,
  Rockwell, Schneider, B&R, Beckhoff, Bosch Rexroth, Bachmann; robot links
  incl. KUKA OfficeLite, Fanuc Roboguide, ABB RobotStudio.
- **PLCverif**: "first released internally for CERN usage in 2019, is now
  available to anyone since September 2020 via an open source licence"
  (arXiv paper + ICALEPCS paper).
- **iec-checker**: docs intro — "28 built-in detectors out of the box: 26
  PLCOpen Guideline checks... plus 2 general correctness checks"; ST / PLCopen
  XML / SEL XML; JSON output. (Reconciles file 04's "26 PLCopen guidelines"
  with iteration-03's "28-detector" note — both correct, different counts.)
- **PyLC** (Salari et al., SAC'23, Tallinn, 27–31 Mar 2023): FBD+ST to Python
  framework, Pynguin test generation. **PyLC+**: COMPSAC 2025 (49th IEEE
  COMPSAC), July 2025, DOI 10.1109/compsac65507.2025.00085 (resolves 202);
  stateful FBs, train-control evaluation per main.md §2.
- **CODESYS IL "obsolete"** (file 03): corroborated by secondary sources
  (plcprogramming.io review 20 Nov 2026: "Instruction List (IL) is marked
  obsolete and is no longer maintained"; CODESYS Store page states IL "was
  marked as obsolete by PLCopen" and "is therefore no longer maintained").
  File 03 correctly labels this a secondary-source claim.
- **Ulewicz et al. 2014 abstract** (OpenAlex, 200): see findings.md §3 —
  candidate identification corroborated at abstract level; full paper text
  still not read; file 05's UNVERIFIED-as-cited verdict still stands.

## Items deliberately not re-opened

Per iteration-03's record and the task's scope: theory-paper details beyond DOI
resolution (verified from PDFs in iteration-01); the Siemens/CODESYS task
sentences (§6.3/§9.4) remain correctly labelled UNVERIFIED; STAutoTester
program count remains UNVERIFIED (file 05 correctly says so); SIMIT "regression
workflows" as a named capability remains not found (file 04 correctly PARTIALLY
VERIFIED); the TUM 2014 / LLM 2024 studies remain UNVERIFIED as cited in
main.md (TUM half now has an abstract-corroborated candidate identification —
see findings.md §3; LLM 2024 study still unlocated).

## Method notes

- No context file, foundations file, or earlier iteration record was edited.
  Corrections to review records are filed as findings/errata in iteration-04,
  never by rewriting a review record.
- The v4 patcher's headline counts (context 2,664 → 2,679, +15; UNVERIFIED 33
  unchanged; markers 17/17; bare domains 5/6) — headline total and
  UNVERIFIED/marker/bare-domain counts re-verified this round; the per-file
  +2/+6/+7 split could not be independently re-derived without the v3 files
  and was not falsified.
- "Instruction List" / "instruction list": zero hits in either foundation file
  (file 03's claim verified).
- No "file 09" string occurs anywhere in files 01–15 (cross-references use
  § numbers; not a finding).
- FlexCore template paths cited by README/file 15 exist:
  `~/workspace/energy-flexcore/ledger/README.md` and
  `~/workspace/energy-flexcore/AGENTS.md`.
