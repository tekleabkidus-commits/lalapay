# E7.09 — Post-payout exceptions and credit exclusivity

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flow 24 for definitive provider failure after payout while preserving truthful provider-finality and loss status.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.08](../E7.08/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] EXCEPTION_REVIEW entry with evidence-backed hold_disposition.
- [ ] Dual-controlled paid resolution including live-hold re-confirm and typed exception credit.
- [ ] Dual-controlled unpaid resolution including proven live-hold release.
- [ ] Explicit normal-versus-exception credit exclusivity and support/fraud case evidence.

## Implementation procedure

1. Accept entry only from PAYOUT_CLAIMED/PROVIDER_CONFIRM_PENDING/RECOVERY_PENDING on definitive evidence, not timeout.
2. Record LAPSED_OR_NOT_FOUND or LIVE_CONFIRM_REJECTED with provider/status evidence under admitted state transition.
3. For paid resolution with a live hold first retry confirmation; success lands EXCEPTION_REVIEW to CONFIRMED with WITHDRAWAL_CREDIT.
4. Only the allowed definitively unresolved/lapsed path posts WITHDRAWAL_EXCEPTION_CREDIT, never a generic adjustment, with dual approval and Flow 23 where applicable.
5. For unpaid resolution with live hold persist release intent and settle approval while keeping EXCEPTION_REVIEW throughout Phase B.
6. Enter EXCEPTION_RESOLVED_UNPAID only on proven release or already-lapsed evidence; ambiguous/failed release remains review and alerts.
7. Under the account lock reject any second normal or exception credit across both types.
8. Preserve payout registry history, loss-owner decision references and explicit provider-unfinalized reporting.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.09-AC01 | Timeout after payout stays recovery and never becomes definitive exception evidence. | NOT RUN |
| E7.09-AC02 | Live-hold re-confirm success posts normal credit and correct CONFIRMED state. | NOT RUN |
| E7.09-AC03 | Live-hold unpaid release timeout remains EXCEPTION_REVIEW, not CANCEL_PENDING. | NOT RUN |
| E7.09-AC04 | Lapsed paid resolution posts one typed exception credit and no normal credit. | NOT RUN |
| E7.09-AC05 | Competing normal/exception Phase C workers cannot produce both entry types. | NOT RUN |
| E7.09-AC06 | Crash after approved unpaid release intent resumes the operation without a second approval execution or false terminal. | NOT RUN |

## UI and cross-team handoff

- Staff sees hold disposition, evidence, finality distinction, loss review and two controlled resolution consequences.
- Player projection remains processing until its safe source-defined terminal outcome; no provider investigation details leak.

## Boundary and prohibited shortcuts

Flow 24 belongs only to post-payout withdrawals. Financial loss treatment is explicitly governed by DEC-003; do not label exception credit as proven provider completion.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| operations/05 | 1.0.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/05-PROVIDER-OUTAGE-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-05.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-12.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S046](../../../reference/source-guides/backend-04.md) | 29A. Flow 24 — Post-payout definitive provider failure (EXCEPTION path) | section-level |
| [SRC032-S017](../../../reference/source-guides/database-05.md) | 12. Edge cases / failure modes | section-level |
| [SRC032-S019](../../../reference/source-guides/database-05.md) | 14. Open decisions | section-level |
| [SRC032-S022](../../../reference/source-guides/database-05.md) | Release 2.0 consumption and projection clarification | section-level |
| [SRC080-S015](../../../reference/source-guides/implementation-01.md) | E7 — Withdrawals | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S125](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.6 PAYOUT_CLAIMED lock | section-level |
| [SRC139-S133](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.14 Provider confirmation ambiguity after agent has paid | section-level |
| [SRC139-S250](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33.3 Withdrawal | section-level |
| [SRC139-S327](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.16 Agent already paid then attempts cancel | section-level |
| [SRC139-S344](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.4 Cancellation after payout | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
