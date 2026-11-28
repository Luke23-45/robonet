# RESEARCH — Phase 8: Multiple Backends + Level 3

Research cut-off for this ledger: **28 November 2026**. Checked: **28 November 2026**.
All sources below are primary sources only (the vendor's own documentation, the
specification itself, or the publisher), except where a source is explicitly
labelled secondary or UNVERIFIED. Items carried from context v5 (28 Nov 2026) are
marked as such and were re-checked where a fresh primary source was reachable in
this pass.

## 1. Beremiz — open reference runtime (verified)

| Item | Finding | Source |
|---|---|---|
| Identity | Open-source IEC 61131-3 IDE and runtime; IDE (GPL), runtime (LGPL); compiles PLC programs to C, then native code; PLCopen TC6 XML project storage | https://beremiz.org/ (primary) |
| Version | **v1.6.2 released 08 Nov 2026** (v1.6.1 31 Oct) — carried from context 09 (VERIFIED 28 Nov 2026); **re-verify at build time** | Context 09 |
| Rule | Results labelled as results *for that runtime*; not proof of Siemens/Beckhoff/CODESYS equivalence | system_design §10.2; context 09 |

## 2. Siemens PLCSIM Advanced V8.0 / TIA Portal V21 (verified, primary)

| Item | Finding | Source |
|---|---|---|
| Product | SIMATIC S7-PLCSIM Advanced V8.0 — virtual S7-1500, S7-1200 G2 (new in V8.0), ET 200SP, ET 200pro, Drive Controller, Software/Open Controllers | Siemens Industry Online Support, entry ID 109990051, https://support.industry.siemens.com/cs/document/109990051/simatic-s7-plcsim-advanced-v8.0-download-incl.-trial-license-?lc=en-ww |
| Compatibility | TIA Portal projects V14–V21; CPU firmware V1.8–V4.1; API versions V3.0–V8.0; SIMIT compatibility from SIMIT V11.3 SP2 | Same entry |
| Pairing | V8.0 → V21 corroborated by Siemens ID 109997336; earlier pairing legs (V2.0→V15 … V7.0→V20) **UNVERIFIED** from a primary Siemens source | Context 09 |
| Trial | 21-day trial licence | Same entry |
| System tests | TIA Portal Test Suite supports Arrange–Wait–Assert system tests through OPC UA, SIL via PLCSIM Advanced, HIL on supported S7 controllers; test-case import/export APIs | system_design §3.1 (citing Siemens Test Suite docs) — the Test Suite docs themselves were not re-opened in this pass; the PLCSIM facts above are the verified core |

## 3. CODESYS Test Manager — headless CI (verified, primary)

| Item | Finding | Source |
|---|---|---|
| CLI | `--runtest` entry point; `--testrepositorylocation`, `--testscript`, `--testreportfolder`, `--testscriptversion`, `--tester`, `--testreportformat` (None/Html/Xml), `--testprogress` | CODESYS online help, https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_command_line_noui.html |
| Requirements | V3.5 SP19 Patch 3+ and Test Manager 5.2.0.0+ for `--runtest`; `--noUI` requires V3.5 SP22+ (only with `--runtest`) | Same page |
| CI use | Command-line runs without user interaction; GitLab CI/CD or Jenkins; exit code reports failures; reports as HTML/XML | CODESYS Test Manager data sheet, https://us.store.codesys.com/media/n98_media_assets/files/2101000003-F/2/CODESYS%20Test%20Manager_en.pdf |
| PLCopen XML limit | "PLCopen XML defines a subset of the elements known in CODESYS. 100% compatibility is thus not guaranteed." | CODESYS help, https://help.plc.abb.com/AB270_en/_cds_project_export_import.html (verified verbatim, context 03) |

## 4. Visual Components 5.1 — Level 3 simulation candidate (verified, vendor primary)

