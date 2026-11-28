# Phase 10 — Pilot Verification + Release Hardening: Exit-Gate Checklist

**Exit gate (§16 Gates 4–5 + main.md §12): an honest, reproducible v0.1 release candidate, with its go/no-go verdict and its limits visible — or the gate is NOT MET with the missing evidence named.**

Each item is a checkbox plus the evidence required. Check an item only when the evidence exists at the location named and has been inspected. A checked item without evidence is not checked. All checkboxes are `- [ ]` (unchecked). A partial gate does not close this checklist; record it as NOT MET with the open items named.

## Verification

- [ ] **Gate 4 re-verified** — one controlled change ran end-to-end (import → diff → graph → impact → selection → execution → traces → bundle); every stage output exists and is linked; §8.5 result + scope recorded; verdict VERIFIED or NOT VERIFIED (P10.01). Evidence: Gate 4 re-verification report + independent re-run.
- [ ] **Gate 5 evaluation plan written** — all six §16 elements verbatim, each with owner, inputs, procedure subtask, and evidence artefact; honesty standard stated; sequencing recorded; plan versioned (P10.02). Evidence: `gate-5-evaluation-plan.md`.
- [ ] **§15.4 success criteria assessed** — all five aims met / partially met / not met / not assessable with cited evidence; three questions answered or marked unanswered; benchmark-target caveat stated; no arbitrary speedup claim (P10.03). Evidence: `success-criteria-assessment.md`.
- [ ] **§20 prototype milestone re-verified** — all four inputs and six outputs checked; all five acceptance items with verdict + evidence; milestone verdict MET or NOT MET; §20 demonstration standard stated (P10.04). Evidence: `prototype-milestone-verification.md`.

## Go / no-go gate (main.md §12)

- [ ] **Item 1 — five interviews** — five slots listed with status; completed interviews record workflow, existing change-aware selection, evaluation willingness; "qualified" working definition recorded (P10.05). Evidence: `go-nogo-item-1-interviews.md`.
- [ ] **Item 2 — representative project + authorisation** — project named or none identified; authorisation (who, scope, storage) recorded; scenarios listed with §14.3 coverage (P10.06). Evidence: `go-nogo-item-2-project.md`.
- [ ] **Item 3 — workflow + baseline** — workflow documented from evidence; T_full measured on the pinned backend with scope recorded (P10.07). Evidence: `go-nogo-item-3-baseline.md`.
- [ ] **Item 4 — selection benefit demonstrated** — agreed benchmark named (or never agreed); R_T/D_M with counts, conditions, overhead accounting; zero-denominator rule applied; benchmark-only limit stated (P10.08). Evidence: `go-nogo-item-4-selection-benefit.md`.
- [ ] **Item 5 — external evaluator secured** — team named or none secured; commitment recorded (interest ≠ commitment); evaluation scope recorded (P10.09). Evidence: `go-nogo-item-5-evaluator.md`.
- [ ] **Go/no-go verdict rendered + stop condition applied first** — five-item table; stop-condition assessment with interview evidence; verdict GO / CONDITIONAL GO / NO-GO / STOP; decision-maker + date; consequence for the RC handover stated (P10.10). Evidence: `go-nogo-verdict.md`.

## Scope, versioning, reproducibility

- [ ] **v0.1 scope freeze-check complete** — all §6 A–E sub-items checked with evidence; all eight exclusions checked as absent; verdict COMPLETE / PARTIAL / SCOPE BREACH; partials/breaches handed to P10.29 (P10.11). Evidence: `v01-scope-freeze-check.md`.
- [ ] **Versioning + changelog frozen** — RC version `0.1.0-rc.N` (SemVer pre-release); release-process reference recorded with adaptations; changelog with evidence per entry; naming rule (never "v1.0"; 0.2–1.0 not designed, no dates); rebuild rule (P10.12). Evidence: `release-versioning-changelog.md`.
- [ ] **Reproducibility closed** — environment pinned with version strings; hash algorithm decided (or open with per-artefact labelling); manifest schema frozen (JSON, §11.1 minimum, versioned); two runs produce matching manifests (P10.13). Evidence: pinned-environment record + decision + `evidence-manifest-schema.json` + reproducibility check.
- [ ] **Evidence bundle audited** — all nine §11.2 elements present or listed missing; hashes verify; manifest immutable; hashing limit recorded; JUnit XML imports; HTML renders (P10.14). Evidence: evidence-bundle audit report.
- [ ] **Full reference run complete** — ten §14.3 scenarios + seven §14.4 mutations executed on the RC; §8.5 result + scope each; state-model (OQ-21) and door-signal (OQ-29) caveats stated; bundle referenced (P10.15). Evidence: `reference-run-rc.md`.

## Audits + standards

