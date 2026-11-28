# RESEARCH — Phase 5: Execution Backends

Research cut-off for this ledger: **28 November 2026**.
Checked: **28 November 2026**. All sources below are primary sources only
(the vendor's own documentation, the project's own releases page, or the
author's own publication), except where a source is explicitly labelled
secondary. Versions and statuses are recorded as found on the check date;
anything that could not be verified is labelled **UNVERIFIED** or written as
an open verification task, not a fact.

Items already verified in `docs/context/` v5 are cited to the context file
and were re-checked where a fresh primary-source check was possible in this
pass; the re-check result is stated per item. Context v5 itself had NO fresh
independent review (see `docs/context/_review/FINALIZATION.md`), so no
context claim is repeated here without either a re-check or an explicit
"as recorded in context v5" marker.

## 1. Execution backends (re-verified 28 Nov 2026)

| Item | Finding | Source |
|---|---|---|
| Beremiz latest | **v1.6.2 released 08 Nov 2026** (commit b857b7f; v1.6.1 31 Oct 2026). Open-source IEC 61131-3 IDE/runtime; PLCopen XML; CLI; compiles PLC to C then native. **VERIFIED** (GitHub releases, checked 28 Nov 2026). | https://github.Com/beremiz/beremiz/releases ; https://beremiz.org/download |
| PLCSIM Advanced V8.0 | TIA Portal V21-era release; simulates S7-1500 / ET 200SP / ET 200pro / Drive Controller / Software-Open Controllers and newly added S7-1200 G2 (firmware V4.1; V1.0 also supported); loads TIA projects V14–V21, CPU firmware V1.8–V4.1; trial licence 21 days. **VERIFIED** (Siemens download page ID 109990051, checked 28 Nov 2026). | https://support.industry.siemens.com/cs/document/109990051/simatic-s7-plcsim-advanced-v8.0-download-incl.-trial-license-?lc=en-ww |
| PLCSIM Advanced V8.0 → TIA V21 pairing | Corroborated by Siemens ID 109997336: FW V4.1 "can only be programmed with the TIA Portal version V21", and "PLCSIM Advanced V8.0 Support S7-1200 G2 for simulation scenarios". **VERIFIED** (Siemens, checked 28 Nov 2026). Earlier pairing legs (V2.0→V15 … V7.0→V20) **UNVERIFIED from a primary Siemens source** — the only pairing table found is a secondary article (linuxthai.org); do not cite the full chain as verified. | https://support.industry.siemens.com/cs/document/109997336/cpu-firmware-version-4-1-for-the-simatic-s7-1200-g2-controller-generation-?dti=0&lc=en-US ; context 04 |
| TIA Portal Test Suite Advanced V21 | Application test (AAA) for S7-1500 and S7-1200 G2 with PLCSIM Advanced; system test (Arrange–Wait–Assert) via OPC UA, SIL with PLCSIM Advanced, HIL on S7-1200/S7-1500. Trial version available for 21 days. **VERIFIED** (Siemens SiePortal + TIA docs, checked 28 Nov 2026). | https://sieportal.siemens.com/en-ww/products-services/10370473 ; https://support.industry.siemens.com/cs/document/109990055/sales-and-delivery-release-for-tia-portal-test-suite-advanced-v21?lc=en-ww ; https://docs.tia.siemens.cloud/r/en-us/v21/tia-portal-test-suite/system-test/introduction-to-system-test (v21 docs page re-checked in the iteration-01 patch — confirms Arrange–Wait–Assert) |
| CODESYS Test Manager 5.2.0.0 | Released **11 Nov 2026** ("Enables the usage of the Test Manager in noUI mode for CI/CD workflows"). Requires CODESYS V3.5 SP19 Patch 3+; `--noUI` requires SP22+ and only with the new `--runtest` syntax; `--noUI` still requires a Windows desktop session and modal dialogs may still appear. Requires CODESYS Development System V3.5.19.30+; part of the CODESYS Professional Developer Edition bundle. Reports HTML and/or XML; exit code reports failure to the pipeline. **VERIFIED** (CODESYS online help + release page + Store, checked 28 Nov 2026). | https://www.codesys.com/ecosystem/release-lifecycle/releases-updates/test-manager/ ; https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_command_line_noui.html ; https://store.codesys.com/en/codesys-test-manager.html |
| TcUnit | Community open-source xUnit for TwinCAT 3 (FB_TestSuite, Runner for Jenkins/Azure DevOps, MIT licence); **NOT a Beckhoff product**; latest version **UNVERIFIED** — do not pin. TcUnit-Runner repo (github.com/TcUnit/TcUnit-Runner) is **ARCHIVED** (GitHub "Archived: Yes"; README begins "# Archived — This project is archived."). **VERIFIED in context v5 (file 04)**; not re-fetched in this pass. | context 04 |
| PLCverif | CERN open-source model-checking platform for PLC code (open source since Sep 2020; arXiv:2203.17253). Latest version **UNVERIFIED** — no version number was established from a primary source in this pass (search 28 Nov 2026 returned the 2021–2022 status papers and the 2025 collaboration slides, no release version). Do not pin a version. | context 04; https://arxiv.org/abs/2203.17253 ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ |
| iec-checker | Open-source static analyser for IEC 61131-3; 26 PLCopen guidelines; ST / PLCopen XML / SEL XML; JSON for CI. Latest version **UNVERIFIED** — no version tag visible on the releases page (4 untagged pre-releases, checked 28 Nov 2026 per context 04); no Fortiphyd fork could be confirmed. Do not pin a version or name a fork. | context 04; https://iec-checker.github.io/docs/intro/ |
| SIMIT "regression workflows" | **NOT found as a named capability** (context 04, PARTIALLY VERIFIED). Do not repeat "regression workflows" as a SIMIT capability (applies to the §3.1 instance and the main.md §5 instance). | context 04 (OQ-11) |
| Visual Components tiering | PLC/robot connectivity verified, but **Premium / Premium OLP tier-gated in v5.0/5.1; Essentials lost the OPC UA connector in v5.0** (context 04, PARTIALLY VERIFIED). Do not claim connectivity is available in every tier. | context 04 (OQ-12) |
| Dantas et al. 2026 (benchmark, for spike evaluation context) | arXiv:2609.18994 (50 programs, 83 variants, arXiv version). Zenodo has since grown — pin arXiv + a Zenodo release **v1.3.0 or later (never v1.2.0)** before any benchmark use; v1.5.2 published 27 Nov 2026 (record 24573176, DOI 10.5281/zenodo.24573176). **Not a ready-made regression-selection benchmark** (system_design §15.3). | context 05 (§2); https://arxiv.org/abs/2609.18994 |
| ISSRE 2023 (selection precedent) | Ugarte Querejeta et al., ISSRE 2023, DOI 10.1109/ISSRE59848.2023.00040. Precise figure: FRTD first-order mutants, **8h 07m 44s → 44m 11s** with fitness f7 (FDC + CCC + TET), same fault detection for FDC-based combinations only; TIA Portal + PLCSIM Advanced. **VERIFIED in context v5 (file 05)**. | context 05 (§1) |

## 2. Contract/spec formats relevant to backend integration

- Siemens system test: Arrange–Wait–Assert via OPC UA (see Phase 4 RESEARCH.md §1 for the verified pattern and the AAA distinction).
- CODESYS Test Manager: test scripts in a repository; HTML/XML reports; `--runtest` CLI (see §1 above).
- PLCopen XML (IEC 61131-10): exchange format; CODESYS documentation states its PLCopen XML exchange covers a subset of project elements and does not guarantee 100% compatibility (main.md §4).
- Evidence formats (§11.2): JSON manifest, JSONL/NDJSON traces, JUnit XML, HTML report; hashes of generated artifacts without claiming hashing alone proves correctness or a signed chain of custody (§11.2).

## 3. How top projects structure phased plans

Structure copied from the FlexCore ledger template (read-only):
`~/workspace/energy-flexcore/ledger/README.md`, `MASTER_LEDGER.md`,
`phase-00-product-freeze/ledger_phase_0.md` — subtask format (objective,
trace, inputs, steps, deliverable, acceptance criteria, owner role,
dependencies, verification method, risks), unchecked `- [ ]` boxes, stable
`P<N>.<nn>` IDs, PLAN/CONTEXT/RESEARCH/CHECKLIST per phase, handover as the
last subtask of each phase. The template's *format* is copied; none of its
*content* (FlexCore/VPP) is reused.

**Count note:** system_design §17's winner-criteria list contains **eight**
bullet items (real-source access; controller semantics; automated execution;
I/O control; deterministic initialisation; trace collection; licensing/
redistribution feasibility; contributor accessibility). P5.20 records all
eight; do not cite "seven criteria" as the §17 list.

## 4. Open verification tasks (from this pass)

- **OVT-5.1:** Re-verify Beremiz, PLCSIM Advanced, TIA Test Suite, and CODESYS Test Manager versions at implementation time — versions move; this file is a 28 Nov 2026 snapshot (P5.29 owns the rule).
- **OVT-5.2:** Pin TcUnit, PLCverif, and iec-checker versions from their primary sources at implementation time; do not pin from this file (OQ-13).
- **OVT-5.3:** Re-check the TcUnit-Runner archived status and the Visual Components tier boundaries before promising any TwinCAT CI path or Visual Components integration (OQ-12, OQ-13).
- **OVT-5.4:** Verify the earlier PLCSIM Advanced pairing legs (V2.0→V15 … V7.0→V20) against Siemens primary sources before citing any of them (context 04).
- **OVT-5.5:** Confirm the SIMIT "regression workflows" wording against a Siemens primary source before restoring it (OQ-11).

## 5. Salvage note (old ledger)

The old Workcell CI ledger was deleted on Krishna's order (trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda) and was **not restored and not consulted** in this pass. Nothing was salvaged from it. All research above comes from the sources listed in this file.
