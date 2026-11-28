# Workcell CI Ledger v7 → v8 — Iteration-07 Patch Log

**Date:** 28 November 2026. **Patcher:** patch agent (did not write the iteration-07 review).
**Source findings:** `_iterations/iteration-07/findings.md` (0 Critical, 0 High,
2 Medium, 1 Low — 3 findings) and `_iterations/iteration-07/iteration-log.md`,
both read in full before patching.
**The iteration-07 files themselves were NOT edited** (findings.md /
iteration-log.md mtimes 28 Nov 2026 09:17, pre-dating this patch).
**Status after patch:** ledger is **v8 — NOT FINALIZED**. No `FINALIZATION.md`
written; a fresh independent review must return zero findings before
finalization.

## Count changes (re-counted by line-start counting, fresh parser)

| Count | v7 | v8 | Change |
|---|---|---|---|
| Subtasks (`## P<N>.<nn>` headings) | 357 (33/32/33/32/32/32/32/33/33/32/33) | **358 (33/32/33/33/32/32/32/33/33/32/33)** | +1: new P4.33 (M-01 it-07; sequence continued, nothing renumbered) |
| Acceptance boxes (line-start `- [ ]`) | 1,516 (130/133/132/119/127/128/137/148/136/160/166) | **1,520 (130/133/132/119/131/128/137/148/136/160/166)** | +4: P4.33 carries 4 boxes (Phase 4: 127 → 131) |
| CHECKLIST boxes (line-start) | 360 (33/32/33/32/33/33/33/33/33/32/33) | **361 (33/32/33/32/34/33/33/33/33/32/33)** | +1: new Phase 4 CHECKLIST item for P4.33 (Phase 4: 33 → 34) |
| Grand total | 1,876 | **1,881** | +5 |
| Checked boxes (line-start `- [x]`) | 0 | **0** | All boxes stay unchecked |
| Forward same-phase Dependencies edges | 22 | **23** | +1: P4.32→P4.33 (M-01; P4.33 executes before the handover but is numbered after it) |
| Dependencies lines with no P-ID (non-`None`) | 13 | **0** | All 13 resolved (M-02) |
| Dependencies lines naming a phase in free text | 55 (incl. the benign P1.01 parenthetical) | **1 (P1.01 only — the benign parenthetical the finding sanctions)** | 54 replaced with IDs + P10.01 (56th line, see M-02) + P3.04 (same class) |

Files edited (10): `MASTER_LEDGER.md`, `README.md`,
`phase-03-change-impact/ledger_phase_3.md`,
`phase-04-contracts-test-specification/ledger_phase_4.md`,
`phase-04-contracts-test-specification/CHECKLIST.md`,
`phase-04-contracts-test-specification/PLAN.md`,
`phase-05-execution-backends/ledger_phase_5.md`,
`phase-06-evidence-pipeline/ledger_phase_6.md`,
`phase-07-cnc-machine-tending/ledger_phase_7.md`,
`phase-08-multiple-backends-level-3/ledger_phase_8.md`,
`phase-09-advanced-intelligence-mutation/ledger_phase_9.md`,
`phase-10-pilot-verification-release-hardening/ledger_phase_10.md`.
Files created (2): `_iterations/ITERATION_LOG.md` (L-01),
`_iterations/iteration-07/patch-log.md` (this file).

## M-01 (it-07) — The P3.10 re-execution has a closer — APPLIED

**Fix chosen:** a new subtask, **P4.33 — "Verify the P3.10 re-execution and
clear the Gate 2 PLACEHOLDER status"**, appended at the end of
`phase-04-contracts-test-specification/ledger_phase_4.md` (continues the
Phase 4 sequence P4.01–P4.32; no subtask renumbered). It is the closer the
finding asks for: 4 acceptance boxes asserting the re-executed record
exists (location + date), every edge re-derived against the frozen schema /
format (none carried over from the §9.1/§9.3 sketches), the Gate 2
PLACEHOLDER status recorded as cleared (status + location + date), and the
cleared record listed in the P4.32 handover pack. Owner role is named:
**Analysis engineer (Phase 3 owner — the P3.10 owner role)**, with the
Phase 4 Architect confirming the record. Verification method: read the
re-executed record against the frozen P4.01/P4.11 documents, spot-checking
one Implements contract, one Exercises, and one Asserts edge.

