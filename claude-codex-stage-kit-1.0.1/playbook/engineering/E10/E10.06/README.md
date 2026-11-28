# E10.06 — Routing/presence concurrency qualification and operational handoff

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Demonstrate that live routing degrades safely and accurately reflects configured agent capacity and availability.

Parent stage: [E10](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E10.05](../E10.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Executed contention/state-flap/outage/fairness qualification report.
- [ ] Presence and routing SLO/alert metric definitions.
- [ ] Production adapter registration and downstream E11/E12 integration checklist.
- [ ] Operator diagnostic fixtures for online-but-ineligible and zero-candidate conditions.

## Implementation procedure

1. Run 100-way deposit contention with financial invariants asserted throughout.
2. Race account version switches, lifecycle changes, busy toggles and stale candidate snapshots against routing.
3. Inject Redis loss, reconnect storm and worker duplicates and verify in-flight continuity.
4. Measure routing latency, attempts, gate eliminations and selection fairness using declared source scale assumptions.
5. Verify telemetry has tenant/method/correlation context with no player exposure to private gate facts.
6. Register E11 presence transport callbacks and E12 computed live-weight replacement as explicit integration work.
7. Record actual benchmarks and tests, keeping scale targets pending where execution resources cannot support them.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E10.06-AC01 | AVAILABLE and one-assignment invariants survive peak contention. | NOT RUN |
| E10.06-AC02 | BUSY/away/no-signal agents never receive new work contrary to policy. | NOT RUN |
| E10.06-AC03 | Account switch versus snapshot has one immutable winner. | NOT RUN |
| E10.06-AC04 | Redis outage produces routing degradation only, with no ledger mutation or hold release. | NOT RUN |
| E10.06-AC05 | Observed weighted share/fairness is within documented fixture tolerance. | NOT RUN |
| E10.06-AC06 | No production binding references test-only Routing candidate implementation after rollout. | NOT RUN |

## UI and cross-team handoff

- Deliver actual eligibility, connectivity, unavailable, retry and configuration-conflict fixtures to agent/backoffice UI stages.
- Operations handoff explains why an online agent may still fail limits/account/horizon gates.

## Boundary and prohibited shortcuts

Load evidence here qualifies routing behavior only; complete security/chaos/production qualification remains E16/E18.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| qa/11 | 1.3.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-11.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-12.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/13 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/13-PRESENCE.md) · [Section guide](../../../reference/source-guides/domains-13.md) |
| infrastructure/12 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) · [Section guide](../../../reference/source-guides/infrastructure-12.md) |
| operations/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) · [Section guide](../../../reference/source-guides/operations-02.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S018](../../../reference/source-guides/implementation-01.md) | E10 — Routing & Presence | section-level |
| [SRC139-S148](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17. Routing Engine | section-level |
| [SRC139-S156](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.7 Routing concurrency and assignment version | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
