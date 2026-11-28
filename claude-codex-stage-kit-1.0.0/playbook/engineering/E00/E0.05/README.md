# E0.05 — Create shared errors, correlation, audit and transactional outbox append contracts

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Give every future command a stable response/error vocabulary and a pure-database audit/outbox write path.

Parent stage: [E0](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E0.04](../E0.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Error envelope mapper with typed domain exceptions and safe validation detail.
- [ ] Correlation middleware propagated into command DTOs, structured logs and event envelopes.
- [ ] Append-only audit and transaction-state-event writer interfaces plus minimal schema needed by foundation commands.
- [ ] Transactional outbox append interface/storage contract; transport publication explicitly scheduled in E5.

## Implementation procedure

1. Map known validation, forbidden, tenant mismatch, stale version and infrastructure exceptions to existing catalog codes.
2. Establish server-generated correlation identifiers and safe propagation rules for inbound identifiers.
3. Build JSON logging with redaction at the logging boundary for secrets, authorization headers, PII and raw bodies.
4. Create the audit write API with actor realm, tenant, reason, evidence references and before/after snapshots where relevant.
5. Provide a DB-only outbox insert operation that can participate in the caller's transaction without invoking a queue.
6. Write a test command that commits its owned state, audit and outbox record together and returns the standard envelope.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E0.05-AC01 | Invalid input returns the stable catalog envelope without SQL, stack traces or secrets. | NOT RUN |
| E0.05-AC02 | Rollback of the test command removes its state, audit and outbox insert together. | NOT RUN |
| E0.05-AC03 | A committed command records the same correlation ID in response, log and audit. | NOT RUN |
| E0.05-AC04 | An authorization header or raw payment identifier in input is redacted in diagnostic output. | NOT RUN |
| E0.05-AC05 | A direct queue dispatch or network call from the transaction fixture is rejected. | NOT RUN |

## UI and cross-team handoff

- Publish typed success/error envelopes and safe field-validation examples for frontend API clients.
- Provide correlation/support reference display rules and distinguish retryable failures from commands needing refreshed state.

## Boundary and prohibited shortcuts

E0 supplies DB write contracts and basic storage needed by later stages; publisher workers and domain-specific financial event catalogs are delivered by their owners.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| api/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/01-API-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/api-01.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../../reference/source-guides/api-09.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../../reference/source-guides/backend-03.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| backend/10 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/10-ERROR-HANDLING.md) · [Section guide](../../../reference/source-guides/backend-10.md) |
| domains/21 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) · [Section guide](../../../reference/source-guides/domains-21.md) |
| database/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-09.md) |
| infrastructure/08 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/08-OBSERVABILITY.md) · [Section guide](../../../reference/source-guides/infrastructure-08.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
