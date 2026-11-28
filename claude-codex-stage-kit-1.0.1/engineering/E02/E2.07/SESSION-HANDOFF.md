# E2.07 — live session handoff

**Implement private Files service, immutable evidence and scanned availability · initialized 2026-09-08 · editable execution record.**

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
| Acting role and selected work-package scope | E2.07; exact ready batch to be selected after inspection |
| Actual application repository absolute path / remote | NOT_PROVIDED; this kit path is not proof of an application repository |
| Checkout/worktree / branch / base commit / current commit | NOT_INSPECTED |
| Dirty-file list and diff identity | NOT_INSPECTED |
| Owner / concurrent-writer status | UNASSIGNED; confirm one active writer or isolated worktrees before editing |
| Available tools / uploaded-file boundaries | NOT_INSPECTED |
| Effective user constraints and pending questions | Current requirements; exclude demo; record any later explicit scope changes |
| Previous handoff snapshot / superseded session | None; first initialized record |

## 3. Objective and precise scope

Deliver the reusable Files module for proof, branding, export and evidence classes, with authorized upload/completion/read contracts, synchronous digest sealing, asynchronous scanning and policy-governed retention.

Description: [full work specification](../../../playbook/engineering/E02/E2.07/README.md). Context: [required files](CONTEXT-CHECKLIST.md). Paired workstream: [U2 handoff](../../../ui/U02/SESSION-HANDOFF.md).

Current implementation status: **UNKNOWN**. Review status: **NOT_REVIEWED**. Test status: **NOT_RUN**. Acceptance status: **NOT_ASSESSED**. These are independent dimensions. Record context-limited review, stale evidence and partial implementation explicitly; do not compress them into a single green status.

## 4. Dependency and cross-team readiness

| Dependency | Readiness | Revision / evidence | Remaining check |
| --- | --- | --- | --- |
| E1 | NOT_VERIFIED | Not supplied | Revalidate actual predecessor evidence before dependent work |
| E2.06 | NOT_VERIFIED | Not supplied | Revalidate actual predecessor evidence before dependent work |

Record backend-ready checkpoints separately from full paired engineering/UI acceptance. Mock APIs and draft contracts never satisfy runtime readiness. Note changes that invalidate a predecessor claim and notify the receiving handoff through an explicit record.

## 5. Verified built, partial and confirmed missing inventory

For every row, link actual code/design artifacts and evidence, with exact revision. Use UNKNOWN until inspected; MISSING_CONFIRMED needs a defined search/runtime scope and evidence. For a partial implementation, name both the working behavior and its uncovered path.

