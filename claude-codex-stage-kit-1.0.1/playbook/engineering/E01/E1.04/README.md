# E1.04 — Provide tenant method adoption, structured branding and audited SaaS context

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver non-financial tenant configuration and the narrowly scoped cross-tenant access mechanism required for administration.

Parent stage: [E1](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E1.03](../E1.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] SaaS payment-method catalog and tenant adoption/configuration models.
- [ ] Structured branding schema with asset references and safe validation.
- [ ] CrossTenantRepository/SaaSContext contract with explicit capability and audit requirements.
- [ ] Tenant-scoped cache, object-key and download-authorization helper contracts.

## Implementation procedure

1. Keep global method definitions separate from tenant enablement and validate only adopted enabled methods.
2. Accept branding text/color/asset fields from an allowlist and reject raw HTML/script content.
3. Declare private environment/class/tenant/entity/UUID file-key and Files upload/read interfaces only; real branding uploads remain unavailable until E2.07 provides the authorized upload, synchronous immutable digest and scanned-availability service.
4. Implement audited explicit single-tenant impersonation/context binding and dedicated cross-tenant read repositories.
5. Keep ordinary tenant scopes active inside SaaSContext; enumerate permitted SaaS mutation commands separately.
6. Wire capability checks to the E2 authorization adapter when available and fail closed in its absence.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E1.04-AC01 | Disabling a tenant method does not mutate an existing payment-account or transaction snapshot fixture. | NOT RUN |
| E1.04-AC02 | HTML/script-bearing branding input is rejected or safely handled by its defined field contract. | NOT RUN |
| E1.04-AC03 | A tenant-A signed-download request cannot access a tenant-B object key. | NOT RUN |
| E1.04-AC04 | An unprivileged SaaS actor cannot enter cross-tenant reads. | NOT RUN |
| E1.04-AC05 | A legitimate cross-tenant read records actor, capability, reason and filters while normal tenant repositories remain scoped. | NOT RUN |

## UI and cross-team handoff

- Provide separate global-catalog and tenant-method views and preview-safe branding fields.
- Administrative tenant switching must be explicit and visibly bounded; no selector silently grants cross-tenant permission.

## Boundary and prohibited shortcuts

E1 declares the branding Files interface only. E2.07 supplies the secure generic upload/evidence lifecycle and E5 its running scan/cleanup transport; no unauthenticated, unscanned or public-bucket branding upload/read is enabled here, and SaaS visibility is not financial mutation authority.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../../reference/source-guides/domains-01.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |
| security/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) · [Section guide](../../../reference/source-guides/security-04.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../../reference/source-guides/security-08.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S009](../../../reference/source-guides/implementation-01.md) | E1 — Tenancy & TenantContext | section-level |
| [SRC139-S014](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.3 Tenant | section-level |
| [SRC139-S024](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 4. Tenant White-Label Customization | section-level |
| [SRC139-S025](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 4.1 Branding | section-level |
| [SRC139-S052](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 7. Payment Methods | section-level |
| [SRC139-S276](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.6 XSS | section-level |
| [SRC139-S293](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Platform/Tenant | section-level |
| [SRC139-S330](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.19 Payment method disabled globally/tenant-wide | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
