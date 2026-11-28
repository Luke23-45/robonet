## **1. Executive engineering decision**

Before getting into the architecture, I want to establish five decisions that should govern the entire design.

|Decision|Engineering position|
|---|---|
|Product|Workcell CI|
|Core problem|Change-aware regression testing for industrial control software|
|Initial application|PLC-controlled industrial robot cells|
|Primary technical contribution|Conservative change-impact analysis and regression-test selection|
|Execution strategy|Reuse existing PLC runtimes and virtual commissioning environments|

There are two important qualifications.

First, we should not promise vendor neutrality at the source-code level. A common testing interface is achievable; identical semantics across every PLC vendor are not. IEC 61131-3 defines common language families, but execution tasks, vendor extensions, runtime libraries, and configuration still matter.

IEC+2

Second, we should call the product _regression-testing infrastructure_, not a functional-safety verification platform. Passing its tests does not establish compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849.

The first release must have a deliberately limited support matrix and report unsupported constructs rather than silently approximating their behavior.

## **2. The central engineering problem**

I want to distinguish three levels of testing because confusing them would produce the wrong architecture.

**Level 1 — PLC program testing**

Does an individual program, function, or function block behave as expected under specified inputs?

Examples: timer behavior, state transitions, interlocks and reset logic.

**Level 2 — Cell-interface testing**

Do the PLC and robot agree on their shared operating protocol?

Examples: request/acknowledgement sequences, machine-ready status, busy signals, fault handling and recovery.

**Level 3 — Integrated system validation**

Does the complete robot cell behave correctly under the defined operating scenarios?

Examples: production cycles, device failures, delayed responses and process interruptions.

Workcell CI should ultimately support all three, but they have different execution requirements.

The first release should establish Level 1 and a narrow form of Level 2. Level 3 should be expanded through existing simulation integrations.

This gives us a progression without pretending that a PLC test runner can reproduce every physical characteristic of an industrial cell.

# **3. What the research establishes—and what it does not**

This is the most important section of the design. We need to separate established engineering knowledge from our proposed contribution.

## **3.1 The competitive landscape**

The original Workcell CI concept overlaps with existing products more than we initially acknowledged.

|Platform|Capabilities we must not recreate|
|---|---|
|Siemens TIA Portal Test Suite|PLC application and system tests, including virtual and hardware execution|
|Siemens SIMIT|Virtual commissioning, simulation, testing and regression workflows|
|CODESYS Test Manager|PLC unit, integration and system testing; automated reports and CI execution|
|TcUnit|TwinCAT PLC unit testing|
|PLCverif|Formal verification of PLC programs|
|ESBMC-PLC|SMT-based verification of supported Ladder Diagram programs|
|iec-checker|Static analysis of Structured Text|

For example, Siemens' system-test interface supports Arrange–Wait–Assert test cases through OPC UA, with software-in-the-loop execution through PLCSIM Advanced and hardware-in-the-loop testing on supported S7 controllers. It also provides APIs for importing and exporting test cases.

Test Suite+1

CODESYS Test Manager already supports unit and system tests, test scripts, reports and command-line execution for CI.

content.helpme-codesys.com+1

Therefore, these are not defensible product differentiators:

- Running PLC tests automatically.
    
- Generating JUnit reports.
    
- Integrating tests with GitHub Actions.
    
- Injecting a missing sensor signal.
    
- Running a test against a virtual PLC.
    
- Providing a generic visual testing dashboard.
    
- Implementing basic program-diff functionality.
    

We can use these capabilities, but we should not pretend to have invented them.

## **3.2 A particularly important existing research contribution**

Ugarte Querejeta and colleagues published _Search-based Test Case Selection for PLC Systems using Functional Block Diagram Programs_ at IEEE ISSRE 2023.

Their approach:

1. Uses existing PLC test cases.
    
2. Evaluates test quality using functional coverage and fault-detection criteria.
    
3. Uses multi-objective search to select smaller test suites.
    
4. Executes the selected tests against Siemens TIA Portal simulation.
    

Their three case studies included a 29-block FBD program for fault-tolerant reactor protection. In one reported case, TIA Portal simulation time fell from 8 hours, 7 minutes to 44 minutes, while retaining the study's measured mutation-detection capability.

ebiltegia.mondragon.edu+2

This is significant, but the experimental scope matters:

- Three case studies, not a representative sample of all PLC installations.
    
- A small set of programs and input/output variables.
    
- Specific coverage criteria and mutation operators.
    
- A particular simulation and execution setup.
    

The paper does not demonstrate a universal safe reduction technique for arbitrary PLC software.

ebiltegia.mondragon.edu+2

**Our product cannot claim that PLC regression-test selection is a novel research contribution.**

We need to build on that work and investigate a different engineering problem: the relationship between source changes, runtime semantics, robot-cell interfaces, existing vendor test suites, and reproducible evidence.

## **3.3 A second warning: PLC tools do not always mean the same thing**

A 2026 PLC verification benchmark provides a particularly useful warning.

Its authors found differences in accepted PLCopen XML representations and timer semantics between tool frontends. The benchmark uses explicit per-tool verdicts and ground truth rather than assuming that the same serialized program executes identically everywhere.

arxiv.org

This rules out one tempting architectural decision:

> We should not translate every PLC program into our own universal intermediate language, assume that translation preserves execution semantics, and then claim that our tests validate the original controller.

That would be technically unjustified.

IEC 61131-3 defines a common language framework, not a guarantee that all vendors' engineering environments, runtimes, libraries and configurations are semantically interchangeable.

IEC+2

Our architectural principle must therefore be:

**Analyze portable structure where possible; execute on the actual target runtime or an explicitly qualified virtual runtime. Never silently substitute an approximate runtime.**

# **4. The precise product definition**

I would now freeze Workcell CI's product thesis as follows.

Proposed product baseline

# **Workcell CI**

**A change-aware regression-testing and evidence-orchestration framework for PLC-controlled industrial systems.**

Workcell CI connects source and configuration changes to the PLC tests and robot-cell interface tests that may be affected, then coordinates execution through existing runtimes and engineering tools.

It helps engineering teams answer:

_What changed? Which existing tests are affected? What was actually executed? What evidence supports the result?_

This is deliberately narrower than a universal industrial test platform.

## **4.1 The product's four responsibilities**

**1. Understand changes.**

Ingest supported PLC project representations, identify changed engineering objects, and build a dependency model.

**2. Understand test relevance.**

Connect test cases and cell-interface contracts to the source objects, signals and requirements they cover.

**3. Orchestrate existing execution environments.**

Execute tests using supported vendor tools or compatible PLC runtimes rather than reimplementing their semantics.

**4. Preserve evidence.**

Record source versions, runtime versions, test selection reasoning, inputs, observed events, assertions and results.

The central product is not the execution engine alone. It is the connection between the engineering change, affected behavior, execution and resulting evidence.

## **4.2 The proposed primary users**

We should initially optimize for one type of organization:

**Industrial automation system integrators and machine builders.**

Their workflow frequently involves modifying PLC logic, machine configurations, robot interfaces and integration sequences.

The product should help an engineer who already uses TIA Portal, CODESYS, TwinCAT or another engineering environment.

We are not asking that engineer to abandon their existing programming environment.

We are providing an additional workflow around it.

The business hypothesis is that some integrators have test suites, simulation environments and project histories, but lack a sufficiently connected way of relating changes to tests and collecting comparable evidence across their projects.

That hypothesis still needs customer validation. Existing vendor tooling may be sufficient for many teams.

# **5. The foundational engineering theory**

This project needs more than a collection of test scripts. Its architecture should be derived from established theories.

I would use six major foundations.

## **5.1 Regression testing and program slicing**

**Foundational papers:**

- Weiser, M. (1984), _Program Slicing_, IEEE Transactions on Software Engineering.
    
- Rothermel, G. and Harrold, M. J. (1997), _A Safe, Efficient Regression Test Selection Technique_, ACM Transactions on Software Engineering and Methodology.
    

Program slicing investigates which statements influence a particular value or computation.

For Workcell CI, consider the following dependency:

```
PLC function block
      |
      v
MachineReady variable
      |
      v
RobotLoadPermit output
      |
      v
Robot loading interface
      |
      v
CNC loading test
```

If a program change modifies the logic producing `RobotLoadPermit`, a relevant test may be the CNC loading test, even if the test does not directly execute the modified source block.

A source-file-only diff is therefore insufficient.

We need to follow dependencies between:

- Program units.
    
- Function and function-block calls.
    
- Variables read and written.
    
- Global data.
    
- Function-block instances and retained state.
    
- PLC tasks.
    
- Physical and logical I/O.
    
- External device interfaces.
    
- Test scenarios and expected behavior.
    

