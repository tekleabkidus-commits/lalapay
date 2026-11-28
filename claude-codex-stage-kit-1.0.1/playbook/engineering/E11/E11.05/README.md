# E11.05 — Tenant bot configuration and Telegram linking

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Connect agents and optional secondary accounts to a tenant-owned bot using single-use numeric-identity handshake.

Parent stage: [E11](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E11.04](../E11.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Tenant bot config with KMS token/version handling and permission gate.
- [ ] Hashed short-TTL single-use linking token service.
- [ ] Numeric Telegram identity connections with primary/secondary semantics.
- [ ] Authenticated inbound link/stop/help-only handler and audited unlink/relink.

## Implementation procedure

1. Require each tenant its own bot and telegram.edit_bot permission; protect token in KMS with rotation invalidation.
2. Require effective telegram_notifications for new link-token issuance.
3. Mint tenant/agent-bound hashed linking token with documented default ten-minute TTL.
4. Validate /start token, signature/secret header and sender numeric ID, never username identity.
5. Support separate handshake for each secondary account and exactly defined primary replacement confirmation.
6. Provide portal disconnect and bot /stop soft disconnected_at, retaining history.
7. Restrict inbound messages to linking, stop and static help; command-shaped financial text is ignored/logged without domain command dispatch.
8. Emit suspicious cross-agent linking patterns as signals only.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E11.05-AC01 | Expired, reused, wrong-tenant or wrong-agent linking tokens are rejected. | NOT RUN |
| E11.05-AC02 | Username change cannot alter linked numeric identity. | NOT RUN |
| E11.05-AC03 | Secondary link cannot silently replace primary without explicit confirmation. | NOT RUN |
| E11.05-AC04 | Feature OFF refuses new link tokens and keeps existing connection history. | NOT RUN |
| E11.05-AC05 | A forged Telegram secret header never reaches linking mutation. | NOT RUN |
| E11.05-AC06 | Inbound confirm/claim/PNF text produces no financial or lifecycle state changes. | NOT RUN |

## UI and cross-team handoff

- Provide connect instructions, countdown/expiry, linked numeric identity safe label, primary/secondary list and disconnect confirmation.
- Portal authentication remains required after notification deep link.

## Boundary and prohibited shortcuts

Telegram is not an authentication factor and no token/deep link can authorize a financial action.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/16 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/16-TELEGRAM.md) · [Section guide](../../../reference/source-guides/domains-16.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../../reference/source-guides/frontend-02.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S019](../../../reference/source-guides/implementation-01.md) | E11 — Realtime, notifications, Manual Refresh, Telegram | section-level |
| [SRC139-S066](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 10. Agent Telegram Notification Linking | section-level |
| [SRC139-S067](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 10.1 Secure linking | section-level |
| [SRC139-S068](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 10.2 Secondary Telegram accounts | section-level |
| [SRC139-S296](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent | section-level |
| [SRC139-S394](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.15 Telegram | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
