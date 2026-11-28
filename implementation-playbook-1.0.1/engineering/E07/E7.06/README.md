# E7.06 — Payout claim and provider confirmation finality

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flows 11 and 12 so reporting external payout permanently closes ordinary cancellation/redirect paths.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.04](../E7.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Payout claim command with mandatory registry reference and snapshotted proof requirement.
- [ ] Structural PAYOUT_CLAIMED state boundary and confirm operation intent.
- [ ] Shared provider-confirm finality/recovery closure.
- [ ] Cross-credit-type exclusivity guard and own committed-float projection.

## Implementation procedure

1. Require current assignee, PROCESSING, matching assignment_version and valid payout reference.
2. Enforce snapshotted payout-proof threshold/requirement and private proof availability policy.
3. In one admitted commit bind payout reference, claim state, confirm intent and state/audit/outbox records.
4. Exclude PAYOUT_CLAIMED and later states in every ordinary cancel/redirect CAS.
5. Execute provider confirm outside closures and preserve hold when response is ambiguous.
6. On proven success guard against both normal and exception credit types, append one WITHDRAWAL_CREDIT and enter CONFIRMED.
7. Run Flow 23 inside the same account lock if receiving agent is RISK_FROZEN, then emit net committed balance.
8. Send definitive post-payout failure to E7.09 Flow 24, never to ordinary cancellation.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.06-AC01 | Two claims with different references produce one claim and one operation. | NOT RUN |
| E7.06-AC02 | Reused payout reference across transactions is rejected without financial mutation. | NOT RUN |
| E7.06-AC03 | Stale-assignment claim fails even when the former agent still has the detail page open. | NOT RUN |
| E7.06-AC04 | Ambiguous confirm never releases hold, credits float automatically or reassigns. | NOT RUN |
| E7.06-AC05 | Provider callback/recovery race posts one credit and runs obligations once. | NOT RUN |
| E7.06-AC06 | Normal confirmation cannot post if an exception credit already exists for the same withdrawal. | NOT RUN |

## UI and cross-team handoff

- Claim screen must state that cash was already sent, require the actual payout reference and show authoritative result/recovery status.
- Float update shows the post-recovery committed amount; the player continues to see safe Processing until finality.

## Boundary and prohibited shortcuts

A claim is agent evidence, not provider finality; no normal credit merely because a payout reference was entered.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC010-S007](../../../reference/source-guides/api-04.md) | 4. Worked example — `POST /withdrawals/{ref}/claim-payout` | section-level |
| [SRC020-S022](../../../reference/source-guides/backend-04.md) | Flow 11 — Withdrawal payout claim (PAYOUT_CLAIMED) | section-level |
| [SRC020-S023](../../../reference/source-guides/backend-04.md) | Flow 12 — Withdrawal provider finalization | section-level |
| [SRC032-S006](../../../reference/source-guides/database-05.md) | 3. `withdrawal_requests` — column semantics and write timeline | section-level |
| [SRC032-S007](../../../reference/source-guides/database-05.md) | 3.1 Status × satellite/side-effect map (reconciliation contract) | section-level |
| [SRC032-S017](../../../reference/source-guides/database-05.md) | 12. Edge cases / failure modes | section-level |
| [SRC080-S015](../../../reference/source-guides/implementation-01.md) | E7 — Withdrawals | section-level |
| [SRC139-S055](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.2 Balance movement | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S124](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.5 Agent workflow | section-level |
| [SRC139-S125](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.6 PAYOUT_CLAIMED lock | section-level |
| [SRC139-S133](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.14 Provider confirmation ambiguity after agent has paid | section-level |
| [SRC139-S327](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.16 Agent already paid then attempts cancel | section-level |
| [SRC139-S328](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.17 Provider confirm times out after payout | section-level |
| [SRC139-S342](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.2 False withdrawal confirmation | section-level |
| [SRC139-S344](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.4 Cancellation after payout | section-level |
| [SRC139-S354](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.14 External reference reuse | section-level |
| [SRC139-S388](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.9 Withdrawal payout transaction ID | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
