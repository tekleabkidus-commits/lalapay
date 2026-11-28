# U4.04 — Agent payment account management

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Allow versioned account changes while preserving live deposit snapshots.

Parent stage: [U4](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E4](../../../engineering/E04/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Own payment accounts, Add account, Create new account version including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Agent payment account management, traced to the cited domain owners.
- [ ] Contract fixture set for the listed agent payment account management success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Agent payment account management: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Own payment accounts, Add account, Create new account version. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Group accounts by method and show one-active and ceiling constraints from server.
3. Capture method-specific identifier/holder validation without persisting sensitive form values.
4. Editing creates a new immutable version and states that live deposits keep old assigned details.
5. Model pending approval, declined, active/inactive and ceiling-rejection states with no optimistic activation.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Own payment accounts

| Concern | Contract |
| --- | --- |
| Audience | Own agents within lifecycle and account controls |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- payment method
- masked identifier
- holder
- status
- version
- ceiling meter
- approval state
- live-payment snapshot notice

**Actions and interactions**

- Add for approval
- Activate/deactivate permitted account
- Create replacement version
- Inspect own account history

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Activation race preserves the server one-active-per-method result.
- Edited identifier does not change a previously assigned payment card.
- Unapproved/ceiling-exceeded account cannot be shown as active.

### Add account

| Concern | Contract |
| --- | --- |
| Audience | Own agents within lifecycle and account controls |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- payment method
- masked identifier
- holder
- status
- version
- ceiling meter
- approval state
- live-payment snapshot notice

**Actions and interactions**

- Add for approval
- Activate/deactivate permitted account
- Create replacement version
- Inspect own account history

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Activation race preserves the server one-active-per-method result.
- Edited identifier does not change a previously assigned payment card.
- Unapproved/ceiling-exceeded account cannot be shown as active.

### Create new account version

| Concern | Contract |
| --- | --- |
| Audience | Own agents within lifecycle and account controls |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- payment method
- masked identifier
- holder
- status
- version
- ceiling meter
- approval state
- live-payment snapshot notice

**Actions and interactions**

- Add for approval
- Activate/deactivate permitted account
- Create replacement version
- Inspect own account history

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Activation race preserves the server one-active-per-method result.
- Edited identifier does not change a previously assigned payment card.
- Unapproved/ceiling-exceeded account cannot be shown as active.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U4.04-AC01 | Activation race preserves the server one-active-per-method result. | NOT RUN |
| U4.04-AC02 | Edited identifier does not change a previously assigned payment card. | NOT RUN |
| U4.04-AC03 | Unapproved/ceiling-exceeded account cannot be shown as active. | NOT RUN |
| U4.04-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U4.04-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Own payment accounts, Add account, Create new account version to Own agents within lifecycle and account controls; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: payment method|masked identifier|holder|status|version|ceiling meter|approval state|live-payment snapshot notice. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| domains/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/03-AGENT-HIERARCHY.md) · [Section guide](../../../reference/source-guides/domains-03.md) |
| domains/04 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) · [Section guide](../../../reference/source-guides/domains-04.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC071-S013](../../../reference/source-guides/frontend-02.md) | 9. Security notes | section-level |
| [SRC139-S059](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9. Agent Payment Accounts | section-level |
| [SRC139-S060](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.1 Stored vs active | section-level |
| [SRC139-S061](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.2 Agent capabilities | section-level |
| [SRC139-S063](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.4 Historical account snapshot | section-level |
| [SRC139-S064](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.5 Editing account identifiers | section-level |
| [SRC139-S065](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.6 Soft removal | section-level |
| [SRC139-S395](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.16 Payment accounts | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
