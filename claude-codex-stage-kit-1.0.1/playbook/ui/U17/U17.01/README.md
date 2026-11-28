# U17.01 — Certification status and evidence checklist

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Make exact adapter/version/environment readiness reviewable.

Parent stage: [U17](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E17](../../../engineering/E17/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Adapter certification checklist, Evidence comparison and status including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Certification status and evidence checklist, traced to the cited domain owners.
- [ ] Contract fixture set for the listed certification status and evidence checklist success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Certification status and evidence checklist: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Adapter certification checklist, Evidence comparison and status. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Map each provider contract scenario to exact supported withdrawal mode, callback acknowledgment and lookup visibility.
3. Show unconfirmed capability as pending/unsupported with no certification checkmark.
4. Separate FakeProvider harness evidence from real sandbox runs and production enablement.
5. Keep Paydrom owner documentation gate visible and block implementation assumptions from inferred UI behavior.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Adapter certification checklist

| Concern | Contract |
| --- | --- |
| Audience | Authorized SaaS integration and certification staff |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- provider adapter/version
- environment
- capability row
- written evidence/version
- test scenario/build/result
- open discrepancy
- certification status

**Actions and interactions**

- Attach permitted evidence
- Inspect scenario result
- Compare declaration
- Approve only documented readiness

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Missing provider-written finality behavior prevents supported badge.
- A newer adapter version does not inherit old certificate without applicable evidence.
- Sandbox pass cannot silently activate production integration.

### Evidence comparison and status

| Concern | Contract |
| --- | --- |
| Audience | Authorized SaaS integration and certification staff |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- provider adapter/version
- environment
- capability row
- written evidence/version
- test scenario/build/result
- open discrepancy
- certification status

**Actions and interactions**

- Attach permitted evidence
- Inspect scenario result
- Compare declaration
- Approve only documented readiness

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Missing provider-written finality behavior prevents supported badge.
- A newer adapter version does not inherit old certificate without applicable evidence.
- Sandbox pass cannot silently activate production integration.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U17.01-AC01 | Missing provider-written finality behavior prevents supported badge. | NOT RUN |
| U17.01-AC02 | A newer adapter version does not inherit old certificate without applicable evidence. | NOT RUN |
| U17.01-AC03 | Sandbox pass cannot silently activate production integration. | NOT RUN |
| U17.01-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U17.01-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Adapter certification checklist, Evidence comparison and status to Authorized SaaS integration and certification staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: provider adapter/version|environment|capability row|written evidence/version|test scenario/build/result|open discrepancy|certification status. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

## Boundary and prohibited shortcuts

Harness/checklist design may proceed. Real Paydrom adapter behavior and enabled UI require written provider documentation and accepted sandbox certification; no invented capability or live certification claim.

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
| docs-external/partners/05 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/partners/05-PAYDROM-PARTNER-BRIEF.md) · [Section guide](../../../reference/source-guides/docs-external-partners-05.md) |
| docs-external/partners/06 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/partners/06-PAYDROM-QUESTION-LETTER.md) · [Section guide](../../../reference/source-guides/docs-external-partners-06.md) |
| docs-external/integration/04 | 1.1.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-04.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S203](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 27. Paydrom / PSP Integration Strategy | section-level |
| [SRC139-S243](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31. API / Developer Portal | section-level |
| [SRC139-S245](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31.2 Sandbox scenarios | section-level |
| [SRC139-S364](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 44. Definition of Done — Provider Adapter | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
