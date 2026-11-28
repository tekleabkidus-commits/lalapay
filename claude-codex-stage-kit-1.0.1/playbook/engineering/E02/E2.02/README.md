# E2.02 — Build the canonical permission catalog and effective resolver

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make permission decisions deterministic across boundaries, multiple roles and explicit overrides, with PostgreSQL authority for dangerous actions.

Parent stage: [E2](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E2.01](../E2.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Canonical permission seed/constants with realm, dangerous and dual metadata.
- [ ] Effective-permission resolver with provenance and deny/boundary precedence.
- [ ] Versioned cache invalidation and direct-database dangerous-action path.
- [ ] Policy/route registry and generated endpoint authorization matrix.

## Implementation procedure

1. Seed only canonical Spec/register strings, expanding documented shorthand through security/13 mappings.
2. Compute role union plus ALLOW overrides, subtract DENY overrides, then intersect the platform grant boundary.
3. Keep SaaS capabilities and agent allowance strings outside tenant staff roles.
4. Centralize Policy calls and object-level tenant checks; deny any route lacking explicit permission metadata.
5. Use tenant-prefixed cache keys with epoch bump on role/override/boundary edits; bypass cache for dangerous and dual execution.
6. Connect the E1 feature and SaaS authorization contracts without changing feature settings or expanding grants.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E2.02-AC01 | Role ALLOW plus override DENY yields denial. | NOT RUN |
| E2.02-AC02 | An ALLOW override outside the platform boundary yields denial. | NOT RUN |
| E2.02-AC03 | Boundary removal affects the next dangerous action despite a stale cached set. | NOT RUN |
| E2.02-AC04 | Redis failure falls back to PostgreSQL authorization and never grants access. | NOT RUN |
| E2.02-AC05 | Every route missing a Policy or dangerous step-up declaration fails the architecture scan. | NOT RUN |

## UI and cross-team handoff

- Return effective permission projections and safe reason metadata to shared permission components.
- View, export, sensitive-data view and correction controls remain separately gated; hidden controls never constitute API enforcement.

## Boundary and prohibited shortcuts

Permission seeds cannot include invented convenience strings; any required extension must follow the existing register/change-control mechanism.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../../reference/source-guides/backend-03.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S010](../../../reference/source-guides/implementation-01.md) | E2 — Identity, IAM/RBAC, dual approval | section-level |
| [SRC139-S011](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3. Multi-Tenant Hierarchy | section-level |
| [SRC139-S013](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.2 SaaS Admin | section-level |
| [SRC139-S027](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5. Roles and Permissions | section-level |
| [SRC139-S028](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.1 Permission philosophy | section-level |
| [SRC139-S030](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.3 User-specific overrides | section-level |
| [SRC139-S031](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.4 Permission categories | section-level |
| [SRC139-S032](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Deposits | section-level |
| [SRC139-S033](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Customized deposits | section-level |
| [SRC139-S034](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Manual deposits | section-level |
| [SRC139-S035](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Withdrawals | section-level |
| [SRC139-S036](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agents | section-level |
| [SRC139-S037](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent payment accounts | section-level |
| [SRC139-S038](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Ranking | section-level |
| [SRC139-S039](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Routing | section-level |
| [SRC139-S040](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Fraud | section-level |
| [SRC139-S041](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Reports | section-level |
| [SRC139-S042](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | API / integrations | section-level |
| [SRC139-S043](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Telegram | section-level |
| [SRC139-S044](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Tenant branding/settings | section-level |
| [SRC139-S045](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Audit | section-level |
| [SRC139-S046](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.5 Permission precedence and anti-escalation rules | section-level |
| [SRC139-S049](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 6.1 Who may edit | section-level |
| [SRC139-S130](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.11 Cancellation reason permissions | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S261](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.2 Authorization | section-level |
| [SRC139-S279](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.9 Permission escalation | section-level |
| [SRC139-S294](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Authorization | section-level |
| [SRC139-S352](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.12 Permission escalation | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
