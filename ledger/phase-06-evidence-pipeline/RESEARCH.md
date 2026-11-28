# RESEARCH — Phase 6: Evidence Pipeline

Research cut-off for this ledger: **28 November 2026**. Checked: **28 November 2026**.
All sources below are primary sources only (the standard body, the format's own
specification, or the vendor's own documentation), except where a source is
explicitly labelled secondary or UNVERIFIED. Versions and statuses are recorded
as found on the check date; anything that could not be verified is labelled
**UNVERIFIED** or written as an open verification task, not a fact. Items carried
from context v5 (28 Nov 2026) are marked as such and were re-checked where a
fresh primary source was reachable in this pass.

## 1. JUnit XML — the Jenkins/Surefire shape (de-facto, no official XSD)

| Item | Finding | Source |
|---|---|---|
| Shape | `<testsuites>` / `<testsuite>` (name, tests, errors, failures, time, timestamp) / `<testcase>` (classname, name, time) with `<failure>` / `<error>` / `<skipped>` children and optional `<properties>` / `<system-out>` / `<system-err>` | Jenkins JUnit XML format description, https://llg.cubic.org/docs/junit/ (sample file + `junit.xsd` reference; CC0) |
| Status | **No single official XSD owned by a standards body.** The Jenkins/Surefire shape is the de-facto interchange format consumed by Jenkins, GitLab CI, GitHub Actions test reporters, Azure DevOps, CircleCI, TeamCity | Microsoft testfx RFC 016 (JUnit report extension), https://github.com/microsoft/testfx/blob/HEAD/docs/RFCs/016-JUnit-Report.md — "follows the Jenkins/Surefire `<testsuites><testsuite><testcase>` schema that is consumed by Jenkins, GitLab CI, GitHub Actions test reporters, Azure DevOps, CircleCI, TeamCity" |
| Jenkins consumption | Jenkins JUnit plugin parses the format to display results | https://llg.cubic.org/docs/junit/ |

**Implication for Phase 6:** P6.13 targets the Jenkins/Surefire shape and must
state its de-facto status. Do not claim conformance to an official JUnit schema.
The six §8.5 results map onto `failure` / `error` / `skipped` per P6.13; the
mapping itself is a Workcell CI decision, not something the format defines.

## 2. JSON Schema — draft 2020-12 (current dialect)

| Item | Finding | Source |
|---|---|---|
| Current dialect | **Draft 2020-12**, `$schema`: `https://json-schema.org/draft/2020-12/schema` | Meta-schema itself, fetched 28 Nov 2026: https://json-schema.org/draft/2020-12/schema (declares vocabularies core, applicator, unevaluated, validation, meta-data, format-annotation, content) |
| Key changes vs draft-07 | `prefixItems` takes over array-form `items`; `$dynamicRef`/`$dynamicAnchor` replace `$recursiveRef`/`$recursiveAnchor`; `definitions` replaced by `$defs` (deprecated); `dependencies` split into `dependentSchemas`/`dependentRequired` | Same meta-schema (comments in the fetched document) |
| Status | Published October 2021; current recommended dialect for new schemas | Secondary corroboration: https://jsonic.io/guides/json-schema-draft-2020-12 and https://guides.lambdamd.org/docs/programming/json-schema — both agree 2020-12 is current; the primary fact is the meta-schema URL above |

**Implication for Phase 6:** P6.03/P6.24 pin draft 2020-12. Schemas must not use
draft-07 idioms. The dialect choice is a Workcell CI decision (the foundations
say "JSON Schema" without naming a draft — §13.2), recorded as such.

## 3. NDJSON / JSON Lines — community specification, not a formal standard

| Item | Finding | Source |
|---|---|---|
| Rules | (1) UTF-8, no BOM; (2) each line is one valid JSON value; (3) line terminator `\n` (U+000A); no header/footer/envelope | https://ndjson.com/definition/ ; canonical spec site https://jsonlines.org (referenced there) |
| Status | **Community documents (jsonlines.org 2013; NDJSON spec 1.0.0, 2014), not a formal standard.** Media type `application/x-ndjson` / `application/jsonl` is **not registered with IANA** | https://ndjson.com/definition/ ("Specification: jsonlines.org (2013) and the NDJSON specification (1.0.0, 2014). Community documents, not a formal standard") |
| Blank lines | JSON Lines: a blank line is not a value. NDJSON: a parser may skip empty lines (documented, configurable) — the two specs disagree here | https://prettyjson.org/learn/what-is-ndjson-and-how-is-it-different-from-json |

**Implication for Phase 6:** P6.10 fixes UTF-8 / one value per line / `\n` and
must state the community-spec status. Workcell CI's own rule (blank lines are
an error in trace files) must be recorded as a Workcell CI decision, not as
something the spec says — the specs disagree, so the stricter choice is ours.

