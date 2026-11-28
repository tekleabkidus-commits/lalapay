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
