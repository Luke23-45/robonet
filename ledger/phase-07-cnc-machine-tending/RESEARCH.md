# RESEARCH — Phase 7: CNC Machine Tending

Research cut-off for this ledger: **28 November 2026**. Checked: **28 November 2026**.
All sources below are primary sources only (the standards body, the vendor's own
documentation, or the specification itself), except where a source is explicitly
labelled secondary or UNVERIFIED. Items carried from context v5 (28 Nov 2026) are
marked as such and were re-checked where a fresh primary source was reachable in
this pass.

## 1. CODESYS Test Manager — command-line execution (verified, primary)

| Item | Finding | Source |
|---|---|---|
| CLI syntax | New `--runtest` entry point; options include `--testrepositorylocation`, `--testscript`, `--testreportfolder`, `--testscriptversion`, `--tester`, `--testreportformat` (None/Html/Xml), `--testprogress` (None/stdout/stderr/window) | CODESYS online help, https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_command_line_noui.html |
| Requirements | CODESYS V3.5 SP19 Patch 3+ and Test Manager 5.2.0.0+ for the new CLI syntax; `--noUI` requires V3.5 SP22+ and only with `--runtest` | Same page |
| CI use | "Test scripts can also be run from the command line without any user interaction… in CI/CD pipelines, for example in GitLab CI/CD or Jenkins"; exit code reports failed tests to the pipeline; reports saved as HTML and/or XML | CODESYS Test Manager data sheet, https://us.store.codesys.com/media/n98_media_assets/files/2101000003-F/2/CODESYS%20Test%20Manager_en.pdf |
| Scope | Unit tests of function blocks and system-level tests of applications; test drivers for loading projects, starting applications, reading variables | Same data sheet |

**Implication for Phase 7:** the CODESYS backend path (Phase 5/8) has a real
headless CI entry point. In this phase it matters only as the execution route
for scenarios if CODESYS is the Phase 5 backend — the scenario format itself
(P7.09) is backend-independent. Carried from context 09 (VERIFIED 28 Nov 2026);
re-confirmed against the CODESYS help page in this pass.

## 2. OPC UA Robotics 1.02 — OPC 40010-1 (verified, primary)

| Item | Finding | Source |
|---|---|---|
| Identity | OPC 40010-1, **v1.02, published 2025-09-08** (current); namespace `http://opcfoundation.org/UA/Robotics/` (model version 1.02) | OPC Foundation online reference, https://reference.opcfoundation.org/Robotics/v102/docs/ and https://reference.opcfoundation.org/specs/OPC-40010-1/v1.02/t63916693295/download/markdown |
| Scope | "Specifies an OPC UA Information Model for the representation of a complete motion device system as an interface for higher-level control and evaluation systems" | Same reference (Scope, §1) |
| Model | MotionDeviceSystemType (root), MotionDeviceType, ControllerType, AxisType, PowerTrainType, MotorType, GearType, DriveType, SafetyStateType, TaskControlType, LoadType | Same reference; corroborated by https://opcuaconnect.com/en/models/robotics/ (secondary) |
| Remote operation | **v1.02 adds remote operation** — load/start/stop programs via state machines; use cases are Asset Management, Condition Monitoring, Remote Operation | VDMA announcement, https://www.industrialautomationindia.in/news/vdma-opc-robotics-companion-specification-1-02-digital-production (secondary, reporting the VDMA release 23 Oct 2025) — the primary fact (v1.02 exists, 2025-09-08) is the OPC reference above |
| Limit | Information model + remote operation; **not a universal robot motion-programming or control-command interface** | Context 03 (VERIFIED 28 Nov 2026); main.md §4; system_design §19 |

**Implication for Phase 7:** P7.28 records OPC UA Robotics as robot
asset/runtime information only. No Phase 7 scenario depends on a live OPC UA
server. Re-verified in this pass against the OPC Foundation reference.

## 3. Siemens PLCSIM Advanced V8.0 / TIA Portal V21 (verified, primary)

| Item | Finding | Source |
|---|---|---|
| Product | SIMATIC S7-PLCSIM Advanced V8.0 — virtual S7-1500, S7-1200 G2 (new in V8.0), ET 200SP, ET 200pro, Drive Controller, Software/Open Controllers | Siemens Industry Online Support, entry ID 109990051, https://support.industry.siemens.com/cs/document/109990051/simatic-s7-plcsim-advanced-v8.0-download-incl.-trial-license-?lc=en-ww |
| Compatibility | TIA Portal projects V14–V21; CPU firmware V1.8–V4.1; API versions V3.0–V8.0; SIMIT compatibility from SIMIT V11.3 SP2 | Same entry |
| Pairing | V8.0 → TIA Portal V21 corroborated by Siemens ID 109997336 (context 09); earlier pairing legs (V2.0→V15 … V7.0→V20) UNVERIFIED from a primary Siemens source | Context 09 (28 Nov 2026) |
| Trial | 21-day trial licence available | Same entry |

