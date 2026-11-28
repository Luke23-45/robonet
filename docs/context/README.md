# Workcell CI — docs/context/ v5

> **Status:** v5 FINALIZED, 28 November 2026, by Krishna's order — see `_review/FINALIZATION.md`. Docs only. No code, no ledger, no commits, no push.
> **v5 patch:** all 4 findings from the iteration-04 independent review applied
> (0 Critical, 0 High, 2 Medium, 2 Low) — see
> `_review/iteration-04/patch-log.md`. Dantas Zenodo v1.5.2 (27 Nov 2026) added
> to file 05 §2; the two Mediums were errors in the iteration-03 review record,
> corrected by dated errata on the iteration-03 iteration-log and findings
> (original text kept verbatim). Context total 2,679 → 2,689 lines (+10).
> **v4 patch:** all 4 findings from the iteration-03 independent review applied
> (0 Critical, 0 High, 2 Medium, 2 Low) — see
> `_review/iteration-03/patch-log.md`. Trademark cross-reference corrected
> (OQ-14 → OQ-05); the wrong v3 TUM-2010 side observation retracted with a
> dated erratum and Ulewicz et al. IECON 2014 recorded as the candidate
> identification for OQ-14; OQ-34/OQ-35 added to the file 14 register, which
> is now genuinely OQ-01–OQ-35. Context total 2,664 → 2,679 lines (+15).
> **v3 patch:** all 8 findings from the iteration-02 independent review applied
> (0 Critical, 0 High, 1 Medium, 7 Low) — see
> `_review/iteration-02/patch-log.md`. Orphan-marker inventory corrected to
> 17 distinct marker strings (17 rows; v2's "15 combined" was a row count);
> bare-domain list completed by a fresh full sweep (two markers added,
> one double-count removed). No other structural change from v2.
> **v2 patch:** all 17 findings from the iteration-01 independent review applied
> (1 High, 10 Medium, 6 Low) — see
> `_review/iteration-01/patch-log.md`. Open questions renumbered OQ-01–OQ-33
> (OQ-29 merged into OQ-21); no other structural change from v1.
> **Research / verification cut-off:** 28 November 2026. All external facts in this
> directory were checked against primary sources on that date, or are labelled
> VERIFIED / PARTIALLY VERIFIED / UNVERIFIED / ASSUMPTION below. Versions move;
> re-verify before acting on a versioned claim.
> **Do not edit the foundations from here.** `docs/foundations/main.md` and
> `docs/foundations/system_design.md` are read-only sources. This directory records
> gaps and contradictions in them; it does not silently fix them.

## What this is

`docs/context/` is the working context for implementing Workcell CI — the
change-aware regression-testing and evidence-orchestration framework for
PLC-controlled industrial systems (system_design §4). It turns the two
foundation documents into one-topic-per-file reference material that an
implementing agent can read without re-reading 2,628 lines of foundations
every time, and without inheriting the foundations' errors uncritically.

It is modelled on the FlexCore ledger conventions (see
`~/workspace/energy-flexcore/ledger/README.md` and `AGENTS.md` §§2–3, 7, 9):
traceability to a real section, foundations win on conflict, no hallucinated
facts, no safety/certification claims, verify before claiming done.

## Map

| File | Topic | Traces to |
| --- | --- | --- |
| `01-product-and-users.md` | Product thesis, users, scope, exclusions, name | system_design §§1–2, 4; main.md §§3, 6, 9–12 |
| `02-foundational-theory.md` | Slicing, regression selection, DES, Petri nets, timed automata, TLA, mutation | system_design §5 |
| `03-standards.md` | IEC 61131-3/-10, OPC UA Robotics, ISO 10218-2, IEC 62443-4-1, NIST SP 800-82 | system_design §§3.3, 4, 12, 19; main.md §4 |
| `04-competitive-landscape.md` | Siemens, CODESYS, TcUnit, SIMIT, Visual Components, iPhysics, PLCverif, ESBMC-PLC, iec-checker | system_design §3.1; main.md §§2, 5 |
| `05-research-library.md` | ISSRE 2023, Dantas et al. 2026, PyLC/PyLC+, STAutoTester, Ovatman et al., TUM/LLM studies | system_design §§3.2–3.3, 5.6, 15, 19; main.md §2 |
| `06-architecture-and-modules.md` | Modular monolith, 13 modules vs 11 crates, repo layout, languages, adapters | system_design §§6, 13 |
| `07-data-model-and-selection.md` | Entities, dependency graph, change-impact pipeline, selection modes, fallback, scope/result semantics | system_design §§7–8 |
| `08-contracts-and-tests.md` | Interface contracts, signal semantics, test scenarios, clocks, temporal operators | system_design §§5.5, 9 |
| `09-execution-backends.md` | Backend categories, adapter interface, no-interpreter rule, test doubles | system_design §10 |
| `10-evidence-and-ci.md` | Evidence manifest, bundle, traces, comparisons, CI integrations, stack versions | system_design §§11, 13 |
| `11-security-and-safety-boundary.md` | Deployment model, mandatory controls, safety boundary, OT security | system_design §12 |
| `12-cnc-machine-tending.md` | Reference cell, three inconsistent state models, scenario suite, mutations | system_design §14; main.md §§3, 6 |
| `13-verification-and-benchmarks.md` | Comparison groups, metrics R_T/D_M/P_S/R_S, benchmark corpus, success criteria | system_design §15 |
| `14-decisions-and-open-questions.md` | ADR-001–012 (proposed), §17 open decisions, Gate 0 spikes A/B/C, go/no-go, licence | system_design §§16–18; main.md §§11–12 |
| `15-sources-and-provenance.md` | Citation inventory, orphan markers, UTM stripping, destroyed diagrams, heading defects, design patterns | system_design §§19–20; whole-file audit |

## How to use

1. **Start here, then read the one file for the task at hand.** Do not read all
   16 files for a narrow task.
2. **Check the file's "Traces to" line, then re-read the cited foundation
   section** before implementing. Context summarises; foundations govern.
3. **Respect the status labels in every file:**
   - **FROZEN (proposed)** — a design decision the foundations propose to freeze
     (e.g. ADR-001–012 in §18). "Proposed" means it still needs recording as an
     ADR; it is not a shipped fact.
   - **ILLUSTRATIVE** — an example, sketch, or invented number. Do not build a
     schema, state machine, or benchmark from it without a new decision.
   - **OPEN** — explicitly undecided in the foundations (see file 14).
   - **VERIFIED / PARTIALLY VERIFIED / UNVERIFIED** — the 28 Nov 2026 check
     verdict for an external claim. UNVERIFIED means do not use it as a fact.
   - **RECONSTRUCTED FROM PROSE** — a diagram rebuilt from surrounding prose
     because the original artefact was destroyed (§6.1, §8.2). Edges and
     group membership are the reconstructor's inference, not recovered content.
4. **When a file records a contradiction, do not resolve it silently.**
   Record the finding, pick nothing, and escalate it as an open question
   (file 14). The foundations are edited only by their owners.
5. **Re-verify versioned external facts** (tool versions, standard editions,
   benchmark releases) against their primary source before relying on them;
   the cut-off is 28 Nov 2026.

## Sources of truth, in order

1. `docs/foundations/system_design.md` (§§1–20) — canonical system-design baseline.
   Wins on any conflict.
2. `docs/foundations/main.md` (§§2–12; no §1 heading — see file 15) —
   product/research decision, cut-off 18 Nov 2026. Where it conflicts with (1),
   (1) wins and the conflict is recorded in the relevant context file, not hidden.
3. Primary sources cited in files 03, 04, 05, 15 (standards bodies, publishers,
   vendor documentation) — authoritative for the external fact they state.
4. This directory (`docs/context/`) — working context only. Never authoritative
   over 1–3. It adds files only; it does not edit `docs/foundations/*`, does not
   rename or renumber foundation sections, and does not copy from
   `~/workspace/workcell-ci/ledger/` (partial, built without the design — not a source).

## What is NOT in context

- No code, no schemas, no ledger subtasks, no implementation plan beyond the
  gates/decisions already in the foundations. This directory is context, not a build.
- No safety case, certification claim, or claim that passing Workcell CI tests
  establishes compliance with any safety standard (see file 11).
- No universal vendor-neutrality claim, no claim that reduced test time proves
  unselected tests safe, and no claim that a Beremiz result proves
  Siemens/CODESYS equivalence (see files 01, 07, 09).
- No new product promises beyond the foundations (no mobile app, no hard
  real-time, no autonomous machine programming, no new PLC language, no 3D simulator).
- No trademark clearance. The one forbidden-name record is in file 01 only.

## Conventions used throughout

- Section references use `§N` / `§N.M` and must resolve to a real heading in the
  cited foundation file. `main.md §N` means `docs/foundations/main.md`;
  `system_design §N` means `docs/foundations/system_design.md`.
- Citations give a clean primary URL (UTM parameters stripped), a version or
  edition, and the date checked (28 Nov 2026) where the task's verification pass
  supplied one. DOIs are given in full.
- "Must NOT be claimed" lists are hard boundaries, not style advice.
  They restate the foundations' own prohibitions plus the verification verdicts.
