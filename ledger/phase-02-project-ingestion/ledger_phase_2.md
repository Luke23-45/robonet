# Ledger — Phase 2: Project Ingestion / PLC Frontends

| Field | Value |
|---|---|
| Phase | Phase 2 — Project ingestion / PLC frontends (Gate 1) |
| Foundations trace | system_design §6.2/§7 (normalised model + provenance), §13.1 (adapters), §16 Gate 1, PLCopen XML / IEC 61131-10; context 03 + 07 + 09 |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Authority | `docs/foundations/system_design.md` (§§1–20) is the canonical baseline and wins on any conflict. `docs/foundations/main.md` (§§2–12) is the product/research decision. `docs/context/` v5 is working context only (NO fresh independent review). This ledger adds no product promises |
| Safety boundary | Workcell CI is regression-testing infrastructure, not a functional-safety verification platform. No subtask may claim compliance with ISO 10218, IEC 61508, IEC 62061, or ISO 13849 from regression results (system_design §1, §12.3) |
| Name | The product name is Workcell CI. Do not publish under the name "CellGuard" (main.md §11; Phase 0 P0.04) |
| Spelling | "normalised" (UK spelling, as in the foundations); "authorisation" (noun) |

## How to use this ledger

- Every subtask has an ID (`P2.01`…), a trace to a REAL foundation section, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) — this is a planning ledger.
- Phase 2 implements Gate 1: import project revisions, fingerprint artifacts, extract supported symbols and program objects, and produce a normalised representation with source provenance. Its deliverable is comparable project snapshots (system_design §16 Gate 1).
- Phase 2 builds NO change/dependency algorithm (Phase 3), NO execution adapter (Phase 5), and NO PLC interpreter (ADR-002, never). It parses supported representations for analysis only; execution stays with existing runtimes.
- OQ-01 is still OPEN: the first language is not frozen (main.md §11 recommends ST; §17 reopens it). Phase 2 evaluates parsers and records a supported subset; it does not freeze the language by building only one parser and calling it decided.
- Cross-references: Phase 3 consumes P2 outputs listed in `CONTEXT.md`. Do not duplicate Phase 2 subtasks in later phases; later phases reference `P2.xx` IDs. Phase 0/1 outputs consumed here are listed in `CONTEXT.md`.

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person, until the project assigns names in P2.31.

---

## P2.01 — Record the first-language decision input (ST recommendation vs §17 reopen)

- **Objective:** State exactly what Phase 2 may assume about the first PLC language, so the parser work cannot silently freeze it.
- **Trace:** main.md §11; system_design §17; context 01 OQ-01; context 14 OQ-01; Phase 0 P0.16
- **Inputs / prerequisites:** Phase 0 `13_open_decisions.md` (P0.16); Phase 1 handover (P1.32).
- **Steps:**
  1. Record main.md §11's recommendation: IEC 61131-3 Structured Text, with explicitly limited Siemens SCL compatibility later.
  2. Record §17's position: the first language is open (ST, LD, FBD have different parsing and execution requirements); evidence needed is the actual project sample.
  3. Record the Phase 2 ruling: ST is the first parser-evaluation target (as a spike priority, not a freeze) because main.md §11 recommends it AND the available open parsers (RuSTy, MatIEC, iec-checker, blark) are ST-first; LD/FBD/SFC support is evaluated separately (P2.03–P2.04) and its absence is recorded as a gap, not hidden.
  4. Record that the language freezes only when Gate 0's project sample + the P2.03–P2.04 verdicts support it, in a decision venue (not in this phase).
- **Deliverable / output:** `01_first_language.md`: recommendation, reopen position, spike-priority ruling, freeze condition.
- **Acceptance criteria / exit check:**
  - [ ] Both positions (main.md §11, §17) are recorded.
  - [ ] ST is recorded as spike priority, not as frozen.
  - [ ] The freeze condition (project sample + evaluation verdicts + decision venue) is stated.
  - [ ] No Phase 2 file calls ST "the supported language" as a decided fact.
- **Owner role:** Principal engineering
- **Dependencies:** P0.16, P1.32
- **Verification method:** Comparison against main.md §11, system_design §17, Phase 0 P0.16.
- **Risks / failure modes:** ST treated as frozen because the first parser built happens to be ST. Mitigation: the freeze condition is a Phase 2 exit-gate item (P2.32).

## P2.02 — Define the PLCopen XML import: format identification + TC6 schema version

- **Objective:** Define what counts as a PLCopen XML import: how the format is identified and which schema version governs it.
- **Trace:** system_design §4 (PLCopen XML, IEC 61131-10); main.md §4; context 03 ("IEC 61131-10:2019 (PLCopen XML)")
- **Inputs / prerequisites:** P2.01; system_design §4; main.md §4; context 03.
- **Steps:**
  1. Record the format: PLCopen XML, standardised through IEC 61131-10 (Ed. 1, published 2019-04 — month precision only; do not cite 2019-04-24 as an IEC-verified date, P0.09), the XML exchange format for IEC 61131-3 projects (TC6 schema).
  2. Define format identification: an import candidate is identified by its XML namespace / schema reference and by a magic check (well-formed XML with a PLCopen project root) — record the exact identification rules in the importer spec.
  3. Record the supported schema version(s) the importer accepts (TC6 v2.01 is the version the Rust `plcopen` crate targets — record whether Phase 2 accepts it, and what happens with other versions: reject with UNSUPPORTED, never silently parse).
  4. Record the vendor-subset warning (P0.10): PLCopen XML defines a subset of CODESYS elements; 100% compatibility is not guaranteed (verified CODESYS quote). The importer must record which vendor produced the file (ControllerProfile) and treat vendor-specific elements per P2.19.
- **Deliverable / output:** `02_plcopen_xml_import.md`: format definition, identification rules, accepted schema versions, vendor note.
- **Acceptance criteria / exit check:**
  - [ ] The IEC 61131-10 edition/date is correct with the month-precision qualifier.
  - [ ] Identification rules are specified (namespace/schema + well-formedness).
  - [ ] Accepted schema versions are listed; other versions are rejected with UNSUPPORTED.
  - [ ] The CODESYS subset warning is recorded.
- **Owner role:** Platform engineering
- **Dependencies:** P2.01
- **Verification method:** Comparison against context 03 and main.md §4; test the identification rules against a sample file (P2.30).
- **Risks / failure modes:** A Siemens export with a different TC6 version silently parsed as if it were the supported one. Mitigation: version rejection is tested in P2.27.

## P2.03 — Evaluate PLCopen XML parsers: Rust `plcopen` vs Python `plcopen` vs Beremiz editor vs hand-rolled quick-xml

