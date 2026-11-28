# U7.06 — live session handoff

**Post-payout exceptions and safe finality states · initialized 2026-09-08 · editable execution record.**

This file carries facts between independent chats. Its initial entries are honest starting values, not an inspection of the application. Update after every work session and before interruption. The generator never overwrites an existing handoff. Preserve old snapshots/history and identify the exact revision covered by each new claim.

## 1. Immediate status: what exists and what is missing

| Category | Current evidence-backed statement |
| --- | --- |
| Documentation available | The 2.1.0 source baseline, derived stage/substage specification, and this review kit are present. |
| Verified built in application | NOT_ASSESSED — no application implementation evidence is recorded for this scope. |
| Confirmed missing in application | NOT_ASSESSED — no bounded code/runtime inspection has established absence. |
| Partially implemented | NOT_ASSESSED — inspect actual code, integration and runtime behavior. |
| Unverified claims / uninspected areas | All product implementation for this scope until evidence is recorded. |
| Executed application tests in this record | None recorded; required scenarios begin NOT_RUN. |
| Blocking decisions or dependencies | Inspect the source-gap register and predecessor evidence; none are resolved merely by this template. |
| Next action | Load the context checklist, identify the actual repository/revision, and inventory current implementation against this scope. |

## 2. Session identity and ownership

| Field | Value |
| --- | --- |
| Session ID / timestamp / timezone | NOT_STARTED |
| Agent / model as actually used | NOT_RECORDED |
| Acting role and selected work-package scope | U7.06; exact ready batch to be selected after inspection |
| Actual application repository absolute path / remote | NOT_PROVIDED; this kit path is not proof of an application repository |
| Checkout/worktree / branch / base commit / current commit | NOT_INSPECTED |
| Dirty-file list and diff identity | NOT_INSPECTED |
| Owner / concurrent-writer status | UNASSIGNED; confirm one active writer or isolated worktrees before editing |
| Available tools / uploaded-file boundaries | NOT_INSPECTED |
| Effective user constraints and pending questions | Current requirements; exclude demo; record any later explicit scope changes |
| Previous handoff snapshot / superseded session | None; first initialized record |

## 3. Objective and precise scope

Expose exceptional operator resolution without showing false refunds or double credits.

Description: [full work specification](../../../playbook/ui/U07/U7.06/README.md). Context: [required files](CONTEXT-CHECKLIST.md). Paired workstream: [E7 handoff](../../../engineering/E07/SESSION-HANDOFF.md).

Current implementation status: **UNKNOWN**. Review status: **NOT_REVIEWED**. Test status: **NOT_RUN**. Acceptance status: **NOT_ASSESSED**. These are independent dimensions. Record context-limited review, stale evidence and partial implementation explicitly; do not compress them into a single green status.

## 4. Dependency and cross-team readiness

| Dependency | Readiness | Revision / evidence | Remaining check |
| --- | --- | --- | --- |
| E7 | NOT_VERIFIED | Not supplied | Revalidate actual predecessor evidence before dependent work |
| U0 | NOT_VERIFIED | Not supplied | Revalidate actual predecessor evidence before dependent work |

Record backend-ready checkpoints separately from full paired engineering/UI acceptance. Mock APIs and draft contracts never satisfy runtime readiness. Note changes that invalidate a predecessor claim and notify the receiving handoff through an explicit record.

## 5. Verified built, partial and confirmed missing inventory

For every row, link actual code/design artifacts and evidence, with exact revision. Use UNKNOWN until inspected; MISSING_CONFIRMED needs a defined search/runtime scope and evidence. For a partial implementation, name both the working behavior and its uncovered path.

| Requirement ID | Required deliverable | Implementation status | Actual artifacts / evidence | Confirmed remaining gap |
| --- | --- | --- | --- | --- |
| U7.06-D01 | Annotated field-level screen specifications for Post-payout exception workspace, Finality/recovery status cards, Player cancel contract fixtures including copy, navigation and role visibility. | UNKNOWN | Not inspected | Not assessed |
| U7.06-D02 | Complete state/action/error matrix for Post-payout exceptions and safe finality states, traced to the cited domain owners. | UNKNOWN | Not inspected | Not assessed |
| U7.06-D03 | Contract fixture set for the listed post-payout exceptions and safe finality states success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures. | UNKNOWN | Not inspected | Not assessed |
| U7.06-D04 | Reviewable implementation handoff for Post-payout exceptions and safe finality states: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist. | UNKNOWN | Not inspected | Not assessed |

## 6. Source coverage and disputed requirements

| Source / exact section or source-unit ID | Read this session? | Applicable behavior | Code/design/test mapping | Conflict or decision ID |
| --- | --- | --- | --- | --- |
| Required sources in context checklist | NOT_REVIEWED | To inspect | Not mapped | Inspect existing source-gap record |

