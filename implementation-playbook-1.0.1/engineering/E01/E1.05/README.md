# E1.05 — Implement the centralized feature catalog and effective-feature projection

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Build the baseline's exact 11-key feature model early, with versioning, dependencies, allowance contracts and entry-only semantics.

Parent stage: [E1](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E1.04](../E1.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Feature catalog, boundaries, tenant feature/history and agent allowance schema.
- [ ] Single FeatureGate resolver with dependency and allowance interfaces.
- [ ] Effective-feature bootstrap projection containing enabled/effective state and safe reason codes.
- [ ] Catalog-generated parity, entry-gating and permission-inertness tests.

## Implementation procedure

1. Seed exactly the documented keys and defaults, preserving ON player-protective/read-only defaults and OFF manual, PSP and funding/transfer entries.
2. Resolve platform boundary, tenant setting, declared dependencies and optional agent allowance in the documented order.
3. Use PostgreSQL for dangerous action evaluation; make any cache epoch-based and latency-only.
4. Run Policy checks before feature checks and leave permission grants untouched when a feature is OFF.
5. Implement optimistic configuration writes, audit, tenant.feature_changed outbox events and effective-vs-enabled discrepancy data.
6. Expose fail-closed dependency contracts for provider, Files and agent authorization until their owning stages are ready; forbid inline feature checks elsewhere.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E1.05-AC01 | A key absent from the boundary is effectively OFF even when its tenant setting remains ON. | NOT RUN |
| E1.05-AC02 | Turning OFF an entry gate does not delete permissions or stop a modeled in-flight recovery. | NOT RUN |
| E1.05-AC03 | An unmet capability or Files dependency prevents enablement and identifies the missing dependency. | NOT RUN |
| E1.05-AC04 | A tenant ON plus agent allowance OFF rejects an agent-only entry. | NOT RUN |
| E1.05-AC05 | All 11 catalog defaults match domains/28, including parent_subagent_transfers OFF and player_withdrawal_cancel ON. | NOT RUN |
| E1.05-AC06 | Debt write-off and CORE reversal/recovery behavior cannot be added as casual feature switches. | NOT RUN |

## UI and cross-team handoff

- Supply effective features in bootstrap/sync projections with stale-version/FEATURE_DISABLED refresh behavior.
- Hide unavailable initiation controls and show an agent-facing change banner explaining which new uses stop and that in-flight work continues.

## Boundary and prohibited shortcuts

E1 does not implement feature workflows or bypass E2 Policies; optional policy-gated features remain non-executing until later dedicated gates pass.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../../reference/source-guides/api-09.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S033](../../../reference/source-guides/database-02.md) | 5.15 Feature toggles (`feature_catalog`, `platform_feature_boundaries`, `tenant_features`, `tenant_features_history`, `agent_feature_allowances`) — CHG-0005 | section-level |
| [SRC080-S009](../../../reference/source-guides/implementation-01.md) | E1 — Tenancy & TenantContext | section-level |
| [SRC139-S114](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15.2 Tenant and agent control | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
