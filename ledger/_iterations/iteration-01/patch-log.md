# Workcell CI Ledger v1 → v2 — Iteration-01 Patch Log

**Date:** 28 November 2026. **Patch author:** patch agent (did not write the iteration-01 review).
**Scope:** all 18 iteration-01 findings (0 Critical, 5 High, 3 Medium, 10 Low) applied; none deferred.
**Review source:** `_iterations/iteration-01/findings.md` + `iteration-log.md` (not edited by this patch).
**Status after patch:** ledger is v2, still **NOT FINALIZED**. No `FINALIZATION.md` written.

## Count changes (recorded, per patch rules)

| Count | v1 | v2 | Change |
|---|---|---|---|
| Subtasks (`## P<N>.<nn>` headings) | 355 (33/32/33/32/32/32/32/33/32/32/32) | **356 (33/32/33/32/32/32/32/33/33/32/32)** | +1: new P8.33 (M-03 split of P8.28; sequence continued, nothing renumbered) |
| Acceptance checkboxes in phase ledgers (`- [ ]`) | 1,528, 0 checked | **1,533, 0 checked** | +5: P8.33's five boxes; P8.28 draft keeps its 4 boxes |
| CHECKLIST boxes | 361 (33/32/33/28/34/34/34/34/33/33/33) | **367 (33/32/33/33/34/34/34/34/34/33/33)** | +5: M-02 split (P3 28→33); +1: P8.33 box (P8 33→34) |
| Grand total boxes | 1,889 | **1,900** | +11 |

`MASTER_LEDGER.md` and `README.md` updated to the v2 counts (status line, phase map, §1 note, §2 gates, README rule 3), each with a short "v2 patch" line at the top. No subtask ID was renumbered. All checkboxes remain `- [ ]` (unchecked).

## Decisions recorded by this patch (not in the findings verbatim)

- **M-01 pin decision:** stay on rusqlite **0.42.0**. Reason recorded in all five places: 0.43.0 was released 2026-11-15, thirteen days before the cut-off, and was not evaluated in this pass; P1.14 re-verifies at execution time and may adopt 0.43.0 (or newer) then, with the change recorded.
- **H-03 fix chosen:** the second option in the finding — Gate 2 may close with P3.10's edges marked PLACEHOLDER, with mandatory re-execution once P4.01/P4.11 freeze (triggered by new P4.01 step 5 / P4.11 step 5). P3.10 was **not** moved to Phase 4.
- **H-04 ownership ruling:** Phase 8 **owns and executes** the Gate 5 evaluation programme and assembles the 0.1 RC (draft P8.28, final P8.33); Phase 9 **extends** the evidence (benchmark report P9.28–P9.29, independent review P9.30); Phase 10 **re-verifies and verdicts** (P10.02 re-verification plan, P10.03 assessment, P10.10 verdict). Recorded in MASTER §1/§2, Phase 8 header/PLAN/CONTEXT/CHECKLIST, P8.32, P10.02, P10 PLAN/CONTEXT.
- **M-03 extra cycles found and broken:** beyond the reviewer's 20 forward edges, the dependency graph contained **5 further mutual-dependency pairs the review did not list** — P8.13↔P8.14, P8.21↔P8.23 (via P8.22), P9.12↔P9.13, P4.05↔P4.18, P10.09↔P10.23. All five are broken in this patch (see M-03 entry). After the patch the full dependency graph is **acyclic** (verified by script, see Verification).
- **L-10 extra link:** a third v20 TIA link existed in Phase 5 RESEARCH.md §1 (not listed in the finding); re-pointed to v21 with the same verification.

---

## HIGH

### H-01 — P2.16 invents the §7.2 node types — APPLIED
- **What changed:** `phase-02-project-ingestion/ledger_phase_2.md` — P2.16 trace, step 1, acceptance box 1, risk example. List replaced verbatim with the §7.2 nine (verified against `system_design.md` §7.2 and context 07): Project, POU, Function block instance, Variable, PLC task, Physical I/O, Robot signal, Interface contract, Test. Risk example changed from invented "Config nodes" to "Robot signal nodes". `phase-02-project-ingestion/CHECKLIST.md` — P2.16 box now spells all nine types.
- **Evidence:** `grep -rn "ProgramUnit\|INSTANTIATES\|USES_TYPE\|SCHEDULED_IN\|BOUND_TO\|DEPENDS_ON" ledger/ --include="*.md"` (excluding `_iterations/`) → **0 hits**. P2.16 trace/step 1/acceptance now match P1.08 and P3.01 verbatim.

