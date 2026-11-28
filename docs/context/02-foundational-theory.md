# 02 — Foundational theory

## Purpose

Record the six theoretical foundations the architecture is derived from, with
full verified citations, what each foundation actually contributes, and where
the design's use of a theory goes beyond (or paraphrases) the cited paper.
Theory is the justification for the conservative-selection invariant; it is not
a substitute for the benchmark evidence in file 13.

## Traces to

- system_design §5 (§§5.1–5.6), §5.1 dependency example, §7.2–7.3 (graph closure),
  §8 (selection), §15.2 (metrics).
- main.md §8 (research questions, metrics).

## The six foundations (system_design §5)

| # | Foundation | Verified citation | Design use |
| --- | --- | --- | --- |
| 5.1 | Program slicing; safe regression-test selection | Weiser 1984; Rothermel & Harrold 1997 | Dependency graph; conservative selection |
| 5.2 | Discrete-event systems / supervisory control | Ramadge & Wonham 1987 | State/event models of cells |
| 5.3 | Petri nets | Murata 1989 | Concurrency, deadlock, resources — later modelling component, not v0.1 engine |
| 5.4 | Timed automata | Alur & Dill 1994 | Timing constraints; two clock domains |
| 5.5 | Temporal logic of actions | Lamport 1994 | Trace properties; property monitor (limited) |
| 5.6 | Mutation testing | ISSRE 2023 study as experimental foundation (file 05) | Product-quality measurement, not just research appendix |

## 5.1 Regression testing and program slicing

**Weiser, M. (1984), "Program Slicing", *IEEE Transactions on Software
Engineering*, SE-10(4):352–357. DOI: 10.1109/TSE.1984.5010248.** — VERIFIED.
Program slicing investigates which statements influence a particular value or
computation. Design use: if a change modifies the logic producing
`RobotLoadPermit`, the CNC loading test may be relevant even if it does not
directly execute the modified source block. A source-file-only diff is therefore
insufficient; dependencies must be followed across program units, function/
function-block calls, variables read/written, global data, function-block
instances and retained state, PLC tasks, physical/logical I/O, external device
interfaces, and test scenarios/expected behaviour (system_design §5.1).

**Rothermel, G. and Harrold, M. J. (1997), "A Safe, Efficient Regression Test
Selection Technique", *ACM Transactions on Software Engineering and Methodology*,
6(2):173–210. DOI: 10.1145/248233.248262.** — VERIFIED. Formalises regression-test
selection using program control-flow graphs and test execution histories.
**Qualification (VERIFIED, from the paper via system_design §5.1):** the proven
safety result applies to *controlled* regression testing under stated assumptions;
the paper explicitly distinguishes safety from precision. **Do NOT quote
"uncontrolled circumstances" as paper text** — system_design §5.1's wording is
the design's accurate *paraphrase*, not a quotation from the paper. That
distinction determines the selection algorithm.

**First principle (system_design §5.1): test selection must be conservative,
and uncertainty must expand the selected test suite rather than reduce it.**
See file 07 for the algorithm and fallback conditions that implement this.

## 5.2 Discrete-event systems

**Ramadge, P. J. & Wonham, W. M. (1987), "Supervisory Control of a Class of
Discrete Event Processes", *SIAM Journal on Control and Optimization*,
25(1):206–230. DOI: 10.1137/0325013.** — VERIFIED. Industrial robot cells are
naturally described using events and discrete states: a robot may be waiting for
permission, performing an operation, reporting completion, recovering from a fault,
or waiting for an acknowledgement. A PLC and its surrounding equipment form a
collection of interacting discrete-event processes. The theory gives a formal
language for allowed and forbidden transitions, and the theoretical basis for
testing machine-state transitions and robot–PLC communication protocols
(system_design §5.2).

**ILLUSTRATIVE — the §5.2 CNC state example is NOT a universal protocol:**
`IDLE → REQUESTED → LOADING → LOADED → PROCESSING → UNLOADING → IDLE`
(7 entries, 6 distinct states — IDLE twice, start and end). The design states: "The actual state machine must come from the
integrator's process specification. This diagram is an example, not a universal
CNC protocol." It is inconsistent with the §9.1 (5 states) and §14.2 (10 rows)
models — see file 12, which records all three and marks NO CANONICAL STATE
MACHINE. Do not build from §5.2 alone.

## 5.3 Petri nets and concurrency

**Murata, T. (1989), "Petri Nets: Properties, Analysis and Applications",
*Proceedings of the IEEE*, 77(4):541–580. DOI: 10.1109/5.24143.** — VERIFIED.
A finite-state machine is useful for one sequence; it becomes less expressive
when several resources operate concurrently (robot, CNC machine, gripper, shared
loading area, plus a safety-related machine state that is outside Workcell CI's
verification authority). Petri nets represent states as places, events as
transitions, and resource availability as tokens; useful for resource conflicts,
deadlocks, and concurrency (system_design §5.3).

