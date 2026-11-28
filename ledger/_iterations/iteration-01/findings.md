# Workcell CI Ledger v1 — Independent Review, Iteration 01: Findings

**Reviewer:** independent reviewer (did not build the ledger).
**Date:** 28 November 2026. **Cut-off checked against:** ledger cut-off 28 Nov 2026.
**Scope:** `ledger/MASTER_LEDGER.md`, `ledger/README.md`, all 11 phase directories
(`ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md` each),
against `docs/foundations/main.md`, `docs/foundations/system_design.md`, and
`docs/context/` v5 (README + 01–15 + `_review/FINALIZATION.md`).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Verdict: NOT READY

The ledger is carefully built in most respects — counts reconcile exactly, traces
almost all resolve, hard-rule prohibitions hold everywhere sampled, and most
version claims re-verify against primary sources. But it is not ready to be
finalized: **two subtasks (P2.16, P2.17) direct implementation of the core
dependency graph on an invented node/edge vocabulary that contradicts the
foundation (§7.2), the Phase 1 trait contract (P1.08), and the Phase 3 schema
(P3.01)**; a Phase 3 subtask is circularly dependent on Phase 4; and Gate 5
ownership is split across Phases 8, 9 and 10 with a handover (P8.32) that
contradicts the ledger's own linear phase order. Those five High findings must
be fixed and re-reviewed before finalization.

## Counts by severity

| Severity | Count |
|---|---|
| Critical (would make a release decision unsafe) | 0 |
| High (a claim a subtask would act on, or a missing proof for a gate) | 5 |
| Medium (stale detail a re-verify rule would catch) | 3 |
| Low (precision polish or already-flagged open verification) | 10 |
| **Total** | **18** |

Severity per `README.md`: Critical = would make a release decision unsafe;
High = a claim a subtask would act on, or a missing proof for a gate;
Medium = stale detail a re-verify rule would catch;
Low = precision polish or already-flagged open verification.

## Verified-and-passed (so the findings below are read in proportion)

- **Counts:** 355 subtasks by `## P<N>.<nn>` headings — 33/32/33/32/32/32/32/33/32/32/32,
  exactly as claimed; sequences complete per phase, no duplicates, no gaps.
  Acceptance checkboxes in phase ledgers: **1,528, all `- [ ]`, 0 `- [x]`**
  (the single `- [x]` in the tree is `README.md:61`, documentation of the
  convention, not a checked box). CHECKLIST boxes total 361
  (33/32/33/28/34/34/34/34/33/33/33); grand total 1,889.
- **Subtask template:** all 355 subtasks carry objective, trace, inputs, steps,
  acceptance criteria, owner, dependencies, verification, risks — except
  P6.02 and P6.27, which lack a `Deliverable` line (L-04).
- **Traces:** every `system_design §` and `main.md §` reference in all 55 ledger
  files resolves to a real section — except the two invented-vocabulary traces
  in H-01/H-02 (the section numbers exist; the *contents* attributed to them
  do not). The only `main.md §1` mentions are correct negative examples
  (P0.29, P2.30, Phase 0 PLAN/CONTEXT/CHECKLIST) stating that no §1 exists.
  All 355 dependency/input cross-references resolve to real subtask IDs
  (0 dangling). ADR-001–012 and OQ-01–OQ-35 are all mentioned; P0.14 records
  all 12 ADRs as PROPOSED; P0.28 maps all 35 OQs to owners.
- **Foundation-internal counts re-checked against `system_design.md` and all
  correct:** §7.2 nine node types / eight relationship types / six edge
  provenance fields; §7.3 eight unresolved-dependency cases; §8.1 ten inputs;
  §8.3 three modes; §8.4 ten fallback conditions; §8.5 six result values +
  five scope fields (18/42/24 example); §9.1 four signals / five states / two
  properties / 10-cycle deadline; §9.2 six semantics; §9.3 five scenario
  parts and exactly four signals never declared in §9.1
  (`machine.door_open`, `robot.fault`, `plc.start_machining`,
  `robot.load_complete`); §10.1 twelve operations / eight capabilities;
  §11.1 thirteen manifest fields; §14.2 ten protocol rows; §14.3 ten
  scenarios; §14.4 seven mutations; §5.6 six operators; §15.1 four strategies
  (+ optional search-based E); §15.2 four formulas + seven additional
  measures; §17 eight winner criteria; §6.2 thirteen modules; §3.1 seven
  not-defensible differentiators; §5.2 Model A six states; main.md 518 lines,
  system_design.md 2,110 lines, context 2,689 lines — all as claimed.
