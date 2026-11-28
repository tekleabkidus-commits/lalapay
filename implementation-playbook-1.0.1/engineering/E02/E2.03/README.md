# E2.03 — Seed role templates and enforce administration safeguards

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver tenant role/user management with boundary-limited cloning, anti-self-escalation and visible separation-of-duties conflicts.

Parent stage: [E2](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E2.02](../E2.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] OWN/ADM/FIN/AGM/RSK/SUP/RPT/RO template clones and separate AGT/SUB allowance defaults.
- [ ] Role/user/override administration contracts with immutable change audit.
- [ ] SOD_CONFLICT detection/report data without unauthorized grant blocking.
- [ ] Core and optional dual-control coverage evaluator for onboarding and nightly monitoring.

## Implementation procedure

1. Clone the canonical template matrix into each tenant intersected with its grant boundary.
2. Persist template origin/version and show differences when roles are customized.
3. Reject edits to the acting user's own role assignments or overrides in both Policy and handler.
4. Keep deactivated roles/history instead of deleting evidence and invalidate all affected permission epochs.
5. Emit SOD_CONFLICT for documented incompatible combinations while retaining owner/custom-role semantics; do not invent hard denials.
6. Count distinct ACTIVE MFA-enrolled permission holders for core activation and enabled optional-action coverage.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E2.03-AC01 | ADM has no money-moving grant in the seeded template. | NOT RUN |
| E2.03-AC02 | An Owner cannot alter their own override through the general administration API. | NOT RUN |
| E2.03-AC03 | Role stacking that combines fund/restrict grants emits a conflict event as specified. | NOT RUN |
| E2.03-AC04 | One or one-MFA-unenrolled core approver blocks activation; two eligible holders satisfy that item. | NOT RUN |
| E2.03-AC05 | Disabled optional transfers/debt policy do not block unrelated tenant onboarding. | NOT RUN |
| E2.03-AC06 | Every seed string and dangerous flag matches the canonical matrix, including release-2.0 extensions. | NOT RUN |

## UI and cross-team handoff

- Provide role matrix, boundary-limited permission picker, provenance/difference view and SoD warning data.
- Show missing-holder activation blockers with exact permissions; never suggest auto-promoting an operator to pass coverage.

## Boundary and prohibited shortcuts

Template defaults remain the baseline's interim defaults, not a claim of business-owner approval; no automatic extra grants or role stacking is performed.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../../reference/source-guides/domains-01.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../../reference/source-guides/api-09.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S010](../../../reference/source-guides/implementation-01.md) | E2 — Identity, IAM/RBAC, dual approval | section-level |
| [SRC139-S011](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3. Multi-Tenant Hierarchy | section-level |
| [SRC139-S012](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.1 SaaS Owner | section-level |
| [SRC139-S027](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5. Roles and Permissions | section-level |
| [SRC139-S029](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.2 Default role templates | section-level |
| [SRC139-S030](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.3 User-specific overrides | section-level |
| [SRC139-S046](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.5 Permission precedence and anti-escalation rules | section-level |
| [SRC139-S261](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.2 Authorization | section-level |
| [SRC139-S279](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.9 Permission escalation | section-level |
| [SRC139-S294](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Authorization | section-level |
| [SRC139-S352](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.12 Permission escalation | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
