# U0.03 — Four app shells and shared package boundaries

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Prepare independent React+TypeScript apps with strict credential and deployment separation.

Parent stage: [U0](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E0](../../../engineering/E00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Agent shell, Tenant backoffice shell, SaaS admin shell, Checkout shell including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Four app shells and shared package boundaries, traced to the cited domain owners.
- [ ] Contract fixture set for the listed four app shells and shared package boundaries success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Four app shells and shared package boundaries: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Agent shell, Tenant backoffice shell, SaaS admin shell, Checkout shell. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Specify apps/agent-portal, backoffice, saas-admin and iframe-checkout plus the four shared packages.
3. Keep checkout free of staff/agent auth code, dashboard dependencies and service workers; set a measurable bundle budget via the owning performance policy.
4. Specify independent hostnames/CSP, versioned static assets and retention of checkout assets for the lifetime of sessions started on earlier releases.
5. Set lint boundaries, generated client access, lockfile and dependency scans; document approved tooling versions as an E0 decision.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Agent shell

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: own authenticated agent |
| Permission rule | Only this application's realm/session projection; navigation exposes only explicitly permitted destinations. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- application and environment
- own identity/tenant branding where entitled
- permitted navigation
- safe build/update status
- support entry

**Actions and interactions**

- Navigate own permitted destinations
- Open permitted support
- Refresh own bootstrap

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Build/import graph proves no cross-app runtime or credential import.
- A backoffice build change leaves checkout artifact independent.
- Old-session fixtures can finish while a new checkout asset version exists.

### Tenant backoffice shell

| Concern | Contract |
| --- | --- |
| Audience | backoffice: authenticated tenant staff |
| Permission rule | Only this application's realm/session projection; navigation exposes only explicitly permitted destinations. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- application and environment
- own identity/tenant branding where entitled
- permitted navigation
- safe build/update status
- support entry

**Actions and interactions**

- Navigate own permitted destinations
- Open permitted support
- Refresh own bootstrap

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Build/import graph proves no cross-app runtime or credential import.
- A backoffice build change leaves checkout artifact independent.
- Old-session fixtures can finish while a new checkout asset version exists.

### SaaS admin shell

| Concern | Contract |
| --- | --- |
| Audience | saas-admin: authenticated SaaS staff |
| Permission rule | Only this application's realm/session projection; navigation exposes only explicitly permitted destinations. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- application and environment
- own identity/tenant branding where entitled
- permitted navigation
- safe build/update status
- support entry

**Actions and interactions**

- Navigate own permitted destinations
- Open permitted support
- Refresh own bootstrap

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Build/import graph proves no cross-app runtime or credential import.
- A backoffice build change leaves checkout artifact independent.
- Old-session fixtures can finish while a new checkout asset version exists.

### Checkout shell

| Concern | Contract |
| --- | --- |
| Audience | iframe-checkout: player bound to authorized session |
| Permission rule | Only this application's realm/session projection; navigation exposes only explicitly permitted destinations. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- application and environment
- own identity/tenant branding where entitled
- permitted navigation
- safe build/update status
- support entry

**Actions and interactions**

- Navigate own permitted destinations
- Open permitted support
- Refresh own bootstrap

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Build/import graph proves no cross-app runtime or credential import.
- A backoffice build change leaves checkout artifact independent.
- Old-session fixtures can finish while a new checkout asset version exists.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U0.03-AC01 | Build/import graph proves no cross-app runtime or credential import. | NOT RUN |
| U0.03-AC02 | A backoffice build change leaves checkout artifact independent. | NOT RUN |
| U0.03-AC03 | Old-session fixtures can finish while a new checkout asset version exists. | NOT RUN |
| U0.03-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U0.03-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Agent shell, Tenant backoffice shell, SaaS admin shell, Checkout shell to Frontend architecture and build engineers; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: app identifier and environment|tenant identity where scoped|navigation|session realm|build version|asset retention compatibility|bundle budgets|support entry. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

## Boundary and prohibited shortcuts

Scaffolding and design only until E0 contracts/build checks are implemented. Selecting tooling does not authorize changing the specified four-app architecture. U0 upload/asset components and authenticated action examples use labeled contract fixtures only. Live authenticated reads/mutations require E2 authority, and live uploads/previews/downloads require the E2 Files package; the early design/build scaffold does not authorize these integrations.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/01 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/frontend-01.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/frontend-08.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |
| frontend/10 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) · [Section guide](../../../reference/source-guides/frontend-10.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../../reference/source-guides/implementation-03.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| infrastructure/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) · [Section guide](../../../reference/source-guides/infrastructure-02.md) |
| infrastructure/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) · [Section guide](../../../reference/source-guides/infrastructure-11.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC071-S005](../../../reference/source-guides/frontend-02.md) | 2. Global chrome | section-level |
| [SRC072-S005](../../../reference/source-guides/frontend-03.md) | 2. Global chrome | section-level |
| [SRC073-S006](../../../reference/source-guides/frontend-04.md) | 3. Separation rules (normative) | section-level |
| [SRC139-S214](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29. Technology, Laravel, and Laravel Cloud Standards | section-level |
| [SRC139-S215](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.1 Locked technology direction | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