- **Hard rules:** no safety/certification claim, no CellGuard use except the
  prohibition itself, no universal vendor-neutrality claim, no
  reduced-time-proves-safe claim, no unqualified PASS — every hit sampled is
  a prohibition, a negation, or a scoped definition. No "70% faster" target
  anywhere except as a prohibited example.
- **Research re-verified (see iteration-log.md for URLs/statuses):** Rust
  1.100.1, SQLite 3.54.1, Beremiz v1.6.2 (2026-11-08), CODESYS Test Manager
  5.2.0.0 (11 Nov 2026), PLCSIM Advanced V8.0, TIA Test Suite V21, CODESYS
  V3.5 SP22 (real; 24 Mar 2026), NIST SP 800-82 Rev. 4 (Initial Public Draft,
  21 Sep 2026; comments due 30 Nov 2026; Rev. 3 still in force), Dantas
  Zenodo v1.5.2 — **CONFIRMED, see L-01 ruling** — arXiv:2609.18994 (50
  programs / 83 variants, submitted 17 Jul 2026), ISSRE 2023 DOI resolves.
  jsonrpc-core 18.0.0 unmaintained (carried; lib.rs notice cited, not
  re-fetched by me).

---

## HIGH

### H-01 — P2.16 invents the §7.2 node types (wrong graph vocabulary)

- **File:** `ledger/phase-02-project-ingestion/ledger_phase_2.md:348`
  (`## P2.16 — Build the dependency graph nodes (9 node types)`; list at step 1, line ~354)
- **What is wrong:** the subtask directs the implementer to create nodes "typed
  as one of the nine node types: ProgramUnit, FunctionBlock, Function, Variable,
  Type, Task, IO, Library, Config" and traces this list to "system_design §7.2".
  **§7.2's actual nine node types are: Project, POU, Function block instance,
  Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test**
  (verified in `system_design.md` §7.2 and in `docs/context/07-…md`, which
  lists the correct nine). Only `Variable` (and arguably `Task`) overlap.
  `ProgramUnit`, `Function`, `Type`, `Library`, `Config` appear nowhere in §7.2.
