# U8.07 — Transfer policy and full correction workbench

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Specify policy governance and exact full countertransfer approval.

Parent stage: [U8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8](../../../engineering/E08/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Transfer policies, Risk-recipient exception approval, Staff correction draft/review including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Transfer policy and full correction workbench, traced to the cited domain owners.
- [ ] Contract fixture set for the listed transfer policy and full correction workbench success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Transfer policy and full correction workbench: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Transfer policies, Risk-recipient exception approval, Staff correction draft/review. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Require explicit limits with min≤max≤daily cap; risk-recipient opt-in requires distinct checker also holding agents.risk_freeze.
3. Correction derives full amount and original reverse direction; no partial, sibling/arbitrary reverse, generic leg reversal or correction-of-correction.
4. Show insufficient source AVAILABLE or OUTSTANDING debt as refusal leaving APPROVED reviewable with no partial clawback.
5. Recheck tenant/platform/either-party stop and changed receiving-parent recovery impact; feature OFF alone does not remove authorized correction.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Transfer policies

| Concern | Contract |
| --- | --- |
| Audience | backoffice: authorized tenant feature/policy staff |
| Permission rule | settings.features.edit+MFA; risk-recipient exception needs additional distinct risk checker. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- min/max/daily amount/daily count
- tenant currency
- risk-recipient default false
- configuration version
- effective state

**Actions and interactions**

- Review explicit limits
- Propose immutable policy version
- Submit/retire as owner allows
- Open risk exception approval

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Wrong-child 5,000 correction with only 2,000 AVAILABLE moves nothing.
- Emergency stop on either party blocks correction and retains retryable case.
- Duplicate checker yields one full correction, and original outbound cap is not refunded.

### Risk-recipient exception approval

| Concern | Contract |
| --- | --- |
| Audience | backoffice: maker and distinct risk-authorized checker |
| Permission rule | settings.features.edit+MFA; TRANSFER_POLICY_APPROVE checker additionally agents.risk_freeze; no normal transfer permission implied. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- policy version
- explicit limits
- risk-recipient exception consequence
- maker/checker
- evidence
- approval state

**Actions and interactions**

- Review exception policy/evidence
- Approve/reject as distinct eligible checker

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Wrong-child 5,000 correction with only 2,000 AVAILABLE moves nothing.
- Emergency stop on either party blocks correction and retains retryable case.
- Duplicate checker yields one full correction, and original outbound cap is not refunded.

### Staff correction draft/review

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant maker/distinct checker with float_transfers.correct |
| Permission rule | float_transfers.correct+MFA+mandatory dual; whole original transfer only; no arbitrary normal parent transfer. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- original FT
- derived swapped parties/full amount
- reason/evidence
- source AVAILABLE/outstanding restriction
- recipient recovery consequence
- applicable stops
- approval/correction state

**Actions and interactions**

- Propose full linked countertransfer
- Submit exact approval
- Approve/reject as distinct checker
- Retry/withdraw eligible approved correction

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Wrong-child 5,000 correction with only 2,000 AVAILABLE moves nothing.
- Emergency stop on either party blocks correction and retains retryable case.
- Duplicate checker yields one full correction, and original outbound cap is not refunded.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U8.07-AC01 | Wrong-child 5,000 correction with only 2,000 AVAILABLE moves nothing. | NOT RUN |
| U8.07-AC02 | Emergency stop on either party blocks correction and retains retryable case. | NOT RUN |
| U8.07-AC03 | Duplicate checker yields one full correction, and original outbound cap is not refunded. | NOT RUN |
| U8.07-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U8.07-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Transfer policies, Risk-recipient exception approval, Staff correction draft/review to Authorized tenant policy, risk and correction makers/checkers; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: explicit min/max/daily amount/count limits|policy version|risk-recipient default false|original FT|full original amount|swapped parties from server|evidence/reason|availability/recovery preview|approval status. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| domains/09 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-09.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../../reference/source-guides/domains-23.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S012](../../../reference/source-guides/api-05.md) | 9. Debt resolution and transfer corrections (CHG-0007) | section-level |
| [SRC011-S013](../../../reference/source-guides/api-05.md) | 9.1 Manual statement correction | section-level |
| [SRC071-S016](../../../reference/source-guides/frontend-02.md) | 6B. Parent-to-sub-agent float transfers (CHG-0007) | section-level |
| [SRC071-S017](../../../reference/source-guides/frontend-02.md) | 6C. Day limits and statements (CHG-0007) | section-level |
| [SRC072-S014](../../../reference/source-guides/frontend-03.md) | 6C. Float Transfers workbench (CHG-0007) | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