### H-02 — P2.17 invents the §7.2 relationship types — APPLIED
- **What changed:** `phase-02-project-ingestion/ledger_phase_2.md` — P2.17 trace, step 1, step 2 example, step 3 fixture, acceptance box 1. List replaced verbatim with the §7.2 eight: Calls, Reads, Writes, Schedules, Maps to I/O, Implements contract, Exercises, Asserts. Step 2 example now uses Reads/Schedules/Maps to I/O; step 3 fixture covers a call, read, write, scheduling, I/O mapping, contract implementation, exercised contract, asserted behaviour. `phase-02-project-ingestion/CHECKLIST.md` — P2.17 box now spells all eight relations.
- **Evidence:** same 0-hit grep as H-01; P2.17 now matches P1.08 and P3.01 verbatim.

### H-03 — P3.10 circularly dependent on Phase 4 — APPLIED
- **What changed:** `phase-03-change-impact/ledger_phase_3.md` — P3.10 Inputs (frozen P4.01/P4.11 are NOT dependencies; §9.1/§9.3 sketches are placeholders only), Dependencies `P3.04; P4.01, P4.11 (or recorded unmet dependency)` → `P3.04`, new step 5 (PLACEHOLDER labelling + mandatory re-execution), acceptance boxes 1 and 3 (placeholder labelling + re-execution), sequencing note; P3.18 Inputs (P4.01 consumed only after it freezes); P3.32 steps 2 and 4 (placeholder status in the handover); Phase 3 header sequencing bullet; `phase-03-change-impact/PLAN.md` lines 81/90; `phase-03-change-impact/CONTEXT.md` line 64. `phase-04-contracts-test-specification/ledger_phase_4.md` — new P4.01 step 5 and P4.11 step 5 (trigger the P3.10 re-execution on freeze), acceptance boxes 4 amended, header cross-reference. `MASTER_LEDGER.md` §2 Phase 3 exit (Gate 2): Gate 2 may close with P3.10's edges marked PLACEHOLDER; re-execution is mandatory and clears the status only when the re-executed P3.10 records it.
- **Evidence:** dependency-graph script over all `Dependencies:` lines → **0 cross-phase forward edges** (was 1: P3.10→P4.01/P4.11); `grep -rn PLACEHOLDER` over P3 ledger/CHECKLIST, P4 ledger, MASTER → **10 hits**, all in the patched locations. No Gate 2 closure on illustrative-sketch placeholders remains possible without the recorded re-execution.

### H-04 — Gate 5 ownership split; P8.32 "no Phase 9" handover — APPLIED
- **What changed:** `phase-08-multiple-backends-level-3/ledger_phase_8.md` — header field (Gate 5 evaluation owner; Phase 10 re-verifies and verdicts), header line 17 ("no Phase 9" deleted; hands to Phase 9), P8.32 rewritten in full (title, objective, inputs P8.01–P8.31 + P8.33, step 3 handover condition, acceptance boxes, dependencies P8.01–P8.31 + P8.33). `phase-08-multiple-backends-level-3/PLAN.md` (header table, ledger range P8.01–P8.33, Gate 5 list, tables, outputs, humans, sequencing, §10), `CONTEXT.md` (background + release-candidate line), `CHECKLIST.md` (Gate 5 owner line, handover box). `phase-10-pilot-verification-release-hardening/ledger_phase_10.md` — P10.02 retitled/rewritten as the Gate 5 **re-verification** plan (inputs add P8.33 + P8.28; step 3 states the Phase 8-executed / Phase 10-re-verifies division; dependencies P10.01; P8.33; P9.29; acceptance boxes unchanged at 5). `phase-10-pilot-verification-release-hardening/PLAN.md` + `CONTEXT.md` (re-verification wording). `MASTER_LEDGER.md` §1 phase-map rows 8/9/10 and §2 Phase 8/9/10 exits.
- **Evidence:** `grep -rni "no Phase 9" ledger/` (excluding `_iterations/`) → **1 hit**, the legitimate P9.32 acceptance box "No Phase 9 output is described as final…", not a "there is no Phase 9" claim. `grep -rn "Gate 5.*owner\|OWNS Gate 5"` → owner named in MASTER §1/§2, Phase 8 header and CHECKLIST.

