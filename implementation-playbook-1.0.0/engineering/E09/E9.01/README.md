# E9.01 — Server-created session and permanent intent binding

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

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
| domains/18 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/18-IFRAME.md) · [Section guide](../../../reference/source-guides/domains-18.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../../reference/source-guides/api-02.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |
| security/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) · [Section guide](../../../reference/source-guides/security-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
