# Workcell CI Ledger v1 — Independent Review, Iteration 01: Log

**Reviewer:** independent reviewer (did not build the ledger).
**Date:** 28 November 2026. **Verdict:** NOT READY (see `findings.md`).
**No ledger file was edited.** No `FINALIZATION.md` was written.

## Files reviewed (read in full)

- `ledger/MASTER_LEDGER.md` (98 lines), `ledger/README.md` (129 lines).
- All 11 phase directories, all five files each (55 files):
  `ledger_phase_<N>.md`, `PLAN.md`, `CONTEXT.md`, `RESEARCH.md`, `CHECKLIST.md`.
  Phase ledger line counts were not separately totalled; the whole ledger tree
  is 57 files (55 phase files + MASTER + README).
- Sources, read in full or by targeted section:
  - `docs/foundations/main.md` (518 lines, verified by `wc -l`)
  - `docs/foundations/system_design.md` (2,110 lines, verified by `wc -l`)
  - `docs/context/` v5: README + files 01–15 (2,689 lines total including
    README, verified by `wc -l`) and `_review/FINALIZATION.md` (read for the
    v5 honest limit: no fresh independent review; iteration-05 cancelled).

## Checks run

### 1. Subtask counts, IDs, checkboxes (grep / python)

| Check | Command / method | Result |
|---|---|---|
| `## P<N>.<nn>` headings per phase | `grep -c '^## P[0-9]'` per file | 33/32/33/32/32/32/32/33/32/32/32 = **355**, exactly as claimed |
| ID sequences | extracted IDs per phase | complete 01..33/32 per phase, **no duplicates, no gaps** |
| Duplicate IDs across phases | `sort \| uniq -d` over all headings | **none** |
| Acceptance boxes in phase ledgers | `grep -c '- [ ]'` per file | 132/135/134/121/129/130/139/150/133/162/163 = **1,528**, exactly as claimed |
| Checked boxes | `grep -rh '- [x\]'` over phase ledgers + checklists | **0** (the one `- [x]` in the tree is `README.md:61`, documentation of the convention) |
| CHECKLIST boxes | `grep -c '- [ ]'` per file | 33/32/33/28/34/34/34/34/33/33/33 = **361**; grand total 1,889 |
| Template fields per subtask | python split on `## P…` headings, searched each block for Objective / Trace / Inputs / Steps / Deliverable / Acceptance criteria / Owner / Dependencies / Verification / Risks | all present in 353/355; **P6.02 and P6.27 lack `Deliverable`** (finding L-04) |
| Dependency/input references | all `P<N>.<nn>` refs in Dependencies and Inputs lines checked against the 355 valid IDs | **0 dangling** |
| Forward dependencies | dependency target number > own number (same phase) or later phase | **20 edges** in phases 3, 4, 6, 7, 8, 9, 10 (finding M-03; includes the P8.27↔P8.28 circle and P3.10→Phase 4, finding H-03) |

### 2. Trace resolution (automated + manual)

- Extracted every `system_design §…` and `main.md §…` reference in all 55 ledger
  files and checked the section number against the real heading sets
  (system_design §§1–20 with subsections; main.md §§2–12 — main.md has no §1).
  Result: **all section numbers resolve**, except that two traces attribute
  wrong *contents* to a real section (findings H-01, H-02). The only `main.md §1`
  mentions are correct negative examples (P0.29, P2.30, Phase 0 PLAN/CONTEXT/
  CHECKLIST). No trace cites a section above §20.
- Semantic spot-checks against the foundation text (all passed except H-01/H-02):
  §7.2 (9 nodes / 8 relations / 6 provenance fields), §7.3 (8 cases), §8.1 (10
  inputs), §8.3 (3 modes), §8.4 (10 conditions), §8.5 (6 values / 5 scope fields /
  18-42-24), §9.1 (4 signals / 5 states / 2 properties / 10-cycle deadline),
  §9.2 (6 semantics), §9.3 (5 parts; exactly 4 signals undeclared in §9.1),
  §10.1 (12 operations / 8 capabilities), §11.1 (13 fields), §14.2 (10 rows),
  §14.3 (10 scenarios), §14.4 (7 mutations), §5.6 (6 operators), §15.1 (4
  strategies + optional E), §15.2 (4 formulas + 7 measures), §17 (8 criteria),
  §6.2 (13 modules), §3.1 (7 not-defensible items), §5.2 Model A (6 states).
  Context 07's §7.2 section lists the correct nine/eight — the P2.16/P2.17
  lists were invented by the Phase 2 builder, not copied from context.
- ADR-001–012 mentions in phase ledgers: 15/15/2/6/4/1/10/16/2/7/4/7 — all 12
  present; P0.14 transcribes all 12 as PROPOSED. OQ-01–OQ-35 mentions: all 35
  present (3–26 mentions each); P0.28 maps all 35 to owners.

### 3. Cross-phase consistency

- Handover subtask present as last subtask of every phase except Phase 8
  (P8.32 hands to the coordinator with a "no Phase 9" condition — finding H-04).
  All other handovers name the next phase.
