# Phase 10 — Pilot Verification + Release Hardening: Research

**Checked:** 28 November 2026
**Rule:** Primary sources only (official docs, repos, standards bodies, publishers). Where a primary source could not be verified, the item is recorded as an open verification task, not as a fact. Versions and statuses below are as found on the check date; re-verify at the time of use — standards, drafts, and release practices move.

## R-P10-01 — NIST SP 800-82 Rev. 3 (final) and Rev. 4 (draft) — VERIFIED

**Rev. 3 — VERIFIED final:** NIST SP 800-82 Rev. 3, "Guide to Operational Technology (OT) Security", final, September 2023. DOI: 10.6028/NIST.SP.800-82r3. "Specifically addresses OT security while accounting for performance, reliability and safety constraints" (system_design §12).

**Rev. 4 — VERIFIED: still an initial public draft (28 Nov 2026):** SP 800-82 Rev. 4, Initial Public Draft, published 21 Sep 2026; status **Draft** on CSRC; comment period 21 Sep–30 Nov 2026. The comment period closed 30 Nov 2026 — two days after this check — so the status must be re-checked before any later use (P10.20 owns the re-check; context 03, OQ-10).

**Sources:**
- https://www.nist.gov/publications/guide-operational-technology-ot-security (Rev. 3)
- https://doi.org/10.6028/NIST.SP.800-82r3
- https://csrc.nist.gov/pubs/sp/800/82/r4/ipd (Rev. 4 IPD page)

**Use in this phase:** P10.20 (Rev. 3 baseline + Rev. 4 re-check). No Rev. 4 requirement is cited as settled while it is a draft.

## R-P10-02 — IEC 62443-4-1 — VERIFIED: 2018 Ed. 1.0 is current; "2026 edition" claim contradicted; Ed. 2.0 forecast UNVERIFIED

**Status (IEC webstore catalogue, opened 28 Nov 2026):** IEC 62443-4-1:2018, "Security for industrial automation and control systems — Part 4-1: Secure product development lifecycle requirements", Edition 1.0, publication date 2018-01-15, stability date 2027, 54 pages. The lifecycle "includes security requirements definition, secure design, secure implementation (including coding guidelines), verification and validation, defect management, patch management and product end-of-life" and "can be applied to new or existing processes for developing, maintaining and retiring hardware, software or firmware". The requirements "only apply to the developer and maintainer of the product, and are not applicable to the integrator or the user of the product."

**Conflicting secondary claim — NOT acted on:** a vendor blog (lytiscometal.com) claims IEC 62443-4-1:2026 was published 5 May 2026, with IEC 62443-4-1:2018 certifications expiring 1 Jan 2027. The IEC catalogue still lists 2018 Ed. 1.0 as the current edition, so the catalogue governs and the 2026 claim is treated as an UNVERIFIED secondary claim. Do not act on it.

**Ed. 2.0 forecast — UNVERIFIED (secondary only):** softwaresecurity.com (checked against the IEC webstore, 10 Oct 2026) states "Edition 2.0 is in preparation and not yet published" with a forecast publication of 21 Apr 2028. This was not verified against the IEC catalogue in this pass; treat the date as an unverified forecast.

**Related:** a draft European amendment (EN IEC 62443-4-1:2018/prAA, March 2026, CLC/TC 65X) adds an SBOM definition, per secondary sources — also UNVERIFIED by this pass; the 2018 edition itself never names an SBOM (its SM-9/SM-10/DM/SUM requirements depend on component knowledge). Do not cite the prAA draft as a requirement.

**Source:** https://webstore.iec.ch/en/publication/33615

**Use in this phase:** P10.19 (SDL alignment check — process only, not certification). The 2018 edition is a process standard for product development; do not cite it as a product certification or as proof that a build is secure (context 03).

## R-P10-03 — ISO 10218-2:2025 — VERIFIED

**Status (ISO page, opened 28 Nov 2026; page crawled 25 Nov 2026):** ISO 10218-2:2025, "Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells", 2nd edition, published 5 Feb 2025. Scope: "the design, integration, commissioning, operation, maintenance, decommissioning and disposal" of industrial robot applications and cells, plus integration of machines and components and information for use.

**Foundation paraphrase gap (recorded, context 11):** system_design §12.3's scope sentence omits "disposal" ("…maintenance and decommissioning of industrial robot applications and cells"); the ISO abstract includes "decommissioning **and disposal**". The abstract governs. The foundations are not edited from here.

