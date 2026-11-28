# 01 — Product and users

## Purpose

Define what Workcell CI is, who it is for, what it does and does not do, and
where the product definition itself is unsettled. This file is the product
thesis; architecture, theory, and verification live in files 02, 06, and 13.

## Traces to

- system_design §1 (executive engineering decision), §2 (three testing levels),
  §4 (product definition, four responsibilities, primary users), §20
  (final assessment: established vs not established).
- main.md §3 (product definition, worked example), §6 (v0.1 scope and exclusions),
  §9 (roadmap 0.1–1.0), §10 (commercial/societal value), §11 (three decisions),
  §12 (go/no-go criteria — full text in file 14).

## Product thesis (FROZEN as proposed — system_design §4)

> **Workcell CI — a change-aware regression-testing and evidence-orchestration
> framework for PLC-controlled industrial systems.**

It connects source and configuration changes to the PLC tests and
robot-cell interface tests that may be affected, then coordinates execution
through existing runtimes and engineering tools. It helps engineering teams answer:
*What changed? Which existing tests are affected? What was actually executed?
What evidence supports the result?* (system_design §4)

Four responsibilities (system_design §4.1):

1. **Understand changes** — ingest supported PLC project representations,
   identify changed engineering objects, build a dependency model.
2. **Understand test relevance** — connect test cases and cell-interface
   contracts to the source objects, signals, and requirements they cover.
3. **Orchestrate existing execution environments** — execute through supported
   vendor tools or compatible PLC runtimes rather than reimplementing their semantics.
4. **Preserve evidence** — record source versions, runtime versions, test-selection
   reasoning, inputs, observed events, assertions, and results.

The central product is not the execution engine alone. It is the connection
between the engineering change, affected behaviour, execution, and resulting
evidence (system_design §4).

## Testing levels (system_design §2)

| Level | Question | v0.1 scope |
| --- | --- | --- |
| 1 — PLC program testing | Does an individual program / function / function block behave as expected under specified inputs? (timers, state transitions, interlocks, reset logic) | Yes — establish in v0.1 |
| 2 — Cell-interface testing | Do the PLC and robot agree on their shared operating protocol? (request/acknowledgement, machine-ready, busy, fault handling, recovery) | Yes — narrow form in v0.1 |
| 3 — Integrated system validation | Does the complete robot cell behave correctly under defined operating scenarios? (production cycles, device failures, delayed responses, interruptions) | No — expand later through existing simulation integrations |

## Primary users (system_design §4.2; main.md §10)

**Industrial automation system integrators and machine builders** — organisations
that frequently modify PLC logic, machine configurations, robot interfaces, and
integration sequences, and already use TIA Portal, CODESYS, TwinCAT, or another
engineering environment. Workcell CI is an additional workflow around their
existing programming environment, not a replacement for it.

First buyer hypothesis (main.md §10, UNVERIFIED as a market claim): an integrator
or machine builder that maintains multiple versions of machine-control software,
frequently modifies sequences/interfaces, has a growing regression suite, uses
virtual PLCs or existing simulation infrastructure, and wants to reduce repetitive
validation work. Operational value claimed: less repetitive regression execution,
earlier detection of unintended control-logic changes, better evidence for factory
acceptance tests, more reproducible handovers, fewer preventable issues reaching
physical commissioning.

**Business hypothesis status (system_design §20, "not yet established"):** whether
integrators need another testing product; whether cross-vendor orchestration is an
important unmet need; whether Workcell CI adds enough value over Siemens/CODESYS/
TwinCAT tooling; whether change-aware selection retains fault detection across real
mixed-language projects; whether customers will pay for an independent evidence layer.
System_design §20 is explicit: the combination (change analysis + contracts +
conservative selection + existing runtimes + reproducible evidence) is "an engineering
hypothesis worth investigating", not "an established market gap or proven novelty".
Do not describe it as either.

## Worked example (main.md §3 — ILLUSTRATIVE)

An engineer modifies the PLC function block governing CNC machine loading
(previously: machine accepted a robot loading request only after the required
machine-ready confirmation). Project comparison detects the changed function
block; the framework identifies tests depending on that block, the signals it
controls, and the loading sequence, and selects: normal loading; machine busy;
missing acknowledgement (defined timeout); invalid grip confirmation (defined
fault-handling state); delayed response; recovery. The runner executes them and
the report shows exactly which expectations were met and which failed.

**Note on this example:** main.md §3 still says "CellGuard identifies the tests…"
in this passage. That is the superseded name — see "Name" below. The example's
substance (change → dependency → selection → execution → report) is the product
thesis; its wording is not authoritative.

**Conservative rule (main.md §3; system_design §8.4):** the system must not
silently omit a test because its dependency could not be understood. It falls
back to a broader (full) test run when change-impact analysis is incomplete.
That conservative behaviour is central to making the product trustworthy.

## Scope — v0.1 (main.md §6; system_design §16 Gates 0–5)

Proposed scope, subject to access to a suitable test environment (main.md §6):
8–12 weeks (see schedule conflict in "Open questions" below).

- **A. Project ingestion** — import one defined IEC 61131-3 project format or
  supported vendor export; extract program units, variables, dependencies;
  identify supported and unsupported constructs.
