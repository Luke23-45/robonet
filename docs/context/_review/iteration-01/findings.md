# Workcell CI — docs/context/ v1 — Independent Review Findings

**Reviewer:** fresh independent reviewer (did not draft v1)
**Date:** 28 Nov 2026
**Scope:** `~/workspace/workcell-ci/docs/context/` (README.md + 01–15, 2,561 lines),
checked in full against `docs/foundations/system_design.md` (2,110 lines, §§1–20),
`docs/foundations/main.md` (518 lines), and primary sources online.
**Verdict: NOT READY** (see `iteration-log.md` for the check record).

**Counts:** Critical 0 · **High 1** · **Medium 10** · **Low 6** · **Total 17**

Severity rule applied: High = a fact stated as verified is wrong in a way that
changes a decision or a pin; Medium = a wrong number, count, attribution, or
omission that misleads the reader or the next iteration; Low = a minor
inconsistency, imprecise wording, or an unconfirmed detail correctly flagged
as unverified but still unresolved.

---

## High

### H-01 — File 10: SQLite 3.51.3 wrongly called "DRAFT only"; pinned 3.51.2 already stale

- **Location:** `10-evidence-and-ci.md`, line 125 (version table); line 143
  ("What must NOT be claimed" list: "That SQLite 3.51.3 is released").
- **Claim in v1:** "SQLite **3.51.2, 2026-01-09** … **3.51.3 is DRAFT only — do not
  cite as released.**"
