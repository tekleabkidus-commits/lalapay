# U3.03 — Staff top-up, deduction, adjustment and reversal console

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Frame staff financial operations as explicit evidence-backed intents.

Parent stage: [U3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3](../../../engineering/E03/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Float management operation forms, Operation receipt including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Staff top-up, deduction, adjustment and reversal console, traced to the cited domain owners.
- [ ] Contract fixture set for the listed staff top-up, deduction, adjustment and reversal console success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Staff top-up, deduction, adjustment and reversal console: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Float management operation forms, Operation receipt. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Use domains/05 per-type required field sets and distinguish top-up/deduction from adjustment and full reversal.
3. Eligible original-entry picker excludes unsupported reversal targets including transfer legs, reversals and already resolved obligations.
4. Show insufficiency and optional threshold-driven dual approval without arbitrary balance overwrite or automatic partial deduction.
5. After uncertain response inspect original operation receipt before same-intent retry; expose committed balance only from authoritative result.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Staff top-up form

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff holding agents.topup_balance |
| Permission rule | agents.topup_balance+MFA; configured threshold may require distinct dual approval. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- amount/currency
- bank reference
- reason/evidence
- server before/after consequence
- approval or committed result

**Actions and interactions**

- Enter externally evidenced top-up
- Review server credit/obligation consequence
- Submit exact intent

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Insufficient AVAILABLE refuses full deduction with no balance success.
- Full eligible reversal links one original; partial or reverse-reversal affordances do not exist.
- 202 approval and ambiguous response show pending/checking states, never a completed top-up.

### Staff deduction form

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff holding agents.deduct_balance |
| Permission rule | agents.deduct_balance+MFA; AVAILABLE guard and configured dual threshold; no cash-out bank automation. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- amount/currency
- bank reference
- reason/evidence
- AVAILABLE impact
- approval/execution outcome

**Actions and interactions**

- Enter authorized full deduction
- Review AVAILABLE consequence
- Submit exact intent

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Insufficient AVAILABLE refuses full deduction with no balance success.
- Full eligible reversal links one original; partial or reverse-reversal affordances do not exist.
- 202 approval and ambiguous response show pending/checking states, never a completed top-up.

### Staff adjustment form

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff holding ledger.adjust |
| Permission rule | ledger.adjust+MFA and configured dual governance; evidence required; debit AVAILABLE check. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- credit/debit adjustment kind
- amount/currency
- reason/evidence
- server impact
- approval/execution outcome

**Actions and interactions**

- Choose authorized adjustment direction
- Enter amount/evidence
- Review consequence
- Submit exact intent

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Insufficient AVAILABLE refuses full deduction with no balance success.
- Full eligible reversal links one original; partial or reverse-reversal affordances do not exist.
- 202 approval and ambiguous response show pending/checking states, never a completed top-up.

### Staff full reversal form

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff holding ledger.reverse |
| Permission rule | ledger.reverse+MFA and applicable dual policy; full eligible original entry only; transfer legs/reversals/ineligible resolved original excluded. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- original public ledger ref
- full derived amount/currency
- eligibility explanation
- AVAILABLE/obligation consequence
- reason/evidence
- approval/execution result

**Actions and interactions**

- Select eligible original entry
- Review full opposite-direction consequence
- Attach evidence/reason
- Submit governed reversal

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Insufficient AVAILABLE refuses full deduction with no balance success.
- Full eligible reversal links one original; partial or reverse-reversal affordances do not exist.
- 202 approval and ambiguous response show pending/checking states, never a completed top-up.

### Operation receipt

| Concern | Contract |
| --- | --- |
| Audience | backoffice: authorized tenant finance viewer of operation |
| Permission rule | Same owning operation/read entitlements; receipt has no posting, cancel or edit action. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- operation public ref
- kind
- amount/currency
- committed or unresolved outcome
- reason
- actor
- ledger link
- authorized balance readback

**Actions and interactions**

- Refresh uncertain outcome
- Open linked immutable entry
- Return to permitted console

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Insufficient AVAILABLE refuses full deduction with no balance success.
- Full eligible reversal links one original; partial or reverse-reversal affordances do not exist.
- 202 approval and ambiguous response show pending/checking states, never a completed top-up.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U3.03-AC01 | Insufficient AVAILABLE refuses full deduction with no balance success. | NOT RUN |
| U3.03-AC02 | Full eligible reversal links one original; partial or reverse-reversal affordances do not exist. | NOT RUN |
| U3.03-AC03 | 202 approval and ambiguous response show pending/checking states, never a completed top-up. | NOT RUN |
| U3.03-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U3.03-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Float management operation forms, Operation receipt to Authorized tenant finance staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: agent identity|operation kind|amount as unchanged decimal string|reason|bank reference|evidence refs|server before/after impact|eligible original entry|MFA and approval state. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| security/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) · [Section guide](../../../reference/source-guides/security-05.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S053](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8. Agent Digital Float | section-level |
| [SRC139-S057](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.4 Top-up / deduction | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
