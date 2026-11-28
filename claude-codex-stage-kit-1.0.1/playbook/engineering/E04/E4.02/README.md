# E4.02 — Implement lifecycle transitions and the single capability matrix

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Centralize all status-dependent actions with CAS, current-state guards and explicit system-completion overrides.

Parent stage: [E4](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E4.01](../E4.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] AgentCapabilityGate generated from the canonical five-status disposition matrix.
- [ ] Permissioned activation/suspension/block/risk-freeze/release command handlers.
- [ ] Atomic E3 risk-state contract integration and status-change audit/outbox.
- [ ] Lifecycle transition/version errors and action-availability projection.

## Implementation procedure

1. Implement PENDING, ACTIVE, SUSPENDED, BLOCKED and RISK_FROZEN capabilities without inline status checks elsewhere.
2. Validate each transition's canonical permission, required reason/evidence and current-status CAS.
3. Acquire account(s) before agent rows whenever both are needed; never invert the financial lock order.
4. Check zero OUTSTANDING obligations in the release transaction and preserve unrelated restrictions.
5. Allow SUSPENDED documented in-flight completions while preventing new bindings; refuse BLOCKED/RISK_FROZEN actor rights.
6. Restrict fraud automation structurally to BLOCKED/RISK_FROZEN and let already-started provider operations complete through system finality.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E4.02-AC01 | Every matrix cell has an allow/deny or explicit system-disposition assertion. | NOT RUN |
| E4.02-AC02 | Two simultaneous staff transitions yield one success and one INVALID_STATE_TRANSITION. | NOT RUN |
| E4.02-AC03 | Risk release fails with one OUTSTANDING obligation and is not triggered by write-off/recovery alone. | NOT RUN |
| E4.02-AC04 | Fraud-facing mutation cannot activate or unsuspend an agent. | NOT RUN |
| E4.02-AC05 | A started provider-finality fixture remains completable after block/freeze. | NOT RUN |
| E4.02-AC06 | No action creates a new hold/exposure or PAYOUT_CLAIMED transition while outstanding-obligation restrictions apply. | NOT RUN |

## UI and cross-team handoff

- Supply server-calculated action availability, precise status banners and transition reason/evidence forms.
- Distinguish already-started system completion from forbidden agent actions; do not offer a generic unblock shortcut.

## Boundary and prohibited shortcuts

Matrix unit/contract coverage is not proof of E6/E7 transaction integration; real workflow race evidence lands with those stages.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| backend/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) · [Section guide](../../../reference/source-guides/backend-08.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S020](../../../reference/source-guides/database-02.md) | 5.2 `agents` | section-level |
| [SRC080-S012](../../../reference/source-guides/implementation-01.md) | E4 — Agents, hierarchy, payment accounts | section-level |
| [SRC139-S011](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3. Multi-Tenant Hierarchy | section-level |
| [SRC139-S015](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.4 Agent and sub-agent | section-level |
| [SRC139-S016](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.5 Authoritative Agent Lifecycle — V4 | section-level |
| [SRC139-S017](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | PENDING | section-level |
| [SRC139-S018](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | ACTIVE | section-level |
| [SRC139-S019](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | SUSPENDED | section-level |
| [SRC139-S020](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | BLOCKED | section-level |
| [SRC139-S021](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | RISK_FROZEN | section-level |
| [SRC139-S022](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Status transition permissions | section-level |
| [SRC139-S023](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.6 Agent Status × Transaction Disposition Matrix | section-level |
| [SRC139-S296](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent | section-level |
| [SRC139-S396](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.17 Agent lifecycle | section-level |
| [SRC139-S402](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.23 V4 Agent Status Semantics | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