- **Objective:** Pick the PLCopen XML parsing approach on evidence, not familiarity, and record the verdict with its limits.
- **Trace:** system_design §6.2 (`plc-frontends`); system_design §13.1 (`adapters/plc/plcopen-xml/`); context 06; `RESEARCH.md` §5
- **Inputs / prerequisites:** P2.02; `RESEARCH.md` §5; Phase 1 adapter protocol (P1.12–P1.13) — the parser may live in-process or in an adapter process (record the choice).
- **Steps:**
  1. Evaluate four options against the same criteria (parsing completeness for the TC6 schema; ST-body extraction; graphical-body (FBD/LD/SFC) handling; error reporting; security hardening; maintenance status from the primary source; licence; Rust-vs-Python fit with the Phase 1 workspace): (a) Rust `plcopen` crate (radevgit/plc — TC6 v2.01, quick-xml + serde, `from_str_secure`, ST extraction, round-trip); (b) Python `plcopen` 1.0.1 (PyPI, xsdata-generated model, CODESYS-specific classes, last released Jan 2023); (c) Beremiz PLCopen editor (GPL, the reference implementation's own parser); (d) hand-rolled parsing on `quick-xml` + `serde` in Rust.
  2. For each option, re-verify its maintenance status and latest version from its primary source (repo/releases page) at evaluation time — the Rust `plcopen` crate's latest version was UNVERIFIED in the research pass (secondary DeepWiki summary only).
  3. Score the options and record the decision (or a dated recommendation) with the scoring table; file it as a Proposed ADR or record it in the importer decision record (state which).
  4. Record the process decision: in-process (Rust crate) vs adapter process (Python, via the P1.13 JSON-RPC protocol) — with the security-isolation consequence (P1.22) for each.
- **Deliverable / output:** `03_parser_evaluation_plcopen.md`: criteria, per-option evidence (with primary-source links + dates), scoring table, decision, process decision.
- **Acceptance criteria / exit check:**
  - [ ] All four options are evaluated against the same criteria.
  - [ ] Every maintenance/version claim cites a primary source with a check date.
  - [ ] A decision (or dated recommendation) is recorded with an ADR reference.
  - [ ] The in-process vs adapter-process choice is recorded with its isolation consequence.
- **Owner role:** Principal engineering + platform engineering (Rust)
- **Dependencies:** P2.02; P1.12–P1.13
- **Verification method:** Read the evaluation; verify each primary-source link resolves and supports the claim.
- **Risks / failure modes:** Picking the Python `plcopen` 1.0.1 without noticing it is from Jan 2023; picking the Rust crate without verifying its version. Mitigation: the primary-source re-verification step is mandatory per option.

## P2.04 — Evaluate ST parsers: RuSTy vs MatIEC vs blark/lark vs ironplc (record graphical limits)

- **Objective:** Pick the ST parsing approach on evidence, and record honestly what none of the options does (graphical languages).
- **Trace:** system_design §6.2 (`plc-frontends`); system_design §3.3 (no universal intermediate language); `RESEARCH.md` §§4–5
- **Inputs / prerequisites:** P2.01, P2.03; `RESEARCH.md` §§4–5.
- **Steps:**
  1. Evaluate four options against the same criteria (ST coverage; error quality; AST availability for analysis vs code generation only; maintenance status + latest version from the primary source; licence; Rust-vs-Python fit): (a) RuSTy v1.0.5 (2026-09-14, LLVM-based ST compiler, LGPLv3, "most of IEC 61131-3 ST supported" — record that it is a compiler, so using it for analysis means consuming its AST/diagnostics, not its code generation); (b) MatIEC `iec2c`/`iec2iec` (beremiz/matiec, GPLv3, ST/IL/SFC → C, based on the 2001 2nd Ed. final draft — record the edition gap vs IEC 61131-3 Ed. 4); (c) blark/lark via PLCreX (ST grammar, Python — versions from a secondary summary, re-verify from the repo); (d) ironplc (Rust prototype IEC 61131-3 compiler + bytecode runtime — labelled prototype in the secondary source; evaluate as a prototype, not a production parser).
  2. Record the graphical limit explicitly: RuSTy's CFC transpiler rewrite is in progress (PR #1808, Jul 2026) and graphical-body transpilation is not a finished capability; none of the four options is a verified FBD/LD/SFC parser for analysis. FBD/LD/SFC bodies are therefore OUT of the Phase 2 supported subset unless a separate evaluation proves otherwise (record as a gap, P2.18).
  3. Record the semantic rule (§3.3): parsing for analysis must not be confused with a semantics-preserving translation. The chosen parser produces a syntax/analysis model; execution stays with existing runtimes (ADR-002). A translation-based approach (e.g. PyLC-style PLC→Python) is NOT an execution path for Workcell CI.
  4. Score the options, record the decision (or dated recommendation) with the scoring table, and file it as a Proposed ADR or in the importer decision record.
- **Deliverable / output:** `04_parser_evaluation_st.md`: criteria, per-option evidence, graphical-limit record, semantic rule, scoring table, decision.
- **Acceptance criteria / exit check:**
  - [ ] All four options are evaluated against the same criteria with primary-source versions.
  - [ ] The graphical limit is recorded (no option claimed as an FBD/LD/SFC parser).
  - [ ] MatIEC's 2001-edition basis is recorded.
  - [ ] The no-translation-as-execution rule is stated.
  - [ ] A decision (or dated recommendation) is recorded.
- **Owner role:** Principal engineering + platform engineering (Rust)
- **Dependencies:** P2.01, P2.03
- **Verification method:** Read the evaluation; verify each primary-source link; confirm the RuSTy CFC status from PR #1808.
- **Risks / failure modes:** RuSTy adopted as "the IEC 61131-3 parser" and then assumed to cover FBD; MatIEC adopted without noticing its 2001 edition basis. Mitigation: the graphical-limit and edition-gap records are exit-gate items (P2.32).

## P2.05 — Evaluate iec-checker as a static-analysis input (do not pin a version)

- **Objective:** Decide whether iec-checker is used as an analysis input, and on what terms — without pinning an unverified version.
- **Trace:** system_design §3.1 (iec-checker in the competitive landscape); context 04 (iec-checker row); `RESEARCH.md` §5
- **Inputs / prerequisites:** P2.04; `RESEARCH.md` §5; Phase 1 process-isolation rule (P1.22).
- **Steps:**
  1. Record what iec-checker is (project README, primary source): open-source static analyser for IEC 61131-3; 26 PLCopen guideline checks; ST, PLCopen XML, SEL XML input; JSON output for CI; ST dialect compatible with MatIEC.
  2. Record the version status: latest version UNVERIFIED (context v5: no version tag visible on the releases page, 4 untagged pre-releases). A downstream reference (PLCreX docs) names a `v0.4` Windows binary — that is a downstream reference, not a verified upstream release. Do not pin a version; the evaluation must name the exact binary/commit it ran.
  3. Evaluate the fit: iec-checker as a subprocess (OCaml binary) invoked under the P1.22 process-isolation rule, producing guideline violations as analysis input — NOT as a test oracle and NOT as evidence of correctness. Its checks are coding-guideline checks, not semantic verification.
  4. Record the decision (adopt / defer / reject) with reasoning. If adopted, record the exact binary/commit, the invocation contract, and how its JSON output maps to the normalised model (or is reported separately).
- **Deliverable / output:** `05_iec_checker_evaluation.md`: capability record, version status, fit evaluation, decision.
- **Acceptance criteria / exit check:**
  - [ ] The 26-check / JSON-output / MatIEC-dialect facts cite the project README.
  - [ ] The version is recorded as UNVERIFIED with the reason; no version is pinned.
  - [ ] The subprocess + isolation treatment is recorded.
  - [ ] iec-checker is not presented as a test oracle or correctness evidence.
- **Owner role:** Platform engineering
- **Dependencies:** P2.04; P1.22
- **Verification method:** Read the evaluation; check the README link; confirm no version number is pinned.
- **Risks / failure modes:** A `v0.4` pin copied from a downstream doc and then treated as the upstream release; guideline violations presented as failed tests. Mitigation: the version-status record and the not-an-oracle rule.

## P2.06 — Evaluate PLCverif / ESBMC-PLC as analysis inputs (formal verification is not execution)

- **Objective:** Decide whether the formal-verification tools are used at all, and draw the line between verification input and test execution.
- **Trace:** system_design §3.1 (PLCverif, ESBMC-PLC); context 04 (PLCverif, ESBMC-PLC rows); context 05 (Dantas); `RESEARCH.md` §5
- **Inputs / prerequisites:** P2.04; `RESEARCH.md` §5.
- **Steps:**
  1. Record PLCverif (CERN, open source since Sep 2020, ST support, CBMC backend; status paper arXiv:2203.17253). Latest version UNVERIFIED — no release page was confirmed in the research pass. Do not pin a version.
  2. Record ESBMC-PLC (arXiv:2606.15461v2, research prototype, explicit LD subset, 241 labelled LD variants, proves 127 safe). It is NOT a released product and does NOT verify LD generally.
  3. Record ESBMC-PLC+ (arXiv:2606.23870, per the MatIEC search — a unified framework accepting textual LD, graphical LD, and ST/SCL via MatIEC, presented as a PLCverif successor). Record it as a paper to read, not a tool to adopt — its status as a released tool was not verified in this pass.
  4. Decide the Phase 2 use (if any): these tools may be consulted as analysis inputs or as conformance references; they are NOT execution backends and NOT test oracles for Workcell CI. Any use must name the exact version/commit run.
  5. Record the Dantas connection: the Dantas benchmark (P0.07) is the conformance input for parser/import work; PLCverif/ESBMC-PLC are separate tools with separate scopes — do not conflate them.
- **Deliverable / output:** `06_formal_tools_evaluation.md`: PLCverif/ESBMC-PLC/ESBMC-PLC+ records, version statuses, use decision.
- **Acceptance criteria / exit check:**
  - [ ] PLCverif's version is UNVERIFIED (no pin).
  - [ ] ESBMC-PLC is marked research prototype, explicit LD subset only.
  - [ ] ESBMC-PLC+ is marked paper-to-read, not adopted tool.
  - [ ] No formal tool is presented as an execution backend or test oracle.
- **Owner role:** Principal engineering
- **Dependencies:** P2.04
- **Verification method:** Read the evaluation; check the arXiv identifiers.
- **Risks / failure modes:** A prototype presented as a released verifier; a model-checking verdict presented as a passed test. Mitigation: the use decision is explicit and narrow.

## P2.07 — Pin the Dantas benchmark for parser/import conformance (never v1.2.0)

- **Objective:** Pin the exact Dantas corpus release used as parser/import conformance input, applying the Phase 0 pinning rule.
- **Trace:** system_design §15.3; context 05 §2; context 14 OQ-15; Phase 0 P0.07
- **Inputs / prerequisites:** P0.07; context 05 §2.
- **Steps:**
  1. Re-verify the Dantas Zenodo state at execution time: the pinned release must be v1.3.0 or later (DOI 10.5281/zenodo.23762691 for v1.3.0), NEVER v1.2.0 (58 LLM-generated benchmarks the manuscript excludes; authors: "Please cite v1.3.0 … and not this release"). Pin by record/DOI, not by version string alone (two records were labelled v1.5.0 on 27 Nov 2026).
  2. Record the arXiv pin alongside: arXiv:2609.18994 (submitted 17 Jul 2026).
  3. Define the conformance use: the corpus (PLCopen XML + ST, ground truth by construction/fault injection/audited cross-tool consensus) tests the importer's ability to parse the corpus's serialisations and to report timer-semantics differences — it is parser/import/verification conformance input, NOT a regression-selection benchmark (§15.3).
  4. Record the corpus size at the pinned release (do not cite "50 programs, 83 variants" as the current size — that is the manuscript corpus).
  5. Store the pinned release (record/DOI + download date + hashes once P1.15's algorithm is applied) under `benchmarks/` per §13.1.
- **Deliverable / output:** `07_dantas_pinning.md`: pinned record/DOI + arXiv, corpus size at pin, conformance-use definition, stored copy reference.
- **Acceptance criteria / exit check:**
  - [ ] The pinned release is v1.3.0+ by record/DOI, never v1.2.0.
  - [ ] The arXiv pin is recorded.
  - [ ] The conformance use is defined; the not-a-selection-benchmark limit is stated.
  - [ ] The corpus size cited is the pinned release's size, not the manuscript's.
- **Owner role:** Principal engineering
- **Dependencies:** P0.07
- **Verification method:** Resolve the pinned DOI; check the record's version and file list.
- **Risks / failure modes:** Pinning v1.2.0 (contaminated corpus) or a bare "v1.5.0" that resolves to the wrong record. Mitigation: the pin-by-record/DOI rule is checked at the exit gate (P2.32).

## P2.08 — Implement fingerprinting (project hash + configuration hash)

- **Objective:** Implement content fingerprinting for imported projects so two revisions are comparable by hash.
- **Trace:** system_design §11.1 (project hash, configuration hash); system_design §13.2 (content hashes); context 10; Phase 1 P1.15
- **Inputs / prerequisites:** P1.07 (canonical serialisation), P1.15 (hash algorithm), P2.02 (import format).
- **Steps:**
  1. Implement the project fingerprint: hash of the canonical serialisation of the normalised model (P1.07) using the P1.15 algorithm (single hashing function — no ad-hoc hashing).
  2. Implement the configuration fingerprint: hash of the controller + I/O + task configuration as captured in P2.12–P2.13 (same algorithm, separate hash — a configuration change must change the configuration hash even if the source is identical).
  3. Record the fingerprint in the project metadata (P1.14 SQLite tables) alongside the importer name + version and import time.
  4. Add tests: identical input → identical fingerprints; a one-line source change → different project hash, same configuration hash (if configuration is unchanged); a task-priority change → different configuration hash.
  5. Record the hash-limit rule (§11.2) in the importer docs: hashing alone does not prove correctness.
- **Deliverable / output:** Fingerprinting implementation + tests + metadata recording.
- **Acceptance criteria / exit check:**
  - [ ] Project and configuration hashes are separate and both recorded.
  - [ ] The P1.15 single hashing function is used (grep: no other hash call sites in the importer).
  - [ ] All four tests in step 4 pass.
  - [ ] The hash-limit rule is recorded.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.07, P1.15, P2.02
- **Verification method:** Run the fingerprint tests; grep for hash call sites.
- **Risks / failure modes:** Hashing the raw file bytes (so a whitespace change looks like a semantic change) or hashing with two algorithms. Mitigation: the canonical-serialisation rule (P1.07) and the single-function rule (P1.15).

## P2.09 — Implement immutable source snapshots on the filesystem

- **Objective:** Store imported source snapshots immutably so any later evidence can point at the exact input.
- **Trace:** system_design §13.2 (filesystem storage for immutable source snapshots and evidence); system_design §11.1 (manifest immutability)
- **Inputs / prerequisites:** P1.14 (SQLite metadata), P2.08 (fingerprints).
- **Steps:**
  1. Define the snapshot layout under the workspace's local state directory: one directory per import, named by the project fingerprint (P2.08), containing the original imported files byte-for-byte plus an `import.json` (importer name + version, import time, source paths, fingerprints).
  2. Enforce immutability: snapshots are written once; any re-import creates a new snapshot directory (never overwrites). Record the rule and enforce it in code (write-once check).
  3. Record the SQLite linkage: the metadata tables (P1.14) reference snapshots by fingerprint, never by mutable path.
  4. Add tests: re-import creates a second snapshot; attempting to overwrite an existing snapshot fails explicitly; metadata resolves a fingerprint to the correct snapshot.
- **Deliverable / output:** Snapshot implementation + layout spec + tests.
- **Acceptance criteria / exit check:**
  - [ ] Snapshots are addressed by fingerprint, not by mutable path.
  - [ ] Re-import never overwrites (tested).
  - [ ] `import.json` records importer name + version, time, source paths, fingerprints.
  - [ ] Metadata resolves fingerprints to snapshots (tested).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.14, P2.08
- **Verification method:** Run the snapshot tests; inspect a snapshot directory.
- **Risks / failure modes:** A snapshot silently overwritten by a re-import, destroying the evidence chain. Mitigation: the write-once check is tested.

## P2.10 — Implement the normalised-model entities (Workspace → EvidenceArtifact)

- **Objective:** Implement the §7.1 entity set as the importer's output model, with the identity and provenance fields from Phase 1.
- **Trace:** system_design §7.1; context 07 ("Main entities"); Phase 1 P1.05–P1.06
- **Inputs / prerequisites:** P1.05, P1.06, P2.03–P2.04 (parser choices).
- **Steps:**
  1. Implement the importer output type: a normalised model containing Workspace, SystemUnderTest, ControllerProject, ControllerProfile, ProgramObject, Symbol, InterfaceBinding, Contract (reference only — contracts are Phase 3), TestScenario (reference only), ExecutionBackend (reference only), TestRun (not in this phase), EvidenceArtifact (reference only).
  2. Populate the entities the importer owns (Workspace, SystemUnderTest, ControllerProject, ControllerProfile, ProgramObject, Symbol, InterfaceBinding) from the parsed input; reference-only entities are carried as identifiers, not populated.
  3. Attach provenance to every element (source file/element, importer name + version, import time — P1.07).
  4. Add tests on the P2.30 fixture: the importer produces all owned entities with provenance; reference-only entities are identifiers only.
- **Deliverable / output:** Importer output model implementation + fixture tests.
- **Acceptance criteria / exit check:**
  - [ ] All twelve §7.1 entities exist in the output type; owned vs reference-only is recorded.
  - [ ] Every owned element carries provenance.
  - [ ] Fixture tests pass.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.05, P1.06, P2.03–P2.04
- **Verification method:** Run the fixture tests; inspect the output model.
- **Risks / failure modes:** The importer inventing Contract/TestScenario content (Phase 3's job) or dropping provenance on nested elements. Mitigation: the owned-vs-reference-only table is checked in review.

## P2.11 — Implement identity resolution (stable IDs; unresolved, never guessed from a name)

- **Objective:** Implement the §7.1 identity rule so a renamed or moved object is never silently matched to its old self.
- **Trace:** system_design §7.1 ("If an import cannot determine that an object corresponds to its previous version, it must mark identity as unresolved instead of guessing based on its name"); context 07 ("Identity rule")
- **Inputs / prerequisites:** P1.06 (IdentityStatus), P2.10.
- **Steps:**
  1. Implement identity matching between two revisions using stable identifiers where the source provides them (e.g. PLCopen XML object identity, GUIDs where present — record which identifiers each parser provides).
  2. Implement the unresolved path: when identity cannot be established, mark the object `Unresolved` with the reason (renamed, moved, ambiguous, new) — never fall back to name matching.
  3. Add tests: a renamed POU across revisions is `Unresolved`, not matched; an unchanged POU is `Resolved` to the same identity; two POUs with the same name in different scopes are not conflated.
  4. Record the consequence for Phase 3: unresolved identities are a fallback trigger (§8.4) — the importer must surface them, not hide them.
- **Deliverable / output:** Identity-resolution implementation + tests.
- **Acceptance criteria / exit check:**
  - [ ] Stable identifiers are used where the source provides them (recorded per parser).
  - [ ] Renamed/moved objects are `Unresolved` with a reason (tested).
  - [ ] No name-based fallback exists (grep check).
  - [ ] Unresolved identities are surfaced in the import report.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.06, P2.10
- **Verification method:** Run the identity tests; grep for name-based matching.
- **Risks / failure modes:** A name-based fallback added "for convenience" that silently merges two different objects. Mitigation: the grep check + the renamed-POU test.

---

## P2.12 — Apply provenance fields to every imported element (origin / confidence / analysis_version)

- **Objective:** Every element in the normalised model carries its provenance, using the Phase 1 types — no element without a source.
- **Trace:** system_design §7.2; context 07 ("Provenance fields: origin, confidence, analysis_version"); Phase 1 P1.06–P1.07, P1.24
- **Inputs / prerequisites:** P1.06, P1.07, P1.24, P2.10.
- **Steps:**
  1. Apply the P1.06/P1.07 provenance fields to every element the importer creates: `origin` (source file + element path), `confidence` (per the semantics defined in P1.06 — record the importer's confidence values, e.g. `High` for directly parsed elements, lower for inferred ones), `analysis_version` (the P1.24 per-component version of the importer/parser that produced the element).
  2. Record the confidence semantics for the importer: which import operations produce which confidence value, and what a low-confidence element means for Phase 3 (a fallback trigger, §8.4 — never silently treated as certain).
  3. Add tests: every element in a fixture import carries all three fields; an element whose origin cannot be established is reported (not silently assigned a default origin).
  4. Record the open item: confidence semantics are still undefined in the foundations (OQ-07/OQ-19) — the importer's values are the importer's local definition, not a foundation claim.
- **Deliverable / output:** Provenance application in the importer + confidence-semantics note + tests.
- **Acceptance criteria / exit check:**
  - [ ] Every imported element carries origin, confidence, analysis_version (tested).
  - [ ] The importer's confidence values are defined in writing.
  - [ ] No element carries a default/fabricated origin (tested).
  - [ ] OQ-07/OQ-19 is cited as the open foundation question.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.06, P1.07, P1.24, P2.10
- **Verification method:** Run the provenance tests; inspect a fixture import's provenance fields.
- **Risks / failure modes:** Confidence values invented per call site with no shared meaning; an origin defaulted to the project file for elements that came from a library. Mitigation: the single confidence definition + the no-default-origin test.

## P2.13 — Import task configuration (cyclic/freewheeling/event, priorities, watchdog) — with OQ-09 marked

- **Objective:** Import task configuration faithfully, and mark the two UNVERIFIED Siemens/CODESYS sentences (OQ-09) as unverified, not as import rules.
- **Trace:** system_design §4 (task configuration); system_design §9.4 (task scheduling, cycle time); context 03 (task configuration); context 14 OQ-09; context 01 OQ-09
- **Inputs / prerequisites:** P2.02, P2.10; context 03 task-configuration section.
- **Steps:**
  1. Import task configuration: task names, types (cyclic / freewheeling / event-driven), priorities, cycle times, watchdog settings, and POU-to-task assignments — as recorded in the source project, with provenance (P2.12).
  2. Record the OQ-09 status explicitly: the two Siemens/CODESYS task-configuration sentences in context 03 are UNVERIFIED (no primary source checked in the v5 pass). They must NOT be used as import rules or as validation expectations. If a Siemens or CODESYS task configuration disagrees with those sentences, the importer's record of the actual project wins.
  3. Add a verification spike (or record it as one): confirm the task-configuration semantics against the vendor documentation (Siemens TIA Portal / CODESYS) from a primary source, and update the importer if the check changes anything. The spike's outcome is recorded, not assumed.
  4. Add tests: a fixture with two tasks (different priorities/cycle times) imports both with correct assignments; a task with no POU assignment is reported, not dropped.
- **Deliverable / output:** Task-configuration import + OQ-09 status note + spike record + tests.
- **Acceptance criteria / exit check:**
  - [ ] Task types, priorities, cycle times, watchdog, POU assignments are imported with provenance.
  - [ ] OQ-09 sentences are marked UNVERIFIED and not used as import rules.
  - [ ] The verification spike is recorded (or scheduled with a date).
  - [ ] Unassigned-task case is reported (tested).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P2.02, P2.10
- **Verification method:** Run the task-config tests; read the OQ-09 note; check the spike record.
- **Risks / failure modes:** The unverified sentences treated as the expected behaviour and a real project "corrected" to match them. Mitigation: the OQ-09 note is an exit-gate item (P2.32).

## P2.14 — Import I/O mappings (physical ↔ symbolic, with direction and type)

- **Objective:** Import I/O mappings so Phase 3 can trace a test's signal to the physical I/O it drives.
- **Trace:** system_design §7.1 (InterfaceBinding); system_design §9.2 (signal semantics); context 07 ("InterfaceBinding")
- **Inputs / prerequisites:** P2.10, P2.13.
- **Steps:**
  1. Import I/O mappings: physical address ↔ symbolic variable, direction (input/output), data type, and the device/channel the mapping belongs to — with provenance (P2.12).
  2. Record mappings that cannot be resolved (e.g. a symbolic variable with no physical address, or a physical address with no symbol) as unresolved bindings with reasons — never invent a mapping.
  3. Add tests: a fixture with input and output mappings imports both with correct direction/type; an unmapped symbol is reported as unresolved.
  4. Record the limit: I/O mappings describe the project's configuration, not live hardware state. No claim is made about what the hardware currently does.
- **Deliverable / output:** I/O-mapping import + tests.
- **Acceptance criteria / exit check:**
  - [ ] Address, symbol, direction, type, device are imported with provenance.
  - [ ] Unresolvable mappings are reported as unresolved with reasons (tested).
  - [ ] No mapping is invented (tested).
  - [ ] The configuration-not-live-state limit is recorded.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P2.10, P2.13
- **Verification method:** Run the I/O-mapping tests; inspect a fixture import.
- **Risks / failure modes:** An unmapped symbol silently dropped, so a later test silently has no I/O. Mitigation: the unresolved-reporting rule.

## P2.15 — Record library and runtime versions (versions recorded, never assumed current)

- **Objective:** Record the library and runtime versions the imported project declares, so a version change is a visible change.
- **Trace:** system_design §7.2 (library versions); system_design §8.1 (change inputs); context 07 ("Library versions")
- **Inputs / prerequisites:** P2.02, P2.10.
- **Steps:**
  1. Import library references: library name, declared version, and where it is used (which POUs reference it) — with provenance.
  2. Import runtime version declarations where the project records them (e.g. target runtime / firmware version in the controller profile).
  3. Record the rule: a library or runtime version change between two revisions is a change input (§8.1) and must surface in the project diff (P2.21), even if no source line changed.
  4. Add tests: a fixture with a library version bump imports the new version and the diff (P2.21) reports it.
- **Deliverable / output:** Library/runtime-version import + tests.
- **Acceptance criteria / exit check:**
  - [ ] Library name, version, and usage are imported with provenance.
  - [ ] Runtime version declarations are imported where present.
  - [ ] A version bump is a visible change input (tested via P2.21).
  - [ ] No version is assumed "current" when the project does not declare one.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P2.02, P2.10
- **Verification method:** Run the version tests; check the diff output for a version bump.
- **Risks / failure modes:** A library version change missed because only source text was compared. Mitigation: the version-as-change-input rule.

## P2.16 — Build the dependency graph nodes (9 node types)

- **Objective:** Build the graph nodes the §7.2 dependency graph requires, from the imported model.
- **Trace:** system_design §7.2 (graph nodes: Project, POU, Function block instance, Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test); context 07 ("Dependency graph: nodes and edges"); Phase 1 P1.08
- **Inputs / prerequisites:** P1.08, P2.10–P2.15.
- **Steps:**
  1. Create graph nodes for every imported entity, typed as one of the nine node types: Project, POU, Function block instance, Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test.
  2. Record the node identity rule: each node carries the identity of its source element (P2.11 — `Resolved`/`Unresolved`).
  3. Add tests: a fixture import produces nodes of every type present in the fixture, each with the correct type and identity.
  4. Record the limit: nodes are built from the importer's supported subset (P2.19) — elements outside the subset have no nodes, and their absence is reported.
- **Deliverable / output:** Graph-node construction + tests.
- **Acceptance criteria / exit check:**
  - [ ] All nine node types are implemented (Project, POU, Function block instance, Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test).
  - [ ] Every node carries its source identity (P2.11).
  - [ ] Fixture tests pass.
  - [ ] Out-of-subset elements have no nodes and are reported (P2.19).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.08, P2.10–P2.15
- **Verification method:** Run the node tests; inspect the fixture graph.
- **Risks / failure modes:** A node type silently omitted (e.g. Robot signal nodes never created, so robot-signal changes never propagate). Mitigation: the per-type fixture test.

## P2.17 — Build the dependency graph edges (8 relations)

- **Objective:** Build the graph edges the §7.2 dependency graph requires, with the relation semantics recorded.
- **Trace:** system_design §7.2 (edges: Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts); context 07; Phase 1 P1.08
- **Inputs / prerequisites:** P1.08, P2.16.
- **Steps:**
  1. Create graph edges for every dependency the importer can establish, typed as one of the eight relations: Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts.
  2. Record the relation semantics for each edge type in the graph documentation (e.g. Reads means the source POU reads the variable; Schedules means the PLC task schedules the POU; Maps to I/O means the variable/signal is mapped to a physical I/O point).
  3. Add tests: a fixture with a call, a read, a write, a task scheduling, an I/O mapping, a contract implementation, an exercised contract, and an asserted behaviour produces all eight edge types with the correct endpoints.
  4. Record the conservative rule (§7.3): an unknown dependency is not an absent dependency — where the importer cannot determine whether a dependency exists, it must not create an edge claiming it does not exist; the uncertainty is recorded (P2.18).
- **Deliverable / output:** Graph-edge construction + relation-semantics doc + tests.
- **Acceptance criteria / exit check:**
  - [ ] All eight relations are implemented (Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts).
  - [ ] Each relation's semantics is documented.
  - [ ] Fixture tests pass for all eight edge types.
  - [ ] The unknown-dependency rule is stated and followed (no "no edge" claims for unknown cases).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.08, P2.16
- **Verification method:** Run the edge tests; read the semantics doc.
- **Risks / failure modes:** An edge type omitted, so a change in that relation never propagates to test selection (Phase 3). Mitigation: the per-relation fixture test.

## P2.18 — Attach provenance and confidence to graph edges (OQ-07 / OQ-19)

- **Objective:** Every graph edge carries provenance and confidence, so Phase 3 can tell a certain dependency from an inferred one.
- **Trace:** system_design §7.2 (provenance, confidence); context 14 OQ-07, OQ-19; Phase 1 P1.06, P1.24
- **Inputs / prerequisites:** P1.06, P1.24, P2.16–P2.17.
- **Steps:**
  1. Attach provenance to every edge: the source element(s) the edge was derived from, the importer/parser name + version (`analysis_version`, P1.24), and the derivation method (direct parse / inferred / declared).
  2. Attach confidence per the importer's confidence semantics (P2.12): directly parsed edges are high confidence; inferred edges (e.g. from a naming convention or a partial parse) are lower and are labelled as inferred.
  3. Add tests: every edge in a fixture import carries provenance and confidence; an inferred edge is labelled as inferred.
  4. Record the open item: confidence semantics are undefined in the foundations (OQ-07/OQ-19) — the importer's values are local, and Phase 3 must treat low-confidence edges conservatively (P2.17 rule).
- **Deliverable / output:** Edge provenance/confidence implementation + tests.
- **Acceptance criteria / exit check:**
  - [ ] Every edge carries provenance and confidence (tested).
  - [ ] Inferred edges are labelled as inferred (tested).
  - [ ] OQ-07/OQ-19 is cited as the open foundation question.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.06, P1.24, P2.16–P2.17
- **Verification method:** Run the edge-provenance tests; inspect a fixture graph's edges.
- **Risks / failure modes:** An inferred edge presented with the same confidence as a parsed one, so Phase 3 trusts it equally. Mitigation: the inferred-labelling test.

## P2.19 — Report unsupported constructs explicitly (never silently skip)

- **Objective:** Any construct the importer cannot handle is reported as unsupported with its location — never silently skipped.
- **Trace:** system_design §7.3 ("Unknown dependencies", "unsupported-construct reporting"); system_design §8.5 (UNSUPPORTED result); context 07
- **Inputs / prerequisites:** P2.02–P2.04 (supported subset), P2.10–P2.18.
- **Steps:**
  1. Define the unsupported-construct report: for each unsupported construct, record its kind, its location (file + element path), the reason it is unsupported, and the consequence (which entities/edges are missing because of it).
  2. Implement the reporting in the importer: the import report lists every unsupported construct; the import itself succeeds with the report attached (it does not fail silently, and it does not pretend the construct was handled).
  3. Record the consequence for Phase 3: an unsupported construct is a fallback trigger (§8.4) — the affected scope must fall back to a broader selection, never to "no tests".
  4. Add tests: a fixture containing a graphical (FBD) body and an unsupported ST construct produces an import report listing both, with locations.
- **Deliverable / output:** Unsupported-construct reporting + tests.
- **Acceptance criteria / exit check:**
  - [ ] Every unsupported construct is reported with kind, location, reason, consequence (tested).
  - [ ] The import succeeds with the report attached (not a silent skip, not a false failure).
  - [ ] The fallback consequence for Phase 3 is recorded.
  - [ ] The graphical-body case is covered (FBD/LD/SFC).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P2.02–P2.04, P2.10–P2.18
- **Verification method:** Run the unsupported-construct tests; inspect an import report.
- **Risks / failure modes:** A construct silently skipped, so Phase 3 believes the model is complete. Mitigation: the fixture test with known unsupported constructs.

## P2.20 — Record vendor-subset limits (CODESYS / Siemens / Beremiz element coverage)

- **Objective:** Record, per vendor, which elements the importer handles — so a Siemens project is never judged by CODESYS coverage.
- **Trace:** system_design §4 (vendor subsets); system_design §13.1 (adapters per vendor); context 03 ("PLCopen XML defines a subset of the elements known in CODESYS"); Phase 0 P0.10
- **Inputs / prerequisites:** P2.02, P2.19.
- **Steps:**
  1. For each vendor the importer supports (record the list), document the element coverage: which PLCopen XML elements are handled, which are unsupported, and which vendor-specific extensions are recognised.
  2. Record the CODESYS subset fact (verified quote, P0.10): PLCopen XML defines a subset of CODESYS elements; 100% compatibility is not guaranteed. The importer must not claim CODESYS coverage it has not tested.
  3. Record the Siemens position: Siemens SCL/exports are evaluated under Gate 0 spike A (P0.17) — Phase 2 does not claim Siemens coverage until the spike verdict exists. If the importer is tested against a Siemens export, record the export's tool version and the result.
  4. Add tests: a fixture per supported vendor imports with the vendor recorded (ControllerProfile) and the coverage applied; an element outside the vendor's subset is reported per P2.19.
- **Deliverable / output:** `20_vendor_subsets.md`: per-vendor coverage tables + tests.
- **Acceptance criteria / exit check:**
  - [ ] Per-vendor coverage is documented.
  - [ ] The CODESYS subset quote is recorded.
  - [ ] No Siemens coverage is claimed without a spike verdict.
  - [ ] Vendor is recorded in ControllerProfile (tested).
- **Owner role:** Platform engineering
- **Dependencies:** P2.02, P2.19
- **Verification method:** Read the coverage tables; run the vendor tests.
- **Risks / failure modes:** A Siemens export imported with CODESYS assumptions and silently mis-parsed. Mitigation: the per-vendor coverage tables + the ControllerProfile recording.

## P2.21 — Implement the project-diff input (the §8.1 ten inputs)

- **Objective:** Implement the project-diff input so Phase 3 receives the ten change inputs §8.1 requires, each with its provenance.
- **Trace:** system_design §8.1 (ten change inputs); system_design §7.2 (graph); context 07 ("Change inputs")
- **Inputs / prerequisites:** P2.08–P2.20 (all import outputs).
- **Steps:**
  1. Implement the diff input: given two snapshots (P2.09) of the same project, produce the ten §8.1 change inputs — (record the ten from §8.1 in the implementation doc; do not paraphrase them from memory) — each with provenance and with identity resolution applied (P2.11).
  2. Include the non-source inputs: configuration changes (P2.13), I/O mapping changes (P2.14), library/runtime version changes (P2.15) — a diff that only compares source text is incomplete.
  3. Record unresolved identities (P2.11) and unsupported constructs (P2.19) as diff inputs too — they are change information, not noise.
  4. Add tests: a fixture pair with a source change, a task-priority change, and a library version bump produces all three in the diff; a fixture pair with a rename produces an unresolved identity, not a false match.
- **Deliverable / output:** Project-diff implementation + tests.
- **Acceptance criteria / exit check:**
  - [ ] All ten §8.1 inputs are produced (checked against §8.1).
  - [ ] Non-source changes are included (tested).
  - [ ] Unresolved identities and unsupported constructs appear in the diff.
  - [ ] The rename case produces `Unresolved` (tested).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P2.08–P2.20
- **Verification method:** Run the diff tests; compare the ten inputs against §8.1.
- **Risks / failure modes:** A diff that only compares source text, missing configuration and version changes. Mitigation: the non-source-change test.

## P2.22 — Produce comparable snapshots (Gate 1 deliverable)

- **Objective:** Demonstrate Gate 1: two revisions of the same project import to comparable snapshots whose differences are the §8.1 inputs.
- **Trace:** system_design §16 Gate 1 ("comparable project snapshots"); system_design §7 (normalised model); context 07
- **Inputs / prerequisites:** P2.08–P2.21.
- **Steps:**
  1. Define "comparable": two snapshots are comparable when they share the same project identity, the same importer version, and the same supported-subset definition — record the comparability criteria.
  2. Demonstrate comparability on a two-revision fixture assembled here (later folded into the P2.28 golden set): import revision A and revision B, produce both snapshots, and show the diff (P2.21) is exactly the deliberate change between them (no spurious differences from importer non-determinism).
  3. Add a determinism test: importing the same revision twice produces identical fingerprints (P2.08) and identical snapshots (byte-identical canonical serialisation, P1.07).
  4. Record the Gate 1 evidence: the two snapshots, their fingerprints, the diff output, and the determinism test result — as the Gate 1 deliverable pack.
- **Deliverable / output:** Gate 1 deliverable pack (snapshots + diff + determinism evidence).
- **Acceptance criteria / exit check:**
  - [ ] Comparability criteria are defined.
  - [ ] The A/B demonstration shows exactly the deliberate change (no spurious differences).
  - [ ] Determinism is tested (identical re-import → identical fingerprints/snapshots).
  - [ ] The deliverable pack is assembled.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P2.08–P2.21
- **Verification method:** Run the determinism + comparability tests; inspect the deliverable pack.
- **Risks / failure modes:** Importer non-determinism (e.g. hash-map iteration order) producing spurious diffs. Mitigation: the determinism test.

## P2.23 — Implement the import CLI (`workcell import`)

- **Objective:** Expose project import through the CLI with a stable, scriptable interface and a machine-readable report.
- **Trace:** system_design §13.1 (CLI); Phase 1 P1.11 (CLI skeleton)
- **Inputs / prerequisites:** P1.11, P2.02–P2.22.
- **Steps:**
  1. Implement `workcell import <project-path> [--format plcopen-xml] [--out <snapshot>] [--json]`: imports a project, stores the snapshot (P2.09), records metadata (P1.14), and prints the import report (entities imported, unsupported constructs, unresolved identities, fingerprints) — human-readable by default, JSON with `--json`.
  2. Implement `workcell import --diff <snapshot-A> <snapshot-B>`: produces the P2.21 diff output.
  3. Record the exit-code rule: import succeeds (exit 0) when the import completed, even with unsupported constructs reported (they are in the report, not a failure); exit non-zero only on ERROR (unreadable input, schema failure, storage failure) — with the result + scope (P1.25) in the `--json` output.
  4. Add tests: import a fixture via the CLI and check the snapshot, metadata, report, and exit code; import an unreadable file and check the non-zero exit + ERROR result.
- **Deliverable / output:** Import CLI commands + tests.
- **Acceptance criteria / exit check:**
  - [ ] Both commands work as specified.
  - [ ] The import report lists unsupported constructs and unresolved identities.
  - [ ] Exit codes follow the rule (unsupported ≠ failure; ERROR = non-zero).
  - [ ] `--json` output carries result + scope.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.11, P2.02–P2.22
- **Verification method:** Run the CLI tests; invoke the CLI on a fixture.
- **Risks / failure modes:** An import with unsupported constructs exiting non-zero, so CI treats a partial import as a failure (or the reverse). Mitigation: the exit-code rule + tests.

## P2.24 — Persist imports in SQLite (metadata + run indexes, no bodies)

- **Objective:** Persist import metadata and indexes in SQLite per the Phase 1 storage rules.
- **Trace:** system_design §13.2 (SQLite for metadata/run indexes); Phase 1 P1.14
- **Inputs / prerequisites:** P1.14, P2.08–P2.23.
- **Steps:**
  1. Store import metadata in SQLite: project identity, revision, fingerprints (P2.08), importer name + version, import time, snapshot reference (by fingerprint, P2.09), unsupported-construct counts, unresolved-identity counts.
  2. Index the normalised model for Phase 3 queries: entities by identity, edges by relation and endpoint — as metadata/indexes, not as the model itself (the model lives in the canonical serialisation, P1.07).
  3. Record the rule: no source bodies in SQLite (P1.14) — bodies live in snapshots (P2.09).
  4. Add tests: import a fixture, query the metadata, and verify every stored field; verify no body text is stored in SQLite.
- **Deliverable / output:** SQLite persistence for imports + tests.
- **Acceptance criteria / exit check:**
  - [ ] All metadata fields are stored and queryable (tested).
  - [ ] Entity/edge indexes exist for Phase 3 queries.
  - [ ] No source bodies are in SQLite (tested).
  - [ ] Snapshot linkage is by fingerprint.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.14, P2.08–P2.23
- **Verification method:** Run the persistence tests; query the database directly.
- **Risks / failure modes:** Bodies stored in SQLite (violating §13.2) or metadata stored by mutable path (breaking on re-import). Mitigation: the no-bodies test + the fingerprint linkage.

## P2.25 — Validate PLCopen XML against the TC6 schema (reject invalid input)

- **Objective:** Validate imported PLCopen XML against the TC6 schema before parsing, and reject invalid input with a clear error.
- **Trace:** system_design §4 (PLCopen XML, IEC 61131-10); system_design §13.1 (`plcopen-xml/`); context 03
- **Inputs / prerequisites:** P2.02, P2.03.
- **Steps:**
  1. Obtain the TC6 schema (the version(s) accepted per P2.02) from its primary source and record its provenance (source URL + date + hash).
  2. Implement schema validation as the first import step: well-formedness + schema validity; on failure, reject with ERROR (P1.25) and a message naming the first validation failure — never attempt to parse invalid XML.
  3. Record the validation's limits: schema validity does not prove semantic correctness (e.g. a well-formed but semantically wrong program passes validation). The importer must not claim otherwise.
  4. Add tests: a valid fixture passes; a malformed fixture is rejected with ERROR; a well-formed but schema-invalid fixture is rejected with ERROR and the named failure.
- **Deliverable / output:** Schema validation implementation + schema provenance record + tests.
- **Acceptance criteria / exit check:**
  - [ ] The TC6 schema's provenance is recorded.
  - [ ] Validation precedes parsing (tested).
  - [ ] Invalid input is rejected with ERROR + a named failure (tested).
  - [ ] The semantic-correctness limit is recorded.
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P2.02, P2.03
- **Verification method:** Run the validation tests; check the schema provenance record.
- **Risks / failure modes:** Parsing without validation, so a malformed file produces a partial model that looks complete. Mitigation: validation-first + the rejection tests.

## P2.26 — Handle import errors as UNSUPPORTED / ERROR (never as silent success)

- **Objective:** Every import failure mode maps to a §8.5 result with a scope record — no silent success, no empty result.
- **Trace:** system_design §8.5 (result + scope); system_design §8.4 (fallback); Phase 1 P1.25
- **Inputs / prerequisites:** P1.25, P2.19, P2.23, P2.25.
- **Steps:**
  1. Define the error mapping: unreadable input → ERROR; schema-invalid input → ERROR; unsupported schema version → UNSUPPORTED; unsupported construct → reported in the import report (import continues, P2.19); unresolvable identity → `Unresolved` (P2.11); storage failure → ERROR.
  2. Implement the mapping in the importer and CLI (P2.23): every error path returns a result + scope (P1.25); no error path returns an empty success or a partial model without a report.
  3. Add tests: one test per error mode, checking the result value, the scope record, and (for the CLI) the exit code.
  4. Record the rule: an import that reports UNSUPPORTED for part of a project is not a failed import — it is a partial import with a recorded scope. A partial import must never be presented as a complete model.
- **Deliverable / output:** Error-mapping implementation + tests.
- **Acceptance criteria / exit check:**
  - [ ] Every error mode maps to a §8.5 result with scope (tested).
  - [ ] No error path returns an empty success (tested).
  - [ ] The partial-import rule is recorded.
  - [ ] CLI exit codes match the mapping (tested).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P1.25, P2.19, P2.23, P2.25
- **Verification method:** Run the error tests; review the error mapping table.
- **Risks / failure modes:** An unsupported construct silently producing an empty model that Phase 3 treats as "no change". Mitigation: the per-mode tests + the partial-import rule.

## P2.27 — Harden XML parsing and enforce process isolation for subprocess parsers

- **Objective:** Harden the XML layer against hostile input and enforce the Phase 1 isolation rule for any parser that runs as a subprocess.
- **Trace:** system_design §12.2 (mandatory security controls); system_design §13.1 (process isolation); Phase 1 P1.21–P1.22
- **Inputs / prerequisites:** P1.21, P1.22, P2.03–P2.05.
- **Steps:**
  1. Harden XML parsing: disable DTD/external-entity resolution (XXE) in the XML parser (or verify the chosen parser does so — record the verification); set limits on document size, element depth, and entity expansion (billion-laughs protection) — record the limits and their values.
  2. Enforce process isolation for subprocess parsers (Python `plcopen`, MatIEC, iec-checker, or any other subprocess): run under the P1.22 isolation rule (restricted permissions, no network, fail-closed on subprocess failure) and record the invocation contract per parser.
  3. Add tests: an XXE payload is rejected (or safely ignored) without fetching an external resource; an oversized/deeply-nested document is rejected with ERROR; a failing subprocess produces an ERROR result, not a partial model.
  4. Record the security boundary: imported projects are untrusted input. The importer must not execute project code, and must not trust project-declared paths (no path traversal from project-declared filenames).
- **Deliverable / output:** XML hardening + isolation enforcement + security tests.
- **Acceptance criteria / exit check:**
  - [ ] XXE is disabled/verified (tested with a payload).
  - [ ] Size/depth/entity limits are set and tested.
  - [ ] Subprocess parsers run under the P1.22 rule (recorded per parser).
  - [ ] Project code is never executed; project-declared paths are validated (tested).
- **Owner role:** Security + platform engineering (Rust)
- **Dependencies:** P1.21, P1.22, P2.03–P2.05
- **Verification method:** Run the security tests; review the hardening record.
- **Risks / failure modes:** An XXE payload exfiltrating local files; a subprocess parser with network access. Mitigation: the payload tests + the isolation rule.

## P2.28 — Build golden fixtures (Beremiz sample + Dantas corpus subset + vendor samples)

- **Objective:** Build the golden fixture set that every Phase 2 test and every later phase's import test runs against.
- **Trace:** system_design §16 Gate 1; system_design §11.4 (golden-trace rule — the analogous rule for fixtures: fixtures are versioned and immutable); context 05 (Dantas)
- **Inputs / prerequisites:** P2.02–P2.07, P2.22.
- **Steps:**
  1. Assemble the fixture set: (a) a Beremiz sample project (PLCopen XML + ST, from the Beremiz distribution or a project the team creates — record its provenance); (b) a Dantas corpus subset (from the P2.07 pinned release — record the record/DOI and the subset selection); (c) one vendor sample per supported vendor (P2.20 — record tool + version).
  2. Version and freeze the fixtures: each fixture has a version, a hash (P1.15 algorithm), and a provenance record; fixtures are immutable — a change creates a new version, never an edit.
  3. Define the fixture contract: what each fixture is expected to import (entities, edges, unsupported constructs, unresolved identities) — the expected import report per fixture, checked by tests.
  4. Store fixtures under `tests/fixtures/` (or the Phase 1 test-harness location, P1.28) with a README recording provenance, versions, and the expected reports.
- **Deliverable / output:** Golden fixture set + fixture README + expected-report tests.
- **Acceptance criteria / exit check:**
  - [ ] All three fixture kinds exist with provenance recorded.
  - [ ] Fixtures are versioned, hashed, and immutable (tested: a fixture edit is detected).
  - [ ] Expected import reports exist per fixture and are checked by tests.
  - [ ] The Dantas subset cites the pinned record/DOI (never v1.2.0).
- **Owner role:** Platform engineering (Rust)
- **Dependencies:** P2.02–P2.07, P2.22
- **Verification method:** Run the fixture tests; read the fixture README.
- **Risks / failure modes:** A fixture silently edited to make a test pass, hiding a real regression. Mitigation: fixture hashing + immutability.

## P2.29 — Define the Gate 1 exit criteria (comparable snapshots + supported subset + reports)

- **Objective:** State the Gate 1 exit criteria in testable form, so the gate review (P2.32) has something to check.
- **Trace:** system_design §16 Gate 1; Phase 1 P1.30 (Phase 0 gate re-check); Phase 0 P0.32
- **Inputs / prerequisites:** P2.01–P2.28.
- **Steps:**
  1. Write the Gate 1 criteria: (a) two revisions of the golden fixture import to comparable snapshots (P2.22); (b) the supported subset is defined and every out-of-subset construct is reported (P2.19–P2.20); (c) the §8.1 ten inputs are produced by the diff (P2.21); (d) fingerprints are deterministic (P2.08, P2.22); (e) the Dantas pin is correct (P2.07); (f) OQ-09's spike has an outcome (P2.13); (g) no parser version is pinned without a primary source (P2.03–P2.06).
  2. Record the gate's evidence list: the deliverable pack (P2.22), the fixture set (P2.28), the evaluation records (P2.03–P2.06), the vendor-subset tables (P2.20), and the test results.
  3. Record the fail conditions: any criterion unmet, any UNVERIFIED version pinned as fact, any silent skip found, or the Dantas pin wrong → the gate fails.
  4. State the Phase 3 entry condition: Phase 3 may start only after Gate 1 passes (or passes with recorded conditions).
- **Deliverable / output:** `29_gate1_criteria.md`: criteria, evidence list, fail conditions, Phase 3 entry condition.
- **Acceptance criteria / exit check:**
  - [ ] All seven criteria are stated in testable form.
  - [ ] The evidence list names the artefacts.
  - [ ] Fail conditions are stated.
  - [ ] The Phase 3 entry condition is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P2.01–P2.28
- **Verification method:** Comparison against §16 Gate 1 and the P2.01–P2.28 acceptance criteria.
- **Risks / failure modes:** A vague criterion ("import works") that passes without evidence. Mitigation: every criterion names its evidence.

## P2.30 — Audit the foundations (verify every trace cited in this phase exists)

- **Objective:** Verify that every foundation section this phase cites actually exists and says what the subtask claims.
- **Trace:** system_design §§1–20; main.md §§2–12; context 01–15; Phase 0 P0.29
- **Inputs / prerequisites:** P2.01–P2.29; the foundation documents.
- **Steps:**
  1. Check every trace in P2.01–P2.29 against the cited section (main.md § / system_design § / context file+section): the section exists, and the claim matches the section's text. Record the check in a table (subtask, trace, verified/not, note).
  2. Check the §8.1 ten inputs: the implementation doc (P2.21) lists the ten inputs exactly as §8.1 states them (not a paraphrase from memory).
  3. Check the §7.2 graph: the node types (P2.16) and relations (P2.17) match §7.2 exactly.
  4. Record any discrepancy as a finding with a correction — do not silently fix a subtask's trace.
- **Deliverable / output:** `30_foundations_audit.md`: trace-verification table + findings.
- **Acceptance criteria / exit check:**
  - [ ] Every trace in P2.01–P2.29 is checked and recorded.
  - [ ] The §8.1 ten inputs match §8.1 exactly.
  - [ ] The §7.2 node/relation lists match §7.2 exactly.
  - [ ] Discrepancies are recorded as findings with corrections.
- **Owner role:** Principal engineering (reviewer)
- **Dependencies:** P2.01–P2.29
- **Verification method:** Independent re-read of the cited sections against the table.
- **Risks / failure modes:** A subtask citing a section that does not exist (e.g. "main.md §1" — there is none) or misquoting §8.1. Mitigation: the audit is done by a reviewer, not the subtask author.

## P2.31 — Run the cut-off check (re-verify versions/dates against primary sources)

- **Objective:** Re-verify every version, date, and tool capability this phase acted on against its primary source at execution time, and record any change since the 28 Nov 2026 cut-off.
- **Trace:** Phase 0 P0.30; `RESEARCH.md` §7
- **Inputs / prerequisites:** P2.01–P2.30; `RESEARCH.md`.
- **Steps:**
  1. Re-verify each dated/versioned claim in `RESEARCH.md` §§1–6 against its primary source (RuSTy release, MatIEC repo, iec-checker releases, PLCverif, Dantas Zenodo, Beremiz release, Rust `plcopen` crate, Python `plcopen` PyPI, OpenPLC Runtime).
  2. Record any change since 28 Nov 2026 (new release, new version, changed status) and its consequence for the phase's decisions.
  3. Re-verify the NIST SP 800-82 Rev. 4 status if it is cited anywhere in this phase (comment period ended 30 Nov 2026 — re-check whether a final version exists).
  4. Record the check as a dated entry in `RESEARCH.md` §7 (or a new dated section).
- **Deliverable / output:** Cut-off check entry in `RESEARCH.md`.
- **Acceptance criteria / exit check:**
  - [ ] Every dated/versioned claim is re-verified or marked changed.
  - [ ] Changes since the cut-off are recorded with consequences.
  - [ ] The NIST Rev. 4 status is re-checked if cited.
  - [ ] The check is dated and signed by role.
- **Owner role:** Principal engineering
- **Dependencies:** P2.01–P2.30
- **Verification method:** Spot-check two re-verified claims against their primary sources.
- **Risks / failure modes:** A version pinned in November that was superseded by a breaking release in December. Mitigation: the re-verification is a gate item (P2.32).

## P2.32 — Hold the Phase 2 exit-gate review (human reviewers, evidence attached)

- **Objective:** Hold the Phase 2 exit-gate review against the P2.29 criteria, with the named human reviewers and the evidence attached.
- **Trace:** system_design §16 Gate 1; Phase 0 P0.32; Phase 1 P1.31
- **Inputs / prerequisites:** P2.01–P2.31; `29_gate1_criteria.md` (P2.29); `CHECKLIST.md`.
- **Steps:**
  1. Assemble the evidence pack: the Gate 1 deliverable pack (P2.22), fixture set (P2.28), evaluation records (P2.03–P2.06), vendor-subset tables (P2.20), test results, foundations audit (P2.30), cut-off check (P2.31).
  2. Hold the review with the named human reviewers (from the Phase 0/1 gate groups — record names + groups at the meeting; the ledger does not name reviewers).
  3. Record the outcome: Pass / Pass with conditions / Fail, with each P2.29 criterion marked met/unmet and the evidence linked. If the gate fails, record the blockers and the re-review condition.
  4. Record the build/test outputs as they are (or as "not verified" if not run — never as passed without evidence).
- **Deliverable / output:** `32_exit_gate_review.md`: outcome, per-criterion verdicts, evidence links, blockers.
- **Acceptance criteria / exit check:**
  - [ ] The evidence pack is assembled and linked.
  - [ ] Reviewers are named (names + groups).
  - [ ] Every P2.29 criterion has a verdict with evidence.
  - [ ] Build/test outputs are recorded as they are (or "not verified").
  - [ ] The outcome is recorded (Pass / Pass with conditions / Fail).
- **Owner role:** Principal engineering (gate chair)
- **Dependencies:** P2.01–P2.31
- **Verification method:** Read the review record; confirm every criterion has a verdict.
- **Risks / failure modes:** A gate passed on verbal assurance without evidence. Mitigation: the per-criterion evidence links are mandatory.

## P2.33 — Hand over to Phase 3 (change analysis)

- **Objective:** Hand over Phase 2's outputs to Phase 3 with the entry condition, the open items, and the exact artefacts Phase 3 consumes.
- **Trace:** system_design §16 (Gate 1 → Phase 3); Phase 0 P0.33; Phase 1 P1.32
- **Inputs / prerequisites:** P2.01–P2.32; Phase 1 handover (P1.32).
- **Steps:**
  1. List every Phase 2 deliverable Phase 3 consumes: the normalised model + provenance (P2.10, P2.12), identity resolution (P2.11), task config (P2.13), I/O mappings (P2.14), library/runtime versions (P2.15), the dependency graph (P2.16–P2.18), unsupported-construct reports (P2.19), vendor-subset tables (P2.20), the project-diff input (P2.21), comparable snapshots (P2.22), the import CLI (P2.23), SQLite persistence (P2.24), and the golden fixtures (P2.28).
  2. List the inherited open items: OQ-01 (language not frozen), OQ-07/OQ-19 (confidence semantics), OQ-09 (task-config spike outcome), the graphical-language gap (P2.04), any parser decision recorded as a dated recommendation rather than a decision (P2.03–P2.06).
  3. State the Phase 3 entry condition: Gate 1 passed (or passed with recorded conditions) per P2.32.
  4. Record the handover as `33_handover_pack.md` and confirm receipt by the Phase 3 lead (record the confirmation).
- **Deliverable / output:** `33_handover_pack.md`: deliverables list, inherited open items, entry condition, receipt confirmation.
- **Acceptance criteria / exit check:**
  - [ ] Every Phase 3-consumed deliverable is listed with its location.
  - [ ] Inherited open items are listed.
  - [ ] The Phase 3 entry condition is stated.
  - [ ] Receipt is confirmed by the Phase 3 lead.
- **Owner role:** Principal engineering
- **Dependencies:** P2.01–P2.32
- **Verification method:** Read the handover pack; confirm the Phase 3 lead's receipt.
- **Risks / failure modes:** Phase 3 starting on an un-gated Phase 2, or on deliverables it cannot find. Mitigation: the entry condition + the receipt confirmation.
