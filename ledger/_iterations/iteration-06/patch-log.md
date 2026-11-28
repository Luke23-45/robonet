# Workcell CI Ledger v7 — Patch Log, Iteration 06

**Patcher:** patcher (did not review iteration-06).
**Date:** 28 November 2026.
**Source finding:** `_iterations/iteration-06/findings.md` (independent review,
verdict NOT READY: 0 Critical, 0 High, 0 Medium, 1 Low) and
`_iterations/iteration-06/iteration-log.md`, both read in full before patching.
**The iteration-06 files themselves were NOT edited** (mtimes unchanged:
`findings.md` 28 Nov 2026 09:08:20 UTC, `iteration-log.md` 09:08:46 UTC).
**Status after this patch: v7 — NOT FINALIZED.** No `FINALIZATION.md` was written.

## The finding (L-01 it-06, Low)

Stale "v5" version labels survived the v6 patch. MASTER §3 still said
"it is v5 under review"; the README status still said the boxes are "in v5";
the corrected-history ranges in both files still ended at v5 although the
counts are unchanged in v6. Same class as iteration-02 L-02/L-03 (stale v1
labels) — the v6 patch updated the status lines without the §3 sentence or
the history ranges.

## How the finding was applied — one deliberate deviation from its literal wording

The finding's fix text says "v5→v6" and "extend the six history ranges to v6".
That was written while the ledger was v6. **This patch itself creates v7**
(status lines + patch lines below), so applying the literal v6 would leave
the two sentences and the six ranges stale again the moment the patch lands —
exactly the recurrence the finding warns about. The fix was therefore applied
**carried to v7**: the two sentences now read v7, and the six history ranges
now run through v7. This is legitimate because the counts are unchanged in
both v6 and v7 (the v6 patch was verification-method wording only; this patch
is label-only), so v6 and v7 both belong in the ranges. No count was changed
anywhere, and no other version label was touched except the status/patch lines.

## Changes made

No subtask IDs renumbered. No new subtasks. No checkbox touched.
All line numbers below are post-patch (each file gained one line at the top
from its new v7 patch line, so pre-patch lines cited in the finding shift +1).

| # | File (post-patch line) | Before | After |
|---|---|---|---|
| 1 | `MASTER_LEDGER.md:3` (status) | `Status: v6 — NOT FINALIZED` | `Status: v7 — NOT FINALIZED` |
| 2 | `MASTER_LEDGER.md:9` (new line) | — (v6 patch line was last) | `v7 patch (28 Nov 2026): the one iteration-06 finding applied (L-01 it-06 — stale "v5" version labels in MASTER §3, the README status, and the corrected-history ranges corrected to the current version v7; history ranges extended to v7, counts unchanged) — see _iterations/iteration-06/patch-log.md. Still NOT FINALIZED; a fresh independent review must return zero findings before finalization.` |
| 3 | `MASTER_LEDGER.md:36` (history, ×3 on one line) | `v3/v4/v5 1,516` / `v3/v4/v5 360` / `v3/v4/v5 1,876` | `v3/v4/v5/v6/v7 1,516` / `v3/v4/v5/v6/v7 360` / `v3/v4/v5/v6/v7 1,876` |
| 4 | `MASTER_LEDGER.md:58` (§3) | `Until then it is v5 under review, however many findings have been patched.` | `Until then it is v7 under review, however many findings have been patched.` |
| 5 | `README.md:8` (new line) | — (v6 patch line was last) | Same v7 patch line as MASTER:9 (see above). |
| 6 | `README.md:71–72` (status, wraps across the line break) | `All 1,516 acceptance boxes and 360 checklist boxes (1,876 total) in v5 / are unchecked.` | `… in v7 / are unchecked.` |
| 7 | `README.md:78` (history) | `v3–v5 1,516` | `v3–v7 1,516` |
| 8 | `README.md:80` (history) | `v3–v5 360` | `v3–v7 360` |
| 9 | `README.md:81` (history) | `v3–v5 1,876` | `v3–v7 1,876` |

Counts in the two status/history sentences are restated nowhere — the numbers
1,516 / 360 / 1,876 are unchanged and were not re-typed. Only the version
labels around them changed.

## Stale-version-label sweep (whole ledger, excl. `_iterations/`)

Method: `grep -rn -E '\bv[0-9]'` and `grep -rn -E '\bv[3-7]\b'` over the whole
ledger before patching, then re-run after patching; every remaining hit
classified. Exact stale-string checks after patching: `it is v5` → **0 hits**;
`v3–v5` → **0 hits**; `v3/v4/v5 ` (range ending at v5) → **0 hits**;
`v3/v4/v5,` → **0 hits**. The only `in v5` hit left in the ledger is the
Visual Components product version `v5.0/5.1` in
`phase-05-execution-backends/RESEARCH.md:31` — a product version, not a ledger
version. Bare `v7` hits after patching are exactly the 9 intended lines:
MASTER:3, :9, :36 (×3 ranges), :58; README:8, :71, :78, :80, :81.

