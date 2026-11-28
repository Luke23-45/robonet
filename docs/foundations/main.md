# **Workcell CI**

by Neryva

**Continuous integration and regression testing for industrial automation.**

Suggested repository: `workcell-ci`

# **Neryva Industrial Robotics: Final research decision**

**Research cut-off: November 18, 2026**

I have found something important that changes how we should finalize this project.

Technical direction retained — scope refined

We should retain the industrial automation testing direction, but I would not release CellGuard in the form we originally described.

The reason is that the market already has products doing much of that work.

- Siemens SIMIT supports software-in-the-loop and hardware-in-the-loop virtual commissioning, controller coupling, and simulation of industrial equipment.

- Visual Components supports PLC and virtual robot-controller connectivity, multi-manufacturer robot integration, and control-system testing.

- Machineering iPhysics connects different PLC, robot, and engineering environments for virtual commissioning.

- CODESYS Test Manager already provides automated unit, integration, and system testing, with CI/CD integration.

    cache.industry.siemens.com+5

These are not minor competitors. They overlap directly with our proposed product.

Building another general-purpose test runner, fault injector, or robot-cell simulator would therefore risk reinventing existing functionality.

However, the research also identifies a more specific opportunity:

**Change-aware regression testing for industrial automation software.**

This is a much sharper problem than simply running tests against a simulated robot cell.

It asks:

> When an engineer changes an industrial control program, can we automatically determine which existing tests are affected, select the smallest defensible regression suite, execute it, and provide evidence that the change has not broken the rest of the system?

That is the problem I would now lock as the technical foundation of Neryva's robotics project.

## **2. What the research says about the opportunity**

The most useful evidence comes from actual PLC regression-testing research.

### **A. There is an established technical problem**

A 2014 study from the Technical University of Munich investigated change-based regression testing in industrial PLC software.

Its central argument was that when control software changes, engineers must reassess affected functionality. Automatically identifying and classifying changes can help select relevant tests and reduce unnecessary execution.

portal.fis.tum.de

More importantly, a 2023 IEEE International Symposium on Software Reliability Engineering paper investigated this problem specifically for Function Block Diagram (FBD) programs.

**Published experimental result**

# **8 hours → 44 minutes**

Reported reduction in PLC test execution time using search-based regression test selection.

The researchers used:

- Three PLC case studies involving a reactor protection system.

- Two sets of program mutants.

- PLC-specific structural coverage metrics.

- Siemens TIA Portal and PLCSIM Advanced for test execution.

They reported the same fault-detection capability with the reduced execution time in their experiments.

ebiltegia.mondragon.edu

This is promising, but we must interpret it correctly.

It does not establish that our future software will reduce every factory's test time by the same amount. It demonstrates that test selection can make a substantial difference in particular PLC systems.

It also gives us a research foundation rather than requiring us to invent the entire testing methodology.

### **B. The research is continuing**

There are more recent developments:

- **2024:** Researchers investigated LLM-generated test cases for PLC and DCS control logic. They found that generated test assertions could be incorrect and still required manual adaptation.

    arxiv.org

- **2025:** PyLC+ proposed translating IEC 61131-3 PLC programs into Python for automated testing, with support for stateful function blocks and combinations of LLM-driven and search-based test generation. The researchers evaluated it using industrial train-control software.

    doi.org

This is why I would not make an LLM the central testing mechanism.

The core must be deterministic, with independently defined expected behaviour.

AI can eventually assist with test drafting, but it must not invent the assertions that determine whether an industrial controller is correct.

## **3. The exact product we should build**

I would now define the product as:

Final technical direction

# **Neryva Industrial Regression Testing**

**An open-source, change-aware regression testing framework for PLC-controlled manufacturing systems, initially focused on robot-cell coordination.**

The software analyses changes in industrial control programs, identifies potentially affected tests, executes the selected regression suite against an existing test environment, and produces reproducible verification evidence.

The robot cell is our initial application domain.

The technical foundation is PLC software analysis, behavioural contracts, test selection, and execution.

This is an important distinction: we are not attempting to validate every physical movement of an industrial robot. We are validating the control logic and component interactions around the robot.

### **How it works**

**1. Existing automation project**

PLC program, I/O configuration, machine states and robot-cell interface definitions.

**2. Change analysis**

Compare project versions. Identify changed program units, variables, dependencies and affected interfaces.

**3. Regression test selection**