### H-05 — Phases 8 and 9 rebuild the same benchmark core — APPLIED
- **What changed (reuse/extend rule, both directions):** Phase 8 owns, Phase 9 extends: harness P8.18 → P9.11 (group E only); metrics P8.19 → P9.12 (implements, does not redefine; seven additional measures per P8.20); ground truth P8.23 → P9.13 (applies, does not redefine); corpus v1 P8.21 → P9.14 (builder on corpus v1) and P9.15 (run #1 adds CNC pairs to corpus v1). Phase 8 subtasks gained a reuse-rule step + deliverable line (P8.18 step 6, P8.19 step 6, P8.21 step 6, P8.23 step 5). Phase 9 subtasks retitled/reworded (P9.11, P9.12, P9.13, P9.14, P9.15 — including P9.15's deliverable "Corpus run #1 … extending P8.21 corpus v1", no longer "Corpus v1"), dependencies extended (P9.11 +P8.18, P9.12 +P8.19/P8.20, P9.13 P9.12→P8.23, P9.14 +P8.21, P9.15 +P8.21). P9.28 step 1 (ground truth per P9.13 applying P8.23), P9.29 objective/step 1 (runs on P8.21 corpus v1 as extended by P9.15; extends Phase 8 evidence, does not re-run Gate 5), P9.32 step 1, P9 CHECKLIST corpus box, P9 PLAN lines 58/92. P10.01 step 1, P10.06 inputs, P10.08 inputs updated to "P8.21/P9.15 corpus".
- **Evidence:** `grep -rn "P8.18\|P8.19\|P8.21\|P8.23" phase-09-advanced-intelligence-mutation/ledger_phase_9.md` → cross-references present in P9.11–P9.15; `grep -rn "P9.11\|P9.12\|P9.13\|P9.14\|P9.15" phase-08-multiple-backends-level-3/ledger_phase_8.md` → reuse rules present in P8.18/P8.19/P8.21/P8.23. Zero duplication remains: one owning subtask per product (harness P8.18, metrics P8.19, ground truth P8.23, corpus P8.21).

---

## MEDIUM

### M-01 — rusqlite 0.43.0 "no confirmed release date" is false — APPLIED
- **What changed (all five listed places + decision):** `MASTER_LEDGER.md` §4 (0.43.0 published 2026-11-15, crates.io, confirmed iteration-01; pin stays 0.42.0); `phase-00-product-freeze/RESEARCH.md` §2 row + §9 cut-off row; `phase-01-rust-foundation/RESEARCH.md` §3 row + cut-off row; `phase-01-rust-foundation/ledger_phase_1.md` P1.14 step 1 (re-verification may adopt 0.43.0+ at execution time, recorded) + risk line. Decision recorded in each place: **pin stays 0.42.0** because 0.43.0 was unevaluated at cut-off.
- **Evidence:** `grep -rn "no confirmed release date\|without a confirmed date\|no release date for 0.43.0" ledger/` (excluding `_iterations/`) → **0 hits**. Note: `phase-01-rust-foundation/RESEARCH.md:65` (serde_json analogy — "the same error as pinning rusqlite 0.43.0 on a docs.rs sighting") was reviewed and left unchanged: it describes the error of pinning on a sighting alone, which remains true.

### M-02 — Phase 3 CHECKLIST bundles P3.05–P3.10 in one box — APPLIED
- **What changed:** `phase-03-change-impact/CHECKLIST.md` — the single "extraction rules (P3.05–P3.10)" box split into six per-subtask boxes (P3.05 data, P3.06 control, P3.07 call graph/FB instances, P3.08 task/scheduling, P3.09 I/O mapping, P3.10 contract/test edges with the PLACEHOLDER note). Phase 3 CHECKLIST: 28 → **33 boxes**.
- **Evidence:** `grep -c "- [ ]" phase-03-change-impact/CHECKLIST.md` → **33**; every P3.01–P3.32 subtask now has an individual box (plus the pre-existing exit-gate-review box).

### M-03 — ID order is not work order (20 forward dependencies, incl. P8.27↔P8.28) — APPLIED
- **What changed:** per-subtask `Sequencing (v2, M-03)` notes added after the Dependencies line of every affected subtask, plus a sequencing bullet in each affected phase header (Phases 3, 4, 6, 7, 8, 9, 10) and a sentence in `README.md` rule 3. Cycles broken by dependency removal, not renumbering:
  - P3.10→P4.01/P4.11 removed (H-03).
  - P8.27↔P8.28: **split** — P8.28 is now the draft RC report (deps P8.01–P8.26, 4 boxes kept); new subtask **P8.33** assembles the final RC after the review (deps P8.27, P8.28, 5 boxes); P8.27 depends on the P8.28 draft; P8.32 depends on P8.33. P8.19 step 5, P8.20 step 5, P8.24 step 5, P8.26 step 4, P8.31 risk line, P8 CHECKLIST RC/handover boxes updated to draft/final.
  - P8.13↔P8.14: P8.14 removed from P8.13's inputs/dependencies (definition written from §2 first; spike may refine it after).
  - P8.21↔P8.23: P8.23's inputs/dependencies rewritten (method defined before the corpus; per-item records populated during P8.21; P8.22's pin is not a prerequisite).
  - P9.12↔P9.13: P9.12 removed from P9.13's inputs/dependencies (P9.13 now depends on P8.23).
  - P4.05↔P4.18: P4.05 removed from P4.18's inputs/dependencies (P4.18 now depends on P4.01).
  - P10.09↔P10.23: P10.23 removed from P10.09's inputs/dependencies.
  - Remaining forward edges (documented, not eliminated): P3.06→P3.17, P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16, P4.14→P4.18, P6.13→P6.16, P7.01→P7.27, P7.24→P7.27, P8.18→P8.21, P8.19→P8.21/P8.23, P8.21→P8.23, P8.27→P8.28 (draft precedes review), P8.32→P8.33, P9.11→P9.14/P9.15, P9.12→P9.13 — each with its own sequencing note.