### Every `v[0-9]` hit in MASTER_LEDGER.md and README.md, with disposition

**MASTER_LEDGER.md** (post-patch lines):

| Line | Hit | Disposition |
|---|---|---|
| 3 | `Status: v7` | **Current** — this patch. |
| 4–8 | `v2`–`v6 patch` lines | **History** — labelled patch lines, kept verbatim. |
| 9 | `v7 patch` line | **Current** — this patch. |
| 14 | `docs/context/` v5 (×2) | **Current (external version)** — the context directory really is v5; not a ledger version. Must not change. |
| 23–33 | `v0.1.0`, `Pre-v0.1.0`, `v0.1.0-rc` | **Current (product release)** — the product's release line, not the ledger version. |
| 36 | `v1–v4` figures 1,538/368/1,906; `v1 1,506, v2 1,511`; `v3/v4/v5/v6/v7` (×3) | **History** — the v1–v4 figures are explicitly labelled wrong occurrence counts recorded only for traceability; the v1/v2 values are history; the v3–v7 ranges are the **fixed** current history (this patch). |
| 42 | `context v5` (Phase 0 entry) | **Current (external version)** — context v5 on disk. |
| 43 | `adapter-protocol v1` | **Current (protocol version)** — Phase 1 deliverable version. |
| 51 | `benchmark corpus v1`; `P8.21 corpus v1` | **Current (artefact version)** — corpus versions. |
| 52 | `v0.1.0-rc.N` | **Current (product release)**. |
| 58 | `it is v7 under review` | **Current** — fixed by this patch (was v5). |
| 66 | `Zenodo v1.5.2`, `v1.5.0` | **Current (external versions)** — Dantas Zenodo records. |
| 68 | `rusqlite 0.42.0/0.43.0`, `Beremiz v1.6.2`, `CODESYS 5.2.0.0`, `PLCSIM V8.0`, `TIA V21`, `jsonrpc-core 18.0.0`, `Rust 1.100.1`, `SQLite 3.54.1` | **Current (external versions)** — toolchain pins verified 28 Nov 2026. |
| 74 | `Status at v1` (OQ table header) | **History** — column label, ledger v1. |

**README.md** (post-patch lines):

| Line | Hit | Disposition |
|---|---|---|
| 3–7 | `v2`–`v6 patch` lines | **History** — labelled patch lines, kept verbatim. |
| 8 | `v7 patch` line | **Current** — this patch. |
| 30–31 | `docs/context/` v5 (×2) | **Current (external version)** — context v5. |
| 71–72 | `in v7` | **Current** — fixed by this patch (was v5). |
| 74 | `v1–v4` occurrence-count figures 1,538/368/1,906 | **History** — explicitly labelled wrong figures, traceability only. |
| 78/80/81 | `v1 1,506, v2 1,511`; `v3–v7` (×3) | **History / current** — v1/v2 values are history; the v3–v7 ranges are the **fixed** current history (this patch). |
| 105–108 | Rule 3: `v4 (M-03; …)`, `v3 count was 21`, `v2 count was 18` | **History** — labelled per-version forward-dependency counts. |
| 154 | `The ledger v1 was built…` | **History**. |

No other `v[0-9]` hits exist in either file. In particular there is no
remaining `v5` or `v6` anywhere in either file that describes the current
ledger version: the only bare `v5`/`v6` hits are the v5/v6 patch-history lines
and the `context v5` references above.

### Phase files (all 55, grouped — none edited)

Every remaining bare `v3`/`v4`/`v5`/`v6` hit in the phase files is one of:

