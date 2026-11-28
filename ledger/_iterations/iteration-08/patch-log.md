# Workcell CI Ledger v9 — Patch Log, Iteration 08

**Patcher:** the v9 patcher (did not review v8). **Date:** 28 November 2026.
**Source:** `_iterations/iteration-08/findings.md` + `iteration-log.md`, read in full.
**Result:** all 3 findings applied (M-01, L-01, L-02). Nothing deferred.
**Ledger version after this patch: v9 — NOT FINALIZED.** No `FINALIZATION.md` was
written; a fresh independent review must return zero findings before finalization.
**No subtask ID was renumbered. No subtask was added or removed. No checkbox was
added, removed, or ticked.** Counts are unchanged: **358 subtasks, 1,520 acceptance
boxes, 361 checklist boxes, 1,881 total, 0 checked** (verified below).
One count DID change, deliberately and restated in the ledger: forward
Dependencies edges **23 → 24** (see M-01 §c, P7.07). README rule 3 was updated
to 24 with the v9 history note; MASTER states no forward count.

## Files changed

- `ledger/phase-03-change-impact/ledger_phase_3.md` (P3.11, P3.20, P3.31)
- `ledger/phase-04-contracts-test-specification/ledger_phase_4.md` (P4.33)
- `ledger/phase-07-cnc-machine-tending/ledger_phase_7.md` (P7.07, P7.12–P7.18, header note)
- `ledger/phase-09-advanced-intelligence-mutation/ledger_phase_9.md` (P9.01, P9.02, P9.09, P9.15)
- `ledger/phase-10-pilot-verification-release-hardening/ledger_phase_10.md` (P10.06, P10.18, P10.25, P10.27)
- `ledger/MASTER_LEDGER.md` (status v9, v9 patch line, §3 parenthetical, §4 "it is v9")
- `ledger/README.md` (v9 patch line, rule 3 forward count 23→24, rule 4 parenthetical, "in v9 are unchecked")
- `ledger/_iterations/iteration-08/patch-log.md` (this file)

The iteration-08 `findings.md` and `iteration-log.md` were NOT edited.

---

## M-01 (it-08) — M-02 (it-07) only partially fixed: one re-pointing wrong, free-text Dependencies/Inputs lines survive — APPLIED

### (a) P9.01's wrong re-pointing — corrected after independent verification

The reviewer claimed P3.20 is a consumer of the supported-subset record and the
record is produced in Phase 2 (P2.19/P2.20). I verified this myself by reading
all three subtasks in full rather than taking the reviewer's word:

- **P2.19** ("Report unsupported constructs explicitly"): Inputs cite
  "P2.02–P2.04 (supported subset)"; deliverable is unsupported-construct
  reporting + tests. It consumes the subset definition and reports what falls
  outside it.
- **P2.20** ("Record vendor-subset limits"): deliverable is
  `20_vendor_subsets.md` — per-vendor coverage tables (CODESYS / Siemens /
  Beremiz element coverage). This IS the supported-subset record.
- **P3.20** ("Evaluate completeness (pipeline step 7)"): deliverable is a
  completeness-check specification and verdict format; its own Inputs cite
  "supported-subset record from the ingestion phase" as something it consumes.
  Consumer, not producer. Confirmed: the reviewer was right.

**Change** — `phase-09-advanced-intelligence-mutation/ledger_phase_9.md:48`
(Dependencies):
- Old: `P7.27 (Gate 0 authorised project — source of the CNC reference program); P3.20, P5.02 (supported-subset records) — verify at start which subset is actually frozen; if none is frozen, record that as a blocker, do not invent one.`
- New: `P7.27 (Gate 0 authorised project — source of the CNC reference program); P2.19, P2.20 (supported-subset record — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04); P5.02 (backend capability-declaration table — backend capabilities only, not the language subset) — verify at start which subset is actually frozen; if none is frozen, record that as a blocker, do not invent one.`

