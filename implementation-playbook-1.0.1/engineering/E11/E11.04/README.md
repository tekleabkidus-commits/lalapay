# E11.04 — In-app notifications, push and preference floors

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Build persistent user notices and optional device delivery without allowing critical assignments to be muted.

Parent stage: [E11](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E11.03](../E11.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Notification builder and versioned localized template registry.
- [ ] Persistent in-app inbox/read-state model with own-user scope.
- [ ] Browser/PWA push subscription lifecycle and isolated dispatcher.
- [ ] SaaS-floor/tenant/user preference resolver and delivery attempt logs.

## Implementation procedure

1. Map committed notification-worthy events to audience-specific persisted in-app records.
2. Apply SaaS non-disableable classes, tenant policy then user preferences, with critical assignment notices always retained.
3. Keep push/Telegram optional and treat sound/vibration as client rendering of notices rather than separate server channels.
4. Store push subscriptions securely with device ownership, revocation and expired-endpoint cleanup.
5. Render localized minimal-PII templates and valid authenticated portal deep links.
6. Record each delivery attempt status/latency/error with bounded channel-specific retries.
7. Ensure builder/channel failure is isolated from financial closures and provider recovery queues.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E11.04-AC01 | Tenant/user attempts to disable critical in-app assignment notices are rejected/ignored by policy. | NOT RUN |
| E11.04-AC02 | Optional push preference OFF prevents new push while in-app remains. | NOT RUN |
| E11.04-AC03 | Duplicate event does not produce duplicate persistent user notice beyond defined dedup semantics. | NOT RUN |
| E11.04-AC04 | Revoked/foreign push subscription cannot receive another user event. | NOT RUN |
| E11.04-AC05 | Push outage and template failure change no ledger/request state. | NOT RUN |
| E11.04-AC06 | Read/unread updates are own-user scoped and never acknowledge financial completion. | NOT RUN |

## UI and cross-team handoff

- Provide notification center, unread counts, preference locks, optional browser permission denied and stale subscription states.
- Sound/vibration respect user/browser constraints without replacing visible accessible notices.

## Boundary and prohibited shortcuts

A notification click opens authenticated portal detail; it never performs the underlying financial action.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| frontend/06 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/frontend-06.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../../reference/source-guides/frontend-07.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| qa/10 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) · [Section guide](../../../reference/source-guides/qa-10.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S019](../../../reference/source-guides/implementation-01.md) | E11 — Realtime, notifications, Manual Refresh, Telegram | section-level |
| [SRC139-S079](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A. Agent Portal Real-Time Updates and Manual Refresh | section-level |
| [SRC139-S085](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A.6 Notification channels | section-level |
| [SRC139-S086](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A.7 Critical assignment notifications | section-level |
| [SRC139-S098](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.9 Agent actionable request | section-level |
| [SRC139-S100](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.11 Agent-action SLA after payment submission | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
