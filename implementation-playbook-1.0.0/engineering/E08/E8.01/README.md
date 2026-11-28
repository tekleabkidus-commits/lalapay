# E8.01 — Manual deposit eligibility, lookup and immutable draft

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement a separate verified-cash credit entity and review contract before any financial commitment.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6](../../E06/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Separate manual_deposits schema, reason configuration and immutable draft DTO.
- [ ] Feature/allowance/lifecycle/lookup-capability eligibility service.
- [ ] Player lookup-and-identity-confirmation contract with masked identity.
- [ ] Related-deposit and registry-supersede validation contract.

## Implementation procedure

1. Require effective manual_deposits feature, manual_deposits.create allowance, ACTIVE lifecycle and current method capability.
2. Run provider lookup outside financial closure and require explicit confirmation of returned player identity.
3. Validate amount at currency scale, manual limits, mandatory reason/reference and tenant-configured related-deposit requirement.
4. Bind same-tenant/same-player recovery links to eligible terminal routed deposits.
5. Reconcile domains/09 old link list with domains/07 definitive-failure addendum and database registry supersede owner before permitting FAILED_PROVIDER recovery.
6. Keep DRAFT non-financial and immutable after sealed review; changed facts require a new validated draft.
7. Return advisory AVAILABLE effect, proof state and masked player identity without treating lookup as cash verification.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.01-AC01 | SUSPENDED/BLOCKED/RISK_FROZEN/PENDING actors cannot create manual deposits. | NOT RUN |
| E8.01-AC02 | Integration without lookup capability cannot enable manual credit. | NOT RUN |
| E8.01-AC03 | Live or confirmed routed deposit cannot be linked for another credit. | NOT RUN |
| E8.01-AC04 | Wrong tenant/player recovery link is rejected uniformly. | NOT RUN |
| E8.01-AC05 | Missing external reference, reason or required identity acknowledgement rejects before any hold. | NOT RUN |
| E8.01-AC06 | An abandoned draft has no exposure, hold, cap consumption or ledger effect. | NOT RUN |

## UI and cross-team handoff

- Provide lookup → identity verify → amount/reference/reason/link/proof → review → MFA flow.
- Expose ordinary/manual history labels and exact advisory-versus-binding amount distinctions.

## Boundary and prohibited shortcuts

Staff cannot create manual deposits on behalf of agents in V1; a source contradiction about FAILED_PROVIDER linkage must be resolved explicitly, never bypassed with an unlinked duplicate credit.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/09 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-09.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
