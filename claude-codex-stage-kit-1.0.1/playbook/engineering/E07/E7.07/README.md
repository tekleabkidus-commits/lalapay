# E7.07 — Freeze entry and protected review state

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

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
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../../reference/source-guides/domains-23.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| operations/09 | 1.5.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-09.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-04.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S024](../../../reference/source-guides/backend-04.md) | Flow 13 — FROZEN_FOR_REVIEW entry | section-level |
| [SRC032-S006](../../../reference/source-guides/database-05.md) | 3. `withdrawal_requests` — column semantics and write timeline | section-level |
| [SRC032-S007](../../../reference/source-guides/database-05.md) | 3.1 Status × satellite/side-effect map (reconciliation contract) | section-level |
| [SRC032-S015](../../../reference/source-guides/database-05.md) | 10. Audit & events | section-level |
| [SRC032-S017](../../../reference/source-guides/database-05.md) | 12. Edge cases / failure modes | section-level |
| [SRC080-S015](../../../reference/source-guides/implementation-01.md) | E7 — Withdrawals | section-level |
| [SRC139-S023](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.6 Agent Status × Transaction Disposition Matrix | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S134](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.15 FROZEN_FOR_REVIEW — Authoritative V4 | section-level |
| [SRC139-S135](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Entry | section-level |
| [SRC139-S136](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | During freeze | section-level |
| [SRC139-S137](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Exits | section-level |
| [SRC139-S138](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED PAID | section-level |
| [SRC139-S139](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED UNPAID → REDIRECT | section-level |
| [SRC139-S140](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | VERIFIED UNPAID → CANCEL | section-level |
| [SRC139-S141](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Performance | section-level |
| [SRC139-S332](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.21 Agent blocked while withdrawal is PROCESSING | section-level |
| [SRC139-S403](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.24 PROCESSING Withdrawal Block Rule | section-level |
| [SRC139-S404](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.25 FROZEN_FOR_REVIEW | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