**Wiring (so the closer is actually checked, not just written):**

| Wiring point | File | Change |
|---|---|---|
| P4.33 itself | `phase-04-.../ledger_phase_4.md` | New subtask, 4 boxes, Dependencies P4.01, P4.11, P3.10 |
| Phase 4 CHECKLIST | `phase-04-.../CHECKLIST.md` | New item evidencing the re-executed record + cleared status (P4.33); Phase 4 checklist 33 → 34 |
| P4.32 handover | `phase-04-.../ledger_phase_4.md` | Inputs/Dependencies now P4.01–P4.31, P4.33; step 1 lists the P4.33 note; box 1 lists it; step 4 must-not-assume forbids consuming sketch-based edges until P4.33 says so; sequencing note records the forward edge P4.32→P4.33 (the 23rd) |
| Later gate | `MASTER_LEDGER.md` §2 + `phase-05-.../ledger_phase_5.md` header | Phase 4 exit gate now includes "P3.10 re-execution verified and the Gate 2 placeholder cleared (P4.33)"; Phase 5 entry is "Phase 4 exit met", so the Phase 5 entry gate checks it; Phase 5 header now consumes "the P3.10 re-execution verification (P4.33) — only re-derived P3.10 edges, never sketch-based ones" |
| Trigger pointers | `ledger_phase_4.md` P4.01 step 5, P4.11 step 5; `ledger_phase_3.md` P3.10 step 5 + sequencing note; Phase 4 header cross-references; `MASTER_LEDGER.md` §2 Phase 3 exit | Each now names P4.33 as the verifier ("verified by P4.33") |
| Phase 4 PLAN.md | `phase-04-.../PLAN.md` | Ledger range P4.01–P4.32 → P4.01–P4.33; scope + component table + §5 interfaces + §6 sequencing (P4.33 before the handover, handover last) + §7 roles (Analysis engineer owns P4.33) |

**Why P4.31 was NOT changed:** P4.31's four conditions are per-contract
freeze conditions; the placeholder clearing is a phase-exit condition, not
a per-contract one. It is asserted by P4.33 + the Phase 4 CHECKLIST item +
the P4.32 handover, and checked by the Phase 4 exit gate and the Phase 5
entry gate — the fix the finding's text asks for ("wired into the Phase 4
CHECKLIST and the P4.32 handover, and checked by a later gate"). Adding a
fifth condition to P4.31 would also have forced a second forward edge
(P4.31→P4.33) for no added assurance.

**No dependency cycle (the PLACEHOLDER break is kept):** P4.33 depends on
P4.01, P4.11 (frozen schema/format) and P3.10 (the re-executed record).
P3.10 carries no dependency on P4.33 — its Dependencies stay P3.04, its
Inputs still name P4.01/P4.11 as non-prerequisites, and its sequencing note
still says "no Phase 4 dependency". Evidence (fresh graph parser over
Dependencies + Inputs, ranges expanded, Tarjan SCC): the union SCCs are
exactly the 4 genuinely-broken groups iteration-07 recorded
({P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26},
{P8.21, P8.22, P8.23}) — **P4.33 is in no SCC**; Dependencies-only graph:
0 cycles, 0 dangling refs, 0 self-loops, 0 cross-phase forward edges.

