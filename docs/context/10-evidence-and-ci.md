# 10 — Evidence and CI

## Purpose

Record what counts as reproducible evidence: the evidence manifest, bundle
structure, trace format, the three kinds of expected-vs-observed comparison,
and CI integration — plus the tool versions the evidence chain depends on.

## Traces to

- system_design §11 (§11.1 manifest, §11.2 bundle, §11.3 trace, §11.4
  comparisons), §13.1 (integrations), §13.2 (storage), §16 Gate 5 (audits).
- main.md §6E (regression evidence), §7 (evidence formats, CI).

## Evidence manifest (system_design §11.1)

Every execution should produce a manifest containing at least:

| Field | Purpose |
| --- | --- |
| Project hash | Exact source project tested |
| Configuration hash | Exact controller and I/O configuration |
| Normalized model hash | Exact analysis representation |
| Toolchain identity | Compiler and engineering-tool versions |
| Runtime identity | Actual execution runtime and version |
| Backend version | Workcell CI adapter and backend driver |
| Contract hash | Exact behaviour requirements |
| Test-suite hash | Exact test definitions |
| Selection algorithm version | Reproducible selection reasoning |
| Clock profile | PLC task and time model |
| Random seed | Reproducible randomised scenarios |
| Execution trace | Observed behaviour |
| Result | Pass, fail, inconclusive, unsupported or error |

The manifest should be immutable for each run. If the code or test definition
changes, that is a different evidence record. (ADR-008, file 14.)

**FLAG — §11 hash algorithm UNSPECIFIED.** The design requires "cryptographic
hashes" of the project, configuration, and normalised model (§11.1–11.2) but
never names the hash algorithm. Record as OPEN (file 14, OQ-25); do not assume
SHA-256 or any other algorithm, and do not claim a hash proves correctness or a
digitally signed chain of custody — §11.2 says explicitly: "We should include
cryptographic hashes of generated artifacts, but not claim that hashing alone
proves correctness or provides a digitally signed chain of custody."

## Evidence bundle structure (system_design §11.2 — PROPOSED)

```text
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

JSON and JSONL/NDJSON for machine-readable records; JUnit XML for established CI
systems; HTML for a readable engineer report. Storage (system_design §13.2):
SQLite for local project metadata and run indexes; filesystem for immutable
source snapshots and evidence.

## Execution trace (system_design §11.3 — PROPOSED schema example)

```json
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

"The actual timestamp and cycle values must come from the execution backend.
Workcell CI must not fabricate cycle precision by sampling an external interface
periodically." (§11.3) Trace capture must not lose event ordering or timing
provenance (`trace-engine` must-not, §6.2).

## Three comparisons (system_design §11.4)

1. **Requirement assertion** — did execution satisfy the independently specified
   behaviour?
2. **Regression comparison** — did a change alter previously observed behaviour?
3. **Diagnostic comparison** — if behaviour changed, which events and program
   elements explain the difference?

**Golden-trace rule (§11.4):** a baseline comparison must not automatically
approve an unexpected change. If a revised PLC program no longer generates a
`RobotLoadPermit` signal, the golden trace must not be updated simply because the
new execution differs. That requires an explicit engineering decision.

## CI integration (system_design §§6.2, 13.1; main.md §§6E, 7)

- `ci-integrations` module: publish execution status to external CI; must not
  control production machinery.
- Integrations proposed: GitHub Actions, GitLab, Jenkins
  (`integrations/github-actions/`, `gitlab/`, `jenkins/` in §13.1).
- Evidence formats: JSON, JUnit XML, HTML (main.md §7); CLI first, web interface
  only when justified (main.md §7; ADR-009).
- **Stack drift flag:** main.md §7 lists GitHub Actions initially; system_design
  §13 adds GitLab/Jenkins integrations (see file 06). Record as new decisions,
  not in main.md.
- Result/scope semantics for CI are in file 07 (§8.5): CI must distinguish test
  outcome from test scope, and must never report a partial-suite pass as an
  unqualified PASS.

## Tool versions the evidence chain depends on (VERIFIED 28 Nov 2026)

| Tool | Version / date | Note |
| --- | --- | --- |
| Rust | **1.100.1 released 27 Nov 2026** (1.100.0 12 Nov) | Core implementation language (§13.1). Re-verify at build time; versions move. |
| SQLite | **3.54.1, 2026-10-16** (latest mainline release at the cut-off; 3.51.3 released 2026-03-13, 3.51.2 2026-01-09) | Local metadata/run indexes (§13.2). A 3.53-branch maintenance release, 3.53.6, followed on 2026-11-13. Re-verify at build time; versions move. |
| GitHub Actions | Hosted service, **no installable version** | Do not pin or cite a version number for it. |

No other implementation-tool versions are pinned in the foundations; do not invent
pins for Python, C#/.NET, or any vendor tool beyond the verdicts in file 04.

## Open questions

- **OQ-25 — Hash algorithm.** Name the cryptographic hash algorithm for project /
  configuration / normalised-model / artifact hashes before Gate 1 (file 14).
- **OQ-26 — Manifest schema.** The §11.1 field list is a minimum; the manifest
  JSON schema itself is not defined in the foundations.

## What must NOT be claimed

- That hashing alone proves correctness or provides a digitally signed chain of custody.
- That a golden trace updates automatically when behaviour changes.
- That trace timestamps/cycle precision can be fabricated by periodic external sampling.
- That GitHub Actions has an installable version,
  or that any Rust/Python/.NET version is pinned by the foundations.
- That a partial run is complete validation (`evidence-engine` must-not, §6.2).
