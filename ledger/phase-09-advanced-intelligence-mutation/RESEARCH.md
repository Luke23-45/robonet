# Phase 9 — Advanced Intelligence + Mutation: Research

**Checked:** 28 November 2026
**Rule:** Primary sources only (official docs, repos, standards bodies, publishers, arXiv). Where a primary source could not be verified, the item is recorded as an open verification task, not as a fact. Versions and statuses below are as found on the check date; re-verify at the time of use — papers, drafts, and corpus versions move.

## R-P9-01 — ISSRE 2023: search-based PLC test selection — VERIFIED

**What it is:** Ugarte Querejeta, M., Jee, E., Liu, L., Valle, P., Arrieta, A., Illarramendi Rezabal, M., "Search-based Test Case Selection for PLC Systems using Functional Block Diagram Programs", 2023 IEEE 34th International Symposium on Software Reliability Engineering (ISSRE), Florence, Italy, 9–12 October 2023, pp. 228–239. DOI: 10.1109/ISSRE59848.2023.00040.

**Method (verified from the paper record):** uses existing PLC test cases; evaluates test quality with functional coverage and fault-detection criteria; uses multi-objective search (NSGA-II, benchmarked against Random Search) to select smaller suites; executes selected tests against Siemens TIA Portal simulation (TIA Portal + PLCSIM Advanced). Seven fitness-function combinations derived from cost- and quality-based fitness functions.

**Precise result (verified; corrected against main.md):** FRTD first-order mutants, **8h 07m 44s → 44m 11s** with fitness **f7 (FDC + CCC + TET)**, same fault detection **for FDC-based combinations only** (f4, CCC+TET alone, detected fewer). Three reactor-protection case studies (two 29-block cases, FFTD and FRTD); two mutant sets.

**Scope limits (§3.2):** three case studies, not a representative sample of all PLC installations; a small set of programs and I/O variables; specific coverage criteria and mutation operators; a particular simulation and execution setup. "The paper does not demonstrate a universal safe reduction technique for arbitrary PLC software."

**Sources:**
- https://doi.org/10.1109/ISSRE59848.2023.00040
- https://ebiltegia.mondragon.edu/handle/20.500.11984/6290 (accepted manuscript; PDF at the handle's bitstream link)
- https://dblp.org/rec/conf/issre/QuerejetaJLVAR23 (bibliographic confirmation)

**Use in this phase:** P9.10 (search-based reference selector, comparison-only); P9.11 (group E). The rounded "8 hours → 44 minutes" headline in main.md §2 must NOT be cited as the result.

## R-P9-02 — Dantas, Cordeiro & Junior (2026): PLC verification benchmark — VERIFIED (arXiv + Zenodo v1.5.0 and v1.5.2)

**What it is:** Dantas, P., Cordeiro, L., Junior, W., "A Benchmark Suite and Ground-Truth Methodology for Formal Verification of IEC 61131-3 Ladder Diagram Programs", arXiv:2609.18994, submitted 17 Jul 2026.

**Manuscript (verified from arXiv, opened 28 Nov 2026):** "Our suite comprises 50 programs in 83 variants across ten industrial domains, provided in PLCopen Extensible Markup Language (XML) and ST, each paired with a formal property, machine-checkable expected verdict, and violation witness in the Software Verification Competition (SV-COMP) format." Ground truth by construction, fault injection, or audited cross-tool consensus. Reference verdicts with ESBMC v8.4 from source; nuXmv agrees on the finite-state fragment. Front-ends accept different serialisations; timer semantics vary across tools.

**Zenodo corpus (verified from Zenodo search results, 28 Nov 2026):** the corpus has grown past the manuscript. v1.2.0 (18 Oct 2026) contains 175 benchmarks / 302 variants, including 58 LLM-generated benchmarks (DeepSeek/Gemini, syntactic repair only) that the manuscript excludes — the 29 Oct 2026 notice on the v1.2.0 record says "Please cite v1.3.0 … and not this release" (or the version-independent DOI 10.5281/zenodo.21642385). v1.3.0, DOI 10.5281/zenodo.23762691, archives the 117 analysed benchmarks. **v1.5.0, published 24 Nov 2026: 117 benchmarks / 186 variants** (25 textual LD, 88 graphical LD, 58 ST, 7 FBD, 5 SFC, 3 IL); each variant carries a `semantics` block (scan_order, verdict_scope, retained_state, timer_counter_model, arithmetic where applicable); 48 benchmarks validated, 69 candidates. Data CC BY 4.0; schema/validator/runner/adapters MIT.