- CHECKLIST-to-subtask mapping: every phase names each subtask individually
  except Phase 3 (P3.05–P3.10 bundled in one box; P3.06–P3.09 have no
  individual box — finding M-02). Extra gate-review boxes in P4/P5/P6/P7 (34
  boxes) and the P3 28th box are undocumented in README.
- Duplication scan (titles + grep for `P8.21`/`P8.23` in Phase 9 and `P9.` in
  Phase 8): corpus, ground truth, metrics and harness are built in both
  Phase 8 and Phase 9 with zero cross-references (finding H-05).
- Metrics layering P3.25 (define) → P8.19 (define+compute) → P9.12 (implement)
  is stated as layering and cross-referenced; not counted as duplication.
- Gate 5 claimed by Phase 8 (header + P8.18–P8.28), Phase 9 (P9.11, P9.28–P9.29)
  and Phase 10 (P10.02, P10.10) with no single owner (finding H-04).

### 4. Hard rules (grep across all ledger files)

- `CellGuard`: only in prohibition contexts (MASTER §7, phase headers,
  P0.04/P0.05, CONTEXT files). **Pass.**
- `vendor-neutral` / `vendor neutral`: only in prohibitions ("No universal
  vendor-neutrality claim") and the §1 rule. **Pass.**
- Safety/certification (`ISO 10218` / `IEC 61508` / `IEC 62061` / `ISO 13849` /
  `certif`): only negations, boundary statements, or the P10.19/P10.21
  alignment/boundary subtasks. **Pass.**
- Unqualified `PASS`: every hit sampled is a scoped definition, a negation
  ("never become an unqualified PASS"), or the §8.5 table. **Pass.**
- `70% faster`: only as a prohibited example. **Pass.**
- `UNVERIFIED` occurrences: 68 in RESEARCH.md files, 56 in phase ledgers —
  all sampled uses label open items as open, not as fact, except the items
  listed in findings (M-01 states a false negative; L-08 reprints a forbidden
  wording while flagged).

### 5. Research spot-checks against primary sources

| Claim | Source checked | Method / status | Result |
|---|---|---|---|
| Dantas Zenodo v1.5.2, 27 Nov 2026, record 24573176, DOI 10.5281/zenodo.24573176 | Zenodo API | `GET https://zenodo.org/api/records/24573176` — HTTP 200; `version: 1.5.2`, `publication_date: 2026-11-27`, `is_last: true`; DOI resolves (200) | **CONFIRMED** — ruling in findings L-01 |
| Duplicate v1.5.0 record 24573144 (27 Nov 2026) | Zenodo API | `GET …/records/24573144` — HTTP 200; version 1.5.0, 2026-11-27 | **CONFIRMED** (other v1.5.0: record 24496492, 2026-11-24) |
| Dantas arXiv 2609.18994: 50 programs / 83 variants, submitted 17 Jul 2026 | arXiv | `browser.open https://arxiv.org/abs/2609.18994` (crawled 28 Nov 2026 07:56 UTC) — abstract confirms all three | **CONFIRMED** |
| Rust 1.100.1 (stable, 27 Nov 2026) | Rust static dist | `channel-rust-stable.toml` dated 2026-11-27; `[pkg.rust] version = "1.100.1 (20ddd0171 2026-11-25)"`; 1.100.1 channel file HTTP 200 | **CONFIRMED** |
| SQLite 3.54.1 latest | sqlite.org | download page lists 3.54.1 as latest; chronology lists 3.54.1 then 3.54.0 | **CONFIRMED** (release date 16 Oct 2026 as stated in ledger, not independently re-checked) |
| rusqlite 0.42.0 (11 Nov 2026); 0.43.0 release date | crates.io API | `GET https://crates.io/api/v1/crates/rusqlite` (with UA header; bare curl returned empty) — `max_version: 0.43.0`, versions: 0.43.0 **2026-11-15**, 0.42.0 2026-11-11 | 0.42.0 confirmed; **0.43.0 date 2026-11-15 contradicts the ledger** (finding M-01) |
| Beremiz v1.6.2 (08 Nov 2026) | GitHub API | `Beremiz/Beremiz` releases: v1.6.2 published 2026-11-08, v1.6.1 2026-10-31 | **CONFIRMED** (finding L-02) |
| CODESYS Test Manager 5.2.0.0 (11 Nov 2026) | CODESYS (search) | codesys.com releases page: "November 11, 2026 — Latest version: 5.2.0.0"; data sheet creation 2026-11-09, lists 5.2.0.0 | **CONFIRMED** |
| CODESYS V3.5 SP22 exists | CODESYS (search) | SP22 3.5.22.0 released 24 Mar 2026; Patch 4 (3.5.22.40) 30 Sep 2026 | **CONFIRMED** (supports the "--noUI requires SP22+" claim) |
| PLCSIM Advanced V8.0; TIA Test Suite V21 | Siemens (search) | support.industry.siemens.com entries 109990051 (V8.0 download/trial), 109990055 (Test Suite V21), 109997586 (V21 releases Dec 2025; V8.0 successor to V7.0) | **CONFIRMED** |
| NIST SP 800-82 Rev. 4 draft | NIST CSRC (search) | CSRC drafts-open-for-comment: "11/30/2026 — SP 800-82 Rev. 4 — Comments Due: 11/30/2026"; IPD published 21 Sep 2026; Rev. 3 (Sep 2023) still in force | **CONFIRMED** |
| ISSRE 2023 DOI 10.1109/ISSRE59848.2023.00040 | doi.org | `curl -L` → HTTP 202 | **CONFIRMED** (resolves) |
| Weiser 1984 DOI 10.1109/TSE.1984.5010248 | doi.org | HTTP 202 | **CONFIRMED** (resolves) |
| Murata 1989 DOI 10.1109/5.24143 | doi.org | HTTP 202 | **CONFIRMED** (resolves) |
| Alur & Dill 1994 DOI 10.1016/0304-3975(94)90010-8 | doi.org | HTTP 200 | **CONFIRMED** (resolves) |
| Ulewicz et al. IECON 2014 DOI 10.1109/IECON.2014.7048875 | doi.org | HTTP 202 | **CONFIRMED** (resolves; paper text not read — ledger correctly calls it a candidate identification) |
| Rothermel & Harrold 1997 DOI 10.1145/248233.248262 | doi.org | curl returned 000 (ACM blocks curl) | **Not independently re-verified by me**; carried from context v5 (ACM DL + OpenAlex + Purdue PDF cited there) |
| Lamport 1994 DOI 10.1145/177492.177726 | doi.org | curl returned 000 (ACM blocks curl) | **Not independently re-verified by me**; carried from context v5 |
| Ramadge & Wonham 1987 DOI 10.1137/0325013 | doi.org | HTTP 403 (SIAM blocks curl) | **Not independently re-verified by me**; carried from context v5 |
| STMutants arXiv:2606.05499 | arXiv | `curl https://arxiv.org/abs/2606.05499` — title confirmed | **CONFIRMED** (exists; the 110/108 mutant counts and κ=0.87 were not re-checked against the paper text) |
| jsonrpc-core 18.0.0 unmaintained | lib.rs notice (cited in ledger) | Not re-fetched by me | Carried; not a finding |
| IEC 61131-3:2025 / IEC 61131-10:2019 / OPC UA Robotics 1.02 / ISO 10218-2:2025 / IEC 62443-4-1:2018 | context 03 (carried) | Not re-fetched (paywalled / catalogue); the "2026 edition" 62443 claim is correctly rejected in P10.19/R-P10-02 on the IEC catalogue | Carried; no finding |

Notes on method: the crates.io API returned an empty body without a
`User-Agent` header (first attempt failed with a JSON parse error); with a UA
header it returned full data. The arXiv export API (`export.arxiv.org/api/query`)
returned empty bodies via curl for both IDs queried; the same records were
confirmed via `browser.open` (2609.18994) and direct `arxiv.org/abs` curl
(2606.05499 title). The CODESYS `--noUI` help page itself was not opened by me;
the claim is corroborated by the SP22-existence check plus the search-result
snippets from the CODESYS releases/data-sheet pages.

## What was verified vs not verified

**Verified by me (primary source or foundation text):** all counts and ID
sequences; all trace section numbers; the foundation-internal counts listed in
§2 above; hard-rule compliance (sampled greps, all hits in the categories
above); the version/date claims in the table above marked CONFIRMED; the
Dantas ruling (L-01); the Beremiz date (L-02); the rusqlite 0.43.0 correction
(M-01); the P2.16/P2.17 vocabulary errors (H-01/H-02, against §7.2 text and
context 07); the §9.1/§9.3 four-signal inconsistency; the P8.27↔P8.28 circle
and the 20 forward dependencies; the Phase 8/9 duplication (grep both ways).

**Not verified by me (carried from context v5 / the ledger, labelled as such
in the ledger):** full texts of the ISSRE 2023, Rothermel & Harrold 1997,
Weiser 1984, Ramadge & Wonham 1987, Murata 1989, Alur & Dill 1994, Lamport
1994, Ulewicz et al. 2014 and STMutants papers (DOIs checked for resolution
where possible; paper texts not read); IEC/ISO standard texts (paywalled);
the CODESYS Test Manager `--noUI` help page content beyond search snippets;
MatIEC / iec-checker / PLCverif / TcUnit latest versions (the ledger correctly
labels all UNVERIFIED — no finding); OpenPLC Runtime v4.4.0 (secondary only in
the ledger — no finding); the ABB "High active handshake" manual passage
(carried from context 08 — no finding).

## Gaps checked (no finding)

Go/no-go five items (P10.05–P10.09 + verdict P10.10 with stop condition first);
Gate 0 spikes A/B/C (P0.17 plan; P5.17–P5.19 run; P5.20 criteria; P5.21
decision); §8.5 result semantics across P3.23/P3.24/P5.31/P6.16/P6.17; ADR and
OQ coverage (P0.14, P0.28); licence UNDECIDED with the Gate 5 audit circularity
recorded (P0.20, P8.26); handover subtasks in all phases except Phase 8.
