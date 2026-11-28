# E4.06 — Integrate lifecycle fan-out, disposition detection and agent surface contracts

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Connect lifecycle to sessions and future transaction consumers, and prove a missed event cannot silently leave unsafe work undispositioned.

Parent stage: [E4](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E4.05](../E4.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Idempotent status-change consumers for session revocation and presence ineligibility.
- [ ] Named freeze/redirect consumer contracts for E7 transactions and a disposition-completeness sweep specification.
- [ ] Agent/backoffice bootstrap and detail contracts for lifecycle, hierarchy, accounts and balances.
- [ ] E4 capability/PII/ceiling/hierarchy integration evidence matrix.

## Implementation procedure

1. Consume agent.status_changed by event ID and revoke affected existing sessions safely on duplicate delivery.
2. Force non-ACTIVE agents ineligible for new routing while requiring presence re-establishment after reactivation.
3. Register per-withdrawal CAS consumers for AGENT_ASSIGNED redirect and PROCESSING freeze on BLOCKED/RISK_FROZEN.
4. Define the compensating disposition sweep so published-but-lost fan-out is detectable/repairable through owning E7 commands.
5. Propagate account coverage, approval age, status dwell and fan-out latency metrics to Health contracts.
6. Exercise portal/backoffice lifecycle/account views through real E2 permissions and document which future transaction cases remain pending.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E4.06-AC01 | Duplicate lifecycle events do not produce duplicate revocation, freeze or redirect effects. | NOT RUN |
| E4.06-AC02 | A lost fan-out event is found by the disposition-completeness fixture. | NOT RUN |
| E4.06-AC03 | A stale live session cannot execute a blocked action while waiting for asynchronous revocation. | NOT RUN |
| E4.06-AC04 | Suspended users can reauthenticate only into the permitted read/completion posture. | NOT RUN |
| E4.06-AC05 | Reactivation alone does not restore presence or receive new routing immediately. | NOT RUN |
| E4.06-AC06 | The actual E6/E7 dispositions remain marked integration-pending until tested with their completed state machines. | NOT RUN |

## UI and cross-team handoff

- Deliver lifecycle banners, read/completion mode, account readiness and stale-state refresh contracts.
- Show specific system disposition progress to authorized staff without falsely claiming every transaction is already terminal.

## Boundary and prohibited shortcuts

E5 supplies running outbox transport and E7/E10 supply real financial/presence consumers; their integration gates must close before production lifecycle fan-out is considered complete.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| backend/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) · [Section guide](../../../reference/source-guides/backend-08.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| operations/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) · [Section guide](../../../reference/source-guides/operations-02.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
