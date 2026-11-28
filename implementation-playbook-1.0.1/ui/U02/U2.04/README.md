# U2.04 — Dangerous confirmations and dual approval inbox

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Share exact-payload review without premature execution feedback.

Parent stage: [U2](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E2](../../../engineering/E02/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Pending approvals inbox, Approval detail, MFA step-up overlay including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Dangerous confirmations and dual approval inbox, traced to the cited domain owners.
- [ ] Contract fixture set for the listed dangerous confirmations and dual approval inbox success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Dangerous confirmations and dual approval inbox: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Pending approvals inbox, Approval detail, MFA step-up overlay. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Render 202 PENDING as no action executed; show contextual pending cards in each owning workbench.
3. Require different eligible people, fresh MFA and exact payload review; role stacking never makes one person two approvers.
4. Model PENDING/APPROVED/EXECUTED/REJECTED/EXPIRED as supplied by owner; do not invent a generic FAILED state.
5. Handle changed evidence/amount/policy as a new approval or owner-governed resubmission; rejected execution refetches the owning subject.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Pending approvals inbox

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff entitled to each item's dangerous action |
| Permission rule | Per-item action permission; viewing inbox does not confer all listed action rights. |
| API contract | api/05 §4 dual-control envelope and /approvals/{id}/approve\|reject; source-specific retry/withdraw routes from api/05 §9. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- action type
- public subject ref
- safe payload summary
- maker
- expiry
- approval state

**Actions and interactions**

- Filter own permitted approval items
- Open exact-payload review

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Self-approval is visibly unavailable and server refusal leaves subject unchanged.
- A hash/version change forces explicit new review without auto-submit.
- Expired or rejected approval never displays financial success; duplicate checker converges to one receipt.

### Approval detail

| Concern | Contract |
| --- | --- |
| Audience | backoffice: distinct current eligible checker; maker may read own permitted proposal |
| Permission rule | Exact owner action permission + fresh MFA; checker differs from maker; generic API approval endpoint only. |
| API contract | api/05 §4 dual-control envelope and /approvals/{id}/approve\|reject; source-specific retry/withdraw routes from api/05 §9. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- safe target/amount/consequence
- evidence access status
- maker/checker
- reason
- expiry
- approval state

**Actions and interactions**

- Review exact payload/evidence
- Approve if independently eligible
- Reject with reason
- Open owning case

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Self-approval is visibly unavailable and server refusal leaves subject unchanged.
- A hash/version change forces explicit new review without auto-submit.
- Expired or rejected approval never displays financial success; duplicate checker converges to one receipt.

### MFA step-up overlay

| Concern | Contract |
| --- | --- |
| Audience | Distinct eligible makers and checkers |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | api/05 §4 dual-control envelope and /approvals/{id}/approve\|reject; source-specific retry/withdraw routes from api/05 §9. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- action type
- resource public ref
- amount/target summary
- reason and evidence
- maker and checker identity
- expiry
- approval status
- safe payload summary

**Actions and interactions**

- Submit proposal
- Approve exact payload
- Reject with reason
- Return to owning case
- Refresh expired or changed case

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Self-approval is visibly unavailable and server refusal leaves subject unchanged.
- A hash/version change forces explicit new review without auto-submit.
- Expired or rejected approval never displays financial success; duplicate checker converges to one receipt.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U2.04-AC01 | Self-approval is visibly unavailable and server refusal leaves subject unchanged. | NOT RUN |
| U2.04-AC02 | A hash/version change forces explicit new review without auto-submit. | NOT RUN |
| U2.04-AC03 | Expired or rejected approval never displays financial success; duplicate checker converges to one receipt. | NOT RUN |
| U2.04-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U2.04-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Pending approvals inbox, Approval detail, MFA step-up overlay to Distinct eligible makers and checkers; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: action type|resource public ref|amount/target summary|reason and evidence|maker and checker identity|expiry|approval status|safe payload summary. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

## Boundary and prohibited shortcuts

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| backend/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) · [Section guide](../../../reference/source-guides/backend-08.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S007](../../../reference/source-guides/api-05.md) | 4. Dual-control workflow shape (normative contract) | section-level |
| [SRC072-S007](../../../reference/source-guides/frontend-03.md) | 4. FROZEN_FOR_REVIEW exit flows (normative dialog contracts) | section-level |
| [SRC072-S008](../../../reference/source-guides/frontend-03.md) | 5. Resolve-on-behalf dialogs | section-level |
| [SRC072-S009](../../../reference/source-guides/frontend-03.md) | 6. Cross-cutting staff UX rules | section-level |
| [SRC139-S027](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5. Roles and Permissions | section-level |
| [SRC139-S047](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.6 Dangerous permissions | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
