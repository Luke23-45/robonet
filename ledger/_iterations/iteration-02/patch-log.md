# Workcell CI Ledger v3 — Patch Log, Iteration 02

**Patcher:** patch agent (did not review iteration-02).
**Date:** 28 November 2026. **Ledger version after this patch: v3 — NOT FINALIZED.**
**Scope:** all 5 iteration-02 findings (0 Critical, 1 High, 0 Medium, 4 Low),
plus closure of the two PARTIALLY FIXED iteration-01 residuals (M-03, L-02).
**Result: all 5 applied, 0 deferred.** No `FINALIZATION.md` written.
`_iterations/iteration-02/findings.md` and `iteration-log.md` were NOT edited
(mtimes 28 Nov 2026 08:32 / 08:33 UTC, pre-dating this patch).

**Fix chosen for H-01:** the draft/final split, same pattern as P8.28/P8.33 —
P10.28 becomes the draft (pre-review package, deps P10.01–P10.22) and new
subtask P10.33 is the final assembly (deps P10.23, P10.24–P10.28). No existing
subtask ID was renumbered; P10.33 continues the Phase 10 sequence.

**Verification method (new in v3):** the cycle check now runs over
`Dependencies:` lines AND `Inputs:` lines. Script:
`_iterations/iteration-02/verify-v3.py` (also run from `/tmp/workcell_v3_verify.py`).
It classifies Inputs refs honestly instead of treating every Inputs mention as
a prerequisite edge: an Inputs ref is a prerequisite edge unless the ledger
text explicitly labels it a cross-reference / placeholder / not-a-dependency /
forward-looking population note. The script asserts (a) every forward
same-phase or later-phase Inputs-only ref is so labelled, and (b) every cycle
in the union graph (Dependencies + Inputs) contains a labelled
non-prerequisite edge — a cycle is a real execution deadlock only if every
edge on it is a prerequisite. Full output is quoted in §7 below.

---

## 1. H-01 (it-02) — P10.23 ↔ P10.28 Inputs-level cycle — APPLIED

**What was wrong:** P10.23's Inputs cited "the RC evidence package
(P10.28 draft)", but no subtask defined a P10.28 draft — P10.28's
Dependencies were P10.01–P10.27 (including P10.23) and its step 1 assembled
"external review (P10.23)". The Dependencies-only graph was acyclic; the
execution graph was not.

**What changed** (`ledger/phase-10-pilot-verification-release-hardening/`):

