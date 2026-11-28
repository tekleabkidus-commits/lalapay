# E11.02 — Private channels and delivery-time authorization

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Keep realtime visibility equivalent to the same user API permissions at each delivery.

Parent stage: [E11](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E11.01](../E11.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Agent, staff, health, SaaS and presence channel authorization callbacks.
- [ ] Per-event current permission/deny/boundary filtering for staff.
- [ ] Subscription revocation/invalidation integration and denial telemetry.
- [ ] Generated payload-field-to-API-entitlement parity audit.

## Implementation procedure

1. Verify session realm and tenant identity before granting any private subscription.
2. Require exact agent identity for own-resource agent channels.
3. Filter staff families at subscription and again at every event delivery using effective current permissions.
4. Treat role revocation/override deny/boundary changes as immediate visibility changes.
5. Bind SaaS health channels to SaaS realm and never reuse tenant authentication.
6. Integrate E10 presence connection callbacks without granting unrelated agent resource access.
7. Enforce no iframe broadcast subscription in V1 and keep checkout on session polling.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E11.02-AC01 | Cross-tenant channel subscription fails uniformly with security event. | NOT RUN |
| E11.02-AC02 | Agent cannot subscribe to another agent or staff stream. | NOT RUN |
| E11.02-AC03 | Staff losing debt/transfer/fraud permission receives no subsequent restricted event on an existing connection. | NOT RUN |
| E11.02-AC04 | Override deny supersedes an allowed role for delivery. | NOT RUN |
| E11.02-AC05 | SaaS channel rejects tenant staff credentials. | NOT RUN |
| E11.02-AC06 | Generated parity test rejects a payload field that its audience could not fetch from the API. | NOT RUN |

## UI and cross-team handoff

- Provide reconnect-after-permission-change, denied-subscription and session-expired UI contracts.
- Restricted event data must disappear on authoritative refetch without retaining stale sensitive panels.

## Boundary and prohibited shortcuts

Authorization cannot be delegated to client-side filtering; a subscribed client must never receive data it is no longer permitted to view.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
| security/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) · [Section guide](../../../reference/source-guides/security-04.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |
| qa/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) · [Section guide](../../../reference/source-guides/qa-07.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S019](../../../reference/source-guides/implementation-01.md) | E11 — Realtime, notifications, Manual Refresh, Telegram | section-level |
| [SRC139-S079](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 11A. Agent Portal Real-Time Updates and Manual Refresh | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
