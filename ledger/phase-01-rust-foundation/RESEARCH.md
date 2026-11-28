# RESEARCH — Phase 1: Rust Foundation and Repository

Research cut-off for this ledger: **28 November 2026**.
Checked: **28 November 2026**. All sources below are primary sources only
(the language/tool project's own docs, release notes, or repository), except
where a source is explicitly labelled secondary. Versions and statuses are
recorded as found on the check date; anything that could not be verified is
labelled **UNVERIFIED** or written as an open verification task, not a fact.

Nothing was salvaged from the deleted old ledger
(trash_id 20261128-075305-35ca3114570444358b1faa91d8465cda); all research below
is fresh work from this pass. Phase 0's `RESEARCH.md` §§1–2, 6–7 are carried
forward here (same cut-off, same checks) and marked as such.

## 1. Rust toolchain — VERIFIED (carried from Phase 0)

| Item | Finding | Source |
|---|---|---|
| Latest stable Rust | **1.100.1, released 27 Nov 2026** (1.100.0 on 12 Nov 2026). 1.100.1 fixes a regression where some types were not inferred as having `Iterator` impls. | Rust release notes, https://dev-doc.rust-lang.org/stable/releases.html |
| 1.100.0 highlights | Never type stabilised; custom allocators; Cargo dependency cooldowns; `wasm32-wasip3` Tier 2 | Same release notes |

**Implication:** P1.03 pins 1.100.1 and re-verifies at execution time.

## 2. Cargo workspaces — VERIFIED (carried from Phase 0)

| Item | Finding | Source |
|---|---|---|
| Virtual manifest | `[workspace]` without `[package]` is a virtual manifest; `resolver` must be set explicitly (`resolver = "3"`) because there is no `package.edition` to infer it from. | The Cargo Book, https://doc.rust-lang.org/nightly/cargo/reference/workspaces.html |
| Members / inheritance | `members` supports globs (`crates/*`); `path` dependencies inside the workspace automatically become members; `[workspace.package]`, `[workspace.dependencies]`, `[workspace.lints]` inherited with `workspace = true`; `[patch]`/`[replace]`/`[profile.*]` recognised only in the root manifest. One shared `Cargo.lock` and `target/` directory. | Same Cargo Book page |
| Tip | "Keep all member packages in a flat directory (commonly `crates/`) and use a glob pattern for the `members` field." | Same Cargo Book page |

**Implication:** P1.02 follows the virtual-manifest pattern exactly.

## 3. SQLite + rusqlite — VERIFIED (carried from Phase 0)

| Item | Finding | Source |
|---|---|---|
| SQLite latest | **3.54.1, released 16 Oct 2026** (patch against 3.54.0 of 9 Oct 2026; 32-bit heap-buffer-overflow fix). 3.53.6 (13 Nov 2026) is a separate maintenance branch. | https://www2.sqlite.org/releaselog/3_54_1.html |
| rusqlite | **0.42.0, published 11 Nov 2026** — bundled SQLite 3.54.1. MIT licence. `bundled` compiles vendored SQLite from source via `cc`. Base package supports SQLite 3.45.3+. | newreleases.io record for rusqlite 0.42.0 (2026-11-11T06:47:16Z); docs.rs rusqlite README |
| rusqlite 0.43.0 | **0.43.0, published 2026-11-15** (crates.io API, confirmed in iteration-01 review). The pin stays 0.42.0: 0.43.0 was not evaluated in this pass; re-verify at build time (P1.14) before adopting it. | https://crates.io/api/v1/crates/rusqlite (iteration-01 check) |
| `bundled` guidance | "The simplest way to avoid build problems… it's the right choice for most programs that control their own SQLite databases. Generic libraries built around `rusqlite` should generally not enable it by default." | docs.rs rusqlite README |

**Implication:** P1.14 pins rusqlite 0.42.0 with `bundled` for the CLI and
re-verifies at execution time.

## 4. JSON-RPC over stdio in Rust — VERIFIED finding: the obvious crate is dead (carried from Phase 0)

| Item | Finding | Source |
|---|---|---|
| jsonrpc-core | **18.0.0, 20 Jul 2021. No longer actively developed** — the crate's own notice says "This crate is no longer actively developed; please have a look at our jsonrpsee crate." Helix removed it in 2022 for the same reason. **Do NOT adopt jsonrpc-core.** | https://lib.rs/crates/jsonrpc-core-client (notice text); Helix commit record, http://code.querie.cc/mirrors/github-com/helix-editor/helix/commit/?id=45ce1ebdb604ae8b044a012f2933e6a42574430a |
| jsonrpsee | The maintained successor (paritytech). A secondary research survey (2026-08-29) reports jsonrpsee 0.26.0 with **no stdio transport** (HTTP/WS clients, hyper-bound server) — **secondary, re-verify from the jsonrpsee repo before deciding**. | https://github.com/yexrob/bingo/blob/HEAD/docs/design/research/rust-crates.md — **secondary** |
| Hand-roll precedent | The same secondary survey's recommendation is to hand-roll JSON-RPC 2.0 (~400 lines) on `serde_json` + a line codec, as several large Rust projects do — **secondary, treat as a pattern to evaluate, not a verified fact**. | Same survey — **secondary** |
| `lsp-server` pattern | rust-analyzer's `lsp-server` crate implements stdio transport with Content-Length framing for LSP (which is JSON-RPC 2.0 based). **Not verified in this pass** — P1.12 must check its maintenance status and API from the primary source (crates.io / rust-analyzer repo) before adopting it as an option. | — (to be checked in P1.12) |

**Implication:** P1.12 spikes three options and resolves the jsonrpsee stdio
question from a primary source. The foundations' "JSON-RPC over stdio" (§13.1)
names no crate, so no foundation claim is contradicted by rejecting
jsonrpc-core.

## 5. serde / serde_json — the JSON layer (checked 28 Nov 2026)

| Item | Finding | Source |
|---|---|---|
| Role | `serde` (serialisation framework) + `serde_json` are the standard Rust JSON layer and the dependency every hand-rolled JSON-RPC option builds on. No version is pinned here — pin from `[workspace.dependencies]` at execution time (P1.02) and record the version in the lockfile. | — (no pin claimed; versions move) |
| Note | Pinning a `serde_json` version without checking is the same error as pinning rusqlite 0.43.0 on a docs.rs sighting. P1.02/P1.14's re-verification rule applies to every dependency, not only the ones named in this file. | — |

**Implication:** no serde version is asserted in this ledger. The workspace
lockfile is the record.

## 6. Rust workspace layout in the wild — how top projects structure phased plans (secondary, pattern only)

| Item | Finding | Source |
|---|---|---|
| RuSTy workspace | RuSTy (plc-lang/rusty) is organised as a Rust workspace with multiple crates (`rusty`, `plc_driver`, `plc_ast`, `plc_source`, …), GitHub Actions CI, Docker for reproducible builds. Pattern corroboration only — not a prescription for Workcell CI's crate names. | https://deepwiki.com/plc-lang/rusty — **secondary** |
| rust-plc workspace | A separate Rust PLC project (bartei/rust-plc) uses a 17-member workspace (`st-grammar`, `st-syntax`, `st-semantics`, `st-ir`, `st-compiler`, `st-engine`, `st-lsp`, …) plus `st-cli`, with musl static builds via Nix. Pattern corroboration only. | https://bartei.github.io/rust-plc/contributing/development-setup.html — **secondary** (project docs) |

**Implication:** the virtual-workspace + `crates/*` + single CLI pattern is
the established shape for multi-crate Rust PLC tooling. It corroborates P1.02's
layout; it does not decide Workcell CI's crate list (P1.04 does that from
system_design §§6.2/13.1).

