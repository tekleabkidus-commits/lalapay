# E17.03 — Sandbox contract and financial certification

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Run the full provider certification checklist against the real sandbox adapter.

Parent stage: [E17](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E17.02](../E17.02/README.md), [E9](../../E09/README.md), [E14](../../E14/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Per-capability sandbox certification results and captured contract evidence.
- [ ] Callback duplicate/order/signature/finality and recovery scenarios.
- [ ] Withdrawal hold/cancel/refund/horizon and post-payout exception results.
- [ ] Reconciliation v2 fixture/pagination/revision consumer conformance results.

## Implementation procedure

1. Run every mandatory scenario in qa/08 and the external certification guide, preserving exact request/response evidence safely.
2. Test duplicates before and after idempotency response-cache expiry and verify one ledger/provider effect.
3. Exercise all supported withdrawal modes plus explicitly unsupported capability rejections.
4. Inject provider timeouts, callback-before-response, success-response loss, conflicting amounts and late finality.
5. Verify hold horizon, cancellation safety and frozen/exception paths without assuming release is safe after payout.
6. Traverse feeds/statements/notices and independently verify totals/digest and revision replacement semantics.
7. Record capability exceptions as disabled/failed with remediation and rerun corrected scenarios.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E17.03-AC01 | Certification has no silent skipped mandatory scenario for an enabled capability. | NOT RUN |
| E17.03-AC02 | Sandbox deposit and withdrawal each produce exactly one correct finality effect. | NOT RUN |
| E17.03-AC03 | Unsupported modes are rejected through the same production-shaped gate. | NOT RUN |
| E17.03-AC04 | Ambiguous operations recover without creating new payment intents. | NOT RUN |
| E17.03-AC05 | Statements and notices remain consistent through provider finality correction. | NOT RUN |

## UI and cross-team handoff

- U17 displays scenario-level pass/fail/blocked evidence and disabled capabilities.
- U9 payment screens are exercised with actual sandbox recovery and rejection outcomes.

## Boundary and prohibited shortcuts

A FakeProvider pass or documentation fixture pass does not count as real adapter sandbox certification.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |
| docs-external/integration/03 | 2.1.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/03-CERTIFICATION-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-03.md) |
| docs-external/integration/12 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/12-SANDBOX-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-12.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../../reference/source-guides/api-02.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
