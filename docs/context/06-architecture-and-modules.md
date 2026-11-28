# 06 — Architecture and modules

## Purpose

Record the proposed system architecture: modular local-first monolith, module
boundaries, the source-model vs runtime-model distinction, the proposed
repository/crate layout, languages, and the adapter protocol — plus the
module→crate gap the foundations leave open.

## Traces to

- system_design §6 (§6.1 system context, §6.2 module boundaries, §6.3 source vs
  runtime model), §13 (§13.1 repository structure, §13.2 storage).
- main.md §7 (stack table).

## Architectural decision (FROZEN as proposed — ADR-001, system_design §18)

**Modular local-first application with replaceable project and execution
adapters. Modular monolith — not microservices, not a distributed platform,
not a PLC simulator built from scratch** (system_design §6). Rationale: a local
engineering tool should be easy for an integrator to install, run against an
isolated project, and connect to an existing development workflow. No distributed
services, message broker, Kubernetes, or remote orchestration cluster for the
first release (system_design §13). Isolation boundary matters more than the
number of services.

**Ownership boundary (system_design §6.1):** existing execution systems remain
authoritative for the program execution they actually provide. Workcell CI owns
orchestration, selection, contracts, and evidence — not the PLC's execution engine.

## System context — RECONSTRUCTED FROM PROSE

system_design §6.1's diagram is a destroyed artefact: a single-line ~8,267-char
ChatGPT Mermaid CSS blob with node labels but no arrows/edges (see file 15).
The CSS was NOT copied here. The diagram below is reconstructed from §6 prose
only; edges are the reconstructor's inference from the module descriptions and
the §8 pipeline, and group membership is unrecoverable (the blob lists group
labels but not which nodes belong to which group).

```mermaid
flowchart TB
    subgraph PU["Project Understanding"]
        PI["Project Import Adapters"]
        PF["PLC Language Frontends"]
        NPM["Normalized Project Model"]
    end
    subgraph CIA["Change and Impact Analysis"]
        PD["Project / Configuration Diff"]
        TDG["Typed Dependency Graph"]
        CS["Conservative Test Selection"]
    end
    subgraph TE["Test Execution"]
        EP["Execution Planner"]
        EBA["Execution Backend Adapter"]
        RT["Existing PLC Runtime / Virtual PLC"]
        TD["Robot / Machine Test Double"]
        TC["Trace Collector and Assertion Engine"]
    end
    subgraph EB["Expected Behaviour"]
        RC["Robot-PLC Interface Contracts"]
        VTC["Versioned Test Catalog"]
    end
    subgraph EV["Evidence"]
        REE["Result and Evidence Engine"]
        CI["CI Provider / Engineering Report"]
    end
    AE["Automation Engineer"] --> CLI["Workcell CI CLI and Orchestrator"]
    VC["Version Control / Project Export"] --> PI
    CLI --> PI
    CLI --> PD
    CLI --> CS
    CLI --> EP
    PI --> PF --> NPM
    NPM --> PD
    PD --> TDG --> CS
    RC --> CS
    VTC --> CS
    CS --> EP --> EBA --> RT
    EBA --> TD
    RT --> TC
    TD --> TC
    TC --> REE --> CI
```

**Recoverable labels from the destroyed §6.1 blob (23 total = 18 node labels +
5 group labels):** Result and Evidence Engine, CI Provider / Engineering Report,
Execution Planner, Execution Backend Adapter, Existing PLC Runtime / Virtual PLC,
Robot / Machine Test Double, Trace Collector and Assertion Engine, Robot–PLC
Interface Contracts, Versioned Test Catalog, Project / Configuration Diff, Typed
Dependency Graph, Conservative Test Selection, Project Import Adapters, PLC
Language Frontends, Normalized Project Model, Automation Engineer, Version
Control / Project Export, Workcell CI CLI and Orchestrator. **Group labels (5):**
Project Understanding / Change and Impact Analysis / Test Execution / Expected
Behaviour / Evidence — membership unrecoverable. **Edges: UNRECOVERABLE.** The
diagram above must be treated as a reconstruction, not a recovered original.
(The 18 node labels match the 18 nodes in the reconstructed diagram above;
v1 wrongly listed all 23 strings as node labels.)

## Module boundaries (system_design §6.2 — 13 modules)

| Module | Responsibility | Must not do |
| --- | --- | --- |
| `project-ingest` | Import and fingerprint engineering projects | Rewrite source code |
| `plc-frontends` | Parse supported PLC representations | Claim unsupported syntax is understood |
| `project-model` | Store normalized objects and relationships | Pretend vendor semantics are universal |
| `change-engine` | Identify changes across versions | Decide test relevance using filenames alone |
| `dependency-engine` | Construct and query typed dependency graphs | Ignore unresolved dependencies |
| `contract-engine` | Define robot–PLC and machine-interface behaviour | Generate safety logic |
| `test-catalog` | Store versioned test scenarios and assertions | Derive expected behaviour automatically from the code under test |
| `selection-engine` | Select the affected regression suite conservatively | Mark omitted tests as verified |
| `execution-adapters` | Invoke supported runtime and testing environments | Implement a second PLC runtime |
| `trace-engine` | Capture ordered execution evidence | Lose event ordering or timing provenance |
| `assertion-engine` | Evaluate deterministic expectations | Treat unknown results as successful |
| `evidence-engine` | Produce reproducible execution records | Report partial runs as complete validation |
| `ci-integrations` | Publish execution status to external CI | Control production machinery |

