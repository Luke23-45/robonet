# Workcell CI — docs/context/ v3 — Independent Review Findings

> **Erratum (28 Nov 2026, v5 patch — iteration-04 M-02):** the claim at lines
> 251–252 in the original numbering ("Six theory-paper DOIs resolve (200/202; ACM/SIAM 403s are publisher
> bot-blocks, as in iteration-01). ISSRE 2023 DOI resolves (202)") is WITHDRAWN
> as stated. The iteration-03 iteration-log DOI-resolution table it rests on
> checked six DOIs that are not the DOIs in the context files, re-checked
> 28 Nov 2026: 10.1007/s10664-025-10735-5 → 404; 10.1145/3670796 → 404;
> 10.1109/TSE.2007.4 → resolves to a 2007 IEEE Trans. Software Eng. article,
> not Rothermel & Harrold 1997; 10.1137/0910011 → Crossref: Gilquin, "Glimm's
> Scheme and Conservation Laws of Mixed Type", SIAM J. Sci. Stat. Comput. 10,
> 133–153, 1989, not Ramadge–Wonham; 10.1145/800178.810033 → 404;
> 10.1109/ISSRE59611.2023.00019 → 404. **Correction:** the DOIs actually in the
> context files all resolve correctly — 10.1109/compsac65507.2025.00085 → 202;
> 10.1109/5.24143 → 202; 10.1145/248233.248262 → 403 (ACM bot-block);
> 10.1137/0325013 → 403 (SIAM bot-block; Crossref confirms Ramadge & Wonham);
> 10.1145/177492.177726 → 403 (ACM bot-block); 10.1109/ISSRE59848.2023.00040 →
> 202; plus Weiser, Alur & Dill, STAutoTester, Ovatman, NIST Rev. 3 (full
> corrected table in the erratum on `iteration-log.md`). The error is in this
> review record, not in v4 content; no context citation is impugned. The
> original text below is kept verbatim.

**Reviewer:** fresh independent reviewer (did not draft v1, did not patch v2/v3)
**Date:** 28 Nov 2026
**Scope:** `~/workspace/workcell-ci/docs/context/` (README.md + 01–15, 2,664 lines),
checked in full against `docs/foundations/system_design.md` (2,110 lines, §§1–20),
`docs/foundations/main.md` (518 lines), iteration-02 `findings.md` + `patch-log.md`,
iteration-01 `findings.md` + `patch-log.md` (with the L-07 erratum note),
and primary sources online.
**Verdict: NOT READY** (see `iteration-log.md` for the check record).

**Counts:** Critical 0 · High 0 · **Medium 2** · **Low 2** · **Total 4**

Severity rule applied (same as iteration-01/02): High = a fact stated as verified
is wrong in a way that changes a decision or a pin; Medium = a wrong number,
count, attribution, or omission that misleads the reader or the next iteration;
Low = a minor inconsistency, imprecise wording, or an unconfirmed detail
correctly flagged as unverified but still unresolved.