**P4.01 box 4 / P4.11 box 4 are NOT presented as evidence:** both boxes
still read as trigger-recording only ("the P3.10 re-execution trigger is
recorded"). P4.33's risks line states this explicitly.

**Evidence:** `grep -c "^## P4\."` Phase 4 = 33; P4.33 block has 4
line-start `- [ ]` boxes; `grep -c "^[[:space:]]*- \[ \]"` Phase 4 ledger
= 131 (was 127); Phase 4 CHECKLIST = 34 (was 33); `grep -n "P4.33"`
over the ledger (excl. `_iterations/`) hits the ledger, CHECKLIST, PLAN,
Phase 5 header, and MASTER — all intended.

## M-02 (it-07) — Free-text phase dependencies replaced with owning subtask IDs — APPLIED

**Scope as patched:** all 55 Dependencies lines the finding counts, **plus
two more the same defect covers**: P10.01 ("Gate 4 implementation (Phase
8)") — a 56th line the finding did not count, fixed because the "(Phase 8)"
label is not benign (it names the wrong phase for the Gate 4 implementation
and no owning subtask) — and P3.04 ("ingestion-phase normalized model") —
same defect class, lowercase compound, no phase number. Total **63
Dependencies lines changed**: 54 of the finding's 55 (the 55th, P1.01, is
the benign parenthetical and needed no change) + P10.01 + P3.04 + the 7
no-P-ID lines that carry no phase text (P7.27, P7.28, P8.04, P9.10, P10.05,
P10.16, P10.19 — the other 6 no-P-ID lines are inside the 55). Every matching
**Inputs** line of the same subtasks was fixed with the same mapping, so
the two lines agree and the Inputs-side graph check covers them too (63
subtasks touched in total: P3.04; P6.06–P6.12, P6.18, P6.19, P6.29; P7.04,
P7.06, P7.09–P7.19, P7.21, P7.23, P7.25, P7.27, P7.28; P8.01–P8.06, P8.09–
P8.11, P8.17, P8.18, P8.21, P8.25, P8.26, P8.31; P9.01, P9.04, P9.05, P9.07,
P9.08, P9.10, P9.11, P9.16, P9.18, P9.19, P9.21, P9.24; P10.01, P10.05,
P10.11, P10.13, P10.15, P10.16, P10.19). Every replacement ID was verified
to exist and to be in the named phase (fresh parser: 0 dangling refs).

**Mapping table (Dependencies line; Inputs line carries the same IDs):**

| Subtask | Free text replaced | Owning subtask ID(s) now named |
|---|---|---|
| P3.04 | ingestion-phase normalized model | P2.10 |
| P6.06 | Phase 1/2 snapshot outputs | P2.09, P2.10, P2.22 |
| P6.07 | Phase 4 impact outputs | P3.04, P3.14, P3.18, P3.20 |
| P6.08 | Phase 4 selection outputs | P3.21, P3.22 |
| P6.09 | Phase 4 test specs | P4.11, P4.22 |
| P6.10 | Phase 5 trace outputs | P5.24, P5.25 |
| P6.11 | Phase 5 backend capabilities | P5.02 |
| P6.12 | Phase 4 contracts/tests | P4.05, P4.14, P4.18 |
| P6.18 | Phase 4 contracts/tests | P4.05, P4.14, P4.18 |
| P6.19 | Phase 1/2 snapshots | P2.09, P2.22 |
| P6.29 | Phase 5 execution | P5.23, P5.26 |
| P7.04 | Phase 4 contracts | P4.01, P4.02, P4.09 |
| P7.06 | Phase 4 contract schema | P4.01 |
| P7.09 | Phase 4 test schema | P4.11 |
| P7.10 | Phase 5 backend/doubles; Phase 6 bundle | P5.12, P5.13, P5.23; P6.31 |
| P7.11 | Phase 5; Phase 6 | P5.12, P5.13, P5.23; P6.31 |
| P7.12–P7.18 | Phase 5; Phase 6 | P5.23; P6.31 |
| P7.19 | Phase 5 reset capability; Phase 6 | P5.02, P5.23; P6.31 |
| P7.21 | Phase 5 backend; Phase 4 tests; Phase 6 | P5.23; P4.11; P6.31 |
| P7.23 | Phase 5 | P5.01, P5.26 |
| P7.25 | Phase 6 | P6.31 |
| P7.27 | Gate 0 (coordinator) | P0.19 |
| P7.28 | RESEARCH.md §2 | None — justified (see below) |
| P8.01–P8.03 | Phase 5 adapter interface | P5.01 (RESEARCH.md §n + Gate 0 authorised-environment notes kept as cross-references, not dependencies) |
| P8.04 | RESEARCH.md §6 | None — justified (see below) |
| P8.05, P8.06 | Phase 5 | P5.01 |
| P8.09 | Phase 6 | P6.01 |
| P8.10 | Phase 7 | P7.10–P7.19, P7.21 |
| P8.11 | Phase 6 | P6.18–P6.20 |
| P8.17 | Phase 7 | P7.10–P7.19, P7.22 |
| P8.18 | Phase 4; Phase 6 | P3.21, P3.22; P6.08, P6.31 |
| P8.21 | Phase 1/2 | P2.09, P2.22 |
| P8.25 | Phase 6 P6.29 | P6.29 (redundant "Phase 6" dropped) |
| P8.26 | Phase 1–7 dependencies | P1.20, P1.27 |
| P8.31 | Phase 6/7 ledgers | P6.32, P7.33 |
| P9.01 | Phase 7 CNC reference program; Phase 3/5 supported-subset records | P7.27; P3.20, P5.02 (the "None (first subtask)" prefix is dropped — the subtask does consume cross-phase outputs; the verify-at-start / blocker instruction is kept verbatim) |
| P9.04 | Phase 5 backend adapter; Phase 7 reference program | P5.01, P5.23; P7.27 |
| P9.05 | Phase 4 test suite; Phase 5 backend | P4.22; P5.23, P5.29 |
| P9.07 | Phase 7 CNC reference program and scenario suite | P7.27; P7.10–P7.19 |
| P9.08 | Phase 5/8 backend capability records | P5.02, P8.05 |
| P9.10 | ISSRE 2023 paper text | None — justified (see below) |
| P9.11 | Phase 3/4 selection implementation | P3.14, P3.18, P3.19, P3.21, P3.22, P4.28 |
| P9.16 | Phase 1/3 importer | P2.02, P2.23 (Zenodo availability kept as an external-input note) |
| P9.18 | Phase 3 dependency graph/impact report | P3.04, P3.14 |
| P9.19 | Phase 4 test catalog | P4.22 |
| P9.21 | Phase 5 pinned environment | P5.11, P5.29 |
| P9.24 | Phase 3/4 mode implementation | P3.21, P4.24 |
| P10.01 | Gate 4 implementation (Phase 8) | P6.31 |
| P10.05 | Gate 0 interview work (external input) | P0.19 (interviews themselves stay labelled an external input) |
| P10.11 | Phases 0–9 outputs | P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32 |
| P10.13 | Phase 6 evidence pipeline | P6.01, P6.02, P6.03, P6.05 |
| P10.15 | Phase 7 outputs | P7.06, P7.10–P7.19, P7.27 |
| P10.16 | RC codebase | P8.33 |
| P10.19 | RESEARCH.md R-P10-02; RC process records | P8.33 (RESEARCH.md ref kept as a research cross-reference) |

