# 15 — Sources and provenance

## Purpose

The citation inventory for this directory: what was verified and how, the
orphan citation markers in the design, the UTM-stripping rule, the destroyed
diagrams, the heading defects, the §19/§20 mismatch, and the
principal-engineer design-doc patterns the task supplied as structure only.
This file is the audit trail; if a claim in files 01–14 cannot be traced here
or to a foundation section, treat it as unproven.

## Traces to

- system_design §19 (research library), §20 (links list), whole-file citation
  markers, §§6.1/8.2 (diagrams), heading structure.
- main.md whole-file citation markers and heading structure.
- FlexCore template: `~/workspace/energy-flexcore/ledger/README.md`,
  `~/workspace/energy-flexcore/AGENTS.md` §§2–3, 7, 9 (structure/conventions only).

## Verification basis

- **Cut-off:** 28 November 2026. All VERIFIED / PARTIALLY VERIFIED / UNVERIFIED
  verdicts in files 01–14 are the verdicts from the 28 Nov 2026 verification pass
  (primary sources only), as supplied with this task. This directory does not
  re-verify them and does not invent new verdicts.
- **Foundations read in full:** `system_design.md` (2,110 lines, §§1–20) and
  `main.md` (518 lines, cut-off 18 Nov 2026). Nothing was copied from
  `~/workspace/workcell-ci/ledger/` (partial, built without the design — not a source).
- **Foundations not edited.** `docs/foundations/main.md` and
  `docs/foundations/system_design.md` are untouched by this directory.
- **FlexCore template use:** structure and conventions only (traceability, sources
  of truth in order, "foundations win on conflict", no hallucinated facts, no
  safety/certification claims, verify before claiming done). No FlexCore product
  facts were carried over.

## Citation rules applied in this directory

