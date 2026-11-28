# E3.05 — Implement staff funding, adjustments and manual commission posting

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver Flows 17–20 as exact audited primitives with permanent intent identity, explicit directions and manual commission evidence.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.04](../E3.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] ADMIN_TOPUP, ADMIN_DEDUCTION, ADJUSTMENT_CREDIT/DEBIT and COMMISSION_CREDIT command services.
- [ ] Immutable permanent-operation receipt/payload binding and replay behavior.
- [ ] Reason/evidence/calculation-period requirements and optional-dual threshold adapter.
- [ ] Read/history/report classification contracts including manual externally calculated commission.

## Implementation procedure

1. Authorize canonical agents.topup_balance, agents.deduct_balance, ledger.adjust and commission.post permissions with fresh MFA.
2. Require amount/currency/direction, stable operation_reference and exact payload binding; reserve agent/period batch identity for commission.
3. Require the documented reason/evidence fields and commission calculation-period reference; record off-platform funding reference hygiene.
4. Apply optional dual approval only when the configured threshold/policy requires it, consuming approval in the executing transaction.
5. Acquire admission and canonical account locks, guard debit AVAILABLE, append once and update projection/audit/outbox together.
6. Expose through ratified API contracts after E5 response-idempotency middleware is integrated; flag any commission route omitted by compact API catalogs for owner contract completion.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.05-AC01 | Replaying a top-up after cache expiry with the same permanent reference appends nothing. | NOT RUN |
| E3.05-AC02 | Reusing a staff reference with a changed direction or amount fails payload binding. | NOT RUN |
| E3.05-AC03 | A deduction exceeding AVAILABLE is rejected rather than queued or converted to negative balance. | NOT RUN |
| E3.05-AC04 | Duplicate commission batch/agent-period execution creates one credit only. | NOT RUN |
| E3.05-AC05 | A debit adjustment records mandatory evidence and leaves no partial audit/ledger state on rollback. | NOT RUN |
| E3.05-AC06 | Funding, commission and correction types remain separately classified and excluded from performance metrics as specified. | NOT RUN |

## UI and cross-team handoff

- Supply explicit credit/debit confirmation content, exact amount, reason/evidence fields, current four balances and immutable receipt.
- Commission UI accepts an externally calculated amount/period and history; no automatic formula or engine is implied.

## Boundary and prohibited shortcuts

No platform cash custody, physical-liquidity tracking, settlement engine or automatic commission engine is introduced. HTTP mutations remain closed until both idempotency kinds are integrated.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S028](../../../reference/source-guides/backend-04.md) | Flow 17 — ADMIN_TOPUP | section-level |
| [SRC020-S029](../../../reference/source-guides/backend-04.md) | Flow 18 — ADMIN_DEDUCTION | section-level |
| [SRC020-S030](../../../reference/source-guides/backend-04.md) | Flow 19 — COMMISSION_CREDIT | section-level |
| [SRC020-S031](../../../reference/source-guides/backend-04.md) | Flow 20 — ADJUSTMENT (credit / debit) | section-level |
| [SRC080-S011](../../../reference/source-guides/implementation-01.md) | E3 — Digital Float Ledger core | section-level |
| [SRC139-S053](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8. Agent Digital Float | section-level |
| [SRC139-S056](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.3 Prepayment model | section-level |
| [SRC139-S057](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.4 Top-up / deduction | section-level |
| [SRC139-S183](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 24. Commission | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