**Reasoning notes for the mappings above (so a re-review can check each):**

- **Wrong phase labels corrected, not just re-pointed (4 cases).** The named
  artefacts belong to a different phase than the free text claimed:
  P6.07 "Phase 4 impact outputs" → Phase 3 (dependency graph P3.04, impact
  closure P3.14, contract mapping P3.18, completeness P3.20 — Phase 4
  produces no impact outputs); P6.08 "Phase 4 selection outputs" → Phase 3
  (selection modes P3.21, fallback P3.22); P8.18 "Phase 4 selection outputs"
  → the same P3.21/P3.22; P9.16 "Phase 1/3 importer" → Phase 2 (the
  Workcell CI importer is P2.02 + the `workcell import` CLI P2.23; neither
  Phase 1 nor Phase 3 has an importer). P10.01 "Phase 8" → Phase 6 (Gate 4
  is Phase 6's exit, MASTER §2; the Gate 4 implementation is the
  bundle-completeness check P6.31). The Inputs lines carry the same
  correction with a short "(Phase N outputs, not Phase M)" note.
- **"Phase 1/2" has no Phase 1 half (3 cases).** P6.06, P6.19, P8.21 name
  "Phase 1/2" snapshots/outputs; no Phase 1 subtask produces snapshots or a
  normalized model. The mapping resolves to the Phase 2 subtasks actually
  named in the Inputs lines (snapshots P2.09/P2.22, normalized model P2.10).
- **"Phase 6" for scenarios/bundles is P6.31 (9 cases).** P7.10–P7.19,
  P7.21, P7.25 consume "Phase 6" as the bundle that must pass for a run to
  count as evidence — that is the bundle-completeness check P6.31, whose
  Dependencies (P6.01–P6.30) transitively cover the bundle machinery.
  P7.10/P7.11 also name the doubles explicitly (P5.12, P5.13); P7.19 names
  only the `reset` capability, so it maps to the capability table P5.02
  (not the doubles); P7.12–P7.18 name only "Phase 5", so they map to the
  execution half P5.23 alone.
