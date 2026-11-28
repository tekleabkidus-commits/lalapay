# E0.03 — Configure local, CI and non-production environments

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make runtime configuration reproducible, isolate secrets and establish the target environment's network, database and worker assumptions.

Parent stage: [E0](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E0.02](../E0.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Sanitized environment-variable reference with purpose, owner and required/optional status.
- [ ] Local and CI service definitions for PostgreSQL, Redis and object-storage test substitutes.
- [ ] Secret-store references and rotation-ready configuration contracts.
- [ ] Environment isolation and startup/readiness checks for application and future workers.

## Implementation procedure

1. Record supported PHP extensions, Composer, Node, PostgreSQL and Redis compatibility before choosing locked versions.
2. Use config files as the only readers of environment variables and supply safe example values without credentials.
3. Separate the canonical local, ci, staging and production infrastructure planes and their connection identities, storage, secrets and callback URLs. SANDBOX/PRODUCTION is separate provider-integration metadata, not an additional long-lived infrastructure plane; local/ci use FakeProvider, and production integration rows are confined to production.
4. Configure PostgreSQL application, migration and read-only connections independently; require TLS and target-compatible pooling settings where applicable.
5. Define queue timeout/retry margins, timezone/UTC settings, storage prefixes and logging destinations as configuration.
6. Boot the health slice under local and CI configurations and document non-production deployment prerequisites without assuming external accounts are already provisioned.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E0.03-AC01 | Config caching preserves application behavior and runtime code contains no env() calls outside config. | NOT RUN |
| E0.03-AC02 | A missing required secret fails startup clearly without printing its value. | NOT RUN |
| E0.03-AC03 | Test credentials cannot authenticate to production-like endpoints or storage namespaces. | NOT RUN |
| E0.03-AC04 | Database or Redis unavailability produces the documented readiness/degraded status rather than an unhandled secret-bearing trace. | NOT RUN |
| E0.03-AC05 | UTC timestamp handling is stable when the host timezone differs from the tenant timezone. | NOT RUN |

## UI and cross-team handoff

- Provide environment labels and base URL configuration for each frontend build.
- Sandbox indicators must be explicit in future administrative and checkout surfaces; no live credentials appear in browser assets.

## Boundary and prohibited shortcuts

This stage configures delivery infrastructure; it does not authorize production traffic or invent real provider endpoint details.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| infrastructure/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/01-LARAVEL-CLOUD-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-01.md) |
| infrastructure/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) · [Section guide](../../../reference/source-guides/infrastructure-02.md) |
| infrastructure/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/03-NETWORK-AND-EDGE.md) · [Section guide](../../../reference/source-guides/infrastructure-03.md) |
| infrastructure/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/04-POSTGRESQL-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-04.md) |
| infrastructure/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-05.md) |
| infrastructure/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-06.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../../reference/source-guides/implementation-03.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S008](../../../reference/source-guides/implementation-01.md) | E0 — Foundation & CI skeleton | section-level |
| [SRC139-S214](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29. Technology, Laravel, and Laravel Cloud Standards | section-level |
| [SRC139-S215](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.1 Locked technology direction | section-level |
| [SRC139-S219](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.5 Redis role | section-level |
| [SRC139-S221](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.7 Laravel Cloud deployment architecture | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S262](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.3 Secrets | section-level |
| [SRC139-S269](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.10 Time authority | section-level |
| [SRC139-S283](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.13 Infrastructure exposure | section-level |
| [SRC139-S399](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.20 Laravel + Laravel Cloud | section-level |
| [SRC139-S414](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 51. Laravel / Laravel Cloud Verification Notes | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
