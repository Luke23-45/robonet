# RESEARCH — Phase 4: Contracts and Test Specification

Research cut-off for this ledger: **28 November 2026**.
Checked: **28 November 2026**. All sources below are primary sources only
(the vendor's own documentation, the publisher, or the author's own
publication), except where a source is explicitly labelled secondary.
Versions and statuses are recorded as found on the check date; anything that
could not be verified is labelled **UNVERIFIED** or written as an open
verification task, not a fact.

Items already verified in `docs/context/` v5 are cited to the context file
and were re-checked where a fresh primary-source check was possible in this
pass; the re-check result is stated per item. Context v5 itself had NO fresh
independent review (see `docs/context/_review/FINALIZATION.md`), so no
context claim is repeated here without either a re-check or an explicit
"as recorded in context v5" marker.

## 1. Contract / specification formats (primary sources)

| Item | Finding | Source |
|---|---|---|
| Siemens TIA Portal Test Suite — system test pattern | System test defines test cases using OPC UA server interfaces; the test-case pattern is **Arrange–Wait–Assert** (Arrange: set values passed to the program blocks under test; Wait: wait for the specified time; Assert: verify the action behaves as expected). SIL with PLCSIM Advanced; HIL on S7-1200/S7-1500. **VERIFIED** (Siemens TIA docs, checked 28 Nov 2026; v21 docs pages re-checked in the iteration-01 patch — system-test page confirms Arrange–Wait–Assert, application-test page confirms Arrange–Act–Assert). Do NOT attribute Arrange–Act–Assert (AAA) to system test — AAA is the *application*-test pattern (Arrange: set values; Act: run the user program; Assert: verify). | https://docs.tia.siemens.cloud/r/en-us/v21/tia-portal-test-suite/system-test/introduction-to-system-test ; https://docs.tia.siemens.cloud/r/en-us/v21/tia-portal-test-suite/application-test/introduction |
| Siemens TIA Portal Test Suite — application test | Application test enables test cases for PLC program blocks of S7-1500 (and, with PLCSIM Advanced V8, S7-1200 G2) in the AAA pattern; executed with SIMATIC S7-PLCSIM Advanced. Test Suite Advanced V21 current; S7-PLCSIM Advanced V8 supports the S7-1200 G2 family. **VERIFIED** (Siemens SiePortal + TIA docs, checked 28 Nov 2026). | https://sieportal.siemens.com/en-ww/products-services/10370473 ; https://support.industry.siemens.com/cs/document/109990055/sales-and-delivery-release-for-tia-portal-test-suite-advanced-v21?lc=en-ww |
| CODESYS Test Manager — test format | Test scripts stored in a test repository; unit tests programmed in any IEC 61131-3 language and stored in a CODESYS project; system-level tests use test drivers (load project, start application, read variable); reports as HTML and/or XML; exit code reports failure to the pipeline. **VERIFIED** (CODESYS Store + online help, checked 28 Nov 2026). | https://store.codesys.com/en/codesys-test-manager.html ; https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_f_test_manager.html |
| CODESYS Test Manager — CLI | New `--runtest` CLI syntax; requires CODESYS V3.5 SP19 Patch 3+ and Test Manager 5.2.0.0+; `--noUI` requires SP22+ and only with `--runtest`; `--testscript`, `--testscriptversion`, `--testreportfolder`, `--testreportformat=html,xml`, `--testprogress=stdout` options; "Copy Command Line to Clipboard" generates the full command line. Test Manager 5.2.0.0 released 11 Nov 2026. **VERIFIED** (CODESYS online help + release page, checked 28 Nov 2026). | https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_command_line_noui.html ; https://www.codesys.com/ecosystem/release-lifecycle/releases-updates/test-manager/ |
| ABB "High active handshake" | ABB, *Application manual — RAPID development guidelines for handling applications*, 3HAC046417-001, RobotWare 5.15, 2013, p. 15: "a 'High active handshake' must always be used… A non-existent OK signal is not to be evaluated automatically as an OK indication, since on account of wire breakage or defective sensors…" Also (same manual): only the edge of the PLC signal is evaluated; pulse signals are not permissible to the robot. **VERIFIED in context v5 (file 08)**; not re-fetched in this pass — re-verify against the ABB manual before quoting beyond the passage above. ABB-specific; not a universal protocol. | context 08 (§9.2) |
| Lamport 1994 (temporal-logic foundation) | Lamport, L., "The Temporal Logic of Actions", *ACM Transactions on Programming Languages and Systems*, 16(3):872–923. DOI: 10.1145/177492.177726. **VERIFIED in context v5 (file 02)**; not re-fetched in this pass. **Attribution flag:** the six §5.5 operators are the design's invention, NOT Lamport's. | context 02 (§5.5) |
| Alur & Dill 1994 (timed automata) | Alur, R. & Dill, D. L., "A Theory of Timed Automata", *Theoretical Computer Science*, 126(2):183–235. DOI: 10.1016/0304-3975(94)90010-8. **VERIFIED in context v5 (file 02)**; not re-fetched in this pass. | context 02 (§5.4) |
| Ramadge & Wonham 1987 (DES) | Ramadge, P. J. & Wonham, W. M., "Supervisory Control of a Class of Discrete Event Processes", *SIAM Journal on Control and Optimization*, 25(1):206–230. DOI: 10.1137/0325013. **VERIFIED in context v5 (file 02)**; not re-fetched in this pass. | context 02 (§5.2) |
| IEC 61131-3:2025 / IEC 61131-10:2019 | IEC 61131-3:2025 (4th edition, published 22 May 2025) defines ST, LD, FBD, SFC; IEC 61131-10 specifies the PLCopen XML exchange format. **VERIFIED in context v5 (files 03, 05)**; the full normative texts are paywalled — obtain lawful access before claiming conformance or implementing a feature depending on precise normative wording (system_design §19). CODESYS documentation states its PLCopen XML exchange covers a subset of project elements and does not guarantee 100% compatibility (main.md §4). | context 03; system_design §19; main.md §4 |
| OPC UA Robotics 1.02 | Standardised robot information (asset configuration, runtime information); NOT a universal robot motion-programming or control-command interface (main.md §4). **As recorded in main.md/context v5**; not re-fetched in this pass. | main.md §4 |