- **"Phase 5 backend" is P5.23 (execution half), not the decision.**
  P7.10–P7.21, P9.05 execute through the supported backend — the working
  execution path delivered by P5.23 (whose own Dependencies, P4.25/P4.27/
  P5.01/P5.21, transitively cover the interface and the first-backend
  decision). Where the line names the adapter interface itself (P8.01–
  P8.06, P7.23, P9.04) it maps to P5.01 (+P5.23/P5.26 where the line also
  names execution/the lifecycle).
- **"Phase 7 CNC reference program" is P7.27.** No subtask creates the
  program; it arrives with the Gate 0 authorised representative project
  that P7.27 secures (status record). The scenario suite is P7.10–P7.19;
  the contract is P7.06.
- **"Phases 0–9 outputs" (P10.11) is the ten handover subtasks**
  (P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32) —
  each phase's output pack as delivered by its handover. The "verify at
  start which exist" instruction is kept verbatim.
- **Justified `None` rewrites (3 — the only Dependencies lines left with no
  P-ID, all in the established `None (...)` empty form the graph parser
  treats as no dependency):** P7.28 (verification spike — only input is
  RESEARCH.md §2, a research note, not a subtask output); P8.04 (same, for
  RESEARCH.md §6); P9.10 (external input — the ISSRE 2023 paper text; no
  subtask produces it). Each keeps its original instruction (verify access
  / record-as-blocker) inside the `None (...)` note.
- **Untouched lines (listed so the re-review does not re-flag them):**
  P1.01 "P0.33 (Phase 1 entry condition met)" — the benign parenthetical
  the finding sanctions; it already carries the ID. P7.01 "Gate 0
  integrator process specification (OQ-30, P7.27); none within this phase."
  — carries P7.27; "none within this phase" is a statement, not a
  cross-phase reference. P9.02's Dependencies ("P9.01; Gate 0
  supported-subset record") and Inputs ("the frozen supported-language
  subset (Gate 0 / Phase 3 record)") still carry free text — out of scope
  for it-07 M-02, which counts Dependencies lines naming a *phase*; noted
  here for a future round, not patched.
- **P8.02/P8.03 "Gate 0 authorised TIA/CODESYS environment" notes kept:**
  they name an external authorisation, not a phase output, and each line
  now carries P5.01, so the dependency is ID-form.
- **No new forward edges from M-02:** every added edge points backwards
  (earlier phase, or earlier same-phase subtask) except the pre-existing
  ones (P8.21→P8.23, P9.11→P9.14/P9.15 — already in the 22, unchanged).

**Evidence:** fresh parser over Dependencies + Inputs (ranges expanded,
`None`-form values parsed as empty, Tarjan SCC): 0 dangling refs
(Dependencies and union), 0 self-loops, 0 cross-phase forward Dependencies
edges, forward same-phase edges 23 (the it-07 22 + P4.32→P4.33 — see M-01),
forward Inputs-only refs exactly the 5 it-07 listed (P3.10→P4.01,
P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26), union SCCs exactly
the 4 genuinely-broken groups. `grep -E "Dependencies:.*Phase [0-9]"`
over the phase ledgers now returns 1 line: P1.01 (benign). Dependencies
lines with no P-ID and not `None`-form: 0.

## L-01 (it-07) — README promised `_iterations/ITERATION_LOG.md`, which did not exist — APPLIED

**Fix chosen:** CREATED `_iterations/ITERATION_LOG.md` (the first of the
finding's two options), summarising iterations 01–07: a table (version
reviewed, findings by severity, verdict, patch version, what was fixed)
plus one line per iteration and a count-history table. It duplicates the
per-iteration logs deliberately and says so in its header; it keeps to one
line per iteration plus the table. **Nothing was invented:** every finding
count, verdict, and fix description was taken from that iteration's
`findings.md` and `patch-log.md` (severity tables: it-01 0/5/3/10=18,
it-02 0/1/0/4=5, it-03 0/0/1/2=3, it-04 0/0/2/0=2, it-05 0/0/0/1=1,
it-06 0/0/0/1=1, it-07 0/0/2/1=3; all verdicts NOT READY; patch versions
v2–v8). Two honest records carried over from the source files: the it-01
patch log claims all 18 applied, but the it-02 review re-verified them as
16 FIXED + 2 PARTIALLY FIXED (M-03, L-02), both residuals closed by the v3
patch — the summary says exactly that. README:159 now points at a file
that exists; no README wording was changed.

