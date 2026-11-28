# U9.06 — Withdrawal cancel, terminal and session resume

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Handle cancel races and funds return through server finality.

Parent stage: [U9](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E9](../../../engineering/E09/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Player cancel confirmation, Cancellation pending, Confirmed withdrawal, Cancelled withdrawal, Resume/status-view interstitial including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Withdrawal cancel, terminal and session resume, traced to the cited domain owners.
- [ ] Contract fixture set for the listed withdrawal cancel, terminal and session resume success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Withdrawal cancel, terminal and session resume: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Player cancel confirmation, Cancellation pending, Confirmed withdrawal, Cancelled withdrawal, Resume/status-view interstitial. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Render cancel solely from cancellable:true and confirm forthcoming balance release; never infer legality from broad Processing status.
3. INVALID_STATE_TRANSITION says being processed; LIMIT_EXCEEDED uses server reset; FEATURE_DISABLED removes control/refetches.
4. Only terminal proven release shows funds-return assurance; distinguish player_cancelled/provider_cancelled/category-safe other reasons.
5. Follow domains/18 for ended sessions: obtain fresh authorized session or tenant UI; public ref alone never authenticates status.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Player cancel confirmation

| Concern | Contract |
| --- | --- |
| Audience | iframe-checkout: player bound to the authenticated creating session |
| Permission rule | api/06 session-only scope and domains/18 origin/lifetime policy. No staff/agent commands; new attempt requires new authorized session. |
| API contract | api/06 cancel/poll/support routes. domains/18 §2 controls session expiry over frontend/05 §5 ambiguous public-ref wording. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD ref
- cancel consequence
- current player-safe eligibility
- limit/reset errors

**Actions and interactions**

- Review release consequence
- Cancel only while projection allows
- Return to processing

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cancel/start-processing race shows one authoritative winner with safe copy.
- Provider-release pending cannot render funds already returned.
- Session end rejects public-ref-only status fallback and retains no sensitive client draft.

### Cancellation pending

| Concern | Contract |
| --- | --- |
| Audience | iframe-checkout: player bound to the authenticated creating session |
| Permission rule | api/06 session-only scope and domains/18 origin/lifetime policy. No staff/agent commands; new attempt requires new authorized session. |
| API contract | api/06 cancel/poll/support routes. domains/18 §2 controls session expiry over frontend/05 §5 ambiguous public-ref wording. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- cancellation-in-progress state
- WD ref
- no funds-returned assurance before finality

**Actions and interactions**

- Poll release finality
- Open support

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cancel/start-processing race shows one authoritative winner with safe copy.
- Provider-release pending cannot render funds already returned.
- Session end rejects public-ref-only status fallback and retains no sensitive client draft.

### Confirmed withdrawal

| Concern | Contract |
| --- | --- |
| Audience | iframe-checkout: player bound to the authenticated creating session |
| Permission rule | api/06 session-only scope and domains/18 origin/lifetime policy. No staff/agent commands; new attempt requires new authorized session. |
| API contract | api/06 cancel/poll/support routes. domains/18 §2 controls session expiry over frontend/05 §5 ambiguous public-ref wording. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- confirmed payout state
- masked destination echo
- WD ref

**Actions and interactions**

- Return to tenant site
- Open support

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cancel/start-processing race shows one authoritative winner with safe copy.
- Provider-release pending cannot render funds already returned.
- Session end rejects public-ref-only status fallback and retains no sensitive client draft.

### Cancelled withdrawal

| Concern | Contract |
| --- | --- |
| Audience | iframe-checkout: player bound to the authenticated creating session |
| Permission rule | api/06 session-only scope and domains/18 origin/lifetime policy. No staff/agent commands; new attempt requires new authorized session. |
| API contract | api/06 cancel/poll/support routes. domains/18 §2 controls session expiry over frontend/05 §5 ambiguous public-ref wording. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- player-safe category reason
- proven funds-return result
- WD ref

**Actions and interactions**

- Return to site
- Start new attempt only through fresh authorized session
- Open support

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cancel/start-processing race shows one authoritative winner with safe copy.
- Provider-release pending cannot render funds already returned.
- Session end rejects public-ref-only status fallback and retains no sensitive client draft.

### Resume/status-view interstitial

| Concern | Contract |
| --- | --- |
| Audience | iframe-checkout: player bound to the authenticated creating session |
| Permission rule | api/06 session-only scope and domains/18 origin/lifetime policy. No staff/agent commands; new attempt requires new authorized session. |
| API contract | api/06 cancel/poll/support routes. domains/18 §2 controls session expiry over frontend/05 §5 ambiguous public-ref wording. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- safe session/resume status
- bound player-visible outcome
- support guidance

**Actions and interactions**

- Refetch within valid session
- Obtain fresh authorized status session or tenant UI after session end

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cancel/start-processing race shows one authoritative winner with safe copy.
- Provider-release pending cannot render funds already returned.
- Session end rejects public-ref-only status fallback and retains no sensitive client draft.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U9.06-AC01 | Cancel/start-processing race shows one authoritative winner with safe copy. | NOT RUN |
| U9.06-AC02 | Provider-release pending cannot render funds already returned. | NOT RUN |
| U9.06-AC03 | Session end rejects public-ref-only status fallback and retains no sensitive client draft. | NOT RUN |
| U9.06-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U9.06-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Player cancel confirmation, Cancellation pending, Confirmed withdrawal, Cancelled withdrawal, Resume/status-view interstitial to Session-bound withdrawal player; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: server cancellable flag|resource version held internally|safe cancel reason key|release pending/final state|masked destination echo|session lifetime|support ref. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| frontend/05 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md) · [Section guide](../../../reference/source-guides/frontend-05.md) |
| domains/18 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/18-IFRAME.md) · [Section guide](../../../reference/source-guides/domains-18.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| security/07 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md) · [Section guide](../../../reference/source-guides/security-07.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../../reference/source-guides/frontend-07.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |
| frontend/10 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) · [Section guide](../../../reference/source-guides/frontend-10.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../../reference/source-guides/domains-27.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../../reference/source-guides/domains-25.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S207](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28. Iframe Checkout Flow | section-level |
| [SRC139-S210](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28.3 Withdrawal iframe | section-level |
| [SRC139-S212](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28.5 Resume behavior | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
