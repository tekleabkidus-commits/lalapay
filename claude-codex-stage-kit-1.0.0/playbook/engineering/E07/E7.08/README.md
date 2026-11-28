# E7.08 — Dual-controlled frozen exits

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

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
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| operations/09 | 1.5.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-09.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