1. **Clean URLs only.** `system_design.md` contains **12 distinct URLs; 11 carry
   `?utm_source=chatgpt.com`. The 12th — the §14.1 image URL
   `https://images.openai.com/static-rsc-4/…?purpose=inline` — carries no UTM**
   (HEAD-checked 200, 28 Nov 2026). UTM parameters are stripped in every citation here;
   use the clean primary URL (e.g. https://arxiv.org/abs/2609.18994,
   https://www.iso.org/standard/73934.html,
   https://www.plcopen.org/standards/logic/iec-61131-10/,
   https://www.nist.gov/publications/guide-operational-technology-ot-security).
   The §14.1 machinery-market article URL is likewise stripped of its UTM parameter.
2. **Version + date checked.** Every versioned external claim gives its version /
   edition and "checked 28 Nov 2026" (or the publication date where that is the
   claim). Re-verify before acting; versions move.
3. **DOIs in full** for the six theory papers, ISSRE 2023, PyLC+, STAutoTester,
   Ovatman et al., and NIST SP 800-82 Rev. 3 (see files 02, 05).
4. **No quote presented as paper text unless verified as such.** In particular,
   "uncontrolled circumstances" (Rothermel & Harrold) is a paraphrase, and the
   §5.5 operators are the design's invention (file 02).

## §20 link list (system_design §20 — clean URLs)

The design's 10 starting links, UTM-stripped. Items 7–10 are the §19/§20
mismatch subjects (below); items 1–6 are used in files 03–05.

1. ISSRE 2023 paper — https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6290/Search-based%20Test%20Case%20Selection%20for%20PLC%20Systems%20using%20Functional%20Block%20Diagram%20Programs.pdf?isAllowed=n&sequence=1
2. Dantas et al. 2026 — https://arxiv.org/abs/2609.18994
3. Rothermel & Harrold 1997 — https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf
4. PLCopen XML / IEC 61131-10 — https://www.plcopen.org/standards/logic/iec-61131-10/
5. Siemens TIA Portal system testing — https://docs.tia.siemens.cloud/r/en-us/v20/tia-portal-test-suite/system-test/introduction-to-system-test
6. CODESYS Test Manager — https://content.helpme-codesys.com/en/CODESYS%20Test%20Manager/_tm_f_test_manager.html
7. PLCverif documentation — https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/
8. iec-checker — https://iec-checker.github.io/docs/intro/
9. NIST OT security — https://www.nist.gov/publications/guide-operational-technology-ot-security
10. ISO 10218-2:2025 — https://www.iso.org/standard/73934.html

## §19 vs §20 mismatch — RECORDED

- **In §3.1 + §20 links but absent from §19 tables:** PLCverif, iec-checker.
- **In §3.1 but absent from both §19 tables and the §20 link list:** ESBMC-PLC
  (system_design line 66 table row; the only occurrence of "ESBMC" in the whole
  design file).
- **In §20 links but absent from the §19 tables:** §20 links 5–6 (Siemens TIA
  Portal system-testing docs, CODESYS Test Manager) — not only PLCverif /
  iec-checker (items 7–8).
- **In §19 tables but with no link in §20:** Weiser (1984), Ramadge & Wonham
  (1987), Murata (1989), Alur & Dill (1994), Lamport (1994), STAutoTester (2021),
  Ovatman et al. (2016), PyLC+ (2025, listed in §19 as "PyLC / PyLC+ (2023/2025)").
- **In the §19 standards table but with no §20 link:** OPC UA Robotics,
  IEC 62443-4-1, NIST SP 800-82 Rev. 4 draft, IEC 61131-3. (§19's IEC 61131-10,
  ISO 10218-2, and NIST SP 800-82 Rev. 3 do have §20 links 4, 10, and 9.)
- Full citations for the §19-only items are given in files 02 and 05 (all VERIFIED
  with DOIs). The mismatch is a completeness defect in the design's bibliography,
  recorded here; it does not affect the citations' validity.

## Orphan citation markers — 17 distinct marker strings (17 rows), no bibliography

The following markers appear in `system_design.md` (9 distinct strings) and
`main.md` (8 distinct strings) — **17 distinct marker strings in 17 rows** —
with no bibliography entry resolving them. They are recorded, not resolved; do
not cite them as sources. (v1 framed all of them as `system_design.md`
markers; v2 corrected the split to "8 + 7 = 15 combined", but that was a **row
count**: two rows each collapsed two distinct strings — `ebiltegia.mondragon.edu+2`
/ `+1` and `TIAPortal+1` / `Beremiz+2`. Iteration-02 stated 16, counting only
the TIAPortal/Beremiz split; a fresh grep in the v3 patch round shows
`ebiltegia` also has two suffix variants, so the correct distinct-string total
is **17**, not 16. The table below now gives each string its own row, so rows
and distinct strings agree.) The `+N` suffixes are the markers' own citation
counts as printed, not occurrence counts in the file. Occurrence counts,
locations, and line numbers in the table below are from grep, 28 Nov 2026.

| Marker (as printed) | Location |
| --- | --- |
| `IEC+2` | system_design §1, §3.3 (lines 17, 150) |
| `Test Suite+1` | system_design §3.1 (line 71) |
| `content.helpme-codesys.com+1` | system_design §3.1, §6.3, §9.4 (3×; lines 75, 560, 1104) |
| `ebiltegia.mondragon.edu+2` | system_design §3.2 (×2; lines 113, 128) |
| `ebiltegia.mondragon.edu+1` | system_design §5.6 (line 456) |
| `cs.purdue.edu+1` | system_design §5.1, §8.5 (2×; lines 276, 856) |
| `developer.siemens.com+3` | system_design §10.2 (line 1189) |
| `CSRC+1` | system_design §12 (line 1350) |
| `IEC+1` | system_design §12, §19 (2×; lines 1354, 1960) |
| `cache.industry.siemens.com+5` | main.md §2 (intro, SIMIT/CODESYS passage; line 29) |
| `blog.siemens.com+5` | main.md §5 (line 225) |
| `ttabvue.uspto.gov+1` | main.md §11 (trademark claim — UNVERIFIED, file 01; line 474) |
| `TIAPortal+1` | main.md §7 (line 330) |
| `Beremiz+2` | main.md §7 (line 334) |
| `OPC Foundation+1` | main.md §4 (line 205) |
| `iso.org+1` | main.md §10 (line 456) |
| `doi.org` (bare, PyLC+ passage) | main.md §2 (line 97) |

**Bare domains (no resolvable citation) — full sweep, v3:** in system_design —
`arxiv.org` (lines 140, 1708, 1753: §3.3, §15.3 ×2), `iso.org` (lines 1415,
1964: §12.3, §19), `IEC` (line 1968, §19), `library.e.abb.com` (line 1007, §9.2,
ABB handshake — the ABB claim itself is VERIFIED from the manual cited in file
08; the bare-domain marker is not a citation), `ebiltegia.mondragon.edu` (line
1655, §15.1 — added in v3; omitted in v2); in main.md — `portal.fis.tum.de`
(line 57, §2, TUM 2014 study passage — added in v3; the study itself remains
UNVERIFIED as cited, file 05), `ebiltegia.mondragon.edu` (line 79, §2),
`arxiv.org` (line 93, §2, LLM study — UNVERIFIED as cited, file 05), `IEC`
(line 193, §4), `plcopen.org` (line 197, §4), `help.plc.abb.com` (line 201, §4).
`doi.org` (main.md line 97, §2, PyLC+ passage) is tabulated in the marker table
above and is not repeated here, to avoid double-counting. `iso.org` (§10) was
wrongly listed here in v2 — main.md line 456 is the suffixed `iso.org+1`,
already in the table above; deleted from this list in v3. Do not treat any
orphan marker or bare domain as a source.

*Sweep method (v3, 28 Nov 2026):* every line in both foundation files that is
exactly a bare domain or bare word with no URL and no `+N` suffix, found by grep
for `^\s*[A-Za-z0-9._-]+\.[a-z]{2,}\s*$` plus bare-word lines (`^IEC$`),
indented lines included (main.md lines 93, 97). File names and code identifiers
(`manifest.json`, `expected-impact.json`, etc.) were excluded. This sweep — not
a patch from the v2 list — is what found `ebiltegia.mondragon.edu` (line 1655)
and `portal.fis.tum.de` (line 57).

## Destroyed diagrams — §6.1 and §8.2

- **§6.1:** single-line ~8,267-char ChatGPT Mermaid CSS blob, node labels only,
  no arrows/edges. Recoverable: 18 node labels + 5 group labels = 23 label strings
  total (file 06). Edges UNRECOVERABLE; group membership unrecoverable. Rebuilt from §6 prose
  only and labelled RECONSTRUCTED FROM PROSE in file 06. **CSS NOT copied into
  this directory.**
- **§8.2:** single-line ~8,153-char ChatGPT Mermaid CSS blob, nodes only, no
  edges. Recoverable: node labels in flow order (file 07). Reconstructed from
  §8.2 steps 1–8 in prose and labelled RECONSTRUCTED FROM PROSE in file 07.
  **CSS NOT copied into this directory.**
- Clean Mermaid only is used throughout this directory (no CSS, no styling blobs).

## Heading defects — RECORDED, structure not copied

- **system_design:** §§1–2 are `##` headings while §§3–20 are `#` headings.
  The numbering is unaffected; the level inconsistency is recorded, not reproduced.
- **main.md:** there is **no §1 heading** (the document opens with the title,
  then "Neryva Industrial Robotics: Final research decision", then §2); and
  `"# 8 hours → 44 minutes"` is a **stray H1** in §2 presenting the rounded ISSRE
  figure as a headline (the precise figure is 8h 07m 44s → 44m 11s — file 05).
  Section references in this directory use the foundations' own § numbers as
  printed, and flag the stray H1 where the figure is cited.

## Principal-engineer design-doc patterns (structure only, cite where used)

Supplied with the task as structural patterns, not as Workcell CI facts. Used
only where the relevant context file says so:

| Pattern | What was borrowed | Verification status |
| --- | --- | --- |
| Google / Ubl design docs | Context as objective facts; goals AND non-goals; design overview + trade-offs; alternatives considered; cross-cutting concerns; no pasted formal definitions | Structure only |
| Microsoft Azure Well-Architected | Design specification + separate append-only ADRs (problem / context / options / decision / trade-offs / confidence / status Proposed / Accepted / Superseded) | Structure only; applied to ADR-001–012 status vocabulary in file 14 |
| Rust RFC | Motivation / detailed design / drawbacks / prior art / unresolved questions; accepted ≠ scheduled/owned | Structure only; applied in file 14 |
| Kubernetes KEP | Status vocabulary provisional / implementable / implemented / deferred / rejected / withdrawn; graduation criteria per stage | Structure only; applied in file 14 |
| Linux | Contrast: no design-doc process; justification travels with the change | Contrast only |
| Amazon six-pager | (Narrative-first decision document) | **PARTIALLY VERIFIED** — widely documented, no amazon.com primary fetched; use cautiously, label as such. Not relied on for any Workcell CI claim. |

## What is illustrative vs frozen — summary index

| Status | Where |
| --- | --- |
| FROZEN as proposed (needs ADR filing) | ADR-001–012 (§18); modular monolith; no-interpreter rule; conservative selection; CLI/local-first |
| ILLUSTRATIVE | §5.2 six-state CNC example; §9.1 contract sketch + 10-cycle deadline; §9.3 test example; §8.5 scope numbers (18/42/24); §14.2 ten-row protocol; §14.1 SYNERGI image (marketing only, UNVERIFIED) |
| RECONSTRUCTED FROM PROSE | §6.1 system-context diagram (file 06); §8.2 pipeline flowchart (file 07) |
| OPEN / UNDECIDED | All OQ-01–OQ-35 (file 14); licence; first vendor/language/backend; canonical state machine; hash algorithm; contract schema |
| UNVERIFIED (do not use as fact) | TUM 2014 + LLM 2024 studies as cited; trademark claim; Siemens/CODESYS task sentences; TcUnit/PLCverif/iec-checker latest versions; 17 distinct orphan marker strings; PLCSIM pairing legs V2.0→V15 … V7.0→V20 |

## Open questions

- **OQ-34 — Bibliography repair.** Resolve the 17 distinct orphan marker strings and the
  §19/§20 mismatch in a future foundations revision (owners only); this directory
  records them and does not repair the foundations.
- **OQ-35 — Diagram recovery.** The §6.1/§8.2 originals are unrecoverable from
  the CSS blobs; any future "original" diagram must be re-derived from prose and
  labelled as such, or redrawn as a new decision.

## What must NOT be claimed

- That any orphan marker or bare domain is a source.
- That the §6.1/§8.2 diagrams in files 06/07 are recovered originals.
- That the Amazon six-pager pattern is verified from an amazon.com primary source.
- That this directory repairs, renumbers, or supersedes the foundations.
