# E10.01 — Presence state engine, devices and authenticated inputs

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Derive one honest agent availability state from tenant-scoped server-timed device signals.

Parent stage: [E10](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7](../../E07/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Tenant/agent/device Redis key and TTL contract.
- [ ] Pure state derivation for ACTIVE, IDLE, AWAY, BUSY and OFFLINE.
- [ ] Authenticated heartbeat/activity/visibility/busy input APIs.
- [ ] Derived lifecycle/emergency restriction projection and multi-device aggregation.

## Implementation procedure

1. Namespace every key by tenant, agent and device and authenticate actor ownership.
2. Use server authoritative receipt time/TTL rather than a client clock for freshness.
3. Derive connected/recent activity, idle, hidden/away, disconnect and busy states through one pure function.
4. Aggregate live devices by documented best-state rule while preserving explicit BUSY consent.
5. Persist BUSY flag server-side with Redis mirror and reliable recovery on reconnect.
6. Overlay non-ACTIVE lifecycle or applicable agent emergency stop as restricted/ineligible without rewriting lifecycle.
7. Throttle activity beacons and define transport callbacks through an interface consumed by E11.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E10.01-AC01 | Active desktop plus away phone yields ACTIVE while only-away devices do not. | NOT RUN |
| E10.01-AC02 | Cross-agent or cross-tenant heartbeat/busy writes are denied. | NOT RUN |
| E10.01-AC03 | Client future timestamps cannot extend eligibility. | NOT RUN |
| E10.01-AC04 | BUSY remains ineligible despite frequent heartbeats. | NOT RUN |
| E10.01-AC05 | Lifecycle restriction wins over ACTIVE device signals. | NOT RUN |
| E10.01-AC06 | Expired device keys cannot leave a phantom live agent. | NOT RUN |

## UI and cross-team handoff

- Expose current state, reason category, signal freshness and authoritative BUSY toggle result.
- Distinguish connection status, availability and lifecycle restriction visually and accessibly.

## Boundary and prohibited shortcuts

PostgreSQL holds durable aggregates/configuration, never hot-path fallback presence truth; E11 implements final shared realtime transport integration.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/13 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/13-PRESENCE.md) · [Section guide](../../../reference/source-guides/domains-13.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |
| infrastructure/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-05.md) |
| frontend/06 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/frontend-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