- **B. Change-impact analysis** — compare two project versions; identify changed
  programs/function blocks; construct a dependency graph; map changes to related
  signals and tests.
- **C. Test specification** — version-controlled test-scenario files: preconditions,
  inputs, expected states, timeouts; associated with machine/robot interface contracts.
- **D. Test execution** — through one existing PLC runtime or virtual-controller
  backend; simulate the external I/O peer; collect timestamps, states, traces;
  execute selected tests or the full suite.
- **E. Regression evidence** — selected and skipped tests with reasons; selected-
  vs full-suite comparison; program coverage and mutation-based fault detection;
  machine-readable and human-readable export; Git-based CI integration.

**Explicitly excluded in v0.1 (main.md §6; system_design §1):** no custom 3D
simulator; no new PLC programming language; no RAPID/KRL/URScript compiler; no
replacement for RobotStudio, SIMIT, RoboDK, or Visual Components; no autonomous
machine programming; no safety PLC code generation or safety certification; no
universal vendor adapter in the first release; no AI-generated expected results
accepted without qualified review.

**First milestone (system_design §20):** a change-to-evidence prototype — one PLC
project revision, its modified revision, a known test suite, a supported PLC
execution environment → structured diff, explainable impact graph, conservative
selection decision, executed tests, captured traces, reproducible evidence package.
Acceptance: correctly identifies controlled changes; omits no known impacted test
in the supported corpus; falls back to full execution whenever analysis is
incomplete; detects deliberately injected faults covered by the full reference
suite; reproduces the same results under the same pinned environment. "That is the
point at which Workcell CI starts becoming a real engineering product. Not when it
has a dashboard, a large repository, multiple adapters or an AI feature."

## Name — the one forbidden-name record

**The product name is Workcell CI. Do not publish under the name "CellGuard".**
main.md §11 states the project should not be published under that name yet: a US
trademark record is said to identify Rockwell Automation's CELLGUARD mark for
automated safety and monitoring systems in industrial or manufacturing work zones,
directly adjacent to the proposed application, and proper trademark clearance is
needed before public branding. **Trademark-claim status: UNVERIFIED** — no
registration number or link is given in either foundation file; the only marker is
`ttabvue.uspto.gov+1`. Record as an open verification task (file 14, OQ-05);
do not cite the Rockwell claim as an established fact, and do not use the
forbidden name anywhere else in this directory except this section. main.md §3's
use of the forbidden name in its worked example is a stale reference, recorded
here, not a second use.

## What is established vs not established (system_design §20)

Established (supported by existing research): PLC regression testing is a real
technical problem; regression-test selection has published PLC-specific approaches;
vendors provide PLC testing, virtual execution, and CI capabilities; PLC execution
semantics require explicit runtime awareness; robot–PLC coordination can be
represented through testable interface contracts; reproducible traces and
conservative impact analysis are technically feasible design goals.

Not yet established (requires validation): see "Primary users" above — the five
items listed there. Plus main.md's own confidence split: high confidence the
research problem and methods are legitimate; **moderate** confidence in commercial
differentiation, "because we have not yet verified whether integrators would pay
for a separate change-aware testing layer" (main.md, final decision).

## Open questions

- **OQ-01 — Decision contradiction (main.md §11 vs system_design §17).**
  main.md §11 *recommends* ST + Beremiz + CNC machine tending as the three
  decisions before the project is "fully locked". system_design §17 *reopens all
  three* (first PLC vendor, first language, first execution backend, plus Siemens
  integration) with spikes A/B/C. Recorded as OPEN; do not freeze both. See file 14.
- **OQ-02 — Schedule.** main.md §6: 8–12 weeks. system_design §16: proposed
  12 weeks (Gates 0–5, 2 weeks each). 12 is within 8–12; present both, do not
  invent a commitment. Customer access and toolchain availability affect the schedule.
- **OQ-03 — Roadmap gap.** main.md §9 plans 0.1 → 0.2 (robot-cell) → 0.3
  (multiple backends) → 0.4 (advanced intelligence) → 1.0 (industrial workflow).
  system_design §16 plans only the 0.1 gates and never mentions 0.2–1.0.
  Record the gap; the later milestones have no design trace.
- **OQ-04 — Licence / open-source status.** main.md §3/§10 assert an open-source
  core plus paid integrations/support. system_design never says open-source, never
  names a licence, yet §16 Gate 5 requires licensing audits. Licence UNDECIDED.
  See file 14.
- **OQ-05 — Trademark verification.** See "Name" above; verify the CELLGUARD
  record (registration number, status, goods/services) before any public branding.

## What must NOT be claimed

- That Workcell CI is a functional-safety verification platform, or that passing
  its tests establishes compliance with ISO 10218, IEC 61508, IEC 62061, or
  ISO 13849 (system_design §1).
- That vendor neutrality holds at source-code level, or that identical semantics
  exist across every PLC vendor (system_design §1: "We should not promise vendor
  neutrality at the source-code level… identical semantics across every PLC vendor
  are not [achievable]").
- That reduced test time proves unselected tests safe (main.md §8; system_design
  §8.5). A reduced suite is evidence within its supported model and assumptions only.
- That the product is a proven market gap, or that integrators will pay for it
  (system_design §20; main.md final decision).
- That the forbidden name in main.md §3 is the product name (see "Name" above).
