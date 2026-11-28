# E7.05 — Pre-payout cancellation and player cancellation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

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
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../../reference/source-guides/domains-27.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S021](../../../reference/source-guides/backend-04.md) | Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED) | section-level |
| [SRC029-S038](../../../reference/source-guides/database-02.md) | 5.20 Durable player and on-behalf cap consumption (owner domains/24) | section-level |
| [SRC080-S015](../../../reference/source-guides/implementation-01.md) | E7 — Withdrawals | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S122](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.3 Name/account matching | section-level |
| [SRC139-S127](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.8 CANCEL-type reason behavior | section-level |
| [SRC139-S132](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.13 Withdrawal routing exhaustion | section-level |
| [SRC139-S142](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.16 PROCESSING Cancel/Redirect Safety Guard | section-level |
| [SRC139-S202](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.9 DEBIT_AND_REFUND Safe Cancellation Requirement | section-level |
| [SRC139-S322](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.11 Wrong withdrawal bank/account number | section-level |
| [SRC139-S323](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.12 Withdrawal account-name mismatch with required deposit/account identity | section-level |
| [SRC139-S325](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.14 Withdrawal redirect exhaustion | section-level |
| [SRC139-S335](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.24 Reason configuration changes while agent acts | section-level |
| [SRC139-S343](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.3 Wrong withdrawal destination | section-level |
| [SRC139-S372](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 47. Withdrawal Reason Configuration — Detailed Backoffice Requirement | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