- **Evidence:** dependency-graph script (parses every `Dependencies:` line, ranges expanded) → **CYCLES: none; cross-phase forward edges: 0; dangling refs: none; forward same-phase edges: 18, every one with a sequencing note in its subtask block**. `grep -rn "Sequencing (v2, M-03)" phase-*/ledger_phase_*.md` → **30 hits**.

---

## LOW

### L-01 — Dantas Zenodo v1.5.2: RULED CONFIRMED — APPLIED
- **What changed:** R-P9-02 heading + UNVERIFIED paragraph → VERIFIED (record 24573176, DOI 10.5281/zenodo.24573176, published 2026-11-27, `is_last: true`, 117 benchmarks / 186 variants; duplicate v1.5.0 record 24573144 also real); Zenodo API source link added; open task 1 → CLOSED. R-P10-05 → VERIFIED; open task 3 → CLOSED. Phase 8 RESEARCH §6 Dantas row + §7 Zenodo row → VERIFIED with the pin (record 24573176). Phase 0 RESEARCH Dantas row → VERIFIED, and the §10 UNVERIFIED list item removed (closure recorded). `MASTER_LEDGER.md` §4 "Dantas Zenodo pin conflict" → "RESOLVED in iteration-01". P9.16 step 5 corpus-size note updated to v1.5.2 (27 Nov 2026, record 24573176: 117/186).
- **Evidence:** `grep -rn "v1.5.2.*UNVERIFIED\|UNVERIFIED.*v1.5.2" ledger/` (excluding `_iterations/`) → **0 hits**. No subtask action changed (per the finding).

### L-02 — Beremiz v1.6.2 upstream release date confirmed — APPLIED
- **What changed:** `phase-00-product-freeze/RESEARCH.md` §3 Beremiz version row + context-agreement row + §9 cut-off row (v1.6.2 published 2026-11-08, GitHub releases API; v1.6.1 2026-10-31, v1.6.0 2026-09-13) and §10 UNVERIFIED list item removed (closure recorded). `phase-02-project-ingestion/RESEARCH.md` §4 heading + row + implication (P2.28 no longer has a re-verification task) + §11 list item removed.
- **Evidence:** `grep -rn "not independently verified.*Beremiz\|Beremiz.*not independently verified\|corroborated only" ledger/phase-0*/RESEARCH.md ledger/phase-02*/RESEARCH.md` → **0 hits** (the word "corroborated" survives only as the downstream-build corroboration note, now secondary to the VERIFIED upstream date).