| File | Change |
|---|---|
| `ledger_phase_10.md`, P10.28 | Retitled "Assemble the v0.1.0-rc evidence package (draft, pre-review)". Objective now states the final package is P10.33. Inputs narrowed to P10.01–P10.22 outputs; step 1 assembles the eleven pre-review groups only (P10.23–P10.27 explicitly NOT draft components); step 5 hands the draft to the P10.23 reviewers and marks it DRAFT. Dependencies P10.01–P10.22 (was P10.01–P10.27). Acceptance box 1 now "All eleven pre-review input groups …". Added `Sequencing (v3, H-01 it-02)` note. Still 5 boxes, all `- [ ]`. |
| `ledger_phase_10.md`, P10.33 (new) | "Assemble the final v0.1.0-rc evidence package (post-review)". Inputs: P10.28 (draft); P10.23 (review record); P10.24–P10.27. Steps: incorporate every P10.23 finding (closed or recorded open with owner); add the five remaining components (sixteen groups total); finalise inventory + re-hash; second-engineer verification; record location/version/recipients (P10.32). Dependencies: P10.23, P10.24–P10.28. 5 acceptance boxes, all `- [ ]`. `Sequencing (v3, H-01 it-02)` note (numbered after P10.32, executed before it). |
| `ledger_phase_10.md`, P10.23 | Dependencies now `P10.09; P10.01–P10.22; P10.28` (P10.28 added — the draft is a genuine prerequisite, mirroring P8.27's deps on P8.28). Added `Sequencing (v3, H-01 it-02)` note. Inputs line unchanged — "the RC evidence package (P10.28 draft)" now names a defined subtask. |
| `ledger_phase_10.md`, P10.29 | Inputs and Dependencies: P10.28 → P10.33 (the release decision needs the final package). Added `Sequencing (v3, H-01 it-02)` note. |
| `ledger_phase_10.md`, P10.32 | Inputs add P10.33 (final evidence package); step 1 "evidence package + inventory (P10.28)" → "(P10.33)"; acceptance box 1 "Every P10.01–P10.31 output" → "Every P10.01–P10.33 output"; Dependencies `P10.01–P10.31, P10.33`; added `Sequencing (v3, H-01 it-02)` note (numbered before P10.33, executed after it — mirrors P8.32). |
| `ledger_phase_10.md`, P10.13 | Step 5 "Record the schema and algorithm versions in the RC evidence package (P10.28)" → "(P10.33)" (the record lives in the final package). |
| `ledger_phase_10.md`, P10.26 | Step 3 "notify the recipients named in P10.28" → "named in P10.33" (recipients are recorded in the final assembly, P10.33 step 5). |
| `ledger_phase_10.md`, header | Handover bullet: "The last subtask (P10.32)" → "The handover subtask (P10.32) … The final evidence package (P10.33) is numbered after P10.32 but executes before it". Sequencing note extended to "(v2, M-03; v3, H-01 it-02)" covering P10.23→P10.28, P10.29→P10.33, P10.32→P10.33. |
| `ledger_phase_10.md`, P10.31 | Intentionally UNCHANGED: Inputs/Dependencies stay P10.01–P10.30, mirroring P8.31 (which excludes the final subtask P8.33). The P10.33 evidence reaches the exit gate through the CHECKLIST.md item P10.31 completes. |
| `PLAN.md` | Ledger line P10.01–P10.32 → P10.01–P10.33; §1 bullet range P10.25–P10.32 → P10.25–P10.33; §3 table "P10.28–P10.30" → "P10.28, P10.33, P10.29–P10.30" (draft P10.28; final P10.33); §4 table owner "P10.28" → "P10.28 (draft: eleven pre-review groups) + P10.33 (final: sixteen groups)"; §6 item 9 rewritten (P10.28 draft precedes P10.23; P10.33 follows P10.23; P10.32 last in execution although P10.33 is numbered after it); §7 Phase-lead row P10.28–P10.32 → P10.28–P10.33. |
| `CONTEXT.md` | Ledger line P10.01–P10.32 → P10.01–P10.33; terminology table "Evidence package … (P10.28): sixteen input groups" → "(P10.28 draft: eleven pre-review groups; P10.33 final: sixteen input groups)". |
| `CHECKLIST.md` | "RC evidence package assembled" box rewritten as the draft box (eleven pre-review groups; handed to P10.23 reviewers as DRAFT; P10.28). New box added directly after it: "RC evidence package (final) assembled" (sixteen groups; every P10.23 finding closed or recorded open; inventory finalised; re-hashed; second-engineer verification; P10.33). Phase 10 CHECKLIST now 34 boxes (was 33). |

**Evidence:**
- `grep -rn "P10.28 draft" --include='*.md' .` (excl. `_iterations/`): 4 hits,
  all now naming the defined draft subtask (P10.23 Inputs, P10.23 sequencing
  note, header sequencing note, CONTEXT terminology table). Previously 1 hit.
- Cycle check re-run over Dependencies AND Inputs (script
  `verify-v3.py`): prerequisite graph (Dependencies + genuine-prerequisite
  Inputs refs) — **0 cycles, 0 dangling refs, 0 cross-phase forward edges**.
  See §7 for the full result, including the 5 union-graph cycles that are
  broken by labelled non-prerequisite edges (pre-existing H-03 /
  cross-reference patterns, none new).
- New forward same-phase edges from this split (all with sequencing notes):
  P10.23→P10.28, P10.29→P10.33, P10.32→P10.33. Total forward edges now 21
  (was 18 in v2) — see L-02 for the corrected README count.

**Status: APPLIED.**

---

## 2. L-01 (it-02) — Beremiz "not independently verified" survives in two places — APPLIED

Also closes iteration-01 residual **L-02 (it-01)** (same stale claim).

**What changed:**

| File | Change |
|---|---|
| `phase-01-rust-foundation/RESEARCH.md:96` (§8) | Removed "Beremiz 1.6.2 upstream release date (corroborated via downstream build, not independently verified)" from the UNVERIFIED-items list. Added a "Closed in iteration-01 (stale claim removed in iteration-02)" line: v1.6.2 published 2026-11-08, GitHub releases API — VERIFIED in iteration-01 (see P0 RESEARCH §3/§9/§10, P2 RESEARCH §4). |
| `phase-02-project-ingestion/CONTEXT.md:100` (open item 7) | Rewritten: "Beremiz 1.6.2 upstream release date: VERIFIED — v1.6.2 published 2026-11-08 (GitHub releases API, confirmed iteration-01; re-confirmed iteration-02). Closed; no re-verification task for P2.28 (P2.28 carries no such task)." The P2.28 re-verify instruction is deleted. |

**Evidence (whole-ledger grep, all five file kinds, not a subset):**
- `grep -rn "not independently verified" --include='*.md' .` (excl.
  `_iterations/`): 1 hit remains — `phase-09-advanced-intelligence-mutation/RESEARCH.md:88`,
  about a paper's venue/article details ("not independently verified from the
  publisher"), NOT Beremiz. Correctly left in place.
- `grep -rn "Beremiz 1.6.2" --include='*.md' .` (excl. `_iterations/`): every
  hit now says VERIFIED (P0 RESEARCH §3/§9/§10, P2 RESEARCH §4, P5 ledger
  inputs, MASTER §4 version-drift line) or is a neutral mention (P0.28
  re-verify list, P2.28 fixture note). Zero surviving stale Beremiz claims.
- P2.28 block re-checked: it carries no re-verification task (golden-fixture
  subtask only), confirming the deleted instruction was stale.

**Status: APPLIED (and it-01 L-02 residual now fully closed).**

---

## 3. L-02 (it-02) — README rule 3 still states the v1 dependency counts — APPLIED

Also closes iteration-01 residual **M-03** (same rule-3 counts).

**What changed:** `README.md` rule 3 rewritten from "v2 (M-03): 20 forward
dependencies plus 5 unlisted mutual-dependency pairs …" to:

> v3 (M-03; H-01 it-02): 21 forward dependencies are recorded with
> per-subtask sequencing notes (no mutual-dependency pairs remain; the v2
> count was 18 — the H-01 split adds P10.23→P10.28, P10.29→P10.33,
> P10.32→P10.33); the Dependencies line governs, not the ID number.

**Count note (important):** the reviewer's suggested v2 wording was "18
forward dependencies … (no mutual-dependency pairs remain)". That was the
correct v2 count, but this patch's H-01 split itself adds 3 forward edges
(P10.23→P10.28, P10.29→P10.33, P10.32→P10.33), so the honest v3 count is
**21 forward, 0 pairs** — writing "18" into v3 would have been stale on
arrival. The rule now states the verified v3 count and records why it moved.

**Evidence:** `verify-v3.py` Dependencies graph: 21 forward same-phase edges
(listed in §7), 0 cross-phase forward edges, 0 mutual-dependency pairs, every
forward edge's source subtask carrying a sequencing note.
`grep -rn "20 forward\|5 unlisted" --include='*.md' .` (excl. `_iterations/`):
0 hits. The only remaining "mutual-dependency pairs" hit is the new rule-3
sentence itself ("no mutual-dependency pairs remain").

**Status: APPLIED (and it-01 M-03 residual now fully closed).**

---

## 4. L-03 (it-02) — MASTER status line and §3 still say "v1" — APPLIED

**What changed** (`MASTER_LEDGER.md`):
- Status line: "Status: v1 — NOT FINALIZED" → "**Status: v3 — NOT FINALIZED.
  Under independent review.**"
- Added v3 patch line directly under the v2 line: "v3 patch (28 Nov 2026):
  all 5 iteration-02 findings applied — see
  `_iterations/iteration-02/patch-log.md`. Still NOT FINALIZED; a fresh
  independent review must return zero findings before finalization."
- §3 definition of done: "Until then it is v1 under review" → "it is v3
  under review".
- Counts updated where they actually changed (same edit round): 356 → **357**
  subtasks (re-count 33/32/33/32/32/32/32/33/33/32/33), 1,533 → **1,538**
  acceptance checkboxes; phase-10 row P10.01–P10.32 (32) → P10.01–P10.33
  (33); §2 Phase 10 exit line gains the draft/final sentence ("Evidence
  package assembled as a draft (P10.28) before the external review (P10.23)
  and finalised (P10.33) after it").

**README status check (as tasked):** README has no "Status:" line; its status
is the patch line at the top. Added the matching v3 patch line there (see §6);
the v2 line is kept as history.

**Evidence:** `grep -rn "Status: v1\|it is v1" --include='*.md' .` (excl.
`_iterations/`): 0 hits. `grep -rn "356\|1,533" --include='*.md' .` (excl.
`_iterations/`, excl. the labelled v-history notes "1,533 in v2" /
"(v1: 1,528 …)"): 0 hits.

**Status: APPLIED.**

---

## 5. L-04 (it-02) — Phase 8 ledger header range P8.01…P8.32 — APPLIED

**What changed:** `phase-08-multiple-backends-level-3/ledger_phase_8.md:14`:
"(`P8.01`…`P8.32`)" → "(`P8.01`…`P8.33`)".

**Evidence (all phase headers grepped):** only three phase ledgers state an
explicit end-range in the header — P6.01…P6.32 (32 subtasks, correct),
P7.01…P7.33 (33, correct), P8.01…P8.33 (now correct). All other phase headers
use the open-ended form "(`P<N>.01`…)" with no end range, so nothing else
could go stale the same way. `grep -rn "P8\.01\`…\`P8\.32\|P10\.01–P10\.32"`
(excl. `_iterations/`): 0 hits.

**Status: APPLIED.**

---

## 6. README.md counts/status (v3)

Updated only where actually changed:
- Top: added v3 patch line (see §4).
- "11 phases, **356 subtasks**" → "**357 subtasks**".
- "All 1,533 acceptance boxes in v2 are unchecked (1,528 in v1 + 5 for new
  subtask P8.33; the P8.28 draft keeps its 4 boxes)" → "All 1,538 acceptance
  boxes in v3 are unchecked (1,533 in v2 + 5 for new subtask P10.33; the
  P10.28 draft keeps its 5 boxes)".
- Rule 3 counts corrected (see §3).
- The "1,528"/"355" mentions the it-02 review found are labelled v1 history
  notes and were left as history.

---

## 7. Verification (run after patching)

Script `_iterations/iteration-02/verify-v3.py` — parses every
`ledger_phase_<N>.md`, expands `Dependencies:` and `Inputs:` ranges, and
checks counts, sequences, checkboxes, and the graph over Dependencies lines,
over Dependencies + Inputs lines, and over the prerequisite graph
(Dependencies + genuine-prerequisite Inputs refs; labelled cross-references /
placeholders excluded, see the script header). Exit code 0.

| Check | Result |
|---|---|
| Subtasks per phase | 33/32/33/32/32/32/32/33/33/32/**33** = **357** (v2: 356) |
| ID sequences | Complete 01..33/32 per phase, no duplicates, no gaps (script asserts) |
| Acceptance boxes per phase ledger | 132/135/134/121/129/130/139/150/138/162/**168** = **1,538** (v2: 1,533; Phase 10 +5 for P10.33) |
| Checked boxes (`- [x]`) in phase ledgers | **0** (the one `- [x]` in the tree is still `README.md:63`, documentation of the convention) |
| CHECKLIST boxes per phase | 33/32/33/33/34/34/34/34/34/33/**34** = **368** (v2: 367; Phase 10 +1 for P10.33) |
| Checked boxes in CHECKLISTs | **0** |
| Grand total boxes | **1,906** (v2: 1,900) |
| CHECKLIST-to-subtask mapping | Every one of the 357 subtasks is named in its phase CHECKLIST (script asserts; the 11 extra boxes remain the exit-gate-review items) |
| Subtask template fields | Not re-run in full (unchanged by this patch except P10.28/P10.33, both written in the full template: objective, trace, inputs, steps, deliverable, acceptance, owner, dependencies, verification, risks; P10.28/P10.33 also carry sequencing notes) |
| Dependencies graph | **0 cycles, 0 dangling refs, 0 cross-phase forward edges, 21 forward same-phase edges** — every one with a sequencing note in its source subtask |
| Inputs + Dependencies union graph | 5 cycles found, **all broken by a labelled non-prerequisite edge** (see below) — no real prerequisite cycle |
| Prerequisite graph (deps + genuine Inputs prerequisites) | **0 cycles, 0 dangling refs, 0 cross-phase forward edges, 21 forward edges** |
| Forward/later-phase Inputs-only refs | 5 total, **all labelled** non-prerequisites (see below) |
| Sequencing notes | `Sequencing (v2, M-03…)` prefix: 30 (unchanged from it-02; the Phase 10 header note now reads "Sequencing (v2, M-03; v3, H-01 it-02)"). `Sequencing (v3, H-01 it-02)`: 5 subtask notes (P10.23, P10.28, P10.29, P10.32, P10.33) + the header note. |

Forward same-phase edges (21): P3.06→P3.17; P4.04→P4.16, P4.05→P4.18,
P4.09→P4.11, P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27;
P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33;
P9.11→P9.14, P9.11→P9.15, P9.12→P9.13; **P10.23→P10.28, P10.29→P10.33,
P10.32→P10.33** (new in v3).

Union-graph cycles (all pre-existing, none new, each broken by a labelled
non-prerequisite edge — verified against the ledger text, not assumed):
- P8.21 ↔ P8.23 — broken by P8.23→P8.21 (per-item records "populated as
  corpus pairs are created in P8.21"; P8.23 Dependencies are None, "method
  definition precedes the corpus"); the 3-cycle via P8.22 is broken by
  P8.23→P8.22 ("the Zenodo pin itself is P8.22's job, not a prerequisite for
  defining the method").
- P3.10 ↔ P4.01 — broken by P3.10→P4.01 (H-03 placeholder: P4.01 "do[es] not
  exist yet at Phase 3 time and [is] NOT [a] dependenc[y]").
- P3.30 ↔ P4.16 — broken by P3.30→P4.16 ("as a cross-reference, not a
  dependency to duplicate").
- P4.15 ↔ P5.26 — broken by P4.15→P5.26 ("as a cross-reference").
- The fifth forward/later-phase Inputs-only ref, P3.18→P4.01, is not on any
  cycle ("consumed only after it freezes; rules written against P3.10's
  PLACEHOLDER edges").

Stale-claim greps (whole ledger, excl. `_iterations/`): "20 forward" /
"5 unlisted" 0 hits; "Status: v1" / "it is v1" 0 hits; "P8.01…P8.32" /
"P10.01–P10.32" 0 hits; "356" / bare "1,533" 0 hits (only labelled v-history
notes remain); "not independently verified" 1 hit — the Phase 9 RESEARCH
paper-venue line, not Beremiz (see §2).

---

## 8. Tally

| Finding | Status |
|---|---|
| H-01 (it-02) P10.23 ↔ P10.28 cycle | **APPLIED** (draft/final split, new P10.33) |
| L-01 (it-02) Beremiz stale claim (2 places) | **APPLIED** |
| L-02 (it-02) README rule 3 counts | **APPLIED** (v3 count 21 forward, 0 pairs) |
| L-03 (it-02) MASTER "v1" status/§3 | **APPLIED** (now v3) |
| L-04 (it-02) Phase 8 header range | **APPLIED** (P8.01…P8.33) |
| M-03 (it-01) residual — README rule 3 counts | **CLOSED** (same fix as L-02) |
| L-02 (it-01) residual — Beremiz date | **CLOSED** (same fix as L-01; whole-ledger grep) |
| **Total** | **5 applied, 0 deferred; 2 it-01 residuals closed** |

## 9. Left open / for the re-review

- Nothing from iteration-02 is left open. The re-review should confirm:
  (1) H-01 resolved — P10.28 draft defined, P10.33 final defined, sequencing
  notes on P10.23/P10.28/P10.29/P10.32/P10.33, cycle check re-run over
  Dependencies **and** Inputs with zero real cycles (script
  `_iterations/iteration-02/verify-v3.py` reproduces this); (2) both Beremiz
  lines corrected; (3) README rule 3 reads 21 forward / 0 pairs; (4) MASTER
  status line and §3 say v3; (5) Phase 8 header reads P8.01…P8.33.
- Deliberate judgement calls for the reviewer to sanity-check: (a) the v3
  forward count is 21, not the reviewer's suggested 18, because the H-01
  split itself adds 3 forward edges — the README records this; (b) P10.31's
  Inputs/Dependencies range stays P10.01–P10.30 (mirrors P8.31 vs P8.33);
  (c) the 5 union-graph cycles are pre-existing labelled cross-reference /
  placeholder patterns, not new defects — the script's classification rule is
  stated in its header so the re-reviewer can challenge it.
