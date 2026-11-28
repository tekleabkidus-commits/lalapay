# E2.04 — Implement MFA enrollment, recovery and intent-preserving step-up

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Protect authentication and dangerous actions with auditable session-bound second-factor verification and safe recovery.

Parent stage: [E2](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E2.03](../E2.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] TOTP, WebAuthn/SaaS policy and hashed one-time recovery-code flows.
- [ ] mfa_reauth_events and session-bound step-up validator.
- [ ] Dangerous-action replay contract preserving the original intent/idempotency key.
- [ ] Staff-assisted enrollment reset procedure hooks and security telemetry.

## Implementation procedure

1. Implement enrollment confirmation, verification throttles and one-time hashed recovery codes.
2. Require login MFA for staff/SaaS and the baseline's mandatory agent-grant floor.
3. Support WebAuthn/security-key requirements for SaaS without silently substituting a weaker fallback.
4. Bind fresh step-up evidence to session, principal, verification time and auditable event ID.
5. Return MFA_REAUTH_REQUIRED before a dangerous command mutates its subject, then replay the same accepted intent after verification.
6. Require protected/audited enrollment changes and explicitly governed staff-assisted reset with session rotation.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E2.04-AC01 | Expired step-up at the default configured window boundary rejects the dangerous command. | NOT RUN |
| E2.04-AC02 | A verification event from another session or principal cannot authorize execution. | NOT RUN |
| E2.04-AC03 | One recovery code succeeds once and rejects every replay. | NOT RUN |
| E2.04-AC04 | An agent without enrolled MFA cannot receive a grant requiring the MFA floor. | NOT RUN |
| E2.04-AC05 | A cancelled step-up leaves the subject unchanged; successful retry retains the same idempotency intent. | NOT RUN |
| E2.04-AC06 | SaaS WebAuthn-unavailable clients cannot silently bypass required authentication strength. | NOT RUN |

## UI and cross-team handoff

- Provide accessible enrollment, code recovery, security-key and step-up dialogs with focus restoration.
- Keep form intent during reauthentication; do not generate a new financial request or automatically submit a changed amount.

## Boundary and prohibited shortcuts

MFA proves recent authentication; it supplies neither missing permission nor second-person approval.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) · [Section guide](../../../reference/source-guides/backend-08.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../../reference/source-guides/api-09.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/frontend-08.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S010](../../../reference/source-guides/implementation-01.md) | E2 — Identity, IAM/RBAC, dual approval | section-level |
| [SRC139-S027](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5. Roles and Permissions | section-level |
| [SRC139-S047](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.6 Dangerous permissions | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S260](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.1 Authentication | section-level |
| [SRC139-S278](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.8 Authentication attacks | section-level |
| [SRC139-S279](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.9 Permission escalation | section-level |
| [SRC139-S352](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.12 Permission escalation | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
