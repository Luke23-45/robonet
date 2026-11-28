# 03 — Standards

## Purpose

Record every standard the design relies on, with verified edition / publication
date, scope, and what the design may and may not claim from it. Standards are
normative documents, not papers; the design itself warns that lawful access to
the full text is needed before claiming conformance or implementing a feature
that depends on precise normative wording (system_design §19).

## Traces to

- system_design §3.3, §4 (table), §12, §19 (standards table), §20 (links).
- main.md §4 (standards table), §10 (ISO 10218-2 boundary).

## Standards table (all VERIFIED 28 Nov 2026 unless labelled otherwise)

| Standard | Edition / publication | Scope relevant here | Primary source |
| --- | --- | --- | --- |
| IEC 61131-3 | Ed. 4, published 2025-05-22 | PLC language and programming semantics | https://webstore.iec.ch/en/publication/68533 |
| IEC 61131-10 | Ed. 1, published 2019-04 (month precision — see note below) | XML exchange format for IEC 61131-3 projects (PLCopen XML) | https://www.plcopen.org/standards/logic/iec-61131-10/ |
| OPC UA Robotics (OPC 40010-1) | v1.02, published 2025-09-08 | Robot asset and runtime information model; namespace `http://opcfoundation.org/UA/Robotics/` | OPC Foundation (OPC 40010-1) |
| ISO 10218-2 | 2nd ed., published 5 Feb 2025 | Design, integration, commissioning, operation, maintenance, decommissioning, disposal of robot applications / cells | https://www.iso.org/standard/73934.html |
| IEC 62443-4-1 | Ed. 1, published 2018-01-15 | Secure product development lifecycle for industrial automation and control systems | https://webstore.iec.ch/en/publication/33615 |
| NIST SP 800-82 Rev. 3 | Final, Sep 2023 | Guide to Operational Technology (OT) security | https://doi.org/10.6028/NIST.SP.800-82r3 |
| NIST SP 800-82 Rev. 4 | Initial public draft, published 21 Sep 2026; comment period 21 Sep–30 Nov 2026 | Proposed OT-security updates | https://csrc.nist.gov/pubs/sp/800/82/r4/ipd |

## IEC 61131-3:2025 (Ed. 4)

