# E9.05 — Resume, polling, support and session end-of-life

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make reload/reconnection safe without replaying commands or weakening session authority.

Parent stage: [E9](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E9.04](../E9.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Authoritative resume/bootstrap decision tree for ACTIVE and CONSUMED sessions.
- [ ] Read-only post-consumption status mode within permitted session lifetime.
- [ ] Poll scheduling hints/backoff/visibility handling and support-context endpoint.
- [ ] Explicit expired/revoked session recovery contract and source-tension record.

## Implementation procedure

1. On load/reload resolve session first, then fetch current bound transaction and render its current step directly.
2. Keep incomplete sensitive input only where server contract persists a draft; otherwise restart the form cleanly.
3. Poll with documented cadence hints, rate-limit backoff, visibility awareness and connection status.
4. Do not subscribe iframe clients to agent/staff realtime channels in V1.
5. Continue valid consumed-session read access while denying another create; after end-of-life require a fresh authorized session or tenant-owned status UI.
6. Reconcile frontend/05 public-ref resume wording against domains/18/api/06 owner before implementation; never make transaction refs publicly pollable.
7. Return safe tenant support links and public transaction reference only through authorized support-context.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E9.05-AC01 | Reload at every state creates zero new provider/financial commands. | NOT RUN |
| E9.05-AC02 | Back button cannot reopen a terminal transaction or repeat session consumption. | NOT RUN |
| E9.05-AC03 | Expired bearer with a live transaction returns SESSION_INVALID rather than ref-only access. | NOT RUN |
| E9.05-AC04 | Another session cannot poll or cancel the original session transaction. | NOT RUN |
| E9.05-AC05 | Poll timeout/backoff recovers without busy loop or financial state guesses. | NOT RUN |
| E9.05-AC06 | Sensitive input and token are absent from browser localStorage/session persistence mechanisms prohibited by source. | NOT RUN |

## UI and cross-team handoff

- Provide reconnect/resume banner, stale-read loading, return-to-site and fresh-session recovery states.
- Support links remain accessible through permitted context and never expose raw internal identifiers.

## Boundary and prohibited shortcuts

Session expiry is not deposit payment-window expiry; a client cannot extend either by changing its clock or cached state.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/18 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/18-IFRAME.md) · [Section guide](../../../reference/source-guides/domains-18.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| frontend/05 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md) · [Section guide](../../../reference/source-guides/frontend-05.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/frontend-08.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
| qa/10 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) · [Section guide](../../../reference/source-guides/qa-10.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S017](../../../reference/source-guides/implementation-01.md) | E9 — Iframe checkout | section-level |
| [SRC139-S207](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28. Iframe Checkout Flow | section-level |
| [SRC139-S212](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28.5 Resume behavior | section-level |
| [SRC139-S389](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.10 No player dispute UI | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
