# E8.08 — Full staff transfer correction and approval renewal

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Repair a mistaken posted parent transfer through one fully approved countertransfer without modifying its history.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8.07](../E8.07/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] CORRECTION draft derived from original posted parent transfer with swapped accounts.
- [ ] Mandatory maker/checker/MFA/evidence approval lifecycle and stale-impact renewal.
- [ ] Full Flow 25 correction execution and unique posted correction link.
- [ ] Retryable APPROVED insufficient-funds/debt/emergency failure and immutable receipt.

## Implementation procedure

1. Require float_transfers.correct and derive same amount/currency/opposite declared accounts server-side from the original.
2. Reject partial correction, correction-of-correction, generic leg reversal and arbitrary child/sibling movement.
3. Seal evidence, reason, original relationship and recipient recovery preview into approval; changed account/obligation versions require fresh approval.
4. Acquire report admission and registered operation gates, original/correction resources ascending, then both accounts ascending.
5. Revalidate exact approved hash, current authority, original POSTED/no posted correction, source AVAILABLE and zero source OUTSTANDING debt.
6. Apply relevant platform/tenant/either-agent emergency stops; feature OFF alone does not disable authorized correction.
7. Post paired full countertransfer with its own FT reference, run Flow 23 for an original-parent recipient now risk-frozen and settle approval atomically.
8. Leave blocked execution APPROVED/retryable, with withdraw/reject/supersede settling linked approval; never create pending debit debt or restore normal transfer cap.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.08-AC01 | 5,000 original with source child AVAILABLE 5,000 corrects fully once; AVAILABLE 2,000 moves nothing. | NOT RUN |
| E8.08-AC02 | Competing correction approvals permit one posted correction only. | NOT RUN |
| E8.08-AC03 | Corrected original remains POSTED and immutable with read-side correction linkage. | NOT RUN |
| E8.08-AC04 | Source outstanding debt blocks correction even if account lifecycle would otherwise allow it. | NOT RUN |
| E8.08-AC05 | Feature OFF retains authorized correction/history; applicable emergency stop blocks execution. | NOT RUN |
| E8.08-AC06 | Recipient changed obligations require fresh approval, never hidden new recovery. | NOT RUN |
| E8.08-AC07 | Correction neither refunds nor consumes normal outbound daily allowance. | NOT RUN |

## UI and cross-team handoff

- Staff workbench shows full amount, both own-authorized account impacts, evidence, maker/checker, exact block reason and retry path.
- Agent history shows linked correction receipt without offering self-service clawback.

## Boundary and prohibited shortcuts

Lifecycle restriction alone may not block an authorized correction, but debt, funds, emergency and financial-write restrictions still bind; no partial or automatic overdraft fallback.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S012](../../../reference/source-guides/api-05.md) | 9. Debt resolution and transfer corrections (CHG-0007) | section-level |
| [SRC020-S035](../../../reference/source-guides/backend-04.md) | 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction | section-level |
| [SRC029-S036](../../../reference/source-guides/database-02.md) | 5.18 Parent/sub-agent transfers (owner domains/31) | section-level |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |
| [SRC139-S228](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.14 Canonical Financial Lock Order | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
