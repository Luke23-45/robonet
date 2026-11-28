# 11 — Security and safety boundary

## Purpose

Record the deployment model, mandatory security controls, and — most importantly
— the safety boundary: what Workcell CI is not, and what its results must never
be taken to mean. This file restates the FlexCore-template rule in Workcell CI
terms: no safety or certification claims, foundations win on conflict, verify
before claiming done.

## Traces to

- system_design §12 (§12.1 deployment, §12.2 controls, §12.3 safety boundary),
  §1 (not a safety platform), §10.2C (HIL qualification), §18 ADR-011/ADR-012.
- main.md §10 (ISO 10218-2 boundary; on-premises/isolated-network note).
- Standards detail: file 03 (IEC 62443-4-1, NIST SP 800-82, ISO 10218-2).

## Deployment model (system_design §12.1 — local-first)

| Layer | Contents |
| --- | --- |
| Developer workstation / engineering network | Source projects, version control, Workcell CI CLI |
| Isolated test environment | Virtual PLC, test adapters, device test doubles, test logs |
| Evidence package and CI result | Locally generated artifacts; selectively published through approved channels |

**There must be no default network path from the ordinary CI runner to
production machinery. The initial system should not need to connect to a live
robot or PLC at all.** (system_design §12.1) main.md §10 adds the commercial
reason: many industrial engineering environments require on-premises installations,
isolated networks, and customer-controlled software; do not assume SaaS is the
right model.

## Mandatory security controls (system_design §12.2)

| Control | Initial requirement |
| --- | --- |
| Local execution | Must operate without external cloud dependency |
| Network access | Disabled unless explicitly required by a configured adapter |
| Production connectivity | Prohibited by default |
| Test environment | Explicitly identified and isolated |
| Authentication | Use OS-level access controls initially |
| Project integrity | Hash all imported projects and evidence (algorithm unspecified — file 10, OQ-25) |
| Secrets | Never store credentials in test fixtures or project repositories |
| Dependency security | Pin and audit third-party tooling |
| Audit | Record user, action, environment, and execution result |
| Process isolation | Execute imported or external tools with restricted permissions |
| Remote reporting | Optional and separately configured |

**Standards basis (file 03):** NIST SP 800-82 Rev. 3 (final, Sep 2023,
DOI: 10.6028/NIST.SP.800-82r3) "specifically addresses OT security while
accounting for performance, reliability and safety constraints"; Rev. 4 is an
initial public draft (21 Sep 2026, comment period to 30 Nov 2026) — treat as
DRAFT, not final. IEC 62443-4-1:2018 Ed. 1 (published 2018-01-15 — exact day
verified from the IEC webstore catalogue, https://webstore.iec.ch/en/publication/33615,
28 Nov 2026; file 03) defines the
secure product development lifecycle requirements for industrial automation and
control products.

## Safety boundary — the first release is NOT (system_design §12.3)

- A safety PLC verifier.
- An emergency-stop verifier.
- A protective-stop verification tool.
- A safety-system certification instrument.
- A replacement for machinery risk assessment.
- A means of changing safety-related logic automatically.

**And (system_design §1):** passing Workcell CI tests does not establish
compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849. Workcell CI is
*regression-testing infrastructure*, not a functional-safety verification platform.

**ISO 10218-2:2025 (2nd ed., 5 Feb 2025, https://www.iso.org/standard/73934.html
— VERIFIED)** addresses the integration, commissioning, operation, maintenance,
decommissioning, and disposal of industrial robot applications and cells. Workcell CI must
not represent its ordinary regression results as satisfying those requirements
(system_design §12.3; main.md §10).

**Foundation paraphrase gap — RECORDED (v3):** the design's own §12.3 scope
sentence (system_design.md line 1413) reads "…maintenance and decommissioning
of industrial robot applications and cells" — it omits **"disposal"**, while the
ISO abstract includes "decommissioning **and disposal**" (re-verified 28 Nov
2026). The abstract governs; a reader tracing this file's scope sentence back
to §12.3 will find the mismatch, which is a gap in the foundation's paraphrase,
not in this file. The foundations are not edited from here. There is also a potential worker/equipment
benefit from detecting functional defects before deployment, but "that should not
be confused with proving functional safety" (main.md §10).

## Hardware-in-the-loop qualification (system_design §§10.2C, 12.2)

For HIL testing, the tool must not assume it can safely operate physical equipment
merely because it can establish communication. There must be a **separate
deployment qualification, physical safety assessment, human authorisation, and
isolation procedure**. HIL is a later, separately qualified integration — not a
default, and not part of v0.1's evidence claim.

## Open questions

- **OQ-27 — HIL qualification procedure.** No qualification procedure, checklist,
  or acceptance criteria for HIL (or for "explicitly qualified virtual runtime" /
  "qualified for that change class" / "separately qualified integration" generally)
  is given in the foundations. This is the same open "qualified"/"supported"
  operationalisation gap recorded in file 02 (OQ-06) and file 14. Do not invent
  criteria.
- **OQ-28 — Threat model.** system_design §13.1 proposes a `docs/threat-model/`
  directory; no threat model content exists in the foundations.

## What must NOT be claimed

- Any safety or certification claim of any kind: not certified, not a safety case,
  not permission for live control of machinery.
- That passing tests proves functional safety or satisfies ISO 10218-2, IEC 61508,
  IEC 62061, or ISO 13849.
- That NIST SP 800-82 Rev. 4 requirements are settled (DRAFT).
- That IEC 62443-4-1 compliance is a product certification or proof a build is secure.
- That connectivity to physical equipment implies it is safe to operate it.
- That a CI runner has, or should have, a default network path to production machinery.
