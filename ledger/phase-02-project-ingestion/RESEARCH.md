# RESEARCH — Phase 2: Project Ingestion / PLC Frontends

Research cut-off for this ledger: **28 November 2026**.
Checked: **28 November 2026**. All sources below are primary sources only
(the language/tool project's own docs, release notes, or repository), except
where a source is explicitly labelled secondary. Versions and statuses are
recorded as found on the check date; anything that could not be verified is
labelled **UNVERIFIED** or written as an open verification task, not a fact.

Nothing was salvaged from the deleted old ledger
(trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda); all research below
is fresh work from this pass.

## 1. PLCopen XML / IEC 61131-10 — VERIFIED (context 03, carried)

| Item | Finding | Source |
|---|---|---|
| IEC 61131-10 Ed. 1 | Published **2019-04** (month precision only). Do not cite 2019-04-24 as an IEC-verified date. The standard defines PLCopen XML as the exchange format for IEC 61131-3 projects. | IEC catalogue entry, via context 03 (VERIFIED 28 Nov 2026) |
| TC6 schema | The Rust `plcopen` crate targets **TC6 v2.01**. | Rust `plcopen` crate docs (see §5) |
| CODESYS subset | "PLCopen XML defines a subset of the elements known in CODESYS. 100% compatibility is thus not guaranteed." — verified verbatim quote. | CODESYS documentation, via context 03 / Phase 0 P0.10 |

**Implication:** P2.02 accepts TC6 v2.01 and rejects other versions with
UNSUPPORTED; P2.20 records the per-vendor subset limits.

## 2. RuSTy — VERIFIED

| Item | Finding | Source |
|---|---|---|
| RuSTy (plc-lang/rusty) | ST compiler using LLVM; "most of IEC 61131-3 ST supported". **LGPLv3**. | Project docs, https://github.com/PLC-lang/rusty |
| Latest release | **v1.0.5, 2026-09-14** | https://github.com/PLC-lang/rusty/releases/tag/v1.0.5 |
| Graphical bodies | CFC transpiler rewrite in progress (**PR #1808, Jul 2026**); graphical-body transpilation is NOT a finished capability. Do not assume FBD/LD/SFC parsing. | GitHub PR #1808 |

**Implication:** P2.04 evaluates RuSTy as an ST analysis source (AST/diagnostics),
not as a code generator, and records the graphical limit.

## 3. MatIEC — VERIFIED (capability), UNVERIFIED (version)

| Item | Finding | Source |
|---|---|---|
| MatIEC (beremiz/matiec) | **GPL-3.0**. `iec2c` / `iec2iec` translate ST/IL/SFC to C / back to IEC. Based on the IEC 61131-3 **2nd Ed. final draft (2001-12-10)** — record the edition gap vs Ed. 4 (2025). | GitHub README, https://github.com/beremiz/matiec |
| Version | **No version confirmed** in this pass — UNVERIFIED. Do not pin a version. | — (no release found) |

**Implication:** P2.04 evaluates MatIEC with the 2001-edition basis recorded;
P2.31 re-checks for a version at execution time.

## 4. Beremiz — VERIFIED (upstream release date confirmed in iteration-01)

| Item | Finding | Source |
|---|---|---|
| Beremiz v1.6.2 | **v1.6.2, published 2026-11-08 — VERIFIED in iteration-01 via the GitHub releases API** (Beremiz/Beremiz). Corroborated in this pass via the ALT Linux build record 9 Nov 2026 (beremiz.git 1.6.2-alt1). | GitHub releases API (iteration-01 check); ALT Linux build record (downstream) |
| Licences | IDE GPLv2-or-later; Python runtime LGPLv2.1-or-later; C++ runtime GPLv3-or-later. | Beremiz project docs |
| PLCopen XML | Beremiz uses PLCopen TC6 XML and compiles via MatIEC. | Beremiz project docs |

**Implication:** P2.03 evaluates the Beremiz editor as a parser option; P2.28 records v1.6.2 (published 2026-11-08, VERIFIED in iteration-01) if Beremiz supplies a fixture.

## 5. PLCopen XML parsers — VERIFIED (capability), mixed (versions)

| Item | Finding | Source |
|---|---|---|
| Python `plcopen` | **1.0.1, PyPI, 26 Jan 2023.** xsdata-based, CODESYS-specific classes. Old — record the age in the evaluation. | PyPI, https://pypi.org/project/plcopen/ |
| Rust `plcopen` (radevgit/plc) | TC6 v2.01, quick-xml + serde, ST extraction, `from_str_secure`, round-trip. Latest version **UNVERIFIED** in this pass (DeepWiki secondary summary only). | DeepWiki summary — **secondary**; re-verify from the repo in P2.03 |
| PLCreX / blark | blark 0.5.0 with xmlschema (per the secondary summary). ST grammar via lark. Version/status from a **secondary** source — re-verify from the repo in P2.04. | Secondary summary |
| ironplc | Rust prototype IEC 61131-3 compiler + bytecode runtime (per the secondary summary). Evaluate as a prototype, not a production parser. | Secondary summary |

**Implication:** P2.03/P2.04 re-verify every version from the primary source
before deciding. No parser version is pinned in this ledger.

## 6. iec-checker — VERIFIED (capability), UNVERIFIED (version)

| Item | Finding | Source |
|---|---|---|
| iec-checker | Open-source static analyser for IEC 61131-3. **26 PLCopen guideline checks.** ST, PLCopen XML, SEL XML input; JSON output for CI; ST dialect compatible with MatIEC. | Project README (primary source) |
| Version | **UNVERIFIED** — no version tag visible on the releases page (4 untagged pre-releases). A downstream reference (PLCreX docs) names a `v0.4` Windows binary — that is a downstream reference, not a verified upstream release. Do not pin a version. | Project releases page (no tag found) |

**Implication:** P2.05 evaluates iec-checker as a subprocess analysis input
and names the exact binary/commit it ran — never a version number.

## 7. PLCverif / ESBMC-PLC — VERIFIED (capability), UNVERIFIED (versions)

| Item | Finding | Source |
|---|---|---|
| PLCverif | CERN, open source since **Sep 2020**. ST support, CBMC backend. Status paper arXiv:2203.17253. Latest version **UNVERIFIED** — no release page confirmed in this pass. | CERN PLCverif pages; arXiv:2203.17253 |
| ESBMC-PLC | Research prototype. arXiv:2606.15461v2. Explicit LD subset; 241 labelled LD variants; proves 127 safe. Does NOT verify LD generally. | arXiv:2606.15461v2 |
| ESBMC-PLC+ | arXiv:2606.23870. Unified framework (textual LD, graphical LD, ST/SCL via MatIEC), presented as a PLCverif successor. **Paper to read, not a tool to adopt** — its status as a released tool was not verified in this pass. | arXiv:2606.23870 |

**Implication:** P2.06 decides the use of these tools narrowly (analysis input
or conformance reference only) and pins nothing.

## 8. Dantas benchmark — VERIFIED (context 05, carried)

| Item | Finding | Source |
|---|---|---|
| arXiv | **arXiv:2609.18994**, submitted 17 Jul 2026. Manuscript corpus: 50 programs / 83 variants. | arXiv |
| Zenodo pin | Pin **v1.3.0 or later (DOI 10.5281/zenodo.23762691)**. **NEVER v1.2.0** (58 LLM-generated benchmarks the manuscript excludes; authors: "Please cite v1.3.0 … and not this release"). Pin by record/DOI, not by version string alone (two records were labelled v1.5.0 on 27 Nov 2026; v1.5.2, record 24573176, DOI 10.5281/zenodo.24573176, published 27 Nov 2026). | Zenodo records, via context 05 (VERIFIED 28 Nov 2026) |
| Use | Parser/import/verification conformance input — NOT a regression-selection benchmark (§15.3). | system_design §15.3 |

**Implication:** P2.07 re-verifies the Zenodo state at execution time and pins
by record/DOI.

## 9. OpenPLC Runtime — secondary only, UNVERIFIED

| Item | Finding | Source |
|---|---|---|
| OpenPLC Runtime v4.4.0 (25 Nov 2026) | Reported by a **secondary** source (selfhost.directory) only. **UNVERIFIED from a primary source** in this pass. | selfhost.directory — **secondary** |

**Implication:** OpenPLC is not an evaluation option in this phase until a
primary source is checked. P2.31 re-checks if it becomes relevant.

## 10. Cut-off check (P2.31 evidence)

| Claim in Phase 2 | Source | Changed after 28 Nov 2026 cut-off? |
|---|---|---|
| RuSTy v1.0.5 (2026-09-14) | GitHub releases | No change found as of 28 Nov 2026; re-verify at evaluation time (P2.04) |
| Python `plcopen` 1.0.1 (26 Jan 2023) | PyPI | No change found as of 28 Nov 2026; re-verify at evaluation time (P2.03) |
| iec-checker: no version tag | Project releases page | No change found as of 28 Nov 2026; re-verify at evaluation time (P2.05) |
| Dantas v1.5.2 (27 Nov 2026) | Zenodo | Pinned by record/DOI at execution time (P2.07); re-verify at execution time |
| IEC 61131-10 Ed. 1 (2019-04) | IEC catalogue | Stable; month precision only |
| NIST SP 800-82 Rev. 4 | Draft, comment period to 30 Nov 2026 | **Re-check after 30 Nov 2026** (P2.31) if cited |

No Phase 2 foundation decision is invalidated by a post-cut-off change found
in this check.

## 11. Sources NOT used / not verified

- **UNVERIFIED items carried into Phase 2 as spikes (not facts):** Rust `plcopen` crate latest version (secondary only); PLCreX/blark version (secondary only); ironplc status (secondary only); MatIEC version; iec-checker version; PLCverif version; ESBMC-PLC+ tool status; OpenPLC Runtime v4.4.0 (secondary only); OQ-09 task-configuration sentences (UNVERIFIED in context 03).
- **ASSUMPTION:** none in this file. Every dated claim above names its source. Where a date could not be confirmed from a primary source, the entry says so instead of asserting the date.
