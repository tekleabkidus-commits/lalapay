# U3.05 — Manual commission credit and commission history

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Expose an authorized typed credit from externally calculated commission without an automatic calculation engine.

Parent stage: [U3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3](../../../engineering/E03/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Commission credit review, Commission batch/period history, Commission report including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Manual commission credit and commission history, traced to the cited domain owners.
- [ ] Contract fixture set for the listed manual commission credit and commission history success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Manual commission credit and commission history: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Commission credit review, Commission batch/period history, Commission report. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Follow Spec §24 and domains/05 §6.6: commission is manually/outside-engine calculated and credited as typed COMMISSION_CREDIT to agent float.
3. Require calculation record/period/evidence and owner-defined immutable operation identity; do not add rate formulas, external cash settlement or automatic revenue calculation.
4. Render per-agent/period duplicate and partially completed approved-batch status through server contract; authorized retries complete remaining existing work only.
5. Keep commission reporting separate from ordinary top-up funding and payment performance; risk-frozen incoming credit follows existing obligation evaluator.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Commission credit review

| Concern | Contract |
| --- | --- |
| Audience | Authorized tenant commission staff |
| Permission rule | commission.view and commission.post separately; posting is dangerous/MFA with any owner-configured approval governance. |
| API contract | api/05 compact ledger catalog omits explicit commission request schema/route. Ratify commission command/period identity and permissions before integration; no inferred endpoint. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- commission period
- externally calculated exact-scale amount
- calculation/evidence reference
- reason
- batch or operation reference
- posting/approval state
- COMMISSION_CREDIT entry
- own resulting balance

**Actions and interactions**

- Inspect external calculation
- Review credit consequence
- Submit authorized intent
- Inspect period/batch receipt
- Open commission report

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Duplicate same-agent/period intent cannot show a second commission posting.
- Commission entry appears with own type and is excluded from deposit/withdrawal KPI and ordinary top-up report.
- Interrupted batch shows only committed per-entry outcomes and no invented all-success state.

### Commission batch/period history

| Concern | Contract |
| --- | --- |
| Audience | backoffice: commission viewer |
| Permission rule | commission.view; no posting permission implied. |
| API contract | api/05 compact ledger catalog omits explicit commission request schema/route. Ratify commission command/period identity and permissions before integration; no inferred endpoint. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent
- commission period
- calculation reference
- batch/operation receipt
- committed entries
- remaining/rejected item status

**Actions and interactions**

- Filter period/agent
- Inspect committed per-entry result
- Open allowed commission entry

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Duplicate same-agent/period intent cannot show a second commission posting.
- Commission entry appears with own type and is excluded from deposit/withdrawal KPI and ordinary top-up report.
- Interrupted batch shows only committed per-entry outcomes and no invented all-success state.

### Commission report

| Concern | Contract |
| --- | --- |
| Audience | backoffice: commission/report viewer |
| Permission rule | commission.view and owning report contract; export needs separate explicit grant. |
| API contract | api/05 compact ledger catalog omits explicit commission request schema/route. Ratify commission command/period identity and permissions before integration; no inferred endpoint. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- period
- agent
- typed commission amount/currency
- calculation/entry linkage
- source/freshness/basis

**Actions and interactions**

- Filter commission period
- Inspect source
- Export only with catalog permission

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Duplicate same-agent/period intent cannot show a second commission posting.
- Commission entry appears with own type and is excluded from deposit/withdrawal KPI and ordinary top-up report.
- Interrupted batch shows only committed per-entry outcomes and no invented all-success state.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U3.05-AC01 | Duplicate same-agent/period intent cannot show a second commission posting. | NOT RUN |
| U3.05-AC02 | Commission entry appears with own type and is excluded from deposit/withdrawal KPI and ordinary top-up report. | NOT RUN |
| U3.05-AC03 | Interrupted batch shows only committed per-entry outcomes and no invented all-success state. | NOT RUN |
| U3.05-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U3.05-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Commission credit review, Commission batch/period history, Commission report to Authorized tenant commission staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: agent|commission period|externally calculated exact-scale amount|calculation/evidence reference|reason|batch or operation reference|posting/approval state|COMMISSION_CREDIT entry|own resulting balance. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

## Boundary and prohibited shortcuts

Manual commission viewing/crediting is sourced capability. Automatic commission calculation remains outside V1; exact UI/API contract is pending owner ratification, not permission to invent a commission engine.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S183](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 24. Commission | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
