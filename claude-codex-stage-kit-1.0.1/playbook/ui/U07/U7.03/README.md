# U7.03 — Withdrawal reason administration and protected set

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Keep action, impact and historic snapshots separate.

Parent stage: [U7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7](../../../engineering/E07/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Withdrawal reason table, Create/edit reason, Reorder reasons, SaaS protected reason templates including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Withdrawal reason administration and protected set, traced to the cited domain owners.
- [ ] Contract fixture set for the listed withdrawal reason administration and protected set success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Withdrawal reason administration and protected set: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Withdrawal reason table, Create/edit reason, Reorder reasons, SaaS protected reason templates. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Render all eight protected reasons: five in domains/11 §7 plus HOLD_HORIZON_SYSTEM, PLAYER_CANCELLED_SYSTEM and PROVIDER_HOLD_REVOKED_SYSTEM addenda. Apply each exact actor-selection rule and locked action; player-only cancel is not agent/staff selectable.
3. Version action/impact changes and explain that old assignments retain reason snapshots.
4. Keep text-only protected template mutation in SaaS ownership and tenant text customization within owner rules.
5. Reorder changes sort only and cannot modify action, impact or historical classification.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Withdrawal reason table

| Concern | Contract |
| --- | --- |
| Audience | backoffice: staff holding withdrawal_reasons.view |
| Permission rule | withdrawal_reasons.view; each edit/reorder/activate action needs its own canonical permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- code/label/category
- action
- impact
- active
- public configuration version
- sort order
- protected lock

**Actions and interactions**

- Inspect all eight protected and tenant reasons
- Open separately permitted editor
- Open permitted reorder

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Protected action cannot be edited through form, keyboard or client payload.
- System player/provider cancel reasons never appear as agent-selectable issue options.
- Reorder preserves action/impact versions and historical reason labels.

### Create/edit reason

| Concern | Contract |
| --- | --- |
| Audience | backoffice: authorized tenant reason editor |
| Permission rule | withdrawal_reasons.create/edit; action/performance edits additionally configure_action/configure_performance_impact+MFA. Protected action undeletable/locked; exact owner limits apply. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- code
- label/translation
- category/action/impact with protected locks
- active
- configuration version
- change effect on future uses

**Actions and interactions**

- Edit permitted text or nonprotected policy field
- Review future-use impact
- Submit versioned edit

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Protected action cannot be edited through form, keyboard or client payload.
- System player/provider cancel reasons never appear as agent-selectable issue options.
- Reorder preserves action/impact versions and historical reason labels.

### Reorder reasons

| Concern | Contract |
| --- | --- |
| Audience | backoffice: staff holding withdrawal_reasons.reorder |
| Permission rule | withdrawal_reasons.reorder; no action/impact mutation. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- code/label
- sort order
- protected marker
- sort-only notice

**Actions and interactions**

- Reorder display list with keyboard or drag equivalent
- Save sort-only change

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Protected action cannot be edited through form, keyboard or client payload.
- System player/provider cancel reasons never appear as agent-selectable issue options.
- Reorder preserves action/impact versions and historical reason labels.

### SaaS protected reason templates

| Concern | Contract |
| --- | --- |
| Audience | saas-admin: SaaS protected-reason manager |
| Permission rule | saas.protected_reasons.manage; action fields absent from writable schema. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- all eight protected codes including all domains/11 addenda
- locked action/category/impact as owned
- editable text defaults
- per-tenant seed status

**Actions and interactions**

- Edit permitted template text only
- Inspect per-tenant seeding verification

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Protected action cannot be edited through form, keyboard or client payload.
- System player/provider cancel reasons never appear as agent-selectable issue options.
- Reorder preserves action/impact versions and historical reason labels.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U7.03-AC01 | Protected action cannot be edited through form, keyboard or client payload. | NOT RUN |
| U7.03-AC02 | System player/provider cancel reasons never appear as agent-selectable issue options. | NOT RUN |
| U7.03-AC03 | Reorder preserves action/impact versions and historical reason labels. | NOT RUN |
| U7.03-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U7.03-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Withdrawal reason table, Create/edit reason, Reorder reasons, SaaS protected reason templates to Authorized tenant reason editors and SaaS protected-reason managers; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: code/label/category|CANCEL/REDIRECT action|performance impact|active|version|sort order|protected lock|seed verification. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) · [Section guide](../../../reference/source-guides/domains-11.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../../reference/source-guides/domains-27.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S122](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.3 Name/account matching | section-level |
| [SRC139-S126](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.7 Tenant-configurable withdrawal cancellation/reassignment reasons | section-level |
| [SRC139-S130](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.11 Cancellation reason permissions | section-level |
| [SRC139-S131](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.12 Agent-performance effect of withdrawal reasons | section-level |
| [SRC139-S143](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.17 Withdrawal Reason Versioning and Permanent Codes | section-level |
| [SRC139-S144](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.18 SaaS-Protected Withdrawal Reasons | section-level |
| [SRC139-S323](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.12 Withdrawal account-name mismatch with required deposit/account identity | section-level |
| [SRC139-S372](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 47. Withdrawal Reason Configuration — Detailed Backoffice Requirement | section-level |
| [SRC139-S384](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.5 Cancellation reason controls behavior | section-level |
| [SRC139-S385](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.6 Account-name mismatch | section-level |
| [SRC139-S405](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.26 Permanent Withdrawal Reason Codes | section-level |
| [SRC139-S406](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.27 Protected Safety Reasons | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
