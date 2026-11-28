# Live findings register

Initialized 2026-09-08. No review findings are asserted by this empty initial register. The source-gap record remains required context.

Use IDs such as `E7.02-F-20260908-001` with a collision-free session suffix when needed. Keep each finding through resolution; never recycle IDs. Summarize here and attach a detailed record below or in your evidence repository.

| ID | Scope | Severity / confidence | Expected vs actual / impact | Source and code/screen location | Reproduction / evidence / revision | Owner | Status / fix / retest |
| --- | --- | --- | --- | --- | --- | --- | --- |
| None recorded | Review not started | NOT_ASSESSED | — | — | — | UNASSIGNED | — |

## Required detail for every finding

- ID, title, scope/substage, session/reviewer and timestamp.
- Classification: confirmed defect, confirmed missing behavior, unverified concern, documentation inconsistency or evidence gap. Optional improvements go in the suggestions register.
- Severity and rationale; confidence and unknowns; affected actors/tenants and practical impact.
- Exact source owner/section/version and expected outcome; exact file/line, contract or screen/state and observed outcome.
- Reproducible inputs, preconditions, steps, actual revision and sanitized evidence. An unexecuted reproduction is labeled proposed.
- Root-cause evidence, smallest compatible correction, dependencies and affected consumers.
- Assigned owner; patch/commit; actual checks and results; residual limitations and independent retest.
- Status with reason/history: OPEN, INVESTIGATING, CONFIRMED, FIXED_PENDING_VERIFICATION, VERIFIED_FIXED, DEFERRED, REJECTED_WITH_EVIDENCE or DUPLICATE_LINKED.

Closure requires an actual correction and relevant verification, or an evidence-backed rejection/duplicate disposition. A proposed patch, model agreement or deleted test does not close a defect. Retain unresolved severe defects in the stage acceptance record.

## DOCS-1.0.1-20260908 — supplied Claude findings

The initial empty register above is retained as history. Review input is [Claude's report](reviews/claude/LalaPay-Playbook-and-StageKit-1.0.0-Review-Findings.md). Codex validated findings against the frozen baseline and actual generator behavior; this is not a new Claude approval. Source release 2.1.0 is unchanged.

| ID | Classification | Correction and evidence | Current disposition |
| --- | --- | --- | --- |
| F-001 | Confirmed derived traceability defect | section-work-packages.json, section_mapping.py, per-section/unit maps and destination reading queues; 8 correction tests and 15 Playbook checks; source subagent reviewed 420 spec sections and 3174 units | VERIFIED_FIXED for mechanism and explicit coverage; 1752 normative/spec fallback sections remain visibly unreviewed, not accepted |
| F-002 | Confirmed prompt scope ambiguity | Four parent-stage headings now explicitly limited to intersection with selected substage; its own boundary controls work | APPLIED_PENDING_FINAL_KIT_VALIDATION |
| F-003 | Documentation clarity | 1244 instances/1042 texts, two UI templates/204 instances; 265 shared scope templates with two role variants. Separate evidence for each scope/screen retained | CLARIFIED_AND_VERIFIED by measured catalogs |
| F-004 | Confirmed source-visibility defect | All 265 Playbook descriptions and 265 prompts cite the index, specification and errata separately from mapped ownership | VERIFIED_FIXED; 15-check validation |

Review corrections: the old unit CSV had no mapping_basis column; it now has one. Claude's suggested §24 float mapping was rejected: actual §24 is Commission. Neither source authority nor owner approval was changed. Logs, initial failures and retests are in [correction evidence](execution-evidence/documentation-1.0.1/correction-review.json). No application or stage acceptance is inferred.

## DOCS-1.0.1-VALIDATED — 2026-09-08T21:06:22.238720+00:00

Current documentary disposition supersedes the pending kit status above: F-001 and F-004 verified within the stated mapping coverage; F-002 verified after all seven kit checks passed; F-003 reuse counts clarified and measured. All 15 Playbook checks and eight correction regressions passed. The initial kit source-set validator failed on its outdated expected set; mapped destination sources are now included and the retest passes. Initial failure logs remain in execution-evidence/documentation-1.0.1/commands; the current review is release-checkpoint.json. These are Codex corrections and self-validation, with read-only subagent checks, not a Claude re-review or owner acceptance.

The standalone 1.0.1 Playbook has been packaged and its finalized bytes copied into this kit. A fresh live-preservation rebuild and archive byte verification follow this entry. The package is a dated snapshot; subsequent E0 work is recorded in the active filesystem handoffs and must never be replaced by an archived snapshot. Next dependency-ready work is E0.01 baseline CI and exact acceptance probes in application/. E0 application acceptance remains pending. Codex root retains sole edit ownership; original source 2.1.0 and all original 1.0.0 assets remain unchanged.
