# U13.03 — Cross-tenant risk and provider reversal verdicts

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Keep aggregate platform analysis separate from tenant case resolution.

Parent stage: [U13](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E13](../../../engineering/E13/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for SaaS cross-tenant risk clusters, Tenant provider reversal workbench including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Cross-tenant risk and provider reversal verdicts, traced to the cited domain owners.
- [ ] Contract fixture set for the listed cross-tenant risk and provider reversal verdicts success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Cross-tenant risk and provider reversal verdicts: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for SaaS cross-tenant risk clusters, Tenant provider reversal workbench. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. SaaS clusters are capability-gated flag-only and do not silently reveal tenant transaction detail.
3. Tenant workbench compares validated provider event with original credit and preserves CONFIRMED deposit status.
4. Full AGENT_RECREDITED uses mandatory MFA/dual Flow21 reversal with evidence; expose no direct arbitrary ledger form.
5. NO_RECREDIT follows evidence-backed case/lifecycle process; provider mismatch/partial event remains contradiction evidence, not guessed amount.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### SaaS cross-tenant risk clusters

| Concern | Contract |
| --- | --- |
| Audience | saas-admin: explicitly authorized SaaS risk analyst |
| Permission rule | cross_tenant.fraud_analytics through audited SaaSContext; no silent tenant transaction detail. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- safe cluster/type/window
- minimal permitted tenant labels
- flag-only evidence summary
- audit_ref

**Actions and interactions**

- Inspect safe aggregate cluster
- Review audit receipt
- Start separately authorized impersonation

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cross-tenant response includes audit receipt and no implied operational permission.
- Reported event alone changes no agent balance and sends no premature agent allegation.
- Duplicate full recredit resolves existing result; partial recredit option does not exist.

### Tenant provider reversal workbench

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant authorized risk/finance reviewers |
| Permission rule | Read case permission; recredit ledger.reverse+MFA+mandatory dual; no-recredit follows independent case/lifecycle permissions. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- original CONFIRMED deposit
- event amount/currency/reason
- permitted history/evidence
- case verdict
- full recredit consequence
- maker/checker

**Actions and interactions**

- Inspect validated event/original
- Propose full agent recredit
- Record allowed no-recredit verdict
- Open exact approval

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cross-tenant response includes audit receipt and no implied operational permission.
- Reported event alone changes no agent balance and sends no premature agent allegation.
- Duplicate full recredit resolves existing result; partial recredit option does not exist.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U13.03-AC01 | Cross-tenant response includes audit receipt and no implied operational permission. | NOT RUN |
| U13.03-AC02 | Reported event alone changes no agent balance and sends no premature agent allegation. | NOT RUN |
| U13.03-AC03 | Duplicate full recredit resolves existing result; partial recredit option does not exist. | NOT RUN |
| U13.03-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U13.03-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign SaaS cross-tenant risk clusters, Tenant provider reversal workbench to SaaS users with explicit analytics capability; tenant risk/finance reviewers; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: safe duplicate-ref/token cluster|audit_ref|tenant permitted aggregate|original confirmed deposit|provider event amount/currency/reason|recredit/no-recredit verdict|evidence|approval. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S175](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22. Fraud & Risk Center | section-level |
| [SRC139-S179](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22.4 Cross-tenant analytics | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