**Implication for Phase 7:** if Siemens is the Phase 5 backend, PLCSIM Advanced
V8.0 is the virtual controller. In this phase it matters only as the execution
route — scenario content (P7.10–P7.19) is backend-independent. Re-confirmed in
this pass against Siemens entry 109990051.

## 4. Beremiz — open reference runtime (verified, primary/secondary)

| Item | Finding | Source |
|---|---|---|
| Identity | Open-source IEC 61131-3 IDE and runtime; IDE (GPL), runtime (LGPL); compiles PLC programs to C, then native code; PLCopen TC6 XML project storage | https://beremiz.org/ (primary) |
| Version | **v1.6.2 released 08 Nov 2026** (v1.6.1 31 Oct) — carried from context 09 (VERIFIED 28 Nov 2026); **re-verify at build time** | Context 09 |
| Rule | Results must be labelled as results *for that runtime*; Beremiz results are **not** proof of Siemens/Beckhoff/CODESYS equivalence | system_design §10.2; context 09 |

**Implication for Phase 7:** if Beremiz is the Phase 5 reference backend, CNC
runs are labelled Beremiz runs. The label travels with every bundle (Phase 6
manifest runtime identity).

## 5. Visual Components 5.1 — simulation for Level 3 (NOT Phase 7 work; recorded for the handover)

| Item | Finding | Source |
|---|---|---|
| Product | Visual Components 5.1 — 3D manufacturing simulation, robot offline programming, PLC validation and virtual commissioning; 2,350+ robot models; PLC connectivity incl. OPC UA, Beckhoff ADS, Siemens S7 / PLCSIM Advanced, Allen-Bradley, WinMOD/SIMIT synchronisation | Vendor: https://www.visualcomponents.com/blog/manufacturing-simulation-software-what-to-look-for-in-2026/ (checked 28 Nov 2026) |
| Status here | **Phase 8 evaluation candidate only.** Listed here so the handover (P7.33) names it; no Phase 7 scenario uses it, and no capability is assumed from it | system_design §2 (Level 3 via existing simulation); §14 |

**Implication for Phase 7:** none, except the boundary (P7.30). Do not start a
Visual Components evaluation in this phase.

## 6. Open verification tasks (UNVERIFIED — subtasks are spikes, not facts)

| Item | Status | Owning subtask |
|---|---|---|
| ABB "High active handshake" — Application manual 3HAC046417-001, RobotWare 5.15, 2013, p. 15 | Carried from context 08 (VERIFIED 28 Nov 2026 from the ABB manual); **re-verify the page citation if the manual is quoted again** — the wording "only the edge of the PLC signal is evaluated; pulse signals are not permissible to the robot" is ABB-specific | P7.04 |
| Siemens/CODESYS task-type sentences (§6.3/§9.4) | **UNVERIFIED from a primary source** (context 03, OQ-09) — do not use as design facts in any scenario | P7.08 |
| Beckhoff TwinCAT test tooling (TcUnit etc.) versions | **UNVERIFIED** (context 04/14, OQ-13) — Phase 8 spike; not needed in Phase 7 | P7.33 handover note |
| NIST SP 800-82 Rev. 4 status after 30 Nov 2026 | **UNVERIFIED after 28 Nov 2026** — comment period closed two days after this cut-off (context 03, OQ-10) | CONTEXT.md open question 8 |
| SIMIT "regression workflows" wording | Reworded in context v4; restore only on a primary source (context 14, OQ-11) | P7.33 handover note |

## 7. Sources NOT used / not verified

- No blog summary was used as a source for what a vendor product does, except
  where labelled secondary above (VDMA announcement, OPC UA Connect). The
  primary facts are the vendor/spec pages themselves.
- **Salvage from the old (deleted) ledger:** none. The old ledger was not read
  in this task (trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda); no
  research note was salvaged from it.
- **ASSUMPTION:** none asserted as fact in this file. Where a choice is a
  Workcell CI decision (interim model, deadline sources, operator naming), it
  is labelled as a decision.
