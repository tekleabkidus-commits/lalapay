# U13.02 — Risk cases, rules and approved consequences

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Support append-only investigation and narrowly governed decisions.

Parent stage: [U13](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E13](../../../engineering/E13/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Risk evidence case, Rule and threshold configuration, Case confirm/dismiss including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Risk cases, rules and approved consequences, traced to the cited domain owners.
- [ ] Contract fixture set for the listed risk cases, rules and approved consequences success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Risk cases, rules and approved consequences: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Risk evidence case, Rule and threshold configuration, Case confirm/dismiss. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Preserve evidence chronology and distinguish machine signal from staff judgment.
3. Rules/thresholds use versioned audited edits, sample/baseline context and canonical permissions.
4. Risk workflows offer only source-sanctioned BLOCKED/RISK_FROZEN outcomes; no auto-credit/reverse or historical rank rewrite.
5. Explain reviewed S10/S13 weight damping separately from financial/lifecycle controls; automated workflow configuration requires individually approved owner contract.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Risk evidence case

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff with the exact risk case view/edit grants |
| Permission rule | fraud.<page>.view and owner case permissions; evidence reads separately authorized; no rule edit or financial authority implied. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- case ref
- OPEN/REVIEWING/CONFIRMED/DISMISSED
- assignee
- signals/window
- safe evidence
- notes
- age

**Actions and interactions**

- Inspect evidence
- Assign case if authorized
- Append permitted notes
- Open own governed decision form

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Dismiss requires reason and leaves original signal/history visible.
- Forbidden lifecycle or ledger outcome has no route/action from risk case.
- Rule version change does not rewrite old evidence or published ranking.

### Rule and threshold configuration

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant fraud rule/threshold editor |
| Permission rule | fraud.rules.view/edit and fraud.thresholds.edit per exact operation; independent lifecycle/ledger commands absent. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- rule ID
- calculation/source window
- threshold/baseline/sample floor
- version
- permitted reversible consequence configuration

**Actions and interactions**

- Review versioned rule
- Edit permitted threshold/configuration
- Save audited version

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Dismiss requires reason and leaves original signal/history visible.
- Forbidden lifecycle or ledger outcome has no route/action from risk case.
- Rule version change does not rewrite old evidence or published ranking.

### Case confirm/dismiss

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff authorized to decide this risk case |
| Permission rule | Exact fraud case decision permission from ratified api/05; no automatic monetary correction; lifecycle owner permission independently required. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- case/ref
- evidence summary
- decision/reason
- current case status
- safe permitted consequence handoff

**Actions and interactions**

- Record evidence-based confirm/dismiss reason
- Submit case decision
- Open separately permitted owner consequence

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Dismiss requires reason and leaves original signal/history visible.
- Forbidden lifecycle or ledger outcome has no route/action from risk case.
- Rule version change does not rewrite old evidence or published ranking.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U13.02-AC01 | Dismiss requires reason and leaves original signal/history visible. | NOT RUN |
| U13.02-AC02 | Forbidden lifecycle or ledger outcome has no route/action from risk case. | NOT RUN |
| U13.02-AC03 | Rule version change does not rewrite old evidence or published ranking. | NOT RUN |
| U13.02-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U13.02-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Risk evidence case, Rule and threshold configuration, Case confirm/dismiss to Authorized tenant risk rule/case staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: OPEN/REVIEWING/CONFIRMED/DISMISSED|assignee|evidence and immutable notes|reason|rule/config version|SLA age|reviewed consequence. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| domains/15 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/15-FRAUD-RISK.md) · [Section guide](../../../reference/source-guides/domains-15.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../../reference/source-guides/domains-25.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S175](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22. Fraud & Risk Center | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
