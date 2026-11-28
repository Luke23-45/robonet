# 14 — Decisions and open questions

## Purpose

The single register of everything undecided: the proposed ADRs, the §17 open
decisions with their Gate 0 spikes, the main.md §12 go/no-go gate (which the
design drops), the licence question, and every open question raised across files
01–13. Nothing in this file is decided; "proposed" means it still needs a recorded
decision by the owner.

## Traces to

- system_design §16 (Gates 0–5), §17 (open decisions, spikes A/B/C), §18
  (ADR-001–012), §20 (first milestone, biggest unresolved decision).
- main.md §11 (three decisions), §12 (go/no-go + stop condition).
- Open questions OQ-01–OQ-35 from files 01–13 and 15, consolidated below.

## ADR-001–012 (system_design §18 — PROPOSED, not accepted)

"These are the engineering decisions I would put into initial ADRs… These should
be recorded as proposed decisions in `docs/design-decisions/`, with implementation
changes required to update the corresponding ADR." No ADR files exist in the
foundations; the table below is a faithful transcription of §18, not a set of
accepted ADRs. Status vocabulary to use when they are filed (per the
principal-engineer patterns in file 15): Proposed / Accepted / Superseded
(Azure Well-Architected pattern); do not record a proposed ADR as accepted.

| ADR | Decision | Rationale (system_design §18) |
| --- | --- | --- |
| ADR-001 | Modular monolith | Avoid unnecessary distributed-system complexity |
| ADR-002 | Runtime adapters execute actual PLC programs | Avoid a competing PLC interpreter |
| ADR-003 | Normalised project model preserves provenance | Prevent unsupported semantic normalisation |
| ADR-004 | Conservative dependency-based selection | Unknown dependencies expand the test scope |
| ADR-005 | Full-suite execution is the initial baseline | Establish selection reliability before optimisation |
| ADR-006 | Robot-cell protocols are modelled explicitly | Do not infer handshake semantics |
| ADR-007 | Cycle and time clocks remain distinct | Prevent incorrect timing interpretation |
| ADR-008 | Tests and evidence are immutable and versioned | Support reproducibility |
| ADR-009 | CLI and local storage first | Simplify deployment and improve OT compatibility |
| ADR-010 | AI is optional and outside the trusted execution path | Preserve deterministic testing |
| ADR-011 | No production control path | Limit operational risk |
| ADR-012 | No safety-certification claims | Preserve the engineering and regulatory boundary |

**Pattern note (file 15):** per the Rust RFC pattern, accepted ≠ scheduled/owned;
per the Kubernetes KEP pattern, record status (provisional / implementable /
implemented / deferred / rejected / withdrawn) and graduation criteria per stage.
Do not treat ADR-001–012 as scheduled work.

## §17 open decisions (system_design §17)

| Decision | Why it remains open | Evidence needed |
| --- | --- | --- |
| First PLC vendor | Do not know the target integrator's environment | Customer interviews and project access |
| First language | ST, LD, FBD have different parsing/execution requirements | Actual project sample |
| First execution backend | Runtime APIs, licensing, capabilities differ | Backend experiment |
| Siemens integration | TIA Openness available, but version/licensing matter | Authorised TIA environment |
| Test coverage source | Coverage availability/granularity vary by runtime | Toolchain capability test |
| Robot integration | Discrete-event interface coverage may be sufficient initially | Interface specifications |
| Test-selection default | Full suite may be cheaper on small projects | Actual baseline measurements |
| Commercial packaging | Local CLI may be enough initially | User workflow research |

**Biggest unresolved decision (system_design §20):** "The biggest unresolved
engineering decision is the first real PLC/toolchain target. I would not freeze
Siemens, CODESYS, TwinCAT or Beremiz as the primary backend until we have a
representative project and have measured their actual import, execution, trace
and licensing capabilities. That is the first gate in the implementation program."

## Gate 0 spikes A/B/C (system_design §17 — run before freezing a backend)

- **Spike A: Siemens** — validate TIA Openness project import, PLC block
  identification, supported test-case handling, PLCSIM Advanced integration.
