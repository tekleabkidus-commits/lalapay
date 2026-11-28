# E1.02 — Create idempotent tenant provisioning and seed verification

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Provision currency/timezone, settings and onboarding seed contracts atomically while retaining honest readiness status for later dependencies.

Parent stage: [E1](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E1.01](../E1.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Tenant/currency/branding/settings baseline migrations and composite constraints.
- [ ] Idempotent provisioning command with persisted seed-version/checklist records.
- [ ] Verification response listing completed, absent and failed seed groups.
- [ ] Synthetic two-tenant fixtures without production credentials or invented provider certification.

## Implementation procedure

1. Create tenant identity with one enabled operating currency; seed the catalog but enable only ETB for V1.
2. Validate timezone identifiers and currency immutability after tenant creation.
3. Define seed groups for protected withdrawal reasons, default templates, settings, method adoption, grant boundaries, branding and report-checkpoint bootstrap.
4. Execute available seed groups transactionally and make reruns complete missing artifacts without rewriting existing policy history.
5. Expose itemized verification through the internal/SaaS contract using owner-defined permissions once E2 is integrated.
6. Represent provider certification, two-person coverage, origins and agent onboarding as future checklist prerequisites rather than pre-marking them complete.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E1.02-AC01 | Repeating tenant creation with the same intent produces one tenant and no duplicate protected seeds. | NOT RUN |
| E1.02-AC02 | A failure midway through an atomic seed group rolls back that group and a retry completes safely. | NOT RUN |
| E1.02-AC03 | A disabled currency or unsupported column scale cannot be selected. | NOT RUN |
| E1.02-AC04 | Changing operating currency after creation is rejected. | NOT RUN |
| E1.02-AC05 | An onboarding verification response reports missing certification and authorization coverage and cannot activate the tenant. | NOT RUN |

## UI and cross-team handoff

- Provide the SaaS onboarding checklist with seed results, missing prerequisite descriptions and safe retry behavior.
- Show operating currency as immutable after creation and distinguish saved configuration from readiness.

## Boundary and prohibited shortcuts

Reason catalogs and role mechanisms owned by E2/E7 are registered as seed contracts here; this stage cannot claim full tenant activation before those owners deliver.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../../reference/source-guides/domains-01.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| domains/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) · [Section guide](../../../reference/source-guides/domains-11.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S019](../../../reference/source-guides/database-02.md) | 5.1 `tenants` | section-level |
| [SRC080-S009](../../../reference/source-guides/implementation-01.md) | E1 — Tenancy & TenantContext | section-level |
| [SRC139-S011](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3. Multi-Tenant Hierarchy | section-level |
| [SRC139-S014](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.3 Tenant | section-level |
| [SRC139-S293](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Platform/Tenant | section-level |
| [SRC139-S295](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Player | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
