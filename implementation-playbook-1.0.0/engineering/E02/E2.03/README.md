# E2.03 — Seed role templates and enforce administration safeguards

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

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
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../../reference/source-guides/domains-01.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../../reference/source-guides/api-09.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
