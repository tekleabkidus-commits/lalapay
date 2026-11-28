# E3 — live session handoff

**Exact Money, immutable float ledger and financial safety primitives · initialized 2026-09-08 · editable execution record.**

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
| Acting role and selected work-package scope | E3; exact ready batch to be selected after inspection |
| Actual application repository absolute path / remote | NOT_PROVIDED; this kit path is not proof of an application repository |
| Checkout/worktree / branch / base commit / current commit | NOT_INSPECTED |
| Dirty-file list and diff identity | NOT_INSPECTED |
| Owner / concurrent-writer status | UNASSIGNED; confirm one active writer or isolated worktrees before editing |
| Available tools / uploaded-file boundaries | NOT_INSPECTED |
| Effective user constraints and pending questions | Current requirements; exclude demo; record any later explicit scope changes |
| Previous handoff snapshot / superseded session | None; first initialized record |

## 3. Objective and precise scope

Implement the sole financial writer, reservations, reversals, obligation evaluation, cap arithmetic and 2.1 writer-admission contract before any payment workflow can spend float.

Description: [full work specification](../../playbook/engineering/E03/README.md). Context: [required files](CONTEXT-CHECKLIST.md). Paired workstream: [U3 handoff](../../ui/U03/SESSION-HANDOFF.md).

Current implementation status: **UNKNOWN**. Review status: **NOT_REVIEWED**. Test status: **NOT_RUN**. Acceptance status: **NOT_ASSESSED**. These are independent dimensions. Record context-limited review, stale evidence and partial implementation explicitly; do not compress them into a single green status.

## 4. Dependency and cross-team readiness

| Dependency | Readiness | Revision / evidence | Remaining check |
| --- | --- | --- | --- |
| E2 | NOT_VERIFIED | Not supplied | Revalidate actual predecessor evidence before dependent work |

Record backend-ready checkpoints separately from full paired engineering/UI acceptance. Mock APIs and draft contracts never satisfy runtime readiness. Note changes that invalidate a predecessor claim and notify the receiving handoff through an explicit record.

## 5. Verified built, partial and confirmed missing inventory

For every row, link actual code/design artifacts and evidence, with exact revision. Use UNKNOWN until inspected; MISSING_CONFIRMED needs a defined search/runtime scope and evidence. For a partial implementation, name both the working behavior and its uncovered path.

| Substage | Required work | Built / missing status | Review / tests | Live evidence record |
| --- | --- | --- | --- | --- |
| E3.01 | Make currency-scale exact arithmetic the only representation accepted by financial modules, APIs and adapter contracts. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.01/SESSION-HANDOFF.md) |
| E3.02 | Land the financial storage constraints and required reference foundations in migration-safe order before posting code. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.02/SESSION-HANDOFF.md) |
| E3.03 | Apply the 2.1 admission/drain protocol to all financial/report-affecting writes and make canonical lock order mechanically testable. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.03/SESSION-HANDOFF.md) |
| E3.04 | Centralize the four balance projections and reservation transitions so all future debit-direction decisions are serialized against PostgreSQL. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.04/SESSION-HANDOFF.md) |
| E3.05 | Deliver Flows 17–20 as exact audited primitives with permanent intent identity, explicit directions and manual commission evidence. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.05/SESSION-HANDOFF.md) |
| E3.06 | Deliver Flows 21–22 with full-amount eligibility, exclusive reversal paths and a committed risk restriction when immediate recovery cannot fit. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.06/SESSION-HANDOFF.md) |
| E3.07 | Deliver Flow 23 for every credit family and the authorized no-fabricated-credit evaluation trigger, without automatic unfreezing. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.07/SESSION-HANDOFF.md) |
| E3.08 | Provide the canonical per-key cap engine before deposit, withdrawal, manual, on-behalf and transfer orchestration calls it. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.08/SESSION-HANDOFF.md) |
| E3.09 | Extend the financial core for 2.0/2.1 consumers while keeping advanced orchestration gated on its later owners and policies. | UNKNOWN | NOT_REVIEWED / NOT_RUN | [Handoff](E3.09/SESSION-HANDOFF.md) |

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

Detailed scenario rows live in every substage handoff. Reconcile each child before updating the stage aggregate.

| Substage | Required scenarios | Passed / failed / not run | Evidence revision |
| --- | --- | --- | --- |
| E3.01 | 6 | 0 / 0 / 6 | Not supplied |
| E3.02 | 6 | 0 / 0 / 6 | Not supplied |
| E3.03 | 6 | 0 / 0 / 6 | Not supplied |
| E3.04 | 6 | 0 / 0 / 6 | Not supplied |
| E3.05 | 6 | 0 / 0 / 6 | Not supplied |
| E3.06 | 6 | 0 / 0 / 6 | Not supplied |
| E3.07 | 6 | 0 / 0 / 6 | Not supplied |
| E3.08 | 6 | 0 / 0 / 6 | Not supplied |
| E3.09 | 6 | 0 / 0 / 6 | Not supplied |

## 12. Commands actually executed

| Timestamp | Working directory / environment | Exact command / tool version | Exit/result | Sanitized output or artifact | Revision / limitation |
| --- | --- | --- | --- | --- | --- |
| None | — | No application checks recorded | NOT_RUN | — | — |

Suggested commands are separate from executed commands. Preserve failures and coverage limitations. Redact secrets without concealing the diagnostic outcome. A local check is not provider, production or deployment evidence.

## 13. UI and user-journey evidence

Record applicable screen IDs from the selected UI work packages, or cite why this scope has no direct UI. For stage-level UI review, reconcile all child screen inventories. Initial screen/design/integration state is UNKNOWN.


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

- Map each implemented financial flow and primitive to source, owner code, database constraints and actual replay/race results.
- Record writer-admission coverage and any uncovered migration/import/recovery path; keep final-publication readiness pending when coverage is incomplete.
- Describe remaining E4 lifecycle, E5 endpoint, E8 transfer and E13 debt integrations separately from completed financial core work.

Required evidence emphasis:

- Exact arithmetic and scale fixtures, ledger replay outputs and PostgreSQL immutability/uniqueness results.
- Independent-session barrier schedules for AVAILABLE, reversal and credit-first recovery, with final ledger/obligation/lifecycle assertions.
- Lock/admission traces, permanent idempotency evidence and Limits boundary/history results.
