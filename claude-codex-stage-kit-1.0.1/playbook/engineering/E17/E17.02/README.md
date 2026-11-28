# E17.02 — Adapter implementation and signature/scale fidelity

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement confirmed provider transport behind the generic operation journal and permanent intent contracts.

Parent stage: [E17](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E17.01](../E17.01/README.md), [E7](../../E07/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Provider adapter behind existing interfaces.
- [ ] Exact-scale amount conversion and signature verification/generation.
- [ ] Sandbox-only credentials, endpoint configuration and secret rotation.
- [ ] Journal-correlated request/response evidence with redaction.

## Implementation procedure

1. Translate only confirmed provider operations into existing canonical interface methods and capability modes.
2. Use persisted operation identity/idempotency keys for every retry; keep provider HTTP outside database closures.
3. Preserve exact monetary scale and currency; reject unsupported conversion instead of rounding silently.
4. Verify raw callback signatures, timestamps and replay rules before inbox acceptance.
5. Map definitive success/failure/ambiguity to canonical outcomes without using transport status as wallet truth.
6. Implement status lookup and recovery ladder according to evidence visibility and finality rules.
7. Keep sandbox secrets/callbacks separate, redact payloads and exercise rotation/overlap/revocation.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E17.02-AC01 | Repeated network retries carry the same permanent operation identity. | NOT RUN |
| E17.02-AC02 | Lost success response becomes recoverable ambiguity rather than false failure. | NOT RUN |
| E17.02-AC03 | Wrong amount/currency freezes/escalates contradiction without posting. | NOT RUN |
| E17.02-AC04 | Signatures fail for modified raw bytes, expired timestamps or invalid secrets. | NOT RUN |
| E17.02-AC05 | Unsupported scale/currency is rejected before external financial execution. | NOT RUN |

## UI and cross-team handoff

- U17 receives safe diagnostic references and canonical outcomes, never raw provider secrets.
- Customer screens remain driven by internal authoritative state while recovery is pending.

## Boundary and prohibited shortcuts

Do not bypass generic journal, finality deduplication or capability gates with adapter-specific direct writes.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../../reference/source-guides/api-07.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| security/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) · [Section guide](../../../reference/source-guides/security-06.md) |
| database/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-08.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S025](../../../reference/source-guides/implementation-01.md) | E17 — Real provider adapters & certification [Paydrom-gated] | section-level |
| [SRC139-S185](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26. Provider Integration Architecture | section-level |
| [SRC139-S203](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 27. Paydrom / PSP Integration Strategy | section-level |
| [SRC139-S268](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.9 Provider/callback security | section-level |
| [SRC139-S398](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.19 Provider independence | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
