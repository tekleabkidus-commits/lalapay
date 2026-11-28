# U3.04 — Pending reversals and explicit recovery evaluation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Distinguish debt creation, full recovery and independent risk release.

Parent stage: [U3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3](../../../engineering/E03/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Pending reversals queue, Obligation detail/create, Evaluate outstanding obligations receipt, Risk-release review including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Pending reversals and explicit recovery evaluation, traced to the cited domain owners.
- [ ] Contract fixture set for the listed pending reversals and explicit recovery evaluation success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Pending reversals and explicit recovery evaluation: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Pending reversals queue, Obligation detail/create, Evaluate outstanding obligations receipt, Risk-release review. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Use full eligible original amounts and mandatory evidence; explain that outstanding obligation is separate from float.
3. Render FIFO evaluator without arbitrary amount or obligation selector and without fabricating a top-up.
4. Show POSTED or NO_OP permanent evaluation receipt and current remaining obligations.
5. Keep release-risk-freeze separate with independent reason, zero-outstanding and other lifecycle guards.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Pending reversals queue

| Concern | Contract |
| --- | --- |
| Audience | backoffice: authorized tenant obligation viewer |
| Permission rule | Owner obligation read contract; ledger.create_pending_reversal is additional for creation; debt links require debt_writeoffs.view. |
| API contract | api/05 §3 and §9 pending-reversals create/evaluate; permanent evaluation receipt contract. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- original public entry ref
- full amount
- age
- OUTSTANDING/POSTED/WRITTEN_OFF
- linked outcome

**Actions and interactions**

- Filter outcome/age
- Open permitted obligation
- Open create form only with creation permission

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- FIFO partial-head insufficiency shows NO_OP/stopped obligation rather than partial recovery.
- WRITTEN_OFF is never displayed as POSTED/recovered or included in evaluation.
- Successful debt recovery does not automatically activate or unfreeze the agent.

### Obligation detail

| Concern | Contract |
| --- | --- |
| Audience | backoffice: permitted tenant obligation reader |
| Permission rule | Own-tenant obligation read; original ledger/debt evidence requires separate entitlements; no creation/evaluation/release permission implied. |
| API contract | api/05 §3 and §9 pending-reversals create/evaluate; permanent evaluation receipt contract. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- original entry
- full amount
- age
- OUTSTANDING/POSTED/WRITTEN_OFF
- linked recovery/case
- safe evidence availability

**Actions and interactions**

- Inspect immutable obligation history
- Open permitted original/recovered/write-off link
- Navigate separate authorized workflow

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- FIFO partial-head insufficiency shows NO_OP/stopped obligation rather than partial recovery.
- WRITTEN_OFF is never displayed as POSTED/recovered or included in evaluation.
- Successful debt recovery does not automatically activate or unfreeze the agent.

### Create full PendingReversal

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff holding ledger.create_pending_reversal |
| Permission rule | ledger.create_pending_reversal+MFA and optional owner dual policy; eligible original full amount only. |
| API contract | api/05 §3 and §9 pending-reversals create/evaluate; permanent evaluation receipt contract. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- eligible original entry
- full derived amount
- currency
- evidence/reason
- risk-freeze/obligation consequence
- approval/result

**Actions and interactions**

- Select eligible original entry
- Attach mandatory evidence/reason
- Review obligation/risk-freeze consequence
- Submit governed proposal

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- FIFO partial-head insufficiency shows NO_OP/stopped obligation rather than partial recovery.
- WRITTEN_OFF is never displayed as POSTED/recovered or included in evaluation.
- Successful debt recovery does not automatically activate or unfreeze the agent.

### Evaluate outstanding obligations receipt

| Concern | Contract |
| --- | --- |
| Audience | backoffice: staff holding ledger.reverse and authorized receipt read |
| Permission rule | ledger.reverse+MFA for evaluation initiation on separate review; receipt is read-only. |
| API contract | api/05 §3 and §9 pending-reversals create/evaluate; permanent evaluation receipt contract. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- operation reference
- POSTED/NO_OP
- ordered permitted full recovery items
- stopped obligation ref
- AVAILABLE before/after
- currency
- executed time

**Actions and interactions**

- Refresh original operation result
- Inspect ordered posted items
- Open permitted stopped obligation

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- FIFO partial-head insufficiency shows NO_OP/stopped obligation rather than partial recovery.
- WRITTEN_OFF is never displayed as POSTED/recovered or included in evaluation.
- Successful debt recovery does not automatically activate or unfreeze the agent.

### Risk-release review

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff with explicit risk-release authority |
| Permission rule | agents.release_risk_freeze+MFA and current zero-outstanding/other-restriction guards; debt outcome supplies no authority. |
| API contract | api/05 §3 and §9 pending-reversals create/evaluate; permanent evaluation receipt contract. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- lifecycle
- outstanding obligations
- other restrictions
- separate release reason
- audit notice

**Actions and interactions**

- Inspect all outstanding/restriction facts
- State independent release reason
- Submit permitted risk release

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- FIFO partial-head insufficiency shows NO_OP/stopped obligation rather than partial recovery.
- WRITTEN_OFF is never displayed as POSTED/recovered or included in evaluation.
- Successful debt recovery does not automatically activate or unfreeze the agent.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U3.04-AC01 | FIFO partial-head insufficiency shows NO_OP/stopped obligation rather than partial recovery. | NOT RUN |
| U3.04-AC02 | WRITTEN_OFF is never displayed as POSTED/recovered or included in evaluation. | NOT RUN |
| U3.04-AC03 | Successful debt recovery does not automatically activate or unfreeze the agent. | NOT RUN |
| U3.04-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U3.04-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Pending reversals queue, Obligation detail/create, Evaluate outstanding obligations receipt, Risk-release review to Authorized finance and risk staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: original eligible entry|full obligation amount|OUTSTANDING/POSTED/WRITTEN_OFF|age|evidence|recovered link|DWO link where authorized|AVAILABLE|evaluation outcome and stopped obligation. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S012](../../../reference/source-guides/api-05.md) | 9. Debt resolution and transfer corrections (CHG-0007) | section-level |
| [SRC072-S013](../../../reference/source-guides/frontend-03.md) | 6B. Debt Write-offs workbench (CHG-0007) | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
