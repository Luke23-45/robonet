# CHECKLIST — Phase 2: Project Ingestion / PLC Frontends (Gate 1)

Exit gate: *two revisions of the golden fixture import to comparable snapshots
whose diff is exactly the §8.1 ten inputs; every out-of-subset construct is
reported; no parser version is pinned without a primary source; the Dantas pin
is correct; and Phase 3 is authorised to start on that basis — or the gate
fails with recorded blockers.*

Each item needs **evidence** (a named artefact + location), not assertion.
Tick an item only when the evidence exists and is linked. All items are
unchecked: this is a planning ledger; nothing has been executed.

## Language and import definition

- [ ] First-language decision input recorded: ST as spike priority, NOT frozen; freeze condition stated — Evidence: `01_first_language.md` (P2.01)
- [ ] PLCopen XML import defined: identification rules, accepted TC6 versions, vendor note with the CODESYS subset quote — Evidence: `02_plcopen_xml_import.md` (P2.02)

## Parser evaluations

- [ ] PLCopen XML parser evaluation: all four options scored against the same criteria; every version from a primary source; decision (or dated recommendation) recorded; in-process vs adapter-process choice recorded — Evidence: `03_parser_evaluation_plcopen.md` (P2.03)
- [ ] ST parser evaluation: all four options scored; graphical limit recorded; MatIEC 2001-edition basis recorded; no-translation-as-execution rule stated; decision recorded — Evidence: `04_parser_evaluation_st.md` (P2.04)
- [ ] iec-checker evaluation: 26-check/JSON/MatIEC-dialect facts from the README; version UNVERIFIED (no pin); subprocess + isolation treatment recorded; not presented as an oracle — Evidence: `05_iec_checker_evaluation.md` (P2.05)
- [ ] Formal-tools evaluation: PLCverif version UNVERIFIED (no pin); ESBMC-PLC marked prototype, explicit LD subset; ESBMC-PLC+ marked paper-to-read; none presented as execution backend or oracle — Evidence: `06_formal_tools_evaluation.md` (P2.06)
- [ ] Dantas pin: v1.3.0+ by record/DOI, never v1.2.0; arXiv pin recorded; conformance use defined; corpus size is the pinned release's — Evidence: `07_dantas_pinning.md` (P2.07)

## Importer implementation

- [ ] Fingerprinting: separate project + configuration hashes; single hashing function; four tests pass; hash-limit rule recorded — Evidence: fingerprint implementation + tests (P2.08)
- [ ] Snapshots: fingerprint-addressed, write-once, `import.json` complete, metadata linkage by fingerprint — Evidence: snapshot implementation + tests (P2.09)
- [ ] Normalised model: all twelve §7.1 entities in the output type; owned vs reference-only recorded; provenance on every owned element — Evidence: importer output model + fixture tests (P2.10)
- [ ] Identity: stable identifiers used where provided; renamed/moved objects `Unresolved` with reasons (tested); no name-based fallback (grep) — Evidence: identity implementation + tests (P2.11)
- [ ] Provenance: every element carries origin/confidence/analysis_version (tested); confidence values defined; no default origin; OQ-07/OQ-19 cited — Evidence: provenance implementation + note (P2.12)
- [ ] Task config: types/priorities/cycle times/watchdog/assignments imported; OQ-09 marked UNVERIFIED and not used as import rules; spike recorded — Evidence: task-config import + note (P2.13)
- [ ] I/O mappings: address/symbol/direction/type/device imported; unresolvable mappings reported as unresolved; no mapping invented — Evidence: I/O-mapping import + tests (P2.14)
- [ ] Library/runtime versions: imported with provenance; a version bump is a visible change input (tested) — Evidence: version import + tests (P2.15)
- [ ] Graph nodes: all nine node types (Project, POU, Function block instance, Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test); identity on every node; out-of-subset elements have no nodes and are reported — Evidence: node construction + tests (P2.16)
- [ ] Graph edges: all eight relations (Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts) with documented semantics; unknown-dependency rule followed — Evidence: edge construction + semantics doc + tests (P2.17)
- [ ] Edge provenance/confidence: every edge carries provenance + confidence (tested); inferred edges labelled — Evidence: edge provenance implementation + tests (P2.18)
- [ ] Unsupported constructs: every unsupported construct reported with kind/location/reason/consequence (tested); graphical-body case covered — Evidence: reporting implementation + tests (P2.19)
- [ ] Vendor subsets: per-vendor coverage tables; CODESYS subset quote recorded; no Siemens coverage claimed without a spike verdict; vendor in ControllerProfile (tested) — Evidence: `20_vendor_subsets.md` + tests (P2.20)

