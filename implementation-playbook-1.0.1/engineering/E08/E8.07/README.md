# E8.07 — Atomic transfer posting and recipient recovery

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flow 25 normal posting as one paired pure-DB transaction, with complete obligations/version revalidation.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8.06](../E8.06/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Flow 25 normal-confirm service with hierarchy and two-account lock ordering.
- [ ] Paired FT-OUT/FT-IN ledger postings and POSTED coherence guard.
- [ ] Immutable execution-day transfer cap records and actor-owned replay receipt.
- [ ] Recipient Flow 23 recovery plus audience-specific committed result/events.

## Implementation procedure

1. Acquire report admission, shared registered hierarchy gate, required transfer rows then all accounts ascending before any append.
2. Revalidate creator-bound intent hash, MFA, relationship version, lifecycle, feature, policy, preview versions and applicable emergency scopes.
3. Check source AVAILABLE, no source OUTSTANDING debt and atomic transfer daily amount/count headroom.
4. Sample admitted confirmed_at and persist cap_day/settings/window; failed/draft/retry attempts consume none.
5. Append opposite TRANSFER_OUT and TRANSFER_IN legs with permanent <FT>-OUT/<FT>-IN operation refs and null provider/finality/reversal links.
6. Evaluate destination outstanding obligations full-or-stop through Flow 23 where the approved risk policy applies; do not consume written-off obligations when E13 later exists.
7. Commit both legs, recovery entries, account projections, POSTED and audit/outbox together.
8. Return original posted receipt for permanent-intent replay without reevaluating normal creation gates or rescanning new obligations.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.07-AC01 | 30,000/2,000 balances and transfer 5,000 yield 25,000/7,000 and unchanged combined 32,000. | NOT RUN |
| E8.07-AC02 | Balance 30,000 minus exposures 23,000 and holds 3,000 rejects a 5,000 transfer. | NOT RUN |
| E8.07-AC03 | Opposite account-ID directions and reparent-versus-confirm cannot deadlock or use stale hierarchy. | NOT RUN |
| E8.07-AC04 | Crash between either append rolls back both account projections and transfer state. | NOT RUN |
| E8.07-AC05 | Duplicate after credential rotation/cache expiry returns one original posted transfer. | NOT RUN |
| E8.07-AC06 | Approved frozen child example 500+5,000−4,000 yields 1,500 and keeps RISK_FROZEN. | NOT RUN |
| E8.07-AC07 | Two transfers competing for last funds/daily headroom cannot over-consume either resource. | NOT RUN |

## UI and cross-team handoff

- Provide clear FT receipt and gross transfer amount; parent sees only own committed balance.
- Recipient/staff can see separate recovery lines and true spendable result, never misleading gross balance credit.

## Boundary and prohibited shortcuts

No provider network operation, funding/revenue classification, independent leg reversal or public DP/WD/MD feed widening occurs.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC010-S011](../../../reference/source-guides/api-04.md) | 8. Direct-child transfer contract (CHG-0007) | section-level |
| [SRC020-S035](../../../reference/source-guides/backend-04.md) | 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction | section-level |
| [SRC029-S036](../../../reference/source-guides/database-02.md) | 5.18 Parent/sub-agent transfers (owner domains/31) | section-level |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |
| [SRC139-S228](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.14 Canonical Financial Lock Order | section-level |
| [SRC139-S309](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.5 Closed List of AVAILABLE-Float Checks | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