- **Why it matters:** the dependency graph is the central data structure. This
  subtask would build it on a vocabulary that contradicts the Phase 1 trait
  contract (P1.08, which records the correct §7.2 types) and the Phase 3 schema
  (P3.01, which records the correct types verbatim and states "no other node
  or edge type exists in v0.1"). The Phase 2 graph could not satisfy the Phase 3
  schema, and P2.30's own audit ("node types (P2.16) … match §7.2 exactly")
  would fail by construction. The Phase 2 CHECKLIST box for P2.16 ("all nine
  node types") does not spell the types, so the checklist alone cannot catch it.
- **Fix:** replace the P2.16 list with the §7.2 nine verbatim (Project, POU,
  Function block instance, Variable, PLC task, Physical I/O, Robot signal,
  Interface contract, Test); correct the trace; spell the nine types in the
  Phase 2 CHECKLIST box. Related: P2.16 step 4 cites "P2.18" for the supported
  subset — the supported-subset subtask is P2.19 (P2.18 is provenance/confidence;
  see L-09).

### H-02 — P2.17 invents the §7.2 relationship types (wrong edge vocabulary)

- **File:** `ledger/phase-02-project-ingestion/ledger_phase_2.md:369`
  (`## P2.17 — Build the dependency graph edges (8 relations)`; list at step 1, line ~375)
- **What is wrong:** the subtask directs edges "typed as one of the eight
  relations: CALLS, READS, WRITES, INSTANTIATES, USES_TYPE, SCHEDULED_IN,
  BOUND_TO, DEPENDS_ON", traced to "system_design §7.2". **§7.2's actual eight
  relationship types are: Calls, Reads, Writes, Schedules, Maps to I/O,
  Implements contract, Exercises, Asserts.** Only CALLS/READS/WRITES overlap;
  `INSTANTIATES`, `USES_TYPE`, `SCHEDULED_IN`, `BOUND_TO`, `DEPENDS_ON` are
  invented. The contract/test relations (`Implements contract`, `Exercises`,
  `Asserts`) — the ones P3.10 is built to extract — do not exist in P2.17's set.
- **Why it matters:** same as H-01, for edges: the Phase 2 graph cannot carry
  the contract/test edges Phase 3 requires, and P3.01's "no other edge type
  exists in v0.1" rule is violated by the Phase 2 build itself. The invented
  list was not copied from context 07 (which has the correct eight) — it was
  invented by the Phase 2 builder despite the correct source being cited in the
  trace line.
- **Fix:** replace the P2.17 list with the §7.2 eight verbatim; correct the
  trace; spell the eight relations in the Phase 2 CHECKLIST box for P2.17.

### H-03 — P3.10 is circularly dependent on Phase 4 (Gate 2 can close on placeholders)

- **File:** `ledger/phase-03-change-impact/ledger_phase_3.md:209`
  (`## P3.10 — Extract contract and test edges (Implements contract, Exercises, Asserts)`)
- **What is wrong:** P3.10 depends on P4.01 (Phase 4 contract schema) and P4.11
  (Phase 4 test-scenario format), while Phase 4 entry requires Phase 3 exit
  (Gate 2) per `MASTER_LEDGER.md` §2. Phase 3 cannot complete until Phase 4
  has frozen artefacts, and Phase 4 cannot start until Phase 3 has exited.
  The subtask's escape hatch — "if Phase 4 has not frozen them, record the
  dependency as unmet and use the §9.1/§9.3 illustrative sketches only as
  placeholders, labelled as such" — means Gate 2 can be passed with the
  contract/test edges built on illustrative sketches that the ledger itself
  (P4.09, Phase 4 RESEARCH §2) records as inconsistent (four undeclared signals).
- **Fix:** either move the contract/test-edge extraction to Phase 4 (after
  P4.01/P4.11), or state explicitly in the MASTER Phase 3 exit gate that Gate 2
  may close with P3.10's dependency recorded unmet and the edges marked
  placeholder — and require re-execution of P3.10 once P4.01/P4.11 freeze.
  Do not leave the circularity implicit.

### H-04 — Gate 5 ownership is split across Phases 8, 9 and 10; P8.32's handover contradicts the phase order

- **Files:**
  - `ledger/phase-08-multiple-backends-level-3/ledger_phase_8.md:693`
    (`## P8.32 — Handover to the coordinator: Gate 5 close + 0.1 release-candidate assembly (no Phase 9 in this assignment)`; also header line 17)
  - `ledger/phase-08-multiple-backends-level-3/ledger_phase_8.md:5–6` (Phase 8 header claims "Gate 5, system_design §16")
  - `ledger/MASTER_LEDGER.md` §1–§2 (Phase 8 exit = second backend + Level 3; Gate 5 exit assigned to Phase 10)
- **What is wrong:** (a) P8.32 hands Phase 8 over to "the coordinator for Gate 5
  close" and states as a handover condition that "there is no Phase 9 in this
  assignment" — but the assembled ledger contains Phase 9, `MASTER_LEDGER.md`
  orders work 0 → 10, and P9.01 consumes Phase 7/Phase 3/Phase 5 outputs that
  pass through Phase 8. The "no Phase 9" text is a leftover from the parallel
  build assignment, now false in the assembled ledger. (b) Gate 5 work is
  claimed in three places with no single owner: Phase 8 runs the Gate 5
  baseline comparisons, audits, external review and RC assembly (P8.18–P8.28);
  Phase 9 re-runs benchmark comparisons and writes its own benchmark report
  (P9.11, P9.28–P9.29); Phase 10 writes "the Gate 5 independent-evaluation
  plan" (P10.02) *after* Phase 8 already ran the Gate 5 evaluation, and renders
  the go/no-go verdict (P10.10). (c) The MASTER phase map and the Phase 8 file
  disagree about Phase 8's scope: MASTER says Phase 8 exit is "second backend
  executing the same contracts; Level 3 validation demonstrated via existing
  simulation", while the Phase 8 file executes the full Gate 5 programme.
- **Fix:** rewrite P8.32 to hand over to Phase 9; name one phase as Gate 5 owner
  (or state explicitly that Phase 8 *executes* Gate 5 evaluation, Phase 9
  extends it, and Phase 10 *re-verifies and verdicts* it — and align the MASTER
  phase map with that); delete the "no Phase 9" condition from the header and
  P8.32 step 3.

### H-05 — Phase 8 and Phase 9 rebuild the same benchmark core with no cross-references

- **Files:**
  - Corpus: P8.21 (`ledger_phase_8.md:460`, "Create the controlled revision-pair
    benchmark corpus (§15.3)") vs P9.14/P9.15 (`ledger_phase_9.md:327/350`,
    "Build the controlled revision-pair corpus builder" / "Create corpus run #1")
  - Ground truth: P8.23 (`ledger_phase_8.md:504`) vs P9.13 (`ledger_phase_9.md:304`)
  - Metrics: P8.19 (`ledger_phase_8.md:416`) vs P9.12 (`ledger_phase_9.md:281`)
  - Harness: P8.18 (`ledger_phase_8.md:393`, groups A–D) vs P9.11
    (`ledger_phase_9.md:258`, groups A–D plus E)
- **What is wrong:** the same four work products are built in both phases with
  **zero cross-references in either direction** (grep for `P8.21`/`P8.23` in
  Phase 9 returns nothing; grep for `P9.` in Phase 8 returns nothing). Nothing
  states whether Phase 9 reuses, extends, or rebuilds Phase 8's corpus, ground
  truth, metrics, or harness. Two independently built corpora could diverge,
  and the Gate 5 verdict would then rest on different evidence in Phase 8 and
  Phase 9. This violates `README.md`'s rule: "No duplicated subtasks across
  phases: cross-reference the owning subtask ID instead."
- **Fix:** state a reuse/extend rule (e.g. P9.14 builds the corpus *builder* on
  P8.21's corpus v1; P9.12 implements P8.19's definitions; P9.13 applies P8.23's
  procedure; P9.11 extends P8.18's harness with group E) and add the
  cross-references in both directions — or delete the duplication and keep one
  owning subtask per product.

---

## MEDIUM

### M-01 — rusqlite 0.43.0: "no confirmed release date" is false as of the cut-off

- **Files:** `ledger/MASTER_LEDGER.md:62`; `ledger/phase-00-product-freeze/RESEARCH.md:37,126`;
  `ledger/phase-01-rust-foundation/RESEARCH.md:40,87`;
  `ledger/phase-01-rust-foundation/ledger_phase_1.md:324,340` (P1.14)
- **What is wrong:** the ledger repeatedly states that rusqlite 0.43.0 has "no
  confirmed release date" and must not be pinned on that basis. **crates.io
  shows rusqlite 0.43.0 released 2026-11-15** (checked by me via the crates.io
  API: latest versions 0.43.0 2026-11-15, 0.42.0 2026-11-11, 0.41.1
  2026-10-28) — thirteen days *before* the 28 Nov 2026 cut-off. The builders
  saw 0.43.0 on docs.rs but did not check crates.io, the primary source for a
  release date.
- **Impact:** the pin of 0.42.0 remains defensible, but the stated reason is
  wrong, and P1.14 step 1 ("do not pin 0.43.0 unless its release date is
  confirmed from the primary source in this step") is now satisfiable — the
  date *is* confirmed. At implementation time an engineer following P1.14
  would now be entitled to pin 0.43.0, and the ledger gives no guidance on
  whether to do so.
- **Correct value:** rusqlite **0.43.0, published 2026-11-15** (crates.io).
  Fix: correct the claim in all five places and record a decision — stay on
  0.42.0 with a reason, or re-pin to 0.43.0.

### M-02 — Phase 3 CHECKLIST bundles six subtasks into one box; P3.06–P3.09 have no individual exit-gate box

- **File:** `ledger/phase-03-change-impact/CHECKLIST.md` (28 boxes for 32 subtasks)
- **What is wrong:** the extraction-rules box reads "Evidence: extraction rules
  (P3.05–P3.10)" — one checkbox covers six subtasks (data, control,
  call-graph/FB-instance, task/scheduling, I/O-mapping, contract/test edges).
  P3.06, P3.07, P3.08 and P3.09 have no individual box anywhere in the
  checklist. The 28th box is an extra exit-gate-review item with no subtask.
  By contrast every other phase's checklist names each subtask individually
  (P0: 33/33, P1: 32/32, P2: 33/33, P4–P7: all subtasks named, P8–P10: all named).
- **Impact:** the Phase 3 exit gate can be ticked complete without individual
  evidence for four of the six extraction-rule subtasks — the exact subtasks
  whose rules feed the conservative-selection guarantee.
- **Fix:** split the bundled box into six boxes (P3.05, P3.06, P3.07, P3.08,
  P3.09, P3.10), or record explicitly that the bundle is intentional and name
  the evidence each subtask must contribute.

### M-03 — Subtask ID order is not the work order in 7 of 11 phases (20 forward dependencies, incl. one circular pair)

- **Files:** `ledger/phase-03-change-impact/ledger_phase_3.md` (P3.06→P3.17,
  P3.10→P4.01/P4.11 — see H-03); `ledger/phase-04-contracts-test-specification/ledger_phase_4.md`
  (P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16, P4.14→P4.18);
  `ledger/phase-06-evidence-pipeline/ledger_phase_6.md` (P6.13→P6.16);
  `ledger/phase-07-cnc-machine-tending/ledger_phase_7.md` (P7.01→P7.27,
  P7.24→P7.27); `ledger/phase-08-multiple-backends-level-3/ledger_phase_8.md`
  (P8.13→P8.14, P8.18→P8.21, P8.19→P8.21/P8.23, P8.21→P8.23, P8.27→P8.28);
  `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md`
  (P9.11→P9.14/P9.15, P9.12→P9.13); `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md`
  (P10.09→P10.23).
- **What is wrong:** 20 dependency edges point at later-numbered subtasks (same
  phase) or a later phase. `README.md` says "Complete subtasks in ID order
  unless a subtask's Dependencies say otherwise" — so the dependencies govern,
  but the plan as numbered is not executable in order in most phases. Sharpest
  instances: **P8.27 ↔ P8.28 is circular** — P8.27 (external review) needs
  "P8.28 (draft report for reviewers)" as an input, while P8.28 (RC assembly)
  depends on "P8.01–P8.27". Neither can be done first as written. **P7.01**,
  the phase's first subtask (reconcile the three CNC state models), depends on
  P7.27 (the Gate 0 representative project, near the end of the phase) — the
  phase cannot progress in order and its first subtask cannot close until near
  its last. **P9.12** implements the metrics before P9.13 defines the
  ground-truth procedure the metrics' denominators depend on; **P9.11** builds
  the harness before P9.14/P9.15 build the corpus it runs.
- **Fix:** renumber or re-sequence the affected subtasks so dependencies flow
  forward in ID order (never renumbering existing IDs lightly — prefer adding
  explicit "work in dependency order, not ID order" sequencing notes per phase,
  and break the P8.27/P8.28 circle by splitting P8.28 into a draft-report
  subtask that precedes P8.27 and a final-assembly subtask that follows it).
  Several subtasks already handle their forward dependency gracefully in prose
  (P4.04, P3.10); the finding is about the plan's ordering as a whole, not
  about any single prose acknowledgement.

---

## LOW

### L-01 — Dantas Zenodo v1.5.2: RULED CONFIRMED (the known conflict is settled)

- **Files:** `ledger/phase-09-advanced-intelligence-mutation/RESEARCH.md`
  (R-P9-02: "did not confirm v1.5.2"); `ledger/phase-10-pilot-verification-release-hardening/RESEARCH.md`
  (R-P10-05: "v1.5.2 … UNVERIFIED by this pass"); `ledger/phase-08-multiple-backends-level-3/RESEARCH.md`
  §6–§7 ("UNVERIFIED until a specific Zenodo release is named" / "re-verify the
  release exists"); vs `ledger/phase-02-project-ingestion/RESEARCH.md` §8,
  `ledger/phase-03-change-impact/RESEARCH.md` §1, `ledger/phase-05-execution-backends/RESEARCH.md`
  §1 (v1.5.2 stated as verified, carried from context 05).
- **Ruling:** the builder who said "verified via Zenodo API" was right; the
  builder who said "not confirmed" was wrong. **I checked the Zenodo API
  myself** (`GET https://zenodo.org/api/records/24573176`, HTTP 200):
  id 24573176, **version 1.5.2**, publication_date **2026-11-27**, DOI
  **10.5281/zenodo.24573176**, title "A Benchmark Suite with Semantics-Qualified
  Expected Verdicts for Formal Verification of IEC 61131-3 Programs", creators
  Dantas, Cordeiro, Junior, concept DOI 10.5281/zenodo.21642385, `is_last: true`
  (index 15). The record description confirms "117 benchmarks over 186 program
  variants (25 textual LD, 88 graphical LD, 58 ST, 7 FBD, 5 SFC, 3 IL)" and the
  v1.2.0 exclusion ("58 benchmarks generated by language models … removed in
  this version"), which supports the ledger's "never v1.2.0" rule. The DOI
  resolves (https://doi.org/10.5281/zenodo.24573176 → 200).
  The duplicate-v1.5.0 warning is also real: record **24573144 is a second
  record labelled v1.5.0, dated 2026-11-27** (the other v1.5.0, record 24496492,
  is dated 2026-11-24) — which vindicates the ledger's pin-by-record/DOI rule.
- **Fix:** adopt the pin (record 24573176 / DOI 10.5281/zenodo.24573176) and
  correct R-P9-02 / R-P10-05 / Phase 8 RESEARCH §6–§7 from UNVERIFIED to
  VERIFIED with this review as the source. No subtask's *action* changes.

### L-02 — Beremiz v1.6.2 upstream release date: now confirmed (closes a flagged open item)

- **Files:** `ledger/phase-00-product-freeze/RESEARCH.md` §3 ("upstream release
  date … not independently verified … corroborated, not independently verified
  from upstream"); `ledger/phase-02-project-ingestion/RESEARCH.md` §4
  ("not independently verified in this pass") — vs `ledger/phase-03-change-impact/RESEARCH.md`
  §2, `ledger/phase-05-execution-backends/RESEARCH.md` §1,
  `ledger/phase-07-cnc-machine-tending/RESEARCH.md` §4,
  `ledger/phase-08-multiple-backends-level-3/RESEARCH.md` §1 ("VERIFIED …
  GitHub releases … v1.6.2 released 08 Nov 2026").
- **Ruling:** **confirmed by me via the GitHub API** (Beremiz/Beremiz releases):
  **v1.6.2, published 2026-11-08** (v1.6.1 2026-10-31, v1.6.0 2026-09-13).
  The P0/P2 "corroborated only" labelling is now closable; the P3/P5/P7/P8
  "VERIFIED" labelling was right.
- **Fix:** correct P0 RESEARCH §3 and P2 RESEARCH §4 to VERIFIED with the
  GitHub release date; P2.28's re-verification task can be closed.

### L-03 — P5.20 title says "seven criteria"; §17 has eight

- **File:** `ledger/phase-05-execution-backends/ledger_phase_5.md:425`
  (`## P5.20 — Freeze the spike comparison criteria (seven criteria)`;
  objective line repeats "the seven §17 criteria").
- **What is wrong:** system_design §17 lists **eight** winner-criteria bullets
  (real-source access; controller semantics; automated execution; I/O control;
  deterministic initialisation; trace collection; licensing/redistribution
  feasibility; contributor accessibility — verified by me). The subtask's own
  step 1 admits this in parentheses ("Eight items are listed in §17's bullet
  list; record all of them") and its acceptance criteria correctly require all
  eight. The Phase 5 RESEARCH §3 count note explicitly warns "do not cite
  'seven criteria' as the §17 list" — the subtask title does exactly that.
- **Fix:** retitle to "(eight criteria)" and correct the objective line. The
  body and acceptance criteria are already right.

### L-04 — P6.02 and P6.27 lack a Deliverable field (template deviation)

- **Files:** `ledger/phase-06-evidence-pipeline/ledger_phase_6.md:47` (P6.02,
  hash-algorithm spike) and `:589` (P6.27, GitLab/Jenkins integrations). All
  other 353 subtasks have a `Deliverable / output` line; these two go from
  Steps straight to Acceptance criteria.
- **Fix:** add the Deliverable line (P6.02: the hash-algorithm decision record
  or open-status record; P6.27: the GitLab/Jenkins integration specifications).
  The deliverables are inferable from the acceptance criteria, so this is
  polish, not a missing work product.

### L-05 — P0.28 step 1 attributes OQ-07/OQ-19/OQ-18 to "P0.29" — the work is in P0.28 itself

- **File:** `ledger/phase-00-product-freeze/ledger_phase_0.md:614` (P0.28, step 1)
- **What is wrong:** step 1's coverage map says "OQ-07/OQ-19 P0.29 (this
  subtask — confidence semantics, see step 2)" and "OQ-18 P0.29 (step 2)".
  P0.29 is the foundations-audit subtask (destroyed diagrams, missing §1,
  orphan markers) and contains no confidence-semantics or analysis-versioning
  content. The content *is* present — in **P0.28 step 2** ("Record OQ-07/OQ-19
  (confidence semantics)… Record OQ-18 (analysis versioning)…"). The pointer
  says P0.29; it should say P0.28.
- **Fix:** correct "P0.29" to "P0.28" in step 1 (two places). Coverage itself is
  complete — no OQ is actually unowned (later owners P1.24 for OQ-18 and
  P2.17/P2.18/P3.03 for OQ-07/OQ-19 also exist).

### L-06 — P0.24 routes OQ-21 and the scenario suite to "Phase 3" — contracts are Phase 4

- **File:** `ledger/phase-00-product-freeze/ledger_phase_0.md:522` (P0.24,
  steps 4 and 6)
- **What is wrong:** step 4 says OQ-21 is "owned by Phase 3 contract work" and
  step 6 records the §14.3 scenario suite as "illustrative inputs to Phase 3".
  There is no contract work in Phase 3 (change-impact); the canonical-machine
  freeze is owned by P4.03 and P7.01 (per `MASTER_LEDGER.md` §4), and the
  scenario suite is consumed by Phase 4 (contracts/test spec) and Phase 7
  (CNC suite). The risk line repeats the error ("OQ-21 is a Phase 3 entry
  condition").
- **Fix:** change "Phase 3" to "Phase 4" in steps 4 and 6 and the risk line
  (P3.28 does record the inconsistency as a DES note, but the *freeze decision*
  is Phase 4/7).

### L-07 — P9.32 title parenthetical describes the wrong phase

- **File:** `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md:741`
  (`## P9.32 — Handover to Phase 10 (advanced intelligence + mutation)`)
- **What is wrong:** "advanced intelligence + mutation" is Phase 9's own title;
  Phase 10 is pilot verification + release hardening. The body is correct
  (hands over to Phase 10).
- **Fix:** retitle "(pilot verification + release hardening)".

### L-08 — Phase 8 RESEARCH §5 repeats the SIMIT "regression workflows" wording the ledger forbids

- **File:** `ledger/phase-08-multiple-backends-level-3/RESEARCH.md:49` (§5 table,
  Product row: "SIMIT — simulation, testing, regression workflows, virtual
  commissioning, controller coupling (per the foundations)")
- **What is wrong:** P0.05's acceptance criterion is "No 'regression workflows'
  claim for SIMIT appears", and the Phase 0 CHECKLIST repeats it. The §5 row
  reprints the wording — attributed to the foundations and immediately flagged
  UNVERIFIED in the next row (OQ-11), so it is not asserted as a verified
  capability — but the forbidden string still appears as a product description
  in a RESEARCH table, where a grep or a careless reader will find it stated.
- **Fix:** reword the Product row to "SIMIT — simulation, testing, virtual
  commissioning, controller coupling (per the foundations; 'regression
  workflows' wording NOT restored — see OQ-11)".

### L-09 — P2.16 step 4 cites the wrong subtask for the supported subset

- **File:** `ledger/phase-02-project-ingestion/ledger_phase_2.md:348` (P2.16, step 4)
- **What is wrong:** "nodes are built from the importer's supported subset
  (P2.18)" — P2.18 is "Attach provenance and confidence to graph edges
  (OQ-07 / OQ-19)". The supported-subset / unsupported-construct subtask is
  **P2.19** ("Report unsupported constructs explicitly").
- **Fix:** change "(P2.18)" to "(P2.19)".

### L-10 — TIA Test Suite pattern links point at v20 docs for a V21 product

- **Files:** `ledger/phase-03-change-impact/RESEARCH.md` §2;
  `ledger/phase-04-contracts-test-specification/RESEARCH.md` §1
  (links `https://docs.tia.siemens.cloud/r/en-us/v20/tia-portal-test-suite/…`
  for system-test and application-test introductions).
- **What is wrong:** the cited pattern pages are the **v20** documentation set,
  while the ledger pins Test Suite **V21**. The Arrange–Wait–Assert (system
  test) vs Arrange–Act–Assert (application test) distinction itself is correct
  and corroborated by Siemens' V21 release page (search result: Test Suite V21,
  system test via OPC UA; application test for S7-1500 and S7-1200 G2 with
  PLCSIM Advanced V8.0).
- **Fix:** re-point the links at the V21 docs set at implementation time (or
  note that the pattern was verified against the v20 pages and must be
  re-confirmed against v21).

---

## Gaps checked and NOT found (no finding)

- **Go/no-go gate:** all five main.md §12 evidence items have owning subtasks
  (P10.05–P10.09) and a verdict subtask with the stop condition first (P10.10);
  Phase 0 (P0.19) carries the gate in full. No verdict is pre-judged.
- **Gate 0 spikes A/B/C:** planned in P0.17, run in P5.17/P5.18/P5.19, criteria
  in P5.20, decision in P5.21.
- **§8.5 result semantics:** the six values and five scope fields are
  reproduced consistently (P3.23, P3.24, P5.31, P6.16, P6.17); the
  never-unqualified-PASS rule appears in every phase header sampled.
- **ADR-001–012 / OQ-01–OQ-35:** full coverage (see "Verified-and-passed").
  Thin spots are genuine ownership, not gaps: OQ-31's corpus creator is owned
  by P8.21/P9.15 (blocked-or-built rule); OQ-34/OQ-35 are foundations-owner
  items by design.
- **Licence (OQ-04):** recorded UNDECIDED in P0.20, with the Gate 5 licensing
  audit circularity explicitly recorded (P0.20, P8.26); no open-source claim
  is made anywhere as decided.
- **Handover subtasks:** present as the last subtask of every phase except
  Phase 8 (see H-04) — P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32,
  P7.33, P9.32, P10.32 all hand to the next phase.

## What a re-review must confirm

1. P2.16/P2.17 rebuilt on the §7.2 vocabulary verbatim, with the Phase 2
   CHECKLIST boxes spelling the types.
2. H-03 resolved (P3.10 moved or the Gate 2 exit gate amended).
3. H-04 resolved (P8.32 hands to Phase 9; one Gate 5 owner named; MASTER map aligned).
4. H-05 resolved (reuse/extend rule + cross-references between Phase 8 and Phase 9).
5. M-01 corrected (rusqlite 0.43.0 date 2026-11-15; pin decision recorded).
6. M-02 corrected (Phase 3 CHECKLIST split into per-subtask boxes).
7. M-03 addressed (sequencing notes and the P8.27/P8.28 circle broken).
8. L-01 applied (Dantas v1.5.2 pin adopted; R-P9-02/R-P10-05 corrected).
