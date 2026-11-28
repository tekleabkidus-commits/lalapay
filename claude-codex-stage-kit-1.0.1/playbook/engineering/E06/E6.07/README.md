# E6.07 — PSP callback mode and provider reversal cases

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Support capability-gated deposit callbacks and typed provider reversal evidence without reopening deposit finality.

Parent stage: [E6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6.06](../E6.06/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Effective PSP-mode capability/feature gate for new deposits.
- [ ] Reversal event validator and REPORTED case linkage for confirmed deposits.
- [ ] Dual-controlled full Flow 21 re-credit and evidence-based NO_RECREDIT outcome.
- [ ] Staff reversal notification/report dimensions and source-version correction request.

## Implementation procedure

1. Enable new PSP deposits only when declared ACK/status lookup semantics prove financial finality; OFF leaves in-flight completion intact.
2. Reuse the finality closure for authenticated inbox-deduplicated callback results.
3. Validate reversal original reference, tenant lineage, amount/currency, event reference and timestamp before case application.
4. CAS NONE to REPORTED and open durable case/evidence record without ledger writes or immediate agent notification.
5. Treat reversal before deposit finality or content mismatch as contradiction evidence, never automatic financial repair.
6. For agent re-credit require two distinct approvals, MFA and evidence, lock deposit before account, apply full Flow 21 reversal of original DEPOSIT_DEBIT and run Flow 23 for a frozen recipient.
7. Keep deposit CONFIRMED and publish only permitted reversal-status transitions, reporting correction request and resolution notification.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E6.07-AC01 | RECEIVED_ONLY without a finality lookup mechanism cannot enable PSP deposits. | NOT RUN |
| E6.07-AC02 | Duplicate valid reversal events create one case; another event for the same original is superseded. | NOT RUN |
| E6.07-AC03 | Wrong amount/currency/tenant stays MISMATCH with no ledger or state application. | NOT RUN |
| E6.07-AC04 | Reversal intake makes zero ledger writes and leaves CONFIRMED unchanged. | NOT RUN |
| E6.07-AC05 | Re-credit racing direct reversal of the same debit yields one full reversal only. | NOT RUN |
| E6.07-AC06 | Re-credit into RISK_FROZEN runs obligation recovery in the same commit; NO_RECREDIT posts nothing. | NOT RUN |

## UI and cross-team handoff

- Provide staff case timeline, immutable provider evidence, separate verdicts and approval status.
- Agent receives a balance/status projection only after the authorized resolution; player terminal status remains truthful.

## Boundary and prohibited shortcuts

Deposit reversals use Flow 21, never withdrawal Flow 24. E13 later expands the minimal durable case contract into the full Fraud Center; real provider semantics remain E17-gated.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../../reference/source-guides/domains-25.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../../reference/source-guides/api-07.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S032](../../../reference/source-guides/backend-04.md) | Flow 21 — REVERSAL (immediate, balance-sufficient) | section-level |
| [SRC029-S023](../../../reference/source-guides/database-02.md) | 5.5 `deposit_requests` | section-level |
| [SRC080-S014](../../../reference/source-guides/implementation-01.md) | E6 — Deposits | section-level |
| [SRC139-S199](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.8 PSP Callback Acknowledgement Semantics | section-level |
| [SRC139-S200](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | FINANCIAL_FINALITY | section-level |
| [SRC139-S201](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | RECEIVED_ONLY | section-level |
| [SRC139-S337](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.26 PSP callback 2xx means receipt only | section-level |
| [SRC139-S411](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.32 PSP Acknowledgement Semantics | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
