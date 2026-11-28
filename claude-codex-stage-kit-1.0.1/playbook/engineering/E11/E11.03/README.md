# E11.03 — Authoritative sync and Manual Refresh

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Reconcile resource versions, assignments, float and lifecycle after missing events or manual refresh.

Parent stage: [E11](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E11.02](../E11.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Scoped /sync/state endpoint with current versions and server_time.
- [ ] Resource dependency invalidation map for assignments/float/lifecycle/counters.
- [ ] Shared reconnect/manual-refresh orchestration contract.
- [ ] Rate-limited lightweight version read model and stale-client recovery fixtures.

## Implementation procedure

1. Define subscriber live scope using current authorization and assignment ownership.
2. Return authoritative current versions for assigned deposits/withdrawals, float, lifecycle, presence-relevant restriction and counters.
3. Use since cursor only to aid reconciliation, never as sole proof that missed data does not exist.
4. On reconnect compare versions, refetch stale resources and then resume streaming.
5. On Manual Refresh call the same synchronization mechanism with busy/success/failure/time-of-refresh feedback.
6. Never recreate a transaction, re-confirm a payment or call provider mutation from sync/refresh.
7. Rate-limit by session and keep version query cheap; handle foreign/removed/revoked resources with correct removal semantics.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E11.03-AC01 | Dropped assignment event is recovered through current-scope sync. | NOT RUN |
| E11.03-AC02 | Out-of-order older resource event never regresses a newer fetched view. | NOT RUN |
| E11.03-AC03 | Manual Refresh issues only reconciliation/read calls and zero mutation commands. | NOT RUN |
| E11.03-AC04 | Permission/assignment revocation removes stale resources after sync. | NOT RUN |
| E11.03-AC05 | Same event delivered across tabs converges on one authoritative state. | NOT RUN |
| E11.03-AC06 | Rate limit or sync outage preserves safe stale-state indication and no guessed balances. | NOT RUN |

## UI and cross-team handoff

- Provide connection/loading/reconciling/degraded/last-refreshed states and disabled unsafe actions while refresh is pending.
- Manual Refresh remains keyboard accessible and useful when realtime is unavailable.

## Boundary and prohibited shortcuts

Realtime numeric payloads never become local ledger arithmetic or permission authority.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
| frontend/06 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/frontend-06.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/frontend-08.md) |
| qa/10 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) · [Section guide](../../../reference/source-guides/qa-10.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S019](../../../reference/source-guides/implementation-01.md) | E11 — Realtime, notifications, Manual Refresh, Telegram | section-level |
| [SRC139-S079](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A. Agent Portal Real-Time Updates and Manual Refresh | section-level |
| [SRC139-S082](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A.3 Realtime is never financial authority | section-level |
| [SRC139-S083](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A.4 Manual Refresh | section-level |
| [SRC139-S084](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A.5 Realtime disconnection behavior | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
