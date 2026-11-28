# E6.05 — Customized confirmation and historical cap delta

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flows 3 and 4 with immutable requested amount, confirmed-amount equality and correct daily allowance attribution.

Parent stage: [E6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6.04](../E6.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Shared exact/downward/upward normalization and maximum validation.
- [ ] Atomic downward exposure split and upward AVAILABLE/headroom validation.
- [ ] Immutable customization metadata including type, difference, percent and delta day.
- [ ] Distinct requested/credited reporting and fraud-signal contract.

## Implementation procedure

1. Parse C using E3 Money; normalize C=R to NONE and reject zero/negative or excessive precision.
2. Recheck current method/tenant/agent maxima while permitting genuinely received downward C below creation minimum.
3. For downward C convert only C into hold and release R-C against the stored assignment day.
4. For upward C recheck both AVAILABLE delta and confirmation-day deposit_daily_amount headroom before hold/intent creation.
5. Sample admitted event time after locks and persist delta_cap_day/settings/window only for an accepted positive delta.
6. On a rejected upward change preserve PAYMENT_SUBMITTED, R exposure, original assignment and zero new cap/hold/provider intent.
7. Send exactly C to provider and bind C to hold, debit and immutable metadata; definitive failure releases R/delta on their original days.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E6.05-AC01 | 2,000 Monday to 2,500 Tuesday with 600 Tuesday headroom consumes 2,000 Monday plus 500 Tuesday. | NOT RUN |
| E6.05-AC02 | The same example with 400 headroom rejects with no new hold, delta consumption or provider operation. | NOT RUN |
| E6.05-AC03 | 2,000 to 1,500 across midnight releases 500 Monday and adds no Tuesday allowance. | NOT RUN |
| E6.05-AC04 | Exact versus upward racing confirmation produces one outcome and one debit. | NOT RUN |
| E6.05-AC05 | Upward confirm versus admin deduction preserves AVAILABLE and provider-call-free rejection. | NOT RUN |
| E6.05-AC06 | All accepted cases satisfy hold=provider credit=ledger debit=C; requested amount/account/reference never change. | NOT RUN |

## UI and cross-team handoff

- Show R, C, derived difference and accurate own-float impact before submission.
- Display truthful cap/float failure copy and requested-versus-credited terminal amounts without suggesting false confirmation or payment splitting.

## Boundary and prohibited shortcuts

Customization is a CONFIRMED attribute, never a new state; no shortcut may falsify cash facts or bypass a cap with a manual deposit.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-08.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |
| database/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/04-DEPOSIT-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-04.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S014](../../../reference/source-guides/backend-04.md) | Flow 3 — Downward customized deposit | section-level |
| [SRC020-S015](../../../reference/source-guides/backend-04.md) | Flow 4 — Upward customized deposit | section-level |
| [SRC080-S014](../../../reference/source-guides/implementation-01.md) | E6 — Deposits | section-level |
| [SRC139-S098](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.9 Agent actionable request | section-level |
| [SRC139-S105](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 13. Customized Deposits | section-level |
| [SRC139-S106](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 13.1 Financial treatment | section-level |
| [SRC139-S107](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Downward customization | section-level |
| [SRC139-S108](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Upward customization | section-level |
| [SRC139-S313](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.2 Player requests 1,000 but pays 500 | section-level |
| [SRC139-S320](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.9 Upward customized deposit exceeds available float | section-level |
| [SRC139-S349](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.9 Customized Deposit abuse | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