Preserve source wording and owner precedence where a conflict matters. A finding that the playbook is wrong must cite the governing source; do not silently edit frozen requirements. Distinguish proposed clarification from an authorized decision.

## 7. Exact contract inventory

| Contract area | Exact identifiers / version / owner | Implemented artifacts | Missing contract or mismatch | Decision / evidence |
| --- | --- | --- | --- | --- |
| API methods/routes, request/response/error schemas | NOT_INSPECTED | UNKNOWN | NOT_ASSESSED | Not recorded |
| Database tables, columns, constraints, migrations | NOT_INSPECTED | UNKNOWN | NOT_ASSESSED | Not recorded |
| Roles, tenant scope, permissions, MFA, approvals | NOT_INSPECTED | UNKNOWN | NOT_ASSESSED | Not recorded |
| Events, jobs, idempotency, audit, retry contracts | NOT_INSPECTED | UNKNOWN | NOT_ASSESSED | Not recorded |
| UI routes, fields, actions, state/error mapping | NOT_INSPECTED | UNKNOWN | NOT_ASSESSED | Not recorded |

Mark N/A only with a source-backed reason. Never convert CONTRACT_REQUIRED into an invented endpoint or policy.

## 8. Changes made this session

| Change / finding ID | File and location | Before / after behavior | Why permitted by source | Commit or diff | Applied? |
| --- | --- | --- | --- | --- | --- |
| None recorded | — | — | — | — | NOT_APPLIED |

Include documentation, configuration, migrations and dependencies as well as application code. Record prerequisite changes and affected consumers. Chat-only patches remain NOT_APPLIED until someone verifies the applied repository revision.

## 9. Findings, unresolved defects and residual risk

| Finding ID | Severity / confidence | Trigger and actual impact | Source / expected behavior | Reproduction and evidence | Owner / status / retest |
| --- | --- | --- | --- | --- | --- |
| None recorded | Not assessed | Review not started | — | — | — |

No findings recorded does not mean no defects. Keep fixed findings in history and reference the shared findings register. A claimed fix without retest remains FIXED_PENDING_VERIFICATION; a dismissed finding needs a reason and evidence.

## 10. Suggestions and decisions

| Suggestion / decision ID | Proposed by | Problem and alternatives | Requirement impact / tradeoff | Authorized decision and owner | Implementation status |
| --- | --- | --- | --- | --- | --- |
| None recorded | — | — | — | UNDECIDED | NOT_APPLIED |

Both Claude and Codex may propose improvements. Source-consistent, reversible implementation choices may be applied within scope and explained; policy, financial behavior, contract and scope changes remain proposals until resolved by the proper authority. Do not automatically implement every suggestion.

## 11. Acceptance scenarios and test evidence

| Test ID | Required outcome | Result | Command / evidence / revision |
| --- | --- | --- | --- |
| U7.06-AC01 | Later provider reconfirmation creates no second displayed agent credit. | NOT_RUN | Not supplied |
| U7.06-AC02 | FROZEN_FOR_REVIEW/RECOVERY_PENDING never leak investigation wording to player. | NOT_RUN | Not supplied |
| U7.06-AC03 | Cancel success is not shown until server terminal release result; feature-off refetch removes button. | NOT_RUN | Not supplied |
| U7.06-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT_RUN | Not supplied |
| U7.06-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT_RUN | Not supplied |

## 12. Commands actually executed

| Timestamp | Working directory / environment | Exact command / tool version | Exit/result | Sanitized output or artifact | Revision / limitation |
| --- | --- | --- | --- | --- | --- |
| None | — | No application checks recorded | NOT_RUN | — | — |

Suggested commands are separate from executed commands. Preserve failures and coverage limitations. Redact secrets without concealing the diagnostic outcome. A local check is not provider, production or deployment evidence.

## 13. UI and user-journey evidence

| Screen ID / name | Actors | Design status | Integration / browser evidence | Missing states / accessibility / responsive gaps |
| --- | --- | --- | --- | --- |
| U7.06-SC01 — Post-payout exception workspace | backoffice: authorized exception investigator/maker/checker | UNKNOWN | NOT_RUN | NOT_ASSESSED |
| U7.06-SC02 — Staff withdrawal finality/recovery card | backoffice: permitted withdrawal/exception viewer | UNKNOWN | NOT_RUN | NOT_ASSESSED |
| U7.06-SC03 — Agent withdrawal finality/recovery card | agent-portal: own assigned/party agent | UNKNOWN | NOT_RUN | NOT_ASSESSED |
| U7.06-SC04 — Player withdrawal processing card | iframe-checkout: session-bound player | UNKNOWN | NOT_RUN | NOT_ASSESSED |
| U7.06-SC05 — Player cancel contract fixtures | iframe-checkout: player with the creating valid session | UNKNOWN | NOT_RUN | NOT_ASSESSED |