## 7. Cut-off check (P1.30 evidence)

| Claim in Phase 1 | Source | Changed after 28 Nov 2026 cut-off? |
|---|---|---|
| Rust 1.100.1 (27 Nov 2026) is latest stable | Rust release notes | No change found as of 28 Nov 2026; re-verify at build time (P1.03) |
| rusqlite 0.42.0 (11 Nov 2026), bundled SQLite 3.54.1 | newreleases.io + docs.rs | 0.43.0 published 2026-11-15 (crates.io, confirmed iteration-01) — pin stays 0.42.0 (unevaluated); re-verify at build time (P1.14) |
| jsonrpc-core 18.0.0 (2021) unmaintained | lib.rs notice | Stable fact (unchanged since 2021) |
| Cargo Book workspace rules | doc.rust-lang.org | Stable; re-check only if the Cargo Book changes |

No Phase 1 foundation decision is invalidated by a post-cut-off change found
in this check.

## 8. Sources NOT used / not verified

- **UNVERIFIED items carried into Phase 2 as spikes (not facts):** jsonrpsee stdio-transport absence (secondary); hand-roll line-count claim (secondary); `lsp-server` maintenance status and API (not checked in this pass — P1.12 must check it); MatIEC version; Rust `plcopen` crate latest version; PLCverif latest version; iec-checker latest version; OpenPLC Runtime v4.4.0 (secondary).
- **Closed in iteration-01 (stale claim removed in iteration-02):** Beremiz 1.6.2 upstream release date — v1.6.2 published 2026-11-08, GitHub releases API — VERIFIED in iteration-01 (see P0 RESEARCH §3/§9/§10, P2 RESEARCH §4). It is no longer an UNVERIFIED item.
- **ASSUMPTION:** none in this file. Every dated claim above names its source. Where a date could not be confirmed from a primary source, the entry says so instead of asserting the date.
