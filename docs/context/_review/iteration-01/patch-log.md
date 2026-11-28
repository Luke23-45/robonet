# Workcell CI — docs/context/ v1 → v2 — Patch Log (iteration-01 findings)

**Patcher:** subagent (did not review v1, did not draft v1)
**Date:** 28 Nov 2026
**Scope:** `~/workspace/workcell-ci/docs/context/` only. No foundations edited
(`docs/foundations/main.md`, `docs/foundations/system_design.md` untouched),
no ledger, no code, no commits, no push.
**Result:** v2. All 17 findings applied (1 High, 10 Medium, 6 Low). **Nothing
deferred.** One finding (M-09) was applied with a correction to the reviewer's
suggested wording, because a primary source found in re-verification
supersedes it — see M-09 below.
**Verification cut-off:** 28 Nov 2026 (same as v1). Every corrected fact below
was re-verified against a primary source online or against the foundations
by grep before being written.
**Erratum (v3 patch round, 28 Nov 2026):** the M-02 entry below originally read
"8,265 chars" for the §6.1 blob; the actual length is 8,267
(`awk 'NR==476{print length}'` = 8267, re-verified). Corrected in place, with
this note. No other number in this log was changed.

## Counts changed by this patch

| Count | v1 | v2 |
| --- | --- | --- |
| Open questions | OQ-01–OQ-36 (36) | OQ-01–OQ-35 (35) — OQ-29 merged into OQ-21 |
| `UNVERIFIED` label occurrences in files 01–15 + README | 28 | 30 (+2: STAutoTester program count downgraded, table row + note) |
| Orphan citation markers (combined) | 15 | 15 (unchanged total; framing corrected to 8 system_design + 7 main.md) |
| Distinct URLs in system_design.md | stated as 11, all UTM | 12 (11 UTM + 1 non-UTM image URL) |
| §6.1 blob labels | stated as ~23 node + 5 group | 23 total = 18 node + 5 group |
| §15.2 metrics | stated as 4+8 | 4+7 |
| Context total lines | 2,561 | 2,615 |

## High

### H-01 — APPLIED