- **VERIFIED:** 4th edition, published 2025-05-22
  (https://webstore.iec.ch/en/publication/68533).
- **Language list — main.md §4 only, not the design: label that.** main.md §4
  states Ed. 4 defines Structured Text (ST), Ladder Diagram (LD), Function Block
  Diagram (FBD), and Sequential Function Chart (SFC). system_design never states
  the Ed. 4 language list, and **neither foundation mentions "Instruction List"
  (IL) at all** (grep, 28 Nov 2026: zero hits in either file) — so the
  "IL removed" claim must NOT be attributed to the foundations. The IL-removed
  fact itself is correct per secondary sources (IL deprecated in Ed. 3 (2013),
  removed in Ed. 4; CODESYS marks IL obsolete — checked 28 Nov 2026), but it is
  a secondary-source fact, not a foundation claim. That list is consistent across
  secondary summaries checked 28 Nov 2026, but the IEC text itself is paywalled
  and was not read in full; do not present the language list as verified from the
  normative text.
- Design use (main.md §4; system_design §3.3): a common language *framework*,
  "not a guarantee that all vendors' engineering environments, runtimes, libraries
  and configurations are semantically interchangeable" (system_design §3.3).
  Execution tasks, vendor extensions, runtime libraries, and configuration still
  matter (system_design §1). Do not claim Ed. 4 guarantees cross-vendor
  semantic equivalence.
- **Siemens/CODESYS task sentences — UNVERIFIED from a primary source.**
  system_design §6.3 ("Siemens also documents multiple execution organisations,
  including cyclic and interrupt-driven program execution") and §9.4 ("CODESYS
  documents the different PLC task types and their scheduling configuration;
  Siemens also documents task and interrupt execution behavior") were checked in
  the standards pass (IEC 62443-4-1 VERIFIED above) but the Siemens/CODESYS task
  sentences themselves remain plausible but unconfirmed from a primary source in
  the vendor pass. Mark UNVERIFIED wherever used; do not upgrade them to verified.

## IEC 61131-10:2019 (PLCopen XML)

- **VERIFIED:** Ed. 1, published 2019-04; XML exchange for IEC 61131-3 projects.
  Month precision only: the IEC document itself gives "Edition 1.0 2019-04", and
  the exact day (24) could not be confirmed from the IEC webstore catalogue in
  the v3 check (28 Nov 2026) — AENOR's catalogue lists 2019-04-24, but that is a
  national-body mirror, not the IEC catalogue, so the day is not stated as
  verified here. Do not cite 2019-04-24 as an IEC-verified date.
  Clean URL: https://www.plcopen.org/standards/logic/iec-61131-10/
  (system_design §20 link carried a `?utm_source=chatgpt.com` parameter — stripped here).
- Design use: supported PLC project interchange (main.md §4; system_design §4).
- **Compatibility limit — VERIFIED verbatim from CODESYS documentation:**
  > "PLCopen XML defines a subset of the elements known in CODESYS. 100% compatibility
  > is thus not guaranteed."
  > Source: https://help.plc.abb.com/AB270_en/_cds_project_export_import.html
  > (CODESYS help, "Exporting and importing projects" — quote verified verbatim
  > there 28 Nov 2026; v1 cited only the bare domain, which does not resolve to
  > the page).
  Do not claim PLCopen XML guarantees complete vendor-independent project
  compatibility. Architecture must use explicitly supported adapters with an
  explicit supported subset, and report unsupported constructs rather than
  silently approximating them (system_design §1).

## OPC UA Robotics 1.02 (OPC 40010-1)

- **VERIFIED:** v1.02, OPC 40010-1, published 2025-09-08; namespace
  `http://opcfoundation.org/UA/Robotics/`.
- **Scope — asset/runtime information, NOT a universal motion-programming
  interface.** main.md §4 and system_design §19 are correct that it is useful for
  standardised robot information (asset configuration, runtime information) and
  is not a universal robot motion-programming or control-command interface.
- **Correction to the design's framing — v1.02 DOES add remote operation:**
  do not imply the interface is read-only. v1.02 adds remote operation
  (load/start/stop programs via state machines). Any context or implementation
  text must reflect both halves: information model + remote operation, neither a
  universal motion interface nor a read-only feed.

## ISO 10218-2:2025

- **VERIFIED:** 2nd edition, published 5 Feb 2025; scope: design, integration,
  commissioning, operation, maintenance, decommissioning, and disposal of robot
  applications / cells. https://www.iso.org/standard/73934.html
- Design use is **boundary only** (main.md §10; system_design §§1, 12.3):
  Workcell CI must remain an engineering verification aid, not a substitute for
  the required safety engineering and conformity processes; its ordinary
  regression results must not be represented as satisfying ISO 10218-2
  requirements. Passing Workcell CI tests does not establish compliance with
  ISO 10218 (system_design §1). See file 11.

## IEC 62443-4-1:2018

- **VERIFIED:** Ed. 1, published 2018-01-15 — exact day confirmed from the IEC
  webstore catalogue itself (https://webstore.iec.ch/en/publication/33615,
  "Publication date 2018-01-15", Edition 1.0, checked 28 Nov 2026 in the v3
  round; v1/v2 stated the day without that catalogue check). Secure product
  development lifecycle
  requirements for products intended for industrial automation and control systems
  (system_design §§12, 19).
- Design use: the secure-development-lifecycle basis for file 11's mandatory
  controls. It is a *process* standard for product development; do not cite it as
  a product certification or as proof that a Workcell CI build is secure.

## NIST SP 800-82

- **Rev. 3 — VERIFIED final:** Sep 2023. DOI: 10.6028/NIST.SP.800-82r3.
  Clean URL: https://www.nist.gov/publications/guide-operational-technology-ot-security
  (system_design §20 link carried a UTM parameter — stripped here).
  "Specifically addresses OT security while accounting for performance, reliability
  and safety constraints" (system_design §12).
- **Rev. 4 — DRAFT, not final:** initial public draft published 21 Sep 2026,
  comment period 21 Sep–30 Nov 2026. Treat as DRAFT, not a finalised standard
  (system_design §12; verified 28 Nov 2026 at
  https://csrc.nist.gov/pubs/sp/800/82/r4/ipd). Do not cite Rev. 4 requirements
  as settled. Note the comment period closed 30 Nov 2026 — two days after the
  verification cut-off — so its status must be re-checked before any later use.

## Other standards named in the design (no separate verification verdict supplied)

- IEC 61508, IEC 62061, ISO 13849 — named only in system_design §1 as standards
  Workcell CI compliance is *not* established by. No edition/date verified in
  the 28 Nov 2026 pass; do not add edition claims without a fresh check.
- OPC UA (base) — named in main.md §4 as "industrial data connectivity where
  supported". No version verified; the verified claim is OPC UA Robotics 1.02 above.

## Open questions

- **OQ-08 — IEC 61131-3 Ed. 4 language list.** Obtain lawful access to the full
  Ed. 4 text before claiming the ST/LD/FBD/SFC (+ IL removed) list from the
  normative text, or before implementing a feature depending on precise normative
  wording (system_design §19 warning).
- **OQ-09 — Siemens/CODESYS task execution.** Confirm the §6.3 / §9.4 task-type
  sentences from primary vendor documentation before using them as design facts.
- **OQ-10 — NIST SP 800-82 Rev. 4 status.** Re-check after 30 Nov 2026 whether
  a final Rev. 4 (or a further draft) has been published.

## What must NOT be claimed

- Conformance with any standard above on the basis of this context directory;
  no conformance testing has been done.
- That IEC 61131-3 guarantees cross-vendor semantic equivalence, or that
  PLCopen XML guarantees 100% project compatibility (the CODESYS quote says the opposite).
- That OPC UA Robotics is a universal motion-programming/control-command interface,
  or (conversely) that v1.02 is read-only.
- That NIST SP 800-82 Rev. 4 is final.
- That passing Workcell CI tests satisfies ISO 10218-2, IEC 61508, IEC 62061,
  or ISO 13849.