For each relevant screen, verify role and tenant boundaries; loading/empty/success/validation/permission/stale/expiry/network failure states; keyboard/focus/screen-reader behavior; supported viewport behavior; destructive/dangerous action confirmation where required; API errors and server-authoritative outcomes. Record screenshots/browser artifacts and identify fixtures versus live integrated behavior. Same-role responsive parity never grants another role's capabilities.

## 14. Financial, security and failure behavior

Record applicable invariants and exact source/test IDs, including transaction boundaries, scoped locks, idempotency, exact money, authorization, immutable evidence, audit, retry/unknown outcome, recovery and replay. For non-financial scopes, explicitly identify applicable boundaries and cite N/A for money mutation. Initial review: NOT_ASSESSED.

## 15. Operational readiness and reversibility

Record configuration prerequisites, environment separation, secrets references without secret values, migrations and compatibility, worker/queue requirements, logs/metrics/alerts, recovery/rollback procedure, dependency versions and actual operating evidence. Distinguish plans from rehearsals and production results. Initial readiness: NOT_ASSESSED.

## 16. Open blockers and exact next actions

| Priority | Ready next action | Dependency / missing input | Owner | Done evidence | Can unrelated work continue? |
| --- | --- | --- | --- | --- | --- |
| First | Inspect context, actual repository and current evidence | Repository/revision and file access not yet established | Next session | Bounded inventory with source mapping | Yes, review accessible requirements |

Order the next actions by verified dependency readiness and impact. Record the exact failing test or unresolved decision rather than vague instructions to continue. No estimated completion percentage without a defined denominator and evidence.

## 17. Acceptance and cross-review disposition

| Gate | Status / required evidence |
| --- | --- |
| Requirements and source coverage | NOT_ASSESSED |
| Implementation and integrations | NOT_ASSESSED |
| Required tests and failure cases | NOT_RUN |
| Independent review and critical findings | NOT_REVIEWED |
| UI acceptance where applicable | NOT_ASSESSED |
| Operational / provider gates where applicable | NOT_ASSESSED |
| Accountable stage acceptance | NOT_GRANTED |

Do not infer acceptance from both models agreeing, an empty findings table, a mockup, a library validation PASS or tests that were never run. Record the actual accepting authority and revision only when provided.

## 18. Interruption and resume safety

Running command/session IDs: none recorded. Unfinished edits: not inspected. Active work ownership: unassigned. Saved changes/unsaved patches: not inspected. Pending user reply: none recorded. Record real values before yielding; a new chat must verify these claims and file ownership rather than assuming continuity.

## 19. Next-session context packet

Provide this updated file, the stage/selected-substage prompt, context checklist, project continuity register, findings/decisions, exact source sections, current code/diff and test/browser evidence. For chat-only access, attach the actual files; filesystem links alone do not transfer them. If an artifact is unavailable, name it and constrain the next review accordingly.

## 20. Ready-to-paste resume instruction

> Resume the scope identified in this handoff. Read the stage/substage prompt and required context, verify the repository/revision and prior evidence, then perform the first ready action in section 16. Preserve source requirements and exclude the demo. Review and apply authorized, reversible fixes where tools permit; keep proposals separate. Update all affected handoffs and evidence records before ending. Do not assume any UNKNOWN, NOT_RUN or NOT_REVIEWED item is complete.

## 21. Session history

| Session / timestamp | Agent and scope | Base → resulting revision | Verified work / findings / tests | Handoff snapshot and next owner |
| --- | --- | --- | --- | --- |
| Initial template | Documentation authoring only | Application revision not inspected | No application work asserted | This initial handoff |

Append sessions and archive prior snapshots; do not erase failed checks or unresolved decisions.

## 22. Special continuity requirements for this stage

- Keep the full withdrawal status/action/reason/actor matrix, including all eight protected reasons and three frozen exits, in the session record.
- Record payout, cancellation, release, frozen review and post-payout exception evidence independently, tied to E7 behavior.
- Preserve unresolved provider finality contracts, rejected action reproductions and next required role-specific tests.

Required evidence emphasis:

- Integrated E7 paid/unpaid, stale reason, frozen-exit and post-payout tests with redacted immutable evidence references.
- Separate staff, agent and player screen captures plus access tests demonstrating controlled investigation visibility.
- Keyboard/screen-reader and responsive checks for payout attestation, reason picker, severe confirmations and cancellation-pending states.
