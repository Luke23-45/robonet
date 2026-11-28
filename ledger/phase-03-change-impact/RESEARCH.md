# RESEARCH — Phase 3: Change-Impact Analysis and Dependency Graph

Research cut-off for this ledger: **28 November 2026**.
Checked: **28 November 2026**. All sources below are primary sources only
(the publisher, the standards body, or the author's own publication), except
where a source is explicitly labelled secondary. Versions and statuses are
recorded as found on the check date; anything that could not be verified is
labelled **UNVERIFIED** or written as an open verification task, not a fact.

Items already verified in `docs/context/` v5 are cited to the context file
and were re-checked where a fresh primary-source check was possible in this
pass; the re-check result is stated per item. Context v5 itself had NO fresh
independent review (see `docs/context/_review/FINALIZATION.md`), so no
context claim is repeated here without either a re-check or an explicit
"as recorded in context v5" marker.

## 1. Slicing / regression-test-selection literature (re-verified 28 Nov 2026)

| Item | Finding | Source |
|---|---|---|
| Weiser 1984, "Program Slicing" | Mark Weiser, *IEEE Transactions on Software Engineering*, SE-10(4):352–357, July 1984. DOI: 10.1109/TSE.1984.5010248. Abstract (ACM DL): slicing decomposes programs by data-flow and control-flow analysis; a slice is an independent program faithfully representing the original within the specified behaviour subset; finding statement-minimal slices is in general unsolvable, but data-flow analysis suffices for approximate slices. **VERIFIED** (ACM DL + OpenAlex record, checked 28 Nov 2026). | https://dl.acm.org/doi/10.1109/TSE.1984.5010248 ; https://api.openalex.org/works/doi:10.1109%2FTSE.1984.5010248 |
| Rothermel & Harrold 1997, "A Safe, Efficient Regression Test Selection Technique" | Gregg Rothermel and Mary Jean Harrold, *ACM Transactions on Software Engineering and Methodology*, 6(2):173–210, April 1997. DOI: 10.1145/248233.248262. Abstract (ACM DL): algorithms construct control-flow graphs for a procedure/program and its modified version and select tests that execute changed code; "We prove that, under certain conditions, the set of tests our technique selects includes every test from the original test suite that can expose faults in the modified procedure or program. Under these conditions our algorithms are safe." **VERIFIED** (ACM DL + Purdue PDF of the paper, checked 28 Nov 2026). | https://dl.acm.org/doi/10.1145/248233.248262 ; https://www.cs.purdue.edu/homes/xyzhang/fall07/Papers/p173-rothermel.pdf |
| Rothermel & Harrold qualification | The safety result is proven under stated conditions for controlled regression testing; the paper distinguishes safety from precision. The design's "uncontrolled circumstances" wording is a paraphrase, NOT a quotation from the paper (context 02). **VERIFIED as a design statement**; do not quote the paraphrase as paper text. | system_design §5.1; context 02 (§5.1) |
| Ramadge & Wonham 1987 | Ramadge, P. J. & Wonham, W. M., "Supervisory Control of a Class of Discrete Event Processes", *SIAM Journal on Control and Optimization*, 25(1):206–230. DOI: 10.1137/0325013. **VERIFIED in context v5 (file 02)**; not re-fetched in this pass — re-verify against the publisher before citing page numbers in any implementation document. | context 02 (§5.2) |
| Murata 1989 | Murata, T., "Petri Nets: Properties, Analysis and Applications", *Proceedings of the IEEE*, 77(4):541–580. DOI: 10.1109/5.24143. **VERIFIED in context v5 (file 02)**; not re-fetched in this pass. | context 02 (§5.3) |
| Alur & Dill 1994 | Alur, R. & Dill, D. L., "A Theory of Timed Automata", *Theoretical Computer Science*, 126(2):183–235. DOI: 10.1016/0304-3975(94)90010-8. **VERIFIED in context v5 (file 02)**; not re-fetched in this pass. | context 02 (§5.4) |
| Lamport 1994 | Lamport, L., "The Temporal Logic of Actions", *ACM Transactions on Programming Languages and Systems*, 16(3):872–923. DOI: 10.1145/177492.177726. **VERIFIED in context v5 (file 02)**; not re-fetched in this pass. **Attribution flag:** the six temporal operators in §5.5 are the design's invention, NOT Lamport's. | context 02 (§5.5) |
| Ugarte Querejeta et al. 2023 (ISSRE) | "Search-based Test Case Selection for PLC Systems using Functional Block Diagram Programs", *IEEE ISSRE 2023*, pp. 228–239. DOI: 10.1109/ISSRE59848.2023.00040. Precise figure (context 05, verified): FRTD first-order mutants, **8h 07m 44s → 44m 11s** with fitness f7 (FDC + CCC + TET), same fault detection **for FDC-based combinations only**; executed in TIA Portal + PLCSIM Advanced; 3 reactor-protection case studies, two 29-block cases (FFTD, FRTD). main.md's "8 hours → 44 minutes" headline drops the 7 minutes — do not cite the rounded form. **VERIFIED in context v5 (file 05)**; not re-fetched in this pass. | context 05 (§1); https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6290/Search-based%20Test%20Case%20Selection%20for%20PLC%20Systems%20using%20Functional%20Block%20Diagram%20Programs.pdf?isAllowed=n&sequence=1 |
| Dantas, Cordeiro & Junior 2026 | "A Benchmark Suite and Ground-Truth Methodology for Formal Verification of IEC 61131-3 Ladder Diagram Programs", arXiv:2609.18994, submitted 17 Jul 2026. arXiv version: 50 programs, 83 variants. **Version warning (context 05):** Zenodo has since grown — pin arXiv 2609.18994 + a Zenodo release **v1.3.0 or later (never v1.2.0)** before any benchmark use; by 28 Nov 2026 the suite was at v1.5.2 (27 Nov 2026, record 24573176, DOI 10.5281/zenodo.24573176), 117 benchmarks / 186 variants. **Not a ready-made regression-selection benchmark** (system_design §15.3). | context 05 (§2); https://arxiv.org/abs/2609.18994 |
| TUM 2014 study (main.md §2) | **UNVERIFIED as cited** (no author/title/venue in main.md). Candidate identification in context 05 (v4): Ulewicz, Schütz & Vogel-Heuser, "Software changes in factory automation: Towards automatic change based regression testing", IECON 2014, pp. 2617–2623, DOI 10.1109/IECON.2014.7048875 — title/venue/year/pages/DOI/authorship/affiliation verified against the OpenAlex record; the paper text itself has NOT been read, so this is a candidate identification for OQ-14, not a verified citation. Do not use as evidence. | context 05 (§5); context 14 (OQ-14) |

**Implication for Phase 3:** the slicing/RTS literature justifies dependency-following and conservative selection, but none of it proves PLC selection safe outside its stated conditions. P3.16–P3.17 record the limits; P3.21–P3.24 implement the conservative consequences.

## 2. PLC test tools relevant to selection validation (re-verified 28 Nov 2026 where stated)

| Item | Finding | Source |
|---|---|---|
| CODESYS Test Manager CLI | New `--runtest` CLI syntax; requires CODESYS V3.5 SP19 Patch 3+ and Test Manager 5.2.0.0+; `--noUI` requires SP22+ and is supported only with the new `--runtest` syntax; `--noUI` still requires a Windows desktop session and modal dialogs may still appear. Test Manager 5.2.0.0 released 11 Nov 2026 ("Enables the usage of the Test Manager in noUI mode for CI/CD workflows"). **VERIFIED** (CODESYS online help + release page, checked 28 Nov 2026). | https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_command_line_noui.html ; https://www.codesys.com/ecosystem/release-lifecycle/releases-updates/test-manager/ |
| Siemens TIA Portal Test Suite | System test: Arrange–Wait–Assert via OPC UA; SIL with PLCSIM Advanced; HIL on S7-1200/S7-1500. Application test: Arrange–Act–Assert (AAA) with PLCSIM Advanced. **Do NOT attribute AAA to system test.** Test Suite Advanced V21 (with PLCSIM Advanced V8.0 bundle) current. **VERIFIED** (Siemens TIA docs + SiePortal, checked 28 Nov 2026; v21 docs pages re-checked in the iteration-01 patch — system-test page confirms Arrange–Wait–Assert, application-test page confirms Arrange–Act–Assert). | https://docs.tia.siemens.cloud/r/en-us/v21/tia-portal-test-suite/system-test/introduction-to-system-test ; https://docs.tia.siemens.cloud/r/en-us/v21/tia-portal-test-suite/application-test/introduction |
| PLCSIM Advanced V8.0 | TIA Portal V21-era release; simulates S7-1500 / ET 200SP / ET 200pro / Drive Controller / Software-Open Controllers and newly added S7-1200 G2 (firmware V4.1; V1.0 also supported); loads TIA projects V14–V21, CPU firmware V1.8–V4.1. **VERIFIED** (Siemens download page ID 109990051, checked 28 Nov 2026). V8.0→V21 pairing corroborated by Siemens ID 109997336; earlier pairing legs (V2.0→V15 … V7.0→V20) **UNVERIFIED from a primary Siemens source** — do not cite the full chain as verified. | https://support.industry.siemens.com/cs/document/109990051/simatic-s7-plcsim-advanced-v8.0-download-incl.-trial-license-?lc=en-ww ; https://support.industry.siemens.com/cs/document/109997336/cpu-firmware-version-4-1-for-the-simatic-s7-1200-g2-controller-generation-?dti=0&lc=en-US |
| Beremiz | Open-source IEC 61131-3 IDE/runtime; PLCopen XML; CLI. Latest **v1.6.2 released 08 Nov 2026** (v1.6.1 31 Oct 2026). **VERIFIED** (GitHub releases, checked 28 Nov 2026). A Beremiz result does NOT prove Siemens/CODESYS/Beckhoff equivalence. | https://github.Com/beremiz/beremiz/releases |
| PLCverif | CERN open-source model-checking platform for PLC code (open source since Sep 2020; arXiv:2203.17253). **Latest version UNVERIFIED** — no version number was established from a primary source in this pass (context 04 records the same verdict). Do not pin a version. | context 04; https://arxiv.org/abs/2203.17253 ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ |
| iec-checker | Open-source static analyser for IEC 61131-3; 26 PLCopen guidelines; ST / PLCopen XML / SEL XML; JSON for CI. **Latest version UNVERIFIED** — no version tag visible on the releases page (4 untagged pre-releases, checked 28 Nov 2026 per context 04). Do not pin a version or name a fork. | context 04; https://iec-checker.github.io/docs/intro/ |
| TcUnit | Community open-source xUnit for TwinCAT 3 (not a Beckhoff product). **Latest version UNVERIFIED**; TcUnit-Runner repo is ARCHIVED. Do not present as Beckhoff-supported. | context 04 |

## 3. How top projects structure phased plans

No single primary source prescribes the phased-plan structure used here; the structure is copied from the FlexCore ledger template (read-only): `~/workspace/energy-flexcore/ledger/README.md`, `MASTER_LEDGER.md`, `phase-00-product-freeze/ledger_phase_0.md` — subtask format (objective, trace, inputs, steps, deliverable, acceptance criteria, owner role, dependencies, verification method, risks), unchecked `- [ ]` boxes, stable `P<N>.<nn>` IDs, PLAN/CONTEXT/RESEARCH/CHECKLIST per phase, handover as the last subtask of each phase. The template's *format* is copied; none of its *content* (FlexCore/VPP) is reused.

## 4. Open verification tasks (from this pass)

- **OVT-3.1:** Re-fetch Ramadge & Wonham 1987, Murata 1989, Alur & Dill 1994, Lamport 1994 against publisher pages before citing page numbers in implementation documents (citations as recorded in context 02 are VERIFIED there, but were not re-fetched in this pass).
- **OVT-3.2:** Read the Ulewicz et al. IECON 2014 paper text before any use of the TUM 2014 study as evidence (OQ-14).
- **OVT-3.3:** Pin PLCverif and iec-checker versions from their primary sources at implementation time; do not pin from this file (OQ-13).
- **OVT-3.4:** Pin the Dantas Zenodo release (v1.3.0 or later, never v1.2.0; record/DOI, not version string alone) before any benchmark use (OQ-15).
- **OVT-3.5:** Re-verify CODESYS Test Manager, PLCSIM Advanced, and Beremiz versions at implementation time — versions move; this file is a 28 Nov 2026 snapshot.

## 5. Salvage note (old ledger)

The old Workcell CI ledger was deleted on Krishna's order (trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda) and was **not restored and not consulted** in this pass. Nothing was salvaged from it. All research above comes from the sources listed in this file.