| Requirement ID | Required deliverable | Implementation status | Actual artifacts / evidence | Confirmed remaining gap |
| --- | --- | --- | --- | --- |
| E2.07-D01 | Files-owned upload-intent, completion and current entity-authorized read/download services; no direct storage SDK usage in feature modules. | UNKNOWN | Not inspected | Not assessed |
| E2.07-D02 | Private environment-separated buckets and least-privilege runtime, lifecycle/hygiene and scan-role policies with exact environment/class/tenant/entity/UUID keys. | UNKNOWN | Not inspected | Not assessed |
| E2.07-D03 | Immutable file-version metadata and authoritative persisted-byte SHA-256 returned at completion, independently of asynchronous scan state. | UNKNOWN | Not inspected | Not assessed |
| E2.07-D04 | UPLOADED/PENDING, AVAILABLE/PASSED and QUARANTINED/FAILED lifecycle handling, idempotent scan jobs and backlog recovery. | UNKNOWN | Not inspected | Not assessed |
| E2.07-D05 | Owner-specific proof/evidence availability gates and immutable digest bindings for funding, debt/recovery, reviews and certification artifacts. | UNKNOWN | Not inspected | Not assessed |
| E2.07-D06 | Class-based retention/orphan/missing-object controls, reference-preserving expiry, sensitive-access audit and operational metrics. | UNKNOWN | Not inspected | Not assessed |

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
| E2.07-AC01 | Anonymous GET/LIST on every bucket fails; runtime cannot LIST/DELETE and lifecycle rights cannot delete outside approved prefixes. | NOT_RUN | Not supplied |
| E2.07-AC02 | A forged cross-tenant entity/key, wrong environment prefix or different assignment cannot obtain upload or download authorization; foreign and nonexistent entities return uniform safe not-found behavior. | NOT_RUN | Not supplied |
| E2.07-AC03 | A signed PUT used for another key, oversized content or disallowed actual MIME/content is rejected and cannot create an AVAILABLE file. | NOT_RUN | Not supplied |
| E2.07-AC04 | Completion computes SHA-256 from final stored bytes after allowed pre-sealing transformation; a false client digest is never authoritative, and the digest exists before the asynchronous scanner finishes. | NOT_RUN | Not supplied |
| E2.07-AC05 | Repeating upload completion produces the same file/version/digest receipt; attempting to replace sealed bytes or rebind that receipt to different content fails. | NOT_RUN | Not supplied |
| E2.07-AC06 | PENDING and QUARANTINED objects cannot be downloaded or pass a checkpoint requiring AVAILABLE. Funding can submit with a sealed authoritative digest while scan is PENDING, but cannot enter review or approve supplied proof until AVAILABLE; quarantine automatically rejects with the required non-resubmittable digest blocklist and security signal. A configured proofless request requires no nonexistent file. | NOT_RUN | Not supplied |
| E2.07-AC07 | Scanner outage leaves uploads sealed and pending with backlog alarms: an owner-permitted optional-proof deposit path remains usable, while required funding/debt/recovery decisions wait without losing their draft or creating duplicate effects. | NOT_RUN | Not supplied |
| E2.07-AC08 | A scanner that wants to rewrite sealed proof bytes must quarantine rather than mutate them; a legitimate branding derivative uses another immutable key and leaves the original digest unchanged. | NOT_RUN | Not supplied |
| E2.07-AC09 | Permission revocation after upload denies every new signed-URL issuance; issued links remain bounded by their configured short TTL and cannot fetch another object. Sensitive issuance is audited without logging the signed URL. | NOT_RUN | Not supplied |
| E2.07-AC10 | Identical proof bytes in separate authorized submissions retain distinct entity/file bindings and can feed duplicate-evidence signals; they do not expose another tenant's file or automatically establish valid funding. | NOT_RUN | Not supplied |
| E2.07-AC11 | Retention expiry preserves the DB reference and expired UI state, pending retained evidence is not prematurely purged, and deleting a disposable statement export leaves its canonical PostgreSQL revision/digest intact. | NOT_RUN | Not supplied |
| E2.07-AC12 | Storage loss before approved retention raises an integrity alert; orphan cleanup waits its grace/policy checks and scan/completion retries after worker restart are idempotent. | NOT_RUN | Not supplied |
| E2.07-AC13 | Storage outage returns safe non-cacheable read/upload errors; evidence-independent financial recovery continues while evidence-required actions fail closed at their documented checkpoint. | NOT_RUN | Not supplied |
| E2.07-AC14 | A browser upload cannot claim the internally generated export exemption; a valid requester-authorized generated export becomes available only after successful generation with its revision metadata, while expiry removes no canonical statement data. | NOT_RUN | Not supplied |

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

- Record delivered realm endpoints, canonical permission/state catalogs, unresolved compact DTO contracts and E1 adapter integration status.
- Track each dangerous action's MFA, checker independence, payload/version/evidence binding and execution-time revalidation coverage.
- Record Files object classes, completion/scan/read states, queue dependencies, retention decisions and which consumers may use each evidence state.

Required evidence emphasis:

- Authorization and separation-of-duties matrix results, including revocation between proposal and execution.
- Concurrent approval settlement outputs showing one atomic effect with original payload binding.
- Private upload/digest/quarantine/signed-read tests and actual scanner integration outputs, clearly separating fixtures from real scanning.