### L-03 — P5.20 title says "seven criteria"; §17 has eight — APPLIED
- **What changed:** `phase-05-execution-backends/ledger_phase_5.md` — P5.20 title "(seven criteria)" → "(eight criteria)", objective, step 1 ("Record the eight §17 winner criteria verbatim…"). Body and acceptance criteria were already right (they list all eight).
- **Evidence:** `grep -rn "seven §17\|seven criteria" ledger/` (excluding `_iterations/`) → **3 hits**, all legitimate: P5 RESEARCH §3's prohibition ("do not cite 'seven criteria' as the §17 list") and P2.29/P2 CHECKLIST's unrelated "seven Gate 1 criteria". `grep -n "eight §17\|eight criteria" phase-05-execution-backends/ledger_phase_5.md` → title, objective, step 1, acceptance box all say eight.

### L-04 — P6.02 and P6.27 lack a Deliverable field — APPLIED
- **What changed:** `phase-06-evidence-pipeline/ledger_phase_6.md` — Deliverable line added to P6.02 (hash-algorithm decision record or open-status record with owner/venue/date) and P6.27 (GitLab and Jenkins integration specifications).
- **Evidence:** script check over all 356 subtask blocks for a `Deliverable` line → **subtasks lacking Deliverable: []** (was [P6.02, P6.27]).

### L-05 — P0.28 step 1 attributes OQ-07/OQ-19/OQ-18 to "P0.29" — APPLIED
- **What changed:** `phase-00-product-freeze/ledger_phase_0.md` — P0.28 step 1: "OQ-07/OQ-19 P0.29" → "P0.28", "OQ-18 P0.29 (step 2)" → "OQ-18 P0.28 (step 2)".
- **Evidence:** `grep -n "P0.29" phase-00-product-freeze/ledger_phase_0.md` in the P0.28 block → **0 hits**; coverage itself was already complete (unchanged).