Identify tests associated with affected logic and signals. Expand the selection whenever impact is uncertain.

**4. Test execution**

Execute against an existing virtual controller, PLC runtime or supported simulation environment.

**5. Verification evidence**

Test results, execution traces, coverage, detected regressions, execution time and comparison with the previous version.

### **A concrete example**

Suppose an engineer modifies the PLC sequence governing CNC machine loading.

Previously, the machine accepted a robot loading request only after receiving the required machine-ready confirmation.

The engineer changes the relevant PLC function block.

The project comparison detects the changed function block.

CellGuard identifies the tests that depend on that function block, the signals it controls, and the related machine-loading sequence.

It selects tests covering:

| Test | Expected behaviour |
| --- | --- |
| Normal loading | Loading proceeds after valid permission |
| Machine busy | Loading request is not accepted prematurely |
| Missing acknowledgement | Defined timeout behaviour occurs |
| Invalid grip confirmation | Sequence enters its defined fault-handling state |
| Delayed response | The sequence handles the delayed signal correctly |
| Recovery | Operation can resume under the specified recovery conditions |

The test runner executes them.

The report shows exactly which expectations were met and which failed.

Importantly, the system must not silently omit a test because its dependency could not be understood. It should fall back to a broader test run when its change-impact analysis is incomplete.

That conservative behaviour is central to making the product trustworthy.

## **4. What should be standard and what should be ours?**

We must not create new industrial standards unnecessarily.

There are already appropriate foundations.

| Existing technology or standard | How we use it |
| --- | --- |
| IEC 61131-3:2025 | PLC language and programming semantics |
| IEC 61131-10 / PLCopen XML | Supported PLC project interchange |
| OPC UA | Industrial data connectivity where supported |
| OPC UA Robotics 1.02 | Robot asset and runtime information where implemented |
| Existing PLC runtime | Execute control programs |
| Existing virtual commissioning software | Provide simulation and controller execution |

IEC 61131-3:2025 defines Structured Text, Ladder Diagram, Function Block Diagram and Sequential Function Chart.

IEC

PLCopen XML, standardized through IEC 61131-10, provides an exchange format for IEC 61131-3 projects.

plcopen.org

However, we must not claim that it guarantees complete vendor-independent project compatibility. CODESYS documentation itself explains that its PLCopen XML exchange format covers a subset of its project elements and does not guarantee 100% compatibility.

help.plc.abb.com

OPC UA Robotics 1.02 is useful for standardized robot information, including asset configuration and runtime information. It is not a universal robot motion-programming or control-command interface.

OPC Foundation+1

Our architecture should therefore have explicitly supported adapters, rather than claiming universal support for every controller.

## **5. The precise competitive boundary**

This is how I would differentiate our work.

| Existing platform | Existing strength | Our proposed contribution |
| --- | --- | --- |
| Siemens SIMIT | Simulation, test design, regression and virtual commissioning | Change-to-test impact analysis across supported automation projects |
| CODESYS Test Manager | Automated PLC tests and CI execution | Program-dependency-based regression selection |
| TcUnit | TwinCAT unit testing | Project-level impact and integration-test selection |
| Visual Components | Multi-vendor virtual commissioning | Versioned, portable test specifications and change-aware selection |
| Machineering iPhysics | Vendor-independent digital-twin and commissioning workflow | Independent regression analysis and evidence interface |

These are proposed differentiation points, not verified exclusive capabilities. I have not established that no existing commercial product implements automated test selection or cross-tool test orchestration.

The specific public documentation I reviewed describes testing, regression, and simulation extensively, while the PLC change-selection research demonstrates a separate analytical technique worth productizing.

blog.siemens.com+5

**The product should not compete on simulation quality. It should compete on making changes in industrial control software cheaper and easier to verify.**

That is a much more disciplined position.

## **6. What the first implementation should contain**

I would freeze the first release as follows.

## **Version 0.1 — Regression Testing for a Robot-Integrated Machine**

Proposed 8–12 week engineering scope, subject to access to a suitable test environment.

**A. Project ingestion**

- Import one defined IEC 61131-3 project format or supported vendor export.

- Extract program units, variables and dependencies.

- Identify supported and unsupported constructs.

**B. Change-impact analysis**

- Compare two project versions.

- Identify changed programs and function blocks.

- Construct a dependency graph.

- Map changes to related signals and tests.

**C. Test specification**

- Define test scenarios as version-controlled files.

