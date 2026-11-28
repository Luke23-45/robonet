# 04 — Competitive landscape

## Purpose

Record what existing products already do, so Workcell CI does not claim as a
differentiator something a vendor already ships, and so the architecture reuses
rather than recreates existing execution capabilities. Every vendor claim below
carries its 28 Nov 2026 verification verdict.

## Traces to

- system_design §3.1 (competitive landscape table), §10.2 (backend candidates),
  §20 (what is established).
- main.md §2 (research), §5 (competitive boundary table), §7 (Siemens Openness, Beremiz).

## The boundary in one sentence (main.md §5; system_design §3.1)

**The product should not compete on simulation quality. It should compete on
making changes in industrial control software cheaper and easier to verify.**
Proposed differentiation: change-to-test impact analysis across supported
automation projects; program-dependency-based regression selection; project-level
impact and integration-test selection; versioned, portable test specifications
and change-aware selection; independent regression analysis and evidence interface.

**Honesty caveat (main.md §5, VERIFIED as a statement of the author's own limit):**
"These are proposed differentiation points, not verified exclusive capabilities.
I have not established that no existing commercial product implements automated
test selection or cross-tool test orchestration." Do not present the differentiation
as proven exclusive.

## Not defensible as differentiators (system_design §3.1)

Running PLC tests automatically; generating JUnit reports; integrating tests with
GitHub Actions; injecting a missing sensor signal; running a test against a virtual
PLC; providing a generic visual testing dashboard; implementing basic program-diff
functionality. "We can use these capabilities, but we should not pretend to have
invented them."

## Vendor / tool table

| Platform | Verified capability (28 Nov 2026) | Verdict | Design consequence |
| --- | --- | --- | --- |
| Siemens TIA Portal Test Suite — system tests | Arrange–Wait–Assert via OPC UA; SIL with PLCSIM Advanced; HIL on S7-1200/S7-1500; import/export via Openness SaveToFile/LoadFromFile + `.tst` | VERIFIED (primary sources) | Integrate, do not recreate. **Do NOT attribute Arrange–Act–Assert (AAA) to system test** — AAA is the *application*-test pattern. |
| Siemens PLCSIM Advanced | V8.0, TIA Portal V21-era release; simulates S7-1500 / ET 200SP / ET 200pro / Drive Controller / Software-Open Controllers **and the newly added S7-1200 G2** (firmware V4.1; V1.0 also supported); loads TIA projects V14–V21, CPU firmware V1.8–V4.1 | VERIFIED (Siemens download page ID 109990051, checked 28 Nov 2026) | Vendor virtual-controller candidate (§10.2 B). **Do not write "V8.0 supports TIA V14–V21" without the qualifier** — V14–V21 is the range of *project versions it can load*, not the TIA version it pairs with (V21). The V8.0→V21 pairing is corroborated by a primary Siemens source (ID 109997336: FW V4.1 "can only be programmed with the TIA Portal version V21", and "PLCSIM Advanced V8.0 Support S7-1200 G2 for simulation scenarios"). The earlier legs of the chain (V2.0→V15 … V7.0→V20) are **UNVERIFIED from a primary Siemens source** — the only pairing table found is a secondary article (linuxthai.org, "Three PLCSIM Variants, Python and PID Limits — Which Should I Use?"), whose rows carry mixed source labels ("Manufacturer documentation" for V2.0→V15, "Secondary source" for V3.0→V16, …); no earlier leg was verified against a Siemens primary source in this pass. Do not cite the full chain as verified. S7-1200 G2 is VERIFIED from the Siemens page, not secondary-only (v1's wording and the reviewer's "secondary-only" note are both superseded — see patch log). |
| Siemens SIMIT | Virtual commissioning / simulation / testing / change validation | PARTIALLY VERIFIED — those capabilities verified; **"regression workflows" as a named capability NOT found** (also in main.md §5, line 215: "Simulation, test design, regression and virtual commissioning" — same unflagged attribution, flagged here in v2) | Reword any SIMIT "regression workflows" claim; do not repeat it as a named capability — for either the §3.1 or the main.md §5 instance. |
| Siemens TIA Portal Openness | API for automating engineering workflows, incl. PLC project information (main.md §7) | As cited in main.md; no separate version verdict in the pass | Candidate Siemens integration path (spike A, file 14). Version/licensing matter (§17). |
| CODESYS Test Manager | Unit/integration/system tests, HTML/XML reports, CLI `--runtest`, CI/CD; requires CODESYS V3.5 SP19 Patch 3+ and Test Manager 5.2.0.0+; `--noUI` requires SP22+ | VERIFIED | Vendor virtual-controller / test candidate (§10.2 B); spike B. |
| TcUnit | Community open-source xUnit for TwinCAT 3 (FB_TestSuite, Runner for Jenkins/Azure DevOps, MIT licence) | VERIFIED as capability; **NOT a Beckhoff product**; latest version UNVERIFIED — do not pin a version. **TcUnit-Runner repo (github.com/TcUnit/TcUnit-Runner) is ARCHIVED** — GitHub shows "Visibility: Public archive", "Archived: Yes", and the README begins "# Archived — This project is archived. To receive the latest version and support please contact us" (sagatowski.com). The framework (TcUnit) is separate from the archived runner. | Do not present as Beckhoff-supported. **TwinCAT CI-path consequence:** the Jenkins/Azure DevOps runner is unmaintained upstream — pin a known-good release or plan an alternative Jenkins integration before relying on it. |
| Visual Components | PLC/robot connectivity verified | PARTIALLY VERIFIED — connectivity verified, but **Premium / Premium OLP tier-gated in v5.0/5.1; Essentials lost the OPC UA connector in v5.0** | Do not claim the connectivity is available in every tier; record the tier gate. |
| Machineering iPhysics | Vendor-independent virtual commissioning via OPC UA / PROFINET / EtherCAT / ADS / REST; Siemens / Beckhoff / B&R / Rockwell etc.; robot links incl. KUKA OfficeLite, ABB RobotStudio, Fanuc Roboguide | VERIFIED | Present in main.md §5; **omitted from system_design §3.1** — see landscape-difference flag below. |
| Beremiz | Open-source IEC 61131-3 IDE/runtime since 2007; PLCopen XML; CLI; compiles PLC to C then native | VERIFIED; latest **v1.6.2 released 08 Nov 2026** (v1.6.1 31 Oct) | Reference runtime candidate (§10.2 A); a Beremiz test does NOT prove Siemens/CODESYS equivalence. |
| PLCverif | CERN model checking; open source since Sep 2020 | VERIFIED capability; latest version UNVERIFIED — do not pin | In §3.1 + §20 links but absent from §19 tables — see file 15. |
| ESBMC-PLC | Verifies LD programs in an explicit subset, refuses outside subset; 241 labelled LD variants, no wrong verdict, proves 127 safe | VERIFIED narrow — arXiv:2606.15461v2; research prototype, not a released product | Do not present as a released product or as general LD verification. |
| iec-checker | Open-source static analyser for IEC 61131-3; 26 PLCopen guidelines; ST / PLCopen XML / SEL XML; JSON for CI | VERIFIED capability; latest version UNVERIFIED — do not pin. **No version tag is visible on the releases page** (4 untagged pre-releases, checked 28 Nov 2026) and **no Fortiphyd fork could be confirmed** (targeted search, 28 Nov 2026, returned nothing) — v1's "v0.4 is secondary-only" and "Fortiphyd fork is a different fork" specifics are removed as unsourced; do not name a version or a fork until the repo's releases/tags/fork network are checked. | In §3.1 + §20 links but absent from §19 tables — see file 15. |

## Landscape-difference flag (main.md vs system_design)

- main.md §5 includes **Visual Components** and **Machineering iPhysics** in its
  competitive-boundary table. system_design §3.1 **omits both**. Record both lists;
  do not merge them silently. The system_design list is: TIA Test Suite, SIMIT,
  CODESYS Test Manager, TcUnit, PLCverif, ESBMC-PLC, iec-checker.
- main.md preamble (lines 17–30) and §5 also cite SIMIT, Visual Components, and iPhysics as the reason
  "I would not release [the product] in the form we originally described" — the
  general-purpose test-runner / fault-injector / robot-cell-simulator form overlaps
  directly with existing products. That reasoning is retained in the design's
  narrowed thesis (file 01).

## Siemens system-test precision note

The verified pattern for Siemens *system* tests is **Arrange–Wait–Assert** via
OPC UA (system_design §3.1, verified in the vendor pass). Arrange–Act–Assert is
the *application*-test pattern. Any context, schema, or documentation text that
attributes AAA to Siemens system tests is wrong and must be corrected to
Arrange–Wait–Assert.

## Open questions

- **OQ-11 — SIMIT "regression workflows".** Reworded in this file; if a later
  primary source names such a capability, record the source and restore the wording.
  Applies to both the §3.1 instance and the main.md §5 instance (flagged in v2).
- **OQ-12 — Visual Components tiering.** Confirm the current (post-v5.1) tier
  boundaries before promising any Visual Components integration path.
- **OQ-13 — TcUnit / PLCverif / iec-checker versions.** Latest versions unverified;
  pin only after a primary-source check at implementation time. (TcUnit-Runner
  archived status is recorded in v2; the runner consequence is separate from the
  version question.)

## What must NOT be claimed

- That any listed capability is a Workcell CI invention (see "Not defensible" above).
- That SIMIT offers "regression workflows" as a named capability.
- That TcUnit is a Beckhoff product, or that a pinned TcUnit/PLCverif/iec-checker
  version is current.
- That Visual Components PLC/robot connectivity is available in every tier.
- That ESBMC-PLC is a released product, or verifies LD generally (explicit subset only).
- That Beremiz results prove Siemens/CODESYS equivalence.
- That the differentiation points are verified exclusive capabilities.
