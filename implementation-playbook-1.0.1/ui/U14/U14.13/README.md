# U14.13 — SaaS commercial performance availability

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Keep invoice, receipt and recurring-contract figures distinct and source-gated.

Parent stage: [U14](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E14](../../../engineering/E14/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for SaaS commercial dashboard, Metric definition/dependency detail including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for SaaS commercial performance availability, traced to the cited domain owners.
- [ ] Contract fixture set for the listed saas commercial performance availability success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for SaaS commercial performance availability: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for SaaS commercial dashboard, Metric definition/dependency detail. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Render NOT_CONFIGURED null with dependency explanation until approved pricing/billing/receipt/contract sources exist.
3. Billed uses issued invoices/credits, collected posted receipts/refunds, outstanding/overdue as-of allocation; never estimate from payment volume.
4. MRR uses server normalized active recurring net fee excluding usage, one-time/tax; UI performs no revenue math.
5. Stale shows last verified value/time, unavailable diagnostic correlation, AVAILABLE true zero only when source complete; no billing editor/import/charge action added.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### SaaS commercial dashboard

| Concern | Contract |
| --- | --- |
| Audience | SaaS users with commercial metrics permission and capability |
| Permission rule | saas.commercial_metrics.view AND cross_tenant.business_metrics; audited SaaSContext. |
| API contract | api/03 §7 GET /saas/v1/commercial-metrics; domains/20 exact metric envelopes and source contracts. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- billed_fees
- collected_payments
- outstanding_invoices
- overdue_invoices
- mrr
- AVAILABLE/STALE/NOT_CONFIGURED/UNAVAILABLE
- value/null
- source/as_of
- currency
- contract/price mapping version

**Actions and interactions**

- Inspect source/definition
- Select permitted range
- Follow owning policy process
- Refresh trusted values

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- 100,000 payment volume with no billing yields operational 100,000 and commercial Not configured.
- 3,000 invoice/no receipt shows collected 0 only if receipt source is complete.
- 1,000 monthly plus 500 setup shows sourced MRR 1,000; multiple currencies remain grouped.

### Metric definition/dependency detail

| Concern | Contract |
| --- | --- |
| Audience | SaaS users with commercial metrics permission and capability |
| Permission rule | saas.commercial_metrics.view AND cross_tenant.business_metrics; audited SaaSContext. |
| API contract | api/03 §7 GET /saas/v1/commercial-metrics; domains/20 exact metric envelopes and source contracts. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- billed_fees
- collected_payments
- outstanding_invoices
- overdue_invoices
- mrr
- AVAILABLE/STALE/NOT_CONFIGURED/UNAVAILABLE
- value/null
- source/as_of
- currency
- contract/price mapping version

**Actions and interactions**

- Inspect source/definition
- Select permitted range
- Follow owning policy process
- Refresh trusted values

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- 100,000 payment volume with no billing yields operational 100,000 and commercial Not configured.
- 3,000 invoice/no receipt shows collected 0 only if receipt source is complete.
- 1,000 monthly plus 500 setup shows sourced MRR 1,000; multiple currencies remain grouped.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U14.13-AC01 | 100,000 payment volume with no billing yields operational 100,000 and commercial Not configured. | NOT RUN |
| U14.13-AC02 | 3,000 invoice/no receipt shows collected 0 only if receipt source is complete. | NOT RUN |
| U14.13-AC03 | 1,000 monthly plus 500 setup shows sourced MRR 1,000; multiple currencies remain grouped. | NOT RUN |
| U14.13-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U14.13-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign SaaS commercial dashboard, Metric definition/dependency detail to SaaS users with commercial metrics permission and capability; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: billed_fees|collected_payments|outstanding_invoices|overdue_invoices|mrr|AVAILABLE/STALE/NOT_CONFIGURED/UNAVAILABLE|value/null|source/as_of|currency|contract/price mapping version. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

## Boundary and prohibited shortcuts

UI design and unavailable-state implementation can proceed. Commercial activation requires approved DEC-027 pricing/billing ownership and verified source integrations; this stage does not create invoicing, collection or automatic charging.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../../reference/source-guides/domains-26.md) |
| domains/22 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/22-SUPPORT-LOOKUP.md) · [Section guide](../../../reference/source-guides/domains-22.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../../reference/source-guides/api-02.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC073-S009](../../../reference/source-guides/frontend-04.md) | 2A. Platform business performance (CHG-0007) | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