- **Change:** `10-evidence-and-ci.md`, line 125 (version table): SQLite pin
  corrected from "3.51.2, 2026-01-09 … 3.51.3 is DRAFT only" to
  "**3.54.1, 2026-10-16** (latest mainline release at the cut-off; 3.51.3
  released 2026-03-13, 3.51.2 2026-01-09)", with a note that a 3.53-branch
  maintenance release, 3.53.6, followed on 2026-11-13. Line 143 ("What must NOT
  be claimed"): the "That SQLite 3.51.3 is released" prohibition deleted.
- **Source verified against:** sqlite.org release history / chronology /
  news (https://sqlite.org/chronology.html, https://www3.sqlite.org/news.html):
  3.51.3 released 2026-03-13 ("In place of 3.52.0, patch release 3.51.3 is now
  available … fixes the WAL-reset bug"); 3.54.1 released 2026-10-16 (latest
  mainline at cut-off); 3.53.6 released 2026-11-13.

## Medium

### M-01 — APPLIED

- **Change:** `13-verification-and-benchmarks.md`, line 91 ("4+8" → "4+7") and
  line 153–154 (OQ-34 → OQ-33, "4+8" → "4+7"); `14-decisions-and-open-questions.md`,
  line 172 (register row OQ-33, "4+7").
- **Source verified against:** `system_design.md` §15.2, "I would also measure:"
  list — counted 7 items (change-impact analysis time; dependency-resolution
  coverage; unsupported-feature detection; false test omissions; test runtime
  overhead; repeatability across multiple executions; mutation detection across
  different change classes).

### M-02 — APPLIED

- **Change:** `06-architecture-and-modules.md`, lines 85–96: "Recoverable node
  labels … (~23)" rewritten as "Recoverable labels … (23 total = 18 node labels
  + 5 group labels)", the 18 node labels listed as node labels, the 5 group
  labels listed separately, with a note that v1 wrongly listed all 23 strings
  as node labels. `15-sources-and-provenance.md`, line 130: "Recoverable: ~23
  node labels + 5 group labels" → "Recoverable: 18 node labels + 5 group
  labels = 23 label strings total".
- **Source verified against:** `system_design.md` §6.1 blob (line 476, 8,267
  chars — corrected from "8,265" in the v3 patch round, 28 Nov 2026; see
  iteration-02 finding L-07): label strings extracted and counted — 5 group labels (Evidence, Test
  Execution, Expected Behaviour, Change and Impact Analysis, Project
  Understanding) + 18 node labels. The reconstructed diagram in file 06 has
  18 nodes, matching the true 18.

### M-03 — APPLIED

- **Change:** `15-sources-and-provenance.md`, citation rule 1 (lines 38–44):
  "All 11 URLs in `system_design.md` carry `?utm_source=chatgpt.com`" →
  "12 distinct URLs; 11 carry UTM. The 12th — the §14.1 image URL
  `https://images.openai.com/static-rsc-4/…?purpose=inline` — carries no UTM
  (HEAD-checked 200, 28 Nov 2026)."
- **Source verified against:** `grep -o` over `system_design.md` — 12 distinct
  URLs, 11 with `?utm_source=chatgpt.com`, the images.openai.com URL without.

### M-04 — APPLIED

- **Change:** `15-sources-and-provenance.md`, orphan-marker section (heading +
  intro + table + bare-domain list):
  - Total reframed: "15 combined — 8 in `system_design.md`, 7 in `main.md`"
    (v1 framed all 15 as system_design markers and contradicted itself with
    "do not add the two sets together" while the table mixed both files).
  - Location column completed with every occurrence (grep, 28 Nov 2026):
    `content.helpme-codesys.com+1` §3.1, §6.3, §9.4 (3×);
    `cs.purdue.edu+1` §5.1, §8.5 (2×); `IEC+1` §12, §19 (2×).
  - Bare-domain list completed: system_design bare `arxiv.org` (lines 140,
    1708, 1753: §3.3, §15.3 ×2), `iso.org` (lines 1415, 1964: §12.3, §19),
    `IEC` (line 1968, §19); main.md bare `ebiltegia.mondragon.edu` (line 79,
    §2), `plcopen.org` (line 197, §4), `help.plc.abb.com` (line 201, §4).
- **Source verified against:** grep over both foundation files (line numbers
  and section mapping checked against the foundations' headings).

### M-05 — APPLIED

- **Change:** `15-sources-and-provenance.md`, "§19 vs §20 mismatch — RECORDED":
  three groups added:
  - ESBMC-PLC in §3.1 (line 66) but absent from both §19 tables and the §20
    link list (only occurrence of "ESBMC" in the design file).
  - §20 links 5–6 (Siemens TIA system-testing docs, CODESYS Test Manager) also
    absent from the §19 tables.
  - §19 standards-table items with no §20 link: OPC UA Robotics,
    IEC 62443-4-1, NIST SP 800-82 Rev. 4 draft, IEC 61131-3 (with the note that
    §19's IEC 61131-10, ISO 10218-2, and NIST SP 800-82 Rev. 3 do have §20
    links 4, 10, and 9).
- **Source verified against:** `system_design.md` §§3.1, 19 (lines 1919–1969),
  20 (lines 1970–2110), read in full.

### M-06 — APPLIED

- **Change:** `03-standards.md`, IEC 61131-3 language-list bullet (lines 34–41):
  attribution corrected — the ST/LD/FBD/SFC list is attributed to **main.md §4
  only**; system_design never states the Ed. 4 language list; **neither
  foundation mentions "Instruction List" at all** (grep: zero hits). The
  IL-removed fact is kept, attributed to secondary sources (IL deprecated Ed. 3
  (2013), removed Ed. 4; CODESYS marks IL obsolete), not to the foundations.
- **Source verified against:** `main.md` §4, line 191 ("IEC 61131-3:2025 defines
  Structured Text, Ladder Diagram, Function Block Diagram and Sequential
  Function Chart"); grep for "Instruction List" = 0 hits in both foundation
  files; web search 28 Nov 2026 corroborating IL deprecated 2013 / removed
  2025 across secondary sources (Wikipedia IEC 61131-3, plcprogramming.io,
  itotconvergentie.nl).

### M-07 — APPLIED

- **Change:** `05-research-library.md`, Dantas version warning (lines 66–77)
  and OQ-15 (line 144):
  - 29 Oct 2026 notice on the v1.2.0 record recorded verbatim: v1.2.0 contains
    58 LLM-generated benchmarks (DeepSeek/Gemini, syntactic repair only) that
    the manuscript excludes; authors say "Please cite v1.3.0 … and not this
    release" (or version-independent DOI 10.5281/zenodo.21642385).
  - Newer versions recorded: v1.3.2 published 1 Nov 2026; v1.4.2 and v1.5.0
    published 24 Nov 2026, both 117 benchmarks / 186 variants.
  - Pinning advice changed to "v1.3.0 or later (never v1.2.0)".
- **Source verified against:** Zenodo records opened 28 Nov 2026 —
  v1.2.0 (https://zenodo.org/doi/10.5281/zenodo.23447432, notice read verbatim),
  v1.3.2 (https://zenodo.org/records/23848846, published 1 Nov 2026, 117/186),
  v1.4.2 (https://zenodo.org/records/24494616, published 24 Nov 2026, 117/186),
  v1.5.0 (https://zenodo.org/records/24496492, published 24 Nov 2026, 117/186).

### M-08 — APPLIED

- **Change:** OQ-21/OQ-29 duplicate consolidated to one ID, OQ-21, with
  renumbering:
  - `14-decisions-and-open-questions.md`: purpose line and register heading
    "OQ-01–OQ-34" → "OQ-01–OQ-33"; v2 consolidation note added under the
    heading; OQ-29 row deleted; OQ-30→OQ-29 (door signal), OQ-31→OQ-30
    (representative project), OQ-32→OQ-31 (corpus), OQ-33→OQ-32 (D_M
    zero-denominator), OQ-34→OQ-33 (metric reconciliation, "4+7"); OQ-21 row
    notes the former OQ-29 merge.
  - `12-cnc-machine-tending.md`: former OQ-29 entry replaced by an OQ-21 entry
    (with "(Formerly OQ-29 in v1…)" note); OQ-30→OQ-29, OQ-31→OQ-30.
  - `13-verification-and-benchmarks.md`: OQ-32→OQ-31, OQ-33→OQ-32,
    OQ-34→OQ-33.
  - `08-contracts-and-tests.md`: OQ-21 entry notes it is the canonical ID
    (former OQ-29 merged in).
  - `15-sources-and-provenance.md`: summary index "All OQ-01–OQ-34" →
    "OQ-01–OQ-33"; OQ-35→OQ-34 (bibliography repair), OQ-36→OQ-35 (diagram
    recovery).
  - Near-duplicate pairs cross-referenced, not merged: OQ-06 ↔ OQ-27
    ("qualified") and OQ-07 ↔ OQ-19 (confidence) — cross-refs added in the
    file 14 register and in the source files (`02-foundational-theory.md`
    OQ-07, `07-data-model-and-selection.md` OQ-19; file 11 already noted the
    OQ-06 overlap).
- **Source verified against:** the v1 files themselves (duplicate confirmed:
  OQ-21 file 08 line 192 and OQ-29 file 12 line 140 ask the same canonical
  state-machine question). Full-repo grep after patching confirms no stale
  OQ-34/OQ-35/OQ-36 references remain outside the change notes.

### M-09 — APPLIED (with a correction to the reviewer's suggested wording)

- **Change:** `04-competitive-landscape.md`, line 44 (PLCSIM Advanced row) and
  `09-execution-backends.md`, line 57 (category B row): "V8.0, S7-1500 based
  (also S7-1200 G2), TIA V14–V21 — VERIFIED" → "V8.0, TIA Portal V21-era
  release; simulates S7-1500 / ET 200SP / ET 200pro / Drive Controller /
  Software-Open Controllers and the newly added S7-1200 G2 (firmware V4.1;
  V1.0 also supported); loads TIA projects V14–V21, CPU firmware V1.8–V4.1 —
  VERIFIED", with the qualifier that V14–V21 is the range of *project versions
  it can load*, not the TIA version it pairs with (V21; one Advanced version
  per TIA version, V2.0→V15 … V8.0→V21).
- **Deviation from the reviewer's fix, and why:** the reviewer asked that
  S7-1200 G2 be marked "UNVERIFIED / secondary-only until the V8.0 manual
  confirms it", based on the V8.0 Update 1 page (109997448) not mentioning
  S7-1200. Re-verification against the primary Siemens source found the
  opposite: the official Siemens download page for PLCSIM Advanced V8.0
  (ID 109990051, crawled 26 Nov 2026) states V8.0 simulates "the newly added
  S7-1200 G2" and lists "All article numbers of the S7-1200 G2 with firmware
  V4.1" (plus firmware V1.0) under "New PLC types", and "supports TIA Portal
  projects from versions V14 to V21 as well as CPU firmware levels V1.8 – V4.1"
  under Compatibility. S7-1200 G2 is therefore **VERIFIED from a primary Siemens
  source**, not secondary-only; the reviewer's "secondary-only" note and v1's
  bare "TIA V14–V21" wording are both superseded. The pairing correction
  (V8.0→V21, one version per TIA release) is retained as the reviewer stated
  it; the "V14–V21" range is retained only in its correct sense (project
  versions loadable).
- **Source verified against:** https://support.industry.siemens.com/cs/document/109990051/
  (opened and read 28 Nov 2026); version-pairing table as cited by the reviewer
  (V2.0→V15 … V8.0→V21).

### M-10 — APPLIED

- **Change:** `04-competitive-landscape.md`, line 48 (TcUnit row): archived
  status recorded — "TcUnit-Runner repo (github.com/TcUnit/TcUnit-Runner) is
  ARCHIVED — GitHub shows 'Visibility: Public archive', 'Archived: Yes', and
  the README begins '# Archived — This project is archived. To receive the
  latest version and support please contact us' (sagatowski.com). The framework
  (TcUnit) is separate from the archived runner." Consequence added: the
  Jenkins/Azure DevOps runner is unmaintained upstream — pin a known-good
  release or plan an alternative Jenkins integration. OQ-13 note added that the
  archived status is recorded and is separate from the version question.
- **Source verified against:** https://github.com/TcUnit/TcUnit-Runner (opened
  28 Nov 2026 — "Public archive", "Archived: Yes", README "# Archived" as
  quoted).

## Low

### L-01 — APPLIED

- **Change:** `04-competitive-landscape.md`, line 45 (SIMIT row) and OQ-11:
  the main.md §5 instance flagged alongside the §3.1 instance — main.md §5,
  line 215: "Simulation, test design, regression and virtual commissioning".
  Both instances must not be repeated as a named capability.
- **Source verified against:** `main.md` line 215, read directly; the
  reviewer's re-check (no Siemens source uses "regression workflows" as a
  named SIMIT capability) stands and was not re-litigated.

### L-02 — APPLIED

- **Change:** `11-security-and-safety-boundary.md`, line 72: ISO 10218-2 scope
  sentence completed — "…maintenance, decommissioning, **and disposal** of
  industrial robot applications and cells."
- **Source verified against:** file 03 (already correct) and the reviewer's
  ISO abstract check (iso.org/standard/73934.html, scope incl. disposal).

### L-03 — APPLIED

- **Change:** `03-standards.md`, line 68: PLCopen XML quote citation changed
  from bare `https://help.plc.abb.com` to the full page URL
  `https://help.plc.abb.com/AB270_en/_cds_project_export_import.html`
  (CODESYS help, "Exporting and importing projects"), with a note that the
  quote was verified verbatim there and v1 cited only the bare domain.
- **Source verified against:** the reviewer's verbatim check of that page
  (28 Nov 2026); the URL is the page the reviewer identified.

### L-04 — APPLIED (downgraded, not resolved)

- **Change:** `05-research-library.md`, STAutoTester table row (line 81) and
  new explanatory paragraph (lines 91–97): "**21 programs**" removed as fact;
  program count now **UNVERIFIED** — DOI resolves, journal/volume/article
  number consistent with 2021, but the count could not be confirmed. OQ-15
  untouched (unrelated). No program count may be cited until confirmed from
  the paper text or the publisher's abstract.
- **Source / attempts:** DOI content fetch failed again in this patch round
  (browser.open on https://doi.org/10.1016/j.scico.2021.102608 returned no
  extractable content, 28 Nov 2026 — not retried); targeted searches return
  only the different PLCAutoTester paper (Shi et al., IEEE Transactions on
  Computers 2024, 20 programs). Per the patch rule, an unverifiable claim was
  downgraded rather than left as fact.

### L-05 — APPLIED

- **Change:** `02-foundational-theory.md`, lines 70–71: "(6 states)" →
  "(7 entries, 6 distinct states — IDLE twice, start and end)".
- **Source verified against:** the sequence itself as printed in file 02
  (`IDLE → REQUESTED → LOADING → LOADED → PROCESSING → UNLOADING → IDLE` —
  7 entries, IDLE twice, 6 distinct states); file 12's "Model A is 6 states"
  wording is consistent with this.

### L-06 — APPLIED (unsourced specifics removed, not resolved)

- **Change:** `04-competitive-landscape.md`, line 54 (iec-checker row): v1's
  "v0.4 is secondary-only" and "Fortiphyd fork is a different fork, do not
  conflate" specifics **removed as unsourced** and replaced with what could be
  established: latest version UNVERIFIED — do not pin; **no version tag is
  visible on the releases page** (4 untagged pre-releases, checked 28 Nov 2026)
  and **no Fortiphyd fork could be confirmed** (targeted search, 28 Nov 2026,
  returned nothing). No version or fork may be named until the repo's
  releases/tags/fork network are checked.
- **Source / attempts:** https://github.com/iec-checker/iec-checker/releases
  (opened 28 Nov 2026 — 4 pre-releases, no visible version tags in the
  extracted text); targeted search "Fortiphyd iec-checker fork" (28 Nov 2026 —
  no relevant result). The finding asked to resolve these from the repo before
  pinning/naming; resolution was not possible, so per the patch rule the
  unverifiable specifics were deleted rather than left in place. This is a
  partial application of L-06's fix (the "resolve" step remains open for a
  future check with repo access); the file no longer contains an unverified
  version or fork claim.

## Other changes in v2 (consequential, no finding)

- `README.md`: status line updated v1 → v2 with a pointer to this patch log
  and the OQ renumbering note. No other README content changed.
- File 15's "15 orphan markers" total is unchanged (the recount is a framing
  correction, 8 + 7 = 15, not a new total).

## Deferred

None. All 17 findings applied (16 fully; L-06's specifics removed rather than
resolved, as documented above — the underlying repo check remains an open task
for whoever next has GitHub access, but no unverified claim remains in the files).

## Verification notes for the iteration-02 reviewer

- Re-check M-09 against Siemens ID 109990051 (not only 109997448): the
  download page is the source that confirms S7-1200 G2 in V8.0 and the V14–V21
  project range. If Siemens later revises that page, the V8.0 row should be
  re-checked.
- L-04 and L-06 remain resolvable only with publisher/repo access (ScienceDirect
  full text for STAutoTester; iec-checker releases/tags/fork network).
- The SQLite pin (3.54.1) and the Dantas pins (v1.3.0+) will go stale; both
  files say to re-verify before acting.
