# E14.06 — SaaS operational and commercial source contracts

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Expose truthful business metrics with explicit availability, time basis, currency and source lineage.

Parent stage: [E14](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E14.04](../E14.04/README.md), [E14.05](../E14.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Operational production-population and activity metric queries.
- [ ] Commercial provider interfaces with disabled/unconfigured defaults.
- [ ] Metric envelope with availability, as_of, source and basis.
- [ ] Historical classification/exclusion version evidence and source reconciliation.

## Implementation procedure

1. Use the complete metric catalog from domains/20 §8; keep activity and lifecycle ACTIVE distinct.
2. Determine qualifying production population from certified integration and lifecycle history, excluding SANDBOX activity.
3. Preserve approved versioned exclusions for misclassified test traffic rather than inventing a tenants.is_test field.
4. Serve operational metrics under audited SaaSContext and the exact two capability pairs in the owner.
5. Keep billed, collected, outstanding, overdue and MRR tied to explicit billing/receipt/contract sources.
6. Return NOT_CONFIGURED/null until pricing and commercial source contracts are approved; no transaction-volume revenue estimate.
7. Represent stale known values with as-of timestamps and unavailable incomplete source with null/reason.
8. Retain formula/configuration/source versions for exported figures and test period comparison boundaries.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E14.06-AC01 | Mixed SANDBOX and PRODUCTION transactions count only the documented population. | NOT RUN |
| E14.06-AC02 | Missing first-ACTIVE history yields unavailable onboarding metrics rather than inference. | NOT RUN |
| E14.06-AC03 | Five 2,000 withdrawals distinguish demand 10,000 from confirmed 8,000 and neither becomes revenue. | NOT RUN |
| E14.06-AC04 | Invoice 1,000 with verified receipt 600 yields the source-defined billed/collected/outstanding bases. | NOT RUN |
| E14.06-AC05 | An annual recurring 12,000 normalizes to 1,000 MRR; setup fees are excluded. | NOT RUN |
| E14.06-AC06 | Tenant permissions never grant cross-tenant commercial visibility. | NOT RUN |

## UI and cross-team handoff

- U14/U15 receive AVAILABLE, STALE, NOT_CONFIGURED and UNAVAILABLE with safe reasons.
- Render source/basis/as-of metadata and maintain separate operational and commercial permissions.

## Boundary and prohibited shortcuts

Commercial schemas do not implement invoicing, charging, collections or an approved pricing agreement.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S022](../../../reference/source-guides/implementation-01.md) | E14 — Reporting, Support Lookup, Closing | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
