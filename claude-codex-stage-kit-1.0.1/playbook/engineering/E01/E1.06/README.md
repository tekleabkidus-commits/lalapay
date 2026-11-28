# E1.06 — Implement tenant lifecycle guards and isolation acceptance

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make suspension and offboarding safe entry controls with explicit unfinished prerequisites and retained financial history.

Parent stage: [E1](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E1.05](../E1.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] CAS-protected tenant lifecycle command contract and entry guard.
- [ ] Activation/offboarding checklist evaluator with owner-provided readiness interfaces.
- [ ] Retention/access-state contracts for terminated tenants.
- [ ] E1 isolation evidence matrix across scaffolded endpoints, commands, jobs and configuration.

## Implementation procedure

1. Implement the documented lifecycle transitions with SaaS authorization adapter, reason and audit.
2. Gate new sessions, deposits, withdrawals and normal transfer drafts on tenant state while preserving in-flight completion machinery.
3. Keep recovery, expiry, reconciliation and permitted wind-down administration available under their own rules.
4. Require readiness checks for certified integration, seeded configuration and mandatory dual-action coverage before activation.
5. Require disposition of non-terminal transactions, obligations, residual float, exports and retention before termination.
6. Exercise two-tenant scenarios across every delivered execution surface and register future endpoint isolation obligations for later stages.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E1.06-AC01 | Suspension refuses a new entry while a pre-existing submitted-work fixture can complete. | NOT RUN |
| E1.06-AC02 | Scheduled recovery/expiry work is not paused by tenant suspension. | NOT RUN |
| E1.06-AC03 | Offboarding with an outstanding PendingReversal and no approved disposition policy is rejected. | NOT RUN |
| E1.06-AC04 | A tenant with one mandatory-dual holder cannot pass activation after E2 wiring. | NOT RUN |
| E1.06-AC05 | Terminated history is retained and inaccessible through ordinary tenant credentials. | NOT RUN |
| E1.06-AC06 | CAS racing suspension/reactivation yields one accepted transition and a safe stale-state rejection. | NOT RUN |

## UI and cross-team handoff

- Provide suspension/read-only banners, itemized activation/offboarding blockers and lifecycle confirmation content.
- Show obligation and retention blockers honestly; never offer a bulk delete or claim suspension freezes all financial processing.

## Boundary and prohibited shortcuts

Final activation/offboarding scenario completion awaits the owning transaction/provider/authorization stages; E1 supplies mechanisms and demonstrable scaffold coverage.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../../reference/source-guides/domains-01.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| qa/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) · [Section guide](../../../reference/source-guides/qa-07.md) |
| operations/01 | 1.1.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/01-OPERATIONS-GUIDE.md) · [Section guide](../../../reference/source-guides/operations-01.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S019](../../../reference/source-guides/database-02.md) | 5.1 `tenants` | section-level |
| [SRC080-S009](../../../reference/source-guides/implementation-01.md) | E1 — Tenancy & TenantContext | section-level |
| [SRC139-S008](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.4 Tenant isolation | section-level |
| [SRC139-S227](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.13 Explicit TenantContext Standard | section-level |
| [SRC139-S272](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.2 BOLA / IDOR / tenant isolation | section-level |
| [SRC139-S291](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.21 Cross-Tenant Existence Response Uniformity | section-level |
| [SRC139-S339](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.28 Foreign tenant ID vs nonexistent ID | section-level |
| [SRC139-S373](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 48. Non-Functional Requirements | section-level |
| [SRC139-S376](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 48.3 Tenant offboarding | section-level |
| [SRC139-S410](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.31 Explicit TenantContext | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
