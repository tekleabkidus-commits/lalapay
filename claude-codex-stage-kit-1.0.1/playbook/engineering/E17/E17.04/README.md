# E17.04 — Production configuration and controlled integration enablement

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Prepare production configuration and explicit per-integration activation evidence.

Parent stage: [E17](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E17.03](../E17.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Production configuration manifest and secret provisioning checklist.
- [ ] Certified adapter/capability version pinning and change controls.
- [ ] Rollback/disable and monitoring readiness for the integration.
- [ ] Activation evidence packet with outstanding business and operational gates.

## Implementation procedure

1. Pin the certified adapter build, provider contract version and permitted capability matrix.
2. Provision production secrets and callback URLs through the approved environment plane when authorized.
3. Verify production credential ownership, rotation, endpoint reachability and tenant/lineage binding.
4. Configure limits, hold/SLA budgets, circuit thresholds and operational contacts from approved values.
5. Rehearse disable/pause and recovery behavior without destroying existing operation history.
6. Require integration and tenant activation gates from onboarding/production checklists before live traffic.
7. Retain a change-control procedure requiring renewed evidence for provider contract or capability changes.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E17.04-AC01 | Staging credentials and callback URLs cannot authenticate in the production plane. | NOT RUN |
| E17.04-AC02 | An uncertified capability cannot be enabled by a settings/UI override. | NOT RUN |
| E17.04-AC03 | Disabling new traffic preserves recovery of already-issued operations. | NOT RUN |
| E17.04-AC04 | Production configuration matches the certified assumptions and approved tenant policy. | NOT RUN |
| E17.04-AC05 | Missing business agreement or launch sign-off keeps live activation pending. | NOT RUN |

## UI and cross-team handoff

- U17/U18 show configuration readiness separately from sandbox certification and live activation.
- Expose capability reasons and safe disable controls to authorized operators.

## Boundary and prohibited shortcuts

This documentation task prepares activation work; it does not provision secrets, contact providers or enable live payments.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| infrastructure/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) · [Section guide](../../../reference/source-guides/infrastructure-02.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| docs-external/tenant/07 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-tenant-07.md) |
| implementation/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) · [Section guide](../../../reference/source-guides/implementation-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S025](../../../reference/source-guides/implementation-01.md) | E17 — Real provider adapters & certification [Paydrom-gated] | section-level |
| [SRC139-S243](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31. API / Developer Portal | section-level |
| [SRC139-S244](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31.1 Integration onboarding wizard | section-level |
| [SRC139-S246](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 32. Provider/Integration Backoffice | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