- **`context v5`** (authority headers, RESEARCH.md introductions, "VERIFIED in
  context v5", "carried from context v5") — the working context really is v5.
  Correct; untouched. This is the large majority of hits.
- **External product versions** — `v5.0/5.1` (Visual Components tiers),
  `v4.4.0` (OpenPLC Runtime), `v0.4` (iec-checker downstream binary),
  `actions/upload-artifact@v4` (real GitHub Actions major version),
  `Beremiz v1.6.2`, `v1.5.2`-style citations. Correct; untouched.
- **Labelled ledger-history tags in sequencing notes** — e.g. `(v5, M-01 it-04)`,
  `(v4, M-01 it-03; v5, M-01 it-04)`, `(v2, M-03; v3, H-01 it-02)`,
  `(v3, H-01 it-02)` — these name the patch version that introduced the note.
  Correct as history; untouched, per the finding ("sequencing-note version
  tags … must not be touched").
- **Context-version history** — `context 05 (v4)`, `context 05 v4`, `Reworded in
  context v4`, `earlier v3 side observation` (retracted, P0.28) — history of
  the context directory, not the ledger. Correct; untouched.

## Verification (re-derived with a fresh script, `/tmp/verify-v7.py`)

The v6 patcher's script was not present and was not relied on; iteration-06's
scripts were not present either. Counts and graph below are from a fresh
script written for this patch, using the line-start method settled by
iterations 04–06. Parser trap honoured: a Dependencies line
`- **Dependencies:** None (may run in parallel with P3.01–P3.16)` (P3.17) is
treated as empty — leading `**` markers are stripped before the `None` check,
else it yields the phantom {P3.06, P3.16, P3.17} cycle documented by it-05/it-06.

| Check | Method | Result |
|---|---|---|
| Subtask headings | `^## P<N>.<nn>` per phase ledger | 33/32/33/32/32/32/32/33/33/32/33 = **357** |
| ID sequences | IDs per phase vs expected 01..33/32 | Complete, **no duplicates, no gaps** (`seq_ok=True`) |
| Acceptance boxes, line-start | lines whose stripped form starts with `- [ ]` | 130/133/132/119/127/128/137/148/136/160/166 = **1,516** |
| CHECKLIST boxes, line-start | same, per CHECKLIST.md | 33/32/33/32/33/33/33/33/33/32/33 = **360** |
| Grand total | 1,516 + 360 | **1,876** |
| Checked boxes | lines starting with `- [x]`, phase ledgers + checklists | **0** (the single `- [x]` in the tree remains README's inline documentation of the convention, not a line-start box) |
| Dangling refs | Dependencies; union (Dependencies + Inputs) | **0 / 0** |
| Cycles, Dependencies-only | Tarjan SCC, ranges expanded | **None** |
| Cycles, union | Tarjan SCC, ranges expanded | Exactly the **4 genuinely-broken groups** ruled so by iterations 03/04/05/06: {P8.21, P8.22, P8.23}, {P3.10, P4.01, P4.11}, {P3.30, P4.16}, {P4.15, P5.26} — unchanged, no new cycle |
| Forward same-phase dep edges | Dependencies | **22**, the exact it-05/it-06 list (P3.06→P3.17; P4.04→P4.16, P4.05→P4.18, P4.09→P4.11, P4.13→P4.16, P4.14→P4.18; P6.13→P6.16; P7.01→P7.27, P7.24→P7.27; P8.18→P8.21, P8.19→P8.21, P8.19→P8.23, P8.21→P8.23, P8.27→P8.28, P8.32→P8.33; P9.11→P9.14, P9.11→P9.15, P9.12→P9.13; P10.23→P10.28, P10.29→P10.33, P10.31→P10.33, P10.32→P10.33) |
| Cross-phase forward dep edges | Dependencies | **0** |
| Files changed | `find -newer _iterations/iteration-06/findings.md` | Only `MASTER_LEDGER.md` and `README.md` (plus this patch log) — no phase file, no iteration file touched |
| `FINALIZATION.md` | `find . -name FINALIZATION.md` | **None exists** anywhere in `ledger/` |

Note: the verification script's one-line per-phase subtask print used a
double-escaped regex and printed zeros; that print line is disregarded — the
authoritative counts are the `total=357` and the per-phase `grep -c "^## P<N>."`
re-check (33/32/33/32/32/32/32/33/33/32/33) and the `seq_ok=True` sequence
comparison, all of which agree.

## Applied vs deferred

| Finding | Verdict |
|---|---|
| L-01 (it-06) — stale "v5" labels in MASTER §3, README status, history ranges | **APPLIED** (carried to v7, see deviation note above) |

**Applied: 1. Deferred: 0.** Nothing from iteration-06 was left open by this patch.

## What a re-review must confirm

1. L-01 (it-06) resolved: MASTER:58 reads v7, README:71–72 reads v7, history
   ranges read v3–v7 (README) / v3/v4/v5/v6/v7 (MASTER), counts unchanged at
   1,516 / 360 / 1,876; no other version label touched (v6 patch lines,
   "context v5", sequencing-note tags stay).
2. No subtask IDs renumbered; subtask count still 357; checkbox counts still
   1,516 / 360 / 1,876; dependency graph re-run over Dependencies **and**
   Inputs with zero real cycles; no `FINALIZATION.md` written before a fresh
   review returns zero findings.
