# E8.06 — Transfer policy, ledger extension and private advisory preview

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Introduce the later-dependent parent-to-direct-child feature only after all ledger consumers tolerate its paired types and policy exists.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8.05](../E8.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Versioned float_transfer_policies and explicit feature/allowance bindings.
- [ ] FT intent schema, permanent creator-bound client intent identity and paired-entry constraints.
- [ ] Minimal recipient-list and safe parent preview contract.
- [ ] Signed opaque preview hash/version binding and explicit recovery warning consent.

## Implementation procedure

1. Verify E4 hierarchy, E1 FeatureGate and E3 Money/Limits/ledger writer prerequisites; treat this as an E3 extension now enabled by earlier dependencies.
2. Expand ledger consumers to tolerate the full twelve-type catalog including TRANSFER_IN/OUT before producer enablement.
3. Require explicitly configured positive min/max/daily amount/count policy satisfying min≤max≤daily cap; default feature OFF.
4. Require parent ACTIVE/no outstanding obligations, direct current child, same tenant/currency, permission and explicit allowance.
5. Keep recipient ACTIVE normally and risk-frozen recipient policy false unless mandatory TRANSFER_POLICY_APPROVE dual approval permits it.
6. Return minimal recipient identity and parent own AVAILABLE/gross child credit, with safe warning that child obligations may absorb funds.
7. Bind actor/amount/recipient, account/obligation/relationship/policy versions and acknowledgement in server-private opaque preview.
8. Re-read live policy/hierarchy/permission/emergency restrictions on confirmation; stale recipient impact requires fresh preview with no private debt details.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.06-AC01 | Missing limits or invalid min/max/cap relationship prevents enablement. | NOT RUN |
| E8.06-AC02 | Parent hierarchy alone never grants transfer permission. | NOT RUN |
| E8.06-AC03 | Sibling, unrelated, child-initiated, cross-tenant and FX transfers are rejected. | NOT RUN |
| E8.06-AC04 | Parent preview/history/error reveals no child debt, recovery amount or resulting balance. | NOT RUN |
| E8.06-AC05 | Risk-frozen recipient exception needs distinct dual policy approval and cannot auto-release restrictions. | NOT RUN |
| E8.06-AC06 | Changed account/obligation/policy/hierarchy version invalidates preview and moves no float. | NOT RUN |

## UI and cross-team handoff

- Provide minimal child selector, own AVAILABLE before/after, gross amount, warning checkbox and stale-preview refresh.
- Staff policy interface shows absent configuration explicitly and distinguishes ordinary policy MFA from risk-recipient dual approval.

## Boundary and prohibited shortcuts

Draft/preview reserves nothing. No parent guarantee, shared debt liability, outbound child authority or invented monetary default is introduced.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC010-S011](../../../reference/source-guides/api-04.md) | 8. Direct-child transfer contract (CHG-0007) | section-level |
| [SRC011-S013](../../../reference/source-guides/api-05.md) | 9.1 Manual statement correction | section-level |
| [SRC020-S035](../../../reference/source-guides/backend-04.md) | 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction | section-level |
| [SRC029-S036](../../../reference/source-guides/database-02.md) | 5.18 Parent/sub-agent transfers (owner domains/31) | section-level |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |
| [SRC139-S305](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.3 Closed ledger entry types | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
