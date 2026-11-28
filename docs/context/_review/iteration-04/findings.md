# Iteration-04 findings — docs/context v4 independent review

- **Date:** 28 Nov 2026
- **Reviewer:** fresh independent reviewer (did not draft v1 or patch v2/v3/v4)
- **Scope:** `docs/context/` v4 — all 16 files (README + 01–15), 2,679 lines by `wc -l`
- **Sources checked in full:** `docs/foundations/system_design.md` (2,110 lines),
  `docs/foundations/main.md` (518 lines); iteration-03 `findings.md`, `patch-log.md`,
  `iteration-log.md`; primary sources online (see iteration-log.md for the URL list)
- **Verdict: NOT READY** (2 Medium findings — both are errors in the iteration-03
  review record, not in v4 content; they must be corrected by erratum before the
  review record can be relied on. v4 content itself carries only 1 Low finding.)

## Counts

| Severity | Count |
| --- | --- |
| Critical | 0 |
| High | 0 |
| Medium | 2 |
| Low | 2 |
| **Total** | **4** |

## 1. Iteration-03 patch verification — all 4 findings FIXED as claimed

| Iteration-03 finding | v4 state | Evidence |
| --- | --- | --- |
| M-01: OQ-05/OQ-14 cross-reference swapped in `01-product-and-users.md` | FIXED | `01-product-and-users.md` line 147 now reads "(file 14, OQ-05)". OQ-05 is the trademark question (file 01 line 186; file 14 register line 152). Grep confirms no other OQ-05/OQ-14 reference is swapped (other mentions: README lines 7, 9; file 05 lines 126, 140; file 14 register line 161). |
| M-02: TUM-2010 side observation (Oliveira et al., ICIT 2010) wrongly dated the TUM 2014 study | FIXED | Erratum note present at top of `_review/iteration-02/patch-log.md` (28 Nov 2026) retracting the side observation; RETRACTED marker at line 210; original text kept verbatim. File 05 TUM table row (line 126) and OQ-14 entry (lines 140–145) record Ulewicz et al. 2014 as a candidate identification, verdict stays UNVERIFIED as cited, paper text not yet read. |
| L-01: `04-competitive-landscape.md` line 62 cited "main.md §2" for the SIMIT/Visual Components/iPhysics/CODESYS passage | FIXED | Line 62 now reads "main.md preamble (lines 17–30) and §5". Verified against main.md: "I would not release [the product]..." at line 17; SIMIT/Visual Components/iPhysics/CODESYS list at lines 21–27; passage closes at line 30; §2 heading at line 47. |
| L-02: file 14 OQ register missing OQ-34/OQ-35 | FIXED | File 14 register now OQ-01–OQ-35, 35 rows at lines 148–182 (OQ-34 Bibliography repair, OQ-35 Diagram recovery, both source file 15); heading changed to "(OQ-01–OQ-35)"; Traces line updated to "OQ-01–OQ-35 from files 01–13 and 15"; v4 note at lines 134–136. File 15 summary index line 196 now reads "All OQ-01–OQ-35 (file 14)". File 15 OQ-34/OQ-35 definitions at lines 201–205 unchanged. |

No patched item introduced a new error, is incomplete, or contradicts its source.

## 2. New findings

### M-01 (Medium) — Iteration-03 iteration-log "Files reviewed" table is wrong in three ways

**File:** `docs/context/_review/iteration-03/iteration-log.md`, lines 11–30
("Context (all 16, v3 as patched — 2,664 lines total, re-summed)").

1. **Per-file line counts do not match the files.** Examples: README listed 71
   (actual v4: 124), file 04 listed 258 (actual v4: 97), file 05 listed 248
   (actual v4: 158). The v3 counts cannot be re-derived without the v3 files,
   but the table's own internal arithmetic fails (see 2), and the filenames
   fail (see 3), so the table cannot be trusted as a record of what was reviewed.
2. **The 16 counts sum to 2,994, not the 2,664 total the same log claims.**
   Recomputed from the table itself: 71 + 216 + 211 + 228 + 258 + 248 + 184 +
   174 + 172 + 197 + 173 + 159 + 148 + 155 + 167 + 233 = 2,994. The 2,664 total
   is separately re-verified by `wc -l` for v3 (this round: v3 2,664, v4 2,679),
   so the error is in the table, not in the total.
