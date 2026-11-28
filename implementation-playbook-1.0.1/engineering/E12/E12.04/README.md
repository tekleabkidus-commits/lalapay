# E12.04 — Confidence, probation and live routing weight integration

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Adjust operational routing preference while preserving the official published rank as a separate immutable fact.

Parent stage: [E12](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E12.03](../E12.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Bounded confidence/sample/tenure calculator and probation lifecycle.
- [ ] Pure live-weight function with availability and reversible reviewed-case damping.
- [ ] Production RoutingWeight adapter replacing E10 neutral implementation.
- [ ] Factor telemetry and high-amount withdrawal probation gate contract.

## Implementation procedure

1. Compute confidence in [0,1] from configured sample sizes/tenure and represent small samples honestly.
2. Apply new/returning-agent probation policy and configurable re-entry after absence.
3. Compose published score with confidence, probation damping, current availability and allowed active-case damping.
4. Recompute live weight on read with only seconds-scale advisory cache and clear invalidation.
5. Integrate official rank output into E10 selection without modifying any hard eligibility gate.
6. Apply permitted probation high-amount withdrawal exclusion as an explicit shared gate, not a hidden score penalty.
7. Expose each factor to staff diagnostics while never presenting live weight as official rank history.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E12.04-AC01 | Confidence cannot exceed [0,1] or fabricate nonzero samples. | NOT RUN |
| E12.04-AC02 | Probation affects live weight/defined gate but leaves published score unchanged. | NOT RUN |
| E12.04-AC03 | Availability BUSY/no-signal remains a hard rejection despite high rank. | NOT RUN |
| E12.04-AC04 | Removing an active case restores reversible damping without rewriting any period. | NOT RUN |
| E12.04-AC05 | Returning inactive agent re-enters configured probation. | NOT RUN |
| E12.04-AC06 | E10 selection now uses the real adapter and neutral test implementation is absent from production binding. | NOT RUN |

## UI and cross-team handoff

- Provide official rank with confidence/probation badges and separately labeled staff-only live factors.
- Agent-facing display does not misrepresent frequent operational weight changes as official rank updates.

## Boundary and prohibited shortcuts

E13 owns case adjudication; this substage only consumes allowed reviewed/active-case inputs and cannot independently confirm fraud.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/13 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/13-PRESENCE.md) · [Section guide](../../../reference/source-guides/domains-13.md) |
| qa/02 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/02-UNIT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-02.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S020](../../../reference/source-guides/implementation-01.md) | E12 — Ranking | section-level |
| [SRC139-S155](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.6 Real-time presence vs scheduled ranking | section-level |
| [SRC139-S157](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18. Performance Ranking | section-level |
| [SRC139-S161](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.4 Ranking score vs live routing weight | section-level |
| [SRC139-S164](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.7 Confidence/probation | section-level |
| [SRC139-S350](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.10 Ranking gaming | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
