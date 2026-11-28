# 05 — Research library

## Purpose

Record the research the design builds on, with full verified citations, exact
experimental scope, and what each study does and does not establish. This file
is the evidence base for the product thesis (file 01) and the benchmark design
(file 13). It also records the two main.md studies that cannot be verified as cited.

## Traces to

- system_design §3.2 (ISSRE 2023), §3.3 (Dantas et al. 2026), §5.6 (mutation),
  §15.1/§15.3 (benchmarks), §19 (research library tables).
- main.md §2 (TUM 2014, ISSRE 2023, LLM 2024, PyLC+ 2025), §8 (research contribution).

## 1. The direct precedent — search-based PLC test selection (ISSRE 2023)

**Ugarte Querejeta, M., et al. (2023), "Search-based Test Case Selection for PLC
Systems using Functional Block Diagram Programs", *IEEE International Symposium
on Software Reliability Engineering (ISSRE 2023)*, pp. 228–239.
DOI: 10.1109/ISSRE59848.2023.00040.** — VERIFIED.

- Method: uses existing PLC test cases; evaluates test quality with functional
  coverage and fault-detection criteria; uses multi-objective search to select
  smaller suites; executes selected tests against Siemens TIA Portal simulation
  (system_design §3.2).
- Case studies: **3 reactor-protection case studies; TWO 29-block cases (FFTD, FRTD)**.
- **Precise figure (VERIFIED, corrected against main.md):** FRTD first-order
  mutants, **8h 07m 44s → 44m 11s** with fitness **f7 (FDC + CCC + TET)**,
  same fault detection **for FDC-based combinations only** (f4, CCC+TET alone,
  detected fewer). Executed in **TIA Portal + PLCSIM Advanced**; two mutant sets.
- **main.md error recorded:** main.md §2 gives the figure as "8 hours → 44 minutes",
  dropping the 7 minutes, and its stray H1 "# 8 hours → 44 minutes" (see file 15)
  presents the rounded figure as a headline. Use 8h 07m 44s → 44m 11s, with the
  f7 / FDC-based-combination qualification, whenever the figure is cited.
- **Scope limits (system_design §3.2):** three case studies, not a representative
  sample of all PLC installations; a small set of programs and I/O variables;
  specific coverage criteria and mutation operators; a particular simulation and
  execution setup. "The paper does not demonstrate a universal safe reduction
  technique for arbitrary PLC software."
- **Consequence (system_design §3.2): "Our product cannot claim that PLC
  regression-test selection is a novel research contribution."** The contribution
  must be the relationship between source changes, runtime semantics, robot-cell
  interfaces, existing vendor test suites, and reproducible evidence — not the
  selection idea itself.
- Clean primary URL (UTM stripped):
  https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6290/Search-based%20Test%20Case%20Selection%20for%20PLC%20Systems%20using%20Functional%20Block%20Diagram%20Programs.pdf?isAllowed=n&sequence=1

## 2. The interoperability warning — Dantas, Cordeiro & Junior (2026)

**Dantas, Cordeiro & Junior (2026), "A Benchmark Suite and Ground-Truth
Methodology for Formal Verification of IEC 61131-3 Ladder Diagram Programs",
arXiv:2609.18994, submitted 17 Jul 2026.** — VERIFIED (arXiv version).
Clean URL: https://arxiv.org/abs/2609.18994

- Content: **50 programs, 83 variants**, PLCopen XML + ST, ground truth by
  construction / fault injection / audited cross-tool consensus; front-ends accept
  different serialisations; timer semantics vary (system_design §§3.3, 15.3).
- Design consequence (system_design §3.3): this rules out translating every PLC
  program into a universal intermediate language, assuming translation preserves
  execution semantics, and claiming the tests validate the original controller.
  Architectural principle: **analyse portable structure where possible; execute
  on the actual target runtime or an explicitly qualified virtual runtime. Never
  silently substitute an approximate runtime.**
