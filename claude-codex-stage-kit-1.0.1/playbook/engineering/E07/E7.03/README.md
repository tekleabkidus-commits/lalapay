# E7.03 — Reason catalog governance, protected seeds and handshake

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Ensure that the reason the agent confirmed is exactly the action and performance classification executed.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.01](../E7.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Versioned tenant reason CRUD/reactivation with permanent code uniqueness.
- [ ] Complete protected seed set including all addenda and actor-selection restrictions.
- [ ] Single ReasonResolver used inside all reason-driven transitions.
- [ ] Append-only reason snapshots and staff change/audit contracts.

## Implementation procedure

1. Seed the original five protected reasons plus HOLD_HORIZON_SYSTEM, PLAYER_CANCELLED_SYSTEM and PROVIDER_HOLD_REVOKED_SYSTEM.
2. Lock protected actions and prevent deletion/deactivation while permitting approved text/translation edits.
3. Increment version for action, impact, active and label changes; pure sort-only edits retain the version.
4. Require MFA/effective permissions for action and performance-impact configuration.
5. Fetch active reasons with action/category/impact/version and enforce allowed selecting actor.
6. In the deciding DB transaction validate active state and submitted reason_version before the transition.
7. On mismatch return 409 REASON_CONFIGURATION_CHANGED without side effects and require fresh explicit UI confirmation.
8. Snapshot the exact authorizing configuration and unpaid acknowledgement for historical consumers.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.03-AC01 | Tenant action edits on each protected reason are rejected by both policy and DB safeguard. | NOT RUN |
| E7.03-AC02 | Code reuse after deactivation is impossible; reactivation increments version. | NOT RUN |
| E7.03-AC03 | Label change triggers a stale-version conflict, while sort-only change does not alter action semantics. | NOT RUN |
| E7.03-AC04 | Agent submissions of system/player-only reasons are denied. | NOT RUN |
| E7.03-AC05 | Reason edit racing use either commits the old displayed version or rejects with 409; no mismatched action commits. | NOT RUN |
| E7.03-AC06 | Ranking/report fixture reads remain unchanged when current reason configuration changes. | NOT RUN |

## UI and cross-team handoff

- Provide full reason-table columns, protected locks, display/action preview and optimistic-edit conflict contracts.
- Reason picker must show resulting CANCEL/REDIRECT and never auto-resubmit after a version conflict.

## Boundary and prohibited shortcuts

The legacy phrase five protected reasons is superseded by the addenda; do not silently omit the three later protected reasons.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) · [Section guide](../../../reference/source-guides/domains-11.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S021](../../../reference/source-guides/database-02.md) | 5.3 `tenant_withdrawal_reasons` | section-level |
| [SRC032-S009](../../../reference/source-guides/database-05.md) | 5. `withdrawal_payout_destination_snapshots` | section-level |
| [SRC032-S010](../../../reference/source-guides/database-05.md) | 6. `withdrawal_reason_snapshots` | section-level |
| [SRC032-S011](../../../reference/source-guides/database-05.md) | 6.1 `tenant_withdrawal_reasons` usage discipline | section-level |
| [SRC032-S021](../../../reference/source-guides/database-05.md) | Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0 | section-level |
| [SRC080-S015](../../../reference/source-guides/implementation-01.md) | E7 — Withdrawals | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S122](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.3 Name/account matching | section-level |
| [SRC139-S126](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.7 Tenant-configurable withdrawal cancellation/reassignment reasons | section-level |
| [SRC139-S130](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.11 Cancellation reason permissions | section-level |
| [SRC139-S131](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.12 Agent-performance effect of withdrawal reasons | section-level |
| [SRC139-S143](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.17 Withdrawal Reason Versioning and Permanent Codes | section-level |
| [SRC139-S144](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.18 SaaS-Protected Withdrawal Reasons | section-level |
| [SRC139-S293](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Platform/Tenant | section-level |
| [SRC139-S299](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Withdrawal | section-level |
| [SRC139-S323](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.12 Withdrawal account-name mismatch with required deposit/account identity | section-level |
| [SRC139-S335](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.24 Reason configuration changes while agent acts | section-level |
| [SRC139-S343](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.3 Wrong withdrawal destination | section-level |
| [SRC139-S372](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 47. Withdrawal Reason Configuration — Detailed Backoffice Requirement | section-level |
| [SRC139-S384](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.5 Cancellation reason controls behavior | section-level |
| [SRC139-S385](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.6 Account-name mismatch | section-level |
| [SRC139-S405](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.26 Permanent Withdrawal Reason Codes | section-level |
| [SRC139-S406](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.27 Protected Safety Reasons | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
