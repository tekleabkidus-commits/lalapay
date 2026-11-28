# E3.07 — Implement credit-first obligation recovery and explicit evaluation receipts

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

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
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| operations/10 | 1.1.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-10.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
