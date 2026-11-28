# U1.05 — Financial configuration and snapshotted workflow policy

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Specify governed settings that change future decisions without rewriting active work.

Parent stage: [U1](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E1](../../../engineering/E01/README.md), [E2](../../../engineering/E02/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Financial settings, Workflow timing/approval policy review including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Financial configuration and snapshotted workflow policy, traced to the cited domain owners.
- [ ] Contract fixture set for the listed financial configuration and snapshotted workflow policy success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Financial configuration and snapshotted workflow policy: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Financial settings, Workflow timing/approval policy review. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Enumerate exact settings from deposit/withdrawal/funding owners, using their names, units, bounds and default/decision status; unresolved numeric values remain an owner configuration task.
3. Separate future-request snapshots such as expiry, handover, reason and review SLA from live deciding-action limits/features and provider capability facts.
4. Explain whether existing work keeps its stored policy; no editor offers retroactive rewriting of an assigned payment or approved immutable payload.
5. Map dangerous financial edits, threshold changes and any dual governance to security catalog; no arbitrary setting key or business-policy bypass.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Financial settings

| Concern | Contract |
| --- | --- |
| Audience | Authorized tenant financial configuration staff |
| Permission rule | settings.financial.view/edit and other exact canonical owner categories; any required policy-specific approval remains additional. |
| API contract | api/05 compact configuration catalog requires exact field schema and change-activation semantics ratification. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- deposit expiry and action SLA
- withdrawal assignment/processing/handover limits
- provider hold-horizon dependent policy
- funding review SLA/full-cashout policy
- proof threshold policy
- dual-approval thresholds
- configuration version/effective time
- changed-versus-snapshotted explanation

**Actions and interactions**

- Review owner-defined setting
- Propose versioned change
- Compare before/after
- Submit required MFA/approval

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Changing expiry/review SLA does not rewrite active records that snapshot the old value.
- A feature/limit live change is correctly distinguished from immutable creation policy.
- Unsupported/unapproved threshold value stays validation-blocked and is never treated as an implicit zero/unlimited default.

### Workflow timing/approval policy review

| Concern | Contract |
| --- | --- |
| Audience | Authorized tenant financial configuration staff |
| Permission rule | settings.financial.view/edit and other exact canonical owner categories; any required policy-specific approval remains additional. |
| API contract | api/05 compact configuration catalog requires exact field schema and change-activation semantics ratification. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- deposit expiry and action SLA
- withdrawal assignment/processing/handover limits
- provider hold-horizon dependent policy
- funding review SLA/full-cashout policy
- proof threshold policy
- dual-approval thresholds
- configuration version/effective time
- changed-versus-snapshotted explanation

**Actions and interactions**

- Review owner-defined setting
- Propose versioned change
- Compare before/after
- Submit required MFA/approval

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Changing expiry/review SLA does not rewrite active records that snapshot the old value.
- A feature/limit live change is correctly distinguished from immutable creation policy.
- Unsupported/unapproved threshold value stays validation-blocked and is never treated as an implicit zero/unlimited default.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U1.05-AC01 | Changing expiry/review SLA does not rewrite active records that snapshot the old value. | NOT RUN |
| U1.05-AC02 | A feature/limit live change is correctly distinguished from immutable creation policy. | NOT RUN |
| U1.05-AC03 | Unsupported/unapproved threshold value stays validation-blocked and is never treated as an implicit zero/unlimited default. | NOT RUN |
| U1.05-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U1.05-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Financial settings, Workflow timing/approval policy review to Authorized tenant financial configuration staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: deposit expiry and action SLA|withdrawal assignment/processing/handover limits|provider hold-horizon dependent policy|funding review SLA/full-cashout policy|proof threshold policy|dual-approval thresholds|configuration version/effective time|changed-versus-snapshotted explanation. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

## Boundary and prohibited shortcuts

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action. Early source review, layout design and labeled contract mocks may proceed before E2. Live authenticated reads/mutations require E2 backend-ready authority; any upload, proof/asset preview or download also requires E2 Files digest, scan/quarantine, authorization and retention behavior.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../../reference/source-guides/domains-01.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| security/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) · [Section guide](../../../reference/source-guides/security-04.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |


## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