## 4. SQLite — version carried from context v5, re-checked

| Item | Finding | Source |
|---|---|---|
| Version | **3.54.1, 2026-10-16** (latest mainline release at the cut-off; 3.53.6 maintenance release followed 2026-11-13) | Context 10 (VERIFIED 28 Nov 2026); corroborated in this pass by search results listing 3.54.1 (16 Oct 2026) as the stable release — see SQLite file-format search, https://www.sqlite.org/fileformat2.html for the format itself |
| File format | SQLite 3 format, unchanged since 3.0.0 (2004-06-18); every file begins with the 16 bytes `SQLite format 3\0`; page size power of two, 512–65536 | Primary: https://www.sqlite.org/fileformat2.html ("This document describes and defines the on-disk database file format used by all releases of SQLite since version 3.0.0 (2004-06-18)") |
| Use here | Local project metadata and run indexes only (§13.2) | system_design §13.2 |

**Implication for Phase 6:** P6.22 records 3.54.1 as re-verify-at-build-time.
Do not pin it from memory at implementation time; versions move.

## 5. GitHub Actions — hosted service, no installable version; upload-artifact v4

| Item | Finding | Source |
|---|---|---|
| Service | GitHub Actions is a hosted service with **no installable version** — do not pin or cite a version number for it | Context 10 (VERIFIED 28 Nov 2026) |
| upload-artifact | `actions/upload-artifact@v4` is the current major version in GitHub's own docs; artifacts are immutable in v4; per-artifact `retention-days` is supported and cannot exceed the repo/org/enterprise limit; default retention 90 days (customisable) | Primary: https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts (checked 28 Nov 2026) |
| Upload-on-failure | A step with no `if` gets implicit `success()` and is skipped on failure; use `if: always()` or `!cancelled()` for evidence uploads (GitHub docs recommend `!cancelled()` over `always()` for this purpose) | Same GitHub docs page; corroborated by secondary CI-artifact guidance (see search results) — the GitHub docs page is the authority |

**Implication for Phase 6:** P6.26 uses `actions/upload-artifact@v4` and
`!cancelled()` semantics, and cites no GitHub Actions version number. The
`v4` here is the *action's* major version, not a GitHub Actions version.

## 6. Open verification tasks (UNVERIFIED — subtasks are spikes, not facts)

| Item | Status | Owning subtask |
|---|---|---|
| GitLab CI `junit:` report keyword + artifact upload for the bundle | **UNVERIFIED** — not checked against GitLab's own CI documentation in this pass; confirm before P6.27 relies on it | P6.27 |
| Jenkins JUnit plugin's exact handling of `<skipped>` with a message, and of `properties` carrying run scope | **UNVERIFIED** — the Jenkins format page (RESEARCH §1) documents the shape, not the plugin's display semantics; confirm against the Jenkins JUnit plugin docs before P6.13's mapping is relied on for Jenkins display | P6.13, P6.27 |
| Rust version for the implementation (context 10: Rust 1.100.1, 27 Nov 2026) | Carried from context v5 (VERIFIED 28 Nov 2026); **re-verify at build time** — versions move; no Rust code is written in this phase | P6.02 (toolchain identity) |
| NIST SP 800-82 Rev. 4 status after its comment period closed 30 Nov 2026 | **UNVERIFIED after 28 Nov 2026** — the comment period closed two days after this cut-off; re-check before any later use (context 03, OQ-10) | CONTEXT.md open question 6 |

## 7. Sources NOT used / not verified

- No blog summary was used as a source for what a format or standard says,
  except where labelled secondary above (JSON Schema corroboration). The
  primary facts are the format/spec pages themselves.
- **Salvage from the old (deleted) ledger:** none. The old ledger was not
  read in this task (trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda);
  no research note was salvaged from it, so there is nothing to record.
- **ASSUMPTION:** none asserted as fact in this file. Where a choice is a
  Workcell CI decision (draft 2020-12, blank-line rule, JUnit mapping), it is
  labelled as a decision, not as a fact about the external format.