- **Spike B: CODESYS** — validate Test Manager automation, project handling,
  script execution, trace/report extraction.
- **Spike C: Open reference environment** — evaluate Beremiz or another
  appropriately licensed open PLC runtime for repeatable reference tests.

"**We should not call any of these interchangeable.** The winner should be the
environment that has the best combination of: access to the target project's real
source; actual controller semantics; automated test execution; I/O control;
deterministic initialisation; trace collection; licensing and redistribution
feasibility; accessibility for contributors. A free runtime is useful for
development but is not automatically the correct commercial integration target."

## Gates 0–5 (system_design §16 — proposed 12-week programme)

| Gate | Weeks | Deliverable |
| --- | --- | --- |
| 0 — Requirements and toolchain qualification | 1–2 | Supported-toolchain decision record; minimal executable test environment. Establish integrator workflow, select real controller environment, obtain authorised project sample, freeze initial PLC language/runtime subset. |
| 1 — Project ingestion | 3–4 | Comparable project snapshots |
| 2 — Dependency and change analysis | 5–6 | Explainable change-impact report |
| 3 — Test contracts and execution | 7–8 | Executable regression tests against a real supported program runtime |
| 4 — Conservative selection and evidence | 9–10 | End-to-end change-to-evidence workflow |
| 5 — Independent evaluation | 11–12 | Honest, reproducible 0.1 release candidate (baseline comparisons, controlled mutations, reproducibility tests, static analysis, dependency and licensing audits, external engineering review) |

"If we cannot obtain an actual PLC execution environment by Gate 0, we can still
develop the project importer, graph, specification and orchestration interfaces.
But we must label that as a design or simulation prototype, not a validated PLC
regression-testing product." (§16) Schedule: main.md says 8–12 weeks; §16 says
12 weeks (Gates 0–5, 2 weeks each) — 12 is within 8–12; present both (file 01,
OQ-02).

## Go / no-go gate — main.md §12, LOST in system_design §16 (RECORDED IN FULL)

**system_design §16 Gate 0 does NOT carry these.** Record them here in full; do
not drop the stop condition.

Before committing the full development effort, main.md §12 requires five pieces
of evidence:

1. Interview five qualified automation engineers or system integrators.
2. Obtain one representative PLC project and its relevant test scenarios, with
   authorisation to use them.
3. Establish the existing test workflow and baseline execution time.
4. Demonstrate that change-aware selection reduces unnecessary execution without
   losing detections in the agreed mutation benchmark.
5. Secure one external engineering team willing to evaluate the result.

**Stop condition (main.md §12, verbatim substance): "If the prospective users
already have adequate change-aware test selection in their existing tools, we
stop rather than manufacture a market gap."** This condition must be carried into
Gate 0; its absence from §16 is a gap, not a decision to drop it.

## Licence — UNDECIDED (OQ-04)

main.md (§3/§10) asserts an open-source core plus paid engineering integrations,
enterprise deployment, custom adapters, and support. system_design never says
open-source, never names a licence, yet §16 Gate 5 requires licensing audits.
**Licence UNDECIDED.** No licence may be claimed, and no repository may be
published as open-source, until a licence decision is recorded. The Gate 5
licensing audit presupposes a licence to audit; that circularity is part of the
open question.

## Consolidated open questions (OQ-01–OQ-35)

**v4 note (iteration-03 L-02):** OQ-34 and OQ-35 were defined in file 15 only
and had no rows here, although this file claims to be the single register of
everything undecided. Both are now registered below (source file 15).

**v2 consolidation note (iteration-01 M-08):** OQ-29 (file 12, canonical state
machine) was the same question as OQ-21 (file 08); OQ-29 is deleted and OQ-21 is
the single canonical ID (source files 08, 12). OQ-30–OQ-34 renumbered down one
(OQ-29 door signal, OQ-30 representative project, OQ-31 corpus, OQ-32 D_M
zero-denominator, OQ-33 metric reconciliation); file 15's OQ-35/OQ-36 renumbered
to OQ-34/OQ-35. Near-duplicate pairs are cross-referenced, not merged:
OQ-06 ↔ OQ-27 ("qualified"), OQ-07 ↔ OQ-19 (confidence).