- Describe preconditions, inputs, expected states and timeouts.

- Associate tests with machine and robot interface contracts.

**D. Test execution**

- Execute through one existing PLC runtime or virtual-controller backend.

- Simulate the external I/O peer.

- Collect timestamps, states and execution traces.

- Execute selected tests or the full suite.

**E. Regression evidence**

- Show selected and skipped tests with reasons.

- Compare selected-suite and full-suite execution.

- Measure program coverage and mutation-based fault detection.

- Export machine-readable and human-readable results.

- Integrate with a Git-based CI workflow.

### **What we explicitly exclude**

No custom 3D simulator.

No new PLC programming language.

No RAPID, KRL or URScript compiler.

No replacement for RobotStudio, SIMIT, RoboDK or Visual Components.

No autonomous machine programming.

No safety PLC code generation or safety certification.

No universal vendor adapter in the first release.

No AI-generated expected results accepted without qualified review.

This scope is important. We should be able to explain the entire first release in one sentence and demonstrate one working engineering workflow.

## **7. Technology and implementation decisions**

My proposed stack:

| Component | Technology |
| --- | --- |
| Core analysis engine | Rust |
| Project ingestion and analysis tooling | Python where useful |
| Test specification | Versioned YAML/JSON schema |
| PLC interchange | PLCopen XML, with explicit supported subset |
| PLC parsing | Existing IEC 61131-3 parsing infrastructure |
| Development/test runtime | Beremiz as one candidate open-source backend |
| Industrial integration | Adapter-based; selected with design partner |
| Evidence | JSON, JUnit XML and HTML |
| CI integration | GitHub Actions initially |
| User interface | CLI first, web interface only when justified |

One important decision remains open: the first commercial controller backend.

I would not automatically choose Siemens merely because you encountered SCL.

Siemens provides TIA Portal Openness, an API for automating engineering workflows, including access to PLC project information. That could support an eventual Siemens integration.

TIAPortal+1

Beremiz provides an open-source IEC 61131-3 IDE and runtime, a command-line interface, and PLCopen XML project handling. It is useful for building a reproducible development environment without depending on expensive hardware.

Beremiz+2

However, a Beremiz test does not prove equivalence with Siemens SCL execution or a physical robot cell. That must be validated separately.

I would use Beremiz to prove the core test-selection architecture, and choose the industrial backend only after obtaining the design partner's actual controller environment.

## **8. The research contribution**

This is important because I do not want Neryva to publish a repository that merely combines existing libraries.

I want a technical contribution that can be evaluated.

I would frame our research around:

**Change-Aware Regression Testing for Industrial Automation Software Using Dependency Analysis and Behavioural Test Coverage.**

The central research questions would be:

1. Can changes in industrial control programs be mapped reliably to affected tests?

2. Can we reduce test execution time without materially reducing fault detection?

3. How should we handle incomplete program dependencies and vendor-specific constructs?

4. Can interface-level behavioural contracts help identify integration regressions that ordinary unit tests miss?

5. How does the approach perform against a full-suite execution baseline?

The strongest experiment would compare:

- Full regression-suite execution.

- Random test selection.

- Dependency-based test selection.

- Coverage- and mutation-aware selection.

We should measure:

| Metric | Why |
| --- | --- |
| Test execution time | Engineering efficiency |
| Fault-detection recall | Whether important faults are missed |
| Mutation score | Whether tests detect deliberately introduced defects |
| Change-impact precision | Whether selected tests are actually relevant |
| Change-impact recall | Whether affected tests are omitted |
| Analysis overhead | Whether the selection mechanism itself is worthwhile |
| Reproducibility | Whether independent runs produce consistent evidence |

I would also compare our results with the 2023 FBD research, while being explicit that our test model, supported PLC language, and industrial scenario may differ.

One rule is especially important:

**We must never claim that reduced test execution time proves that the unselected tests are safe to omit.**

Any reduced suite provides evidence within its supported model and analysis assumptions, not an absolute proof against all possible faults.

## **9. The long-term product roadmap**

This is where I see the project becoming substantial.

## **Evolution of the platform**

1. **0.1 — Change-aware PLC regression**

    One supported PLC format, dependency mapping, test selection, reproducible execution and reports.

2. **0.2 — Robot-cell integration testing**

    Explicit robot–PLC interface contracts, multi-step sequences, timing and fault scenarios.

3. **0.3 — Multiple engineering backends**

    Integration with selected Siemens, Beckhoff, CODESYS and other supported test environments.