Rothermel and Harrold's classic technique formalizes regression-test selection using program control-flow graphs and test execution histories.

An important qualification from their paper is that their proven safety result applies to controlled regression testing under stated assumptions. They explicitly distinguish safety from precision and explain that reduced suites cannot be treated as safe in arbitrary uncontrolled circumstances.

cs.purdue.edu+1

That distinction determines our selection algorithm.

**Our first principle: test selection must be conservative, and uncertainty must expand the selected test suite rather than reduce it.**

## **5.2 Discrete-event systems**

**Foundational paper:**

Ramadge and Wonham (1987), _Supervisory Control of a Class of Discrete Event Processes_.

Industrial robot cells are naturally described using events and discrete states.

A robot does not simply have a Boolean `running` value. It may be waiting for permission, performing an operation, reporting completion, recovering from a fault or waiting for an acknowledgement.

A PLC and its surrounding equipment form a collection of interacting discrete-event processes.

For example:

```
IDLE
  |
  | load request
  v
REQUESTED
  |
  | machine ready and permission granted
  v
LOADING
  |
  | load completed
  v
LOADED
  |
  | machine cycle accepted
  v
PROCESSING
  |
  | cycle completed
  v
UNLOADING
  |
  | unload completed
  v
IDLE
```

The actual state machine must come from the integrator's process specification. This diagram is an example, not a universal CNC protocol.

The discrete-event systems approach gives us a formal language for describing allowed and forbidden transitions.

SIAM Journal on Control and Optimization

For Workcell CI, it provides the theoretical basis for testing machine-state transitions and robot–PLC communication protocols.

## **5.3 Petri nets and concurrency**

**Foundational paper:**

Murata, T. (1989), _Petri Nets: Properties, Analysis and Applications_, Proceedings of the IEEE.

A finite-state machine is useful for one sequence. It becomes less expressive when several resources operate concurrently.

Consider a robot cell with:

- A robot.
    
- A CNC machine.
    
- A gripper.
    
- A shared loading area.
    
- A safety-related machine state, which is outside Workcell CI's verification authority.
    

The CNC machine and robot may be executing different processes concurrently.

Petri nets provide a mathematical way to represent states as places, events as transitions, and resource availability as tokens. They are particularly useful for examining resource conflicts, deadlocks and concurrency.

Proceedings of the IEEE

I would use them in a later modeling or analysis component, not introduce a complex Petri-net execution engine in the first release.

The practical first release can use explicit state-machine contracts.

## **5.4 Timed automata**

**Foundational paper:**

Alur and Dill (1994), _A Theory of Timed Automata_.

An industrial protocol is not defined only by what happens. It is often defined by when something must happen.

For example:

- A request must receive an acknowledgement within a configured deadline.
    
- A gripper confirmation must occur before the next process stage.
    
- A machine must not accept a second start request while its cycle is active.
    
- A stale acknowledgement must not be interpreted as a new acknowledgement.
    

Timed automata add clocks to finite-state models so that transition conditions can express timing constraints.

This is directly relevant to robot/PLC handshake testing.

But we must separate two forms of time:

1. **PLC execution time:** tasks, scan cycles and controller timer semantics.
    
2. **Observed elapsed time:** the timestamps collected by the runtime and test adapter.
    

One cannot automatically be substituted for the other.

## **5.5 Temporal logic and invariant checking**

**Foundational reference:**

Lamport (1994), _The Temporal Logic of Actions_.

Some requirements are better expressed as properties of an entire execution trace than as a single input/output assertion.

For example:

- A load permission must never be granted while the machine is not ready.
    
- Every accepted load request must eventually be completed or explicitly rejected.
    
- A fault must prevent the normal process from progressing until the specified recovery conditions are met.
    
- A completion signal must not be interpreted as valid after the associated process has been cancelled.
    

A temporal property monitor can evaluate these conditions against recorded execution events.

We should build a limited property-monitoring engine for the initial release rather than a general-purpose theorem prover.

For example, use a small supported set of operators:

|Operator|Meaning|
|---|---|
|`always`|Condition must hold throughout the trace|
|`eventually_within`|An event must occur before a defined deadline|
|`never_until`|An event is forbidden until another condition occurs|
|`sequence`|Events must occur in a specified order|
|`stable_for`|A condition must remain true for a specified interval|
|`rising_edge`|A signal must exhibit a valid low-to-high transition|

Each property must specify its clock semantics. If an execution backend cannot provide the required timing evidence, the result must be `UNSUPPORTED` or `INCONCLUSIVE`, not a pass.

## **5.6 Mutation testing**

A regression suite can pass while failing to detect the kinds of defects we care about.

Mutation testing provides an independent way to assess that.

We introduce controlled errors into a program, such as:

- Reverse a comparison operator.
    
- Change a timeout constant.
    
- Remove a condition from an interlock.
    
- Invert a Boolean assignment.
    
- Change an edge-triggered condition to a level-triggered condition.
    
- Remove a state transition.
    

Then we check whether the test suite detects the change.

The 2023 PLC regression-selection study used mutation testing to compare selected suites against the original tests. It is an appropriate experimental foundation, but the mutation operators must reflect the supported PLC language and runtime semantics.

ebiltegia.mondragon.edu+1

**I would make mutation detection a central product-quality measurement, not just a research appendix.**

# **6. The proposed system architecture**

Now I would translate those foundations into an implementable architecture.

The central architectural decision is a **modular local-first application with replaceable project and execution adapters**.

Not microservices.

Not a distributed platform.

Not a PLC simulator built from scratch.

A local engineering tool should be easy for an integrator to install, run against an isolated project, and connect to an existing development workflow.

## **6.1 System context**

#chatgpt-mermaid-_r_2dq_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(237, 237, 237);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-_r_2dq_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_2dq_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_2dq_ .error-icon{fill:rgb(48, 48, 48);}#chatgpt-mermaid-_r_2dq_ .error-text{fill:rgb(237, 237, 237);stroke:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2dq_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-_r_2dq_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-_r_2dq_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-_r_2dq_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-_r_2dq_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-_r_2dq_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-_r_2dq_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2dq_ .marker.cross{stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2dq_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-_r_2dq_ p{margin:0;}#chatgpt-mermaid-_r_2dq_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2dq_ .cluster-label text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2dq_ .cluster-label span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2dq_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-_r_2dq_ .label text,#chatgpt-mermaid-_r_2dq_ span{fill:rgb(237, 237, 237);color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2dq_ .node rect,#chatgpt-mermaid-_r_2dq_ .node circle,#chatgpt-mermaid-_r_2dq_ .node ellipse,#chatgpt-mermaid-_r_2dq_ .node polygon,#chatgpt-mermaid-_r_2dq_ .node path{fill:rgb(9, 23, 44);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-_r_2dq_ .rough-node .label text,#chatgpt-mermaid-_r_2dq_ .node .label text,#chatgpt-mermaid-_r_2dq_ .image-shape .label,#chatgpt-mermaid-_r_2dq_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-_r_2dq_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-_r_2dq_ .rough-node .label,#chatgpt-mermaid-_r_2dq_ .node .label,#chatgpt-mermaid-_r_2dq_ .image-shape .label,#chatgpt-mermaid-_r_2dq_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-_r_2dq_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-_r_2dq_ .root .anchor path{fill:rgb(175, 175, 175)!important;stroke-width:0;stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2dq_ .arrowheadPath{fill:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2dq_ .edgePath .path{stroke:rgb(175, 175, 175);stroke-width:1px;}#chatgpt-mermaid-_r_2dq_ .flowchart-link{stroke:rgb(175, 175, 175);fill:none;}#chatgpt-mermaid-_r_2dq_ .edgeLabel{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_2dq_ .edgeLabel p{background-color:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2dq_ .edgeLabel rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2dq_ .labelBkg{background-color:rgba(0, 0, 0, 0.5);}#chatgpt-mermaid-_r_2dq_ .cluster rect{fill:rgb(48, 48, 48);stroke:rgba(255, 255, 255, 0.15);stroke-width:1px;}#chatgpt-mermaid-_r_2dq_ .cluster text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2dq_ .cluster span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2dq_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(48, 48, 48);border:1px solid rgba(255, 255, 255, 0.15);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-_r_2dq_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2dq_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-_r_2dq_ .icon-shape,#chatgpt-mermaid-_r_2dq_ .image-shape{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_2dq_ .icon-shape p,#chatgpt-mermaid-_r_2dq_ .image-shape p{background-color:rgb(0, 0, 0);padding:2px;}#chatgpt-mermaid-_r_2dq_ .icon-shape .label rect,#chatgpt-mermaid-_r_2dq_ .image-shape .label rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2dq_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-_r_2dq_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-_r_2dq_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].node rect,#chatgpt-mermaid-_r_2dq_ [data-look="neo"].cluster rect,#chatgpt-mermaid-_r_2dq_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-_r_2dq_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-_r_2dq_-gradient);stroke-width:1px;}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-_r_2dq_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-_r_2dq_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2dq_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-_r_2dq_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2dq_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_2dq_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_2dq_ .node tspan[font-weight="normal"],#chatgpt-mermaid-_r_2dq_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-_r_2dq_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-width:1px;}#chatgpt-mermaid-_r_2dq_ .node rect,#chatgpt-mermaid-_r_2dq_ .node circle,#chatgpt-mermaid-_r_2dq_ .node ellipse,#chatgpt-mermaid-_r_2dq_ .node polygon,#chatgpt-mermaid-_r_2dq_ .node path{fill:rgb(0, 40, 77);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_2dq_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-_r_2dq_ .mermaid-decision .label-container{fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-dasharray:2,2;}#chatgpt-mermaid-_r_2dq_ .edgePaths .flowchart-link{stroke:rgb(175, 175, 175);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-_r_2dq_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2dq_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}EvidenceTest ExecutionExpected BehaviourChange and Impact AnalysisProject UnderstandingResult and Evidence EngineCI Provider / EngineeringReportExecution PlannerExecution Backend AdapterExisting PLC Runtime / VirtualPLCRobot / Machine Test DoubleTrace Collector and AssertionEngineRobot–PLC Interface ContractsVersioned Test CatalogProject / Configuration DiffTyped Dependency GraphConservative Test SelectionProject Import AdaptersPLC Language FrontendsNormalized Project ModelAutomation EngineerVersion Control / ProjectExportWorkcell CI CLI andOrchestrator

