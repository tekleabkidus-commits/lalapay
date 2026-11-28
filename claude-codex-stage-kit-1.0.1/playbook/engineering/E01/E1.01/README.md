# E1.01 — Enforce TenantContext in HTTP, jobs, schedulers and CLI

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement the four tenant-isolation defenses and prove context cannot leak between requests or reused workers.

Parent stage: [E1](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E0](../../E00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Container-scoped TenantContext binding/clearing API and BelongsToTenant model scope.
- [ ] Credential-derived middleware contracts for agent, tenant staff, provider and checkout session surfaces.
- [ ] TenantAwareJob, scheduler iteration and explicit CLI context base classes.
- [ ] Uniform scoped resource binding and composite-tenant relationship test harness.

## Implementation procedure

1. Derive tenant identity from authenticated server-side credentials/session rows before any controller or tenant query.
2. Reject a disagreeing payload/header tenant ID and record a security event instead of changing context.
3. Apply a throwing global scope and fill/validate tenant_id on every tenant-scoped write.
4. Restrict raw SQL to parameterized tenant-aware repositories and verify model-to-tenant-table parity.
5. Bind context once per request/job/chunk and clear it in finally paths, including exceptions and cancellation.
6. Require explicit --tenant or audited SaaSContext for operational commands and add tenant prefixes to cache/storage/channel helpers.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E1.01-AC01 | A tenant-scoped query without context throws MissingTenantContext rather than returning empty or all rows. | NOT RUN |
| E1.01-AC02 | A foreign-tenant ID and a nonexistent ID have indistinguishable safe 404 responses. | NOT RUN |
| E1.01-AC03 | A mismatched tenant relationship fails its composite FK even if application validation is bypassed. | NOT RUN |
| E1.01-AC04 | A failed tenant-A job followed by tenant-B work on the same worker exposes no A data. | NOT RUN |
| E1.01-AC05 | A request-supplied tenant header cannot override the credential-derived context. | NOT RUN |

## UI and cross-team handoff

- Publish tenant-mismatch and uniform-not-found behavior without exposing foreign tenant identifiers.
- Frontend bootstraps receive only the authenticated tenant projection; users cannot select tenant identity through URL parameters.

## Boundary and prohibited shortcuts

E2 supplies real authentication; until then synthetic credential adapters are confined to tests and protected endpoints remain unavailable.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |
| backend/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/02-LARAVEL-MODULE-STRUCTURE.md) · [Section guide](../../../reference/source-guides/backend-02.md) |
| security/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) · [Section guide](../../../reference/source-guides/security-04.md) |
| qa/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) · [Section guide](../../../reference/source-guides/qa-07.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S009](../../../reference/source-guides/implementation-01.md) | E1 — Tenancy & TenantContext | section-level |
| [SRC139-S004](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2. Product Principles | section-level |
| [SRC139-S008](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.4 Tenant isolation | section-level |
| [SRC139-S214](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29. Technology, Laravel, and Laravel Cloud Standards | section-level |
| [SRC139-S223](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.9 Laravel Octane / long-lived runtimes | section-level |
| [SRC139-S227](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.13 Explicit TenantContext Standard | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S261](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.2 Authorization | section-level |
| [SRC139-S272](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.2 BOLA / IDOR / tenant isolation | section-level |
| [SRC139-S291](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.21 Cross-Tenant Existence Response Uniformity | section-level |
| [SRC139-S339](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.28 Foreign tenant ID vs nonexistent ID | section-level |
| [SRC139-S410](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.31 Explicit TenantContext | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