- **Version warning — pin before using as a benchmark:** the Zenodo corpus has
  since grown — **v1.2.0, 18 Oct 2026: 175 benchmarks / 302 variants;
  v1.3.0, DOI: 10.5281/zenodo.23762691** (117 benchmarks / 186 variants).
  **Notice on the v1.2.0 record, 29 Oct 2026:** v1.2.0 contains **58
  LLM-generated benchmarks** (DeepSeek/Gemini, syntactic repair only) that the
  manuscript excludes, and the authors say **"Please cite v1.3.0 … and not this
  release"** (or the version-independent DOI 10.5281/zenodo.21642385). By the
  28 Nov 2026 cut-off the suite had moved on: **v1.3.2 published 1 Nov 2026;
  v1.4.2 and v1.5.0 published 24 Nov 2026; v1.5.2 published 27 Nov 2026
  (record 24573176, DOI: 10.5281/zenodo.24573176)**, all 117 benchmarks /
  186 variants. A second record also labelled v1.5.0 was published 27 Nov
  2026 (record 24573144, DOI: 10.5281/zenodo.24573144) — pin by record/DOI,
  not by version string alone.
  Pin the arXiv version *and* a Zenodo release **v1.3.0 or later (never v1.2.0)**
  before using it as a benchmark; do not cite "50 programs, 83 variants"
  as the current corpus size.
- **Design's caveat is sound (verified):** the benchmark is useful as parser/
  import/verification conformance input, but it is **not a ready-made
  regression-selection benchmark** (system_design §15.3). A dedicated controlled
  revision-pair corpus must still be created — see file 13.

## 3. PLC tooling literature

| Work | Verified citation | What it establishes | Design use / limit |
| --- | --- | --- | --- |
| PyLC (2023) | Salari et al., *SAC 2023* — FBD+ST to Python | PLC-to-Python translation for automated testing | Useful workflow; not a replacement for native runtime execution (§19) |
| PyLC+ (2025) | *COMPSAC*, July 2025. DOI: 10.1109/compsac65507.2025.00085 — stateful FBs, train-control evaluation | Stateful function blocks; combinations of LLM-driven and search-based test generation; evaluated on industrial train-control software (main.md §2) | Same limit as PyLC; LLM-generated assertions can be incorrect and still require manual adaptation (main.md §2) |
| STAutoTester (2021) | *Science of Computer Programming* 206:102608. DOI: 10.1016/j.scico.2021.102608 — **program count UNVERIFIED** (see below) | Test generation for ST using symbolic execution | In §19 but no link in §20 — see file 15 |
| Ovatman et al. (2016) | *Software and Systems Modeling* 15(4):937–960. DOI: 10.1007/s10270-014-0448-7 (online-first 2014) | Overview of model-checking practices on verification of PLC software | In §19 but no link in §20 — see file 15 |

**STAutoTester program count — UNVERIFIED (v2 correction).** v1 stated "21
programs" as fact. The DOI resolves and the journal/volume/article number are
consistent with 2021, but the count could not be confirmed: the DOI content fetch
failed (28 Nov 2026, twice) and targeted searches return only the different
PLCAutoTester paper (Shi et al., *IEEE Transactions on Computers* 2024, **20**
programs). Do not cite a program count for STAutoTester until it is confirmed
from the paper text or the publisher's abstract.

**LLM position (main.md §2; system_design §18 ADR-010):** do not make an LLM the
central testing mechanism. The core must be deterministic, with independently
defined expected behaviour. AI can eventually assist with test drafting, but must
not invent the assertions that determine whether an industrial controller is correct.

## 4. Classical foundations

Full citations and design use are in file 02. For the library record:

- Weiser 1984, DOI: 10.1109/TSE.1984.5010248.
- Rothermel & Harrold 1997, DOI: 10.1145/248233.248262.
- Ramadge & Wonham 1987, DOI: 10.1137/0325013.
- Murata 1989, DOI: 10.1109/5.24143.
- Alur & Dill 1994, DOI: 10.1016/0304-3975(94)90010-8.
- Lamport 1994, DOI: 10.1145/177492.177726.

