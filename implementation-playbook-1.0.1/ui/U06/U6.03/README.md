# U6.03 — Customized confirmation and refusal recovery

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Show actual received amount and server-provided consequences without false reporting.

Parent stage: [U6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6](../../../engineering/E06/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Confirm different amount dialog, Customization refusal panel, Customized terminal summary including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Customized confirmation and refusal recovery, traced to the cited domain owners.
- [ ] Contract fixture set for the listed customized confirmation and refusal recovery success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Customized confirmation and refusal recovery: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Confirm different amount dialog, Customization refusal panel, Customized terminal summary. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Render downward release and upward additional commitment only from an agreed authoritative preview/projection contract; record gap if preview DTO is missing.
3. Keep original amount/reservation unchanged on insufficient float or cap-refused increase; preserve legitimate exact/downward/PNF choices without encouraging false values.
4. Explain 2,000 Monday assignment and 2,500 Tuesday confirmation uses only 500 Tuesday delta and no client cap arithmetic.
5. On actual higher payment with blocked increase, direct support with evidence; never auto-submit lower amount or bypass a cap.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Confirm different amount dialog

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: current eligible deposit assignee |
| Permission rule | api/04 confirm-custom only in PAYMENT_SUBMITTED; server consequence contract and current guards required. |
| API contract | api/04 confirm-custom and domains/08 consequences; exact server preview DTO is a contract gap if absent, to ratify before live consequence rendering. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- DP ref
- requested R
- actual received C
- server release/additional-hold consequence
- AVAILABLE and refusal/reset guidance

**Actions and interactions**

- Enter actual received amount
- Fetch reviewed server consequences
- Confirm actual amount
- Cancel dialog

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cross-midnight upward refusal leaves PAYMENT_SUBMITTED/R/exposure intact.
- A downward amount may follow owner minimum rules rather than creation-only minimum assumption.
- Customized success displays requested R and credited C as distinct values.

### Customization refusal panel

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: own assignee after refused custom intent |
| Permission rule | Read current refusal; any new legitimate action requires its own fresh owner-valid intent. No false received amount or automatic partial submit. |
| API contract | api/04 confirm-custom and domains/08 consequences; exact server preview DTO is a contract gap if absent, to ratify before live consequence rendering. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- actual attempted C
- original R retained
- limit/AVAILABLE refusal
- server reset
- unchanged actionable state
- support guidance

**Actions and interactions**

- Refresh current deposit
- Open support with actual-payment evidence
- Return to legitimate action choices without auto-submit

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cross-midnight upward refusal leaves PAYMENT_SUBMITTED/R/exposure intact.
- A downward amount may follow owner minimum rules rather than creation-only minimum assumption.
- Customized success displays requested R and credited C as distinct values.

### Customized terminal summary

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: own transaction agent |
| Permission rule | Own committed transaction read only. |
| API contract | api/04 confirm-custom and domains/08 consequences; exact server preview DTO is a contract gap if absent, to ratify before live consequence rendering. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- DP ref
- terminal outcome
- requested R
- credited C
- method note
- committed ledger link

**Actions and interactions**

- Inspect requested/credited result
- Open own ledger
- Open support

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Cross-midnight upward refusal leaves PAYMENT_SUBMITTED/R/exposure intact.
- A downward amount may follow owner minimum rules rather than creation-only minimum assumption.
- Customized success displays requested R and credited C as distinct values.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U6.03-AC01 | Cross-midnight upward refusal leaves PAYMENT_SUBMITTED/R/exposure intact. | NOT RUN |
| U6.03-AC02 | A downward amount may follow owner minimum rules rather than creation-only minimum assumption. | NOT RUN |
| U6.03-AC03 | Customized success displays requested R and credited C as distinct values. | NOT RUN |
| U6.03-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U6.03-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Confirm different amount dialog, Customization refusal panel, Customized terminal summary to Eligible assigned agent; separately authorized staff consumer; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: R|entered C as exact-scale string|server consequence preview|current AVAILABLE|limit key/bound/reset|credited amount|requested/credited labels. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-08.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC071-S007](../../../reference/source-guides/frontend-02.md) | 4. Deposit Details (normative contract) | section-level |
| [SRC139-S098](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.9 Agent actionable request | section-level |
| [SRC139-S105](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 13. Customized Deposits | section-level |
| [SRC139-S106](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 13.1 Financial treatment | section-level |
| [SRC139-S107](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Downward customization | section-level |
| [SRC139-S108](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Upward customization | section-level |
| [SRC139-S313](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.2 Player requests 1,000 but pays 500 | section-level |
| [SRC139-S320](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.9 Upward customized deposit exceeds available float | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
