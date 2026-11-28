# U7.02 — Payout claim and issue safety attestation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Prevent destructive action after money may have been sent.

Parent stage: [U7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7](../../../engineering/E07/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Payout reference claim dialog, Issue reason picker, PROCESSING unpaid attestation including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Payout claim and issue safety attestation, traced to the cited domain owners.
- [ ] Contract fixture set for the listed payout claim and issue safety attestation success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Payout claim and issue safety attestation: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Payout reference claim dialog, Issue reason picker, PROCESSING unpaid attestation. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Require real transaction reference and show duplicate rejection as hard inline support-guided error.
3. Reason picker displays resulting action before submission and carries current reason/assignment versions.
4. From PROCESSING interpose Have you already sent money; if yes enter payout reference; require explicit I have NOT sent money for cancel/redirect.
5. On REASON_CONFIGURATION_CHANGED refetch and require fresh explicit choice/confirmation; never auto-resubmit.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Payout reference claim dialog

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: current assignee with legal payout-claim state |
| Permission rule | api/04 claim-payout under owner status/assignment/lifecycle; payout ref mandatory; no report-issue mutation in this dialog. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD ref
- amount/method
- real payout reference
- format/duplicate warning
- proof required/available/upload status
- claim result

**Actions and interactions**

- Enter real payout transaction reference
- Attach proof as snapshotted policy requires
- Submit claim
- Cancel dialog

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Duplicate payout reference cannot produce a claim success.
- PROCESSING destructive command without unpaid attestation never submits.
- Reason action changed while dialog open requires new acknowledgment.

### Issue reason picker

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: current withdrawal assignee in owner-legal issue state |
| Permission rule | Agent reason usage is assignment-based; only agent-selectable live reasons; reason token private; PROCESSING destructive choice requires unpaid interposition. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD ref
- reason code/label/category
- resulting action
- protected/system rows excluded from choices
- configuration-changed notice

**Actions and interactions**

- Choose eligible reason
- Review resulting CANCEL/REDIRECT
- Continue to unpaid confirmation when required
- Cancel choice

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Duplicate payout reference cannot produce a claim success.
- PROCESSING destructive command without unpaid attestation never submits.
- Reason action changed while dialog open requires new acknowledgment.

### PROCESSING unpaid attestation

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: current assignee considering destructive issue from PROCESSING |
| Permission rule | api/04 report-issue requires explicit agent_confirmed_unpaid; never claim the user is unpaid automatically. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- WD ref
- amount
- selected reason/action consequence
- Have you already sent money warning
- explicit I have NOT sent money affirmation

**Actions and interactions**

- Affirm no money sent and continue exact reviewed issue
- Cancel destructive action
- Open real payout-reference claim if already paid

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- Duplicate payout reference cannot produce a claim success.
- PROCESSING destructive command without unpaid attestation never submits.
- Reason action changed while dialog open requires new acknowledgment.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U7.02-AC01 | Duplicate payout reference cannot produce a claim success. | NOT RUN |
| U7.02-AC02 | PROCESSING destructive command without unpaid attestation never submits. | NOT RUN |
| U7.02-AC03 | Reason action changed while dialog open requires new acknowledgment. | NOT RUN |
| U7.02-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U7.02-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Payout reference claim dialog, Issue reason picker, PROCESSING unpaid attestation to Eligible current assignee; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: real payout reference|method-format hint|optional/required proof state|reason code/version/category|resulting CANCEL or REDIRECT|explicit unpaid affirmation. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) · [Section guide](../../../reference/source-guides/domains-11.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../../reference/source-guides/domains-27.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../../reference/source-guides/api-09.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC010-S007](../../../reference/source-guides/api-04.md) | 4. Worked example — `POST /withdrawals/{ref}/claim-payout` | section-level |
| [SRC071-S008](../../../reference/source-guides/frontend-02.md) | 5. Withdrawal Details (normative contract) | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S124](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.5 Agent workflow | section-level |
| [SRC139-S125](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.6 PAYOUT_CLAIMED lock | section-level |
| [SRC139-S127](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.8 CANCEL-type reason behavior | section-level |
| [SRC139-S128](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.9 REDIRECT-type reason behavior | section-level |
| [SRC139-S142](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.16 PROCESSING Cancel/Redirect Safety Guard | section-level |
| [SRC139-S322](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.11 Wrong withdrawal bank/account number | section-level |
| [SRC139-S335](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.24 Reason configuration changes while agent acts | section-level |
| [SRC139-S388](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.9 Withdrawal payout transaction ID | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