**Evidence:** `ls _iterations/ITERATION_LOG.md` exists; per-iteration
finding IDs in the summary were checked against each `findings.md`
(H-01–H-05/M-01–M-03/L-01–L-10 it-01; H-01/L-01–L-04 it-02; M-01/L-01–L-02
it-03; M-01–M-02 it-04; L-01 it-05; L-01 it-06; M-01/M-02/L-01 it-07).

## Verification (fresh parser, re-run after patching)

| Check | Result |
|---|---|
| Subtask headings `^## P<N>.` per phase | 33/32/33/**33**/32/32/32/33/33/32/33 = **358**; sequences complete, 0 duplicates; all 357 v7 IDs still present + P4.33; nothing renumbered |
| Acceptance boxes (line-start) per phase | 130/133/132/119/**131**/128/137/148/136/160/166 = **1,520**; P4.33 = 4 boxes; per-subtask min 3, max 6, 0 subtasks with 0 boxes |
| CHECKLIST boxes (line-start) per phase | 33/32/33/32/**34**/33/33/33/33/32/33 = **361**; grand total **1,881** |
| Checked boxes (line-start `- [x]`) | **0** in all phase ledgers + checklists |
| CHECKLIST→subtask mapping | Every one of the 358 subtasks named in ≥1 box of its phase CHECKLIST (P4.33 named by the new Phase 4 item); only boxes naming no subtask are the 3 "Exit-gate review held" items in Phases 3/4/5 (unchanged) |
| Dependency graph, Dependencies-only | 0 cycles, 0 dangling refs, 0 self-loops, 0 cross-phase forward edges, **23** forward same-phase edges (the it-07 22 + P4.32→P4.33, which carries a sequencing note) |
| Dependency graph, union (Dependencies + Inputs) | Exactly the **4** genuinely-broken groups it-07 recorded; P4.33 in no SCC; forward Inputs-only refs exactly the 5 it-07 listed |
| Dependencies lines with no P-ID | **0** non-`None` lines (the 3 justified `None` rewrites + the 8 pre-existing `None`-form lines parse as empty) |
| Stale-claim sweeps (excl. `_iterations/`) | `357 subtasks` 0; `22 forward` 0; `P4.01–P4.32` 0; `Status: v7` / `it is v7` / `in v7` 0; remaining `1,516` / `1,876` hits are only the corrected-history ranges (v3–v7), correct as written; remaining `357` hit is the Weiser 1984 citation pages "352–357", unrelated |
| MASTER + README counts | Both restated to v8 together (358 / 1,520 / 361 / 1,881; Phase 4 33 subtasks, 131/34; history ranges extended to v8); status lines v8; v8 patch lines added at the top of both |
| Iteration files | `_iterations/iteration-07/findings.md` + `iteration-log.md` unedited (mtimes 09:17, pre-dating this patch); no `FINALIZATION.md` anywhere in `ledger/` |

## Applied vs deferred

| Finding | Status |
|---|---|
| M-01 (it-07) — P3.10 re-execution has no closer | **APPLIED** (new subtask P4.33 + CHECKLIST item + P4.32 handover wiring + later-gate check; no cycle) |
| M-02 (it-07) — 55 free-text phase dependencies | **APPLIED** (63 Dependencies lines re-pointed to owning subtask IDs, incl. the 56th P10.01 line and same-class P3.04; matching Inputs lines fixed the same way; graph re-run, 0 no-P-ID lines) |
| L-01 (it-07) — README promises `_iterations/ITERATION_LOG.md` | **APPLIED** (file created, summarising iterations 01–07 from the per-iteration files only) |
| Deferred | **None.** 0 Critical, 0 High, 2 Medium, 1 Low — all 3 applied. |

**Status: v8 — NOT FINALIZED.** A fresh independent review must return zero
findings before finalization.
