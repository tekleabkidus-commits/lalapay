# E0.05 — Create shared errors, correlation, audit and transactional outbox append contracts

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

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
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| api/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/01-API-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/api-01.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../../reference/source-guides/api-09.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../../reference/source-guides/backend-03.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| backend/10 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/10-ERROR-HANDLING.md) · [Section guide](../../../reference/source-guides/backend-10.md) |
| domains/21 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) · [Section guide](../../../reference/source-guides/domains-21.md) |
| database/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-09.md) |
| infrastructure/08 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/08-OBSERVABILITY.md) · [Section guide](../../../reference/source-guides/infrastructure-08.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S041](../../../reference/source-guides/backend-04.md) | 32. Audit & observability | section-level |
| [SRC020-S045](../../../reference/source-guides/backend-04.md) | 36. Implementation notes | section-level |
| [SRC029-S032](../../../reference/source-guides/database-02.md) | 5.14 `audit_events`, `transaction_state_events`, `outbox_messages` | section-level |
| [SRC032-S015](../../../reference/source-guides/database-05.md) | 10. Audit & events | section-level |
| [SRC080-S008](../../../reference/source-guides/implementation-01.md) | E0 — Foundation & CI skeleton | section-level |
| [SRC139-S214](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29. Technology, Laravel, and Laravel Cloud Standards | section-level |
| [SRC139-S220](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.6 Laravel queues / Laravel Cloud queues | section-level |
| [SRC139-S224](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.10 API standards | section-level |
| [SRC139-S226](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.12 Pure-DB Financial Transaction Rule | section-level |
| [SRC139-S230](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30. API Reliability | section-level |
| [SRC139-S234](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.4 Transactional outbox/inbox | section-level |
| [SRC139-S237](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.7 External API errors | section-level |
| [SRC139-S257](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 35. Audit Logging | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S266](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.7 PII/account data minimization | section-level |
| [SRC139-S291](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.21 Cross-Tenant Existence Response Uniformity | section-level |
| [SRC139-S302](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Risk/Audit | section-level |
| [SRC139-S339](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.28 Foreign tenant ID vs nonexistent ID | section-level |
| [SRC139-S377](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 48.4 Observability | section-level |
| [SRC139-S409](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.30 Laravel Financial Side-Effect Boundary | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
