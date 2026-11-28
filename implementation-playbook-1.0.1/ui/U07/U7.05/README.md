# U7.05 — Frozen review and three dual-controlled exits

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Design one evidence workspace with exactly three governed decisions.

Parent stage: [U7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7](../../../engineering/E07/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Frozen queue, Frozen evidence workspace, Verified PAID, Verified UNPAID redirect, Verified UNPAID cancel including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Frozen review and three dual-controlled exits, traced to the cited domain owners.
- [ ] Contract fixture set for the listed frozen review and three dual-controlled exits success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Frozen review and three dual-controlled exits: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Frozen queue, Frozen evidence workspace, Verified PAID, Verified UNPAID redirect, Verified UNPAID cancel. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Build dedicated aging queue and permissioned evidence workspace without an arbitrary fourth exit.
3. PAID requires payout reference and explains agent credit at provider finality; duplicate reference leaves case frozen and displays rejected unexecuted approval.
4. UNPAID redirect explains excluding every prior assignee; UNPAID cancel explains return only after release finality.
5. Apply mandatory MFA and two distinct approvers with severe confirmation for every amount.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Frozen queue

| Concern | Contract |
| --- | --- |
| Audience | backoffice: authorized frozen-case viewer |
| Permission rule | Own-tenant frozen read; separate per-exit permission for proposal/checking. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD reference
- amount
- agent
- frozen age
- P2/P1 escalation
- safe case summary

**Actions and interactions**

- Filter frozen cases
- Open permitted evidence workspace
- Refresh

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- All three exits demand different valid checker and immutable evidence.
- Duplicate paid reference leaves frozen case and no financial success.
- Generic failed approval state is not invented; exact server REJECTED settlement is rendered.

### Frozen evidence workspace

| Concern | Contract |
| --- | --- |
| Audience | backoffice: authorized tenant frozen-case investigator |
| Permission rule | Own-tenant sensitive evidence grants; each resolve_frozen_* action separately authorized. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD/case reference
- amount/agent
- timeline
- frozen age
- proof access status
- reason/evidence
- existing approval state

**Actions and interactions**

- Inspect authorized evidence
- Append permitted notes/evidence
- Open one permitted exit proposal

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- All three exits demand different valid checker and immutable evidence.
- Duplicate paid reference leaves frozen case and no financial success.
- Generic failed approval state is not invented; exact server REJECTED settlement is rendered.

### Verified PAID

| Concern | Contract |
| --- | --- |
| Audience | backoffice: maker or separate checker for this exact frozen exit |
| Permission rule | withdrawals.resolve_frozen_paid + MFA and mandatory two distinct eligible approvers; no fourth exit. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD/case reference
- amount/agent
- mandatory reason/evidence
- maker/checker
- approval state
- actual payout reference
- duplicate-ref warning
- agent credit at provider-finality consequence

**Actions and interactions**

- Review actual payout reference/evidence
- Propose verified-paid exact payload
- Approve/reject only as distinct entitled checker

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- All three exits demand different valid checker and immutable evidence.
- Duplicate paid reference leaves frozen case and no financial success.
- Generic failed approval state is not invented; exact server REJECTED settlement is rendered.

### Verified UNPAID redirect

| Concern | Contract |
| --- | --- |
| Audience | backoffice: maker or separate checker for this exact frozen exit |
| Permission rule | withdrawals.resolve_frozen_unpaid_redirect + MFA and mandatory two distinct eligible approvers; no fourth exit. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD/case reference
- amount/agent
- mandatory reason/evidence
- maker/checker
- approval state
- unpaid evidence
- all-prior-assignees-excluded consequence

**Actions and interactions**

- Review unpaid evidence
- Propose full redirect
- Approve/reject only as distinct entitled checker

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- All three exits demand different valid checker and immutable evidence.
- Duplicate paid reference leaves frozen case and no financial success.
- Generic failed approval state is not invented; exact server REJECTED settlement is rendered.

### Verified UNPAID cancel

| Concern | Contract |
| --- | --- |
| Audience | backoffice: maker or separate checker for this exact frozen exit |
| Permission rule | withdrawals.resolve_frozen_unpaid_cancel + MFA and mandatory two distinct eligible approvers; no fourth exit. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD/case reference
- amount/agent
- mandatory reason/evidence
- maker/checker
- approval state
- unpaid evidence
- funds returned only after provider-release-finality consequence

**Actions and interactions**

- Review unpaid evidence
- Propose cancel
- Approve/reject only as distinct entitled checker

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- All three exits demand different valid checker and immutable evidence.
- Duplicate paid reference leaves frozen case and no financial success.
- Generic failed approval state is not invented; exact server REJECTED settlement is rendered.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U7.05-AC01 | All three exits demand different valid checker and immutable evidence. | NOT RUN |
| U7.05-AC02 | Duplicate paid reference leaves frozen case and no financial success. | NOT RUN |
| U7.05-AC03 | Generic failed approval state is not invented; exact server REJECTED settlement is rendered. | NOT RUN |
| U7.05-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U7.05-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Frozen queue, Frozen evidence workspace, Verified PAID, Verified UNPAID redirect, Verified UNPAID cancel to Authorized tenant risk/finance makers and distinct checkers; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: freeze age and P2/P1 escalation|amount/agent|timeline|claim/evidence|mandatory reason|paid payout reference|exact verdict|maker/checker|approval state. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S008](../../../reference/source-guides/api-05.md) | 5. Worked example — `POST /withdrawals/{ref}/frozen/resolve` (verdict PAID) | section-level |
| [SRC072-S007](../../../reference/source-guides/frontend-03.md) | 4. FROZEN_FOR_REVIEW exit flows (normative dialog contracts) | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S134](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.15 FROZEN_FOR_REVIEW — Authoritative V4 | section-level |
| [SRC139-S135](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Entry | section-level |
| [SRC139-S136](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | During freeze | section-level |
| [SRC139-S137](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Exits | section-level |
| [SRC139-S138](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED PAID | section-level |
| [SRC139-S139](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED UNPAID → REDIRECT | section-level |
| [SRC139-S140](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED UNPAID → CANCEL | section-level |
| [SRC139-S141](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Performance | section-level |
| [SRC139-S404](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.25 FROZEN_FOR_REVIEW | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
