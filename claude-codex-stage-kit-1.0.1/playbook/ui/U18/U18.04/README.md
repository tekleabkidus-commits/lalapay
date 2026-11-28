# U18.04 — Staff and SaaS operational training

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Prepare role-specific response to sensitive operational scenarios.

Parent stage: [U18](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E18](../../../engineering/E18/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Tenant role guide, Finance/risk maker-checker practice, SaaS operator guide, Incident communication reference including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Staff and SaaS operational training, traced to the cited domain owners.
- [ ] Contract fixture set for the listed staff and saas operational training success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Staff and SaaS operational training: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Tenant role guide, Finance/risk maker-checker practice, SaaS operator guide, Incident communication reference. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Teach frozen exit trio, post-payout exceptions, on-behalf evidence, full obligation evaluation, debt write-off/recovery/dispute and transfer full correction.
3. Explain read/export versus sensitive reveal versus mutation permission and no-self/no-single-person dual rules.
4. Teach emergency entry/flight scope, delayed CLOSING, exact historical report basis and no force-final.
5. SaaS guide covers audited aggregates/impersonation, operational versus commercial metrics and real provider evidence gates.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Tenant role guide

| Concern | Contract |
| --- | --- |
| Audience | backoffice training artifact: tenant staff learner for their assigned role |
| Permission rule | Training grants no new permission; all practice uses synthetic own-tenant role fixtures. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- tenant role
- permitted task
- evidence/MFA/dual rules
- refusal/support guidance

**Actions and interactions**

- Read own-role guide
- Practice permitted synthetic scenario

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Each role can complete its permitted scenario and sees explicit denial for forbidden action.
- Training scenario retains old FINAL after correction and distinguishes zero/unavailable.
- No support guide creates a player dispute UI, billing engine or financial mutation side door.

### Finance/risk maker-checker practice

| Concern | Contract |
| --- | --- |
| Audience | Tenant OWN/ADM/FIN/AGM/RSK/SUP/RPT/RO and authorized SaaS roles |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- permission/role
- case scenario
- evidence/MFA/dual requirements
- reason/consequence
- runbook/escalation
- statement revision handling
- metric availability

**Actions and interactions**

- Practice synthetic case
- Review permitted handoff
- Follow source runbook
- Record training completion

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Each role can complete its permitted scenario and sees explicit denial for forbidden action.
- Training scenario retains old FINAL after correction and distinguishes zero/unavailable.
- No support guide creates a player dispute UI, billing engine or financial mutation side door.

### SaaS operator guide

| Concern | Contract |
| --- | --- |
| Audience | saas-admin training artifact: SaaS operator learner |
| Permission rule | Training grants no new SaaS capability or tenant operational authority. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- SaaS capability
- provider evidence gate
- boundary ownership
- audit/impersonation rule

**Actions and interactions**

- Read SaaS guide
- Practice audited aggregate/impersonation sandbox scenario

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Each role can complete its permitted scenario and sees explicit denial for forbidden action.
- Training scenario retains old FINAL after correction and distinguishes zero/unavailable.
- No support guide creates a player dispute UI, billing engine or financial mutation side door.

### Incident communication reference

| Concern | Contract |
| --- | --- |
| Audience | Tenant OWN/ADM/FIN/AGM/RSK/SUP/RPT/RO and authorized SaaS roles |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- permission/role
- case scenario
- evidence/MFA/dual requirements
- reason/consequence
- runbook/escalation
- statement revision handling
- metric availability

**Actions and interactions**

- Practice synthetic case
- Review permitted handoff
- Follow source runbook
- Record training completion

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Each role can complete its permitted scenario and sees explicit denial for forbidden action.
- Training scenario retains old FINAL after correction and distinguishes zero/unavailable.
- No support guide creates a player dispute UI, billing engine or financial mutation side door.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U18.04-AC01 | Each role can complete its permitted scenario and sees explicit denial for forbidden action. | NOT RUN |
| U18.04-AC02 | Training scenario retains old FINAL after correction and distinguishes zero/unavailable. | NOT RUN |
| U18.04-AC03 | No support guide creates a player dispute UI, billing engine or financial mutation side door. | NOT RUN |
| U18.04-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U18.04-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Tenant role guide, Finance/risk maker-checker practice, SaaS operator guide, Incident communication reference to Tenant OWN/ADM/FIN/AGM/RSK/SUP/RPT/RO and authorized SaaS roles; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: permission/role|case scenario|evidence/MFA/dual requirements|reason/consequence|runbook/escalation|statement revision handling|metric availability. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| implementation/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) · [Section guide](../../../reference/source-guides/implementation-06.md) |
| implementation/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md) · [Section guide](../../../reference/source-guides/implementation-07.md) |
| docs-external/tenant/07 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-tenant-07.md) |
| docs-external/tenant/08 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-tenant-08.md) |
| docs-external/agent/10 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/agent/10-AGENT-HANDBOOK.md) · [Section guide](../../../reference/source-guides/docs-external-agent-10.md) |
| docs-external/tenant/16 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md) · [Section guide](../../../reference/source-guides/docs-external-tenant-16.md) |
| operations/04 | 1.2.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/04-RUNBOOKS.md) · [Section guide](../../../reference/source-guides/operations-04.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |


## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
