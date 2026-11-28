# E5.04 — Implement signed callback inbox, acknowledgement and webhook transport

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Authenticate raw callback bytes, deduplicate transport and validate financial contents before dispatch; keep outbound notifications independent from financial truth.

Parent stage: [E5](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E5.03](../E5.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Raw-body signature/replay-window verifier and durable inbound inbox.
- [ ] Content-to-intent mismatch/unknown-reference quarantine and audit results.
- [ ] Per-integration acknowledgement policy including bounded synchronous-finality exception.
- [ ] Signed outbound delivery configuration/attempt logs, SSRF guards and event-version contracts.

## Implementation procedure

1. Resolve integration/credential to TenantContext and verify raw-body signatures in constant time with configured timestamp window.
2. Reject invalid signatures before inbox creation and apply dual-secret overlap rules during rotation.
3. Insert unique integration/event reference; route processing by inbox ID/tenant/schema version and preserve unprocessed recovery state.
4. Match amount, currency, our reference and player binding to the persisted intent; store MISMATCH/AMBIGUOUS and P1 instead of applying different contents.
5. Return RECEIVED_ONLY after durable inbox commit; for provider-required synchronous FINANCIAL_FINALITY wait for the bounded owned Phase-C commit before acknowledging.
6. Implement outbound HTTPS signing, configuration/send-time private-range/DNS-pinning checks, retry/delivery logs and same-event manual redelivery; keep transfer/debt private and statement-v2 notices out of v1 transaction envelopes.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E5.04-AC01 | Body/timestamp/signature tampering cannot create an actionable inbox row. | NOT RUN |
| E5.04-AC02 | An in-window duplicate event reference acknowledges according to the declared policy without reprocessing. | NOT RUN |
| E5.04-AC03 | A signature-valid wrong amount/currency/player/reference creates a contradiction and no financial effect. | NOT RUN |
| E5.04-AC04 | Crash after RECEIVED_ONLY acknowledgement is recovered by the unprocessed-inbox sweep. | NOT RUN |
| E5.04-AC05 | An unknown transaction reference is retained/alerted and never guessed onto another transaction. | NOT RUN |
| E5.04-AC06 | Outbound DNS/private-address bypass is refused both when configured and when sent; redelivery retains event_id. | NOT RUN |

## UI and cross-team handoff

- Provide masked callback/delivery logs with mismatch, duplicate, pending-processing and retry status.
- A delivery HTTP success is receipt status, not a payment confirmation; display capability-defined semantics.

## Boundary and prohibited shortcuts

E6/E7/E13 own business event/reversal dispositions. Callback code does not append ledger directly, and optional outbound webhooks remain notifications.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../../reference/source-guides/api-07.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../../reference/source-guides/domains-25.md) |
| database/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-08.md) |
| security/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) · [Section guide](../../../reference/source-guides/security-06.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S028](../../../reference/source-guides/database-02.md) | 5.10 `inbound_provider_callbacks` (inbox / replay shield) | section-level |
| [SRC080-S013](../../../reference/source-guides/implementation-01.md) | E5 — Provider abstraction, FakeProvider, idempotency & journal | section-level |
| [SRC139-S185](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26. Provider Integration Architecture | section-level |
| [SRC139-S199](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.8 PSP Callback Acknowledgement Semantics | section-level |
| [SRC139-S200](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | FINANCIAL_FINALITY | section-level |
| [SRC139-S201](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | RECEIVED_ONLY | section-level |
| [SRC139-S224](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.10 API standards | section-level |
| [SRC139-S230](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30. API Reliability | section-level |
| [SRC139-S234](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.4 Transactional outbox/inbox | section-level |
| [SRC139-S236](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.6 Webhook/callback delivery | section-level |
| [SRC139-S238](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.8 Versioning | section-level |
| [SRC139-S246](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 32. Provider/Integration Backoffice | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S265](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.6 Rate limiting | section-level |
| [SRC139-S268](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.9 Provider/callback security | section-level |
| [SRC139-S280](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.10 Provider callback/webhook attacks | section-level |
| [SRC139-S281](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.11 SSRF | section-level |
| [SRC139-S300](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Provider Integration | section-level |
| [SRC139-S337](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.26 PSP callback 2xx means receipt only | section-level |
| [SRC139-S411](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.32 PSP Acknowledgement Semantics | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