**Scope (system_design §5.3):** "I would use them in a later modeling or analysis
component, not introduce a complex Petri-net execution engine in the first release.
The practical first release can use explicit state-machine contracts." Do not
build a Petri-net engine in v0.1.

## 5.4 Timed automata

**Alur, R. & Dill, D. L. (1994), "A Theory of Timed Automata", *Theoretical
Computer Science*, 126(2):183–235. DOI: 10.1016/0304-3975(94)90010-8.** —
VERIFIED. Timed automata add clocks to finite-state models so transition
conditions can express timing constraints — directly relevant to robot/PLC
handshake testing (a request must receive an acknowledgement within a configured
deadline; a gripper confirmation must occur before the next stage; a machine must
not accept a second start while its cycle is active; a stale acknowledgement must
not be interpreted as a new acknowledgement) (system_design §5.4).

**Two forms of time must not be conflated (system_design §5.4):**
1. PLC execution time — tasks, scan cycles, controller timer semantics.
2. Observed elapsed time — timestamps collected by the runtime and test adapter.
"One cannot automatically be substituted for the other." See file 08 for the
clock domains (`plc_cycles`, `monotonic_time`, later `simulation_time`) and the
rule against silent cycle-to-millisecond conversion.

## 5.5 Temporal logic and invariant checking

**Lamport, L. (1994), "The Temporal Logic of Actions", *ACM Transactions on
Programming Languages and Systems*, 16(3):872–923. DOI: 10.1145/177492.177726.**
— VERIFIED. Some requirements are better expressed as properties of an entire
execution trace than as a single input/output assertion, e.g. a load permission
must never be granted while the machine is not ready; every accepted load request
must eventually be completed or explicitly rejected; a fault must prevent the
normal process from progressing until specified recovery conditions are met; a
completion signal must not be interpreted as valid after the associated process
has been cancelled. A temporal property monitor can evaluate these against
recorded execution events (system_design §5.5).

**Scope:** build a *limited* property-monitoring engine for the initial release,
not a general-purpose theorem prover (system_design §5.5).

**ATTRIBUTION FLAG — the six temporal operators are the design's own invention,
NOT Lamport's.** The table in §5.5 (`always`, `eventually_within`, `never_until`,
`sequence`, `stable_for`, `rising_edge`) is proposed by the design ("For example,
use a small supported set of operators"); do not attribute the operator set to
Lamport 1994. Each property must specify its clock semantics; if an execution
backend cannot provide the required timing evidence, the result must be
`UNSUPPORTED` or `INCONCLUSIVE`, not a pass. Full operator table is in file 08.

## 5.6 Mutation testing

Mutation testing provides an independent way to assess whether a regression suite
detects the kinds of defects that matter: introduce controlled errors (reverse a
comparison operator; change a timeout constant; remove a condition from an
interlock; invert a Boolean assignment; change an edge-triggered condition to a
level-triggered condition; remove a state transition), then check whether the
test suite detects the change (system_design §5.6). The 2023 PLC
regression-selection study used mutation testing to compare selected suites
against the original tests; it is an appropriate experimental foundation, but
mutation operators must reflect the supported PLC language and runtime semantics.

**Design position (system_design §5.6): "I would make mutation detection a
central product-quality measurement, not just a research appendix."** See file 13
for the formal metric D_M and its denominator caveat (undefined if the full suite
detects zero mutants).

## Open questions

- **OQ-06 — "Qualified" is never operationalised.** The design repeatedly
  requires an "explicitly qualified virtual runtime", analysis "qualified for
  that change class", and "separately qualified integration" — but §1 promises
  a support matrix it never delivers, and no qualification procedure or checklist
  is given anywhere. Record as OPEN; do not invent criteria (see file 14).
- **OQ-07 — Confidence semantics.** §7.2's edge `confidence: exact` (see file 07)
  is "useful" but "must not be treated as a mathematical guarantee". No scale or
  semantics for non-exact confidence values is defined. OPEN. Same question as
  file 07, OQ-19 (register cross-ref in file 14).

## What must NOT be claimed

- That Rothermel & Harrold's safety result applies outside controlled regression
  testing, or that safety and precision are the same thing.
- That the §5.5 six-operator set comes from Lamport.
- That the §5.2 six-state CNC sequence is a universal CNC protocol.
- That a Petri-net engine, a general theorem prover, or a full timed-automata
  verifier is in v0.1 scope.
- That mutation detection by a selected suite proves the suite detects all
  possible defects (system_design §15.2, on D_M).