- [ ] **Static analysis + dependency audit complete** — tools + versions recorded; findings by severity with file + line; every dependency inventoried (pinned version + license); vulnerability check against a named database as of a recorded date; Critical/High findings are blockers or deferred (P10.16). Evidence: static-analysis report + dependency inventory.
- [ ] **Licence audit + gate enforced** — licence status UNDECIDED or decided with decision-maker + date; per-dependency compatibility checked; if undecided, no licence/open-source claim in any RC document or metadata; circularity recorded; decision owner/venue/date named (P10.17). Evidence: `licence-audit.md`.
- [ ] **Security-controls audit complete** — all eleven §12.2 controls with verdict + evidence; no-default-production-path verified; secret scans ran with tools + results; no unjustified NOT APPLICABLE; NOT MET controls handed to P10.29 (P10.18). Evidence: `security-controls-audit.md`.
- [ ] **IEC 62443-4-1:2018 alignment check complete** — status from the IEC catalogue (2018, Ed. 1.0, 2018-01-15, stability 2027); per-practice mapping; developer/maintainer-only scope; non-certification statement; "2026 edition" conflict recorded with the catalogue governing (P10.19). Evidence: `iec-62443-4-1-alignment-check.md`.
- [ ] **NIST SP 800-82 re-check complete** — Rev. 3 recorded as the final baseline (DOI); Rev. 4 status re-checked at CSRC on the run date; tracked changes listed (draft) or final-date + changes recorded (final); next re-check date set if draft (P10.20). Evidence: `nist-800-82-recheck.md`.

## Boundary, limits, review, gap

- [ ] **Safety-boundary statement attached** — six §12.3 items verbatim; §1 no-compliance rule (four standards, no added editions); ISO 10218-2:2025 boundary (2nd ed., 5 Feb 2025, incl. disposal); HIL exclusion with OQ-27 note; attached to release notes, README, evidence-package README (P10.21). Evidence: `safety-boundary-statement.md` + attachment record.
- [ ] **Known-limitations document attached** — five §20 unestablished items; high/moderate confidence distinction; differentiation-as-hypothesis; RC-specific limits + open questions; attached to release notes + evidence package (P10.22). Evidence: `known-limitations.md` + attachment record.
- [ ] **External engineering review executed** — team + scope match P10.09 (or NOT HELD with consequence); full evidence list given; findings by severity with patch targets; Critical/High fixed or deferred with reason + owner + target (P10.23). Evidence: external-review record.
- [ ] **Threat-model gap recorded (not invented)** — gap verified; OQ-28 open with owner to be named; future checklist from §12/audits only; record states it is not a threat model; gap filed as an RC condition unless separately closed (P10.24). Evidence: `threat-model-gap-record.md`.

## Build, package, decision, handover

- [ ] **RC build procedure + checklist written** — frozen commit, pinned environment, build commands, expected outputs; verification checklist with evidence artefact + sign-off role per step; UNRUN/PASS/FAIL/INCONCLUSIVE vocabulary; failure rule; ledger-only status recorded (P10.25). Evidence: `rc-build-procedure.md` + `rc-build-checklist.md` (+ completed checklist once the build runs).
- [ ] **Rollback/withdrawal procedure defined** — five defect classes with declarer, fix list, rebuild version, re-verification scope; withdrawal notice format + recipients; immutability rule; no silent patching (P10.26). Evidence: `rc-rollback-withdrawal-procedure.md`.
- [ ] **Documentation completeness checked** — nine documentation items inventoried + version-matched; two procedures spot-checked; OQ-06 support-matrix gap recorded with consequence + interim source; other gaps owned + targeted; verdict COMPLETE or PARTIAL (P10.27). Evidence: `documentation-completeness-check.md`.
- [ ] **RC evidence package (draft) assembled** — all eleven pre-review input groups present or listed missing with reason; inventory (item, location, version, status); contents hashed in the manifest; second-engineer verification; handed to the P10.23 reviewers as DRAFT (P10.28). Evidence: draft RC evidence package + `package-inventory.md`.
- [ ] **RC evidence package (final) assembled** — all sixteen input groups present or listed missing with reason; every P10.23 finding closed with its fix or recorded open with an owner; inventory finalised; contents re-hashed in the manifest; second-engineer verification (P10.33). Evidence: RC evidence package + `package-inventory.md`.
- [ ] **Release decision recorded** — all eight condition sources collected; decision ACCEPTED / ACCEPTED WITH CONDITIONS / NOT ACCEPTED; every condition owned + dated (or blocking); blocking rules applied; decision-maker + date + venue; distribution consequence stated (P10.29). Evidence: `release-decision-record.md`.
- [ ] **Post-RC open-items register complete** — 0.2–1.0 each NOT DESIGNED, no dates; OQ-01–OQ-35 each with post-Phase-10 status (closures cite evidence); deferred items owned; non-promise rule stated (P10.30). Evidence: `post-rc-open-items.md`.
- [ ] **Exit-gate checklist complete** — every item in this checklist except the handover box evidenced; Gate 4/5, §15.4, prototype, go/no-go, scope, release-decision verdicts verified; Critical/High findings closed or deferred; open items listed by subtask ID; verdict PASS or NOT MET (P10.31). Evidence: exit-gate record.
- [ ] **v0.1 release-candidate handover complete** — pack inventory complete; blocked/missing items listed with reason + owner; conditions + open items carried verbatim (NOT MET / NO-GO / STOP not softened); coordinator ownership of MASTER_LEDGER.md / README.md / FINALIZATION.md stated; no final/certified/v1.0 claim (P10.32). Evidence: `handover-release-candidate.md`.
