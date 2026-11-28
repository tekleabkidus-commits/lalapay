# E13.01 — Signal catalog and versioned evaluation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement every documented fraud signal family with reproducible source windows and false-positive controls.

Parent stage: [E13](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8](../../E08/README.md), [E12](../../E12/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Signal registry mapped to every row of domains/15 §3.
- [ ] Versioned tenant rule configurations and SaaS templates.
- [ ] Append-only signal evidence with source identifiers, windows and configuration versions.
- [ ] Scheduled and event-triggered evaluators with lag and error metrics.

## Implementation procedure

1. Inventory the entire source signal table, including duplicate references, customization, manual activity, concentration, circular flow and staff behavior.
2. For each signal record calculation, input owner, threshold basis, minimum sample, severity and permitted target.
3. Read immutable payment/reason snapshots and explicit read models; preserve manual and routed source separation.
4. Use bounded tenant-scoped jobs with idempotent evaluation identity and recorded window boundaries.
5. Store supporting evidence and the exact rule version so a reviewer can reproduce the result.
6. Account for provider outage and low-volume false positives before flags become actionable.
7. Instrument coverage gaps and delayed evaluators; absence of data must not look like a clean risk score.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E13.01-AC01 | A seeded example triggers each catalog signal at the expected threshold. | NOT RUN |
| E13.01-AC02 | A low-sample or documented legitimate-use counterexample does not automatically punish the agent. | NOT RUN |
| E13.01-AC03 | Replaying the same evaluation produces no duplicate effective signal. | NOT RUN |
| E13.01-AC04 | Changing current configuration does not rewrite historical signal evidence. | NOT RUN |
| E13.01-AC05 | Foreign-tenant inputs cannot be read or attached by tenant evaluators. | NOT RUN |

## UI and cross-team handoff

- Expose safe evidence summaries, rule/window versions, severity and as-of time to U13.
- Expose unavailable or stale computation explicitly instead of a zero-risk badge.

## Boundary and prohibited shortcuts

Signal computation does not post money, edit transactions or silently change lifecycle state.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/15 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/15-FRAUD-RISK.md) · [Section guide](../../../reference/source-guides/domains-15.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-08.md) |
| domains/09 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-09.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |
| database/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-09.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../../reference/source-guides/backend-06.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC032-S015](../../../reference/source-guides/database-05.md) | 10. Audit & events | section-level |
| [SRC080-S021](../../../reference/source-guides/implementation-01.md) | E13 — Fraud & Risk Center | section-level |
| [SRC139-S097](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.8 Unified external-reference registry | section-level |
| [SRC139-S105](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 13. Customized Deposits | section-level |
| [SRC139-S110](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 13.3 Fraud monitoring | section-level |
| [SRC139-S111](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 14. Payment Not Found | section-level |
| [SRC139-S112](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15. Manual Agent Deposit | section-level |
| [SRC139-S118](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15.6 Manual Deposit Report | section-level |
| [SRC139-S147](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.21 Cherry-Picking Detection Without Historical Reclassification | section-level |
| [SRC139-S165](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.8 Anti-gaming | section-level |
| [SRC139-S175](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22. Fraud & Risk Center | section-level |
| [SRC139-S176](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22.1 Core agent fraud signals | section-level |
| [SRC139-S177](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22.2 Core player fraud/abuse signals | section-level |
| [SRC139-S178](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22.3 Staff/admin risk signals | section-level |
| [SRC139-S302](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Risk/Audit | section-level |
| [SRC139-S314](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.3 Player requests 1,000 but agent says 500 dishonestly | section-level |
| [SRC139-S342](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.2 False withdrawal confirmation | section-level |
| [SRC139-S348](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.8 Manual Deposit abuse | section-level |
| [SRC139-S349](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.9 Customized Deposit abuse | section-level |
| [SRC139-S350](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.10 Ranking gaming | section-level |
| [SRC139-S351](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.11 Presence gaming | section-level |
| [SRC139-S408](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.29 Historical Fraud Classification | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