3. **The filenames in the table do not exist in v4 (and did not exist in v3).**
   The table lists `02-theory-and-formal-foundations.md`,
   `03-standards-and-interoperability.md`, `05-research-base-and-evidence.md`,
   `07-change-impact-and-test-selection.md`, `08-plc-robot-handshake.md`,
   `09-plc-tooling-and-simulation.md`, `10-ci-evidence-and-traceability.md`,
   `11-security-and-safety.md`, `12-decision-framework-and-priorities.md`,
   `13-decision-support-and-rationale.md`. Actual v4 names are
   `02-foundational-theory.md`, `03-standards.md`, `05-research-library.md`,
   `07-data-model-and-selection.md`, `08-contracts-and-tests.md`,
   `09-execution-backends.md`, `10-evidence-and-ci.md`,
   `11-security-and-safety-boundary.md`, `12-cnc-machine-tending.md`,
   `13-verification-and-benchmarks.md`. The OQ ranges in the "What was checked"
   column are also shifted: file 02 is listed as OQ-06–OQ-09, but OQ-08/OQ-09
   belong to file 03 per the file 14 register; file 04 is listed as OQ-14–OQ-17,
   but OQ-14 is file 05's TUM/LLM-study question.

**Why it matters:** the per-file table is the record of what the iteration-03
reviewer actually read. Wrong counts, non-existent filenames, and shifted OQ
ranges mean the record cannot be used to confirm coverage of v3, and any later
reader checking "was file 05 reviewed?" is pointed at a file that does not exist.

**Suggested fix:** do NOT silently edit the iteration-03 log. Record an erratum
in a patch log / erratum note (same pattern as the M-02 erratum in the
iteration-02 patch-log): state the table is wrong, give the correct v3 per-file
counts if they can be recovered from the v3 files, otherwise state that the
per-file counts are withdrawn and only the `wc -l` total (2,664) stands; correct
the filenames and OQ ranges.

### M-02 (Medium) — Iteration-03 iteration-log DOI-resolution table checked the wrong DOIs

**File:** `docs/context/_review/iteration-03/iteration-log.md`, lines 78–87
("DOI resolution checks — curl HEAD"), and the claim it supports in
`docs/context/_review/iteration-03/findings.md`, lines 251–252
("Six theory-paper DOIs resolve (200/202; ACM/SIAM 403s are publisher
bot-blocks, as in iteration-01). ISSRE 2023 DOI resolves (202)").

All six DOIs in the table are **not** the DOIs in the context files. Re-checked
28 Nov 2026 with `curl -I -L`:

| DOI as listed in iteration-03 log | Claimed | Actually | DOI actually in the context files | Actually |
| --- | --- | --- | --- | --- |
| 10.1007/s10664-025-10735-5 (PyLC+) | 202 resolves | **404 Not Found** | 10.1109/compsac65507.2025.00085 | 202 (IEEE doc 11126445) |
| 10.1145/3670796 (Tsongas/Murata) | 202 resolves | **404 Not Found** | 10.1109/5.24143 | 202 |
| 10.1109/TSE.2007.4 (Rothermel) | 403 bot-block | Resolves to a **2007 IEEE Trans. Software Eng. article** (computer.org csdl journal ts/2007/01/e0014), NOT Rothermel & Harrold 1997 | 10.1145/248233.248262 | 403 (ACM bot-block) |
| 10.1137/0910011 (Ramadge–Wonham) | 403 bot-block | Crossref identifies it as **Gilquin, "Glimm's Scheme and Conservation Laws of Mixed Type", SIAM J. Sci. Stat. Comput. 10, 133–153, 1989** | 10.1137/0325013 | 403 (SIAM bot-block); Crossref confirms 0325013 is Ramadge & Wonham, "Supervisory Control of a Class of Discrete Event Processes", SIAM J. Control Optim. 25, 206–230 |
| 10.1145/800178.810033 (Lamport) | 403 bot-block | **404 Not Found** | 10.1145/177492.177726 | 403 (ACM bot-block) |
| 10.1109/ISSRE59611.2023.00019 | 202 resolves | **404 Not Found** | 10.1109/ISSRE59848.2023.00040 | 202 (IEEE doc 10301223) |