The key is that existing execution systems remain authoritative for the program execution they actually provide.

Workcell CI owns the orchestration, selection, contracts, and evidence—not the PLC's execution engine.

## **6.2 Module boundaries**

I would define the following modules.

|Module|Responsibility|Must not do|
|---|---|---|
|`project-ingest`|Import and fingerprint engineering projects|Rewrite source code|
|`plc-frontends`|Parse supported PLC representations|Claim unsupported syntax is understood|
|`project-model`|Store normalized objects and relationships|Pretend vendor semantics are universal|
|`change-engine`|Identify changes across versions|Decide test relevance using filenames alone|
|`dependency-engine`|Construct and query typed dependency graphs|Ignore unresolved dependencies|
|`contract-engine`|Define robot–PLC and machine-interface behavior|Generate safety logic|
|`test-catalog`|Store versioned test scenarios and assertions|Derive expected behavior automatically from the code under test|
|`selection-engine`|Select the affected regression suite conservatively|Mark omitted tests as verified|
|`execution-adapters`|Invoke supported runtime and testing environments|Implement a second PLC runtime|
|`trace-engine`|Capture ordered execution evidence|Lose event ordering or timing provenance|
|`assertion-engine`|Evaluate deterministic expectations|Treat unknown results as successful|
|`evidence-engine`|Produce reproducible execution records|Report partial runs as complete validation|
|`ci-integrations`|Publish execution status to external CI|Control production machinery|

These are conceptual module boundaries. They do not all need to become separate Rust crates immediately.

I would begin with a handful of crates grouped around stable domain contracts.

## **6.3 A particularly important distinction: source model versus runtime model**

We need two related but separate models.

**Source model**

Represents what the engineering project contains:

- PLC programs.
    
- Function blocks.
    
- Variables.
    
- Calls.
    
- Data declarations.
    
- Tasks.
    
- Configurations.
    
- Input/output mappings.
    
- Libraries and versions.
    

**Runtime model**

Represents how the actual execution environment behaves:

- Task scheduling.
    
- Scan cycles.
    
- Input sampling.
    
- Output updates.
    
- Retained state.
    
- Timer behavior.
    
- Interrupts and event-triggered tasks.
    
- Startup and restart behavior.
    
- Runtime/library versions.
    

A static project parser cannot infer every runtime behavior merely from the source file.

PLC runtimes can use cyclic, event-triggered, freewheeling, or other task configurations. Siemens also documents multiple execution organizations, including cyclic and interrupt-driven program execution.

content.helpme-codesys.com+1

Workcell CI must capture the runtime configuration alongside the source.

This is not optional metadata. It is part of the test's technical identity.

# **7. The core data model**

I would make this one of the most carefully designed parts of the project.

We need to avoid inventing a universal replacement for IEC 61131-3. Instead, we need a normalized model that preserves the identity and provenance of supported source elements.

## **7.1 Main entities**

|Entity|Meaning|
|---|---|
|`Workspace`|One Workcell CI project|
|`SystemUnderTest`|The industrial automation system being evaluated|
|`ControllerProject`|One PLC engineering project|
|`ControllerProfile`|Vendor, runtime, version and semantic profile|
|`ProgramObject`|POU, function, function block, program, task or data block|
|`Symbol`|Variable, input, output, constant or structured field|
|`InterfaceBinding`|Relationship between PLC symbols and external signals|
|`Contract`|Expected behavior of an interface or process|
|`TestScenario`|Versioned execution and assertion definition|
|`ExecutionBackend`|A specific runtime or simulator integration|
|`TestRun`|One actual test execution|
|`EvidenceArtifact`|Trace, result, report or diagnostic record|

All identifiers should be stable across compatible project revisions where identity can be established.

If an import cannot determine that an object corresponds to its previous version, it must mark identity as unresolved instead of guessing based on its name.

## **7.2 The dependency graph**

The dependency graph is the central data structure behind change-aware testing.

I would define several node classes:

**Node types**

Project

POU

Function block instance

Variable

PLC task

Physical I/O

Robot signal

Interface contract

Test

**Relationship types**

Calls

Reads

Writes

Schedules

Maps to I/O

Implements contract

Exercises

Asserts

A simplified graph:

```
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

The graph must preserve why each relationship exists.

For example, `RobotLoadPermit` might be found through a direct output mapping, an intermediate variable, a function-block instance, or a call chain.

These paths are not equally certain.

Every edge should therefore include provenance:

```
edge:
  source: POU.MachineSequence
  target: Symbol.RobotLoadPermit
  relation: writes
  origin: static_dataflow
  confidence: exact
  analysis_version: 0.1
