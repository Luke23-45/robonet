# RESEARCH — Phase 0: Product Freeze, Decisions, and Go/No-Go

Research cut-off for this ledger: **28 November 2026**.
Checked: **28 November 2026**. All sources below are primary sources only
(the standard body, the publisher, the vendor's own publication, or the
project's own repository/releases page), except where a source is explicitly
labelled secondary. Versions and statuses are recorded as found on the check
date; anything that could not be verified is labelled **UNVERIFIED** or written
as an open verification task, not a fact.

Context v5 (`docs/context/`, FINALIZED 28 Nov 2026) had NO fresh independent
review, so every version/date/number this phase acts on was re-verified here
against a primary source. Where this file agrees with a context v5 verdict,
the verdict is marked "corroborated"; where it differs, the difference is
stated. Nothing was salvaged from the deleted old ledger
(trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda); all research below
is fresh work from this pass.

## 1. Rust toolchain — VERIFIED

| Item | Finding | Source |
|---|---|---|
| Latest stable Rust | **1.100.1, released 27 Nov 2026** (1.100.0 on 12 Nov 2026). 1.100.1 fixes a regression where some types were not inferred as having `Iterator` impls (revert of an unstable `const Iterator` change). | Rust release notes, https://dev-doc.rust-lang.org/stable/releases.html — "Version 1.100.1 (2026-11-27)" |
| 1.100.0 highlights | Never type stabilised; custom allocators (`Vec::new_in`, `Box::new_in`); Cargo dependency cooldowns; `wasm32-wasip3` Tier 2 | Same release notes (1.100.0, 2026-11-12) |
| Context v5 agreement | Context 10 stated "Rust 1.100.1 released 27 Nov 2026 (1.100.0 12 Nov)" — **corroborated** | context 10 |

**Implication for Phase 0:** P1.03 (Phase 1) pins Rust 1.100.1. Re-verify at
build time; versions move. Note 1.100.0 shipped with a regression fixed a day
before this ledger's cut-off — pin the patch release, not the minor line.

## 2. SQLite + rusqlite — VERIFIED

| Item | Finding | Source |
|---|---|---|
| SQLite latest | **3.54.1, released 16 Oct 2026** (patch against 3.54.0 of 9 Oct 2026; fixes a possible heap-buffer overflow on 32-bit builds). A 3.53-branch maintenance release, 3.53.6, followed on 13 Nov 2026. | SQLite release history, https://www2.sqlite.org/releaselog/3_54_1.html and https://sqlite.org/draft/changes.html |
| rusqlite | **0.42.0, published 11 Nov 2026** — bumps bundled SQLite to 3.54.1. MIT licence. `bundled` feature compiles the vendored SQLite from source via `cc`. | newreleases.io record for rusqlite 0.42.0 (published 2026-11-11T06:47:16Z); docs.rs rusqlite README ("currently SQLite 3.54.1 (as of rusqlite 0.43.0 / libsqlite3-sys 0.40.0)") |
| rusqlite 0.43.0 | **0.43.0, published 2026-11-15** (crates.io API, confirmed in iteration-01 review) — bundled SQLite 3.54.1. The pin stays 0.42.0: 0.43.0 was released 13 days before the ledger cut-off and was not evaluated in this pass; re-verify at build time (P1.14) before adopting it. | https://crates.io/api/v1/crates/rusqlite (iteration-01 check) |
| Context v5 agreement | Context 10 stated SQLite 3.54.1 (2026-10-16) and 3.53.6 (2026-11-13) — **corroborated** | context 10 |

**Implication for Phase 0:** P1.14 (Phase 1) pins rusqlite 0.42.0 with the
`bundled` feature (SQLite 3.54.1). The bundled-vs-system SQLite choice is a
Phase 1 decision, not a Phase 0 freeze.

## 3. Beremiz + MatIEC — VERIFIED (capability and version)

| Item | Finding | Source |
|---|---|---|
| Beremiz | Open-source IEC 61131-3 IDE and runtime since 2007. IDE GPLv2-or-later; Python reference runtime LGPLv2.1-or-later; C++ runtime GPLv3-or-later. Uses PLCopen TC6 XML for project storage; compiles PLC to C via MatIEC, then to native code. | https://beremiz.org/ (project homepage); https://beremiz.org/derivatives (licence table) |
| Beremiz version | **v1.6.2, published 2026-11-08** — **VERIFIED in iteration-01 via the GitHub releases API** (Beremiz/Beremiz; v1.6.1 2026-10-31, v1.6.0 2026-09-13). Corroborated in this pass via the ALT Linux build record for beremiz.git 1.6.2-alt1 (built 9 Nov 2026, "New version 1.6.2", upgrading 1.6.1-alt2). | https://github.com/Beremiz/Beremiz/releases (iteration-01 check); https://lore.altlinux.org/sisyphus-incominger/girar.task.440302.1.1@gyle.mskdc.altlinux.org/t/ |
| MatIEC | IEC 61131-3 compiler (beremiz/matiec, GPL-3.0). Based on the final draft of IEC 61131-3 2nd Ed. (2001-12-10). Produces `iec2c` (ST/IL/SFC → ANSI C) and `iec2iec` (→ IEC 61131-3). Beremiz invokes `iec2c` on generated ST. | https://github.com/beremiz/matiec (README) |
| MatIEC version | **UNVERIFIED** — no version tag or release was confirmed in this pass. Do not pin a MatIEC version. | — |
| Context v5 agreement | Context 04/09 stated Beremiz v1.6.2 (08 Nov 2026) — **VERIFIED in iteration-01 via the GitHub releases API (v1.6.2 published 2026-11-08)**; MatIEC unversioned — **agrees** | context 04, 09 |

**Implication for Phase 0:** Spike C (P0.17) evaluates Beremiz 1.6.2. The
GPLv2/GPLv3/LGPL mix is a licence input to P0.20, not a licence choice.

## 4. RuSTy (Rust ST compiler) — VERIFIED, with a scope limit that matters

| Item | Finding | Source |
|---|---|---|
| What it is | RuSTy is an ST compiler written in Rust using LLVM; "Most of the IEC 61131-3 standard for ST and general programming is supported." LGPLv3. | https://plc-lang.github.io/rusty/api/rusty/index.html (project docs) |
| Latest release | **v1.0.5, 2026-09-14** (changelog since v1.0.4). v1.0.0 was released earlier in 2026; 1.1.0-dev work is in progress. | https://github.com/PLC-lang/rusty/releases/tag/v1.0.5 |
| Graphical languages | A CFC transpiler rewrite is in progress (PR #1808, Jul 2026: "variable source/sinks"; stacked PRs for returns, connectors, stateful blocks, functions). The `plc_xml` crate was deleted as part of that rewrite. **Graphical-body transpilation is not a finished capability — do not assume RuSTy parses FBD/LD/SFC bodies.** | https://github.com/PLC-lang/rusty/pull/1808 |
| Context v5 status | RuSTy is **not mentioned** in context v5 or the foundations. This is a new finding from this pass, not a corroboration. | — |

**Implication for Phase 0:** RuSTy is a Phase 2 parser-evaluation candidate
(P2.04), not a Phase 0 decision. Its ST-only scope and unfinished graphical
support must be in the evaluation criteria.

## 5. PLC parsing libraries — VERIFIED (existence), UNVERIFIED (latest versions)

| Item | Finding | Source |
|---|---|---|
| Python `plcopen` | **plcopen 1.0.1 (PyPI, 26 Jan 2023)** — Python class model for PLCopen XML generated with xsdata; parse/serialise PLCopen XML; includes manually created classes for CODESYS-specific elements. Old (2023) — evaluate before adopting. | https://pypi.org/project/plcopen/ |
| Rust `plcopen` crate | `plcopen` crate in radevgit/plc — type-safe parser for PLCopen TC6 XML v2.01, generated from the official TC6 schema, quick-xml + serde, ST extraction (`extract_all_st_from_xml`), security hardening (`from_str_secure`), round-trip serialisation. **Latest version UNVERIFIED** — the source consulted was a DeepWiki summary (secondary), not the crate's own releases page. | https://deepwiki.com/radevgit/plc/2.2-plcopen-xml-parser-(iec-61131-3-tc6) — **secondary** |
| PLCreX | Python framework orchestrating PLC tools; ST parsing via `blark` 0.5.0 / `lark` 1.1.7; PLCopen XML validation via `xmlschema` 2.1.1; `iec-check` wraps IEC-Checker v0.4. Versions are from a DeepWiki summary (secondary) — re-verify from the repo before citing. | https://deepwiki.com/marwern/PLCreX — **secondary** |
| iec-checker | Open-source static analyser for IEC 61131-3; 26 PLCopen guideline checks; ST, PLCopen XML, SEL XML input; JSON output for CI; ST dialect compatible with MatIEC. **Latest version UNVERIFIED** — context v5 records no version tag visible on the releases page (4 untagged pre-releases). PLCreX docs reference a `v0.4` Windows binary (`iec_checker_Windows_x86_64_v0.4.exe`) — that is a downstream reference, not a verified upstream release. | https://raw.githubusercontent.com/jubnzv/iec-checker/master/README.md (project README, primary); context 04 |
| PLCverif | CERN model-checking platform; open source since Sep 2020; ST support, CBMC backend. **Latest version UNVERIFIED** — no release page was confirmed in this pass. | https://arxiv.org/abs/2203.17253 (status paper, primary); context 04 |
| ESBMC-PLC | Research prototype (arXiv:2606.15461v2), explicit LD subset, 241 labelled LD variants, proves 127 safe — **not a released product**. | context 04 (verified narrow) |
| OpenPLC Runtime | v4.4.0 released 25 Nov 2026 per a secondary directory listing (selfhost.directory) — **UNVERIFIED from a primary source**; listed here only as a candidate for the Phase 2 spike list, not as a verified version. | https://selfhost.directory/project/openplc-runtime — **secondary** |

**Implication for Phase 0:** all of the above are Phase 2 evaluation inputs
(P2.03–P2.06). None is selected here. The pattern to note: the PLC tooling
ecosystem has many small, sparsely-versioned tools — pinning a version without
a primary-source check is exactly the error context v5 flags.

## 6. Cargo workspaces (Rust foundation practice) — VERIFIED

| Item | Finding | Source |
|---|---|---|
| Virtual manifest | A `Cargo.toml` with `[workspace]` but no `[package]` is a virtual manifest; a virtual workspace has no `package.edition` to infer the resolver from, so `resolver` must be set explicitly (`resolver = "3"`). | The Cargo Book, https://doc.rust-lang.org/nightly/cargo/reference/workspaces.html |
| Members / inheritance | `members` supports globs (`crates/*`); `path` dependencies inside the workspace automatically become members; `[workspace.package]`, `[workspace.dependencies]`, `[workspace.lints]` are inherited by members with `workspace = true`; `[patch]`/`[replace]`/`[profile.*]` are recognised only in the root manifest. All members share one `Cargo.lock` and one `target/` directory. | Same Cargo Book page |
| Tip | "Keep all member packages in a flat directory (commonly `crates/`) and use a glob pattern for the `members` field." | Same Cargo Book page |

**Implication for Phase 0:** Phase 1 (P1.02) follows the virtual-manifest
pattern. The `resolver = "3"` requirement is a hard rule for a virtual
workspace, not a style choice.

## 7. JSON-RPC over stdio in Rust — VERIFIED finding: the obvious crate is dead

| Item | Finding | Source |
|---|---|---|
| jsonrpc-core | **18.0.0, 20 Jul 2021. No longer actively developed** — the crate's own notice says "This crate is no longer actively developed; please have a look at our jsonrpsee crate." The Helix project removed it in 2022 for the same reason. **Do NOT adopt jsonrpc-core.** | https://lib.rs/crates/jsonrpc-core-client (notice text); Helix commit record, http://code.querie.cc/mirrors/github-com/helix-editor/helix/commit/?id=45ce1ebdb604ae8b044a012f2933e6a42574430a |
| jsonrpsee | The maintained successor (paritytech). A secondary research survey (2026-08-29) reports jsonrpsee 0.26.0 with **no stdio transport** (HTTP/WS clients, hyper-bound server) — **secondary, re-verify from the jsonrpsee repo before deciding**. | https://github.com/yexrob/bingo/blob/HEAD/docs/design/research/rust-crates.md — **secondary** |
| Consequence | system_design §13.1 proposes "JSON-RPC over stdio" without naming a crate. The choice is genuinely open: hand-roll minimal JSON-RPC 2.0 framing on `serde_json` over stdio, or adopt jsonrpsee with a custom stdio transport, or reuse the `lsp-server` crate's stdio pattern. Phase 1 must spike this (P1.12) — it cannot be decided by naming jsonrpc-core. | — |

**Implication for Phase 0:** recorded here so the handover (P0.33) warns
Phase 1 explicitly. This is the single most consequential research finding of
this phase: the foundations' proposed protocol has no maintained off-the-shelf
Rust implementation for stdio.

## 8. Standards re-check (context v5 verdicts carried, spot-corroborated)

| Item | Finding | Source |
|---|---|---|
| IEC 61131-3 Ed. 4 (2025-05-22), IEC 61131-10 Ed. 1 (2019-04), OPC UA Robotics 1.02 (2025-09-08), ISO 10218-2 2nd ed. (5 Feb 2025), IEC 62443-4-1 Ed. 1 (2018-01-15), NIST SP 800-82 Rev. 3 (Sep 2023, final), Rev. 4 (21 Sep 2026, draft, comments to 30 Nov 2026) | **Carried from context 03 (VERIFIED 28 Nov 2026).** Not re-fetched in this pass: the IEC/ISO texts are paywalled and the NIST dates were verified in the context pass two days of work ago. Spot-check: the NIST Rev. 4 draft page and comment-period end (30 Nov 2026) match the context record. Re-verify Rev. 4 status after 30 Nov 2026 (P0.30). | context 03; https://csrc.nist.gov/pubs/sp/800/82/r4/ipd |
| CODESYS PLCopen XML quote | "PLCopen XML defines a subset of the elements known in CODESYS. 100% compatibility is thus not guaranteed." — **carried from context 03 (verified verbatim 28 Nov 2026)**. | https://help.plc.abb.com/AB270_en/_cds_project_export_import.html (per context 03) |
| Dantas Zenodo v1.5.2 | **VERIFIED in iteration-01 via the Zenodo API**: v1.5.2 published 27 Nov 2026, record 24573176, DOI 10.5281/zenodo.24573176, `is_last: true`, 117 benchmarks / 186 variants; duplicate v1.5.0 record 24573144 (27 Nov 2026) also confirmed — pin by record/DOI. Never cite v1.2.0. | Zenodo API, record 24573176 (iteration-01 check) |

## 9. Cut-off check (P0.30 evidence)

| Claim in Phase 0 | Source | Changed after 28 Nov 2026 cut-off? |
|---|---|---|
| Rust 1.100.1 (27 Nov 2026) is latest stable | Rust release notes | No change found as of 28 Nov 2026; re-verify at build time |
| SQLite 3.54.1 (16 Oct 2026) is latest mainline | sqlite.org | No change found as of 28 Nov 2026; 3.53.6 (13 Nov) is a separate maintenance branch |
| rusqlite 0.42.0 (11 Nov 2026), bundled SQLite 3.54.1 | newreleases.io + docs.rs | 0.43.0 published 2026-11-15 (crates.io, confirmed iteration-01) — pin stays 0.42.0 (unevaluated); re-verify at build time |
| RuSTy 1.0.5 (14 Sep 2026) | GitHub releases | No change found as of 28 Nov 2026 |
| Beremiz 1.6.2 | GitHub releases API (iteration-01) | v1.6.2 published 2026-11-08 — VERIFIED, no longer corroborated-only |
| NIST SP 800-82 Rev. 4 still a draft | NIST CSRC | Comment period closes 30 Nov 2026 — **re-check status after that date** |
| jsonrpc-core 18.0.0 (2021) unmaintained | lib.rs notice | Stable fact (unchanged since 2021) |

No Phase 0 freeze decision is invalidated by a post-cut-off change found in
this check. The one after-cut-off event to re-check at the next gate is the
NIST Rev. 4 comment close (30 November 2026).

## 10. Sources NOT used / not verified

- No blog summary was used as a source for what a standard says. Secondary sources above (DeepWiki summaries, selfhost.directory, the bingo crate survey, newreleases.io) are labelled secondary and listed as open verification tasks; no Phase 0 decision relies on them.
- **UNVERIFIED items carried into Phase 1/2 as spikes (not facts):** MatIEC version; Rust `plcopen` crate latest version; PLCverif latest version; iec-checker latest version; jsonrpsee stdio-transport absence (secondary); OpenPLC Runtime v4.4.0 (secondary).
- **Closed in iteration-01:** Beremiz 1.6.2 upstream release date (v1.6.2 published 2026-11-08, GitHub releases API) and Dantas Zenodo v1.5.2 (record 24573176, DOI 10.5281/zenodo.24573176) — both VERIFIED in iteration-01.
- **ASSUMPTION:** none in this file. Every dated claim above names its source. Where a date could not be confirmed from a primary source, the entry says so instead of asserting the date.
