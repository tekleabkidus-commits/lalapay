# E11.01 — Canonical event registry, envelopes and publisher

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Publish committed versioned facts with stable event identity and explicit consumer ownership.

Parent stage: [E11](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E10](../../E10/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Kernel event registry with current and additive release-2.0 names.
- [ ] Envelope schemas and audience-safe payload builders.
- [ ] Outbox publisher with retry/dedup/ordering assumptions.
- [ ] Event-to-consumer and notification-worthy map.

## Implementation procedure

1. Inventory every deposit, withdrawal, account, funding, feature and transfer producer introduced so far.
2. Use event_id/schema_version/public resource ref/resource_version/admitted occurred_at and tenant scope consistently.
3. Register canonical debt_write_off.case_changed, float_transfer.case_changed typed transitions and statement.revised schema_version2 tolerance for future producers.
4. Publish only committed outbox rows and never emit from a precommit domain action or browser event.
5. Implement bounded publisher retry with duplicate delivery safety and observable failures.
6. Keep payload minimal and build different own-party transfer projections rather than broadcasting both balances.
7. Assign at least one registered consumer or explicit future tolerance owner to every schema, with feature rollout sequencing.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E11.01-AC01 | Rollback before commit emits no event. | NOT RUN |
| E11.01-AC02 | Duplicate outbox delivery preserves one event identity and harmless consumer behavior. | NOT RUN |
| E11.01-AC03 | Envelope schema validates every current event type and known additive types. | NOT RUN |
| E11.01-AC04 | Numeric database IDs and unauthorized evidence/balances are absent from payloads. | NOT RUN |
| E11.01-AC05 | Future-tolerant consumers ignore unknown safe event schemas without crashing. | NOT RUN |
| E11.01-AC06 | Case lifecycle event cannot be mistaken for float movement. | NOT RUN |

## UI and cross-team handoff

- Provide event fixtures and resource invalidation maps for every UI query family.
- Explain that event state is a hint/version projection and detail must be fetched before decisions.

## Boundary and prohibited shortcuts

No invented debtwriteoff.* or per-transition float_transfer.* wire namespace; use domains/17 canonical names.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../../reference/source-guides/backend-03.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../../reference/source-guides/api-07.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S032](../../../reference/source-guides/database-02.md) | 5.14 `audit_events`, `transaction_state_events`, `outbox_messages` | section-level |
| [SRC080-S019](../../../reference/source-guides/implementation-01.md) | E11 — Realtime, notifications, Manual Refresh, Telegram | section-level |
| [SRC139-S079](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A. Agent Portal Real-Time Updates and Manual Refresh | section-level |
| [SRC139-S080](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A.1 Automatic realtime updates | section-level |
| [SRC139-S087](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A.8 Implementation architecture | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
