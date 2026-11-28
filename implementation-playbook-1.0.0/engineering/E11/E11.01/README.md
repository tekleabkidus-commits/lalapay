# E11.01 — Canonical event registry, envelopes and publisher

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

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
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../../reference/source-guides/backend-03.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../../reference/source-guides/api-07.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
