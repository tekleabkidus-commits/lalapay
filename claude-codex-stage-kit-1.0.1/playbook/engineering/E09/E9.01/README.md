# E9.01 — Server-created session and permanent intent binding

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement credential-owned session creation and secure token lifecycle with one consumed transaction intent.

Parent stage: [E9](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7](../../E07/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Checkout session schema, token hashing and lifecycle commands.
- [ ] Credential-authenticated create-session API with tenant/player/direction policy binding.
- [ ] Permanent provider-intent association and creator lineage validation.
- [ ] Single-consumption atomic interface into E6/E7 creation commands.

## Implementation procedure

1. Resolve tenant from verified provider/tenant credential, never tenant payload or origin.
2. Validate player reference, direction, currency, amount policy, method allowlist, locale and intent identity server-side.
3. Mint high-entropy opaque token stored only hashed, with redaction in every log/trace path.
4. Persist ACTIVE/CONSUMED/EXPIRED/REVOKED lifecycle and direction-tuned expiration policy.
5. Atomically consume session with its one transaction intent under idempotent creation so double tabs cannot create two requests.
6. Preserve credential lineage across retries/rotation according to permanent intent contract.
7. Enforce per-credential creation limits and feature/emergency/provider operational gates before admission to new work.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E9.01-AC01 | Tenant payload manipulation cannot create a session for another tenant. | NOT RUN |
| E9.01-AC02 | Same consumed session with a new intent is rejected; original idempotent retry returns original result. | NOT RUN |
| E9.01-AC03 | Two concurrent create calls cannot bind different transactions. | NOT RUN |
| E9.01-AC04 | Database/log scans find no plaintext session token. | NOT RUN |
| E9.01-AC05 | Revoked/expired sessions cannot mutate any transaction. | NOT RUN |
| E9.01-AC06 | Credential rotation cannot steal another creator lineage or duplicate a permanent provider intent. | NOT RUN |

## UI and cross-team handoff

- Bootstrap exposes only server-authorized methods, amount policy, locale, branding and expiry.
- Invalid session produces clear return-to-site state without leaking whether a foreign transaction exists.

## Boundary and prohibited shortcuts

No player account, history/list or public reference-only status API is added; the tenant retains player relationship ownership.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/18 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/18-IFRAME.md) · [Section guide](../../../reference/source-guides/domains-18.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../../reference/source-guides/api-02.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |
| security/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) · [Section guide](../../../reference/source-guides/security-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S030](../../../reference/source-guides/database-02.md) | 5.12 `checkout_sessions` | section-level |
| [SRC080-S017](../../../reference/source-guides/implementation-01.md) | E9 — Iframe checkout | section-level |
| [SRC139-S048](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 6. Protected Iframe Administration | section-level |
| [SRC139-S051](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 6.3 Iframe security design | section-level |
| [SRC139-S207](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28. Iframe Checkout Flow | section-level |
| [SRC139-S208](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28.1 Checkout session creation | section-level |
| [SRC139-S239](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.9 Permanent Finality Dedup vs Expiring Response Cache | section-level |
| [SRC139-S240](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Expiring response/idempotency convenience | section-level |
| [SRC139-S241](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Permanent financial dedup/finality protection | section-level |
| [SRC139-S273](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.3 Client parameter manipulation | section-level |
| [SRC139-S301](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Iframe | section-level |
| [SRC139-S338](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.27 Credential rotated and provider retries same intent | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
