# E7.06 — Payout claim and provider confirmation finality

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flows 11 and 12 so reporting external payout permanently closes ordinary cancellation/redirect paths.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.04](../E7.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Payout claim command with mandatory registry reference and snapshotted proof requirement.
- [ ] Structural PAYOUT_CLAIMED state boundary and confirm operation intent.
- [ ] Shared provider-confirm finality/recovery closure.
- [ ] Cross-credit-type exclusivity guard and own committed-float projection.

## Implementation procedure

1. Require current assignee, PROCESSING, matching assignment_version and valid payout reference.
2. Enforce snapshotted payout-proof threshold/requirement and private proof availability policy.
3. In one admitted commit bind payout reference, claim state, confirm intent and state/audit/outbox records.
4. Exclude PAYOUT_CLAIMED and later states in every ordinary cancel/redirect CAS.
5. Execute provider confirm outside closures and preserve hold when response is ambiguous.
6. On proven success guard against both normal and exception credit types, append one WITHDRAWAL_CREDIT and enter CONFIRMED.
7. Run Flow 23 inside the same account lock if receiving agent is RISK_FROZEN, then emit net committed balance.
8. Send definitive post-payout failure to E7.09 Flow 24, never to ordinary cancellation.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.06-AC01 | Two claims with different references produce one claim and one operation. | NOT RUN |
| E7.06-AC02 | Reused payout reference across transactions is rejected without financial mutation. | NOT RUN |
| E7.06-AC03 | Stale-assignment claim fails even when the former agent still has the detail page open. | NOT RUN |
| E7.06-AC04 | Ambiguous confirm never releases hold, credits float automatically or reassigns. | NOT RUN |
| E7.06-AC05 | Provider callback/recovery race posts one credit and runs obligations once. | NOT RUN |
| E7.06-AC06 | Normal confirmation cannot post if an exception credit already exists for the same withdrawal. | NOT RUN |

## UI and cross-team handoff

- Claim screen must state that cash was already sent, require the actual payout reference and show authoritative result/recovery status.
- Float update shows the post-recovery committed amount; the player continues to see safe Processing until finality.

## Boundary and prohibited shortcuts

A claim is agent evidence, not provider finality; no normal credit merely because a payout reference was entered.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