**Headline:** all 8 iteration-02 findings were fixed as claimed — including the
two items the v3 patcher flagged for re-check where the patcher was right
(the 17-marker count) and where the patcher was right to be cautious (IEC
61131-10 month precision). The new findings are: one wrong open-question
cross-reference in file 01 (trademark task points at OQ-14 instead of OQ-05);
one wrong side observation in the v3 patch log itself — the TUM-portal record
it cites as dating "the TUM study" to 2010 is a *different* paper, while a real
2014 TUM paper matching main.md's description exactly exists (Ulewicz et al.,
IECON 2014); and two Low cross-reference/register nits (a §2 attribution for a
preamble passage in file 04; OQ-34/OQ-35 missing from file 14's "single
register").

---

## Iteration-02 re-check — all 8 findings, verified one by one

| Finding | Verdict | Evidence (this round) |
| --- | --- | --- |
| M-01 bare-domain omissions | **FIXED, verified** | File 15 bare list now has `ebiltegia.mondragon.edu` (system_design line 1655, §15.1) and `portal.fis.tum.de` (main.md line 57, §2) — both re-verified by grep in context. My independent full line-based sweep (see "Sweep re-check" below) found no further bare marker in either foundation file. |
| L-01 iso.org double-count | **FIXED, verified** | "`iso.org` (§10)" is gone from the bare list. main.md line 456 is `iso.org+1`, already tabulated in the marker table; grep confirms no other bare `iso.org` line exists in main.md. |
| L-02 marker count 15 vs 16 | **FIXED, verified — patcher's correction to 17 is CORRECT** | See dedicated section below. |
| L-03 PLCSIM pairing chain | **FIXED (downgraded), verified** | File 04 PLCSIM row and file 09 category B both now state the earlier legs (V2.0→V15 … V7.0→V20) are UNVERIFIED from a primary Siemens source and "Do not cite the full chain as verified"; V8.0→V21 is corroborated by Siemens ID 109997336 (re-verified by search this round: FW V4.1 "can only be programmed with the TIA Portal version V21"). File 15's summary index lists the pairing legs under UNVERIFIED. |
| L-04 PLCSIM CPU list | **FIXED, verified** | File 09 category B now lists the full six families (S7-1500 / ET 200SP / ET 200pro / Drive Controller / Software-Open Controllers / S7-1200 G2), matching file 04 and Siemens 109990051. |
| L-05 IEC exact days | **FIXED, verified** | File 03: IEC 62443-4-1 keeps 2018-01-15 with the IEC catalogue citation — **re-confirmed from the catalogue itself this round** (webstore.iec.ch/en/publication/33615: "Publication date 2018-01-15", "Edition 1.0"). IEC 61131-10 downgraded to 2019-04 month precision. See the dedicated section below for the still-open day (24). |
| L-06 §12.3 paraphrase gap | **FIXED, verified** | File 11 carries the "Foundation paraphrase gap — RECORDED (v3)" note. system_design.md line 1413 re-read directly: "…maintenance and decommissioning of industrial robot applications and cells" — no "disposal". ISO abstract re-confirmed via browser.open (iso.org/standard/73934.html): "decommissioning and disposal". |
| L-07 patch-log erratum | **FIXED, verified** | `_review/iteration-01/patch-log.md` M-02 entry now reads "8,267 chars" with the erratum note at the top (lines 15–17). `awk 'NR==476{print length}'` = 8267, re-run this round; §8.2 blob = 8,153 chars, also re-confirmed. |

### L-02 dedicated re-check (the flagged count item) — patcher is right: 17, not 16

**Task flag:** re-check the patcher's claim of 17 distinct marker strings
(system_design 9, not 8) because ebiltegia has two suffix variants.

- Independent grep over both foundation files for `[A-Za-z0-9._/-]+\+[0-9]+`
  plus the bare `doi.org` line returns exactly the 17 strings in file 15's
  table, with matching line numbers: system_design — `IEC+2` (17, 150),
  `Test Suite+1` (71), `content.helpme-codesys.com+1` (75, 560, 1104),
  `ebiltegia.mondragon.edu+2` (113, 128), `ebiltegia.mondragon.edu+1` (456),
  `cs.purdue.edu+1` (276, 856), `developer.siemens.com+3` (1189), `CSRC+1`
  (1350), `IEC+1` (1354, 1960) = **9 distinct strings**; main.md —
  `cache.industry.siemens.com+5` (29), `blog.siemens.com+5` (225),
  `ttabvue.uspto.gov+1` (474), `TIAPortal+1` (330), `Beremiz+2` (334),
  `OPC Foundation+1` (205), `iso.org+1` (456), plus bare `doi.org` (97) =
  **8 rows**. 9 + 8 = **17 distinct strings, 17 rows**. Iteration-02's "16"
  counted only the TIAPortal/Beremiz split and missed the ebiltegia split;
  the patcher's correction is correct and file 15 states the reasoning.
- Location columns re-verified: every multi-occurrence marker's locations
  match grep (`content.helpme-codesys.com+1` 3× §§3.1/6.3/9.4;
  `cs.purdue.edu+1` 2× §§5.1/8.5; `IEC+1` 2× §§12/19; `IEC+2` §§1/3.3).

### Sweep re-check (M-01 method)

Re-ran the v3 sweep method independently (`^\s*[A-Za-z0-9._-]+\.[a-z]{2,}\s*$`
plus bare-word `^IEC$`, both files, filenames excluded): system_design bare
domains are exactly `arxiv.org` (140, 1708, 1753), `iso.org` (1415, 1964),
`IEC` (1968), `library.e.abb.com` (1007), `ebiltegia.mondragon.edu` (1655) —
**5**; main.md bare domains (excluding `doi.org`, tabulated in the marker
table) are exactly `portal.fis.tum.de` (57), `ebiltegia.mondragon.edu` (79),
`arxiv.org` (93), `IEC` (193), `plcopen.org` (197), `help.plc.abb.com` (201) —
**6**. A further scan for domain-like tokens embedded mid-sentence found
nothing outside URLs, the inventoried bare lines, and the schema ID
`workcell-ci.io/v1` (not a citation marker). The v3 bare-domain inventory is
complete under its stated line-based method, and the patch log's counts table
(5 / 6) is correct. `UNVERIFIED` occurrences re-counted: **33**, matching the
patch log. Context total re-summed: **2,664 lines**, matching the patch log.

### L-05 dedicated re-check (the flagged IEC 61131-10 day) — still open; month precision is correct

**Task flag:** try opening the IEC catalogue record for IEC 61131-10; if
2019-04-24 can be verified from the IEC catalogue, say so, otherwise confirm
month precision is correct.

- **The IEC webstore catalogue page for IEC 61131-10 did not surface in this
  round either** (four targeted searches, including a `site:webstore.iec.ch`
  query; the only IEC-webstore results returned were other publications).
  The exact day **2019-04-24 remains unconfirmed from the IEC catalogue**.
- What the evidence does show: the IEC document itself gives "Edition 1.0
  2019-04" (iTeh preview, confirmed in two separate crawls); AENOR's
  catalogue lists 2019-04-24 (national-body mirror, not the IEC catalogue);
  the EN adoption is July 2019 (CENELEC approved 2019-05-29). File 03's
  month-precision statement ("2019-04") with the AENOR note is therefore
  **correct as written**. This is not a finding against v3; the day stays
  open for a future check that locates the IEC catalogue record.

---

## Medium

### M-01 (new) — File 01: trademark task cites the wrong open question (OQ-14 instead of OQ-05)

- **Location:** `01-product-and-users.md`, "Name" section, line 147:
  "Record as an open verification task (file 14, OQ-14)".
- **Issue:** OQ-14 is "Locate or drop the TUM 2014 and LLM 2024 studies"
  (file 05 line 140; file 14 register line 157). The trademark verification
  task is **OQ-05** ("Trademark verification for the forbidden name", file 01
  line 186; file 14 register line 148). A reader following the pointer in the
  Name section lands on an unrelated research-base question, and the
  trademark task appears unlinked from its own register entry.
- **Source:** file 01 lines 147 vs 186; file 14 register lines 148 vs 157.
- **Fix:** change "(file 14, OQ-14)" to "(file 14, OQ-05)" in file 01 line 147.
  (Not present in the iteration-01/02 findings; missed in both prior rounds.)

### M-02 (new) — v3 patch log: the TUM side observation is wrong — the 2010 TUM record is a different paper; main.md's "2014 study" matches a real 2014 TUM paper

- **Location:** `_review/iteration-02/patch-log.md`, "Verification notes for
  the iteration-03 reviewer" / side observation: "the TUM research-portal
  record found during the L-05 searches (portal.fis.tum.de, 'Standard-based
  formal validation of programmable logic controller programs', ICIT 2010)
  dates the TUM study to 2010, while main.md calls it 'a 2014 study'."
- **Issue:** the observation implies main.md's year (2014) is contradicted by
  the TUM portal record. That inference is invalid: the ICIT 2010 record is a
  **different paper on a different topic** — Oliveira, Perkusich, Lima &
  Gorgônio, "Standard-based formal validation of programmable logic
  controller programs", ICIT 2010, pp. 1655–1660, DOI
  10.1109/ICIT.2010.5472509 (formal validation via timed-automata extraction;
  TUM portal record re-confirmed this round). It is not about change-based
  regression testing and says nothing about identifying/classifying changes
  to select tests.
- **Correct value:** a real 2014 TUM paper matches main.md's description
  exactly — **Ulewicz, Schütz & Vogel-Heuser, "Software changes in factory
  automation: Towards automatic change based regression testing", IECON 2014
  (40th Annual Conference of the IEEE Industrial Electronics Society),
  pp. 2617–2623, DOI 10.1109/IECON.2014.7048875**, authors at the Institute
  of Automation and Information Systems, Technische Universität München
  (confirmed via OpenAlex record and multiple independent citing sources this
  round; the DOI landing page itself failed to load in this round — empty
  response, HTTP 202 — and was not retried, so the abstract was not re-read
  here). Main.md's "2014 study" year is therefore **corroborated, not
  contradicted**, by the literature.
- **Consequence:** file 05's verdict ("UNVERIFIED as cited") remains correct
  — main.md gives no author, title, or venue — but OQ-14 now has a concrete
  candidate identification to verify instead of a spurious 2010
  contradiction. If the side observation is left standing, a future iteration
  could "correct" main.md's 2014 to 2010, which would be wrong.
- **Fix:** correct/retract the side observation in the iteration-02 patch
  log (note that the ICIT 2010 record is a different paper and does not bear
  on main.md's 2014 claim); record Ulewicz et al. 2014 (DOI above) as the
  candidate identification for OQ-14 in file 05, to be verified against the
  paper text before any use as evidence. Do not edit the foundations.

---

## Low

### L-01 (new) — File 04: "would not release" reasoning attributed to "main.md §2/§5"; the passage is in the preamble, not §2

- **Location:** `04-competitive-landscape.md`, "Landscape-difference flag"
  bullet: "main.md §2/§5 also cite SIMIT, Visual Components, and iPhysics as
  the reason 'I would not release [the product] in the form we originally
  described'".
- **Issue:** the SIMIT / Visual Components / iPhysics / CODESYS passage is at
  main.md lines 17–30, in the unnumbered "Final research decision" preamble
  ("We should retain the industrial automation testing direction, but I would
  not release CellGuard in the form we originally described. The reason is
  that the market already has products doing much of that work."). §2 proper
  starts at main.md line 47 ("## 2. What the research says about the
  opportunity"). The §5 attribution is correct (competitive-boundary table,
  line 215); the §2 attribution is not — the passage sits before the §2
  heading.
- **Fix:** cite "main.md preamble (lines 17–30) and §5" instead of "§2/§5".

### L-02 (new) — File 14: "single register of everything undecided" omits OQ-34/OQ-35

- **Location:** `14-decisions-and-open-questions.md`, Purpose ("The single
  register of everything undecided") and "Consolidated open questions
  (OQ-01–OQ-33)"; vs `15-sources-and-provenance.md` lines 201–205 (OQ-34
  Bibliography repair, OQ-35 Diagram recovery).
- **Issue:** OQ-34 and OQ-35 are defined only in file 15 and have no rows in
  the file 14 register, so file 14 is not in fact the single register of
  *everything* undecided. File 15's own summary index ("All OQ-01–OQ-33
  (file 14)") confirms the split is deliberate, but file 14's purpose line
  overstates it.
- **Fix:** add OQ-34/OQ-35 rows to the file 14 register (source file 15), or
  soften file 14's purpose line to "the single register of the open questions
  in files 01–13" (which its Traces line already implies).

---

## Verified-correct in v3 (spot-check record — no finding)

Re-checked against primary sources or the foundations on 28 Nov 2026; correct
as stated in v3, listed so the next iteration does not re-litigate them:

- **Iteration-02 fixes:** all 8 verified fixed as claimed (table above),
  including the patcher's 17-marker correction and the IEC 62443-4-1 exact
  day confirmed from the IEC catalogue by this reviewer.
- **Orphan inventory:** 17 distinct strings / 17 rows, all line numbers and
  locations re-verified by independent grep; bare-domain inventory complete
  under its stated method (5 system_design / 6 main.md); `UNVERIFIED` = 33;
  context total 2,664 lines.
- **IEC 61131-3 Ed. 4** published 2025-05-22, Edition 4.0 — IEC catalogue
  (publication/68533), opened this round; its abstract confirms the ST/LD/FBD
  + SFC suite. **ISO 10218-2:2025** 2nd ed., published 5 Feb 2025 — national
  catalogue mirrors; abstract scope incl. disposal re-confirmed via
  browser.open. **OPC UA Robotics v1.02** published 2025-09-08, namespace
  `http://opcfoundation.org/UA/Robotics/` — OPC Foundation reference; v1.02
  remote operation (program load/start/stop) confirmed via VDMA.
- **NIST SP 800-82 Rev. 4 IPD:** Date Published 21 Sep 2026, comment period
  open through 30 Nov 2026 — CSRC page opened this round; the same dates are
  also stated in system_design line 1348. Rev. 3 DOI resolves (200).
- **Dantas Zenodo:** v1.5.0 (records/24496492) Published 24 Nov 2026, 117
  benchmarks / 186 variants; v1.3.2 (records/23848846) Published 1 Nov 2026,
  117/186; both change notes confirm v1.2.0 contained 58 LLM-generated
  benchmarks (DeepSeek/Gemini) since removed. v1.3.0's 117/186 is
  corroborated by the v1.3.2/v1.5.0 change notes ("benchmarks … unchanged"
  from v1.3.0). arXiv:2609.18994: submitted 17 Jul 2026, Dantas/Cordeiro/
  Junior, 50 programs / 83 variants — abstract opened this round.
  ESBMC-PLC arXiv:2606.15461v2: v1 13 Jun 2026, v2 28 Oct 2026, 241 labelled
  LD variants, proves 127 safe — abstract opened this round.
- **SQLite:** 3.54.1 released 2026-10-16 (sqlite.org release history); 3.53.6
  released 2026-11-13 (sqlite.org chronology). **Rust:** 1.100.1 released
  27 Nov 2026, 1.100.0 12 Nov 2026 (rust-lang release notes via search).
  **Beremiz:** v1.6.2 in existence by 9 Nov 2026 (ALT Linux build "New
  version 1.6.2"), snap published 12 Nov 2026 — consistent with the stated
  08 Nov 2026 release date.
- **Siemens PLCSIM Advanced V8.0** (files 04/09): S7-1200 G2 newly added, FW
  V4.1 (+ V1.0 also supported), TIA projects V14–V21 loadable, CPU firmware
  V1.8–V4.1, six simulated CPU families — Siemens 109990051, re-verified by
  search-indexed page content this round (direct fetch was 403 in
  iteration-02 and was not retried). V8.0→V21 corroborated by 109997336.
- **TcUnit-Runner archived** (file 04): GitHub "Visibility: Public archive",
  "Archived: Yes", README "# Archived — This project is archived. To receive
  the latest version and support please contact us" (sagatowski.com) —
  re-opened this round, verbatim.
- **Visual Components 5.0** (file 04): "Essentials no longer includes a OPC UA
  connector in version 5.0 onward" (vendor FAQ, verbatim); new robot/PLC
  connectors in Premium / Premium OLP. **iPhysics** (file 04): virtual
  commissioning via OPC UA / PROFINET / EtherCAT / ADS / REST; Siemens /
  Beckhoff / B&R / Rockwell; robot links incl. KUKA OfficeLite, ABB
  RobotStudio, Fanuc Roboguide — machineering.com, verified this round.
- **PyLC (2023)** Salari et al., SAC'23, FBD+ST to Python — paper verified
  this round; **PyLC+** stateful FBs + train-control evaluation — abstract
  verified this round. Six theory-paper DOIs resolve (200/202; ACM/SIAM 403s
  are publisher bot-blocks, as in iteration-01). ISSRE 2023 DOI resolves
  (202); STAutoTester DOI resolves (200); Ovatman DOI resolves (200).
- **Foundations traces spot-checked by grep (all match the files):** §6.2 =
  13 modules (exact table), §13.1 = 11 crates + full repo tree (exact match
  with file 06); §7.1 = 12 entities, §7.2 = 9 node types + 8 relationship
  types, §7.3 closure list, §8.1 = 10 inputs, §8.4 = 10 fallback conditions,
  §8.5 = 6 result values + scope 18/42/24; §10.1 = 12 adapter operations +
  8 capabilities; §11.1 = 13 manifest fields; §11.2 bundle and §11.3 trace
  examples verbatim; §12.2 = 11 controls; §14.2 = 10 rows, §14.3 = 10
  scenarios; §15.1 = 4 groups, §15.2 = 4 formal + 7 "also measure" metrics;
  §15.3 = 7 corpus requirements; §15.4 targets; §16 Gates 0–5 weeks 1–2 …
  11–12; §17 = 8 open decisions + spikes A/B/C + 8 winner criteria; §18 ADR
  table exact match with file 14; §19/§20 mismatch lists; §9.1 contract
  sketch (incl. `reset_condition: robot_load_complete`, 10-cycle deadline,
  5 states) and §9.3 test (incl. undeclared signals) verbatim; §5.2
  sequence, §5.5 six operators, §6.3/§9.4 task sentences present;
  main.md §6 scope A–E + 8 exclusions, §7 stack, §8 five research questions
  + 7 metrics, §9 roadmap 0.1–1.0, §11 three decisions + CELLGUARD claim,
  §12 five go/no-go items + stop condition; system_design never says
  "open-source" (zero hits) while main.md does; "support matrix" occurs once
  (§1 line 21); §§1–2 are `##` while §§3–20 are `#`; main.md has no §1
  heading and the stray H1 "# 8 hours → 44 minutes" is at line 63.
- **URL checks:** 17 of 19 curl HEAD checks returned 200 (see
  iteration-log.md); iso.org returned 403 via curl (bot-block) but the page
  was read successfully via browser.open; Zenodo returned 403 via curl but
  the records were read successfully via browser.open. The §14.1
  images.openai.com full URL returns 200. The `http://opcfoundation.org/UA/Robotics/`
  string is a namespace URI, not a document URL, and was not HEAD-checked.
- **Reconstructed diagrams:** file 06 diagram has 18 nodes matching the 18
  recoverable node labels (counted); file 07 flowchart has 13 nodes (A–M)
  matching the 13 recoverable §8.2 labels in flow order (counted).
- **OQ register:** every OQ-01–OQ-33 has a register row in file 14 with the
  correct source file; the only cross-reference error found is M-01 above
  (file 01 line 147). OQ-29's former-ID note in files 08/12/14 is a
  legitimate historical reference, as are the "15 combined" mentions in the
  README/file 15 historical notes.

## Not re-verified this round (carried over, unchanged in v3)

- The six theory-paper citations beyond DOI resolution (verified from the
  paper PDFs in iteration-01); Ovatman et al. 2016 details; the ISSRE 2023
  paper-text figures (FRTD 8h 07m 44s → 44m 11s, f7/FDC qualifications);
  the ABB manual p. 15 quotes; CODESYS Test Manager `--runtest` / `--noUI`
  version requirements; PLCverif open-source-since-Sep-2020; iec-checker
  28-detector capability claim; the TIA Portal Test Suite
  Arrange–Wait–Assert / SIL / HIL / Openness details; the Siemens/CODESYS
  task sentences (§6.3/§9.4) — all remain as labelled in v3 (the task
  sentences correctly UNVERIFIED). Iteration-01/02 verified these verbatim
  and v3 did not change them; they were not re-opened.
- STAutoTester program count remains UNVERIFIED (file 05 correctly says so);
  no new source for it was found in this round either.
- Dantas Zenodo v1.2.0 (175 benchmarks / 302 variants, 18 Oct 2026) and
  v1.4.2 (24 Nov 2026, 117/186): not re-opened this round — the v1.2.0 record
  fetch failed with a transport error and was not retried; the v1.4.2 record
  was not opened. Both were verified in iteration-01/02, and v1.2.0's 175 is
  corroborated by 117 + 58 arithmetic from the v1.3.2/v1.5.0 change notes.
- The Zenodo v1.3.0 DOI (10.5281/zenodo.23762691) direct fetch was blocked
  (403) this round and not retried; its 117/186 is corroborated by the
  v1.3.2/v1.5.0 change notes as recorded above.
- The Ulewicz et al. 2014 paper (M-02) is identified as the candidate for
  OQ-14 from its title/venue/authors; its abstract/full text was not re-read
  in this round (DOI landing page failed to load, not retried).
