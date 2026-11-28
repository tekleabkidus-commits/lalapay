# E10.02 — Grace windows, outage posture and presence analytics

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Handle real mobile work patterns while proving fail-closed new routing and durable aggregate accuracy.

Parent stage: [E10](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E10.01](../E10.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Versioned idle/away/disconnect/mobile-grace policy.
- [ ] Disconnect/reconnect and bank-app-switch retention behavior.
- [ ] Durable state-duration/transition/eligibility rollup job.
- [ ] Synthetic-activity signal and Redis no-signal alert contracts.

## Implementation procedure

1. Apply documented 30-second disconnect grace and 3-minute own-work mobile context default through configuration, not hidden constants.
2. Limit extended mobile grace to current assignment context; standard thresholds still decide new routing.
3. Fail closed on absent/expired Redis signal without reading historical aggregate as current truth.
4. Add jittered reconnect/backoff contract and idempotent input writes for outage recovery.
5. Persist bounded per-interval state duration, transition counts and eligibility ratios from rollups, without archiving raw keys.
6. Detect metronomic activity, activity without interactions and cross-agent matching patterns as signals only.
7. Emit no-signal routing rejection, eligibility collapse, grace-save and synthetic pattern metrics with tenant scope.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E10.02-AC01 | Short disconnect stays within prior-state grace then becomes OFFLINE at expiry. | NOT RUN |
| E10.02-AC02 | Backgrounded agent retains current work context but receives no new assignment via extended grace. | NOT RUN |
| E10.02-AC03 | Flushed/unavailable Redis stops new routing immediately according to signal validity. | NOT RUN |
| E10.02-AC04 | Existing deposits remain bound and withdrawal financial recovery continues during Redis outage. | NOT RUN |
| E10.02-AC05 | Injected device timelines reconcile rollup durations without double counting. | NOT RUN |
| E10.02-AC06 | Synthetic fixture emits a signal without automatic lifecycle mutation. | NOT RUN |

## UI and cross-team handoff

- Provide bank-app return, disconnected/reconnecting and grace-expired states; preserve safe current-work context.
- Presence analytics explains observed availability without presenting it as money or official rank.

## Boundary and prohibited shortcuts

Presence does not reserve money or prove cash liquidity. Fraud review and any permitted damping consequence follow E13/E12 contracts.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/13 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/13-PRESENCE.md) · [Section guide](../../../reference/source-guides/domains-13.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../../reference/source-guides/frontend-07.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| infrastructure/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-05.md) |
| operations/07 | 1.0.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-07.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
