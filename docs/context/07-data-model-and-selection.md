# 07 — Data model and selection

## Purpose

Record the core data model, the dependency graph, and the change-impact /
test-selection algorithm — the most technically important algorithm in Workcell CI
(system_design §8) — including its inputs, pipeline, modes, fallback conditions,
and the result/scope semantics that prevent a partial run being reported as a
full PASS.

## Traces to

- system_design §7 (§7.1 entities, §7.2 dependency graph, §7.3 graph closure),
  §8 (§8.1 inputs, §8.2 pipeline, §8.3 modes, §8.4 fallback, §8.5 result/scope).
- main.md §3 (worked example), §8 (metrics — see file 13 for the metric definitions).

## Main entities (system_design §7.1)

| Entity | Meaning |
| --- | --- |
| `Workspace` | One Workcell CI project |
| `SystemUnderTest` | The industrial automation system being evaluated |
| `ControllerProject` | One PLC engineering project |
| `ControllerProfile` | Vendor, runtime, version and semantic profile |
| `ProgramObject` | POU, function, function block, program, task or data block |
| `Symbol` | Variable, input, output, constant or structured field |
| `InterfaceBinding` | Relationship between PLC symbols and external signals |
| `Contract` | Expected behaviour of an interface or process |
| `TestScenario` | Versioned execution and assertion definition |
| `ExecutionBackend` | A specific runtime or simulator integration |
| `TestRun` | One actual test execution |
| `EvidenceArtifact` | Trace, result, report or diagnostic record |

**Identity rule (§7.1):** all identifiers should be stable across compatible
project revisions where identity can be established. If an import cannot determine
that an object corresponds to its previous version, it must mark identity as
**unresolved** instead of guessing based on its name.

## Dependency graph (system_design §7.2)

**Node types:** Project, POU, Function block instance, Variable, PLC task,
Physical I/O, Robot signal, Interface contract, Test.

**Relationship types:** Calls, Reads, Writes, Schedules, Maps to I/O, Implements
contract, Exercises, Asserts.

Simplified example (§7.2):

```text
POU: MachineSequence
   |
   +---- writes ----> MachineReady
   |
   +---- writes ----> RobotLoadPermit
                           |
                           +---- mapped to ----> PLC Output Q0.4
                           |
                           +---- contract -----> CNC_LoadHandshake
                                                      |
                                                      +---- exercised by ---> Test_Load_Normal
                                                      |
                                                      +---- exercised by ---> Test_Load_Timeout
                                                      |
                                                      +---- exercised by ---> Test_Load_Fault
```

**Edge provenance (§7.2):** the graph must preserve *why* each relationship
exists (`RobotLoadPermit` might be found through a direct output mapping, an
intermediate variable, a function-block instance, or a call chain — "These paths
are not equally certain"). Every edge should include provenance, e.g.:

```yaml
edge:
  source: POU.MachineSequence
  target: Symbol.RobotLoadPermit
  relation: writes
  origin: static_dataflow
  confidence: exact
  analysis_version: 0.1
```

**FLAG — §7.2 `analysis_version: 0.1` conflates product version with analysis
version.** The field name suggests the version of the analysis, but the value
`0.1` is the product version. Recorded here; do not treat `0.1` as a meaningful
analysis-version identifier. The analysis version needs its own versioning
(see file 14, OQ-18). `confidence` "must not be treated as a mathematical
guarantee. The important distinction is between supported, resolved relationships
and unknown relationships."

## Graph closure (system_design §7.3)

Impact identification is a graph-reachability problem: a changed variable
influencing three function blocks, influencing two physical outputs, exercised by
four test cases — all reachable tests must be identified. But closure must also
account for: shared global variables; indirect calls; dynamic/indirect references;
function-block internal state; tasks at different priorities; I/O image
configuration; external library behaviour; vendor-specific runtime features.

**Core invariant (§7.3): "An unknown dependency is not an absent dependency."**
If any of these creates an unresolved dependency, the system must expand the test
scope.

## Change-impact analysis — inputs (system_design §8.1)

A change is not only a source-code diff. Analysis must compare: (1) PLC source
programs; (2) variable and data-type declarations; (3) function-block definitions
and instances; (4) task configuration and scheduling; (5) I/O mappings;
(6) hardware and communication configuration; (7) library and runtime versions;
(8) controller and execution-environment configuration; (9) test scenarios and
contracts; (10) build and compiler versions. Changing a PLC timer preset, a task
priority, or an I/O mapping can affect behaviour without an obvious change to the
main program's control flow.

## Analysis pipeline (system_design §8.2) — RECONSTRUCTED FROM PROSE

§8.2's diagram is a destroyed artefact (single-line ~8,153-char ChatGPT Mermaid
CSS blob, nodes only, no edges — see file 15). The flowchart below is
reconstructed from §8.2 steps 1–8 in prose; it is not a recovered original.
Node labels are recoverable in flow order: Baseline + candidate project →
Normalize → Identify changes → Resolve identity → Compute affected symbols →
Follow dependencies → Map to contracts/tests → Analysis complete and supported? →
(Yes) Generate conservative impacted suite / (No) Fall back to full suite →
Execution planner → Execute through approved backend → Evaluate results and record scope.

