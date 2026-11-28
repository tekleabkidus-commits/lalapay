# E10.03 — Shared deposit and withdrawal eligibility gates

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement the canonical hard-gate set as one reusable policy object evaluated both before and during binding.

Parent stage: [E10](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E10.02](../E10.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] DepositEligibility and WithdrawalEligibility shared gate registries.
- [ ] PresenceGate integration and emergency exclusion input.
- [ ] Fresh in-lock cap/account/horizon checks shared with Flows 1/8/9.
- [ ] Gate-elimination reasons and architecture parity assertions.

## Implementation procedure

1. Map every domains/12 deposit hard gate: ACTIVE, presence, approved method account, capacity, resolved limits and AVAILABLE.
2. Map withdrawal gates: ACTIVE, presence, method service, capacity, max limits, probation policy, prior-assignee exclusion and hold headroom.
3. Include applicable agent emergency stop in both directions without changing agent lifecycle.
4. Evaluate preliminary candidates outside transaction using advisory data, but reuse exact gate objects under canonical lock closure.
5. Query current cap sums using E3 Limits at after-lock admitted time and immutable consumption-day rules.
6. Lock account only for withdrawal cap serialization when required, without checking balance or reserving float.
7. Identify required account sets before redirect locks and preserve old/new cap attribution.
8. Expose aggregate eliminated-by-gate telemetry without disclosing individual agent eligibility details to players.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E10.03-AC01 | Each individual gate independently eliminates a candidate in both stages. | NOT RUN |
| E10.03-AC02 | SUSPENDED withdrawal candidate regression is covered explicitly. | NOT RUN |
| E10.03-AC03 | Stage-1 stale lifecycle/account/presence/cap/horizon data never slips through Stage 2. | NOT RUN |
| E10.03-AC04 | Withdrawal candidate with zero/negative ledger balance is not rejected solely for float. | NOT RUN |
| E10.03-AC05 | Agent emergency stop removes candidate immediately and lifting it restores normal gate evaluation. | NOT RUN |
| E10.03-AC06 | Architecture audit finds no duplicate local eligibility logic outside shared gate implementations. | NOT RUN |

## UI and cross-team handoff

- Backoffice diagnostic views receive aggregate gate bottlenecks and permissioned configuration explanations.
- Agent view describes own ineligibility without exposing another agent financial information.

## Boundary and prohibited shortcuts

Risk score, staff boost or starvation fairness can never admit a hard-gate failure.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| domains/04 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) · [Section guide](../../../reference/source-guides/domains-04.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S012](../../../reference/source-guides/backend-04.md) | Flow 1 — Deposit routing (assignment + routing exposure) | section-level |
| [SRC020-S019](../../../reference/source-guides/backend-04.md) | Flow 8 — Withdrawal assignment | section-level |
| [SRC080-S018](../../../reference/source-guides/implementation-01.md) | E10 — Routing & Presence | section-level |
| [SRC139-S004](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2. Product Principles | section-level |
| [SRC139-S009](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.5 Real-time eligibility, scheduled performance | section-level |
| [SRC139-S089](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12. Deposit Flow | section-level |
| [SRC139-S091](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.2 Agent eligibility | section-level |
| [SRC139-S123](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.4 Withdrawal routing | section-level |
| [SRC139-S148](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17. Routing Engine | section-level |
| [SRC139-S149](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.1 Two-stage model | section-level |
| [SRC139-S150](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.2 Deposit routing | section-level |
| [SRC139-S151](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Deposit reassignment rule | section-level |
| [SRC139-S152](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.3 Withdrawal routing | section-level |
| [SRC139-S154](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.5 Workload | section-level |
| [SRC139-S312](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.1 Agent float 500, deposit request 1,000 | section-level |
| [SRC139-S345](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.5 Withdrawal liquidity intentionally unknown | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
