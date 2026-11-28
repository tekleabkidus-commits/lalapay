# U17.02 — Tenant developer sandbox and embed verification

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Give integration teams a complete authorized sandbox journey.

Parent stage: [U17](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E17](../../../engineering/E17/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Sandbox integration checklist, Embed verification results, Session lifecycle test report including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Tenant developer sandbox and embed verification, traced to the cited domain owners.
- [ ] Contract fixture set for the listed tenant developer sandbox and embed verification success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Tenant developer sandbox and embed verification: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Sandbox integration checklist, Embed verification results, Session lifecycle test report. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Verify both directions including no-agent/expired/duplicate/hold-failed/customized/frozen-generic/cancel races.
3. Exercise Safari/iOS, WebView and third-party-cookie-blocked flows with exact-origin ready/resize/state/close.
4. Test session ended/live transaction requires fresh authorized status session or tenant UI and never public-ref fallback.
5. Keep test accounts/evidence synthetic and SANDBOX-classified, excluded from production metrics.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Sandbox integration checklist

| Concern | Contract |
| --- | --- |
| Audience | Tenant developers and authorized integration reviewers |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- SANDBOX credential reference
- origin list
- session policy
- one-session-one-transaction
- public outcomes
- webhook/status parity
- resume result
- browser matrix

**Actions and interactions**

- Run approved sandbox scenario
- Inspect safe result
- Retry with fresh session
- Record evidence

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Hostile parent cannot change session tenant/player/amount or trigger command.
- Consumed/expired/revoked session behaves correctly through reload and new attempt.
- Sandbox traffic inside mixed tenant does not enter production activity counts.

### Embed verification results

| Concern | Contract |
| --- | --- |
| Audience | Tenant developers and authorized integration reviewers |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- SANDBOX credential reference
- origin list
- session policy
- one-session-one-transaction
- public outcomes
- webhook/status parity
- resume result
- browser matrix

**Actions and interactions**

- Run approved sandbox scenario
- Inspect safe result
- Retry with fresh session
- Record evidence

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Hostile parent cannot change session tenant/player/amount or trigger command.
- Consumed/expired/revoked session behaves correctly through reload and new attempt.
- Sandbox traffic inside mixed tenant does not enter production activity counts.

### Session lifecycle test report

| Concern | Contract |
| --- | --- |
| Audience | Tenant developers and authorized integration reviewers |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- SANDBOX credential reference
- origin list
- session policy
- one-session-one-transaction
- public outcomes
- webhook/status parity
- resume result
- browser matrix

**Actions and interactions**

- Run approved sandbox scenario
- Inspect safe result
- Retry with fresh session
- Record evidence

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Hostile parent cannot change session tenant/player/amount or trigger command.
- Consumed/expired/revoked session behaves correctly through reload and new attempt.
- Sandbox traffic inside mixed tenant does not enter production activity counts.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U17.02-AC01 | Hostile parent cannot change session tenant/player/amount or trigger command. | NOT RUN |
| U17.02-AC02 | Consumed/expired/revoked session behaves correctly through reload and new attempt. | NOT RUN |
| U17.02-AC03 | Sandbox traffic inside mixed tenant does not enter production activity counts. | NOT RUN |
| U17.02-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U17.02-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Sandbox integration checklist, Embed verification results, Session lifecycle test report to Tenant developers and authorized integration reviewers; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: SANDBOX credential reference|origin list|session policy|one-session-one-transaction|public outcomes|webhook/status parity|resume result|browser matrix. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| frontend/05 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md) · [Section guide](../../../reference/source-guides/frontend-05.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |
| docs-external/integration/03 | 2.1.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/03-CERTIFICATION-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-03.md) |
| docs-external/integration/13 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/13-IFRAME-EMBEDDING-REFERENCE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-13.md) |
| docs-external/integration/12 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/12-SANDBOX-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-12.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S204](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 27.1 Desired V1 model | section-level |
| [SRC139-S243](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31. API / Developer Portal | section-level |
| [SRC139-S244](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31.1 Integration onboarding wizard | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