```mermaid
flowchart TB
    A["Baseline project + candidate project"] --> B["Normalize supported project objects"]
    B --> C["Identify source and configuration changes"]
    C --> D["Resolve object identity"]
    D --> E["Compute affected symbols and program units"]
    E --> F["Follow data, control, task and I/O dependencies"]
    F --> G["Map affected behaviour to contracts and tests"]
    G --> H{"Analysis complete and supported?"}
    H -- Yes --> I["Generate conservative impacted suite"]
    H -- No --> J["Fall back to full regression suite"]
    I --> K["Execution planner"]
    J --> K
    K --> L["Execute through approved backend"]
    L --> M["Evaluate results and record scope"]
```

Steps in prose (§8.2): **1.** Compare the projects (structured change set).
**2.** Resolve stable object identities. **3.** Find direct changes (affected
functions, function blocks, variables, configuration objects, tasks).
**4.** Compute the impact closure (data/control dependencies, call relationships,
shared state, external signal mappings). **5.** Map changes to contracts.
**6.** Map contracts to tests. **7.** Evaluate completeness (change and all
dependencies within supported analysis). **8.** Choose execution scope — impacted
suite only if the analysis is qualified for that change class; otherwise full suite.

## Selection modes (system_design §8.3)

| Mode | Behaviour | Intended use |
| --- | --- | --- |
| `FULL` | Run every registered test | Initial baseline, release, unknown change, full verification |
| `CONSERVATIVE_IMPACT` | Run every test in the resolved dependency closure; expand on uncertainty | Change-aware CI |
| `PRIORITIZED_FULL` | Order tests by predicted relevance but execute the whole suite | Safe early optimisation and CI feedback |

`PRIORITIZED_FULL` is "particularly useful. Until the selection engine has been
thoroughly validated, we can prioritize likely relevant tests without omitting
any tests. That delivers faster feedback while retaining the full regression evidence."

## Fallback conditions (system_design §8.4)

Default to a full test run on: unsupported language construct; unresolved or
ambiguous object identity; change to an unsupported function block or library;
unknown dynamic call or alias; task-priority or execution-schedule change; change
to timer or clock semantics; compiler or runtime version change; changed global
structure with incomplete dependency information; I/O mapping that cannot be
resolved; importer or analysis-tool version not qualified for this project profile.
"There is no reason to sacrifice coverage merely to advertise a smaller test suite."

## Result vs scope (system_design §8.5)

**Result values:** `PASS` (the declared full test suite passed); `FAIL` (at least
one executed assertion failed); `INCONCLUSIVE` (required evidence/semantic
information insufficient); `UNSUPPORTED` (project contains functionality outside
the declared support profile); `ERROR` (test infrastructure/execution failed);
`CANCELLED` (run cancelled).

**Scope (carried with every result):**

```yaml
scope:
  type: full | impacted | prioritized-full
  executed_tests: 18
  available_tests: 42
  omitted_tests: 24
  selection_reason: dependency_closure
```

**FLAG — §8.5 numbers are ILLUSTRATIVE, not labelled as such in the design:**
18 executed / 42 available / 24 omitted is arithmetically consistent
(18 + 24 = 42) but the design does not label the example illustrative. Treat as
invented numbers; do not cite them as measured results.

**Hard rule (§8.5):** a partial execution can pass its selected tests without
establishing that every requirement remains verified. **Never convert that into
an unqualified overall `PASS`.** The CI interface must distinguish test outcome
from test scope. Rothermel & Harrold's controlled-regression-testing qualification
(file 02) is the reason this distinction matters.

## Open questions

- **OQ-18 — Analysis versioning.** Define an analysis-version scheme distinct
  from the product version (the §7.2 `analysis_version: 0.1` conflation).
- **OQ-19 — Confidence scale.** Define what non-`exact` confidence values mean,
  if the field is retained at all (file 02, OQ-07 — same question under two IDs;
  register cross-ref in file 14).

## What must NOT be claimed

- That an omitted test is verified, or that a partial-suite PASS is an unqualified
  overall PASS.
- That reduced execution time proves unselected tests safe (main.md §8).
- That identity can be guessed from a name when it cannot be established.
- That the §8.2 flowchart above is the original diagram — it is reconstructed
  from prose.
- That the §8.5 scope numbers (18/42/24) are measured results.
