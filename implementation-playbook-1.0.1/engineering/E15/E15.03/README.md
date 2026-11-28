# E15.03 — Emergency scope resolution and state-aware containment

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement pause controls and exact in-flight consequences for platform, tenant and finer scopes.

Parent stage: [E15](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E15.02](../E15.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Versioned scope resolver and pause configuration history.
- [ ] New-entry gates for documented directions, methods, providers, rails and agents.
- [ ] State-aware containment workers and frozen-action allowlist.
- [ ] Dual-controlled dangerous actions, reason capture and reversible configuration changes.

## Implementation procedure

1. Inventory all owner-defined scope types including agent, threshold and rail additions.
2. Resolve overlapping controls consistently before entry eligibility and record applied scope evidence.
3. Enforce gates in backend commands and workers, not only navigation or disabled UI controls.
4. Apply exact in-flight disposition rules; PROCESSING containment follows freezing rather than unsafe cancellation.
5. Preserve the agent-scoped stop distinction: already-assigned in-flight deposit confirmation/withdrawal start or claim follows domains/23 instead of inventing a lifecycle freeze; use the separate lifecycle command if the incident requires those effects.
6. For normal and corrective internal transfers, recheck platform/tenant/either-party stops at draft and posting, including drafts created earlier and already APPROVED corrections. These are not protected in-flight player payouts and refusal posts neither leg.
7. Ignore nonmatching payment direction/method/rail/integration/threshold dimensions for internal transfers; display only the applicable financial-write stop and keep transfer policy limits distinct.
8. Keep documented recovery/frozen-resolution exemptions available under their full state and approval guards.
9. Make sweeps idempotent, tenant-bound, auditable and observable for delayed dispositions.
10. Record every activation/change/release with authorization, MFA/dual control where required and immutable reason history.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E15.03-AC01 | Overlapping global and tenant scopes cannot be bypassed by changing the request surface. | NOT RUN |
| E15.03-AC02 | New routing stops while permitted in-flight completion follows the source disposition matrix. | NOT RUN |
| E15.03-AC03 | A PROCESSING withdrawal is never released as unpaid merely because a pause is enabled. | NOT RUN |
| E15.03-AC04 | Frozen-work exemptions do not bypass proof, claim or approval checks. | NOT RUN |
| E15.03-AC05 | Repeated sweep and release requests produce one durable effective change. | NOT RUN |
| E15.03-AC06 | An agent-only stop preserves the documented already-assigned in-flight actions while refusing new entry; it does not silently invoke a different lifecycle transition. | NOT RUN |
| E15.03-AC07 | Sender-only and recipient-only stops each block transfer draft/posting; an earlier draft or APPROVED correction does not bypass the stop. | NOT RUN |
| E15.03-AC08 | An unrelated payment method/rail/direction/integration/threshold stop does not block an internal same-currency transfer. | NOT RUN |

## UI and cross-team handoff

- U15 shows scope preview, affected entry points, current version and documented in-flight consequences.
- Dangerous confirmation text names actual impact rather than promising reversal of completed money.

## Boundary and prohibited shortcuts

Emergency release reopens eligibility only as documented; it does not reverse transactions or erase incidents.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../../reference/source-guides/domains-23.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../../reference/source-guides/backend-06.md) |
| security/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) · [Section guide](../../../reference/source-guides/security-05.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S021](../../../reference/source-guides/backend-04.md) | Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED) | section-level |
| [SRC080-S023](../../../reference/source-guides/implementation-01.md) | E15 — Reconciliation, Health Center, Emergency Controls | section-level |
| [SRC139-S174](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 21. Emergency Controls | section-level |
| [SRC139-S330](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.19 Payment method disabled globally/tenant-wide | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
