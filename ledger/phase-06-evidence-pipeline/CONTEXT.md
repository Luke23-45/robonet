# CONTEXT — Phase 6: Evidence Pipeline

## Background

Workcell CI is a change-aware regression-testing and evidence-orchestration framework for PLC-controlled industrial systems (system_design §4). Its trustworthiness depends on reproducibility, not on a green CI badge: "A result without a known project revision, runtime version, test specification and execution trace is weak engineering evidence" (system_design §11, opening). Phase 6 builds the evidence half of Gate 4 (§16): the manifest, the bundle, the traces, and the three comparisons that let another engineer independently inspect what a run actually did.

## Key foundation sections to re-read

| Section | Why it matters here |
|---|---|
| system_design §11.1 | Evidence manifest — the 13-field minimum |
| system_design §11.2 | Evidence bundle structure — the `artifacts/run-<id>/` layout |
| system_design §11.3 | Execution trace — the proposed trace-event example and the no-fabrication rule |
| system_design §11.4 | Three comparisons + the golden-trace rule |
| system_design §8.5 | Result/scope semantics — six results, scope block, no unqualified PASS |
| system_design §8.3–§8.4 | Selection modes and fallback conditions (what `selection.json` records) |
| system_design §13.2 | Storage — SQLite, filesystem, JSON Schema, content hashes |
| system_design §13.1 | Repository layout — `schemas/evidence/`, `integrations/` |
| system_design §16 Gate 4 | "Conservative selection and evidence" — the end-to-end change-to-evidence workflow |
| system_design §12.1–§12.2 | Local-first deployment, mandatory controls (audit, no production path, secrets) |
| system_design §18 ADR-008/ADR-011/ADR-012 | Immutability, no production control path, no safety-certification claims |
| main.md §6E, §7 | Regression evidence; evidence formats (JSON, JUnit XML, HTML) and GitHub Actions |
| main.md §8 | Research metrics incl. reproducibility |
| context 10 | Evidence manifest/bundle/traces/comparisons/CI + the OQ-25/OQ-26 flags + tool versions |
| context 07 | Scope/result semantics (§8.5) |
| context 14 | OQ-25 (hash algorithm), OQ-26 (manifest schema), OQ-04 (licence, undecided) |

## Terminology

- **Evidence manifest** — the per-run record naming every input hash, version, and the result (§11.1). Immutable; a changed input is a different record.
- **Evidence bundle** — the `artifacts/run-<id>/` directory (§11.2). Machine files are authoritative; the HTML report is a rendering.
- **Scope** — the §8.5 block (`type`, executed/available/omitted, selection reason). A run result without scope is incomplete.
- **Golden trace / baseline** — a previously recorded behaviour used for regression comparison. Never auto-updated (§11.4).
- **Result vocabulary** — exactly `PASS`, `FAIL`, `INCONCLUSIVE`, `UNSUPPORTED`, `ERROR`, `CANCELLED` (§8.5). No seventh value.
- **NDJSON / JSON Lines** — one JSON value per line, UTF-8, `\n` terminator. A community specification (jsonlines.org / ndjson.org), not a formal standard — label it as such.
- **JUnit XML** — the Jenkins/Surefire `<testsuites>` shape. A de-facto convention; there is no single official XSD. Do not claim schema conformance.

## Constraints

- Conservative fallback everywhere; a partial run must never become an unqualified PASS (§8.5).
- No safety/certification claims (§12.3, ADR-012): results are engineering verification evidence, not compliance with ISO 10218 / IEC 61508 / IEC 62061 / ISO 13849.
- Hashing identifies exact inputs/outputs; it does not prove correctness and does not provide a digitally signed chain of custody (§11.2).
- Trace timestamps/cycle values come from the backend; never fabricate cycle precision by periodic sampling (§11.3).
- Local-first (§12.1): no default network path from a CI runner to production machinery; production connectivity prohibited by default (§12.2).
- The name "CellGuard" is forbidden (main.md §11 / context 01 — trademark not cleared). Do not use it anywhere in this phase.
- No universal vendor-neutrality claim (§1): backends are explicitly supported adapters, recorded per run.
- No claim that reduced test time proves unselected tests safe (main.md §8).

## Prior-phase outputs consumed

- **Phase 4 (change-impact / contracts / test specification):** selection decisions + scope, impact closure, contract/test versions and hashes, the §8.3 mode and §8.4 fallback trigger for each run. Referenced by ID; not rebuilt here.
- **Phase 5 (execution backends):** executed test results, backend traces with timing provenance, backend capability declarations (§10.1), runtime identity. Referenced by ID; not rebuilt here.
- **Phase 1/2 (ingestion / normalisation):** project snapshots, normalized-model hashes, configuration hashes. Referenced by ID.

## Open questions

1. OQ-25 — Hash algorithm: unnamed in §11. P6.02 is the spike; nothing downstream may assume an algorithm.
2. OQ-26 — Manifest schema: the §11.1 field list is a minimum; P6.03 defines the schema (draft 2020-12).
3. OQ-04 — Licence: UNDECIDED. No repository may be published as open-source until a licence decision is recorded; the Gate 5 licensing audit (Phase 8) presupposes one.
4. GitLab/Jenkins integrations: PROPOSED in §13.1, beyond main.md §7. Decision-first (P6.27); the GitLab `junit:` mapping is UNVERIFIED pending a primary-source check.
5. Retention period: open deployment decision (P6.23/P6.30) — no value chosen here.
6. NIST SP 800-82 Rev. 4: initial public draft published 21 Sep 2026, comment period closed 30 Nov 2026 — two days after the 28 Nov 2026 verification cut-off. Its status must be re-checked before any later use (context 03, OQ-10). This phase cites Rev. 3 (final, Sep 2023) only where a security control needs a reference.
