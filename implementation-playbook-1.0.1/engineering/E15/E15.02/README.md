# E15.02 — Health aggregation and alert routing

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Build health measurements and escalation paths from real subsystem facts.

Parent stage: [E15](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E15.01](../E15.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Health source registry covering provider, queues, database, Redis and captures.
- [ ] Threshold/age/configuration versions and source freshness.
- [ ] Alert routing, acknowledgement and escalation evidence.
- [ ] Health API read models with tenant and platform scope boundaries.

## Implementation procedure

1. Implement every Health Center dimension from operations/02 using its actual source owner.
2. Expose callback/operation ambiguity, frozen work, PendingReversal age, outbox/recovery lag and capture backlog independently.
3. Include financial lock wait, capture exclusive hold, cancellation failures and missing coverage in the alert model.
4. Propagate tenant and correlation IDs while avoiding secrets or raw payment evidence in logs.
5. Separate unhealthy, unknown and stale status; do not invent a composite numeric health score.
6. Wire severity to the documented response role and runbook; test notification delivery and escalation on non-acknowledgement.
7. Link SaaS business operational views to these measurements without granting extra tenant mutation authority.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E15.02-AC01 | A stale metric source becomes unknown/stale instead of healthy zero. | NOT RUN |
| E15.02-AC02 | Seeded provider ambiguity, recovery lag and frozen-age breaches route correctly. | NOT RUN |
| E15.02-AC03 | Report watchdog failure suspends capture attempts and raises the appropriate incident. | NOT RUN |
| E15.02-AC04 | Tenant observers see only their own scoped metrics. | NOT RUN |
| E15.02-AC05 | Alert payloads contain usable correlations without credential or evidence leaks. | NOT RUN |

## UI and cross-team handoff

- U15 receives independent health cards, source timestamps, drilldowns and safe incident references.
- Business dashboard links to source health instead of calculating a new health score.

## Boundary and prohibited shortcuts

Alerts report system facts; they do not imply automatic financial remediation.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| operations/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) · [Section guide](../../../reference/source-guides/operations-02.md) |
| infrastructure/08 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/08-OBSERVABILITY.md) · [Section guide](../../../reference/source-guides/infrastructure-08.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S041](../../../reference/source-guides/backend-04.md) | 32. Audit & observability | section-level |
| [SRC080-S023](../../../reference/source-guides/implementation-01.md) | E15 — Reconciliation, Health Center, Emergency Controls | section-level |
| [SRC139-S100](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.11 Agent-action SLA after payment submission | section-level |
| [SRC139-S258](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 36. System Health Center | section-level |
| [SRC139-S356](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.16 Recovery-state accumulation | section-level |
| [SRC139-S377](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 48.4 Observability | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
