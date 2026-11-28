# Ledger — Phase 6: Evidence Pipeline

| Field | Value |
|---|---|
| Phase | Phase 6 — Evidence pipeline (Gate 4, system_design §16) |
| Foundation trace | system_design §11 (§11.1 manifest, §11.2 bundle, §11.3 trace, §11.4 comparisons), §13.2 (storage), §13.1 (integrations), §8.5 (result/scope semantics), §16 Gate 4, §18 ADR-008; main.md §6E, §7; context 10 |
| Status | Not started — planning ledger only; no code, no decisions recorded |
| Simulation status | Evidence describes runs against supported runtimes/test doubles only. Nothing in this phase authorises field control, production connectivity, or any safety/certification claim (system_design §12.3, §18 ADR-011/ADR-012) |
| Authority | `docs/foundations/system_design.md` (§§1–20) is canonical and wins on any conflict; `docs/foundations/main.md` second; `docs/context/` v5 (FINALIZED 28 Nov 2026, no fresh independent review — re-verify versioned claims before acting) is working context only. This ledger adds no product promises |
| Spelling | "license" (US spelling); "acknowledgement" (noun) |

## How to use this ledger

- Every subtask has an ID (`P6.01`…`P6.32`), a foundation trace, inputs, steps, a concrete deliverable, testable acceptance criteria, an owner role, dependencies, a verification method, and risks.
- No subtask is "done" until its acceptance criteria are evidenced in the deliverable it names. Verbal agreement is not evidence. All checkboxes are `- [ ]` (unchecked) at creation.
- Decisions that are OPEN in the foundations (hash algorithm OQ-25, manifest schema OQ-26, licence OQ-04) stay OPEN here. A subtask that needs one of them is a verification/decision spike, not a silent assumption.
- Cross-references: Phase 6 consumes Phase 4 (selection decision + scope) and Phase 5 (execution + traces) outputs. Do not duplicate Phase 4/5 subtasks; reference their IDs. Phase 7 consumes the P6 evidence bundle.
- **Sequencing (v2, M-03):** work in dependency order, not ID order — P6.13 needs P6.16 (numbered later).
- Hard rules carried into every subtask: conservative fallback everywhere; a partial run must never become an unqualified PASS (system_design §8.5); results are exactly `PASS` / `FAIL` / `INCONCLUSIVE` / `UNSUPPORTED` / `ERROR` / `CANCELLED`; no safety/certification claims; no "hashing proves correctness" claim; no golden-trace auto-update (§11.4).

## Subtask format

Each subtask uses checkboxes (`- [ ]`) for its acceptance criteria so progress is auditable. "Owner role" is a role, not a named person.

---

## P6.01 — Freeze the evidence-manifest field list from system_design §11.1

- **Objective:** Produce one authoritative manifest field list (the §11.1 minimum of 13 fields) that every run must populate, with no field dropped or renamed.
- **Foundation trace:** system_design §11.1; context 10 (Evidence manifest)
- **Inputs / prerequisites:** system_design §11.1; context 10.
- **Steps:**
  1. Reproduce the §11.1 table verbatim in substance: project hash, configuration hash, normalized model hash, toolchain identity, runtime identity, backend version, contract hash, test-suite hash, selection algorithm version, clock profile, random seed, execution trace, result.
  2. Record that the list is a minimum ("containing at least") — extra fields are permitted only if named, typed, and versioned with the manifest schema (P6.03).
  3. Record that the manifest is immutable for each run: if code or a test definition changes, that is a different evidence record.
  4. Record the result field's allowed values as the §8.5 vocabulary (see P6.16), not a free-text verdict.
- **Deliverable / output:** Manifest field list in `schemas/evidence/manifest.md` (or the phase evidence note), with the §11.1 table reproduced and the immutability rule stated.
- **Acceptance criteria / exit check:**
  - [ ] All 13 §11.1 fields appear with their §11.1 purposes, none dropped or renamed.
  - [ ] The "at least" (minimum) character of the list is stated.
  - [ ] The immutability rule is stated: a changed code/test definition is a different evidence record.
  - [ ] The result field references the §8.5 vocabulary, not free text.
- **Owner role:** Principal engineering
- **Dependencies:** None (first subtask).
- **Verification method:** Line-by-line comparison against system_design §11.1 and context 10.
- **Risks / failure modes:** A field silently omitted (e.g. clock profile) making two runs incomparable; a mutable manifest edited after the run. Mitigation: P6.03 schema marks all 13 fields required; P6.15 hashes the manifest file itself.

## P6.02 — Verification spike: name the hash algorithm (OQ-25) — do not assume one

- **Objective:** Resolve the open hash-algorithm question before any manifest, bundle, or index depends on a hash value.
- **Foundation trace:** system_design §11.1, §11.2, §13.2; context 10 (FLAG — §11 hash algorithm UNSPECIFIED); context 14 (OQ-25)
- **Inputs / prerequisites:** P6.01; context 10, context 14 OQ-25.
- **Steps:**
  1. Record that §11.1–§11.2 require "cryptographic hashes" but never name the algorithm; do not assume SHA-256 or any other algorithm in any schema, code sketch, or example.
  2. Evaluate candidate algorithms against the recorded requirements (collision resistance for artifact identification, availability in the Rust/Python toolchain, stable test-vector availability) and record the evaluation, not just the winner.
  3. Record the decision (algorithm + output encoding + exactly which byte stream is hashed for each field: file bytes vs canonical serialisation) as a proposed ADR update, or record it as still OPEN with owner, venue, and date if it cannot be decided in this phase.
  4. List every subtask blocked on the decision (P6.06, P6.15, P6.22, P6.25) and state that they proceed only on a recorded interim position, with the algorithm named in the manifest's toolchain identity.
- **Deliverable / output:** Hash-algorithm decision record (algorithm + output encoding + hashed byte stream per field) or open-status record with owner/venue/date.
- **Acceptance criteria / exit check:**
  - [ ] The UNSPECIFIED status is recorded with its sources (§11.1, §11.2, §13.2, OQ-25).
  - [ ] No Phase 6 artefact names a hash algorithm as decided unless this subtask's decision record does.
  - [ ] The decision record (or open status with owner/venue/date) names the algorithm, encoding, and hashed byte stream per field.
  - [ ] Blocked subtasks are listed explicitly.
- **Owner role:** Principal engineering
- **Dependencies:** P6.01
- **Verification method:** Grep Phase 6 artefacts for hash-algorithm names (SHA-256, BLAKE3, etc.) outside this subtask's decision record — zero hits unless decided here.
- **Risks / failure modes:** An algorithm assumed in an example and then baked into stored hashes; two components hashing different byte streams for the "same" field. Mitigation: the hashed-byte-stream rule is part of the decision, not an implementation detail.

## P6.03 — Define the evidence-manifest JSON Schema (OQ-26)