```

`confidence` is a useful field, but it must not be treated as a mathematical guarantee. The important distinction is between supported, resolved relationships and unknown relationships.

## **7.3 Why we need graph closure**

Suppose a changed variable influences three function blocks, which influence two physical outputs, which are exercised by four test cases.

We need to identify all tests reachable through those dependency relationships.

This is a graph-reachability problem.

However, we must also account for:

- Shared global variables.
    
- Indirect calls.
    
- Dynamic or indirect references.
    
- Function-block internal state.
    
- Tasks running at different priorities.
    
- Input and output image configuration.
    
- External library behavior.
    
- Vendor-specific runtime features.
    

If any of these creates an unresolved dependency, the system must expand the test scope.

An unknown dependency is not an absent dependency.

That is a core design invariant.

# **8. Change-impact analysis and the test-selection algorithm**

This is the most technically important algorithm in Workcell CI.

I would design it conservatively.

## **8.1 Inputs to analysis**

A change is not only a source-code diff.

The analysis must compare:

1. PLC source programs.
    
2. Variable and data-type declarations.
    
3. Function-block definitions and their instances.
    
4. Task configuration and scheduling.
    
5. Input/output mappings.
    
6. Hardware and communication configuration.
    
7. Library and runtime versions.
    
8. Controller and execution-environment configuration.
    
9. Test scenarios and contracts.
    
10. Build and compiler versions.
    

Changing a PLC timer's preset, a task priority, or an I/O mapping can affect behavior without producing an obvious change to the main program's control flow.

## **8.2 Proposed analysis pipeline**

#chatgpt-mermaid-_r_2ec_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(237, 237, 237);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-_r_2ec_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_2ec_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_2ec_ .error-icon{fill:rgb(48, 48, 48);}#chatgpt-mermaid-_r_2ec_ .error-text{fill:rgb(237, 237, 237);stroke:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2ec_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-_r_2ec_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-_r_2ec_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-_r_2ec_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-_r_2ec_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-_r_2ec_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-_r_2ec_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2ec_ .marker.cross{stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2ec_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-_r_2ec_ p{margin:0;}#chatgpt-mermaid-_r_2ec_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2ec_ .cluster-label text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2ec_ .cluster-label span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2ec_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-_r_2ec_ .label text,#chatgpt-mermaid-_r_2ec_ span{fill:rgb(237, 237, 237);color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2ec_ .node rect,#chatgpt-mermaid-_r_2ec_ .node circle,#chatgpt-mermaid-_r_2ec_ .node ellipse,#chatgpt-mermaid-_r_2ec_ .node polygon,#chatgpt-mermaid-_r_2ec_ .node path{fill:rgb(9, 23, 44);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-_r_2ec_ .rough-node .label text,#chatgpt-mermaid-_r_2ec_ .node .label text,#chatgpt-mermaid-_r_2ec_ .image-shape .label,#chatgpt-mermaid-_r_2ec_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-_r_2ec_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-_r_2ec_ .rough-node .label,#chatgpt-mermaid-_r_2ec_ .node .label,#chatgpt-mermaid-_r_2ec_ .image-shape .label,#chatgpt-mermaid-_r_2ec_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-_r_2ec_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-_r_2ec_ .root .anchor path{fill:rgb(175, 175, 175)!important;stroke-width:0;stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2ec_ .arrowheadPath{fill:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2ec_ .edgePath .path{stroke:rgb(175, 175, 175);stroke-width:1px;}#chatgpt-mermaid-_r_2ec_ .flowchart-link{stroke:rgb(175, 175, 175);fill:none;}#chatgpt-mermaid-_r_2ec_ .edgeLabel{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_2ec_ .edgeLabel p{background-color:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2ec_ .edgeLabel rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2ec_ .labelBkg{background-color:rgba(0, 0, 0, 0.5);}#chatgpt-mermaid-_r_2ec_ .cluster rect{fill:rgb(48, 48, 48);stroke:rgba(255, 255, 255, 0.15);stroke-width:1px;}#chatgpt-mermaid-_r_2ec_ .cluster text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2ec_ .cluster span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2ec_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(48, 48, 48);border:1px solid rgba(255, 255, 255, 0.15);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-_r_2ec_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2ec_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-_r_2ec_ .icon-shape,#chatgpt-mermaid-_r_2ec_ .image-shape{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_2ec_ .icon-shape p,#chatgpt-mermaid-_r_2ec_ .image-shape p{background-color:rgb(0, 0, 0);padding:2px;}#chatgpt-mermaid-_r_2ec_ .icon-shape .label rect,#chatgpt-mermaid-_r_2ec_ .image-shape .label rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2ec_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-_r_2ec_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-_r_2ec_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].node rect,#chatgpt-mermaid-_r_2ec_ [data-look="neo"].cluster rect,#chatgpt-mermaid-_r_2ec_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-_r_2ec_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-_r_2ec_-gradient);stroke-width:1px;}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-_r_2ec_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-_r_2ec_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2ec_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-_r_2ec_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2ec_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_2ec_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_2ec_ .node tspan[font-weight="normal"],#chatgpt-mermaid-_r_2ec_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-_r_2ec_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-width:1px;}#chatgpt-mermaid-_r_2ec_ .node rect,#chatgpt-mermaid-_r_2ec_ .node circle,#chatgpt-mermaid-_r_2ec_ .node ellipse,#chatgpt-mermaid-_r_2ec_ .node polygon,#chatgpt-mermaid-_r_2ec_ .node path{fill:rgb(0, 40, 77);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_2ec_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-_r_2ec_ .mermaid-decision .label-container{fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-dasharray:2,2;}#chatgpt-mermaid-_r_2ec_ .edgePaths .flowchart-link{stroke:rgb(175, 175, 175);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-_r_2ec_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2ec_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}Baseline project + candidateprojectNormalize supported projectobjectsIdentify source andconfiguration changesResolve object identityCompute affected symbols andprogram unitsFollow data, control, task andI/O dependenciesMap affected behavior tocontracts and testsAnalysis complete andsupported?Generate conservativeimpacted suiteFall back to full regression suiteExecution plannerExecute through approvedbackendEvaluate results and recordscopeYesNo

The selection algorithm should work as follows.

**Step 1: Compare the projects.**

Generate a structured change set.

**Step 2: Resolve stable object identities.**

Match existing program elements between revisions.

**Step 3: Find direct changes.**

Identify affected functions, function blocks, variables, configuration objects and tasks.

**Step 4: Compute the impact closure.**

Use data dependencies, control dependencies, call relationships, shared state and external signal mappings.

**Step 5: Map changes to contracts.**

Identify machine and robot interface contracts potentially affected.

**Step 6: Map contracts to tests.**

Select test cases that exercise the affected behavior.

**Step 7: Evaluate completeness.**

Check that the change and all dependencies are within supported analysis.

**Step 8: Choose execution scope.**

Run the impacted suite only if the analysis is qualified for that change class. Otherwise run the full suite.

## **8.3 Three selection modes**

I would make selection behavior explicit in the product.

|Mode|Behavior|Intended use|
|---|---|---|
|`FULL`|Run every registered test|Initial baseline, release, unknown change, full verification|
|`CONSERVATIVE_IMPACT`|Run every test in the resolved dependency closure; expand on uncertainty|Change-aware CI|
|`PRIORITIZED_FULL`|Order tests by predicted relevance but execute the whole suite|Safe early optimization and CI feedback|

The third mode is particularly useful.

Until the selection engine has been thoroughly validated, we can prioritize likely relevant tests without omitting any tests.

That delivers faster feedback while retaining the full regression evidence.

## **8.4 The fallback conditions**

The system should default to a full test run when it encounters:

- An unsupported language construct.
    
- An unresolved or ambiguous object identity.
    
- A change to an unsupported function block or library.
    
- An unknown dynamic call or alias.
    
- A task-priority or execution-schedule change.
    
- A change to timer or clock semantics.
    
- A compiler or runtime version change.
    
- A changed global structure with incomplete dependency information.
    
- An input/output mapping that cannot be resolved.
    
- An importer or analysis-tool version not qualified for this project profile.
    

There is no reason to sacrifice coverage merely to advertise a smaller test suite.

## **8.5 A crucial result distinction**

The CI interface must distinguish between test outcome and test scope.

|Result|Meaning|
|---|---|
|`PASS`|The declared full test suite passed|
|`FAIL`|At least one executed assertion failed|
|`INCONCLUSIVE`|The required evidence or semantic information is insufficient|
|`UNSUPPORTED`|The project contains functionality outside the declared support profile|
|`ERROR`|Test infrastructure or execution failed|
|`CANCELLED`|The run was cancelled|

Additionally, each result carries a scope:

```
scope:
  type: full | impacted | prioritized-full
  executed_tests: 18
  available_tests: 42
  omitted_tests: 24
  selection_reason: dependency_closure
```

A partial test execution can pass its selected tests without establishing that every requirement in the project remains verified.

We must never convert that into an unqualified overall `PASS`.

Rothermel and Harrold's work makes this distinction particularly important: the formal safe-selection result depends on controlled regression testing and its assumptions.

cs.purdue.edu+1

# **9. Robot–PLC contracts and test specification**

I consider this the most important part of the workcell side of the system.

The PLC program can be tested in isolation, but the robot and PLC must agree on the meaning of their shared signals.

For example, `RobotReady = TRUE` does not tell us:

- Whether the signal is level-triggered or edge-triggered.
    
- Whether it indicates that the robot is initialized or merely not moving.
    
- Whether it is latched.
    
- Whether it can become stale.
    
- Which component owns it.
    
- When it must be cleared.
    
- Whether an acknowledgement is required.
    

Workcell CI must not infer these details from variable names.

They must be specified.

## **9.1 Interface contract**

I propose a versioned contract model with four parts:

**Signal declaration**

Defines the signal identity, data type, direction, owner, polarity and semantics.

**State model**

Defines allowed states and transitions.

**Timing requirements**

Defines deadlines, timeouts, stability intervals and clock interpretation.

**Behavioral properties**

Defines the conditions that must hold throughout execution.

For example:

```
schema: workcell-ci.io/v1

contract:
  id: cnc.load-handshake
  version: 1

signals:
  robot:
    load_request:
      type: bool
      owner: robot_controller
      direction: to_plc
      polarity: active_high
      semantics: level
      reset_condition: robot_load_complete

    grip_confirmed:
      type: bool
      owner: robot_controller
      direction: to_plc
      polarity: active_high
      semantics: level

  machine:
    ready:
      type: bool
      owner: cnc_controller
      direction: to_plc
      polarity: active_high
      semantics: level

  plc:
    load_permit:
      type: bool
      owner: plc_controller
      direction: to_robot
      polarity: active_high
      semantics: level

states:
  - idle
  - request_pending
  - loading
  - loaded
  - fault

properties:
  - id: permit_requires_machine_ready
    type: invariant
    expression: >
      load_permit implies machine.ready

  - id: request_has_bounded_response
    type: bounded_response
    trigger: robot.load_request
    response: plc.load_permit
    deadline:
      value: 10
      unit: plc_cycles
