# E4.05 — Implement independent approval, ceilings and active-account selection

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make account approval and activation race-safe, with baseline ceilings and a safe schema path for any configured cardinality change.

Parent stage: [E4](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E4.04](../E4.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Approval/decline decision records tied to the exact account version.
- [ ] AccountCeilingGuard and active/inactive selection handlers.
- [ ] Default one-active-per-method partial unique constraint and controlled configuration migration plan.
- [ ] Pending-approval age/coverage/churn metrics and account drift detector.

## Implementation procedure

1. Require agent_payment_accounts.approve, current dangerous-action MFA and a checker distinct from the exact version creator.
2. Keep trusted-agent auto-approval default OFF and apply it only under documented tenant configuration.
3. Serialize account count and active selection under the per-agent lock consistent with account-before-agent ordering when both are needed.
4. Enforce baseline maximum six stored per method, three ACTIVE total and one ACTIVE per method.
5. Handle activate/deactivate/remove/approve races with current status/version checks and the DB uniqueness backstop.
6. Treat any policy allowing multiple active accounts per method as reviewed EXPAND/TOLERATE configuration work, never a runtime hot-drop of the default index.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E4.05-AC01 | The creator of a version cannot approve it even with both role grants. | NOT RUN |
| E4.05-AC02 | Two simultaneous activations for one method cannot violate the unique constraint. | NOT RUN |
| E4.05-AC03 | The seventh stored account or fourth active account fails the applicable baseline ceiling. | NOT RUN |
| E4.05-AC04 | An approval racing removal cannot resurrect a removed account. | NOT RUN |
| E4.05-AC05 | Switching active account while an assignment snapshots it yields one stable approved version. | NOT RUN |
| E4.05-AC06 | A config variant is not enabled while its database enforcement still contradicts the configured ceiling. | NOT RUN |

## UI and cross-team handoff

- Provide account approval queue, version/evidence comparison, independent-checker feedback and ceiling-specific validation.
- Agent selection controls show pending/inactive/active states and preserve a pending operation during stale-version refresh without blind resubmit.

## Boundary and prohibited shortcuts

Account approval is separate from generic dual approval unless explicitly required by its owner; the distinct creator/checker rule always applies.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/04 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) · [Section guide](../../../reference/source-guides/domains-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S022](../../../reference/source-guides/database-02.md) | 5.4 `agent_payment_accounts` + versions | section-level |
| [SRC080-S012](../../../reference/source-guides/implementation-01.md) | E4 — Agents, hierarchy, payment accounts | section-level |
| [SRC139-S052](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 7. Payment Methods | section-level |
| [SRC139-S059](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9. Agent Payment Accounts | section-level |
| [SRC139-S060](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.1 Stored vs active | section-level |
| [SRC139-S061](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.2 Agent capabilities | section-level |
| [SRC139-S062](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.3 Approval mode | section-level |
| [SRC139-S296](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent | section-level |
| [SRC139-S353](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.13 Payment-account switching race | section-level |
| [SRC139-S395](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.16 Payment accounts | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