- **Correct value:** SQLite **3.51.3 was RELEASED 2026-03-13**
  (sqlite.org release log / chronology / news: "In place of 3.52.0, patch release
  3.51.3 is now available"; it fixes a WAL-reset bug). The 3.51.2 pin was already
  stale at the 28 Nov 2026 cut-off: the latest release was **3.54.1
  (2026-10-16)**, with 3.53.6 released 2026-11-13.
- **Source:** sqlite.org release history, checked 28 Nov 2026.
- **Fix:** correct the 3.51.3 status to released 2026-03-13; delete line 143's
  prohibition; re-pin / re-verify the SQLite version against the release log
  (3.54.1 was current at the cut-off).

---

## Medium

### M-01 — Files 13 + 14: "§15.2 4+8 metrics" miscount — the "also measure" list has 7 items, not 8

- **Location:** `13-verification-and-benchmarks.md`, line 91
  ("**system_design §15.2 — 4 formal metrics** (R_T, D_M, P_S, R_S) **+ 8 more**")
  and line 154 (OQ-34, "4+8"); `14-decisions-and-open-questions.md`, line 169
  (OQ-34, "Reconcile main.md 7 metrics with §15.2 4+8").
- **Correct value:** `system_design.md` §15.2 ("I would also measure:", lines
  1685–1697+) lists **7** items: change-impact analysis time;
  dependency-resolution coverage; unsupported-feature detection; false test
  omissions; test runtime overhead; repeatability across multiple executions;
  mutation detection across change classes.
- **Source:** `system_design.md` §15.2, counted 28 Nov 2026.
- **Fix:** "4+7" in all three places (and in any downstream metric-reconciliation text).

### M-02 — Files 06 + 15: §6.1 blob node-label count wrong — 18 node labels, not ~23

- **Location:** `06-architecture-and-modules.md`, line 85 ("**Recoverable node
  labels from the destroyed §6.1 blob (~23):** …" — the list that follows
  contains 23 label strings) and `15-sources-and-provenance.md`, lines 118–119
  ("Recoverable: ~23 node labels + 5 group labels (file 06)").
- **Correct value:** the §6.1 blob tail contains **23 label strings total = 5 group
  labels** (Evidence, Test Execution, Expected Behaviour, Change and Impact
  Analysis, Project Understanding) **+ 18 node labels**. File 06 lists all 23 as
  node labels and then separately lists the 5 group labels; file 15 implies
  23 + 5 = 28. The reconstructed diagram itself has 18 nodes, which matches the
  true 18.
- **Source:** `system_design.md` §6.1 blob (line 476, 8,267 chars), counted
  28 Nov 2026.
- **Fix:** node labels = 18; total labels = 23 (18 nodes + 5 groups). Correct
  both files.

### M-03 — File 15: "All 11 URLs in system_design.md carry ?utm_source=chatgpt.com" is inaccurate as a total

- **Location:** `15-sources-and-provenance.md`, lines 38–39.
- **Correct value:** `system_design.md` contains **12 distinct URLs; 11 carry
  UTM, the 12th does not** — the §14.1 image URL
  `https://images.openai.com/static-rsc-4/…?purpose=inline` (no UTM).
  HEAD-checked 28 Nov 2026: the image URL returns 200.
- **Source:** `grep -o` over `system_design.md`, 28 Nov 2026 (12 distinct URLs).
- **Fix:** "11 of 12 URLs carry UTM; the §14.1 image URL does not."

### M-04 — File 15: orphan-marker inventory misframed and incomplete

- **Location:** `15-sources-and-provenance.md`, lines 84–114 (inventory table)
  and lines 162, 166 ("15 orphan markers").
- **Issues:**
  - (a) **Misframed total.** Line 84 says "The 15 orphan markers in
    `system_design.md`", but 15 is the **combined** table-row count across both
    files: 8 system_design rows + 7 main.md rows. The text immediately below
    ("Additional unresolvable markers in `main.md` are listed separately below;
    do not add the two sets together") contradicts the table, which mixes both
    files' markers.
  - (b) **Location column understates occurrences.** `content.helpme-codesys.com+1`
    occurs **3×** in system_design (§3.1, §6.3, §9.4) but is listed only at §3.1;
    `cs.purdue.edu+1` occurs **2×** (§5.1, §8.5) but is listed only at §5.1;
    `IEC+1` occurs **2×** (§12, §19) but is listed only at §12.
    (Occurrence counts verified by grep, 28 Nov 2026.)
  - (c) **Bare-domain list omits bare markers.** The list (lines 110–114) omits
    bare markers in system_design: `arxiv.org` (lines 140, 1708, 1753 — §3.3,
    §15.3 ×2), `iso.org` (lines 1415, 1964 — §12.3, §19), `IEC` (line 1968,
    §19); and in main.md: bare `ebiltegia.mondragon.edu` (line 79, §2),
    `plcopen.org` (line 197, §4), `help.plc.abb.com` (line 201, §4).
- **Fix:** recount per file (8 in system_design, 7 in main.md, 15 combined);
  complete the location column with every occurrence; complete the bare-domain
  list with the markers above.

### M-05 — File 15: §19/§20 mismatch list incomplete

- **Location:** `15-sources-and-provenance.md`, lines 70–76
  ("## §19 vs §20 mismatch — RECORDED").
- **Omissions:**
  - **ESBMC-PLC** appears in §3.1 (system_design line 66 table row) but is absent
    from both §19 tables and the §20 link list — not mentioned in the mismatch
    list. (Only one occurrence of "ESBMC" in the whole design file.)
  - **§20 links 5–6** (Siemens TIA system-testing docs and CODESYS Test Manager)
    are also absent from the §19 tables, not only PLCverif / iec-checker
    (items 7–8), which are the only ones the list names.
  - **§19 standards-table items with no §20 link** — OPC UA Robotics,
    IEC 62443-4-1, NIST SP 800-82 Rev 4 draft, IEC 61131-3 — are not mentioned.
- **Source:** `system_design.md` §§3.1, 19, 20; file 15's own §20 enumeration
  (lines 54–68).
- **Fix:** complete the mismatch enumeration with the three groups above.

### M-06 — File 03: IL-removed claim misattributed to the foundations

- **Location:** `03-standards.md`, lines 34–38: "The design and main.md state
  Ed. 4 defines Structured Text (ST), Ladder Diagram (LD), Function Block
  Diagram (FBD), and Sequential Function Chart (SFC), with Instruction List
  (IL) removed."
- **Correct value:** **neither foundation mentions "Instruction List" at all**
  (grep, 28 Nov 2026: zero hits in either file). main.md §4 states the
  ST/LD/FBD/SFC list; system_design never states the Ed 4 language list. The
  IL-removed fact itself is correct (verified via secondary sources 28 Nov 2026
  — IL deprecated in Ed 3 (2013), removed in Ed 4; CODESYS marks IL obsolete),
  but the attribution to the foundations is wrong.
- **Fix:** attribute the language list to main.md §4 only, and the IL removal to
  external secondary sources, not to the foundations.

### M-07 — File 05: Dantas Zenodo version warning incomplete / stale

- **Location:** `05-research-library.md`, lines 66–67, 129 (v1.2.0, 18 Oct 2026:
  175 benchmarks / 302 variants; v1.3.0 DOI 10.5281/zenodo.23762691; "Pin the
  arXiv version *and* the Zenodo (v1.2.0 or v1.3.0) before any benchmark use").
- **Omissions:**
  - The Zenodo **29 Oct 2026 notice on the v1.2.0 record**: v1.2.0 contains
    **58 LLM-generated benchmarks** (DeepSeek/Gemini, syntactic repair only)
    that the manuscript excludes, and the authors say **"Please cite v1.3.0 …
    and not this release."**
  - By the 28 Nov 2026 cut-off the suite had already moved on: **v1.3.2 published
    1 Nov 2026; v1.4.2 and v1.5.0 published 24 Nov 2026**, both 117 benchmarks /
    186 variants (Zenodo record for v1.4.2 confirmed 28 Nov 2026).
- **Fix:** record the 29 Oct 2026 notice and the newer versions; pinning advice
  should point at v1.3.0+ and note v1.2.0's LLM-generated content.

### M-08 — Files 08 / 12 / 14: duplicate open questions — OQ-21 vs OQ-29 (canonical state machine)

- **Location:** `08-contracts-and-tests.md`, line 192 (OQ-21, "Canonical state
  machine"); `12-cnc-machine-tending.md`, line 140 (OQ-29, "Canonical state
  machine"); `14-decisions-and-open-questions.md`, lines 156 and 164
  (register lists both OQ-21 and OQ-29 without noting the duplication).
- **Issue:** OQ-21 and OQ-29 are the **same question under two IDs** (decide one
  canonical state machine from Models A/B/C). File 14 consolidates both without
  noting the duplication. Related near-duplicates: OQ-07 (file 02, confidence
  semantics) vs OQ-19 (file 07, confidence scale); OQ-06 (file 02, "qualified"
  never operationalised) vs OQ-27 (file 11, HIL/"qualified" procedure) — file 11
  itself notes the overlap with OQ-06, but file 14 does not.
- **Fix:** merge or cross-reference the duplicates in the file 14 register
  (one canonical ID for the state-machine question; cross-refs for the
  confidence and "qualified" pairs).

### M-09 — Files 04 + 09: PLCSIM Advanced V8.0 "TIA V14–V21" is wrong; S7-1200 G2 is secondary-only

- **Location:** `04-competitive-landscape.md`, line 44 ("Siemens PLCSIM Advanced
  | V8.0, S7-1500 based (also S7-1200 G2), TIA V14–V21 | VERIFIED") and
  `09-execution-backends.md`, line 57 (same claim, "— VERIFIED").
- **Correct value:**
  - **Each PLCSIM Advanced version pairs with ONE TIA Portal version.** Siemens'
    version pairing is V2.0→V15, V3.0→V16, V4.0→V17, V5.0→V18, V6.0→V19,
    V7.0→V20, **V8.0→V21** (Siemens docs / version table, checked 28 Nov 2026).
    **V8.0 does not support TIA V14–V21.** The V14–V21 span describes the
    product line's history (V1.0 shipped with TIA V14; V8.0 with V21), not V8.0.
    Siemens' own compatibility page states a simulated S7-15xx V3.1.1 instance's
    CPUs "are compatible to the TIA Portal versions V14 to V19" — CPU-firmware
    compatibility, and V14–V19, not V14–V21.
  - **S7-1200 G2 support in V8.0 is secondary-only.** The Siemens V8.0 Update 1
    page (support.industry.siemens.com, ID 109997448) describes V8.0 as
    simulating "S7-1500 and ET 200SP CPUs" with no S7-1200 mention; the only
    source for S7-1200 G2 in V8.0 found is a secondary article whose author
    states they have not opened the V8.0 manual to confirm it.
- **Sources:** docs.tia.siemens.cloud ("Compatibility in case of updates");
  support.industry.siemens.com 109997448; version-pairing table, 28 Nov 2026.
- **Fix:** reword to "PLCSIM Advanced V8.0 pairs with TIA Portal V21 (S7-1500 /
  ET 200SP class); the product line spans TIA V14 (V1.0) to V21 (V8.0)"; mark
  S7-1200 G2 as UNVERIFIED / secondary-only until the V8.0 manual confirms it.

### M-10 — File 04: TcUnit-Runner archived status omitted

- **Location:** `04-competitive-landscape.md`, line 48 ("TcUnit | Community
  open-source xUnit for TwinCAT 3 (FB_TestSuite, Runner for Jenkins/Azure
  DevOps, MIT licence) | VERIFIED as capability … latest version UNVERIFIED —
  do not pin a version").
- **Correct value:** the upstream **TcUnit-Runner repository
  (github.com/TcUnit/TcUnit-Runner) is ARCHIVED** — GitHub shows "Visibility:
  Public archive", "Archived: Yes", and the README begins "# Archived — This
  project is archived. To receive the latest version and support please contact
  us" (sagatowski.com). File 04 presents the Jenkins/Azure DevOps runner as a
  live capability path with no maintenance-status note. The framework itself
  (TcUnit) is separate from the archived runner.
- **Source:** github.com/TcUnit/TcUnit-Runner, opened 28 Nov 2026.
- **Fix:** record the archived status, the "contact the maintainer for the latest
  version" redirection, and the consequence for the TwinCAT CI path
  (runner is unmaintained upstream; pin a known-good release or plan an
  alternative Jenkins integration).

---

## Low

### L-01 — File 04: main.md §5 SIMIT "regression" wording not flagged

- **Location:** `04-competitive-landscape.md`, line 45 (OQ-11 flags §3.1's SIMIT
  "regression workflows" as a named capability NOT found).
- **Issue:** main.md §5's competitive-boundary table (line 215) **also**
  attributes "regression" to SIMIT ("Simulation, test design, regression and
  virtual commissioning") and this instance is not flagged anywhere. (File 04's
  "NOT found" verdict for the named capability itself was re-checked 28 Nov 2026
  against Siemens SIMIT material — simulation, virtual commissioning, change
  validation, shadow plant, operator training; no source uses "regression
  workflows" / "regression testing" as a named SIMIT capability — the verdict
  stands.)
- **Fix:** flag the main.md §5 instance alongside the §3.1 instance.

### L-02 — Files 03 vs 11: ISO 10218-2 scope wording inconsistent (disposal)

- **Location:** `03-standards.md`, lines 23 and 86 (scope includes
  "decommissioning, disposal"); `11-security-and-safety-boundary.md`, line 72
  (scope sentence ends at "decommissioning", omitting disposal).
- **Correct value:** the ISO abstract lists "the design, integration,
  commissioning, operation, maintenance, decommissioning **and disposal**"
  (iso.org/standard/73934.html, confirmed via GET 28 Nov 2026). File 03 is
  right; file 11 omits a scope element.
- **Fix:** add "disposal" to file 11's scope sentence.

### L-03 — File 03: PLCopen XML quote citation is a bare domain, not the source page

- **Location:** `03-standards.md`, lines 61–63: the quote "PLCopen XML defines a
  subset of the elements known in CODESYS. 100% compatibility is thus not
  guaranteed." is cited to `https://help.plc.abb.com` (bare domain).
- **Issue:** the quote text itself is **verified verbatim** — it appears exactly
  on the CODESYS help page "Exporting and importing projects"
  (help.plc.abb.com/AB270_en/_cds_project_export_import.html, confirmed by
  search 28 Nov 2026) — but the citation as given does not resolve to that page,
  so the quote is not traceable from the citation alone. (A second help page
  carries a differently-worded variant, so the bare-domain citation is
  ambiguous.)
- **Fix:** cite the full page URL
  `https://help.plc.abb.com/AB270_en/_cds_project_export_import.html`.

### L-04 — File 05: STAutoTester "21 programs" figure unverified

- **Location:** `05-research-library.md`, line 81 ("STAutoTester (2021) |
  *Science of Computer Programming* 206:102608. DOI:
  10.1016/j.scico.2021.102608 — **21 programs**").
- **Issue:** the DOI resolves (HEAD 200, 28 Nov 2026) and the journal/volume/
  article number are consistent with 2021, but the **"21 programs" count could
  not be confirmed**: the DOI content fetch failed, and targeted searches return
  only the different PLCAutoTester paper (Shi et al., *IEEE Transactions on
  Computers* 2024, **20** programs). The count is presented as fact without a
  confirmed source in v1.
- **Fix:** confirm the program count from the paper text (or the publisher's
  abstract) and cite it, or downgrade to UNVERIFIED.

### L-05 — File 02: §5.2 state-count wording ("6 states" for a 7-entry sequence)

- **Location:** `02-foundational-theory.md`, lines 70–71: the sequence
  `IDLE → REQUESTED → LOADING → LOADED → PROCESSING → UNLOADING → IDLE`
  is labelled "(6 states)".
- **Issue:** the sequence lists **7 entries with IDLE twice** (start and end);
  **6 distinct states**. File 12 correctly says Model A is 6 states / Model C
  is 10 rows (9 distinct, IDLE twice). Minor clarity point, not a factual error.
- **Fix:** write "7 entries, 6 distinct states (IDLE twice)".

### L-06 — File 04: iec-checker "v0.4 is secondary-only" and "Fortiphyd fork is a different fork" still unconfirmed

- **Location:** `04-competitive-landscape.md`, line 54 ("latest version
  UNVERIFIED (v0.4 is secondary-only) — do not pin; **Fortiphyd fork is a
  different fork, do not conflate**").
- **Issue:** file 04 correctly marks this UNVERIFIED, so this is a **gap, not an
  error**. My re-check also could not confirm either point: the GitHub releases
  page (github.com/iec-checker/iec-checker/releases, opened 28 Nov 2026) shows
  pre-releases without visible version tags in the extracted text, and a
  targeted search returned nothing on a v0.4 release or a Fortiphyd fork.
  (Capability claims — 28 built-in detectors = 26 PLCopen Guideline checks +
  2 general correctness checks; ST / PLCopen XML / SEL XML; JSON output for CI —
  were verified from iec-checker.github.io/docs/intro/.)
- **Fix:** resolve from the repo (releases/tags, fork network) before any version
  is pinned or any fork is named.

---

## Verified-correct claims (spot-check record — no finding)

The following were re-checked against primary sources on 28 Nov 2026 and are
correct as stated in v1; they are listed so the next iteration does not
re-litigate them:

- **Dantas et al. 2026** (file 05): arXiv:2609.18994, submitted 17 Jul 2026,
  50 programs / 83 variants; authors Pierre Dantas, Lucas Cordeiro, Waldir
  Junior. Zenodo v1.2.0 published 18 Oct 2026, 175 benchmarks / 302 variants,
  DOI 10.5281/zenodo.23447432; v1.3.0 DOI 10.5281/zenodo.23762691 exists (the
  v1.2.0 record's own notice cites it).
- **ISSRE 2023** (file 05): IEEE ISSRE 2023, Florence, pp. 228–239, DOI
  10.1109/ISSRE59848.2023.00040; 3 case studies (LAUNCHER 4 blocks, FFTD 29,
  FRTD 29); FRTD first-order 08h 07m 44s → 00h 44m 11s with f7; FDC-based
  combos achieved max mutation score.
- **Rust 1.100.1** released 27 Nov 2026; 1.100.0 released 12 Nov 2026 (file 10).
- **SQLite 3.51.2** released 2026-01-09 (file 10) — the version number/date are
  right; only the 3.51.3 status and the staleness are wrong (H-01).
- **IEC 61131-3 Ed 4** published 2025-05-22; IL deprecated Ed 3 (2013), removed
  Ed 4; language suite ST/LD/FBD + SFC (file 03; month confirmed for
  IEC 61131-10 Ed 1.0 2019-04 and IEC 62443-4-1 Ed 1.0 2018-01 — exact days
  24 / 15 not independently re-confirmed, but not contradicted).
- **OPC UA Robotics OPC 40010-1 v1.02** published 2025-09-08; namespace
  `http://opcfoundation.org/UA/Robotics/`; v1.02 adds remote operation via
  state machines (file 03).
- **NIST SP 800-82 Rev 4 IPD** published 21 Sep 2026, comment period
  21 Sep–30 Nov 2026; **Rev 3** final Sep 2023, DOI 10.6028/NIST.SP.800-82r3,
  approved 2023-09-20 (file 03/11; DOI resolves via GET — see log).
- **CODESYS Test Manager version requirements** (files 04/09): V3.5 SP19 Patch 3+
  and Test Manager 5.2.0.0+ for the new `--runtest` CLI syntax; `--noUI`
  requires SP22+ and only with `--runtest` — verified verbatim from the primary
  CODESYS help page
  (content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_command_line_noui.html).
- **ESBMC-PLC** arXiv:2606.15461v2 (v1 13 Jun 2026, v2 28 Oct 2026): 241 labelled
  LD variants, no wrong verdict, proves 127 safe; explicit subset; research
  prototype (file 05).
- **ABB manual 3HAC046417-001** (RobotWare 5.15, 2013-02-01): "High active
  handshake" quote exact on p. 15; "only the edge of a signal from the PLC must
  be evaluated… Sending pulse signals is not permissible" (same p. 15) (file 08).
- **iec-checker capability claims** (file 04): 28 built-in detectors = 26
  PLCopen Guideline checks + 2 general correctness checks; ST / PLCopen XML /
  SEL XML; JSON output for CI.
- **Visual Components 5.0** (file 04): "Essentials no longer includes a OPC UA
  connector in version 5.0 onward" (vendor FAQ); new robot/PLC connectors in
  Premium / Premium OLP.
- **TcUnit** (file 04): community open-source xUnit for TwinCAT 3, MIT licence,
  FB_TestSuite, TcUnit-Runner (Jenkins/CI) — capability verified; only the
  runner's archived status is missing (M-10).
- **PLCverif** (file 04): CERN, open source since Sep 2020.
- **PyLC+** (file 05): COMPSAC 2025, stateful FBs, LLM + search-based test
  generation, evaluated on industrial train-control software; DOI
  10.1109/compsac65507.2025.00085 resolves.
- **Ovatman et al. 2016** (file 05): SoSyM 15(4):937–960, DOI
  10.1007/s10270-014-0448-7, published 1 Oct 2016, online-first 25 Dec 2014.
- **Six theory papers** (file 02): Weiser 1984 TSE SE-10(4):352–357;
  Rothermel & Harrold 1997 TOSEM 6(2):173–210 (verified from the paper PDF
  itself); Ramadge & Wonham 1987 SIAM J. Control Optim. 25(1):206–230; Murata
  1989 Proc. IEEE 77(4):541–580; Alur & Dill 1994 Theor. Comput. Sci.
  126(2):183–235; Lamport 1994 ACM TOPLAS 16(3):872–923. All DOIs resolve
  (see log for the ACM/SIAM bot-block notes).
- **Rothermel "uncontrolled circumstances"** (files 02/15): the word
  "uncontrolled" does **not** appear in the Rothermel & Harrold 1997 paper text
  (searched the full PDF, 28 Nov 2026) — the design's wording is indeed a
  paraphrase, not a paper quotation. Claim stands.
- **Beremiz v1.6.2** released 08 Nov 2026; v1.6.1 31 Oct 2026 (files 04/09) —
  verified from github.com/Beremiz/beremiz/releases.
- **PLCopen XML quote** (file 03): text verified verbatim; only the citation
  lacks the page path (L-03).
- **Blob sizes** (file 15): §6.1 line 476 = 8,267 chars; §8.2 line 747 = 8,153
  chars — correct.
- **Foundations line counts** (README): system_design 2,110 lines; main.md 518
  lines; context total 2,561 lines; foundations total 2,628 lines — correct.
- **system_design never says "open-source" and never names a licence** (only
  "appropriately licensed" re Beremiz, §17); **neither foundation mentions
  "Instruction List"** (files 01/14/03 context — the latter is M-06).