```

This is an illustrative design sketch, not a finalized schema.

In particular, the `10`-cycle deadline cannot be selected without a process specification and execution profile.

It also does not express every real industrial handshake. For example, if a protocol requires request acknowledgement, request retention until acknowledgement, and a separate completion acknowledgement, those transitions must be modeled explicitly.

## **9.2 Why signal semantics matter**

A PLC signal can have several interpretations:

|Semantics|Meaning|
|---|---|
|Level|Remains asserted while a condition holds|
|Rising edge|A low-to-high transition triggers an event|
|Falling edge|A high-to-low transition triggers an event|
|Latched|Remains set until an explicit reset|
|Pulse|Asserted for a bounded duration|
|State value|Represents the current state in an enumerated protocol|

We should also define:

- Active-high or active-low polarity.
    
- Default and invalid states.
    
- Signal ownership.
    
- Freshness and sequence information where available.
    
- Whether an acknowledgment is required.
    
- How signals are cleared or reset.
    
- What happens after a communication interruption.
    

An important example comes from ABB's robot application documentation, which describes why a positive, active handshake is preferable to treating the absence of an error indication as evidence that a condition is safe. A broken wire or defective signal path can otherwise be mistaken for success. This is an ABB-specific engineering recommendation, not a universal protocol specification.

library.e.abb.com

Our contract format should allow engineers to document such behavior rather than impose a universal handshake.

## **9.3 Test scenario format**

Tests should be version-controlled and human-readable.

I would use YAML with a versioned JSON Schema for structural validation.

A scenario has five parts:

1. Initial conditions.
    
2. Input stimulation.
    
3. Execution control.
    
4. Expected behavior.
    
5. Cleanup and reset.
    

Example:

```
schema: workcell-ci.test/v1

test:
  id: cnc.load.normal
  title: Normal CNC loading sequence

target:
  controller: main_plc
  contract: cnc.load-handshake

preconditions:
  - machine.ready == true
  - machine.door_open == true
  - robot.fault == false

stimulus:
  - at_cycle: 0
    set:
      robot.load_request: true

  - at_cycle: 2
    set:
      robot.grip_confirmed: true

expect:
  - type: bounded_response
    trigger: robot.load_request
    response: plc.load_permit
    max_cycles: 10

  - type: invariant
    expression: >
      plc.load_permit implies machine.ready

  - type: forbidden
    event: plc.start_machining
    until: robot.load_complete

reset:
  restore_initial_state: true
```

The names and conditions are illustrative.

The test specification must be checked against the actual controller's signal mapping and process requirements before execution.

## **9.4 Deterministic time handling**

There is a technical issue that deserves special attention.

A PLC may run a cyclic task, an event-triggered task, an interrupt task, and other scheduled work.

A test runner cannot safely interpret every deadline in wall-clock milliseconds when the actual requirement depends on PLC cycles.

I would support two explicit clock domains:

- `plc_cycles`: number of executions of a specified PLC task.
    
- `monotonic_time`: measured elapsed time from a defined runtime clock.
    

A third domain can be added later:

- `simulation_time`: time in a virtual plant or simulation environment.

A test must name its clock domain and the corresponding runtime profile.

For example, a ten-cycle deadline on a 10 ms task is not automatically equivalent to a 100 ms wall-clock deadline. Scheduling, execution overhead, missed cycles, other tasks and runtime behavior matter.

CODESYS documents the different PLC task types and their scheduling configuration; Siemens also documents task and interrupt execution behavior.

content.helpme-codesys.com+1

**We will never silently convert cycle-based requirements to milliseconds.**

# **10. Execution architecture: use the real target semantics**

This is where the quality of Workcell CI will ultimately be determined.

A testing platform is only as trustworthy as the environment in which it executes the program.

## **10.1 Execution backend responsibilities**

Each backend must implement a strict adapter interface.

Conceptually:

```
ExecutionBackend

  identify_runtime()
  identify_project()
  prepare_environment()
  load_project()
  reset_controller()
  start_controller()
  apply_input_stimulus()
  execute_cycles()
  read_process_state()
  collect_runtime_trace()
  stop_controller()
  restore_environment()
```

Not every runtime exposes every operation.

Each backend must declare its capabilities.

For example:

|Capability|Description|
|---|---|
|`project_import`|Can import or identify the engineering project|
|`cycle_control`|Can step or control execution cycles|
|`io_read_write`|Can stimulate inputs and observe outputs|
|`trace_collection`|Can collect ordered execution evidence|
|`virtual_controller`|Executes the actual PLC program in a supported virtual runtime|
|`system_test`|Supports tests through an external interface|
|`coverage`|Provides usable program or function-block coverage|
|`reset`|Can return to a known initial state|

We should reject a test plan requiring capabilities the backend does not have.

## **10.2 Three backend categories**

**A. Reference software runtime**

Used to build and reproduce the test-orchestration architecture in an open environment.

Candidate: Beremiz.

It is useful for developing a controlled test environment, but results must be labelled as results for that runtime. We cannot use them as proof of Siemens, Beckhoff or CODESYS runtime equivalence.

**B. Vendor virtual controllers**

The primary industrial execution path.

Candidates:

- Siemens PLCSIM Advanced.
    
- CODESYS runtime and Test Manager.
    
- Beckhoff TwinCAT with supported test tooling.
    

We should use the target manufacturer's test or simulation interfaces whenever they offer access to the real control program.

**C. Hardware-in-the-loop**

A later, separately qualified integration.

It can provide evidence involving real hardware, but it must operate in an isolated test environment with appropriate human controls, access restrictions and physical safeguards.

Siemens documents PLCSIM Advanced as a virtual controller environment and TIA Portal system tests using OPC UA. CODESYS documents command-line execution of its Test Manager scripts. These are examples of existing capabilities we should integrate rather than replicate.

developer.siemens.com+3

## **10.3 Do not create a PLC interpreter**

This is an important architecture rejection.

We should not create our own interpreter for IEC 61131-3 merely to support testing.

An interpreter that approximates vendor-specific timers, task ordering, retained state, interrupts, and data types would introduce an additional semantic implementation that we would have to validate.

We should instead:

- Parse supported source representations for analysis.
    
- Use existing compilers and runtimes for actual program execution.
    
- Use model-based test doubles for external equipment.
    
- Record the runtime identity and semantics profile.
    
- Treat unsupported constructs conservatively.
    

For nontrivial industrial projects, executing the original program in the actual supported runtime is far more valuable than executing a simplified translation.

## **10.4 Robot and machine simulation boundary**

The first release should not implement robot kinematics or physics.

The test environment needs only a discrete-event model of the external devices to exercise PLC interfaces.

For example:

```
Robot test double:
  initialized
  ready
  load_request
  load_complete
  fault
  reset

CNC test double:
  ready
  door_open
  cycle_running
  cycle_complete
  fault
```

These are logical interface states.

A robot movement simulation, collision calculation, trajectory planner or dynamic physical model belongs to an established robotics simulator or OEM tool.

That keeps the project focused on the software-integration problem.

# **11. The change-analysis and execution evidence pipeline**

A principal-engineer design must address reproducibility, not merely produce a green or red CI badge.

A result without a known project revision, runtime version, test specification and execution trace is weak engineering evidence.

## **11.1 Evidence manifest**

Every execution should produce a manifest containing at least:

|Field|Purpose|
|---|---|
|Project hash|Exact source project tested|
|Configuration hash|Exact controller and I/O configuration|
|Normalized model hash|Exact analysis representation|
|Toolchain identity|Compiler and engineering-tool versions|
|Runtime identity|Actual execution runtime and version|
|Backend version|Workcell CI adapter and backend driver|
|Contract hash|Exact behavior requirements|
|Test-suite hash|Exact test definitions|
|Selection algorithm version|Reproducible selection reasoning|
|Clock profile|PLC task and time model|
|Random seed|Reproducible randomized scenarios|
|Execution trace|Observed behavior|
|Result|Pass, fail, inconclusive, unsupported or error|

The manifest should be immutable for each run.

If the code or test definition changes, that is a different evidence record.

## **11.2 Evidence bundle structure**

I would use a simple, exportable format:

```
artifacts/
  run-000142/
    manifest.json
    project-diff.json
    impact-analysis.json
    selection.json
    tests/
      cnc-load-normal.json
      cnc-load-timeout.json
      cnc-load-fault.json
    traces/
      execution-0001.ndjson
    assertions.json
    test-results.junit.xml
    report.html
