# E6.04 — Exact confirmation, provider finality and recovery

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flow 2 and Flow 6 around the committed hold boundary and one shared finality closure.

Parent stage: [E6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6.03](../E6.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Exact-confirm command swapping ACTIVE exposure to a full hard hold.
- [ ] Persisted provider credit intent with stable operation idempotency.
- [ ] Shared callback/request/recovery finality closure and definitive-failure support case.
- [ ] PNF command releasing exposure without ledger or provider credit.

## Implementation procedure

1. Under admission and canonical locks revalidate assignee/lifecycle and CAS PAYMENT_SUBMITTED.
2. Convert the full exposure to the same-amount hold and persist provider operation before any network request.
3. Commit Phase A, execute FakeProvider credit outside all financial closures, then reacquire admission/locks for Phase C.
4. On success append exactly one DEPOSIT_DEBIT, consume hold and publish CONFIRMED atomically.
5. On ambiguity keep the hold, use RECOVERY_PENDING and the E5 stronger-artifact/status-lookup recovery contract.
6. Reach FAILED_PROVIDER only on permitted definitive evidence; release its hold, mark registry TERMINAL_FAILED and open mandatory support case/alert.
7. Implement PNF as an explicit verified outcome with exposure release and no financial posting; never use it to dispose of received cash.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E6.04-AC01 | Crash after intent commit but before network resumes the same persisted operation. | NOT RUN |
| E6.04-AC02 | Crash after provider success before Phase C recovers one debit only. | NOT RUN |
| E6.04-AC03 | Callback versus recovery versus HTTP finality races produce one CONFIRMED effect. | NOT RUN |
| E6.04-AC04 | Ambiguous and uncorroborated COMPLETED_ONLY outcomes retain hold and never become FAILED_PROVIDER. | NOT RUN |
| E6.04-AC05 | PNF leaves ledger and provider credit count unchanged. | NOT RUN |
| E6.04-AC06 | A later success artifact after true FAILED_PROVIDER opens contradiction review and cannot auto-post after hold release. | NOT RUN |

## UI and cross-team handoff

- Expose exact confirmation review with amount/account context and server action eligibility.
- Map provider credit/recovery pending to player-safe confirmation progress while staff sees the evidence/recovery timeline.

## Boundary and prohibited shortcuts

No external calls inside financial DB closures; provider receipt ACK semantics cannot be mistaken for financial finality.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-12.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