P5.02 is kept, labelled as the backend-capability half only (its title, verified:
"Freeze the backend capability-declaration table (eight capabilities)"). The
"verify at start / blocker" hedge is unchanged. No stale `P3.20, P5.02
(supported-subset` string remains anywhere in the ledger (grep: 0 hits).

### (b) P9.02 — both lines re-pointed

**Change** — `ledger_phase_9.md:56` (Inputs) and `:71` (Dependencies):
- Inputs old: `P9.01; the frozen supported-language subset (Gate 0 / Phase 3 record); Dantas 2026 timer-semantics finding (§3.3).`
- Inputs new: `P9.01; P2.19, P2.20 (the frozen supported-language subset — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04); P5.02 (backend capability-declaration table, for the backend-capability half); Dantas 2026 timer-semantics finding (§3.3).`
- Dependencies old: `P9.01; Gate 0 supported-subset record.`
- Dependencies new: `P9.01; P2.19, P2.20 (the supported-subset record); P5.02 (backend capability-declaration table).`

The "Gate 0 / Phase 3 record" misattribution is gone: neither Gate 0 nor Phase 3
produces the record (Gate 0 decides the first language/backend/scenario, OQ-01
still OPEN; Phase 3 consumes the subset via P3.20/P3.31, now both ID'd). Grep for
`Gate 0 / Phase 3 record` and `Gate 0 supported-subset record`: 0 hits.

### (c) Six further free-text Dependencies lines — all re-pointed

| Subtask | File:line | Old free text | New (owning IDs verified) |
|---|---|---|---|
| P7.07 | phase-07 `:180` | `P7.03, P7.06; Gate 0 process spec/profile` | `P7.01 (via P7.27 for the Gate 0 source), P7.03, P7.06 — the process specification + execution profile is the Gate 0 external input held and applied by P7.01.` |
| P9.09 | phase-09 `:232` | `P9.08; backend capability test.` | `P9.08.` (free text removed — see below) |
| P9.15 | phase-09 `:373` | `P8.21, P9.14; Gate 0 authorised project (external input).` | `P8.21, P9.14; P7.27 (the Gate 0 authorised project — the project itself is an external input; the record of it is P7.27's).` |
| P10.06 | phase-10 `:165` | `Gate 0 project (external input); P9.15.` | `P7.27 (the Gate 0 project — the project itself is an external input; the record of it is P7.27's); P9.15.` |
| P10.18 | phase-10 `:442` | `RC deployment/configuration; P10.16.` | `P8.33 (the RC deployment/configuration); P10.16.` |
| P10.27 | phase-10 `:650` | `RC documentation set; P10.21, P10.22.` | `P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32 (the RC documentation set — the Phases 0–9 handover packs); P10.21, P10.22.` |

Owner verification (each read in full, not taken from the finding):
- **P7.07 → P7.01:** P7.01's objective is to decide the canonical machine from
  the integrator's process specification; its Dependencies already carry
  "Gate 0 integrator process specification (OQ-30, P7.27)". P7.07's step 2
  selects deadlines "from the process specification + the backend's execution
  profile" — the spec P7.01 holds and applies.
- **P9.09 → removed:** P9.08's design *requires* a toolchain capability test
  (OQ-24 gate, step 2) but does not run it; P9.09's own step 1 *runs* the test.
  A subtask cannot depend on its own step-1 output. The free text was deleted
  from Dependencies, and the Inputs line was reworded to state the test is run
  in step 1 (see §d). P9.09 box 1 ("The capability-test result is recorded
  before any measurement code") is consistent with in-step production.
- **P9.15 / P10.06 → P7.27:** P7.27's deliverable is the representative-project
  status record; its step 2 lists the dependent subtasks. The patcher's own
  P9.01/P9.04/P9.07 mapping of the same artefact to P7.27 confirms the pattern.
- **P10.18 → P8.33:** P8.33's title is "Assemble the final honest, reproducible
  0.1 release candidate (Gate 5 deliverable)". P10.16 already maps "RC codebase"
  to P8.33 and P10.19 maps "RC process records" to P8.33. The old "(Phases 5–6
  outputs)" attribution in the Inputs line was itself wrong and is corrected in
  §d: the RC deployment configuration is an RC artefact assembled by P8.33.
- **P10.27 → ten handover subtasks:** the same pattern as the patcher's own
  P10.11 fix ("Phases 0–9 outputs" → P0.33, P1.32, P2.33, P3.32, P4.32, P5.32,
  P6.32, P7.33, P8.32, P9.32), verified identical to P10.11's Inputs/Dependencies
  lines (`ledger_phase_10.md:266, :281`).

**Forward-edge consequence of the P7.07 fix (restated, not hidden):** the
Dependencies line names P7.27 ("via P7.27 for the Gate 0 source"), and the
ledger's graph convention treats every P-ID in a Dependencies line as an edge —
as it does for P7.01's identical "Gate 0 integrator process specification
(OQ-30, P7.27)" and P7.24's "P7.21, P7.27". This adds a genuine forward
same-phase edge **P7.07→P7.27** (24 forward Dependencies edges, was 23; 0
cross-phase). It is genuine, not a parser artefact: P7.27's own step 2 lists
P7.07 among the subtasks that "cannot close without it" (P7.01, P7.07, P7.24),
and P7.01/P7.24 already carried the same edge. Consequences applied:
- New sequencing note on P7.07 (`ledger_phase_7.md`, after Dependencies):
  "complete P7.27 before closing this subtask with real deadlines — the process
  specification comes from the Gate 0 representative project via P7.01; if no
  specification exists, record deadlines OPEN per step 4. Work in dependency
  order, not ID order." (Tagged v9, M-01 it-08.)
- Phase 7 header sequencing note updated (`ledger_phase_7.md:17`): it enumerated
  the P7.27-needing subtasks as P7.01 and P7.24 only and omitted P7.07; it now
  reads "P7.01 cannot close until the Gate 0 representative project (P7.27)
  exists, P7.07 needs P7.27 for real deadlines (OPEN if none exists), and P7.24
  needs P7.27." (Tagged v2, M-03; v9, M-01 it-08.)
- README rule 3 updated: "24 forward dependencies" with the history note "the
  v8 count was 23 — the M-01 it-08 fix adds P7.07→P7.27". MASTER states no
  forward count (grep: only README rule 3).

### (d) Nine free-text Inputs lines — all re-pointed

| Subtask | File:line | Old free text | New (owning IDs verified) |
|---|---|---|---|
| P3.20 | phase-03 `:425` | `P3.14–P3.19; supported-subset record from the ingestion phase.` | `P3.14–P3.19; P2.19, P2.20 (supported-subset record from the ingestion phase — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04).` |
| P3.31 | phase-03 `:655` | `P3.25; supported-language subset from the ingestion phase.` | `P3.25; P2.19, P2.20 (supported-language subset from the ingestion phase — the per-vendor coverage tables; the subset itself is defined in P2.02–P2.04).` |
| P9.02 | phase-09 `:56` | see §b above | see §b above |
| P9.09 | phase-09 `:217` | `P9.08; the backend's coverage capability test result.` | `P9.08; the toolchain capability test for coverage on the frozen backend — run in step 1 of this subtask (its result is produced here, not consumed from another subtask).` |
| P9.15 | phase-09 `:358` | `P9.14; P8.21 corpus v1 (extended by this run); the Gate 0 authorised representative PLC project (if it exists); the CNC reference program and §14.3 scenarios.` | `P9.14; P8.21 corpus v1 (extended by this run); P7.27 (the Gate 0 authorised representative PLC project, if it exists); P7.10–P7.19 (the CNC reference program and its §14.3 ten-scenario suite).` |
| P10.06 | phase-10 `:150` | `Gate 0 project record (if any); P8.21/P9.15 corpus record.` | `P7.27 (Gate 0 project record, if any); P8.21/P9.15 corpus record.` |
| P10.18 | phase-10 `:427` | `The RC deployment/configuration (Phases 5–6 outputs); P10.16 dependency audit.` | `P8.33 (the RC deployment/configuration — the RC assembled by P8.33, not a Phase 5–6 output as such); P10.16 dependency audit.` |
| P10.25 | phase-10 `:589` | `P10.11–P10.14 (scope, versioning, reproducibility, bundle audit); the RC codebase.` | `P10.11–P10.14 (scope, versioning, reproducibility, bundle audit); P8.33 (the RC codebase).` |
| P10.27 | phase-10 `:635` | `The RC documentation set (Phases 0–9 docs outputs); context 02 OQ-06 note.` | `P0.33, P1.32, P2.33, P3.32, P4.32, P5.32, P6.32, P7.33, P8.32, P9.32 (the RC documentation set — the Phases 0–9 handover packs); context 02 OQ-06 note.` |

Owner verification: P9.15's "P7.10–P7.19" follows P9.07's Inputs pattern
verbatim ("P7.27 (CNC reference program via the Gate 0 project) and P7.10–P7.19
(its §14.3 ten-scenario suite)"); P10.25's P8.33 follows P10.16's own
Dependencies mapping of "the RC codebase" to P8.33; P3.31's objective ("tied to
the supported PLC language and runtime semantics") and step 3 make the subset a
genuine input.

### (e) P7.12–P7.18 — P5.12/P5.13 added — APPLIED

**Change** — `ledger_phase_7.md`, 14 lines (7 Dependencies + 7 Inputs):
`; P5.23; P6.31` → `; P5.12, P5.13, P5.23; P6.31` on lines 294, 315, 336, 357,
377, 398, 420 (Dependencies) and 280, 302, 323, 344, 365, 385, 406 (Inputs).
The Inputs lines had the identical narrowing (P7.10/P7.11 Inputs already carry
"P5.12, P5.13, P5.23 (backend + test doubles)"), so both lines were fixed, not
just Dependencies. Total "P5.12, P5.13, P5.23" occurrences in the phase-7 ledger
is now 18: the 14 fixed lines + the 4 pre-existing P7.10/P7.11 lines.

Owner verification: P5.12 is "Specify the robot test double (discrete-event
model)", P5.13 is "Specify the CNC test double (discrete-event model)", P5.23
is "Deliver the Gate 3 execution half". P5.23 does not transitively cover the
doubles — its Dependencies are P4.25, P4.27, P5.01, P5.21 (read in full).
P7.16 step 1 and P7.17 step 1 invoke the robot test double's states directly,
and P7.19 step 2 executes the suite "through the backend with the §10.4 test
doubles (P7.23)". P7.12–P7.18 now match P7.10/P7.11 exactly. No forward edge
added (all three IDs are earlier-phase). P7.23 itself is untouched: per
findings observation 2, whether the scenarios should also depend on P7.23 (the
built doubles) is a sequencing-design question for a future round, not part of
this fix.

### Two additional same-class fixes found by the whole-ledger sweep

1. **P7.07 Inputs** (`ledger_phase_7.md:166`) — not in the reviewer's nine, but
   the same artefact its Dependencies line now IDs: old `P7.03, P7.06; the
   integrator's process specification + execution profile (Gate 0).` → new
   `P7.01, P7.03, P7.06; the integrator's process specification + execution
   profile (Gate 0 external input, held and applied by P7.01).`
2. **P3.11 Inputs** (`ledger_phase_3.md:237`) — the sweep's only further
   genuine defect: old `P3.04; ingestion-phase fingerprinting.` → new
   `P3.04; P2.08 (ingestion-phase fingerprinting).` Owner verified by reading
   P2.08 ("Implement fingerprinting (project hash + configuration hash)") in
   full. The reviewer's filter passed this line because it carries P3.04; the
   fingerprinting artefact itself had no ID. Dependencies left as `P3.04` —
   the Dependencies line had no free text.

### M-01 status: APPLIED (all five parts + 2 sweep extras)

---

## L-01 (it-08) — P4.33's verification method spot-checks three edges while box 2 asserts every edge — APPLIED

**Choice:** the every-edge requirement is the true one. Box 2 and step 2 both
state it, and P4.33 exists precisely to prevent a sketch-carried edge slipping
through — a three-edge spot-check could pass a record in which only 3 of N
edges were re-derived. Box 2 and step 2 were NOT weakened.

**Change** — `phase-04-contracts-test-specification/ledger_phase_4.md:725`
(verification method):
- Old: `Read the re-executed P3.10 record against the frozen P4.01/P4.11 documents: spot-check three edges (one Implements contract, one Exercises, one Asserts) and confirm each cites the frozen schema/format, not a sketch section.`
- New: `Read the re-executed P3.10 record against the frozen P4.01/P4.11 documents: check EVERY Implements contract / Exercises / Asserts edge in the record — every edge, not a sample — and confirm each cites the frozen schema/format, not a sketch section; any edge still carried over from the §9.1/§9.3 sketches is listed as a blocker. Record the number of edges checked.`

Evidence: grep `spot-check three edges` over the ledger (excl. `_iterations/`):
0 hits. P4.33 still carries 4 boxes; box 2 and step 2 unchanged.

### L-01 status: APPLIED

---

## L-02 (it-08) — MASTER §3 and README rule 4 "Phases 8 and 10" parenthetical omits Phase 4 / P4.33 — APPLIED

**Change** — `MASTER_LEDGER.md:59` (§3) and `README.md:114–119` (rule 4):
- Old: `… (last in execution; in Phases 8 and 10 the final-assembly subtask P8.33/P10.33 is numbered after the handover but executes before it) …`
- New: `… (last in execution; in Phases 4, 8, and 10 a subtask numbered after the handover — P4.33 in Phase 4, the final-assembly subtasks P8.33/P10.33 in Phases 8 and 10 — executes before it) …`

P4.33 is not a "final-assembly subtask", so the parenthetical was reworded to
cover "a subtask numbered after the handover" generally rather than extending
the final-assembly label to Phase 4. P4.33 was not renumbered.

**Grep for any other incomplete enumeration of post-handover subtasks:**
- `Phases 8 and 10` — 0 remaining hits outside the two fixed sentences (the
  two hits are the fixed sentences themselves, which now read "in Phases 4, 8,
  and 10 … in Phases 8 and 10" for the final-assembly pair).
- `P8.33/P10.33` — only the two fixed sentences.
- `numbered after the handover` — P4.33 sequencing note (`ledger_phase_4.md:703`),
  P8.33 (`ledger_phase_8.md:747`), P10.33 (`ledger_phase_10.md:795`), Phase 8
  header (`ledger_phase_8.md:18`), and the two fixed sentences — all complete
  and correct for their own phase.
- `last in execution` — Phase 10 PLAN.md:98 ("P10.32 is last in execution
  although P10.33 is numbered after it") is a Phase-10-only statement, complete
  as written, not an enumeration; plus the two fixed sentences.
- `last subtask` — only the three Phase 3/4/5 RESEARCH.md lines describing the
  FlexCore template's *format*, explicitly excluded (as in it-08).

### L-02 status: APPLIED

---

## Status updates to v9

- `MASTER_LEDGER.md:3`: `Status: v8` → `Status: v9 — NOT FINALIZED. Under independent review.`
- `MASTER_LEDGER.md:60`: "it is v8 under review" → "it is v9 under review".
- `README.md:73`: "in v8 are unchecked" → "in v9 are unchecked".
- v9 patch line added at the top of both files (after the v8 line), pointing at
  this patch log. Still NOT FINALIZED.
- History figures in MASTER:37 / README:77–83 are untouched: they record what
  v8 added (P4.33's 4 boxes / 1 checklist box), which is historical fact, and
  v9 adds no subtask and no box.

---

## Verification (re-derived with fresh scripts written for this patch)

**Counts** (`/tmp/verify-v9.py`, line-start method — a line whose stripped form
starts with `- [ ]` is one box):
- Subtasks: **358** — per phase 33/32/33/32/33/32/32/33/33/32/33; sequences
  complete per phase, 0 duplicates, 0 gaps.
- Acceptance boxes: **1,520** — per phase 130/133/132/119/131/128/137/148/136/160/166.
- CHECKLIST boxes: **361** — per phase 33/32/33/32/34/33/33/33/33/32/33.
- Grand total: **1,881**. Checked boxes (line-start `- [x]`, phase ledgers +
  CHECKLISTs + MASTER + README): **0**. (The single `- [x]` in the tree is
  `README.md:69`, inline documentation of the convention, not a line-start box.)
- P4.33 still carries exactly 4 boxes; Phase 4 still 131 acceptance boxes.

**Dependency graph** (same script; ranges expanded, `None`-form = empty, slash
notation read as both IDs, Tarjan SCC):
- Dependencies-only: **0 cycles, 0 dangling refs, 0 self-loops, 0 cross-phase
  forward edges**.
- Forward same-phase Dependencies edges: **24** (was 23) — the it-07 22 +
  P4.32→P4.33 + P7.07→P7.27 (this patch, genuine — see M-01 §c). Every one of
  the 24 sources carries a sequencing note (P7.07's added by this patch).
- Union (Dependencies + Inputs): exactly the **4** genuinely-broken SCCs
  iteration-03–07 ruled on — {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15,
  P5.26}, {P8.21, P8.22, P8.23}. P4.33 is in no SCC.
- Forward Inputs-only refs: exactly the **5** it-03–07 listed (P3.10→P4.01,
  P3.10→P4.11, P3.18→P4.01, P3.30→P4.16, P4.15→P5.26), all labelled
  non-prerequisites.

**Whole-ledger free-text sweep** (all 358 Dependencies + 358 Inputs lines,
two independent passes: (1) keyword-masked dump — every P-ID masked to `ID`,
lines flagged on Phase/Gate/record/subset/spec/project/RC/documentation/
codebase/corpus/program/scenario/profile/environment/RESEARCH/context/manifest/
bundle/crate/paper/test/§/Dantas/ISSRE/Zenodo/TIA/CODESYS; (2) complementary
leftover-word sweep — IDs, ranges, § refs, context refs, RESEARCH.md,
CHECKLIST.md, backticked file names and parentheticals stripped, remaining
words ≥4 letters listed). Every flagged line was read and classified. Result:
**zero remaining free-text Dependencies/Inputs lines naming a phase or a record
without an owning subtask ID**, except the justified lines listed below.

**Stale-string greps** (excl. `_iterations/`): `P3.20, P5.02 (supported-subset`,
`Gate 0 / Phase 3 record`, `Gate 0 supported-subset record`, `Phases 5–6
outputs`, `RC documentation set; P10.21`, `RC deployment/configuration; P10.16`,
`Gate 0 process spec/profile` (line-end), `backend capability test.`,
`spot-check three edges`, `23 forward`, `Status: v8`, `it is v8` — **0 hits each**.

**Iteration-07 fixes stay fixed:** P4.33 + Phase 4 CHECKLIST item + P4.32
handover wiring (Inputs `P4.01–P4.31, P4.33`) + later-gate check intact;
P4.01/P4.11 boxes still trigger-recording only; the four wrong-phase corrections
(P6.07, P6.08, P8.18, P9.16, P10.01) and the other 54 re-pointed lines unchanged
except as M-01 (it-08) directs; `_iterations/ITERATION_LOG.md` exists
(it-08 round not yet added — that is the reviewer's / next round's record, not
this patch's).

---

## Justified lines (the complete list — each is a parenthetical, a source reference, an external input, or a line already ID'd)

These are the only Dependencies/Inputs lines the sweep leaves with free text
after the fix. Each was checked individually.

1. **P1.01 Dependencies** — `P0.33 (Phase 1 entry condition met)`: the benign
   parenthetical sanctioned by it-07 M-02.
2. **Section / context / RESEARCH / paper references** (source documents, not
   subtask outputs): all Phase 0 Inputs; first-subtask section-only Inputs
   (P3.01, P5.01, P6.01, P9.01); RESEARCH.md refs (P0.30, P1.03, P1.12, P1.14,
   P2.03–P2.05, P2.31, P3.16–P3.17, P3.28–P3.29, P4.08, P4.18, P5.04–P5.09,
   P5.19, P5.28–P5.29, P8.01–P8.04, P8.14, P8.22, P9.03, P9.10, P9.16, P10.12,
   P10.19–P10.20); context-file refs (P3.03, P3.25, P4.03, P4.10, P8.07
   "context 06", P8.12 "context 11", P10.30 "context 14", P2.13, P6.02, P9.06,
   P9.12, P10.27 "context 02 OQ-06 note"); named-paper / methodology refs
   (P3.06 Rothermel & Harrold, P9.08/P9.10 ISSRE 2023, P9.13/P9.17 Dantas
   ground-truth method, P9.02 Dantas timer-semantics finding, P1.02 Cargo Book,
   P9.01 STMutants taxonomy, P8.23 Dantas methodology precedent); section refs
   (P3.05 §5.1, P3.07 §7.3, P3.08 §6.3, P3.09 §7.2, P3.21 §8.3, P9.25 §8.4,
   P10.11 main.md §6, P2.30 foundation documents, P0.31 system_design/main.md/
   context files, P9.06/P9.12 §15.2 formulas, P9.21 §11.1 manifest fields).
3. **Parenthetical labels attached to an ID in the same line** (the label
   describes the ID'd artefact, it is not a separate reference): P1.01 Inputs,
   P1.04, P1.15, P1.16, P1.21, P1.24–P1.26, P1.29, P2.01, P2.03, P2.05, P2.33,
   P3.04, P3.06, P3.13, P3.14, P3.18, P3.19, P3.30 ("as a cross-reference, not
   a dependency"), P4.01, P4.15 (same), P4.33, P5.03, P5.20, P5.22, P5.23,
   P5.27, P6.03, P6.06 ("referenced, not rebuilt here"), P6.07, P6.08, P6.11,
   P6.12, P6.18, P6.29, P6.32, P7.10, P7.11, P7.21, P7.22, P7.24, P7.25, P7.33,
   P8.02, P8.03, P8.09–P8.11, P8.17, P8.18, P8.21, P8.31, P8.32, P8.33, P9.04,
   P9.05, P9.07, P9.11, P9.12, P9.14, P9.15, P9.19, P9.21, P9.23, P9.29 ("the
   corpus" is covered by the same line's P9.11–P9.15 range), P9.31, P9.32,
   P10.01, P10.02, P10.03, P10.06, P10.07, P10.08, P10.09, P10.11, P10.12,
   P10.13, P10.15, P10.18, P10.20, P10.21, P10.22, P10.23, P10.24, P10.25,
   P10.27, P10.30, P10.32.
4. **Genuinely external inputs with no producing subtask:** P5.17/P5.18 Inputs
   and P8.02/P8.03 Dependencies (authorised/licensed TIA/CODESYS environments);
   P9.16 Dependencies (Zenodo release availability); P10.05 Inputs/Dependencies
   (interview records — Dependencies name P0.19, the assignment record);
   P10.17 Inputs (licence record, if any — OQ-04 UNDECIDED, no producing
   subtask); P1.27 Inputs ("all Phase 1 dependencies" — the external crates
   themselves); P10.16 Inputs (dependency manifests, Cargo.lock / equivalents —
   artefacts of the future implementation, no owning subtask in a docs-only
   ledger); P10.14 Inputs (one complete RC run bundle — same class: produced
   by the human build following P10.25's procedure, not by any ledger subtask);
   P3.12 Inputs (two project revisions, baseline + candidate, with
   fingerprints — the external project under analysis, not a subtask output;
   P3.12 defines the change-set format and consumes no snapshot).
5. **P9.30 Inputs** — "P9.29 report; the corpus; the relevance sets; the mutant
   records." The corpus and relevance sets are outputs of subtasks named in the
   depended-upon P9.29's Inputs (corpus: P9.15, extending P8.21; relevance
   sets: P9.13); the mutant records have no single owning subtask — they are
   produced across the corpus build and comparison runs (P9.14/P9.15/P9.20–
   P9.23, all inside P9.29's Inputs range) — naming one ID would repeat the
   M-01(a) wrong-owner error. The artefacts travel with the P9.29 report P9.30
   reviews. Not re-pointed, deliberately.
6. **None-form Dependencies lines (12):** P0.01, P3.01, P3.17, P3.29, P4.01,
   P4.08, P5.01, P6.01, P7.28, P8.04, P8.23, P9.10 — first-subtask,
   parallel-work, verification-spike, and method-definition lines, as recorded
   in it-08.
7. **Sibling-line coverage:** P7.01 Inputs (process-spec text covered by its
   Dependencies line carrying P7.27); P3.10 Inputs (the §9.1/§9.3 sketches are
   labelled PLACEHOLDER and explicitly NOT dependencies, with P4.01/P4.11 IDs;
   see the Gate 2 rule in MASTER §2).
8. **Hedge / condition sentences attached to ID'd lines** (not artefact
   references): P9.01 "verify at start which subset is actually frozen; if none
   is frozen, record that as a blocker"; P9.08 Dependencies "If no backend
   coverage capability is recorded, the design records that as the blocker.";
   P9.09 Inputs "run in step 1 of this subtask (its result is produced here,
   not consumed from another subtask)"; P10.05 "verify at start whether any
   exist; if none exist, record that."
9. **"All Phase N deliverables" alongside a P-ID range** (handover subtasks —
   the range IS the ID): P0.32, P0.33, P1.31, P1.32; the handover CHECKLIST
   lines naming "CHECKLIST.md exit-gate evidence" with ID'd exit-gate records
   (P6.32, P7.33, P8.32, P9.32, P10.32).

---

## Summary

| Finding | Severity | Status |
|---|---|---|
| M-01 (it-08) — M-02 (it-07) only partially fixed | Medium | **APPLIED** — (a) P9.01 P3.20→P2.19/P2.20, verified by reading P2.19/P2.20/P3.20; (b) P9.02 both lines; (c) 6 Dependencies lines; (d) 9 Inputs lines; (e) P5.12/P5.13 added to P7.12–P7.18 (Dependencies + Inputs); + 2 same-class sweep extras (P7.07 Inputs, P3.11 Inputs → P2.08) |
| L-01 (it-08) — P4.33 verification method vs box 2 | Low | **APPLIED** — verification method now requires the every-edge check; box 2 / step 2 unchanged |
| L-02 (it-08) — "Phases 8 and 10" parenthetical omits Phase 4 / P4.33 | Low | **APPLIED** — MASTER §3 + README rule 4 extended; no other incomplete enumeration found |

**Deferred: none. Open for the next round:** the it-08 observations that are
not findings (not touched): P7.23 consumption by scenarios (observation 2),
P9.11's "P9.14/P9.15" slash notation (observation 5), P8.26's "Phase 1–7
dependencies" coverage (observation 6), P9.21's "(pinned environment record)"
label (observation 7), P4.33's Inputs naming P3.10 for both the original and
the re-executed record (observation 9), and the Dantas Zenodo pin re-verification
gap (observation 4 / iteration-log §3).