```

JSON and JSONL/NDJSON support machine-readable records.

JUnit XML allows integration with established CI systems.

HTML provides a readable report for engineers.

We should include cryptographic hashes of generated artifacts, but not claim that hashing alone proves correctness or provides a digitally signed chain of custody.

## **11.3 Execution trace**

A trace event should contain:

```
{
  "sequence": 127,
  "clock_domain": "plc_cycles",
  "cycle": 42,
  "timestamp_monotonic_ns": 420000000,
  "source": "main_plc",
  "signal": "RobotLoadPermit",
  "old_value": false,
  "new_value": true,
  "event_type": "value_change"
}
```

This is a proposed schema example.

The actual timestamp and cycle values must come from the execution backend. Workcell CI must not fabricate cycle precision by sampling an external interface periodically.

## **11.4 Difference between expected and observed behavior**

I would keep three kinds of comparison:

1. **Requirement assertion:** Did the execution satisfy the independently specified behavior?
    
2. **Regression comparison:** Did a change alter previously observed behavior?
    
3. **Diagnostic comparison:** If behavior changed, which events and program elements explain the difference?
    

A baseline comparison must not automatically approve an unexpected change.

For example, if a revised PLC program no longer generates a `RobotLoadPermit` signal, we must not update the golden trace simply because the new execution differs.

That behavior requires an explicit engineering decision.

# **12. Industrial integration and cybersecurity**

This project runs near operational technology. That changes our deployment and security requirements.

NIST SP 800-82 Rev. 3 specifically addresses OT security while accounting for performance, reliability and safety constraints. A newer Revision 4 initial public draft was published on September 21, 2026, with its comment period open until November 30, 2026. We should treat Revision 4 as a draft, not a finalized standard.

CSRC+1

IEC 62443-4-1 defines secure development lifecycle requirements for products intended for industrial automation and control systems.

IEC+1

## **12.1 Deployment model**

My recommendation is local-first execution.

**Developer workstation / engineering network**

Source projects, version control, Workcell CI CLI

**Isolated test environment**

Virtual PLC, test adapters, device test doubles, test logs

**Evidence package and CI result**

Locally generated artifacts; selectively published through approved channels

There must be no default network path from the ordinary CI runner to production machinery.

The initial system should not need to connect to a live robot or PLC at all.

## **12.2 Mandatory security controls**

|Control|Initial requirement|
|---|---|
|Local execution|Must operate without external cloud dependency|
|Network access|Disabled unless explicitly required by a configured adapter|
|Production connectivity|Prohibited by default|
|Test environment|Explicitly identified and isolated|
|Authentication|Use OS-level access controls initially|
|Project integrity|Hash all imported projects and evidence|
|Secrets|Never store credentials in test fixtures or project repositories|
|Dependency security|Pin and audit third-party tooling|
|Audit|Record user, action, environment and execution result|
|Process isolation|Execute imported or external tools with restricted permissions|
|Remote reporting|Optional and separately configured|

For hardware-in-the-loop testing, the tool must not assume it can safely operate physical equipment merely because it can establish communication.

There must be a separate deployment qualification, physical safety assessment, human authorization, and isolation procedure.

## **12.3 Safety boundary**

The first release is **not**:

- A safety PLC verifier.
    
- An emergency-stop verifier.
    
- A protective-stop verification tool.
    
- A safety-system certification instrument.
    
- A replacement for machinery risk assessment.
    
- A means of changing safety-related logic automatically.
    

ISO 10218-2:2025 addresses the integration, commissioning, operation, maintenance and decommissioning of industrial robot applications and cells. Workcell CI must not represent its ordinary regression results as satisfying those requirements.

iso.org

# **13. Implementation-level architecture**

I would implement Workcell CI as a **modular monolith with isolated execution adapters**.

The isolation boundary is more important than the number of services.

We have no reason to introduce distributed services, a message broker, Kubernetes, or a remote orchestration cluster for the first release.

A local engineering application should be straightforward to install and operate in an isolated environment.

## **13.1 Proposed repository structure**

```
workcell-ci/
│
├── apps/
│   └── workcell-cli/
│
├── crates/
│   ├── wci-domain/
│   ├── wci-project/
│   ├── wci-normalize/
│   ├── wci-change/
│   ├── wci-dependency/
│   ├── wci-contract/
│   ├── wci-test-spec/
│   ├── wci-selection/
│   ├── wci-execution/
│   ├── wci-trace/
│   └── wci-evidence/
│
├── adapters/
│   ├── plc/
│   │   ├── plcopen-xml/
│   │   └── vendor/
│   │
│   ├── runtime/
│   │   ├── reference/
│   │   └── vendor/
│   │
│   └── robot-cell/
│       └── discrete-event/
│
├── schemas/
│   ├── project/
│   ├── contracts/
│   ├── tests/
│   └── evidence/
│
├── examples/
│   └── cnc-machine-tending/
│
├── benchmarks/
│   ├── project-pairs/
│   ├── regression-tests/
│   ├── mutations/
│   └── expected-results/
│
├── integrations/
│   ├── github-actions/
│   ├── gitlab/
│   └── jenkins/
│
├── docs/
│   ├── architecture/
│   ├── standards/
│   ├── design-decisions/
│   ├── verification/
│   └── threat-model/
│
└── tests/
    ├── unit/
    ├── integration/
    ├── property/
    └── conformance/
```

This is a proposed decomposition, not a mandate to create every directory and crate immediately.

### **Implementation language**

My recommendation is:

|Component|Language|
|---|---|
|Core domain, dependency graph and execution orchestration|Rust|
|Specialized PLC parsing or analysis adapters|Python or Rust, depending on existing libraries|
|Siemens Windows engineering integration, if selected|C#/.NET adapter|
|Test definitions and contracts|YAML/JSON|
|CI integration|CLI, JSON and JUnit XML|

There is a reason to keep vendor-specific integrations outside the Rust core.

For example, Siemens TIA Portal Openness has its own supported environment, API model and version constraints. It should be an adapter process, not a dependency that contaminates the core application.

The interface between adapters and the core should be versioned.

I would use a simple local process protocol, such as JSON-RPC over standard input/output, for the first release. We should only introduce a more elaborate RPC system when there is a concrete requirement for it.

## **13.2 Storage**

Use:

- SQLite for local project metadata and run indexes.
    
- Filesystem storage for immutable source snapshots and evidence.
    
- JSON Schema for specification validation.
    
- Content hashes for identifying exact inputs and outputs.
    

PostgreSQL is unnecessary initially.

We should only introduce a server and centralized database when multiple engineers need to share projects, tests, permissions and execution histories.

That is a product extension, not a prerequisite.

# **14. The first test environment: CNC machine tending**

We need one realistic engineering scenario that drives the entire architecture.

I would retain CNC machine tending because it naturally involves multiple discrete control components.

However, the first simulation should be a **logical process and I/O model**, not a physical robot simulator.

## **14.1 Cell configuration**

## **Reference Workcell**

[SYNERGI Premier automated manufacturing cell at Fanuc Open House - Machinery Market News](https://images.openai.com/static-rsc-4/ijr1QsQb9LFqtfuSxDYxXNHTuE59tjPpB0o_iKy-YsKyQZlVPMyCGq3WgpINVd91ULeiRtNtd0RY7R8_NJVULqtMrf8y7i54Mker12c0D3f_0dhuknzV1FBQ9uNCLZB1KPvAVr8EwSoM13n3rswru4nrSzovfXOlMzQPo8QYfMY?purpose=inline)

[machinery-market.co.uk](https://www.machinery-market.co.uk/news/35903/SYNERGI-Premier-automated-manufacturing-cell-at-Fanuc-Open-House?utm_source=chatgpt.com)

**PLC**

Machine sequence and handshake controller

**Robot controller**

Pick, load, unload and completion states

**CNC machine**

Ready, door and machining states

**Gripper**

Grip request and confirmation

## **14.2 Define the protocol independently of the implementation**

For the demonstration, we need an independently specified process protocol.

An illustrative sequence:

|State|Required condition|Expected action|
|---|---|---|
|`IDLE`|No active operation|Wait for request|
|`REQUESTED`|Valid loading request|Evaluate machine readiness|
|`PERMITTED`|Machine ready, required conditions satisfied|Grant loading permission|
|`LOADING`|Robot performs loading|Monitor completion|
|`LOADED`|Load confirmation received|Permit machine cycle|
|`PROCESSING`|Machine cycle active|Reject conflicting operations|
|`COMPLETE`|Machine signals completion|Request unloading|
|`UNLOADING`|Robot performs unloading|Verify completion|
|`IDLE`|Cycle complete|Reset process state|
|`FAULT`|Defined failure condition|Apply specified fault-handling transition|

The real project may use different states or handshakes. This reference system is an example for testing our implementation, not a prescription for factories.

## **14.3 Initial scenario suite**

I would start with the following tests.

|Group|Scenario|Expected verification|
|---|---|---|
|Normal|Complete machine-tending cycle|All required state transitions occur|
|Admission|Machine not ready|Loading is not permitted|
|Admission|Door not confirmed open|Loading is not permitted|
|Handshake|Missing acknowledgement|Defined timeout response|
|Handshake|Duplicate request|No unintended second cycle|
|Handshake|Stale completion signal|Previous completion is not reused|
|Device failure|Gripper confirmation absent|Sequence does not falsely complete loading|
|Device failure|Robot fault|Correct fault response|
|Communication|Delayed response|Timing contract is respected|
|Recovery|Explicit reset after failure|Valid recovery sequence|

Ten scenarios are sufficient to exercise the initial workflow, but they are not sufficient to claim broad industrial correctness.

We should add variations as the engineering model becomes more complete.

## **14.4 Introduce mutation tests**

We should deliberately modify the reference PLC program.

For example:

- Remove a machine-ready condition.
    
- Reverse a comparison.
    
- Modify a timeout.
    
- Invert a permission output.
    
- Remove a fault transition.
    
- Accept a duplicate request.
    
- Change a retained function-block state.
    

Then evaluate whether the original regression suite detects the injected defect.

This lets us test Workcell CI itself, rather than merely demonstrate that it can execute YAML test scripts.

# **15. Verification methodology: how we know Workcell CI works**

This is where I would apply the highest engineering standard.

A test-selection system can accidentally appear effective simply because the generated tests are weak or the injected mutations do not represent meaningful failures.

We need independent evaluation.

## **15.1 Comparison groups**

Every benchmark should compare at least four execution strategies.

|Strategy|Description|
|---|---|
|A. Full suite|Execute all existing tests|
|B. Random selection|Select a comparable number of tests randomly|
|C. Dependency-based selection|Select tests through the computed dependency graph|
|D. Proposed Workcell CI selection|Include dependency analysis, external interfaces, configuration and conservative fallback|

Where useful, we can also compare an optimized search-based test selector, using the 2023 PLC study as a methodological reference.

ebiltegia.mondragon.edu

## **15.2 Experimental metrics**

I would define these formally before writing the selection algorithm.

**Test execution reduction**

\[ R_T = 1-\frac{T_{\text{selected}}}{T_{\text{full}}} \]

Where both times are measured on the same execution backend and under equivalent execution conditions.

**Mutation detection retention**

\[ D_M = \frac{M_{\text{detected by selected suite}}} {M_{\text{detected by full suite}}} \]

This compares the defects detected by the selected suite with those detected by the full suite.

It does not prove that either suite detects all possible defects.

**Selection precision**

\[ P_S = \frac{TP}{TP+FP} \]

**Selection recall**

\[ R_S = \frac{TP}{TP+FN} \]

Here the labels must refer to an independently established set of tests considered relevant to each known change, not labels generated by our own selection engine.

I would also measure:

- Change-impact analysis time.
    
- Dependency-resolution coverage.
    
- Unsupported-feature detection.
    
- False test omissions.
    
- Test runtime overhead.
    
- Repeatability across multiple executions.
    
- Mutation detection across different change classes.
    

## **15.3 Benchmark dataset**

The 2026 benchmark by Dantas, Cordeiro and Junior is especially useful for testing PLC verification-tool compatibility.

It offers 50 programs, 83 variants and known verification properties, with both ST and LD representations and recorded ground truth. It also highlights the need for explicit tool-specific semantic support.

arxiv.org

We should consider using it as a parser, import and verification conformance input.

But it is not a ready-made benchmark for our regression-selection algorithm.

For that, we should create our own controlled revision pairs:

```
baseline/
  plc-project/
  contracts/
  tests/
  environment-profile/