## 2. What the design's contract sketch is — and is not

- The §9.1 sketch (`workcell-ci.io/v1`, contract `cnc.load-handshake`, 4 signals, 5 states, 2 properties, 10-cycle deadline) is **illustrative, not a finalised schema** — stated in the design itself (context 08).
- The §9.3 sketch (`workcell-ci.test/v1`, test `cnc.load.normal`, 5 parts) is **illustrative**; "The names and conditions are illustrative."
- The 10-cycle deadline **cannot be selected without a process specification and execution profile** (design's own flag).
- Schema IDs are **invented**; no registry or versioning policy exists (context 08).
- §9.3 uses four signals never declared in §9.1 (context 08 flag).
- The door precondition (§9.3) vs admission condition (§14.3) relationship is **unexplained** (context 08 flag).

Phase 4 freezes real schemas to replace these sketches (P4.01, P4.11); nothing in this file treats a sketch value as a requirement.

## 3. How top projects structure phased plans

Structure copied from the FlexCore ledger template (read-only):
`~/workspace/energy-flexcore/ledger/README.md`, `MASTER_LEDGER.md`,
`phase-00-product-freeze/ledger_phase_0.md` — subtask format (objective,
trace, inputs, steps, deliverable, acceptance criteria, owner role,
dependencies, verification method, risks), unchecked `- [ ]` boxes, stable
`P<N>.<nn>` IDs, PLAN/CONTEXT/RESEARCH/CHECKLIST per phase, handover as the
last subtask of each phase. The template's *format* is copied; none of its
*content* (FlexCore/VPP) is reused.

## 4. Open verification tasks (from this pass)

- **OVT-4.1:** Re-fetch the ABB manual (3HAC046417-001) and Lamport 1994 / Alur & Dill 1994 / Ramadge & Wonham 1987 against publisher pages before quoting beyond the passages recorded here (OVT-3.1 carries the same items).
- **OVT-4.2:** The CODESYS task-type sentences in §9.4 ("CODESYS documents the different PLC task types…; Siemens also documents task and interrupt execution behavior") are **UNVERIFIED from a primary source** (context 08, file 03) — verify against CODESYS/Siemens primary documentation before any contract text relies on them.
- **OVT-4.3:** Re-verify CODESYS Test Manager (5.2.0.0), TIA Test Suite V21, and PLCSIM Advanced V8.0 versions at implementation time — versions move; this file is a 28 Nov 2026 snapshot.
- **OVT-4.4:** Obtain lawful access to the full IEC 61131-3:2025 and IEC 61131-10 texts before claiming conformance (OQ-08).

## 5. Salvage note (old ledger)

The old Workcell CI ledger was deleted on Krishna's order (trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda) and was **not restored and not consulted** in this pass. Nothing was salvaged from it. All research above comes from the sources listed in this file.