**Source:** https://www.iso.org/standard/73934.html

**Use in this phase:** P10.21 (safety-boundary statement). Design use is boundary only: Workcell CI results must not be represented as satisfying ISO 10218-2 requirements.

## R-P10-04 — Release practice at top projects (Rust release process; SemVer) — VERIFIED (primary sources)

**Rust release process (Rust Forge, primary source):** the Rust project releases via a version-number bump PR (which forks the beta branch), beta promotion, a pre-release testing period, and a stable promotion, with backports cherry-picked into the stable branch and a release-notes update. Promotion steps happen on Mondays to maximise the pre-release testing period; the beta release runs daily at 00:00 UTC. Source: https://forge.rust-lang.org/release/process.html (read via search, 28 Nov 2026).

**Semantic Versioning 2.0.0 (primary source):** MAJOR.MINOR.PATCH; `0.x.y` is initial development, where breaking changes are expected and compatibility is not guaranteed; pre-release versions use the `x.y.z-pre.N` form (e.g. `1.42.0-alpha.0`). A Rust-specific corroboration (secondary): Cargo treats `0.x` requirements conservatively — a change from `0.8.3` to `0.9.0` is treated like a potentially breaking change. Source: https://semver.org/ (SemVer 2.0.0 specification; the Rust-process page is the primary source for the process, semver.org for the versioning rules).

**How top projects structure phased plans (background):** the Rust release process above is the concrete reference used in this phase for RC naming, pre-release testing, and rebuild rules. No other project's release checklist was verified in this pass; do not cite any other project's process from this file.

**Use in this phase:** P10.12 (RC version `0.1.0-rc.N`, changelog, rebuild rule), P10.25–P10.26 (build procedure, rollback/withdrawal). The Rust process is a reference pattern adapted to Workcell CI's scale, not a copy: Workcell CI has no beta channel, no rustup distribution, and no release team — the adaptation is recorded in P10.12.

## R-P10-05 — Dantas et al. 2026 (benchmark pin) — carried from Phase 9 (R-P9-02)

ArXiv:2609.18994 (submitted 17 Jul 2026; manuscript 50 programs / 83 variants); Zenodo v1.5.0 published 24 Nov 2026 (117 benchmarks / 186 variants) — both VERIFIED 28 Nov 2026. Zenodo v1.5.2 (27 Nov 2026, record 24573176, DOI 10.5281/zenodo.24573176) VERIFIED in iteration-01 via the Zenodo API (`is_last: true`, 117 benchmarks / 186 variants). Pin by record/DOI at the time of use; never v1.2.0. Full detail in Phase 9 RESEARCH.md R-P9-02. Used here only as background to P10.03/P10.08 (the benchmark the go/no-go item 4 refers to is the Phase 9 corpus, not Dantas directly).

## R-P10-06 — ISSRE 2023 (selection-benefit precedent) — carried from Phase 9 (R-P9-01)

DOI 10.1109/ISSRE59848.2023.00040; precise result 8h 07m 44s → 44m 11s (FRTD first-order mutants, fitness f7, FDC-based combinations only) — VERIFIED 28 Nov 2026. Full detail in Phase 9 RESEARCH.md R-P9-01. Used here only as background to P10.08 (the selection-benefit evidence comes from the Phase 9 benchmark on the Workcell CI corpus, not from the ISSRE 2023 result).

## R-P10-07 — IEC 61508 / IEC 62061 / ISO 13849 — NO edition/date verified

Per context 03: these three standards are named only in system_design §1 as standards Workcell CI compliance is *not* established by. No edition or date was verified in the 28 Nov 2026 standards pass. Do not add edition claims without a fresh check.

**Use in this phase:** P10.21 names them only in the no-compliance rule, without editions.

## Open verification tasks from this file

1. Re-check NIST SP 800-82 Rev. 4 status at https://csrc.nist.gov/pubs/sp/800/82/r4/ipd after 30 Nov 2026 (P10.20; OQ-10).
2. Re-check the IEC 62443-4-1 catalogue entry before citing the edition in any later document; resolve the "2026 edition" conflict only from the IEC catalogue.
3. CLOSED in iteration-01: the Dantas Zenodo v1.5.2 release was confirmed via the Zenodo API (record 24573176). P9.16 owns the pin and re-verifies it at import time.
4. Verify IEC 61508 / IEC 62061 / ISO 13849 editions before adding any edition claim (none is needed in this phase).