**VERIFIED (iteration-01 review, Zenodo API):** v1.5.2, record 24573176, DOI 10.5281/zenodo.24573176, published 27 Nov 2026, `is_last: true`, 117 benchmarks / 186 variants (25 textual LD, 88 graphical LD, 58 ST, 7 FBD, 5 SFC, 3 IL). The duplicate v1.5.0 record 24573144 (27 Nov 2026) is also real — which is why the pin is by record/DOI, not by version string alone. Pin by record/DOI at the time of use.

**Sources:**
- https://arxiv.org/abs/2609.18994
- https://zenodo.org/doi/10.5281/zenodo.23447432 (v1.2.0 record — do NOT use as the pin)
- https://zenodo.org/records/24496492 (v1.5.0 record, 24 Nov 2026 — confirmed in this pass)
- https://zenodo.org/api/records/24573176 (v1.5.2 record — checked by the iteration-01 reviewer)

**Use in this phase:** P9.16–P9.17 (parser/import conformance input only; NOT a regression-selection benchmark). Pin: arXiv 2609.18994 + a Zenodo release v1.3.0 or later, never v1.2.0.

## R-P9-03 — STMutants: mutation-testing dataset for Structured Text — VERIFIED

**What it is:** Kabir, M. H., Islam, M. R., Lou, H. H., "STMutants: A Mutation Testing Dataset for Structured Text Programs in Industrial Automation", arXiv:2606.05499 (arXiv HTML read 28 Nov 2026).

**Content (verified from the arXiv HTML):** 110 generated first-order mutants derived from 11 ST programs (9 from the OSCAT basic library; 2 — Traffic_Ctrl, Dec_To_Hex — from Koziolek et al.), of which 108 retained after observability and equivalence screening. Programs span 38–211 LOC across five functional categories (logic, measure, control, pulse, signal, math, discrete). Seven mutation operator categories adapted from classical taxonomies: value replacement (VRO), comparison/relational (CRO), arithmetic replacement (ARO), negation insertion/omission (NIO), logical/Boolean (LRO), arithmetic operation insertion/omission (AOIO), initialization (IO). Four-phase methodology: fault-type profiling and operator selection; syntactic transformation (one atomic token substitution, surrounding code byte-for-byte unchanged); compilability verification with MATIEC; manual equivalence screening with inter-rater agreement κ=0.87. Dataset: https://doi.org/10.6084/m9.figshare.31724761.

**LLM baseline (that study's result, not Workcell CI's):** three LLMs evaluated in a two-phase setting (test-suite generation, then mutation kill/survive prediction) achieved mutation detection accuracies of 86.1%, 94.4%, and 86.1% across the 108 retained mutants.

**Source:** https://arxiv.org/html/2606.05499 (arXiv:2606.05499)

