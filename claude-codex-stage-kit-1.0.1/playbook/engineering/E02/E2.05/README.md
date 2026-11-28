# E2.05 — Implement exact-payload dual approval and atomic execution

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Build the shared approval mechanism once with canonical states, independent eligible checkers and transactionally consumed authority.

Parent stage: [E2](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E2.04](../E2.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] dual_approval_requests schema and shared state-transition service.
- [ ] Canonical payload/hash binding and initiator/checker/evidence audit contracts.
- [ ] Execution-validation interface that participates in the owning command's transaction.
- [ ] Expiry/rejection settlement rules and deterministic replay/race tests.

## Implementation procedure

1. Use only PENDING, APPROVED, REJECTED, EXPIRED and EXECUTED in the shared table; keep subject-specific states in subject tables.
2. Persist exact action, subject/version, payload hash, initiator, evidence and required permission(s).
3. Require a distinct eligible checker with current permission and fresh MFA; validate conditional extra permissions for their action.
4. Revalidate both actors, status, expiry and exact payload immediately before the owner executes.
5. Mark EXECUTED in the same database transaction as the subject effect; use the owner's lock order, never approval-first then account.
6. Settle withdrawn/rejected unexecuted authority as REJECTED with typed subject audit reason, and stale pending authority as EXPIRED; preserve immutable evidence.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E2.05-AC01 | Initiator equals checker is rejected even when the actor holds OWN or multiple roles. | NOT RUN |
| E2.05-AC02 | An APPROVED request with changed amount, policy, evidence or subject version cannot execute. | NOT RUN |
| E2.05-AC03 | Two concurrent executions produce one subject effect and one EXECUTED transition. | NOT RUN |
| E2.05-AC04 | Revoked boundary/permission or inactive checker at execution causes safe rejection. | NOT RUN |
| E2.05-AC05 | Rolling back the subject effect also rolls back approval consumption. | NOT RUN |
| E2.05-AC06 | Shared-table CANCELLED is invalid while a withdrawal subject may legitimately be CANCELLED. | NOT RUN |

## UI and cross-team handoff

- Provide generic proposal, pending review, checker comparison, rejection, expiry and executed-receipt projections.
- Show immutable approved payload differences and require a new proposal for changed consequences; never display approval as completed money movement.

## Boundary and prohibited shortcuts

Synthetic DB commands prove the mechanism here; each financial/report/debt owner must add action-specific eligibility, lock-order and finality tests.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../../reference/source-guides/implementation-03.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S007](../../../reference/source-guides/api-05.md) | 4. Dual-control workflow shape (normative contract) | section-level |
| [SRC020-S040](../../../reference/source-guides/backend-04.md) | 31. Authorization | section-level |
| [SRC029-S031](../../../reference/source-guides/database-02.md) | 5.13 `dual_approval_requests` | section-level |
| [SRC032-S013](../../../reference/source-guides/database-05.md) | 8. Authorization | section-level |
| [SRC080-S010](../../../reference/source-guides/implementation-01.md) | E2 — Identity, IAM/RBAC, dual approval | section-level |
| [SRC139-S027](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5. Roles and Permissions | section-level |
| [SRC139-S047](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 5.6 Dangerous permissions | section-level |
| [SRC139-S102](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.13 Resolve-on-Behalf — V4 Mandatory Control | section-level |
| [SRC139-S103](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Confirm / Customized Confirm on behalf | section-level |
| [SRC139-S104](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Payment Not Found on behalf | section-level |
| [SRC139-S352](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.12 Permission escalation | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
