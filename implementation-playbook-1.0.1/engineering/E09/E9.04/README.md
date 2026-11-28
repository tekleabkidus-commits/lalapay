# E9.04 — Withdrawal checkout, destination confirmation and cancel

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Connect sessions to withdrawal initiation, player-safe status and pre-processing cancellation.

Parent stage: [E9](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E9.03](../E9.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Destination collection/provider-supplied destination integration within session policy.
- [ ] Explicit immutable destination confirmation and hold creation command binding.
- [ ] Player-safe status projection with authoritative cancellable flag.
- [ ] Player cancel endpoint, pending release feedback and safe category copy.

## Implementation procedure

1. Use method-specific destination schema and holder validation without assuming an unapproved destination-source default.
2. Require destination_confirmed=true and snapshot accepted destination before provider hold.
3. Poll the bound withdrawal through hold, awaiting agent, assigned, processing and terminal projections.
4. Compute cancellable from current server state, effective feature and release capability, never client inference.
5. Execute player cancel with session ownership, idempotency/resource version and E7 state/cap guards.
6. Map lost start-processing race to being-processed state and keep pending release distinct from completed cancellation.
7. Expose cancel_origin-safe copy keys while withholding assignment versions, provider hold details, staff/fraud causes and payout evidence.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E9.04-AC01 | Destination field tampering after confirmation cannot edit the existing withdrawal. | NOT RUN |
| E9.04-AC02 | Missing explicit destination confirmation rejects before hold operation creation. | NOT RUN |
| E9.04-AC03 | Cancel button/action is unavailable from PROCESSING onward even with stale browser state. | NOT RUN |
| E9.04-AC04 | Player cancel while awaiting agent handles assignment race without orphaning work. | NOT RUN |
| E9.04-AC05 | Pending refund/release never displays completed balance restoration. | NOT RUN |
| E9.04-AC06 | Frozen/recovery/exception projections remain safe Processing and do not leak raw internal state. | NOT RUN |

## UI and cross-team handoff

- Provide destination review, correction-before-create, cancellation confirmation, pending and terminal screens.
- State bank-app/reload return behavior and safe duplicate-action suppression via idempotency.

## Boundary and prohibited shortcuts

No player cancel beyond the source-defined legality window, no destination editing after creation and no payout action from the iframe.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../../reference/source-guides/domains-27.md) |
| frontend/05 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md) · [Section guide](../../../reference/source-guides/frontend-05.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S017](../../../reference/source-guides/implementation-01.md) | E9 — Iframe checkout | section-level |
| [SRC139-S121](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.2 Player payout destination | section-level |
| [SRC139-S207](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28. Iframe Checkout Flow | section-level |
| [SRC139-S210](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28.3 Withdrawal iframe | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