**Use in this phase:** P9.01 (operator taxonomy cross-check, reference only), P9.03 (four-phase screening template), P9.04 (single-change + compilability rules), P9.27 (LLM figures cited as that study's, not ours). STMutants is a reference, not a requirement: its operators cover ST; the Workcell CI catalogue is defined by §5.6/§14.4 and the frozen supported subset.

## R-P9-04 — NIST SP 800-82 Rev. 4 (OT security) — VERIFIED: still an initial public draft

**Status as checked 28 Nov 2026:** SP 800-82 Rev. 4, "Guide to Operational Technology (OT) Security", Initial Public Draft, published 21 Sep 2026; status **Draft** on CSRC; comment period 21 Sep–30 Nov 2026. Rev. 3 (final, Sep 2023, DOI 10.6028/NIST.SP.800-82r3) remains the current final reference.

**Source:** https://csrc.nist.gov/pubs/sp/800/82/r4/ipd (CSRC publication page; search results confirm Draft status, 9/21/2026)

**Use in this phase:** Phase 9 does not set OT-security requirements; this item is recorded here because P9.17/P9.25-adjacent work must not cite Rev. 4 as settled. Full re-check procedure is in Phase 10 (P10.20, OQ-10): the comment period closed 30 Nov 2026, two days after this check, so the status must be re-checked before any later use.

## R-P9-05 — IEC 62443-4-1 — VERIFIED: 2018 Ed. 1.0 is current; "2026 edition" claim contradicted

**Status as checked 28 Nov 2026 (IEC webstore catalogue, opened 28 Nov 2026):** IEC 62443-4-1:2018, Edition 1.0, publication date 2018-01-15, stability date 2027. Secure product development lifecycle requirements for industrial automation and control systems; requirements apply only to the developer and maintainer, not the integrator or user.

**Conflicting secondary claim — NOT acted on:** a vendor blog (lytiscometal.com) claims IEC 62443-4-1:2026 was published 5 May 2026 with 2018 certifications expiring 1 Jan 2027. The IEC catalogue still lists 2018 Ed. 1.0 as the current edition, so the catalogue governs and the 2026 claim is treated as an UNVERIFIED secondary claim. A separate secondary source (softwaresecurity.com, checked against the IEC webstore) states Edition 2.0 is in preparation with a forecast publication of 21 Apr 2028 — also secondary-only, UNVERIFIED by this pass.

**Source:** https://webstore.iec.ch/en/publication/33615

**Use in this phase:** background only; the alignment check is Phase 10 (P10.19).

## R-P9-06 — TUM 2014 and LLM 2024 studies (main.md §2) — UNVERIFIED as cited

Per context 05 §5: both studies cited in main.md §2 lack author/title/venue and are **UNVERIFIED as cited**. Do not use either as evidence.

- **TUM 2014 (candidate identification only, context 05 v4):** Ulewicz, Schütz & Vogel-Heuser, "Software changes in factory automation: Towards automatic change based regression testing", IECON 2014, pp. 2617–2623, DOI 10.1109/IECON.2014.7048875 — authors at the TUM Institute of Automation and Information Systems. Title, venue, year, pages, DOI, authorship and affiliation verified against the OpenAlex record (28 Nov 2026); the paper text itself has NOT been read, so this is a candidate identification for OQ-14, not a verified citation. The claims attributed to the study must still be checked against the paper text before any use as evidence.
- **LLM 2024:** no candidate identification exists. Locate the paper before any use.

**Use in this phase:** none. Neither study appears in any Phase 9 subtask's evidence.

## R-P9-07 — STAutoTester program count — UNVERIFIED

Per context 05 §3: STAutoTester (2021, *Science of Computer Programming* 206:102608, DOI 10.1016/j.scico.2021.102608) — the DOI resolves and the journal/volume/article number are consistent with 2021, but the program count could not be confirmed (DOI content fetch failed 28 Nov 2026, twice; targeted searches return only the different PLCAutoTester paper, Shi et al. 2024, 20 programs). Do not cite a program count for STAutoTester until confirmed from the paper text or the publisher's abstract.

**Use in this phase:** none.

## R-P9-08 — Ugarte et al. 2025 follow-up (mutation operator for test selection) — PARTIALLY VERIFIED

Ugarte, M., Valle, P., Illarramendi, M., Arrieta, A., "Enhancing multi-objective test case selection through the mutation operator", *Automated Software Engineering* 32(1), 18 (2025) — listed in dblp and on the first author's publication page (checked via search, 28 Nov 2026). The paper text was NOT read in this pass; the venue/article details are as listed, not independently verified from the publisher.

**Use in this phase:** background only (P9.10 method note may cite it as follow-up work; no result from it is used as evidence).

## R-P9-09 — Classical foundations (Rothermel & Harrold 1997; Weiser 1984; others) — as recorded in context 05

Per context 05 §4, all six classical citations are VERIFIED (Weiser 1984, DOI 10.1109/TSE.1984.5010248; Rothermel & Harrold 1997, DOI 10.1145/248233.248262; Ramadge & Wonham 1987; Murata 1989; Alur & Dill 1994; Lamport 1994). This pass did NOT re-check them; they are carried from context 05 v5, which itself had no fresh independent review. Re-verify before citing any of them as evidence in a benchmark report.

**Use in this phase:** P9.26 (Rothermel & Harrold safe-selection caveat: the formal result depends on controlled regression testing and its assumptions).

## Open verification tasks from this file

1. CLOSED in iteration-01: the Dantas Zenodo v1.5.2 release (record 24573176, DOI 10.5281/zenodo.24573176) and the duplicate v1.5.0 record (24573144) were both confirmed via the Zenodo API. P9.16 still re-verifies the pin at import time.
2. Read the ISSRE 2023 paper text before implementing P9.10; if it cannot be obtained, P9.10 is blocked.
3. Read the Ulewicz et al. IECON 2014 paper text before any use as evidence (OQ-14); locate the LLM 2024 paper or drop it.
4. Confirm the STAutoTester program count from the paper text or publisher's abstract before citing it.
5. Re-check NIST SP 800-82 Rev. 4 status after 30 Nov 2026 (OQ-10; Phase 10 P10.20 owns the re-check).
6. Re-verify the six classical citations before citing them as evidence.