- **Objective:** Turn the §11.1 field list into a versioned, validatable JSON Schema so a malformed manifest fails validation instead of silently passing.
- **Foundation trace:** system_design §11.1, §13.2 (JSON Schema for specification validation); context 10 (OQ-26); context 14 (OQ-26)
- **Inputs / prerequisites:** P6.01, P6.02 (algorithm decision or recorded interim position, for the hash fields' format).
- **Steps:**
  1. Write a JSON Schema for `manifest.json` declaring `$schema` as `https://json-schema.org/draft/2020-12/schema` (JSON Schema 2020-12, current dialect — see RESEARCH.md §2, verified 28 Nov 2026).
  2. Make all 13 §11.1 fields required; type each field (hash fields as strings with the format/pattern from P6.02; result as an enum of the six §8.5 values; random seed as integer or explicit null with a stated meaning).
  3. Set `additionalProperties` deliberately (false, or a named extension object) and record the choice with its reason; do not leave it unspecified.
  4. Version the schema (`$id` with a version) and record the versioning policy: a schema change is a new version, old manifests keep their schema version in the manifest.
  5. Validate the §11.2 example bundle's manifest shape against the schema as a negative/positive test pair (one valid, one with a missing field that must fail).
- **Deliverable / output:** `schemas/evidence/manifest.schema.json` + a schema-version note.
- **Acceptance criteria / exit check:**
  - [ ] The schema declares draft 2020-12 and validates with a 2020-12 validator.
  - [ ] All 13 fields are required; result is the six-value enum; hash fields carry the P6.02 format.
  - [ ] The `additionalProperties` choice is stated with a reason.
  - [ ] A valid example passes and a missing-field example fails validation.
  - [ ] The schema version and versioning policy are recorded.
- **Owner role:** Platform engineering
- **Dependencies:** P6.01, P6.02
- **Verification method:** Run a JSON Schema 2020-12 validator over the positive and negative examples; inspect `$schema`/`$id`.
- **Risks / failure modes:** Draft-07 idioms (`items` as tuple, `definitions`) smuggled into a 2020-12 schema; a permissive schema that accepts a manifest with no result. Mitigation: validator run is the acceptance evidence, not a reading.

## P6.04 — Record the manifest immutability and versioning rule (ADR-008)

- **Objective:** Freeze the rule that tests and evidence are immutable and versioned, so no run's evidence can be edited into a better result.
- **Foundation trace:** system_design §18 ADR-008; §11.1; context 14 (ADR-008)
- **Inputs / prerequisites:** P6.01, P6.03.
- **Steps:**
  1. Record ADR-008 as PROPOSED (not accepted — context 14): tests and evidence are immutable and versioned, supporting reproducibility.
  2. State the operational rule: a manifest, once written, is never edited in place; a correction is a new run with a new run ID, linked to the superseded run.
  3. State the versioning rule for the test suite, contracts, and selection algorithm: each carries a version/hash in the manifest (P6.01 fields), so a manifest always names the exact definitions it ran.
  4. State the storage consequence: evidence files are written once (see P6.23); the SQLite index (P6.22) records, never rewrites, run outcomes.
- **Deliverable / output:** Immutability/versioning rule note referenced from the manifest schema and the bundle layout.
- **Acceptance criteria / exit check:**
  - [ ] ADR-008 is cited as PROPOSED, not accepted.
  - [ ] The no-in-place-edit rule and the supersede-by-new-run rule are stated.
  - [ ] Test-suite, contract, and selection-algorithm versioning in the manifest is stated.
  - [ ] The storage consequence for P6.22/P6.23 is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P6.01, P6.03
- **Verification method:** Inspect the rule note against §18 ADR-008 and §11.1; grep later subtasks for any in-place manifest edit — zero hits.
- **Risks / failure modes:** A "fix the manifest" workflow that rewrites history; a re-run that reuses a run ID. Mitigation: run IDs are unique per run (P6.05) and the index is append-only (P6.22).

## P6.05 — Freeze the evidence-bundle layout from system_design §11.2

- **Objective:** Freeze the `artifacts/run-<id>/` bundle layout exactly as §11.2 proposes it, so every consumer knows where each artifact lives.
- **Foundation trace:** system_design §11.2; context 10 (Evidence bundle structure)
- **Inputs / prerequisites:** P6.01–P6.04.
- **Steps:**
  1. Reproduce the §11.2 layout: `manifest.json`, `project-diff.json`, `impact-analysis.json`, `selection.json`, `tests/<test>.json`, `traces/execution-<n>.ndjson`, `assertions.json`, `test-results.junit.xml`, `report.html` under `artifacts/run-<id>/`.
  2. Define the run-ID rule: unique, monotonic or UUID-based, never reused; record the chosen scheme and why (do not invent a scheme without recording it).
  3. State which files are mandatory in every bundle and which are conditional (e.g. `project-diff.json` only for change-triggered runs) — and require the manifest to list exactly which files the bundle contains.
  4. Record that the layout is PROPOSED in §11.2 ("I would use a simple, exportable format"), not a frozen standard; changes require a recorded decision, not a quiet rename.
- **Deliverable / output:** Bundle-layout note + a bundle-template listing.
- **Acceptance criteria / exit check:**
  - [ ] All nine §11.2 entries appear in the layout with the same names/paths.
  - [ ] The run-ID uniqueness/non-reuse rule and scheme are stated.
  - [ ] Mandatory vs conditional files are listed; the manifest lists bundle contents.
  - [ ] The PROPOSED status of §11.2 is recorded.
- **Owner role:** Platform engineering
- **Dependencies:** P6.01–P6.04
- **Verification method:** Diff the layout note against §11.2; check a sample bundle tree matches it file for file.
- **Risks / failure modes:** A consumer hard-coding a path that a later phase renames; two runs sharing an ID and overwriting each other. Mitigation: layout changes need a decision; run IDs are checked unique at creation (P6.22).

## P6.06 — Define the project-diff artifact (`project-diff.json`)

- **Objective:** Specify the machine-readable project-diff artifact so the exact change a run tested is recoverable from the bundle alone.
- **Foundation trace:** system_design §11.2; §8.1 (change inputs), §8.2 (analysis pipeline steps 1–2); main.md §6B
- **Inputs / prerequisites:** P6.02 (hash algorithm for project/configuration hashes), P6.05; P2.09, P2.10, P2.22 (project snapshots, normalized model) — referenced, not rebuilt here.
- **Steps:**
  1. Define `project-diff.json` fields: baseline project hash, candidate project hash, configuration hash, normalized-model hash, toolchain identity, and the structured change set (changed program units, variables, data types, function-block instances, task configuration, I/O mappings, library/runtime versions — the §8.1 input list, each marked changed/unchanged/unresolvable).
  2. Require every changed item to carry source provenance (file/element identity from the normalized model) so the diff is explainable, not just a hash pair.
  3. Require unresolvable items to be listed explicitly as unresolvable (never silently dropped) — an unresolvable item is a conservative-expansion trigger for selection (Phase 4), recorded here as evidence.
  4. Validate the artifact against its JSON Schema (P6.24) in the bundle-completeness check (P6.31).
- **Deliverable / output:** `project-diff.json` schema + an example for a one-function-block change.
- **Acceptance criteria / exit check:**
  - [ ] All §8.1 change-input classes are representable as changed/unchanged/unresolvable.
  - [ ] Every changed item carries source provenance.
  - [ ] Unresolvable items are listed, never dropped.
  - [ ] The example validates against the schema.
- **Owner role:** Platform engineering
- **Dependencies:** P6.02, P6.05; P2.09, P2.10, P2.22
- **Verification method:** Schema validation of the example; trace each §8.1 class to a field.
- **Risks / failure modes:** A diff that records only hashes (unexplainable); a silently dropped unresolvable mapping that later justifies an unsafe selection. Mitigation: provenance + explicit unresolvable list are required fields.

## P6.07 — Define the impact-analysis artifact (`impact-analysis.json`)

- **Objective:** Specify the machine-readable impact-analysis artifact so the selection reasoning in `selection.json` is auditable from the bundle.
- **Foundation trace:** system_design §11.2; §8.2 (pipeline steps 3–7), §7.2–§7.3 (dependency graph, closure); main.md §6B
- **Inputs / prerequisites:** P6.05, P6.06; P3.04, P3.14, P3.18, P3.20 (dependency graph, impact closure, contract mapping, completeness — Phase 3 outputs, not Phase 4) — referenced, not rebuilt here.
- **Steps:**
  1. Define fields: affected symbols/program units, dependency-closure edges followed (data, control, task, I/O), contracts potentially affected (§8.2 step 5), completeness evaluation (§8.2 step 7: supported vs unsupported, with the unsupported list), and the analysis version.
  2. Require the artifact to record the completeness verdict explicitly: analysis complete-and-supported, or incomplete — with the reason — so P6.08 can never claim a qualified selection from an incomplete analysis.
  3. Require the artifact to cite the dependency-graph version and the normalized-model hash it was computed from.
  4. Validate against its JSON Schema (P6.24).
- **Deliverable / output:** `impact-analysis.json` schema + example.
- **Acceptance criteria / exit check:**
  - [ ] Closure edges, affected units, affected contracts, and the completeness verdict are all present.
  - [ ] The completeness verdict is explicit (complete-and-supported vs incomplete + reason).
  - [ ] Graph version and normalized-model hash are cited.
  - [ ] The example validates against the schema.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05, P6.06; P3.04, P3.14, P3.18, P3.20
- **Verification method:** Schema validation; trace each §8.2 step 3–7 output to a field.
- **Risks / failure modes:** An impact file that lists selected tests but not why; an incomplete analysis presented as complete. Mitigation: the completeness verdict is a required enum, and P6.08 cross-checks it.

## P6.08 — Define the selection artifact (`selection.json`) with the §8.5 scope block

- **Objective:** Specify `selection.json` so it always carries the executed/available/omitted counts and the selection reason — the data that stops a partial run becoming an unqualified PASS.
- **Foundation trace:** system_design §11.2; §8.5 (scope block), §8.3 (selection modes), §8.4 (fallback conditions); context 10 (CI result/scope semantics)
- **Inputs / prerequisites:** P6.05, P6.07; P3.21, P3.22 (selection modes, fallback — Phase 3 outputs, not Phase 4).
- **Steps:**
  1. Define fields: mode (`FULL` / `CONSERVATIVE_IMPACT` / `PRIORITIZED_FULL`, §8.3), selection algorithm version, and the §8.5 scope block verbatim in substance: `type` (full | impacted | prioritized-full), `executed_tests`, `available_tests`, `omitted_tests`, `selection_reason`.
  2. Require `omitted_tests` to list the omitted test IDs (not just a count) with a per-test reason (dependency-closure exclusion, or fallback override).
  3. Require a fallback flag: whether the run fell back to the full suite under §8.4, and which fallback condition triggered it.
  4. Cross-check rule: if P6.07 says analysis incomplete, `selection.json` must record mode `FULL` (or the run result must be INCONCLUSIVE/UNSUPPORTED, P6.16) — a `CONSERVATIVE_IMPACT` selection from an incomplete analysis is a schema-level error, caught by the bundle check (P6.31).
  5. Validate against its JSON Schema (P6.24).
- **Deliverable / output:** `selection.json` schema + example (impacted run: 18 executed / 42 available / 24 omitted, as in §8.5).
- **Acceptance criteria / exit check:**
  - [ ] Mode enum is exactly the three §8.3 modes.
  - [ ] The §8.5 scope block is present with all five fields.
  - [ ] Omitted tests are listed by ID with per-test reasons, not just counted.
  - [ ] The fallback flag + triggering §8.4 condition are recorded when applicable.
  - [ ] The incomplete-analysis → FULL cross-check rule is stated and enforced by P6.31.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05, P6.07; P3.21, P3.22
- **Verification method:** Schema validation of the §8.5 example (18/42/24); negative test: an impacted selection paired with an incomplete impact file must fail the bundle check.
- **Risks / failure modes:** Counts without IDs (omissions unauditable); a partial scope reported as full. Mitigation: omitted-test IDs and the cross-check are required, not advisory.

## P6.09 — Define the per-test result files (`tests/<test>.json`)

- **Objective:** Specify one machine-readable result file per executed test, so a single test's verdict is inspectable without re-running anything.
- **Foundation trace:** system_design §11.2; §9.3 (test scenario format); §8.5
- **Inputs / prerequisites:** P6.05, P6.08; P4.11, P4.22 (test-scenario format, versioned test catalog).
- **Steps:**
  1. Define fields: test ID (matching the versioned test catalog), contract ID + version, backend + runtime identity, clock domain + runtime profile (§9.4), stimulus applied, assertions evaluated with per-assertion outcomes, result (same six-value vocabulary, P6.16), and trace-file reference.
  2. Require the file name to be the test ID (sanitised deterministically) so `selection.json`'s executed list and the `tests/` directory agree by construction.
  3. Require non-executed tests to have NO file in `tests/` (absence = not executed); the omitted list lives only in `selection.json` (P6.08).
  4. Validate against its JSON Schema (P6.24).
- **Deliverable / output:** Per-test result schema + example.
- **Acceptance criteria / exit check:**
  - [ ] All fields in step 1 are present; result uses the six-value vocabulary.
  - [ ] File name derives deterministically from the test ID.
  - [ ] The executed-list vs `tests/` directory agreement rule is stated.
  - [ ] The example validates against the schema.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05, P6.08; P4.11, P4.22
- **Verification method:** Schema validation; directory-listing cross-check against `selection.json` on a sample bundle.
- **Risks / failure modes:** A result file for a test that was never executed; a verdict recorded without its assertions. Mitigation: the agreement rule is checked by P6.31; assertions are required fields.

## P6.10 — Define the execution-trace format (`traces/execution-<n>.ndjson`)

- **Objective:** Freeze the NDJSON trace-event format from §11.3 so traces are ordered, timestamped, and replayable.
- **Foundation trace:** system_design §11.3; §9.4 (clock domains); context 10 (Execution trace)
- **Inputs / prerequisites:** P6.05; P5.24, P5.25 (trace collection, timestamp/cycle provenance).
- **Steps:**
  1. Define the trace-event fields from the §11.3 example: `sequence`, `clock_domain`, `cycle`, `timestamp_monotonic_ns`, `source`, `signal`, `old_value`, `new_value`, `event_type` — and state that this is a proposed schema example in §11.3, so field additions need a recorded decision.
  2. Fix the framing: one JSON value per line, UTF-8, `\n` terminator (NDJSON/JSON Lines — see RESEARCH.md §3; community specification, not a formal standard — label it as such).
  3. Require strictly increasing `sequence` per trace file, and require `clock_domain` to be one of `plc_cycles` / `monotonic_time` (with `simulation_time` only when Phase 8 adds it — not here).
  4. Require every event to carry its source (e.g. `main_plc`) and require value-change events to carry both old and new values.
  5. Validate each line against the trace-event JSON Schema (P6.24) in the bundle check.
- **Deliverable / output:** Trace-event schema + a sample `execution-0001.ndjson` fragment.
- **Acceptance criteria / exit check:**
  - [ ] All nine §11.3 example fields are in the schema.
  - [ ] NDJSON framing (UTF-8, one value per line, `\n`) is stated, with its community-spec status labelled.
  - [ ] Monotonic `sequence` and the two clock domains are enforced.
  - [ ] Source + old/new values are required for value-change events.
  - [ ] The sample validates line by line.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05; P5.24, P5.25
- **Verification method:** Line-by-line JSON Schema validation of the sample; sequence-monotonicity check.
- **Risks / failure modes:** Out-of-order or duplicate-sequence traces presented as ordered evidence; a trace with no clock domain interpreted as wall-clock. Mitigation: sequence + clock-domain are required and checked.

## P6.11 — Freeze the trace-provenance rule: no fabricated cycle precision

- **Objective:** Prevent the evidence pipeline from inventing timing precision the backend never provided.
- **Foundation trace:** system_design §11.3; §9.4; context 10 (Execution trace)
- **Inputs / prerequisites:** P6.10; P5.02 (backend capability declarations, §10.1 `trace_collection`).
- **Steps:**
  1. State the §11.3 rule verbatim in substance: the actual timestamp and cycle values must come from the execution backend; Workcell CI must not fabricate cycle precision by sampling an external interface periodically.
  2. Require every trace file to record its timing provenance: which backend supplied `cycle`/`timestamp_monotonic_ns`, and the backend's declared timing capability.
  3. Define the failure mode: if the backend cannot supply cycle/timestamp values for a required assertion, the affected test result is `INCONCLUSIVE` or `UNSUPPORTED` (P6.16), never a pass on sampled approximations.
  4. Require the bundle check (P6.31) to verify that trace timestamps are backend-sourced (provenance field present) before the bundle can be reported complete.
- **Deliverable / output:** Trace-provenance rule note, referenced from the trace schema.
- **Acceptance criteria / exit check:**
  - [ ] The no-fabrication rule is stated with its §11.3 source.
  - [ ] Timing provenance (backend + capability) is a required trace-file field.
  - [ ] Missing backend timing maps to INCONCLUSIVE/UNSUPPORTED, never PASS.
  - [ ] The bundle check enforces the provenance field.
- **Owner role:** Principal engineering
- **Dependencies:** P6.10; P5.02
- **Verification method:** Inspect the rule note; negative test: a trace without provenance fails the bundle check.
- **Risks / failure modes:** Periodic sampling presented as cycle-accurate evidence; a timing assertion "passing" on invented timestamps. Mitigation: provenance is required and the failure mode is a non-pass result.

## P6.12 — Define the assertions artifact (`assertions.json`)

- **Objective:** Specify a single machine-readable record of every assertion evaluated in the run, independent of the human-readable report.
- **Foundation trace:** system_design §11.2; §11.4 (requirement assertion); §5.5 (temporal operators)
- **Inputs / prerequisites:** P6.05, P6.09; P4.05, P4.14, P4.18 (contract properties, test expectations, §5.5 temporal operators).
- **Steps:**
  1. Define fields per assertion: assertion ID, source (contract property ID or test expectation), type (invariant / bounded_response / forbidden / sequence / stable_for / rising_edge — the §5.5 operators), clock domain, expected vs observed values, outcome (satisfied / violated / not-evaluable), and the trace-event sequences that evidence it.
  2. Require `not-evaluable` (backend could not supply the needed evidence) to be distinct from `satisfied` and to force the owning test to INCONCLUSIVE/UNSUPPORTED, never PASS.
  3. Require the assertions file to agree with the per-test files (P6.09): every per-test assertion appears here exactly once, and vice versa — checked by P6.31.
  4. Validate against its JSON Schema (P6.24).
- **Deliverable / output:** `assertions.json` schema + example.
- **Acceptance criteria / exit check:**
  - [ ] All fields in step 1 are present; operator types are the §5.5 set.
  - [ ] `not-evaluable` is distinct from satisfied and forces a non-pass test result.
  - [ ] The agreement rule with per-test files is stated and checked by P6.31.
  - [ ] The example validates against the schema.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05, P6.09; P4.05, P4.14, P4.18
- **Verification method:** Schema validation; cross-check assertions file vs per-test files on a sample bundle.
- **Risks / failure modes:** An assertion evaluated nowhere but reported as passed; a violated assertion hidden by aggregation. Mitigation: one-record-per-assertion with an explicit outcome, cross-checked both ways.

## P6.13 — Define the JUnit XML export (`test-results.junit.xml`)

- **Objective:** Specify a JUnit XML export that established CI systems can consume, without inventing a schema Workcell CI does not own.
- **Foundation trace:** system_design §11.2; main.md §7 (evidence: JSON, JUnit XML, HTML); system_design §3.3 (JUnit reporting is existing capability, not a differentiator)
- **Inputs / prerequisites:** P6.05, P6.09, P6.16 (result mapping).
- **Steps:**
  1. Target the widely used Jenkins/Surefire `<testsuites>/<testsuite>/<testcase>` shape (see RESEARCH.md §1): `testsuite` with `name`/`tests` counts, `testcase` with `classname`/`name`/`time`, and `failure`/`error`/`skipped` children.
  2. Record explicitly that JUnit XML has no single official XSD owned by a standards body — the Jenkins/Surefire shape is a de-facto convention (RESEARCH.md §1). Do not claim conformance to an official JUnit schema.
  3. Define the mapping from the six §8.5 results to JUnit children: FAIL → `failure`; ERROR → `error`; INCONCLUSIVE/UNSUPPORTED/CANCELLED → `skipped` with a message naming the Workcell CI result (never silently mapped to pass); PASS → no child element.
  4. Require the JUnit counts to agree with `selection.json` executed counts and the per-test files (checked by P6.31); a disagreement is a bundle error, not a rounding difference.
  5. Require the JUnit file to carry the run ID and scope (full/impacted/prioritized-full) in `properties`, so a CI consumer cannot mistake a partial run for a full one.
- **Deliverable / output:** JUnit export mapping note + a sample `test-results.junit.xml`.
- **Acceptance criteria / exit check:**
  - [ ] The Jenkins/Surefire shape is used and its de-facto (non-official-schema) status is stated.
  - [ ] The six-result mapping is defined, with non-pass results never mapped to a bare pass.
  - [ ] JUnit counts agree with `selection.json` and per-test files.
  - [ ] Run ID + scope are in `properties`.
  - [ ] The sample parses as well-formed XML and matches the mapping.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05, P6.09, P6.16
- **Sequencing (v2, M-03):** complete P6.16 before this subtask (the result mapping is numbered later); work in dependency order, not ID order.
- **Verification method:** XML well-formedness parse; count cross-check against `selection.json` on a sample bundle.
- **Risks / failure modes:** A CI dashboard showing green for a partial run because INCONCLUSIVE was mapped to pass; a JUnit file whose counts disagree with the manifest. Mitigation: the mapping and the count cross-check are required.

## P6.14 — Define the human-readable report (`report.html`)

- **Objective:** Specify the HTML report so an engineer can read a run without re-running it — and so the HTML can never contradict the machine-readable files.
- **Foundation trace:** system_design §11.2; main.md §7; §8.5
- **Inputs / prerequisites:** P6.05–P6.13.
- **Steps:**
  1. Define the report sections: run identity (run ID, project/configuration hashes, runtime, backend, selection algorithm version), result + scope block (§8.5, with executed/available/omitted counts), selected vs skipped tests with reasons, per-test outcomes, failed assertions with trace references, and the three §11.4 comparisons (P6.18–P6.21) in summary form.
  2. State the precedence rule: the machine-readable files (manifest, selection, per-test files, assertions) are authoritative; the HTML is a rendering. Any disagreement is a bundle error (P6.31), resolved in favour of the machine files.
  3. Require the report to show the scope prominently (not in a footnote): a partial run's heading must carry its scope, so a screenshot cannot be mistaken for a full-suite pass.
  4. Require the report to state the safety boundary in one line: results are engineering verification evidence, not a safety or compliance claim (§12.3).
  5. Generate the sample report from a sample bundle's machine files (not hand-written) to prove the rendering path.
- **Deliverable / output:** HTML report template/section list + a sample `report.html` generated from a sample bundle.
- **Acceptance criteria / exit check:**
  - [ ] All sections in step 1 are present.
  - [ ] The machine-files-are-authoritative precedence rule is stated.
  - [ ] Scope is prominent in the heading for partial runs.
  - [ ] The one-line safety-boundary statement is present.
  - [ ] The sample report was generated from machine files, not hand-written.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05–P6.13
- **Verification method:** Generate the sample from machine files; diff report figures against manifest/selection/assertions.
- **Risks / failure modes:** A polished HTML report that disagrees with the JUnit file; a partial run presented as a full pass in a screenshot. Mitigation: precedence rule + prominent scope + generation from machine files.

## P6.15 — Specify artifact hashing and the hash manifest (no chain-of-custody claim)

- **Objective:** Specify how every generated artifact is hashed and recorded, and state exactly what hashing does and does not prove.
- **Foundation trace:** system_design §11.2; §13.2 (content hashes); §11.1; context 10 (FLAG — hash algorithm UNSPECIFIED)
- **Inputs / prerequisites:** P6.02 (algorithm), P6.05.
- **Steps:**
  1. Require a hash entry for every file in the bundle (name, algorithm from P6.02, hex digest), recorded in the manifest or a `hashes.json` listed in the manifest — and require the manifest's own hash to be recorded in the SQLite index (P6.22), since a file cannot hash itself.
  2. State the §11.2 rule verbatim in substance: include cryptographic hashes of generated artifacts, but do not claim that hashing alone proves correctness or provides a digitally signed chain of custody.
  3. Define the verification procedure: re-hash the bundle, compare with the recorded digests, and report any mismatch as a bundle-integrity ERROR (P6.16), not as a test failure.
  4. Record that hashing is identification (exact-input/output matching), not signing: no signature, no certificate, no custody claim is made by this phase.
- **Deliverable / output:** Hashing procedure note + hash-manifest format.
- **Acceptance criteria / exit check:**
  - [ ] Every bundle file has a recorded digest; the manifest's digest lives in the index.
  - [ ] The §11.2 no-correctness/no-custody rule is stated.
  - [ ] The re-hash verification procedure and its ERROR outcome are defined.
  - [ ] No signature/custody claim appears in any Phase 6 artefact.
- **Owner role:** Platform engineering + security
- **Dependencies:** P6.02, P6.05
- **Verification method:** Re-hash a sample bundle and compare; grep Phase 6 artefacts for "chain of custody"/"signed"/"proves correctness" claims — zero hits except the prohibition itself.
- **Risks / failure modes:** A hash presented as proof the tests were correct; a tampered artifact passing as original. Mitigation: the prohibition is in the procedure, and re-hashing is a bundle-check step.

## P6.16 — Freeze the result vocabulary and its CI meaning (PASS/FAIL/INCONCLUSIVE/UNSUPPORTED/ERROR/CANCELLED)

- **Objective:** Freeze the six §8.5 results and the rule that each carries a scope, so no consumer can read a bare PASS.
- **Foundation trace:** system_design §8.5; §11.1 (result field); context 07 (scope/result semantics)
- **Inputs / prerequisites:** P6.01, P6.08.
- **Steps:**
  1. Reproduce the §8.5 table: PASS (the declared full test suite passed); FAIL (at least one executed assertion failed); INCONCLUSIVE (required evidence or semantic information is insufficient); UNSUPPORTED (project contains functionality outside the declared support profile); ERROR (test infrastructure or execution failed); CANCELLED (run was cancelled).
  2. State the §8.5 scope rule: additionally, each result carries a scope (`full` | `impacted` | `prioritized-full`, with executed/available/omitted counts and selection reason) — see P6.08.
  3. State the headline rule: a partial test execution can pass its selected tests without establishing that every requirement remains verified; it must never be converted into an unqualified overall PASS.
  4. Define the per-test vs per-run distinction: a per-test PASS is a statement about that test only; the run result is computed from all executed tests plus scope (P6.17).
  5. Record that PASS is only available when scope type is `full` (or when the run's declared scope is explicitly carried with it — never bare).
- **Deliverable / output:** Result-vocabulary note, referenced from the manifest schema, the JUnit mapping, and the CI integration.
- **Acceptance criteria / exit check:**
  - [ ] All six results appear with their §8.5 meanings.
  - [ ] The scope-carrying rule is stated.
  - [ ] The no-unqualified-PASS rule is stated.
  - [ ] The per-test vs per-run distinction is stated.
  - [ ] PASS-without-scope is prohibited in every Phase 6 artefact.
- **Owner role:** Principal engineering
- **Dependencies:** P6.01, P6.08
- **Verification method:** Comparison against §8.5; grep Phase 6 artefacts for a bare "PASS" without scope — zero hits outside the definition itself.
- **Risks / failure modes:** A dashboard, email, or badge showing PASS for an impacted run; an UNSUPPORTED project reported as a failure of the tests rather than of support. Mitigation: the vocabulary + scope rule is enforced in P6.13, P6.14, P6.26–P6.28.

## P6.17 — Define run-result computation from per-test results + scope

- **Objective:** Specify deterministically how a run result is computed, so two implementations agree on the same bundle.
- **Foundation trace:** system_design §8.5; §11.1; §15.4 (no false PASS when execution or analysis is incomplete)
- **Inputs / prerequisites:** P6.09, P6.12, P6.16.
- **Steps:**
  1. Define the computation order: (a) if the run was cancelled → CANCELLED; (b) else if infrastructure/execution failed → ERROR; (c) else if any executed assertion failed → FAIL; (d) else if any required evidence is missing or any test is INCONCLUSIVE/UNSUPPORTED → INCONCLUSIVE or UNSUPPORTED (whichever the cause dictates; record the cause); (e) else if scope is `full` → PASS; (f) else (scope impacted/prioritized-full, all executed tests passed) → report as PASS-with-scope (impacted/prioritized-full), never bare PASS.
  2. Require the computation to be recorded in the manifest (result + scope + the deciding cause) so it is reproducible from the bundle alone.
  3. Require the §15.4 rule: no false PASS when execution or analysis is incomplete — an incomplete analysis forces INCONCLUSIVE (or FULL fallback + re-run), never a pass.
  4. Test the computation against a decision table covering all six outcomes, including the D_M-style edge where the full suite detects nothing (see Phase 8, P8.19 — do not compute a retention ratio here).
- **Deliverable / output:** Run-result decision table + computation note.
- **Acceptance criteria / exit check:**
  - [ ] The six-branch computation in step 1 is fully specified, with no branch left to judgement.
  - [ ] The deciding cause is recorded in the manifest.
  - [ ] The no-false-PASS rule is stated and linked to §15.4.
  - [ ] The decision table covers all six outcomes and passes review.
- **Owner role:** Principal engineering
- **Dependencies:** P6.09, P6.12, P6.16
- **Verification method:** Walk the decision table against §8.5/§15.4; apply it to three sample bundles (full pass, impacted pass, incomplete analysis) and check the outputs.
- **Risks / failure modes:** An implementer inventing a seventh outcome or a priority order that lets FAIL lose to INCONCLUSIVE. Mitigation: the order is specified and table-tested.

## P6.18 — Implement the requirement-assertion comparison (§11.4 #1)

- **Objective:** Specify how a run checks execution against independently specified behaviour, not against the code under test.
- **Foundation trace:** system_design §11.4 (comparison 1); §9.1 (contract properties); context 10 (Three comparisons)
- **Inputs / prerequisites:** P6.12; P4.05, P4.14, P4.18 (contract properties, test expectations, §5.5 operators).
- **Steps:**
  1. Define the comparison: for each contract property / test expectation, evaluate the trace + assertions against the independently specified behaviour (contract version recorded in the manifest, P6.01).
  2. Require the comparison to cite the contract hash and test-suite hash it evaluated against, so a changed contract is visible as a different comparison.
  3. Prohibit deriving expected behaviour from the code under test (context 08: `test-catalog` must-not) — expected behaviour comes only from the contract/test specification.
  4. Record the outcome per assertion in `assertions.json` (P6.12) and summarise it in `report.html` (P6.14).
- **Deliverable / output:** Requirement-assertion comparison procedure.
- **Acceptance criteria / exit check:**
  - [ ] The comparison is defined against contract/test specs, with hashes cited.
  - [ ] Deriving expectations from the code under test is prohibited.
  - [ ] Outcomes land in `assertions.json` per assertion.
  - [ ] The procedure names the contract/test versions it applies to.
- **Owner role:** Platform engineering
- **Dependencies:** P6.12; P4.05, P4.14, P4.18
- **Verification method:** Trace the procedure to §11.4 comparison 1; check a sample bundle's assertions cite contract/test hashes.
- **Risks / failure modes:** A test that "passes" because it asserts what the code happens to do; a contract change invisible in the evidence. Mitigation: independent-specification rule + hash citation.

## P6.19 — Implement the regression comparison (§11.4 #2)

- **Objective:** Specify how a run detects whether a change altered previously observed behaviour, against a named baseline.
- **Foundation trace:** system_design §11.4 (comparison 2); §15.3 (baseline/revision pairs); context 10
- **Inputs / prerequisites:** P6.10, P6.12; P2.09, P2.22 (snapshots for baseline identification — Phase 2 outputs; no Phase 1 subtask produces snapshots).
- **Steps:**
  1. Define the comparison: execute the selected suite against the candidate revision, then compare observed traces/assertions with the baseline run's recorded behaviour for the same tests, same backend, same runtime profile.
  2. Require the baseline to be named by run ID + manifest hash in the new run's manifest (or in `selection.json`), so the comparison is reproducible.
  3. Require differences to be listed per test/per assertion (changed, added, removed, unchanged) — a bare "differs" verdict is insufficient.
  4. State that a difference is a finding to be explained (P6.21), not an automatic failure or an automatic pass — the requirement assertion (P6.18) decides pass/fail; this comparison decides what changed.
- **Deliverable / output:** Regression-comparison procedure.
- **Acceptance criteria / exit check:**
  - [ ] The baseline is named by run ID + manifest hash.
  - [ ] Same tests/backend/profile is required for comparability; deviations are recorded.
  - [ ] Differences are listed per test/per assertion.
  - [ ] The finding-vs-verdict distinction is stated.
- **Owner role:** Platform engineering
- **Dependencies:** P6.10, P6.12; P2.09, P2.22
- **Verification method:** Apply the procedure to a sample baseline/candidate pair; check the difference list is per-assertion.
- **Risks / failure modes:** Comparing runs from different backends as if equivalent; a changed behaviour hidden in an aggregate diff. Mitigation: baseline naming + per-assertion listing + comparability rule.

## P6.20 — Implement the diagnostic comparison (§11.4 #3)

- **Objective:** Specify how a run explains a behaviour change in terms of events and program elements.
- **Foundation trace:** system_design §11.4 (comparison 3); §8.2 (impact closure); context 10
- **Inputs / prerequisites:** P6.07, P6.10, P6.19.
- **Steps:**
  1. Define the comparison: for each behaviour difference found by P6.19, link it to the trace events that evidence it and to the program elements in the impact closure (P6.07) that could explain it.
  2. Require the explanation to distinguish three cases: explained by a known change in `project-diff.json`; explained by a test/contract/environment change; unexplained (recorded as unexplained, never filled in by speculation).
  3. Require unexplained differences to be flagged in the report and to prevent a bare PASS (the run result follows P6.17 — an unexplained difference in a changed behaviour is INCONCLUSIVE until an engineer dispositions it).
  4. Record the diagnostic output in the bundle (in `assertions.json` notes or a `diagnostics.json` listed in the manifest).
- **Deliverable / output:** Diagnostic-comparison procedure.
- **Acceptance criteria / exit check:**
  - [ ] Each difference links to trace events + program elements.
  - [ ] The three explanation cases (known change / test-env change / unexplained) are distinguished.
  - [ ] Unexplained differences block a bare PASS.
  - [ ] Diagnostic output has a named home in the bundle.
- **Owner role:** Platform engineering
- **Dependencies:** P6.07, P6.10, P6.19
- **Verification method:** Apply to a sample changed-behaviour case; check the unexplained case blocks PASS per P6.17.
- **Risks / failure modes:** A plausible-sounding but invented explanation for a difference; an unexplained change waved through. Mitigation: the three-case rule + PASS block.

## P6.21 — Freeze the golden-trace rule: no automatic baseline update

- **Objective:** Freeze the rule that a baseline is never updated merely because a new execution differs from it.
- **Foundation trace:** system_design §11.4 (golden-trace rule); context 10
- **Inputs / prerequisites:** P6.19, P6.20.
- **Steps:**
  1. State the §11.4 rule with its example: if a revised PLC program no longer generates a `RobotLoadPermit` signal, the golden trace must not be updated simply because the new execution differs — that behaviour requires an explicit engineering decision.
  2. Define the baseline-update procedure: an engineer records a decision (who, when, why, which contract/test change justifies it) and the new baseline is a new named baseline version, with the old one retained.
  3. Prohibit any automated step (CI job, script, or tool default) from updating a baseline; the bundle check (P6.31) verifies no baseline file was written by the run itself.
  4. Require the regression comparison (P6.19) to fail loudly (ERROR/INCONCLUSIVE) if its baseline is missing, rather than silently creating one.
- **Deliverable / output:** Golden-trace rule note + baseline-update procedure.
- **Acceptance criteria / exit check:**
  - [ ] The §11.4 rule + `RobotLoadPermit` example are reproduced.
  - [ ] The explicit-decision baseline-update procedure is defined (who/when/why, new version, old retained).
  - [ ] Automated baseline update is prohibited.
  - [ ] A missing baseline produces ERROR/INCONCLUSIVE, never a silent new baseline.
- **Owner role:** Principal engineering
- **Dependencies:** P6.19, P6.20
- **Verification method:** Inspect the rule note against §11.4; negative test: a run with a missing baseline must not create one.
- **Risks / failure modes:** A CI job that "fixes" the baseline on every red run, hiding regressions permanently. Mitigation: prohibition + missing-baseline failure + old-baseline retention.

## P6.22 — Define the SQLite run index (§13.2: metadata and run indexes only)

- **Objective:** Specify the local SQLite index so runs are findable and comparable without making SQLite the evidence store.
- **Foundation trace:** system_design §13.2; §11.1; context 10 (Storage)
- **Inputs / prerequisites:** P6.01, P6.05, P6.15.
- **Steps:**
  1. Define the index tables: runs (run ID, timestamps, result + scope, manifest hash, project/configuration/normalized-model/contract/test-suite hashes, toolchain/runtime/backend versions, selection algorithm version, clock profile, seed), artifacts (run ID, file path, hash), and baselines (baseline name/version, run ID, manifest hash).
  2. State the §13.2 boundary: SQLite holds local project metadata and run indexes only; the filesystem holds immutable source snapshots and evidence (P6.23). The index never stores trace payloads or full test definitions.
  3. Require the index to be append-only for run outcomes: a run row is inserted once and never updated (corrections are new runs, P6.04); index rebuild from bundles must reproduce the same rows.
  4. Record the SQLite version to verify at build time (RESEARCH.md §4: 3.54.1, 2026-10-16, per context 10 — re-verify, versions move) and the file-format facts (single-file SQLite 3 format, `SQLite format 3` header).
  5. Define the query contract: list runs by project hash, by result+scope, by baseline — the minimum queries the CI and report steps need.
- **Deliverable / output:** SQLite index schema + query contract.
- **Acceptance criteria / exit check:**
  - [ ] All three tables are defined with the manifest fields they index.
  - [ ] The SQLite-only-metadata boundary is stated; no trace payloads in the index.
  - [ ] Append-only run rows + rebuild-reproduces-rows are stated.
  - [ ] The SQLite version is recorded as re-verify-at-build-time, not pinned from memory.
  - [ ] The minimum query contract is defined.
- **Owner role:** Platform engineering
- **Dependencies:** P6.01, P6.05, P6.15
- **Verification method:** Schema review against §13.2; rebuild test: delete the index, rebuild from bundles, diff rows.
- **Risks / failure modes:** The index drifting from the bundles (edited rows); trace data bloating the index. Mitigation: append-only + rebuild check + the boundary rule.

## P6.23 — Define filesystem storage for immutable snapshots and evidence (§13.2)

- **Objective:** Specify the on-disk layout for immutable source snapshots and evidence bundles, with no server or central database.
- **Foundation trace:** system_design §13.2; §12.1 (local-first deployment); context 10
- **Inputs / prerequisites:** P6.05, P6.22.
- **Steps:**
  1. Define the layout: `snapshots/<project-hash>/` for immutable source snapshots, `artifacts/run-<id>/` for evidence bundles (P6.05), each addressed by content hash.
  2. State the immutability rule: snapshot and bundle files are written once and never modified; filesystem permissions should enforce read-only after write where the OS supports it (record as a SHOULD with its platform limit, not a guarantee).
  3. State the §13.2 PostgreSQL rule: PostgreSQL is unnecessary initially; only introduce a server/central database when multiple engineers need to share projects, tests, permissions, and execution histories — that is a product extension, not a prerequisite, and not this phase's work.
  4. Define retention: per-data-class retention is a deployment decision (no universal period in code — cf. FlexCore §16.3 pattern is NOT a Workcell CI source; record retention as an open deployment decision with owner, not a value).
  5. Define the backup rule: bundles + index are backed up together (a bundle without its index row, or vice versa, is an incomplete archive — checked by P6.31).
- **Deliverable / output:** Filesystem-storage layout note.
- **Acceptance criteria / exit check:**
  - [ ] Snapshot + bundle layout is defined and hash-addressed.
  - [ ] The write-once rule is stated with its platform limit honestly noted.
  - [ ] The no-PostgreSQL-yet rule is stated with its trigger condition.
  - [ ] Retention is recorded as an open deployment decision, not a chosen value.
  - [ ] The joint bundle+index backup rule is stated.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05, P6.22
- **Verification method:** Inspect the layout note against §13.2; check a sample tree matches it.
- **Risks / failure modes:** Evidence edited in place after the fact; a "temporary" central database introduced without the sharing trigger. Mitigation: write-once rule + the explicit PostgreSQL trigger.

## P6.24 — Apply JSON Schema validation to every specification file (§13.2)

- **Objective:** Make JSON Schema validation a gate for every spec file the pipeline reads or writes, so a malformed spec fails loudly instead of producing weak evidence.
- **Foundation trace:** system_design §13.2 (JSON Schema for specification validation); §9.3 (versioned JSON Schema for test scenarios); §11.1
- **Inputs / prerequisites:** P6.03, P6.06–P6.10, P6.12.
- **Steps:**
  1. List every schema this phase owns (manifest, project-diff, impact-analysis, selection, per-test result, trace-event, assertions) and require each to declare draft 2020-12 (`$schema`, RESEARCH.md §2).
  2. Require validation at two points: on write (the pipeline validates every artifact it emits) and on read (the bundle check re-validates every artifact it consumes).
  3. Require validation failures to produce ERROR (P6.16), with the failing file, schema version, and first error recorded in the manifest/notes — never a silent skip of the failing file.
  4. Require schema files themselves to be versioned and hash-recorded in the manifest (P6.01 toolchain/contract fields cover them by reference; record exactly how).
- **Deliverable / output:** Schema inventory + validation-gate note.
- **Acceptance criteria / exit check:**
  - [ ] Every owned schema is listed with its draft-2020-12 declaration.
  - [ ] Validate-on-write and validate-on-read are both required.
  - [ ] Validation failure maps to ERROR with file/schema/error recorded.
  - [ ] Schema versioning + hash recording is defined.
- **Owner role:** Platform engineering
- **Dependencies:** P6.03, P6.06–P6.10, P6.12
- **Verification method:** Run validators over all sample artifacts; negative test: a malformed artifact must yield ERROR.
- **Risks / failure modes:** A schema that validates nothing (over-permissive); validation run once at authoring and never again. Mitigation: the two-point gate + ERROR mapping.

## P6.25 — Specify content-hash identification of inputs and outputs (§13.2)

- **Objective:** Specify exactly what is hashed, how, and where the hash is recorded, so "same input" is a checkable claim.
- **Foundation trace:** system_design §13.2 (content hashes for identifying exact inputs and outputs); §11.1; context 10
- **Inputs / prerequisites:** P6.02, P6.06, P6.15.
- **Steps:**
  1. List the hashed inputs: source project files (per-file + tree hash), controller/I/O configuration, normalized model, contracts, test definitions, toolchain/runtime/backend versions (as recorded identity strings, not hashes — record the distinction).
  2. List the hashed outputs: every bundle file (P6.15), the manifest (via the index, P6.15), and the trace files.
  3. State the canonicalisation rule from P6.02 for each class (file bytes vs canonical serialisation) and require it to be recorded with the hash.
  4. Define the equality rule: two runs have the "same inputs" only if all input hashes match; a version-string difference with identical hashes is recorded as a toolchain-identity difference, not hidden.
- **Deliverable / output:** Content-hash identification note.
- **Acceptance criteria / exit check:**
  - [ ] Hashed inputs and hashed outputs are both listed in full.
  - [ ] The version-string-vs-hash distinction is stated.
  - [ ] The canonicalisation rule per class is recorded.
  - [ ] The "same inputs" equality rule is defined.
- **Owner role:** Platform engineering
- **Dependencies:** P6.02, P6.06, P6.15
- **Verification method:** Hash a sample project twice and compare; change one byte and confirm the hash changes.
- **Risks / failure modes:** Hashing a pretty-printed file whose bytes change on re-serialisation; calling two runs "the same" when only versions match. Mitigation: canonicalisation per class + the equality rule.

## P6.26 — Build the GitHub Actions integration (main.md §7; §13.1)

- **Objective:** Specify the GitHub Actions workflow that runs Workcell CI, publishes the evidence bundle, and reports result + scope honestly.
- **Foundation trace:** system_design §13.1 (integrations/github-actions/); main.md §7 (CI integration: GitHub Actions initially), §6E; §12.1–§12.2 (no production path, local-first)
- **Inputs / prerequisites:** P6.05, P6.13, P6.16, P6.17, P6.22.
- **Steps:**
  1. Define the workflow: checkout, run the Workcell CI CLI for the selected scope, emit the bundle under `artifacts/run-<id>/`, validate the bundle (P6.31), upload the bundle as an artifact with `actions/upload-artifact@v4` (RESEARCH.md §5, verified 28 Nov 2026 — hosted service, no installable version; do not pin a GitHub Actions version number).
  2. Require the upload step to run on failure as well as success (`if: always()` / `!cancelled()` semantics per GitHub docs — record the chosen condition and why), so a FAIL run's evidence is published, not lost.
  3. Require the job's conclusion to follow P6.17: the workflow fails on FAIL/ERROR, and must NOT report success on INCONCLUSIVE/UNSUPPORTED partial scope — map those to a failed or neutral conclusion explicitly, with the scope in the job summary.
  4. Require the workflow to run on a self-hosted/isolated runner or a hosted runner with no path to production machinery (§12.1: no default network path from the ordinary CI runner to production machinery; §12.2: production connectivity prohibited by default).
  5. Require secrets hygiene per §12.2: never store credentials in test fixtures or project repositories; the workflow takes no credentials for the run itself.
- **Deliverable / output:** GitHub Actions workflow specification + a sample `.github/workflows/workcell-ci.yml` (docs only — the workflow file lives in `integrations/github-actions/` per §13.1).
- **Acceptance criteria / exit check:**
  - [ ] The workflow steps (run → validate → upload) are specified.
  - [ ] The upload runs on failure too, with the condition recorded.
  - [ ] Job conclusion follows P6.17; INCONCLUSIVE/UNSUPPORTED never report success.
  - [ ] The no-production-path and secrets rules are stated.
  - [ ] No GitHub Actions version number is pinned or cited.
- **Owner role:** Platform engineering
- **Dependencies:** P6.05, P6.13, P6.16, P6.17, P6.22
- **Verification method:** Review the sample workflow against GitHub docs (RESEARCH.md §5); dry-run the conclusion mapping against the P6.17 decision table.
- **Risks / failure modes:** A red run whose evidence is never uploaded (upload skipped on failure); a green badge on an INCONCLUSIVE run; a CI runner with a route to a live cell. Mitigation: upload-on-failure + conclusion mapping + the §12.1/§12.2 rules.

## P6.27 — Specify the GitLab and Jenkins integrations (§13.1, proposed)

- **Objective:** Specify the second and third CI integrations as proposed additions, recording that they are new decisions beyond main.md §7.
- **Foundation trace:** system_design §13.1 (integrations/gitlab/, integrations/jenkins/); main.md §7; context 10 (Stack drift flag)
- **Inputs / prerequisites:** P6.26.
- **Steps:**
  1. Record the drift flag from context 10: main.md §7 lists GitHub Actions initially; §13.1 adds GitLab/Jenkins — treat these as new decisions, not as something main.md already decided.
  2. Specify the GitLab integration: JUnit XML via the `junit:` report keyword (UNVERIFIED — verification spike: confirm against GitLab's own CI documentation before relying on it; see RESEARCH.md §6) and artifact upload for the bundle.
  3. Specify the Jenkins integration: JUnit plugin consumption of `test-results.junit.xml` (RESEARCH.md §1) and archived bundle artifacts.
  4. Require both integrations to follow the same result+scope rules as P6.26 (P6.16/P6.17) — the CI system changes, the honesty rules do not.
  5. Record the decision status: GitLab/Jenkins are PROPOSED integrations in this phase; implementing either needs a recorded decision naming the target CI first (do not build all three by default).
- **Deliverable / output:** GitLab and Jenkins integration specifications (mappings + verification status + PROPOSED decision-first rule).
- **Acceptance criteria / exit check:**
  - [ ] The main.md-vs-§13.1 drift is recorded as a new decision.
  - [ ] GitLab and Jenkins mappings are specified with their verification status labelled.
  - [ ] Both follow P6.16/P6.17 result+scope rules.
  - [ ] The PROPOSED status + decision-first rule is stated.
- **Owner role:** Platform engineering
- **Dependencies:** P6.26
- **Verification method:** Check the GitLab `junit:` claim against GitLab docs (spike in RESEARCH.md §6); check Jenkins JUnit handling against its plugin docs.
- **Risks / failure modes:** Building three integrations nobody uses; a GitLab/Jenkins mapping asserted from memory. Mitigation: decision-first rule + labelled verification spikes.

## P6.28 — Define CI exit-code and status mapping (never green on a partial pass)

- **Objective:** Freeze the mapping from run results to CI exit codes and published statuses, closing the last path by which a partial run could look green.
- **Foundation trace:** system_design §8.5; §11.1; §12.2 (audit: record user, action, environment, execution result)
- **Inputs / prerequisites:** P6.16, P6.17, P6.26, P6.27.
- **Steps:**
  1. Define the exit-code table: PASS (full scope) → 0; FAIL → non-zero; ERROR → non-zero (distinct code from FAIL, recorded); INCONCLUSIVE → non-zero; UNSUPPORTED → non-zero; CANCELLED → the CI system's cancelled status, never 0.
  2. Define the published-status rule: every published status (commit status, PR check, badge) carries result + scope; a status string without scope is a defect.
  3. Require the CLI to print result + scope + run ID on its final line, so CI logs show the verdict without opening the bundle.
  4. Require the audit record (§12.2: user, action, environment, execution result) to be written for every CI run, with the result + scope in it.
- **Deliverable / output:** Exit-code/status mapping table.
- **Acceptance criteria / exit check:**
  - [ ] The exit-code table covers all six results with distinct FAIL/ERROR codes.
  - [ ] Published statuses always carry result + scope.
  - [ ] The CLI final-line format is defined.
  - [ ] The §12.2 audit record per CI run is required.
- **Owner role:** Platform engineering
- **Dependencies:** P6.16, P6.17, P6.26, P6.27
- **Verification method:** Apply the table to the P6.17 decision table; check a sample CI log line carries result + scope + run ID.
- **Risks / failure modes:** An INCONCLUSIVE run exiting 0 because "no test failed"; a badge showing PASS for an impacted run. Mitigation: the table is the contract the CI integrations implement (P6.26/P6.27 reference it).

## P6.29 — Specify reproducibility: same inputs, same evidence (seed + environment)

- **Objective:** Specify what "reproducible" means for an evidence bundle and how it is tested, so the §15.4 reproducibility aim is checkable in this phase.
- **Foundation trace:** system_design §11.1 (random seed, toolchain/runtime identity); §15.2 (repeatability across multiple executions); §15.4; main.md §8 (reproducibility metric)
- **Inputs / prerequisites:** P6.01, P6.22, P6.25; P5.23, P5.26 (Gate 3 execution half, execution lifecycle).
- **Steps:**
  1. Define reproducibility: re-running the same run (same project/configuration/contract/test-suite hashes, same toolchain/runtime/backend versions, same seed, same clock profile) produces a manifest with identical hashes for all deterministic fields; only run ID, wall-clock timestamps, and other explicitly non-deterministic fields may differ — list them.
  2. Require the random seed (§11.1) to be recorded in the manifest and to be the sole source of randomness in randomised scenarios; an unseeded random choice is a reproducibility defect.
  3. Define the reproducibility test: run the same bundle twice in the same pinned environment, compare manifests field by field per step 1, and record the diff (which must contain only the listed non-deterministic fields).
  4. Require a reproducibility failure to be reported as ERROR with the differing fields listed, not as a flaky-test excuse.
- **Deliverable / output:** Reproducibility definition + test procedure.
- **Acceptance criteria / exit check:**
  - [ ] The reproducibility definition and the non-deterministic-field list are stated.
  - [ ] The seed rule is stated.
  - [ ] The two-run comparison procedure is defined.
  - [ ] A reproducibility failure maps to ERROR with differing fields listed.
- **Owner role:** Platform engineering
- **Dependencies:** P6.01, P6.22, P6.25; P5.23, P5.26
- **Verification method:** Run the two-run test on a sample bundle; check the diff contains only listed fields.
- **Risks / failure modes:** Wall-clock timestamps smuggled into hashed fields, breaking reproducibility silently; an unseeded scenario that "usually" reproduces. Mitigation: the field-by-field diff + the seed rule.

## P6.30 — Specify evidence retention and audit fields (§12.2)

- **Objective:** Specify what audit information every run records and how long evidence is kept, without inventing a retention period.
- **Foundation trace:** system_design §12.2 (audit: user, action, environment, execution result); §12.1 (evidence package selectively published through approved channels); §11.1
- **Inputs / prerequisites:** P6.01, P6.22, P6.23.
- **Steps:**
  1. Require every run's audit record to contain: user, action, environment, and execution result (§12.2) — plus run ID and result + scope (P6.16).
  2. State the publication rule (§12.1): evidence is generated locally and selectively published through approved channels only; there is no default publication of evidence to any external system.
  3. Record retention as an open deployment decision (P6.23 step 4): no universal retention period is chosen in this phase; the decision needs an owner, venue, and date.
  4. Require the audit record to be stored with the bundle (in the manifest or a named audit file) and indexed in SQLite (P6.22), so a run's "who ran it, where" is recoverable from the bundle alone.
- **Deliverable / output:** Audit/retention note.
- **Acceptance criteria / exit check:**
  - [ ] The four §12.2 audit fields + run ID + result/scope are required.
  - [ ] The selective-publication rule is stated.
  - [ ] Retention is recorded as open with owner/venue/date required, not as a chosen value.
  - [ ] The audit record's home (bundle + index) is defined.
- **Owner role:** Security + platform engineering
- **Dependencies:** P6.01, P6.22, P6.23
- **Verification method:** Inspect a sample bundle for the audit fields; check the retention decision is recorded as open.
- **Risks / failure modes:** Evidence published by default to an unapproved channel; a run with no record of who ran it. Mitigation: selective-publication rule + required audit fields.

## P6.31 — Define the bundle-completeness check (the Phase 6 gate check)

- **Objective:** Specify the single check that decides whether a bundle is complete and internally consistent — the check the exit gate (CHECKLIST.md) runs.
- **Foundation trace:** system_design §11.1–§11.4; §13.2; §8.5; §16 Gate 4
- **Inputs / prerequisites:** P6.01–P6.30.
- **Steps:**
  1. List the checks in order: (a) manifest validates against its schema (P6.03) with all 13 fields; (b) every file the manifest lists exists, and every bundle file is listed; (c) every artifact validates against its schema (P6.24); (d) hashes re-compute correctly (P6.15); (e) selection scope/counts agree across manifest, `selection.json`, per-test files, JUnit, and assertions (P6.08/P6.09/P6.12/P6.13); (f) trace provenance present (P6.11); (g) no baseline was written by the run (P6.21); (h) run result follows P6.17 from the bundle's own contents.
  2. Require the check to emit its own report (pass/fail per check, with the failing file/field named) stored alongside the bundle, and to set the run result to ERROR if the bundle itself is inconsistent — even if every test passed.
  3. Require the check to run in CI (P6.26) before the upload step, so an inconsistent bundle is never published as evidence.
  4. Record that the check validates the bundle, not the PLC program: a complete bundle can still record FAIL — completeness and passing are different verdicts.
- **Deliverable / output:** Bundle-completeness check specification + checklist.
- **Acceptance criteria / exit check:**
  - [ ] All eight checks (a)–(h) are specified.
  - [ ] The check emits a per-check report and maps bundle inconsistency to ERROR.
  - [ ] The check runs in CI before upload.
  - [ ] The completeness-vs-passing distinction is stated.
- **Owner role:** Principal engineering
- **Dependencies:** P6.01–P6.30
- **Verification method:** Run the check against a valid sample bundle (pass) and a deliberately broken one per check (fail with the right cause).
- **Risks / failure modes:** A bundle that passes tests but whose counts disagree, published as evidence; a completeness check that itself is never run. Mitigation: CI ordering + ERROR mapping + per-check reporting.

## P6.32 — Handover to Phase 7 (CNC machine tending)

- **Objective:** Hand over the complete, checkable Phase 6 evidence pipeline to Phase 7, with open items named, not hidden.
- **Foundation trace:** system_design §16 (Gate 4 → Gate 3 ordering note: Phase 7 consumes the Phase 6 bundle for the CNC reference runs); context 10
- **Inputs / prerequisites:** P6.01–P6.31; CHECKLIST.md exit-gate evidence.
- **Steps:**
  1. List every Phase 6 deliverable with its location and status (done with evidence / open with owner).
  2. List the open decisions carried forward: hash algorithm (P6.02, if still open), manifest-schema version (P6.03), GitLab/Jenkins decision (P6.27), retention decision (P6.30), and any verification spike still open (RESEARCH.md §6).
  3. State the Phase 7 entry condition: Phase 7 may run CNC scenarios only against bundles that pass P6.31; a CNC run whose bundle fails completeness is not evidence, whatever its tests say.
  4. Record the handover (deliverables, open items, entry condition) in the phase handover note and notify the coordinator (no MASTER_LEDGER.md is written by this phase).
- **Deliverable / output:** Phase 6 → Phase 7 handover note.
- **Acceptance criteria / exit check:**
  - [ ] Every P6.01–P6.31 deliverable is listed with location + status.
  - [ ] All open decisions/spikes are listed with owners.
  - [ ] The Phase 7 entry condition (P6.31 pass required) is stated.
  - [ ] The handover note exists and the coordinator has been notified (record how).
- **Owner role:** Principal engineering (coordinator)
- **Dependencies:** P6.01–P6.31
- **Verification method:** Inspect the handover note against CHECKLIST.md; confirm every deliverable path resolves.
- **Risks / failure modes:** An open decision (e.g. hash algorithm) discovered by Phase 7 mid-build; a Phase 7 run citing an incomplete bundle. Mitigation: the open-item list + the entry condition.
