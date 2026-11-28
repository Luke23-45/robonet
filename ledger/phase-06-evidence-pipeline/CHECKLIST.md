# CHECKLIST — Phase 6: Evidence Pipeline (Gate 4 evidence half)

Exit gate (system_design §16 Gate 4): *an end-to-end change-to-evidence workflow.*
This phase supplies the evidence half; the selection half is Phase 4's and is
consumed by reference. The gate is met only when a Phase 4 selection + Phase 5
execution + Phase 6 bundle chain runs and passes the bundle-completeness check
(P6.31).

Each item needs **evidence** (a named artefact + location), not assertion.
All boxes are unchecked at creation (`- [ ]`).

## Manifest and schema

- [ ] Manifest field list exists with all 13 §11.1 fields, none dropped or renamed; immutability rule stated — Evidence: manifest field list (P6.01)
- [ ] Hash algorithm decided (or recorded OPEN with owner/venue/date) with algorithm, encoding, and hashed byte stream per field; no algorithm name appears elsewhere as decided — Evidence: decision record (P6.02)
- [ ] Manifest JSON Schema exists, draft 2020-12, all 13 fields required, result is the six-value enum; valid example passes, missing-field example fails — Evidence: `schemas/evidence/manifest.schema.json` (P6.03)
- [ ] Immutability/versioning rule recorded; ADR-008 cited as PROPOSED — Evidence: rule note (P6.04)

## Bundle

- [ ] Bundle layout matches §11.2 (all nine entries, same names/paths); run-ID uniqueness rule stated — Evidence: bundle-layout note + sample tree (P6.05)
- [ ] `project-diff.json` schema exists; all §8.1 change-input classes representable; unresolvable items listed — Evidence: schema + example (P6.06)
- [ ] `impact-analysis.json` schema exists; completeness verdict explicit — Evidence: schema + example (P6.07)
- [ ] `selection.json` schema exists with the §8.5 scope block; omitted tests listed by ID; incomplete-analysis → FULL cross-check stated — Evidence: schema + 18/42/24 example (P6.08)
- [ ] Per-test result schema exists; file name derives from test ID; executed-list agreement rule stated — Evidence: schema + example (P6.09)
- [ ] Trace-event schema exists (all nine §11.3 fields); NDJSON framing stated with community-spec status; sequence monotonic; clock domains enforced — Evidence: schema + sample NDJSON (P6.10)
- [ ] Trace-provenance rule recorded; missing backend timing maps to INCONCLUSIVE/UNSUPPORTED — Evidence: rule note (P6.11)
- [ ] `assertions.json` schema exists; `not-evaluable` distinct and forces non-pass; agreement with per-test files — Evidence: schema + example (P6.12)

## Exports and hashing

- [ ] JUnit XML mapping defined (Jenkins/Surefire shape, de-facto status stated); six-result mapping never maps a non-pass to bare pass; counts agree; run ID + scope in `properties` — Evidence: mapping note + sample XML (P6.13)
- [ ] HTML report template defined; machine files authoritative; scope prominent; safety-boundary line present; sample generated from machine files — Evidence: template + sample `report.html` (P6.14)
- [ ] Artifact hashing specified; every bundle file hashed; §11.2 no-correctness/no-custody rule stated; re-hash procedure defined — Evidence: hashing note (P6.15, P6.25)

## Result semantics and comparisons

- [ ] Result vocabulary frozen (six §8.5 results with meanings); scope-carrying rule; no-unqualified-PASS rule — Evidence: vocabulary note (P6.16)
- [ ] Run-result computation fully specified (six-branch order); deciding cause recorded; no-false-PASS rule — Evidence: decision table (P6.17)
- [ ] Requirement-assertion comparison defined against independent specs, hashes cited — Evidence: procedure (P6.18)
- [ ] Regression comparison defined; baseline named by run ID + manifest hash; differences per assertion — Evidence: procedure (P6.19)
- [ ] Diagnostic comparison defined; three explanation cases; unexplained differences block bare PASS — Evidence: procedure (P6.20)
- [ ] Golden-trace rule recorded; baseline update needs an explicit decision; automated update prohibited; missing baseline fails loudly — Evidence: rule note (P6.21)

## Storage and validation

- [ ] SQLite run-index schema exists (runs/artifacts/baselines); metadata-only boundary; append-only rows; rebuild reproduces rows; version re-verify-at-build-time — Evidence: index schema (P6.22)
- [ ] Filesystem layout defined (snapshots + bundles, hash-addressed); write-once rule; no-PostgreSQL-yet rule with trigger; retention open as a decision — Evidence: storage note (P6.23)
- [ ] Schema inventory exists; validate-on-write + validate-on-read; failure → ERROR — Evidence: validation-gate note (P6.24)
- [ ] Content-hash identification defined (inputs + outputs, canonicalisation per class, "same inputs" equality rule) — Evidence: identification note (P6.25)

## CI, reproducibility, audit

- [ ] GitHub Actions workflow specified; upload runs on failure; conclusion follows P6.17; no production path; no GitHub Actions version pinned — Evidence: workflow spec + sample YAML (P6.26)
- [ ] GitLab/Jenkins specified as PROPOSED with decision-first rule; verification status of each mapping labelled — Evidence: integration notes (P6.27)
- [ ] Exit-code/status mapping covers all six results; published statuses carry result + scope; CLI final line defined; audit record per run — Evidence: mapping table (P6.28)
- [ ] Reproducibility defined (non-deterministic-field list, seed rule); two-run test procedure; failure → ERROR — Evidence: reproducibility note (P6.29)
- [ ] Audit fields required (§12.2 + run ID + result/scope); selective publication; retention open with owner/venue/date — Evidence: audit note (P6.30)

## Gate check and handover

- [ ] Bundle-completeness check specified (checks (a)–(h)); per-check report; inconsistency → ERROR; runs in CI before upload; completeness ≠ passing — Evidence: check specification (P6.31)
- [ ] A Phase 4 + Phase 5 + Phase 6 chain has run end-to-end and its bundle passes P6.31 — Evidence: run ID + bundle path: ______________________
- [ ] Handover note lists every P6.01–P6.31 deliverable with location + status, all open decisions with owners, and the Phase 7 entry condition — Evidence: handover note (P6.32)

## Gate outcome

- Outcome: ☐ Pass ☐ Pass with conditions ☐ Fail → **NOT HELD — requires the end-to-end chain run in the item above plus coordinator review**
- Conditions / blocking items: ______________________
- Reviewers: ______________________
- Date: ______________________