4. **0.4 — Advanced test intelligence**

    Coverage-guided selection, mutation testing, test-maintenance recommendations and change-impact explanations.

5. **1.0 — Industrial engineering workflow**

    Stable test specification, adapter SDK, reproducible evidence, enterprise integration and external engineering validation.

This gives us a coherent multi-year product direction without attempting to implement every feature immediately.

## **10. Commercial and societal value**

I want to be precise here.

The project is not going to directly improve industrial production simply by existing on GitHub.

Its potential value comes from reducing the cost and risk of maintaining automation software.

The first buyer is likely to be an industrial automation system integrator or machine builder that:

- Maintains multiple versions of machine-control software.

- Frequently modifies sequences and interfaces.

- Has a growing regression-test suite.

- Uses virtual PLCs or existing simulation infrastructure.

- Wants to reduce repetitive validation work.

The operational value is:

- Less repetitive regression execution.

- Earlier detection of unintended control-logic changes.

- Better evidence for factory acceptance tests.

- More reproducible engineering handovers.

- Fewer preventable issues reaching physical commissioning.

There is also a potential worker and equipment benefit from detecting functional defects before deployment. However, that should not be confused with proving functional safety.

ISO 10218-2:2025 covers the integration, commissioning, operation and maintenance of industrial robot applications and cells. Our software must remain an engineering verification aid, not a substitute for the required safety engineering and conformity processes.

iso.org+1

The commercial model would be open-source core plus paid engineering integrations, enterprise deployment, custom adapters and support.

I would not assume SaaS is the right model. Many industrial engineering environments require on-premises installations, isolated networks, and customer-controlled software.

## **11. Three decisions before the project is fully locked**

There are three things I would not quietly decide on Neryva's behalf.

| Decision | Recommended position |
| --- | --- |
| Initial PLC language | IEC 61131-3 Structured Text, with explicitly limited Siemens SCL compatibility later |
| Initial execution environment | Beremiz for development; actual industrial backend selected through customer discovery |
| Initial manufacturing scenario | CNC machine tending, provided a representative project or integrator supports it |

Also, one naming issue: **I would not publish the project under CellGuard yet.** A US trademark record identifies Rockwell Automation's CELLGUARD mark for automated safety and monitoring systems in industrial or manufacturing work zones, which is directly adjacent to our proposed application. We need a separate name and proper trademark clearance before public branding.

ttabvue.uspto.gov+1

The project direction is worth retaining; the name is not cleared.

# **12. Final go/no-go criteria**

Before committing the full development effort, I would require five pieces of evidence.

**Project validation gate**

- Interview five qualified automation engineers or system integrators.

- Obtain one representative PLC project and its relevant test scenarios, with authorization to use them.

- Establish the existing test workflow and baseline execution time.

- Demonstrate that change-aware selection reduces unnecessary execution without losing detections in the agreed mutation benchmark.

- Secure one external engineering team willing to evaluate the result.

If the prospective users already have adequate change-aware test selection in their existing tools, we stop rather than manufacture a market gap.

# **Final decision**

Recommended project direction

# **Neryva — Industrial Automation Regression Testing**

**An open-source, change-aware regression-testing framework for PLC-controlled industrial systems, starting with robot-cell coordination.**

**The specific problem:** Engineers need to know which tests to rerun after modifying industrial control software, without blindly executing unnecessarily large test suites or silently missing affected behaviours.

**The technical contribution:** Change-impact analysis, dependency-aware test selection, behavioural test contracts, deterministic execution, and reproducible fault-detection evidence.

**The first application:** PLC-controlled CNC machine tending.

**The first release:** One supported PLC environment, one simulated robot-cell interface, a reproducible test suite, and an independently evaluated change-aware regression engine.

My confidence is high that this is a legitimate research problem and that the underlying technical methods are worth investigating. My confidence in its commercial differentiation is moderate, because we have not yet verified whether integrators would pay for a separate change-aware testing layer.

That distinction matters. We have enough evidence to freeze the technical direction, but not enough to claim product-market fit.

**I would lock the problem and engineering scope here. I would not expand it into robot programming, virtual commissioning, simulation, or autonomous factory engineering.**

The next engineering document should be the actual product specification: supported PLC subset, input project format, dependency graph, test-schema definition, change-selection algorithm, execution adapter contract, safety boundaries, benchmark methodology, and release acceptance criteria.
