# E7.03 — Reason catalog governance, protected seeds and handshake

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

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
| domains/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) · [Section guide](../../../reference/source-guides/domains-11.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
