# E5.01 — Implement integration configuration and explicit capability gates

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Represent provider facts and environments without guessing missing behavior or treating tenant feature choices as capabilities.

Parent stage: [E5](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E1](../../E01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Provider definitions, adapter versions, integrations and capability migrations.
- [ ] ProviderAdapter intent/result interfaces and one CapabilityGate resolver.
- [ ] Sandbox/production credential-reference and timeout/rate configuration contracts.
- [ ] Capability-impact and certification-status projection for administration/Health.

## Implementation procedure

1. Define lookup, balance, credit, hold, confirm, release, refund and status contracts using exact serialized amount/currency fields.
2. Persist withdrawal_mode, lookup visibility, ack semantics, idempotency, refund safety, currency and numeric-representation facts.
3. Include hold lifetime/renewal, transaction-list and reversal/revocation event capabilities with versioned evidence.
4. Treat missing capabilities as unavailable and feed declared dependencies into E1 FeatureGate.
5. Store KMS references/credential metadata only, separate environments and make capability tightening effective immediately.
6. Provide an uncertified Paydrom stub that refuses financial operations until confirmed documentation supports an E17 adapter.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E5.01-AC01 | Missing withdrawal mode or unsupported tenant currency makes an integration unusable. | NOT RUN |
| E5.01-AC02 | RECEIVED_ONLY without a finality mechanism disables PSP callback deposits. | NOT RUN |
| E5.01-AC03 | DEBIT_AND_REFUND without both usable refund protection alternatives follows the documented disabled default. | NOT RUN |
| E5.01-AC04 | Removing a capability makes dependent features effectively OFF without rewriting tenant settings. | NOT RUN |
| E5.01-AC05 | Database/config/log dumps contain no plaintext signing or provider secret. | NOT RUN |
| E5.01-AC06 | Paydrom stub refuses every financial adapter operation. | NOT RUN |

## UI and cross-team handoff

- Provide integration capability matrix, environment label, credential metadata and certification status.
- Show enabled-versus-effective feature impact and exact missing prerequisites; never provide fabricated connection settings.

## Boundary and prohibited shortcuts

The adapter remains a pure client with no database access or state decisions; E17 alone certifies real-provider behavior.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| database/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-08.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S013](../../../reference/source-guides/implementation-01.md) | E5 — Provider abstraction, FakeProvider, idempotency & journal | section-level |
| [SRC139-S004](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2. Product Principles | section-level |
| [SRC139-S007](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.3 Provider independence | section-level |
| [SRC139-S120](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.1 Provider wallet authority and hold | section-level |
| [SRC139-S185](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26. Provider Integration Architecture | section-level |
| [SRC139-S186](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.1 Goal | section-level |
| [SRC139-S187](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.2 Integration patterns | section-level |
| [SRC139-S188](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Pattern A — Provider implements our standard contract | section-level |
| [SRC139-S189](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Pattern B — Adapter integration | section-level |
| [SRC139-S190](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Pattern C — PSP callback/orchestrator integration | section-level |
| [SRC139-S191](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.3 Canonical provider capabilities | section-level |
| [SRC139-S192](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.4 Capability matrix | section-level |
| [SRC139-S193](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.5 Withdrawal modes | section-level |
| [SRC139-S194](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | RESERVE_CONFIRM_RELEASE | section-level |
| [SRC139-S195](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | DEBIT_AND_REFUND | section-level |
| [SRC139-S196](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | PSP_CALLBACK | section-level |
| [SRC139-S206](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 27.3 Do not build assumptions | section-level |
| [SRC139-S224](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.10 API standards | section-level |
| [SRC139-S244](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31.1 Integration onboarding wizard | section-level |
| [SRC139-S246](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 32. Provider/Integration Backoffice | section-level |
| [SRC139-S262](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.3 Secrets | section-level |
| [SRC139-S281](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.11 SSRF | section-level |
| [SRC139-S295](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Player | section-level |
| [SRC139-S300](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Provider Integration | section-level |
| [SRC139-S398](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.19 Provider independence | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
