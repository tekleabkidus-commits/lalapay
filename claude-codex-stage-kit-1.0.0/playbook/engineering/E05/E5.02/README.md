# E5.02 — Implement claim-first response idempotency and permanent intent identity

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Separate expiring response convenience from permanent safety and make duplicate intent behavior deterministic on every required surface.

Parent stage: [E5](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E5.01](../E5.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] IdempotencyStore/middleware with claim-first unique arbitration.
- [ ] Canonical request hash and stable scope mapping per endpoint family.
- [ ] Permanent provider intent and domain-reference integration contracts.
- [ ] In-flight-claim recovery, terminal replay and TTL purge mechanisms.

## Implementation procedure

1. Scope mandatory opaque keys by authenticated credential/session/actor plus operation type according to api/08.
2. Claim the unique key row before executing a handler; return processing-in-progress with Retry-After for an active claim.
3. Hash canonical financial payload including amount, currency, references and versions while excluding volatile metadata.
4. Replay matching terminal results verbatim with Idempotent-Replay and reject same-key changed payload with 422.
5. Bind permanent provider/domain intent identities independently of expiring cache and credential version.
6. Recover a crash after handler commit but before response storage from committed state/receipt without executing its financial action again.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E5.02-AC01 | Same key/hash double-submit yields one handler effect and the recorded replay. | NOT RUN |
| E5.02-AC02 | Same key with changed amount/version returns IDEMPOTENCY_PAYLOAD_MISMATCH and no second effect. | NOT RUN |
| E5.02-AC03 | Concurrent first arrivals arbitrate one claim rather than check-then-act twice. | NOT RUN |
| E5.02-AC04 | Cache expiry cannot create another provider intent or E3 staff ledger operation. | NOT RUN |
| E5.02-AC05 | A rotated credential misses Kind-1 as designed but permanent intent binding still prevents a second effect. | NOT RUN |
| E5.02-AC06 | Missing mandatory header returns the defined 400 validation response and never enters the handler. | NOT RUN |

## UI and cross-team handoff

- Document one idempotency key per user intent retained across retry and MFA step-up.
- Provide processing/Retry-After, exact replay and payload-mismatch handling; changed intent needs deliberate new submission.

## Boundary and prohibited shortcuts

System worker safety remains CAS plus permanent uniqueness; a queue unique-job feature or cache TTL is never financial protection.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../../reference/source-guides/backend-03.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
