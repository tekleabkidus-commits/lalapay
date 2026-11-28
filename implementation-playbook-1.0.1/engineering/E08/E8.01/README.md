# E8.01 — Manual deposit eligibility, lookup and immutable draft

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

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
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/09 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-09.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S024](../../../reference/source-guides/database-02.md) | 5.6 `manual_deposits` | section-level |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |
| [SRC139-S095](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.6 Request expiry | section-level |
| [SRC139-S112](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15. Manual Agent Deposit | section-level |
| [SRC139-S113](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15.1 Purpose | section-level |
| [SRC139-S114](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15.2 Tenant and agent control | section-level |
| [SRC139-S115](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15.3 Required fields | section-level |
| [SRC139-S247](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33. Transaction State Models | section-level |
| [SRC139-S249](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33.2 Manual Deposit | section-level |
| [SRC139-S298](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Deposit | section-level |
| [SRC139-S314](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.3 Player requests 1,000 but agent says 500 dishonestly | section-level |
| [SRC139-S316](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.5 Player pays at the exact expiry boundary | section-level |
| [SRC139-S348](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.8 Manual Deposit abuse | section-level |
| [SRC139-S390](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.11 Manual Deposit | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