All six VERIFIED. Note the attribution flags in file 02 (§5.5 operators are the
design's invention; "uncontrolled circumstances" is a paraphrase, not a quote).

## 5. Studies cited in main.md that are UNVERIFIED as cited

Record both; do not use either as evidence until verified. system_design never
mentions either study; it adds STAutoTester/Ovatman instead (see "Research-base
difference" below).

| Study as cited in main.md | Citation as given | Verdict |
| --- | --- | --- |
| "2014 study from the Technical University of Munich" — change-based regression testing in industrial PLC software; automatically identifying/classifying changes can help select relevant tests | No author, title, or venue; bare marker `portal.fis.tum.de` | **UNVERIFIED as cited.** Do not cite as evidence; locate the paper (author/title/venue/DOI) before any use. **Candidate identification (v4, 28 Nov 2026):** Ulewicz, Schütz & Vogel-Heuser, "Software changes in factory automation: Towards automatic change based regression testing", IECON 2014 (40th Annual Conference of the IEEE Industrial Electronics Society), pp. 2617–2623, DOI 10.1109/IECON.2014.7048875 — authors at the TUM Institute of Automation and Information Systems. Title, venue, year, pages, DOI, authorship and affiliation verified against the OpenAlex record (api.openalex.org/works/doi:10.1109/IECON.2014.7048875, checked 28 Nov 2026); the paper text itself has NOT been read, so this is a candidate identification for OQ-14, not a verified citation — the claims attributed to the study must still be checked against the paper text before any use as evidence. The earlier v3 side observation that a TUM portal record (Oliveira et al., ICIT 2010) dated the study to 2010 was WRONG and is retracted (see iteration-02 patch-log erratum, 28 Nov 2026): that 2010 paper is about standard-based formal validation via timed-automata extraction, a different topic, and says nothing about change-based regression testing. |
| "2024: Researchers investigated LLM-generated test cases for PLC and DCS control logic. They found generated test assertions could be incorrect and still required manual adaptation." | No author, title, or venue; bare marker `arxiv.org` | **UNVERIFIED as cited.** Do not cite as evidence; locate the paper before any use. The *position* (LLM assertions need manual adaptation) is consistent with the design's ADR-010, but the study itself is not verified. |

## Research-base difference (main.md vs system_design)

- main.md §2 cites the TUM 2014 study and the 2024 LLM study (both UNVERIFIED
  as cited above) plus ISSRE 2023 and PyLC+ 2025.
- system_design §19 cites ISSRE 2023, STAutoTester, Ovatman et al., PyLC/PyLC+,
  and Dantas et al. 2026 — and never mentions the TUM or LLM studies.
- Record both lists; do not merge silently, and do not carry the two UNVERIFIED
  studies into any evidence claim.

## Open questions

- **OQ-14 — Locate or drop the TUM 2014 and LLM 2024 studies.** Either supply
  full citations (and re-verify the claims attributed to them) or remove them
  from the research base. Candidate identification for the TUM study recorded
  in the table above (Ulewicz et al., IECON 2014, DOI 10.1109/IECON.2014.7048875);
  verify against the paper text before any use as evidence.
- **OQ-15 — Dantas pinning.** Pin arXiv 2609.18994 + a specific Zenodo release
  (v1.3.0 or later — never v1.2.0; see the 29 Oct 2026 notice) before any benchmark use.

## What must NOT be claimed

- That ISSRE 2023 demonstrates a universal safe reduction, or that "8 hours →
  44 minutes" (rounded, unqualified) is the result. Use the precise figure with
  its f7 / FDC-based-combination / FRTD-first-order qualifications.
- That PLC regression-test selection is a novel Workcell CI contribution.
- That the Dantas benchmark is a ready-made regression-selection benchmark, or
  that its corpus is still 50 programs / 83 variants.
- That the TUM 2014 or LLM 2024 studies (as cited in main.md) establish anything —
  they are UNVERIFIED as cited.
- That an LLM can be the central testing mechanism or can invent expected results.