| ID | Question | Source file |
| --- | --- | --- |
| OQ-01 | Decision contradiction: main.md §11 recommends ST+Beremiz+CNC; §17 reopens all three | 01 |
| OQ-02 | Schedule: 8–12 weeks (main.md) vs 12 weeks ( §16) | 01 |
| OQ-03 | Roadmap gap: main.md 0.2–1.0 never mentioned in §16 | 01 |
| OQ-04 | Licence / open-source status UNDECIDED | 01, this file |
| OQ-05 | Trademark verification for the forbidden name (UNVERIFIED claim) | 01 |
| OQ-06 | "Qualified"/"supported" never operationalised; §1 support matrix never delivered (see also OQ-27) | 02 |
| OQ-07 | Confidence semantics for non-`exact` edges (see also OQ-19) | 02 |
| OQ-08 | IEC 61131-3 Ed. 4 language list needs lawful full-text access | 03 |
| OQ-09 | Siemens/CODESYS task sentences UNVERIFIED from primary source | 03 |
| OQ-10 | NIST SP 800-82 Rev. 4 status after 30 Nov 2026 | 03 |
| OQ-11 | SIMIT "regression workflows" — reworded; restore only on a primary source | 04 |
| OQ-12 | Visual Components tier boundaries post-v5.1 | 04 |
| OQ-13 | TcUnit / PLCverif / iec-checker latest versions UNVERIFIED | 04 |
| OQ-14 | Locate or drop the TUM 2014 and LLM 2024 studies | 05 |
| OQ-15 | Pin Dantas arXiv + Zenodo release before benchmark use | 05 |
| OQ-16 | Module→crate mapping (13 modules vs 11 crates) | 06 |
| OQ-17 | Adapter-protocol versioning policy (JSON-RPC over stdio proposed) | 06 |
| OQ-18 | Analysis versioning distinct from product version (§7.2 conflation) | 07 |
| OQ-19 | Confidence scale for dependency edges (see also OQ-07) | 07 |
| OQ-20 | Freeze a real contract schema; resolve §9.1/§9.3 signal inconsistency | 08 |
| OQ-21 | Canonical CNC state machine (former OQ-29, file 12, merged into this ID in v2) | 08, 12 |
| OQ-22 | Deadline selection needs a process specification + execution profile | 08 |
| OQ-23 | First backend (spikes A/B/C) | 09 |
| OQ-24 | Coverage source varies by runtime | 09 |
| OQ-25 | Hash algorithm for §11 hashes UNSPECIFIED | 10 |
| OQ-26 | Evidence-manifest JSON schema not defined | 10 |
| OQ-27 | HIL / "qualified" procedure or checklist (see also OQ-06) | 11 |
| OQ-28 | Threat model (`docs/threat-model/` proposed, no content) | 11 |
| OQ-29 | Door signal definition (admission vs precondition) | 12 |
| OQ-30 | Authorised representative PLC project for CNC tending | 12 |
| OQ-31 | Who creates the controlled revision-pair benchmark corpus | 13 |
| OQ-32 | D_M zero-denominator reporting rule | 13 |
| OQ-33 | Reconcile main.md 7 metrics with §15.2 4+7 | 13 |
| OQ-34 | Bibliography repair: resolve the 17 distinct orphan marker strings and the §19/§20 mismatch in a future foundations revision (owners only) | 15 |
| OQ-35 | Diagram recovery: the §6.1/§8.2 originals are unrecoverable from the CSS blobs; any future "original" diagram must be re-derived from prose and labelled as such, or redrawn as a new decision | 15 |

## What must NOT be claimed

- That ADR-001–012 are accepted, scheduled, or owned — they are proposed.
- That ST / Beremiz / CNC are frozen (main.md §11) — §17 reopens them.
- That any spike winner, backend, vendor, or language is decided.
- That the go/no-go gate or its stop condition was dropped — it was lost from
  §16 and is recorded here in full.
- That a licence exists, or that the core is open-source, until a licence decision
  is recorded.
- That the 12-week schedule is a commitment, or that 0.2–1.0 are designed.
