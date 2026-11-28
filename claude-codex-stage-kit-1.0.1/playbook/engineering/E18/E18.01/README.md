# E18.01 — Business, policy and tenant readiness register

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Resolve the source business gates with accountable owners and documentary evidence.

Parent stage: [E18](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E16](../../E16/README.md), [E17](../../E17/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Business readiness register preserving every B-item and affected gate.
- [ ] Tenant policy/agreements and approved loss/authority evidence.
- [ ] Documented SLA, staffing, rail-risk and support readiness decisions.
- [ ] Per-feature activation eligibility matrix.

## Implementation procedure

1. Import every business readiness item and decision row without converting interim values into approvals.
2. Assign accountable business/security/finance/SRE roles and request named owners through the project process.
3. Obtain qualified evidence for required agreements, operating permissions, rail risk and commercial responsibilities.
4. Resolve production-dependent limits, retention, RPO/RTO, service-level and hypercare commitments.
5. Check dual-holder role coverage and tenant activation requirements against security/13.
6. Keep write-off/recovery, transfers, commercial sources and statement tier qualification independently gated.
7. Record effective date, reviewer, evidence reference and downstream configuration/docs updates for each resolved decision.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E18.01-AC01 | Every source business gate has an owner, status and evidence or remains explicitly pending. | NOT RUN |
| E18.01-AC02 | Interim defaults are not shown as signed commercial policy. | NOT RUN |
| E18.01-AC03 | A tenant cannot enable liability to another party without authorized consent evidence. | NOT RUN |
| E18.01-AC04 | Missing staffing/agreements/rail-risk assessment blocks the affected launch stage. | NOT RUN |
| E18.01-AC05 | Operational dashboard eligibility remains independent of absent commercial pricing. | NOT RUN |

## UI and cross-team handoff

- U18 onboarding displays stage and capability readiness without claiming approval from form completion.
- U14/U17 retain NOT_CONFIGURED/disabled states where business evidence is absent.

## Boundary and prohibited shortcuts

This playbook is not legal advice, a license determination, a contract or business sign-off.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| docs-external/business/96 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/business/96-BUSINESS-READINESS.md) · [Section guide](../../../reference/source-guides/docs-external-business-96.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |
| docs-external/tenant/07 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-tenant-07.md) |
| docs-external/tenant/16 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md) · [Section guide](../../../reference/source-guides/docs-external-tenant-16.md) |
| implementation/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) · [Section guide](../../../reference/source-guides/implementation-06.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC032-S019](../../../reference/source-guides/database-05.md) | 14. Open decisions | section-level |
| [SRC080-S026](../../../reference/source-guides/implementation-01.md) | E18 — Production readiness & go-live | section-level |
| [SRC080-S033](../../../reference/source-guides/implementation-01.md) | Release-2.1 review follow-up (CHG-0008) | section-level |
| [SRC139-S146](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.20 Redirect Handover Context | section-level |
| [SRC139-S202](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.9 DEBIT_AND_REFUND Safe Cancellation Requirement | section-level |
| [SRC139-S310](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.6 PII Snapshot Retention and Crypto-Erasure | section-level |
| [SRC139-S373](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 48. Non-Functional Requirements | section-level |
| [SRC139-S375](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 48.2 Retention | section-level |
| [SRC139-S412](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 50. Open Business Decisions / Validation Items | section-level |
| [SRC139-S413](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 50.1 V4 Remaining Business Decisions | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