| Item | Finding | Source |
|---|---|---|
| Product | Visual Components 5.1 — 3D manufacturing simulation, robot offline programming, PLC validation, virtual commissioning; 2,350+ robot models; 4,000+ components | Vendor: https://www.visualcomponents.com/blog/manufacturing-simulation-software-what-to-look-for-in-2026/ |
| PLC connectivity | OPC UA, Beckhoff ADS, Siemens S7 physical PLCs, PLCSIM Advanced, Allen-Bradley (Rockwell), LS Electric; synchronisation with WinMOD and SIMIT | Same vendor page |
| Status here | **Evaluation candidate only (P8.14).** No capability is assumed from the vendor page; the evaluation scores it against the Level 3 criteria with evidence | system_design §2, §3.1 |

## 5. Siemens SIMIT — virtual commissioning (secondary in this pass — verify before relying)

| Item | Finding | Source |
|---|---|---|
| Product | SIMIT — simulation, testing, virtual commissioning, controller coupling (per the foundations; 'regression workflows' wording NOT restored — see OQ-11) | system_design §3.1; main.md §5 |
| Status here | **UNVERIFIED in this pass** — no SIMIT primary page was opened for version/licensing/connectivity facts in this ledger pass. P8.14 must verify SIMIT against Siemens' own documentation before scoring it; until then, every SIMIT fact in Phase 8 is UNVERIFIED | Context 14 (OQ-11: SIMIT "regression workflows" — reworded; restore only on a primary source) |

## 6. Open verification tasks (UNVERIFIED — subtasks are spikes, not facts)

| Item | Status | Owning subtask |
|---|---|---|
| Beckhoff TwinCAT current version; TcUnit version/capabilities; TwinCAT CI execution route | **UNVERIFIED** | P8.04 |
| PLCverif / iec-checker latest versions | **UNVERIFIED** (OQ-13) | P8.04 |
| Machineering iPhysics — version, connectivity, licensing | **UNVERIFIED** in this pass | P8.14 |
| SIMIT — version, connectivity, licensing, "regression workflows" wording | **UNVERIFIED** in this pass (see §5) | P8.14 |
| Dantas Zenodo release to pin (arXiv 2609.18994 is pinned; Zenodo has grown since the arXiv version) | **VERIFIED in iteration-01 (Zenodo API): v1.5.2, record 24573176, DOI 10.5281/zenodo.24573176, published 2026-11-27, `is_last: true`, 117 benchmarks / 186 variants** — pin this record (OQ-15) | P8.22 |
| NIST SP 800-82 Rev. 4 status after 30 Nov 2026 | **UNVERIFIED after 28 Nov 2026** (OQ-10) | CONTEXT.md open question 12 |
| Siemens TIA Portal Test Suite docs (Arrange–Wait–Assert via OPC UA) | Carried from system_design §3.1; **not re-opened in this pass** — re-verify before a Siemens system-test adapter relies on it | P8.02 |

## 7. Dantas et al. 2026 benchmark (carried from context 05/13, VERIFIED 28 Nov 2026)

| Item | Finding | Source |
|---|---|---|
| Identity | Dantas, Cordeiro & Junior (2026), *A Benchmark Suite and Ground-Truth Methodology for Formal Verification of IEC 61131-3 Ladder Diagram Programs* | arXiv:2609.18994, https://arxiv.org/abs/2609.18994 |
| Contents | 50 programs, 83 variants (arXiv version), ST + LD representations, known verification properties, recorded ground truth | Same arXiv record; context 05/13 |
| Zenodo | Zenodo release has grown since the arXiv version — **pin a specific Zenodo release before use** (OQ-15); Dantas Zenodo v1.5.2 (27 Nov 2026, record 24573176, DOI 10.5281/zenodo.24573176) — **VERIFIED in iteration-01 via the Zenodo API**; pin record 24573176 before use | Iteration-01 review (Zenodo API, record 24573176) |
| Use limit | Parser/import/verification conformance input ONLY — **not** a ready-made regression-selection benchmark (§15.3) | system_design §15.3; context 13 |

## 8. Sources NOT used / not verified

- No blog summary was used as a source for what a vendor product does, except
  where labelled secondary above. The primary facts are the vendor/spec pages
  themselves.
- **Salvage from the old (deleted) ledger:** none. The old ledger was not read
  in this task (trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda); no
  research note was salvaged from it.
- **ASSUMPTION:** none asserted as fact in this file. Where a choice is a
  Workcell CI decision (evaluation criteria, D_M rule, corpus ownership), it is
  labelled as a decision.