## Diff, snapshots, CLI, persistence, hardening

- [ ] Project diff: all ten §8.1 inputs produced; non-source changes included (tested); unresolved identities + unsupported constructs in the diff; rename → `Unresolved` (tested) — Evidence: diff implementation + tests (P2.21)
- [ ] Comparable snapshots: comparability criteria defined; A/B demonstration shows exactly the deliberate change; determinism tested; deliverable pack assembled — Evidence: Gate 1 deliverable pack (P2.22)
- [ ] Import CLI: both commands work; report lists unsupported constructs + unresolved identities; exit codes follow the rule; `--json` carries result + scope — Evidence: CLI + tests (P2.23)
- [ ] SQLite persistence: all metadata stored and queryable; entity/edge indexes exist; no bodies in SQLite (tested); linkage by fingerprint — Evidence: persistence implementation + tests (P2.24)
- [ ] TC6 schema validation: schema provenance recorded; validation precedes parsing; invalid input rejected with ERROR + named failure (tested); semantic limit recorded — Evidence: validation implementation + tests (P2.25)
- [ ] Error handling: every error mode maps to a §8.5 result with scope (tested); no empty success; partial-import rule recorded — Evidence: error mapping + tests (P2.26)
- [ ] XML hardening + isolation: XXE disabled/verified (payload test); size/depth/entity limits set and tested; subprocess parsers under the P1.22 rule; no project-code execution; no path traversal — Evidence: hardening implementation + security tests (P2.27)

## Fixtures, gate, audit, handover

- [ ] Golden fixtures: all three kinds with provenance; versioned, hashed, immutable (tested); expected import reports checked by tests; Dantas subset cites the pinned record/DOI — Evidence: `tests/fixtures/` + README (P2.28)
- [ ] Gate 1 criteria: all seven criteria in testable form; evidence list names the artefacts; fail conditions stated; Phase 3 entry condition stated — Evidence: `29_gate1_criteria.md` (P2.29)
- [ ] Foundations audit: every trace in P2.01–P2.29 checked; §8.1 ten inputs match §8.1; §7.2 node/relation lists match §7.2; discrepancies recorded as findings — Evidence: `30_foundations_audit.md` (P2.30)
- [ ] Cut-off check: every dated/versioned claim re-verified or marked changed; changes recorded with consequences; NIST Rev. 4 re-checked if cited; check dated — Evidence: `RESEARCH.md` §10/§11 entry (P2.31)
- [ ] Exit-gate review held; evidence pack assembled and linked; reviewers named; every P2.29 criterion has a verdict with evidence; build/test outputs recorded as they are (or "not verified"); outcome recorded — Evidence: `32_exit_gate_review.md` (P2.32)
- [ ] Handover pack lists every Phase 3-consumed deliverable + inherited open items + Phase 3 entry condition; receipt confirmed by the Phase 3 lead — Evidence: `33_handover_pack.md` (P2.33)

## Gate outcome

- Outcome: ☐ Pass ☐ Pass with conditions ☐ Fail → **NOT HELD — requires the human reviewer groups; see `32_exit_gate_review.md` (P2.32)**
- Conditions / blocking items: ______________________
- Reviewers (names + groups): ________ (to be recorded at the gate meeting)
- Date: ________ (date of the gate meeting)