revision-001/
  changed-project/
  expected-impact.json
  mutations.json

revision-002/
  changed-project/
  expected-impact.json
  mutations.json
```

Each project pair should have:

1. A known original program.
    
2. A controlled modification.
    
3. An independently reviewed expected behavior change.
    
4. A test suite.
    
5. Known mutations.
    
6. An execution environment and runtime profile.
    
7. Ground-truth records and the method used to establish them.
    

The 2026 benchmark's ground-truth methodology is an important precedent: it establishes expected results through construction, fault injection or audited cross-tool consensus rather than unverified assumptions.

arxiv.org

## **15.4 What would count as a successful first research result?**

I would not set an arbitrary claim such as "70% faster testing."

The first research result should answer three questions:

1. Does our dependency analysis correctly identify affected tests for the supported change classes?
    
2. Does test selection retain mutation-detection capability relative to the full suite for those experiments?
    
3. Does the reduced test cost outweigh the analysis and orchestration overhead?
    

For the supported benchmark corpus, I would aim for:

- No missed impacted tests in the defined ground-truth revision set.
    
- No false `PASS` when execution or analysis is incomplete.
    
- Reproducible test selection.
    
- Explicitly documented unsupported language and runtime constructs.
    
- Demonstrated execution-time savings on at least some nontrivial test suites.
    

The first requirement is a benchmark acceptance target, not a proof that the algorithm is safe for all industrial programs.

# **16. The most important implementation milestones**

I would organize the initial development into six gates.

## **Workcell CI engineering program**

A proposed 12-week first implementation. Customer access and toolchain availability affect the schedule.

1. **Gate 0 — Requirements and toolchain qualification**
    
    Weeks 1–2.
    
    Establish the actual integrator workflow, select a real controller environment, obtain an authorized project sample and freeze the initial PLC language/runtime subset.
    
    Deliverable: a supported-toolchain decision record and a minimal executable test environment.
    
2. **Gate 1 — Project ingestion**
    
    Weeks 3–4.
    
    Import project revisions, fingerprint artifacts, extract supported symbols and program objects, and produce a normalized representation with source provenance.
    
    Deliverable: comparable project snapshots.
    
3. **Gate 2 — Dependency and change analysis**
    
    Weeks 5–6.
    
    Implement structured diffs, variable dependencies, call relationships, POU relationships and a conservative impact graph.
    
    Deliverable: an explainable change-impact report.
    
4. **Gate 3 — Test contracts and execution**
    
    Weeks 7–8.
    
    Define versioned contracts, machine-readable tests, one runtime adapter and the CNC machine-tending reference scenario.
    
    Deliverable: executable regression tests against a real supported program runtime.
    
5. **Gate 4 — Conservative selection and evidence**
    
    Weeks 9–10.
    
    Implement impact-based selection, full-suite fallback, trace capture, test-result semantics and evidence bundles.
    
    Deliverable: an end-to-end change-to-evidence workflow.
    
6. **Gate 5 — Independent evaluation**
    
    Weeks 11–12.
    
    Run baseline comparisons, controlled mutations, reproducibility tests, static analysis, dependency and licensing audits, and external engineering review.
    
    Deliverable: an honest, reproducible 0.1 release candidate.
    

If we cannot obtain an actual PLC execution environment by Gate 0, we can still develop the project importer, graph, specification and orchestration interfaces. But we must label that as a design or simulation prototype, not a validated PLC regression-testing product.

# **17. What we should not decide yet**

A principal engineer should distinguish architecture decisions from assumptions requiring evidence.

These decisions remain open:

|Decision|Why it remains open|Evidence needed|
|---|---|---|
|First PLC vendor|We do not know the target integrator's environment|Customer interviews and project access|
|First language|ST, LD and FBD have different parsing and execution requirements|Actual project sample|
|First execution backend|Runtime APIs, licensing and capabilities differ|Backend experiment|
|Siemens integration|TIA Openness is available, but version and licensing matter|Authorized TIA environment|
|Test coverage source|Coverage availability and granularity vary by runtime|Toolchain capability test|
|Robot integration|Discrete-event interface coverage may be sufficient initially|Interface specifications|
|Test-selection default|Full suite may be cheaper on small projects|Actual baseline measurements|
|Commercial packaging|Local CLI may be enough initially|User workflow research|

### **My recommendation for the first toolchain decision**

I would run three small engineering spikes before freezing an execution backend:

**Spike A: Siemens**

Validate TIA Openness project import, PLC block identification, supported test-case handling and PLCSIM Advanced integration.

**Spike B: CODESYS**

Validate Test Manager automation, project handling, script execution and trace/report extraction.

**Spike C: Open reference environment**

Evaluate Beremiz or another appropriately licensed open PLC runtime for repeatable reference tests.

We should not call any of these interchangeable.

The winner should be the environment that has the best combination of:

- Access to the target project's real source.
    
- Actual controller semantics.
    
- Automated test execution.
    
- Input/output control.
    
- Deterministic initialization.
    
- Trace collection.
    
- Licensing and redistribution feasibility.
    
- Accessibility for contributors.
    

A free runtime is useful for development but is not automatically the correct commercial integration target.

# **18. Architecture decisions I would freeze**

These are the engineering decisions I would put into initial ADRs.

|ADR|Decision|Rationale|
|---|---|---|
|ADR-001|Modular monolith|Avoid unnecessary distributed-system complexity|
|ADR-002|Runtime adapters execute actual PLC programs|Avoid a competing PLC interpreter|
|ADR-003|Normalized project model preserves provenance|Prevent unsupported semantic normalization|
|ADR-004|Conservative dependency-based selection|Unknown dependencies expand the test scope|
|ADR-005|Full-suite execution is the initial baseline|Establish selection reliability before optimization|
|ADR-006|Robot-cell protocols are modeled explicitly|Do not infer handshake semantics|
|ADR-007|Cycle and time clocks remain distinct|Prevent incorrect timing interpretation|
|ADR-008|Tests and evidence are immutable and versioned|Support reproducibility|
|ADR-009|CLI and local storage first|Simplify deployment and improve OT compatibility|
|ADR-010|AI is optional and outside the trusted execution path|Preserve deterministic testing|
|ADR-011|No production control path|Limit operational risk|
|ADR-012|No safety-certification claims|Preserve the engineering and regulatory boundary|

These should be recorded as proposed decisions in `docs/design-decisions/`, with implementation changes required to update the corresponding ADR.

# **19. The research library I would use**

I would organize the reading material by the technical questions it answers.

## **Classical foundations**

|Work|Why we need it|
|---|---|
|Weiser (1984), _Program Slicing_|Data and control dependency analysis|
|Rothermel & Harrold (1997), _A Safe, Efficient Regression Test Selection Technique_|Regression selection assumptions and correctness|
|Ramadge & Wonham (1987), _Supervisory Control of a Class of Discrete Event Processes_|State and event-based industrial process models|
|Murata (1989), _Petri Nets: Properties, Analysis and Applications_|Concurrency, deadlock and resource interactions|
|Alur & Dill (1994), _A Theory of Timed Automata_|Timing constraints and bounded temporal behavior|
|Lamport (1994), _The Temporal Logic of Actions_|Formal reasoning about concurrent systems|

## **PLC and industrial testing research**

|Work|Why we need it|
|---|---|
|Ugarte Querejeta et al. (2023), _Search-based Test Case Selection for PLC Systems using Functional Block Diagram Programs_|Direct precedent for PLC regression selection|
|STAutoTester (2021)|Test generation for Structured Text using symbolic execution|
|Ovatman et al. (2016), _An Overview of Model Checking Practices on Verification of PLC Software_|Existing model-checking approaches and techniques|
|PyLC / PyLC+ (2023 / 2025)|PLC translation and testing workflows; useful but not a replacement for native runtime execution|
|Dantas, Cordeiro & Junior (2026), _A Benchmark Suite and Ground-Truth Methodology for Formal Verification of IEC 61131-3 Ladder Diagram Programs_|Modern benchmark design, supported semantics and tool interoperability|

## **Standards and engineering references**

|Reference|Design relevance|
|---|---|
|IEC 61131-3:2025|PLC language syntax and semantics|
|IEC 61131-10:2019|PLCopen XML exchange|
|OPC UA Robotics 1.02|Robot information modeling and integration|
|ISO 10218-2:2025|Industrial robot application/cell safety boundary|
|IEC 62443-4-1:2018|Secure development lifecycle for industrial products|
|NIST SP 800-82 Rev. 3|OT cybersecurity and deployment considerations|
|NIST SP 800-82 Rev. 4 initial draft|Current proposed OT-security updates, not yet final|

The IEC standards are normative documents, not simply papers. We should obtain lawful access to the full standards before claiming conformance or implementing a feature that depends on precise normative wording.

The 2025 edition of IEC 61131-3 is currently the fourth edition, published May 22, 2025. IEC 61131-10 specifies the project XML exchange format.

IEC+1

For the robot-cell safety boundary, ISO 10218-2:2025 is the current second edition.

iso.org

For product cybersecurity, IEC 62443-4-1 provides the secure development lifecycle requirements relevant to industrial automation products.

IEC

# **20. My final principal-engineer assessment**

I want to be completely clear about what we have established.

## **What is established**

Supported by existing engineering research

- PLC regression testing is a real technical problem.
    
- Regression-test selection has published PLC-specific approaches.
    
- Industrial vendors provide PLC testing, virtual execution and CI capabilities.
    
- PLC execution semantics require explicit runtime awareness.
    
- Robot–PLC coordination can be represented through testable interface contracts.
    
- Reproducible traces and conservative impact analysis are technically feasible design goals.
    

## **What is not yet established**

Requires validation

- That integrators need another testing product.
    
- That cross-vendor orchestration is an important unmet need.
    
- That Workcell CI can provide enough additional value over Siemens, CODESYS or TwinCAT tooling.
    
- That a change-aware selection approach can retain fault detection across real mixed-language projects.
    
- That customers will pay for an independent evidence layer.
    

The product's potential differentiation is not a new test algorithm by itself.

It is the combination of:

1. Source- and configuration-aware change analysis.
    
2. Explicit robot–PLC behavioral contracts.
    
3. Conservative mapping from changes to regression tests.
    
4. Execution through existing qualified environments.
    
5. Reproducible, traceable evidence across supported project and backend versions.
    

That combination is an engineering hypothesis worth investigating. We should not describe it as an established market gap or proven novelty.

## **My final recommendation**

I would retain **Workcell CI** and lock the architectural direction described above.

But I would make one important correction to our development strategy:

**Do not begin by building a vendor-neutral test runner. Begin by proving that one real engineering change in one real PLC project can be mapped to the right tests, executed in its actual supported runtime, and accompanied by reproducible evidence.**

That single end-to-end experiment is more valuable than implementing a large architecture that has never been exercised against an actual industrial project.

The first milestone should be:

First engineering milestone

**Change-to-evidence prototype**

Input:

- One PLC project revision.
    
- Its modified revision.
    
- A known test suite.
    
- A supported PLC execution environment.
    

Output:

- Structured source and configuration diff.
    
- Explainable dependency and impact graph.
    
- Conservative test-selection decision.
    
- Executed regression tests.
    
- Captured execution traces.
    
- A reproducible evidence package.
    

Acceptance:

- Correctly identifies the controlled changes in our benchmark.
    
- Does not omit a known impacted test in the supported test corpus.
    
- Falls back to full execution whenever analysis is incomplete.
    
- Detects deliberately injected faults covered by the full reference suite.
    
- Reproduces the same results under the same pinned environment.
    

**That is the point at which Workcell CI starts becoming a real engineering product.**

Not when it has a dashboard, a large repository, multiple adapters or an AI feature.

When it can demonstrate, on an actual PLC program, that it understands a change, selects the relevant tests, executes the real control software, and produces evidence that another engineer can independently inspect.

That is the standard I would use for Neryva.

## **Research sources and starting documents**

The most important source material for implementation is available here:

1. [PLC regression-test selection — IEEE ISSRE 2023](https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6290/Search-based%20Test%20Case%20Selection%20for%20PLC%20Systems%20using%20Functional%20Block%20Diagram%20Programs.pdf?isAllowed=n&sequence=1&utm_source=chatgpt.com).
    
2. [PLC formal-verification benchmark and ground-truth methodology — 2026](https://arxiv.org/abs/2609.18994?utm_source=chatgpt.com).
    
3. [Rothermel and Harrold — Safe Regression Test Selection](https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf?utm_source=chatgpt.com).
    
4. [PLCopen XML / IEC 61131-10](https://www.plcopen.org/standards/logic/iec-61131-10/?utm_source=chatgpt.com).
    
5. [Siemens TIA Portal system testing](https://docs.tia.siemens.cloud/r/en-us/v20/tia-portal-test-suite/system-test/introduction-to-system-test?utm_source=chatgpt.com).
    
6. [CODESYS Test Manager](https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_f_test_manager.html?utm_source=chatgpt.com).
    
7. [PLCverif documentation](https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/?utm_source=chatgpt.com).
    
8. [iec-checker static analysis](https://iec-checker.github.io/docs/intro/?utm_source=chatgpt.com).
    
9. [NIST Guide to Operational Technology Security](https://www.nist.gov/publications/guide-operational-technology-ot-security?utm_source=chatgpt.com).
    
10. [ISO 10218-2:2025 — Industrial robot applications and robot cells](https://www.iso.org/standard/73934.html?utm_source=chatgpt.com).
    

**The biggest unresolved engineering decision is the first real PLC/toolchain target.** I would not freeze Siemens, CODESYS, TwinCAT or Beremiz as the primary backend until we have a representative project and have measured their actual import, execution, trace and licensing capabilities. That is the first gate in the implementation program, not an excuse to postpone the architecture.