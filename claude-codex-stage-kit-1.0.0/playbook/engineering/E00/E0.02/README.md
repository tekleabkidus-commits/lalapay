# E0.02 — Scaffold the modular Laravel application and dependency rules

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Create module boundaries, application command/query conventions and enforced ownership so later financial code has one designated writer.

Parent stage: [E0](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E0.01](../E0.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Laravel module skeleton matching the canonical module inventory and namespace layout.
- [ ] Module registration and service-provider conventions with explicit contracts.
- [ ] Thin controller, Form Request, Policy, immutable DTO and query-handler examples.
- [ ] Dependency-lint configuration and intentionally invalid import fixtures.

## Implementation procedure

1. Create the Laravel project in the agreed application directory and record exact runtime/dependency versions in lockfiles.
2. Translate the canonical layer graph into module namespaces without moving business rules into Shared Support.
3. Register module contracts and one harmless health/query example through the application layer.
4. Implement strict typing, explicit writable-field lists and parameterized repository conventions.
5. Encode same-layer exceptions, read-only reporting boundaries, FloatLedger-only append ownership and FeatureGate-only feature checks.
6. Add ownership rules for financial, security, cross-tenant and migration code so relevant reviews are visible in the delivery workflow.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E0.02-AC01 | A controller containing a query or transaction is rejected by the architectural review/static rule. | NOT RUN |
| E0.02-AC02 | A foreign Eloquent-model import across module ownership fails dependency lint. | NOT RUN |
| E0.02-AC03 | A Reporting write to a financial table fails the read-side boundary fixture. | NOT RUN |
| E0.02-AC04 | A financial observer with writes and a queued listener that mutates money fail lint. | NOT RUN |
| E0.02-AC05 | The permitted application-to-lower-contract health example resolves without circular module loading. | NOT RUN |

## UI and cross-team handoff

- Publish API contract generation location and the module owning each surface.
- Reserve separate agent portal, tenant backoffice, SaaS administration and checkout applications as specified; no functional payment screen is built.

## Boundary and prohibited shortcuts

Module names and allowed edges come from the baseline; do not create upward dependencies temporarily to unblock a feature.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| backend/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/01-BACKEND-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/backend-01.md) |
| backend/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/02-LARAVEL-MODULE-STRUCTURE.md) · [Section guide](../../../reference/source-guides/backend-02.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../../reference/source-guides/backend-03.md) |
| implementation/02 | 1.2.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/02-MODULE-DEPENDENCY-MAP.md) · [Section guide](../../../reference/source-guides/implementation-02.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../../reference/source-guides/implementation-03.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
