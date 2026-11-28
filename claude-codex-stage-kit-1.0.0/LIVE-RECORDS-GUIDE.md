# Live records: vocabulary, evidence and maintenance

Prompts, context checklists and reference copies are static planning material. SESSION-HANDOFF.md, CONTINUITY-REGISTER.md, FINDINGS-REGISTER.md and SUGGESTIONS-AND-DECISIONS.md are live execution records. The builder seeds live files only when absent and must preserve every existing byte on rebuild. Keep them in version control or another governed tracker; archive a snapshot before significant updates. Do not copy an older packaged template over newer live records.

## Independent status dimensions

| Dimension | Useful states | Meaning |
| --- | --- | --- |
| Implementation | UNKNOWN, MISSING_CONFIRMED, PARTIAL, IMPLEMENTED_UNVERIFIED, VERIFIED_IMPLEMENTED, N/A_WITH_REASON | UNKNOWN is the initial value. Absence and completion require bounded inspection and evidence. |
| Review | NOT_REVIEWED, IN_PROGRESS, REVIEWED_WITH_FINDINGS, REVIEWED_NO_FINDINGS_IN_SCOPE, STALE | Always state inspected scope and revision; no-findings is not a guarantee. |
| Individual test | NOT_RUN, PASS, FAIL, BLOCKED, N/A_WITH_REASON, STALE | PASS requires actual execution and evidence; STALE identifies changed assumptions/revisions. |
| Aggregate tests | NOT_RUN, PARTIAL, PASS_WITH_SCOPE, FAIL, BLOCKED, STALE | Preserve pass/fail/unrun counts and the denominator; partial cannot appear fully green. |
| Acceptance | NOT_ASSESSED, BLOCKED, READY_FOR_REVIEW, ACCEPTED, SUPERSEDED | ACCEPTED needs documented authority and required dependency/integration evidence. |
| Patch application | NOT_APPLIED, APPLIED_PENDING_VERIFICATION, VERIFIED | Writing a patch in a chat is not applying or testing it. |

Keep design completion, mock behavior, backend-ready checkpoints, integrated UI acceptance, provider certification and production readiness separate. Do not translate the original PLANNED work registers into claims of actual absence or completion.

## Reconcile records after each session

Update the selected substage first with exact code/design/test evidence. Reconcile its parent stage counts, the paired engineering/UI handoff where impacted, project continuity and referenced findings/decisions. Use the same commit/diff identity and a common session ID. Preserve history and explicitly mark evidence invalidated by later changes. A validator can check file structure, but a qualified reviewer must check the truth of progress claims.

## Safe regeneration and transfer

The builder can regenerate static prompts/context files from the catalogs, while preserving existing live records. Catalog changes that add/remove/redefine tasks require an explicit migration and impact review of live records; preserving old files is not an automatic reconciliation. Never delete tasks or test IDs to avoid a mismatch. The included playbook is a pinned copy, so change proposals should identify a new reviewed planning revision rather than silently modifying the frozen reference.

For a fresh session, send the latest live records and exact source/code/evidence snapshot. Chat attachments or a repository-capable session are required to read files; paths alone do not transfer content. If editing is unavailable, save the returned complete Markdown files explicitly and retain their NOT_SAVED state until they have been saved and checked. Keep sensitive data out of handoffs; cite safe evidence locations instead.
