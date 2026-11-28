# E8.05 — Funding approval-to-ledger atomic execution

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Couple approved funding requests to existing Flow 17/18 entries with permanent FFR operation identity.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8.04](../E8.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] TOPUP execution adapter to Flow 17 with FFR reference and request linkage.
- [ ] CASHOUT execution adapter to Flow 18 with all actor-path guards.
- [ ] Permanent executed_ledger_entry_id and approval settlement constraints.
- [ ] Full-cashout policy and retryable guard-failure contract.

## Implementation procedure

1. Follow canonical backend/04 report gate → request → account order; document the conflicting legacy domains/29 sentence before implementation review.
2. Re-read request, approval status/hash, proof, effective permission and current MFA under execution guards.
3. Enforce top-up configured dual threshold and cash-out default dual threshold zero; requesting agent never counts as an approver.
4. For cash-out reject BLOCKED/RISK_FROZEN, any OUTSTANDING obligation, insufficient AVAILABLE and full-cashout-only mismatch.
5. Under full-cashout-only require no ACTIVE exposure/hold and amount exactly ledger balance.
6. Append ADMIN_TOPUP/ADMIN_DEDUCTION with permanent operation_reference FFR-<reference>, bank reference and evidence.
7. Atomically mark request EXECUTED, link unique ledger entry and settle dual approval in the same financial commit; top-up credit runs Flow 23 when applicable to staff-keyed path.
8. On any execution guard failure preserve UNDER_REVIEW/APPROVED for retry/reject without partial posting.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.05-AC01 | Concurrent approvers and replay after idempotency cache expiry create exactly one FFR ledger entry. | NOT RUN |
| E8.05-AC02 | Cash-out versus deposit/manual confirmation or transfer serializes and cannot overdraw. | NOT RUN |
| E8.05-AC03 | Full-cashout-only with an active exposure or amount less than full balance fails atomically. | NOT RUN |
| E8.05-AC04 | Cash-out with outstanding obligation is rejected even if visible ledger balance is sufficient. | NOT RUN |
| E8.05-AC05 | Execution failure leaves request actionable and approval cannot falsely show EXECUTED. | NOT RUN |
| E8.05-AC06 | Crash between ledger append and request closure rolls back both; posted entry and executed request always pair. | NOT RUN |

## UI and cross-team handoff

- Provide execution receipt with actual before/after own balance, FFR reference and verified bank reference.
- Show cash-out execution as ledger deduction with external tenant settlement responsibility; no invented bank-payment confirmation.

## Boundary and prohibited shortcuts

Staff-keyed top-up remains available under existing rules for RISK_FROZEN recovery; the agent funding-request path does not expand lifecycle eligibility.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S028](../../../reference/source-guides/backend-04.md) | Flow 17 — ADMIN_TOPUP | section-level |
| [SRC020-S029](../../../reference/source-guides/backend-04.md) | Flow 18 — ADMIN_DEDUCTION | section-level |
| [SRC029-S034](../../../reference/source-guides/database-02.md) | 5.16 `float_funding_requests` — agent top-up / cash-out requests (CHG-0005, item 10) | section-level |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |
| [SRC139-S057](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.4 Top-up / deduction | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
