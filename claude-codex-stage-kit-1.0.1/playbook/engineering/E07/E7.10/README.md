# E7.10 — Hold horizon, renewal, revocation and release evidence

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Complete the hold-lifetime regime and the state-by-state authenticated provider revocation behavior.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.09](../E7.09/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Continuous hold-horizon worker with capability-supported renewal.
- [ ] State-by-revocation dispatcher and content-validation contradiction path.
- [ ] Initial/redirect minimum-headroom gate fixtures shared with E10.
- [ ] Complete withdrawal release/credit conservation and operational handoff evidence.

## Implementation procedure

1. Snapshot hold_expires_at and reject routing candidates below tenant_min_hold_headroom in both stages.
2. Cancel held/assigned rows approaching horizon while hold is provably live; freeze PROCESSING; preserve post-payout protection.
3. Attempt renewal only where capability explicitly supports it, outside financial locks with persisted operation recovery.
4. Authenticate/deduplicate revocation and verify tenant/reference/amount/currency before applying any disposition.
5. HOLD_PENDING becomes HOLD_FAILED; held/assigned cancellation uses the event itself as finality and sends no release call.
6. PROCESSING freezes with PROVIDER_HOLD_REVOKED; claimed/confirm/recovery routes to Flow 24 with lapsed disposition.
7. Already frozen, exception, cancellation or terminal states retain revocation as case evidence without unauthorized transition.
8. Verify every actor/state/revocation path, concurrency race, finality-kind and writer-admission correction hook; deliver E10/E11/E14 consumer fixtures.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.10-AC01 | Every domains/25 state row has a revocation fixture with exactly the expected transition/no-op. | NOT RUN |
| E7.10-AC02 | Revocation versus claim chooses freeze or later exception and never releases after payout. | NOT RUN |
| E7.10-AC03 | Revocation cancellation records one release-grade event and makes zero provider release calls. | NOT RUN |
| E7.10-AC04 | Insufficient hold horizon rejects initial and redirected candidates. | NOT RUN |
| E7.10-AC05 | Horizon cancellation versus player cancel yields one cause and one release. | NOT RUN |
| E7.10-AC06 | Revocation with wrong amount/currency is MISMATCH, P1 and no financial effect. | NOT RUN |
| E7.10-AC07 | All terminal normal/exception credit states conserve exactly one credit across both types; cancelled paths have exactly one release-grade artifact. | NOT RUN |

## UI and cross-team handoff

- Supply safe provider_cancelled/player_cancelled projections, staff horizon/renewal evidence and stale-action fixtures.
- Mark live routing and delivery verification as downstream E10/E11 work while making all protection contracts executable now.

## Boundary and prohibited shortcuts

No hold-horizon, emergency or revocation worker may auto-cancel frozen/claimed/exception states or treat provider occurrence time as admitted ledger/finality time.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../../reference/source-guides/domains-25.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../../reference/source-guides/backend-06.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../../reference/source-guides/api-07.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S021](../../../reference/source-guides/backend-04.md) | Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED) | section-level |
| [SRC029-S050](../../../reference/source-guides/database-02.md) | Addendum (R-005) — typed tenant settings added by the audit corrections | section-level |
| [SRC032-S014](../../../reference/source-guides/database-05.md) | 9. Concurrency | section-level |
| [SRC032-S018](../../../reference/source-guides/database-05.md) | 13. Tests / acceptance criteria | section-level |
| [SRC080-S015](../../../reference/source-guides/implementation-01.md) | E7 — Withdrawals | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S363](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 43. Definition of Done — Financial Transaction | section-level |
| [SRC139-S366](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46. Financial Invariants | section-level |
| [SRC139-S367](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.1 Ledger | section-level |
| [SRC139-S370](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.4 Financial finality | section-level |
| [SRC139-S371](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.5 V4 Additional Financial / State Invariants | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
