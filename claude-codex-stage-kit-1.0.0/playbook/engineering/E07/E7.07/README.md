# E7.07 — Freeze entry and protected review state

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flow 13 for uncertainty while PROCESSING without releasing held player funds or silently reassigning.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.06](../E7.06/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] PROCESSING-only freeze command and lifecycle fan-out handler.
- [ ] Closed freeze-cause registry with all six documented causes.
- [ ] Frozen-state action deny rules and player-safe projection.
- [ ] Frozen count/age escalation plus immutable evidence workbench model.

## Implementation procedure

1. Register AGENT_BLOCKED, AGENT_RISK_FROZEN, STAFF, EMERGENCY, HOLD_HORIZON and PROVIDER_HOLD_REVOKED causes.
2. Apply lifecycle fan-out idempotently per withdrawal with PROCESSING CAS and frozen_at.
3. Preserve hold, reference, destination and current evidence without provider release.
4. Keep AGENT_ASSIGNED lifecycle disposition on safe redirect and PAYOUT_CLAIMED+ on completion/exception recovery.
5. Deny agent actions, auto-expiry, ordinary cancellation and redirect throughout FROZEN_FOR_REVIEW.
6. Make emergency cancellation use an explicit allowed-state list excluding frozen rows.
7. Emit P2 entry and configured P1 age escalation while retaining immutable audit/actor/cause.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.07-AC01 | Each six-cause fixture enters freeze only from PROCESSING. | NOT RUN |
| E7.07-AC02 | Block versus start/claim races follows the state that actually wins. | NOT RUN |
| E7.07-AC03 | Mass emergency cancel leaves all frozen holds and states untouched. | NOT RUN |
| E7.07-AC04 | Former assignee cannot claim or mark unpaid while frozen. | NOT RUN |
| E7.07-AC05 | Repeated lifecycle jobs create no duplicate freeze event/evidence entry. | NOT RUN |
| E7.07-AC06 | Freeze age alarms change telemetry only and never auto-resolve money. | NOT RUN |

## UI and cross-team handoff

- Staff view receives cause, age, evidence and allowed dual-resolution actions.
- Agent sees locked/unavailable action state and player receives generic Processing without investigation detail.

## Boundary and prohibited shortcuts

Freeze is neither a terminal state nor a reason to auto-release; only the three documented controlled exits can resolve it.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../../reference/source-guides/domains-23.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| operations/09 | 1.5.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-09.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-04.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
