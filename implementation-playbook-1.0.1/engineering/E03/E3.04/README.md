# E3.04 — Implement account serialization, AVAILABLE and reservation primitives

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Centralize the four balance projections and reservation transitions so all future debit-direction decisions are serialized against PostgreSQL.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.03](../E3.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Account-lock and balance projection service returning ledger/exposure/hold/available values.
- [ ] Exposure and hard-hold creation/swap/release/convert primitives.
- [ ] Closed AVAILABLE-check catalog mapped to all debit-direction flow families.
- [ ] Readback/drill-down contracts and reservation hygiene detector queries.

## Implementation procedure

1. Compute AVAILABLE as ledger balance minus active exposure minus active holds under the account lock.
2. Expose one guard for every operation on backend/04's closed list, including future transfer/correction debit.
3. Implement exposure-to-hold swaps and downward partial-conversion accounting in one transaction.
4. Require account locking for releases combined with debit; use conservative lock-free releases only with a documented owner proof.
5. Keep withdrawal provider holds distinct from agent float hard holds; pending withdrawals never increase AVAILABLE.
6. Add terminal-parent/active-reservation and converted-link consistency detectors with alert metadata.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.04-AC01 | With balance 100, exposure 30 and hold 20, spendable availability is exactly 50. | NOT RUN |
| E3.04-AC02 | Two parallel 40-unit debits against 50 AVAILABLE permit at most one. | NOT RUN |
| E3.04-AC03 | Exposure 100 converted to hold 100 leaves AVAILABLE unchanged. | NOT RUN |
| E3.04-AC04 | A downward exposure split preserves exposure amount = hold amount + released amount. | NOT RUN |
| E3.04-AC05 | Releasing a reservation while another guarded debit runs never creates negative availability. | NOT RUN |
| E3.04-AC06 | A withdrawal's pending provider hold does not add agent float or create an agent deposit hold. | NOT RUN |

## UI and cross-team handoff

- Return server-computed Balance, Reserved for assigned deposits, Locked pending confirmation and Available now.
- Provide per-component source drill-down; a one-number widget must use Available now.

## Boundary and prohibited shortcuts

This stage supplies account/reservation primitives; E6–E8 own transaction state transitions and must extend tests at each actual call site.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S010](../../../reference/source-guides/backend-04.md) | 6. AVAILABLE float — formula and closed check list | section-level |
| [SRC080-S011](../../../reference/source-guides/implementation-01.md) | E3 — Digital Float Ledger core | section-level |
| [SRC139-S053](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8. Agent Digital Float | section-level |
| [SRC139-S055](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.2 Balance movement | section-level |
| [SRC139-S058](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.5 Negative balance | section-level |
| [SRC139-S092](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.3 Digital-float availability model | section-level |
| [SRC139-S099](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.10 Safe financial posting order | section-level |
| [SRC139-S218](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.4 PostgreSQL remains authoritative | section-level |
| [SRC139-S228](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.14 Canonical Financial Lock Order | section-level |
| [SRC139-S263](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.4 Financial concurrency | section-level |
| [SRC139-S297](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Finance | section-level |
| [SRC139-S309](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.5 Closed List of AVAILABLE-Float Checks | section-level |
| [SRC139-S321](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.10 Manual deposit competes with pending deposit exposure | section-level |
| [SRC139-S341](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.1 Credit-before-debit value creation | section-level |
| [SRC139-S366](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46. Financial Invariants | section-level |
| [SRC139-S368](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.2 Availability | section-level |
| [SRC139-S369](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.3 Holds/exposures | section-level |
| [SRC139-S400](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.21 PostgreSQL financial authority | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
