# E7.08 — Dual-controlled frozen exits

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flows 14–16 with exact evidence-bound verdicts and distinct maker/checker authorization.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.07](../E7.07/README.md), [E7.05](../E7.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] PAID, UNPAID_REDIRECT and UNPAID_CANCEL sealed proposal schemas.
- [ ] Frozen-resolution approval/execution commands with MFA and replay protection.
- [ ] Staff-on-behalf payout registry insertion and retry/failure audit handling.
- [ ] Verified-unpaid redirect/release orchestration reusing established flows.

## Implementation procedure

1. Require evidence references, reason and permitted verdict-specific staff role before proposal.
2. Seal payout reference where PAID and every materially reviewed field into the approval hash.
3. At execution revalidate permissions, approval validity, distinct approvers and FROZEN_FOR_REVIEW state under locks.
4. PAID inserts the reference and moves to PAYOUT_CLAIMED, then normal provider finalization; duplicate reference keeps frozen and opens fraud review.
5. UNPAID_REDIRECT applies prior-assignee exclusion and fresh assignment timing through Flow 15.
6. UNPAID_CANCEL persists safe release intent and reaches terminal only after proven release through Flow 16.
7. Execute approval atomically with the accepted transition; settle rejected unexecuted approvals in a separate guarded audit transaction as specified.
8. Mark staff resolution for response-time attribution and retain all evidence immutably.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.08-AC01 | A single approver, repeated approver, changed payload or expired approval cannot exit freeze. | NOT RUN |
| E7.08-AC02 | Concurrent different verdicts produce exactly one accepted exit. | NOT RUN |
| E7.08-AC03 | Duplicate payout reference leaves the case frozen and cannot create an approval FAILED enum. | NOT RUN |
| E7.08-AC04 | Verified-unpaid redirect never returns to a prior assignee. | NOT RUN |
| E7.08-AC05 | Verified-unpaid cancel remains pending when release is ambiguous. | NOT RUN |
| E7.08-AC06 | Verified-paid finality to a frozen agent invokes Flow 23 with one credit. | NOT RUN |

## UI and cross-team handoff

- Workbenches show mutually exclusive verdict consequences, evidence required, maker/checker separation and approval expiry.
- Staff need explicit failure/retry guidance without an unauthorized fourth exit.

## Boundary and prohibited shortcuts

A staff assertion alone cannot release a possibly paid withdrawal; evidence, exact approval and source-defined verdict guards all remain mandatory.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| operations/09 | 1.5.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-09.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S008](../../../reference/source-guides/api-05.md) | 5. Worked example — `POST /withdrawals/{ref}/frozen/resolve` (verdict PAID) | section-level |
| [SRC020-S020](../../../reference/source-guides/backend-04.md) | Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason) | section-level |
| [SRC020-S025](../../../reference/source-guides/backend-04.md) | Flow 14 — VERIFIED PAID exit | section-level |
| [SRC020-S026](../../../reference/source-guides/backend-04.md) | Flow 15 — VERIFIED UNPAID → REDIRECT exit | section-level |
| [SRC020-S027](../../../reference/source-guides/backend-04.md) | Flow 16 — VERIFIED UNPAID → CANCEL exit | section-level |
| [SRC032-S013](../../../reference/source-guides/database-05.md) | 8. Authorization | section-level |
| [SRC032-S015](../../../reference/source-guides/database-05.md) | 10. Audit & events | section-level |
| [SRC080-S015](../../../reference/source-guides/implementation-01.md) | E7 — Withdrawals | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S134](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.15 FROZEN_FOR_REVIEW — Authoritative V4 | section-level |
| [SRC139-S135](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Entry | section-level |
| [SRC139-S136](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | During freeze | section-level |
| [SRC139-S137](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Exits | section-level |
| [SRC139-S138](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED PAID | section-level |
| [SRC139-S139](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED UNPAID → REDIRECT | section-level |
| [SRC139-S140](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED UNPAID → CANCEL | section-level |
| [SRC139-S141](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Performance | section-level |
| [SRC139-S332](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.21 Agent blocked while withdrawal is PROCESSING | section-level |
| [SRC139-S404](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.25 FROZEN_FOR_REVIEW | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