The error is in the iteration-03 **verification record**, not in v4 content:
every DOI actually in the context files resolves correctly (the six above, plus
Weiser 10.1109/TSE.1984.5010248 → 202; Alur & Dill
10.1016/0304-3975(94)90010-8 → 200; STAutoTester 10.1016/j.scico.2021.102608 →
200; Ovatman 10.1007/s10270-014-0448-7 → 200; NIST Rev. 3
10.6028/NIST.SP.800-82r3 → 200). The underlying citations were verified from
paper PDFs in iteration-01 per iteration-03's own "Not re-verified" note, so no
v4 citation is impugned — but the iteration-03 "Verified-correct" claim rests
on checking the wrong identifiers and must not be cited as evidence that these
DOIs were checked.

**Suggested fix:** do NOT silently edit the iteration-03 log or findings. Record
an erratum (same pattern as the M-02 erratum in the iteration-02 patch-log):
the six DOIs listed were not the DOIs in the context files; give the correct
DOIs and their 28 Nov 2026 resolution statuses above; withdraw the
"Six theory-paper DOIs resolve" claim as stated and replace it with the
corrected table.

### L-01 (Low) — File 05 omits Dantas Zenodo v1.5.2, published inside the cut-off

**File:** `05-research-library.md`, §2 (Dantas version list).

The file says: "By the 28 Nov 2026 cut-off the suite had moved on: v1.3.2
published 1 Nov 2026; v1.4.2 and v1.5.0 published 24 Nov 2026."

Zenodo API (`/api/records/24496492/versions`, checked 28 Nov 2026) shows
**v1.5.2 published 27 Nov 2026** (record 24573176, DOI
10.5281/zenodo.24573176), still 117 benchmarks / 186 variants, and a second
v1.5.0 record dated 27 Nov 2026 (record 24573144). The v1.5.2 release falls
inside the 28 Nov 2026 cut-off and is not mentioned.

Impact is limited: the pinning advice ("v1.3.0 or later, never v1.2.0") and the
117/186 counts are unaffected by v1.5.2.

**Suggested fix:** add "v1.5.2 published 27 Nov 2026 (record 24573176, DOI
10.5281/zenodo.24573176; 117 benchmarks / 186 variants)" to the version list.

### L-02 (Low) — Iteration-03 iteration-log mislabels the blob-length sections

**File:** `docs/context/_review/iteration-03/iteration-log.md`, line 142
("Counts re-verified" table).

The row reads "Blob lengths (§8.2, §9.1) | 8,267 / 8,153". The blobs are
**§6.1** (system_design.md line 476, 8,267 chars) and **§8.2** (line 747,
8,153 chars). The lengths themselves are correct and were re-verified this
round; only the section labels are wrong (§9.1 is the contract sketch, not a
blob).

**Suggested fix:** correct the label to "(§6.1, §8.2)" via an erratum note; do
not silently edit the iteration-03 log.

## 3. Verification advance — Ulewicz et al. 2014 abstract now read (not a finding)

File 05's TUM row and OQ-14 entry say the Ulewicz et al. 2014 paper text has
NOT been read and the identification is a candidate, not a verified citation.
That wording remains accurate for the **full paper text**, but the **abstract**
has now been read this round via OpenAlex
(`api.openalex.org/works/doi:10.1109/IECON.2014.7048875`, 200, 28 Nov 2026):

- Title: "Software changes in factory automation: Towards automatic change
  based regression testing"; authors Sebastian Ulewicz, Daniel Schütz,
  Birgit Vogel-Heuser, all Technical University of Munich; venue IECON 2014
  (40th Annual Conference of the IEEE Industrial Electronics Society);
  publication date 2014-10-01; pages 2617–2623; DOI
  10.1109/iecon.2014.7048875; closed access, no open-access full text.
- The OpenAlex record's raw affiliation strings do read "Institute of
  Automation and Information Systems, Technische Universität München, Munich,
  Germany" for all three authors — so file 05's claim that affiliation was
  "verified against the OpenAlex record" is accurate.
- The abstract confirms the paper presents "an approach for enabling the
  automatic identification and classification of changes... which can be used
  to efficiently select existing [tests]" in IEC 61131-3 PLC factory
  automation — matching main.md's description ("automatically
  identifying/classifying changes can help select relevant tests").

So the candidate identification is now corroborated at abstract level. The
full paper text still has not been read, so file 05's verdict (UNVERIFIED as
cited; verify against the paper text before any use as evidence) still stands.
No file change is required by this advance; it is recorded here so the next
patcher can update the OQ-14 note from "abstract read" rather than re-deriving it.

## 4. What was checked and passed (summary)

Full detail is in `iteration-log.md`. In brief, this round re-verified:

- **Counts:** context total 2,679 lines (`wc -l`); foundations 2,628 lines
  (system_design 2,110 + main.md 518); UNVERIFIED occurrences 33; orphan
  markers 17 distinct strings / 17 rows; bare domains 5 (system_design) / 6
  (main.md, excluding `doi.org` tabulated in the marker table); blob lengths
  8,267 (§6.1) / 8,153 (§8.2); OQ register OQ-01–OQ-35, 35 rows; system_design
  URLs 12 distinct, 11 carrying `?utm_source=chatgpt.com`.
- **Foundation traces (spot-checked by grep, all match):** §6.2 13 modules;
  §13.1 11 crates; §7.1 12 entities; §7.2 9 node types + 8 relationship types;
  §8.1 10 inputs; §8.4 10 fallback conditions; §8.5 6 result values + scope
  18/42/24; §10.1 12 adapter operations; §11.1 13 manifest fields; §11.2/§11.3
  examples verbatim; §12.2 11 controls; §14.2 10 rows; §14.3 10 scenarios;
  §15.2 4 formal metrics + 7 "also measure"; §15.3 7 corpus requirements;
  §16 Gates 0–5, weeks 1–2 … 11–12; §17 8 open decisions + spikes A/B/C;
  §9.1 contract sketch (`workcell-ci.io/v1`, `reset_condition:
  robot_load_complete`, 10-cycle deadline); §9.3 undeclared signals
  (`machine.door_open`, `robot.fault`, `plc.start_machining`,
  `robot.load_complete`) confirmed present and not in §9.1.
- **External facts (primary sources, 28 Nov 2026):** ISSRE 2023 paper text
  (08h 07m 44s → 00h 44m 11s; pp. 228–239; f7 = CCC+FDC+TET); Dantas
  arXiv:2609.18994 and Zenodo versions v1.2.0–v1.5.2; ESBMC-PLC
  arXiv:2606.15461v2; IEC 61131-3:2025 Ed. 4.0 (2025-05-22, IL removed);
  IEC 61131-10:2019 Ed. 1.0; IEC 62443-4-1:2018 Ed. 1.0 (2018-01-15);
  ISO 10218-2:2025 2nd ed. (5 Feb 2025, scope incl. "decommissioning and
  disposal"); OPC UA Robotics v1.02 (2025-09-08); NIST SP 800-82 Rev. 4 IPD
  (21 Sep 2026, comment period through 30 Nov 2026); Rust 1.100.1
  (27 Nov 2026); SQLite 3.54.1 (16 Oct 2026) / 3.53.6 (13 Nov 2026);
  Beremiz v1.6.2 (8 Nov 2026) / v1.6.1 (31 Oct 2026); PLCSIM Advanced V8.0
  CPU families and TIA V14–V21 loadable-project range; TIA Portal Test Suite
  system test = Arrange–Wait–Assert via OPC UA, application test = AAA,
  Openness `SaveToFile`/`LoadFromFile` + `.tst` (system test) / `.TTST`
  (application test sets); CODESYS Test Manager requirements verbatim
  (V3.5 SP19 Patch 3+, Test Manager 5.2.0.0+, `--noUI` needs SP22+);
  CODESYS PLCopen XML quote verbatim ("100% compatibility is thus not
  guaranteed"); ABB manual 3HAC046417-001 p. 15 quotes verbatim (high-active
  handshake; edge-only evaluation; no pulse signals); TcUnit-Runner archived;
  Visual Components 5.0 OPC UA connector moved to Premium; iPhysics
  interfaces/controllers; PLCverif first internal release 2019, open source
  Sep 2020; iec-checker 28 detectors (26 PLCopen + 2 general); PyLC (SAC'23)
  and PyLC+ (COMPSAC 2025, DOI resolves 202); CODESYS IL marked obsolete
  (secondary sources, correctly labelled as such in file 03).
- **Items deliberately not re-opened:** theory-paper details beyond DOI
  resolution (verified from PDFs in iteration-01); Siemens/CODESYS task
  sentences (§6.3/§9.4) correctly labelled UNVERIFIED; STAutoTester program
  count correctly UNVERIFIED; SIMIT "regression workflows" as a named
  capability correctly PARTIALLY VERIFIED (not found); LLM 2024 study still
  unlocated; earlier Siemens/CODESYS pairing legs V2.0→V15 … V7.0→V20 remain
  UNVERIFIED from a primary Siemens source (only pairing table is the
  linuxthai.org secondary article, which itself labels V8.0→V21 "Secondary
  source").
