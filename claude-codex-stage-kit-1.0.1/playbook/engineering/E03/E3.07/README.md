# E3.07 — Implement credit-first obligation recovery and explicit evaluation receipts

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver Flow 23 for every credit family and the authorized no-fabricated-credit evaluation trigger, without automatic unfreezing.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.06](../E3.06/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Shared credit-posting hook and oldest-first full-or-stop evaluator.
- [ ] Permanent obligation_evaluation_runs receipt service for explicit staff evaluation.
- [ ] Recovery/readback events distinguishing POSTED, OUTSTANDING and WRITTEN_OFF.
- [ ] Aging-only sweep contract and zero-outstanding release-precondition query.

## Implementation procedure

1. Post the independently due credit first in the same account-locked transaction.
2. Lock OUTSTANDING obligations in created_at/id order and recover only a full prefix fitting AVAILABLE.
3. Stop at the first unfit obligation; never skip to a smaller newer item or partially collect.
4. Invoke the hook for withdrawal, top-up, commission, adjustment, credit reversal, exception and future transfer/correction credits.
5. Implement ledger.reverse/MFA staff evaluation with a permanent operation_reference and immutable no-op or posted-entry receipt; replay returns that receipt without rescan.
6. Exclude WRITTEN_OFF rows, keep risk lifecycle unchanged and let aging workers alert only.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.07-AC01 | With obligations 4000 then 1500 and available 3500, nothing posts even though the second would fit. | NOT RUN |
| E3.07-AC02 | A subsequent credit yielding 5500 posts 4000 then 1500 atomically and leaves zero. | NOT RUN |
| E3.07-AC03 | Two credits racing one obligation recover it once while retaining both legitimately due credits. | NOT RUN |
| E3.07-AC04 | A crashed credit/evaluation transaction commits neither half of the operation. | NOT RUN |
| E3.07-AC05 | Replaying an earlier no-op evaluation receipt after a new obligation exists does not evaluate that new obligation. | NOT RUN |
| E3.07-AC06 | Zero outstanding debt does not automatically unblock or remove an unrelated restriction. | NOT RUN |

## UI and cross-team handoff

- Expose separate recovery and write-off status labels, linked reversal receipts and an explicit evaluate-existing-availability action.
- Release UI displays a freshly checked zero-outstanding result and still requires the separate agents.release_risk_freeze permission.

## Boundary and prohibited shortcuts

No background poster, synthetic top-up, selective obligation collection or automatic lifecycle release is permitted.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| operations/10 | 1.1.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-10.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S012](../../../reference/source-guides/api-05.md) | 9. Debt resolution and transfer corrections (CHG-0007) | section-level |
| [SRC020-S023](../../../reference/source-guides/backend-04.md) | Flow 12 — Withdrawal provider finalization | section-level |
| [SRC020-S034](../../../reference/source-guides/backend-04.md) | Flow 23 — PendingReversal evaluation (credit-triggered or explicit staff recovery) | section-level |
| [SRC029-S035](../../../reference/source-guides/database-02.md) | 5.17 Debt resolution (owners: domains/30, database/03) | section-level |
| [SRC080-S011](../../../reference/source-guides/implementation-01.md) | E3 — Digital Float Ledger core | section-level |
| [SRC139-S016](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.5 Authoritative Agent Lifecycle — V4 | section-level |
| [SRC139-S017](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | PENDING | section-level |
| [SRC139-S018](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | ACTIVE | section-level |
| [SRC139-S019](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | SUSPENDED | section-level |
| [SRC139-S020](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | BLOCKED | section-level |
| [SRC139-S021](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | RISK_FROZEN | section-level |
| [SRC139-S022](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Status transition permissions | section-level |
| [SRC139-S306](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.4 PendingReversal | section-level |
| [SRC139-S307](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Evaluation trigger | section-level |
| [SRC139-S308](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Starvation | section-level |
| [SRC139-S309](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.5 Closed List of AVAILABLE-Float Checks | section-level |
| [SRC139-S336](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.25 Pending reversal larger than current balance | section-level |
| [SRC139-S366](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46. Financial Invariants | section-level |
| [SRC139-S371](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.5 V4 Additional Financial / State Invariants | section-level |
| [SRC139-S407](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.28 PendingReversal | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
