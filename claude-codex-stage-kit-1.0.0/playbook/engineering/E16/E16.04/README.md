# E16.04 — Load, fairness and bounded capture qualification

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Measure each scale tier with correctness checks and configured complete-scope size ceilings.

Parent stage: [E16](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E16.03](../E16.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Versioned capacity policy and real dataset-shape worksheet.
- [ ] Launch/M12 scenario profiles and histograms for all source workloads.
- [ ] Largest-supported-day/feed capture row/byte and watchdog evidence.
- [ ] Tier qualification decision with failures and corrective work.

## Implementation procedure

1. Parameterize workload from infrastructure/12 and label interim business targets as proposed until owners approve.
2. Run routing, confirmation/claim, sync/reconnect, outbox, presence, provider recovery and report/export workloads.
3. Measure financial action and gate wait/hold latency together under hot-account and hot-tenant concentration.
4. Qualify the largest complete lineage/day, tenant-control/day and normalized feed scope at required multipliers.
5. Flood same-tenant multi-credential/filter/backfill requests to prove coalescing, one attempt, cooldown and writer headroom.
6. Measure aborted, oversize and stalled attempts through actual transaction release including commit; verify cancellation independently of client timeouts.
7. Run invariant/reconciliation batteries after ramp/soak and preserve query plans, hardware/topology/configuration, histograms and raw outcomes.
8. Leave unsupported indivisible days unqualified; record engineering redesign work rather than truncating content.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E16.04-AC01 | Latency passes only when ledger, obligation, cap and artifact correctness also pass. | NOT RUN |
| E16.04-AC02 | Largest supported complete scopes fit measured row/byte policy with concurrent writers. | NOT RUN |
| E16.04-AC03 | Oversize refusal preserves old FINAL and leaves replacement/day pending. | NOT RUN |
| E16.04-AC04 | Attempt storms cannot consume back-to-back exclusive admission indefinitely. | NOT RUN |
| E16.04-AC05 | Cancellation release beyond target is recorded as an incident and qualification failure. | NOT RUN |
| E16.04-AC06 | No unmeasured size ceiling is presented as production capacity. | NOT RUN |

## UI and cross-team handoff

- U16/U14 test large tables and feeds, retry guidance and continued access to prior artifacts under contention.
- User-visible performance messages avoid promising unmeasured completion times.

## Boundary and prohibited shortcuts

Financial lock weakening, outside-gate live reads or page truncation are not performance fixes.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| qa/11 | 1.3.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-11.md) |
| infrastructure/10 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/10-SCALING-CAPACITY.md) · [Section guide](../../../reference/source-guides/infrastructure-10.md) |
| infrastructure/12 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) · [Section guide](../../../reference/source-guides/infrastructure-12.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| infrastructure/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/04-POSTGRESQL-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-04.md) |
| infrastructure/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-05.md) |
| infrastructure/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