"These are conceptual module boundaries. They do not all need to become separate
Rust crates immediately. I would begin with a handful of crates grouped around
stable domain contracts." (system_design §6.2)

## Module→crate gap — RECORDED, NOT RESOLVED

**system_design §6.2 defines 13 modules; §13.1 proposes 11 crates:**
`wci-domain`, `wci-project`, `wci-normalize`, `wci-change`, `wci-dependency`,
`wci-contract`, `wci-test-spec`, `wci-selection`, `wci-execution`, `wci-trace`,
`wci-evidence`.

- `assertion-engine` and `ci-integrations` have **no crate**.
- `project-ingest` / `plc-frontends` / `project-model` collapse unclearly into
  `wci-project` / `wci-normalize` (and possibly `wci-domain`).
- No mapping is given in the foundations. **Do not invent a mapping.** Record as
  OPEN (file 14, OQ-16); the crate layout is a proposed decomposition, "not a
  mandate to create every directory and crate immediately" (§13.1).

## Proposed repository structure (system_design §13.1 — PROPOSED, not mandated)

```text
workcell-ci/
├── apps/workcell-cli/
├── crates/          # 11 crates listed above
├── adapters/
│   ├── plc/         # plcopen-xml/, vendor/
│   ├── runtime/     # reference/, vendor/
│   └── robot-cell/  # discrete-event/
├── schemas/         # project/, contracts/, tests/, evidence/
├── examples/cnc-machine-tending/
├── benchmarks/      # project-pairs/, regression-tests/, mutations/, expected-results/
├── integrations/    # github-actions/, gitlab/, jenkins/
├── docs/            # architecture/, standards/, design-decisions/, verification/, threat-model/
└── tests/           # unit/, integration/, property/, conformance/
```

Note: `docs/design-decisions/` in this layout is where ADR-001–012 (§18) "should
be recorded … with implementation changes required to update the corresponding
ADR" — the ADRs in file 14 are proposed drafts, not filed ADRs.

## Source model vs runtime model (system_design §6.3)

Two related but separate models; a static parser cannot infer every runtime
behaviour from the source file.

- **Source model** — what the project contains: PLC programs, function blocks,
  variables, calls, data declarations, tasks, configurations, I/O mappings,
  libraries and versions.
- **Runtime model** — how the execution environment behaves: task scheduling,
  scan cycles, input sampling, output updates, retained state, timer behaviour,
  interrupts and event-triggered tasks, startup/restart behaviour, runtime/library
  versions. PLC runtimes can use cyclic, event-triggered, freewheeling, or other
  task configurations.

Workcell CI must capture the runtime configuration alongside the source: "This is
not optional metadata. It is part of the test's technical identity." (§6.3)
The Siemens execution-organisation sentence in §6.3 is UNVERIFIED from a primary
source — see file 03.

## Implementation languages (system_design §13.1; main.md §7 — PROPOSED)

| Component | Language |
| --- | --- |
| Core domain, dependency graph, execution orchestration | Rust |
| Specialised PLC parsing / analysis adapters | Python or Rust, depending on existing libraries |
| Siemens Windows engineering integration, if selected | C#/.NET adapter |
| Test definitions and contracts | YAML/JSON |
| CI integration | CLI, JSON, JUnit XML |

**Stack drift flag (main.md §7 vs system_design §13):** main.md lists Rust +
Python where useful + YAML/JSON + PLCopen XML + Beremiz + GitHub Actions + CLI
first. system_design §13 **adds**: JSON-RPC over stdio adapter protocol, SQLite,
C#/.NET Siemens adapter, GitLab/Jenkins integrations. Record as new decisions
in the design, not in main.md; they are proposed, not frozen. Vendor-specific
integrations stay outside the Rust core (e.g. TIA Portal Openness has its own
supported environment/API/version constraints; it should be an adapter process,
not a dependency contaminating the core).

**Adapter protocol (system_design §13.1):** versioned interface between adapters
and core; "a simple local process protocol, such as JSON-RPC over standard
input/output, for the first release. We should only introduce a more elaborate
RPC system when there is a concrete requirement for it."

## Storage (system_design §13.2)

SQLite for local project metadata and run indexes; filesystem storage for
immutable source snapshots and evidence; JSON Schema for specification validation;
content hashes for identifying exact inputs/outputs. PostgreSQL is unnecessary
initially; introduce a server/centralised database only when multiple engineers
need to share projects, tests, permissions, and execution histories.

## Open questions

- **OQ-16 — Module→crate mapping.** Resolve the 13-module vs 11-crate gap
  (assertion-engine, ci-integrations, ingest/frontends/model collapse) before
  creating crates.
- **OQ-17 — Adapter protocol versioning.** JSON-RPC over stdio is proposed; the
  versioning policy for the adapter interface is not specified.

## What must NOT be claimed

- That the §6.1 diagram above is the original diagram — it is a reconstruction
  from prose; edges and group membership are unrecoverable.
- That every module maps to a crate, or that the §13.1 layout is mandated.
- That a static parser can infer runtime behaviour, or that vendor semantics are
  universal (the project-model "must not" is explicit).
- That Workcell CI implements a second PLC runtime (execution-adapters "must not").
