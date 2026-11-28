# E2.01 — Implement realm-separated authentication and revocable sessions

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver login, reset, lockout and session management using server-side sessions with tenant derivation and uniform identity errors.

Parent stage: [E2](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E1](../../E01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Separate agent, tenant-user and SaaS-user identity/guard implementations.
- [ ] Server-side session visibility, rotation and revocation endpoints.
- [ ] Password reset and account/IP throttling mechanisms with audit.
- [ ] Realm-by-surface authentication contract and session error fixtures.

## Implementation procedure

1. Create distinct identity tables/guards and bind tenant context from the authenticated principal.
2. Use session-cookie SPA authentication with secure cookie/CSRF settings and no JS-accessible persistent bearer secrets.
3. Implement framework-supported password hashing, breach screening and uniform login/reset responses.
4. Store reset tokens hashed, short-lived and single-use; rotate sessions on login and privilege changes.
5. Configure absolute/idle lifetimes per realm and provide current-session/revoke-others records.
6. Create lifecycle event consumer contracts that revoke existing agent sessions, while every request still checks current lifecycle through E4 integration.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E2.01-AC01 | An agent session cannot authenticate a tenant-staff or SaaS endpoint. | NOT RUN |
| E2.01-AC02 | Existing and nonexistent usernames return indistinguishable reset/login failure envelopes. | NOT RUN |
| E2.01-AC03 | Successful login replaces a supplied pre-login session ID. | NOT RUN |
| E2.01-AC04 | A reset token cannot be replayed after use or expiry. | NOT RUN |
| E2.01-AC05 | Revoked sessions fail immediately at the server; session-store failure has no sessionless fallback. | NOT RUN |

## UI and cross-team handoff

- Provide distinct login, forgotten-password and active-session flows for the three human surfaces.
- Keep error copy enumeration-safe and return users to their intended protected route only after successful authentication.

## Boundary and prohibited shortcuts

Checkout opaque sessions and provider signing are separate machine/player contracts delivered by E5/E9; this work cannot unify identities for convenience.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) · [Section guide](../../../reference/source-guides/backend-08.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../../reference/source-guides/backend-07.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| security/01 | 1.0.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/01-SECURITY-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/security-01.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S010](../../../reference/source-guides/implementation-01.md) | E2 — Identity, IAM/RBAC, dual approval | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S260](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.1 Authentication | section-level |
| [SRC139-S265](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.6 Rate limiting | section-level |
| [SRC139-S277](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.7 CSRF / browser sessions | section-level |
| [SRC139-S278](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.8 Authentication attacks | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
