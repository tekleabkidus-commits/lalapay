# E7.05 — Pre-payout cancellation and player cancellation

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flow 10 for authorized actor paths while proving release/refund finality before cancellation.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.04](../E7.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Agent/staff cancellation with reason-version and PROCESSING unpaid evidence guard.
- [ ] Session-owned player cancel restricted to held/assigned states.
- [ ] Stable provider release/refund intent and finality closure.
- [ ] Cancel-origin/reason/cap records plus explicit player cancellable projection.

## Implementation procedure

1. Permit normal cancellation only in each source-authorized actor/state window and reject claimed/frozen/exception states.
2. Require agent_confirmed_unpaid for destructive PROCESSING agent/staff action with equivalent staff evidence safeguards.
3. Gate player entry live by player_withdrawal_cancel and release/refund capability, with creating-session lineage.
4. Serialize player cancel cap at accepted CAS to CANCEL_PENDING; store full admitted cap provenance and consume once.
5. Revoke live assignment and persist reason snapshot/cancel_origin plus release intent atomically.
6. Call release/refund outside closure; enter CANCELLED only on authoritative release, retaining pending state for ambiguity.
7. Keep in-flight cancellations completing after toggle OFF and avoid any agent float adjustment.
8. Expose cancellable from the server; lost start-processing races reconcile to being-processed copy.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.05-AC01 | Every PROCESSING+ state rejects player cancellation. | NOT RUN |
| E7.05-AC02 | R30–R34 cancel races with start, assignment, redirect, horizon and duplicate taps produce one safe cause. | NOT RUN |
| E7.05-AC03 | Duplicate release after idempotency-cache expiry produces one provider finality effect. | NOT RUN |
| E7.05-AC04 | Agent PROCESSING cancel without unpaid acknowledgement returns UNPAID_CONFIRMATION_REQUIRED with no intent. | NOT RUN |
| E7.05-AC05 | Cap exhausted at acceptance leaves hold intact and consumes nothing extra. | NOT RUN |
| E7.05-AC06 | Feature OFF hides/refuses new player cancel but already pending release completes. | NOT RUN |

## UI and cross-team handoff

- Provide exact unpaid warning meaning, player release-balance confirmation and pending/cancelled copy keys.
- Agent cancellation is reason-driven; player sees no penalty badge or private agent attribution.

## Boundary and prohibited shortcuts

Player cancellation never requires an assignment version and never becomes a shortcut around PROCESSING or frozen protection.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../../reference/source-guides/domains-27.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
