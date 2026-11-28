# E7.02 — Provider hold orchestration and capability modes

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flow 7 so unproven or ambiguous held funds never reach an agent.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.01](../E7.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Withdrawal creation validation and destination confirmation requirement.
- [ ] Hold operation journal integration for all three declared modes.
- [ ] Proven hold finality and immutable hold_expires_at snapshot.
- [ ] Hold-failure/pending projections and capability-disabled error contracts.

## Implementation procedure

1. Validate session/player creation caps, method limits, destination_confirmed and provider operational status.
2. Acquire admission/player gates, persist request/destination/hold intent and commit HOLD_PENDING.
3. Invoke FakeProvider hold/debit outside financial DB transactions using its persisted key.
4. Normalize mode-specific provider artifacts without inventing provider balances.
5. Apply Phase C once: proven success enters PLAYER_BALANCE_HELD, definitive failure enters HOLD_FAILED, ambiguity stays pending recovery.
6. Derive hold horizon from the integration capability at hold proof and persist the evidence separately from admitted event time.
7. Disable unsafe DEBIT_AND_REFUND withdrawal paths lacking required refund idempotency/status recovery unless explicitly approved policy permits a documented exception.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.02-AC01 | All declared modes pass their hold-success, definite failure, timeout and replay contract matrix. | NOT RUN |
| E7.02-AC02 | No assignment or float row is created while hold outcome is ambiguous. | NOT RUN |
| E7.02-AC03 | Duplicate callbacks and synchronous response race yields one proven hold. | NOT RUN |
| E7.02-AC04 | Missing destination confirmation fails before provider operation creation. | NOT RUN |
| E7.02-AC05 | Hold lifetime changes do not rewrite existing hold_expires_at. | NOT RUN |
| E7.02-AC06 | Unsupported refund safety cannot be bypassed by enabling player cancel. | NOT RUN |

## UI and cross-team handoff

- Provide hold-pending, provider unavailable and hold-failed player screens with safe new-request guidance.
- Expose method-specific destination formats and current operational availability.

## Boundary and prohibited shortcuts

Paydrom hold/debit/refund signatures and provider guarantees are not inferred; use only generic FakeProvider until E17.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-08.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