### L-06 — P0.24 routes OQ-21 and the scenario suite to "Phase 3" — APPLIED
- **What changed:** `phase-00-product-freeze/ledger_phase_0.md` — P0.24 step 4 ("owned by Phase 4 contract work"), step 6 (illustrative inputs to Phase 4, consumed by Phase 4 and Phase 7), risk line ("Phase 4 contract schema … OQ-21 is a Phase 4 entry condition").
- **Evidence:** `grep -n "Phase 3" ` in the P0.24 block → **0 hits** (P3.28's DES-note recording of the inconsistency is untouched, per the finding).

### L-07 — P9.32 title parenthetical describes the wrong phase — APPLIED
- **What changed:** `phase-09-advanced-intelligence-mutation/ledger_phase_9.md` — "## P9.32 — Handover to Phase 10 (advanced intelligence + mutation)" → "(pilot verification + release hardening)". Body was already correct.
- **Evidence:** `grep -n "^## P9.32" phase-09-advanced-intelligence-mutation/ledger_phase_9.md` → the corrected title.

### L-08 — Phase 8 RESEARCH §5 repeats the SIMIT "regression workflows" wording — APPLIED
- **What changed:** `phase-08-multiple-backends-level-3/RESEARCH.md` §5 Product row → "SIMIT — simulation, testing, virtual commissioning, controller coupling (per the foundations; 'regression workflows' wording NOT restored — see OQ-11)".
- **Evidence:** `grep -rn "regression workflows" ledger/` (excluding `_iterations/`) → remaining hits are all prohibitions/negations (P0.05 acceptance criterion, P0 CHECKLIST, P5/P7 RESEARCH OQ-11 notes, P8 RESEARCH §5/§6 UNVERIFIED rows, P0.24 step 5 flag); no product description asserts it as a capability.

### L-09 — P2.16 step 4 cites the wrong subtask for the supported subset — APPLIED
- **What changed:** `phase-02-project-ingestion/ledger_phase_2.md` — P2.16 step 4 "(P2.18)" → "(P2.19)" and acceptance box 4 "(P2.18)" → "(P2.19)". (Fixed as part of the H-01 rewrite; P2.17 step 4's "(P2.18)" is correct — P2.18 is provenance/confidence — and was left unchanged.)
- **Evidence:** `grep -n "P2.18\|P2.19" phase-02-project-ingestion/ledger_phase_2.md` in the P2.16 block → only P2.19 references for the supported subset; P2.19 is "Report unsupported constructs explicitly".

### L-10 — TIA Test Suite pattern links point at v20 docs for a V21 product — APPLIED
- **What changed:** `phase-03-change-impact/RESEARCH.md` §2 and `phase-04-contracts-test-specification/RESEARCH.md` §1 — both v20 URLs re-pointed to the v21 docs set (`…/v21/tia-portal-test-suite/system-test/introduction-to-system-test`, `…/v21/tia-portal-test-suite/application-test/introduction`), with a note that the v21 pages were re-checked in this patch. **Plus** a third v20 link found in `phase-05-execution-backends/RESEARCH.md` §1 (not listed in the finding) re-pointed the same way.
- **Evidence:** `grep -rn "v20/tia-portal-test-suite" ledger/` (excluding `_iterations/`) → **0 hits**; `grep -ro "v21/tia-portal-test-suite"` → **5 occurrences** (2 each in P3/P4 RESEARCH, 1 in P5 RESEARCH). The v21 system-test page was fetched during this patch and confirms Arrange–Wait–Assert via OPC UA; the v21 application-test page confirms Arrange–Act–Assert (AAA) with PLCSIM Advanced — the pattern distinction in the ledger is correct against v21, not only v20.

---

## Verification (run after all patches)

| Check | Method | Result |
|---|---|---|
| Subtask headings per phase | `grep -c '^## P<N>.'` per file | 33/32/33/32/32/32/32/33/**33**/32/32 = **356** |
| ID sequences | extracted IDs per phase | complete 01..33/32, **no duplicates, no gaps** |
| Acceptance checkboxes | `grep -c '- [ ]'` per phase ledger | 132/135/134/121/129/130/139/150/**138**/162/163 = **1,533**, all `- [ ]`, **0 `- [x]`** in phase ledgers |
| CHECKLIST boxes | `grep -c '- [ ]'` per file | 33/32/33/**33**/34/34/34/34/**34**/33/33 = **367**; grand total **1,900** |
| Template fields | python split on `## P…`, search for Deliverable | **0 subtasks** lack a Deliverable line |
| Invented §7.2 vocabulary | grep ProgramUnit/INSTANTIATES/USES_TYPE/SCHEDULED_IN/BOUND_TO/DEPENDS_ON | **0 hits** |
| "no Phase 9" | grep (case-insensitive) | **1 hit**, legitimate P9.32 acceptance box ("No Phase 9 output…") |
| rusqlite no-date claim | grep | **0 hits** |
| v1.5.2 UNVERIFIED | grep | **0 hits** |
| v20 TIA links | grep | **0 hits**; v21 links: 5 occurrences |
| "seven criteria" (§17) | grep | **0 hits** for §17 (remaining hits are the P5 prohibition and the unrelated Gate 1 criteria) |
| Dependency graph | script over all `Dependencies:` lines | **CYCLES: none; cross-phase forward edges: 0; dangling refs: none; forward same-phase edges: 18, all with sequencing notes** |
| Iteration-01 files | grep for patch markers; mtimes | `findings.md` / `iteration-log.md` **unedited** (no v2/patch markers; mtimes pre-date this patch) |
| MASTER/README counts | grep | match the verified counts above (remaining "1,528" mentions are the intentional "(v1: 1,528; v2 adds 5…)" history notes) |
| No FINALIZATION.md | — | **not written** (correct: a fresh independent review must return zero findings first) |

## Left open / for the re-review

- Nothing from the 18 findings is left open. The re-review must confirm the eight items in `findings.md` ("What a re-review must confirm"), plus the five extra mutual-dependency breaks in M-03 above, which the original review did not list.
- The rusqlite 0.42.0 pin is a recorded decision (M-01), not a stale claim: P1.14 re-verifies at execution time and may adopt 0.43.0+ then.
- P1 RESEARCH line 65 (serde_json analogy) was reviewed and deliberately left unchanged; see M-01.
