# E11.06 — Telegram delivery, masking and channel isolation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver optional assignment/status alerts through bounded tenant-specific queues without widening the trust boundary.

Parent stage: [E11](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E11.05](../E11.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] TelegramDispatcher with isolated queue:telegram and per-tenant client/version cache.
- [ ] Minimal-PII localized notification templates and safe public-ref portal links.
- [ ] Rate ceiling/retry-after/backoff/circuit behavior.
- [ ] Stale connection handling, delivery logs and in-app relink notice.

## Implementation procedure

1. Send through tenant bot selected by TenantContext and current token version.
2. Apply feature/preference at delivery entry so OFF stops new Telegram deliveries while retaining connections.
3. Render only permitted event class, resource ref, own assignment amount per policy and masked counterparties.
4. Exclude full player IDs, destinations/accounts, bank references, staff identities and risk evidence.
5. Honor 429 retry-after and bounded 5xx backoff with per-tenant rate limits.
6. Mark blocked-bot/deleted-account connections stale and notify in portal to relink.
7. Open channel circuit/health alert on sustained failure while critical in-app and provider recovery remain functional.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E11.06-AC01 | Template field scan detects forbidden PII and external transaction references. | NOT RUN |
| E11.06-AC02 | Telegram token rotation invalidates cached client credentials. | NOT RUN |
| E11.06-AC03 | Per-tenant rate limiting cannot starve another tenant indefinitely. | NOT RUN |
| E11.06-AC04 | 429 respects retry-after and retry ceiling; permanent blocked connection stops futile retries. | NOT RUN |
| E11.06-AC05 | Sustained Telegram outage leaves financial throughput/state unchanged. | NOT RUN |
| E11.06-AC06 | Feature OFF stops new deliveries without deleting numeric connection history. | NOT RUN |

## UI and cross-team handoff

- Provide channel degraded/stale/relink feedback in portal and authorized staff bot health view.
- Delivered message carries only a portal route and safe public transaction reference.

## Boundary and prohibited shortcuts

No Telegram response, delivery receipt or button callback can mark a payment processed, approve funding or change availability/lifecycle.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/16 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/16-TELEGRAM.md) · [Section guide](../../../reference/source-guides/domains-16.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| operations/08 | 1.1.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/08-QUEUE-BACKLOG-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-08.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../../reference/source-guides/security-08.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-12.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S019](../../../reference/source-guides/implementation-01.md) | E11 — Realtime, notifications, Manual Refresh, Telegram | section-level |
| [SRC139-S066](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 10. Agent Telegram Notification Linking | section-level |
| [SRC139-S069](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 10.3 Personal notifications | section-level |
| [SRC139-S070](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 10.4 Telegram is not transaction authority | section-level |
| [SRC139-S085](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A.6 Notification channels | section-level |
| [SRC139-S394](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.15 Telegram | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
