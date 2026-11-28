# E14.05 — Tenant float control and period closing

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Reconstruct historical opening, movements, closing and memo facts from complete daily evidence.

Parent stage: [E14](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E14.03](../E14.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Tenant control projection and historical cutoff evidence contracts.
- [ ] Daily closing artifact with exact control identity and memo lines.
- [ ] Period assembly from pinned complete daily artifacts.
- [ ] Rebuild, drift detector and statement correction integration.

## Implementation procedure

1. Implement the exact control identity from domains/26, distinguishing external funding from internal transfers.
2. Prove opening and cutoff balances from retained history; current mutable account state is insufficient.
3. Capture outstanding/posting/write-off/recovery memo facts on their own documented event bases.
4. Keep transfer legs net zero at tenant level while separately showing recipient PendingReversal recovery.
5. Assemble monthly/period results outside the gate from a complete contiguous retained daily manifest including proven zero days, with explicit incomplete-day handling.
6. Sum movement columns only; take opening from the first boundary and closing liability and stock memo values from the final boundary. Never sum daily balances or outstanding-debt stocks as period movement.
7. Persist the month's immutable constituent capture/revision IDs and digests, output revision and replacement link in governed report/export metadata. Do not fabricate a monthly statement_day_windows day or reuse daily publication schema as a month.
8. Make projector rebuild idempotent and reconcile it to full ledger replay and obligation evidence.
9. Route valid later source changes into explicit replacement artifacts rather than overwriting closed history.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E14.05-AC01 | Opening plus classified movements equals closing to exact currency scale. | NOT RUN |
| E14.05-AC02 | A transfer has zero tenant net movement while recipient recovery is shown separately. | NOT RUN |
| E14.05-AC03 | Write-off alters obligation memo totals without altering float liability. | NOT RUN |
| E14.05-AC04 | Missing opening basis or an incomplete daily artifact prevents a complete period claim. | NOT RUN |
| E14.05-AC05 | Later mutation of present balances cannot change a downloaded historical close. | NOT RUN |
| E14.05-AC06 | Two days with closing balance 100 then 150 yield final stock 150, not 250; movement is derived separately and zero days remain in the contiguous manifest. | NOT RUN |
| E14.05-AC07 | A replaced daily constituent creates a traced new period artifact without changing earlier issued contents; unretained constituents prevent issuance. | NOT RUN |

## UI and cross-team handoff

- U14 shows opening/movement/closing identity, independent memo lines and incomplete source days.
- Period export identifies the exact revisions of contributing daily statements.

## Boundary and prohibited shortcuts

FloatControl is a read-side projection, not a second ledger or an inferred current-balance snapshot.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../../reference/source-guides/domains-26.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S037](../../../reference/source-guides/database-02.md) | 5.19 Report admission, durable captures and statement revisions (owner domains/20) | section-level |
| [SRC080-S022](../../../reference/source-guides/implementation-01.md) | E14 — Reporting, Support Lookup, Closing | section-level |
| [SRC139-S180](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 23. Reports | section-level |
| [SRC139-S182](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 23.2 Closing report | section-level |
| [SRC139-S252](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 34. Reconciliation | section-level |
| [SRC139-S253](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 34.1 Agent ledger identity | section-level |
| [SRC139-S256](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 34.4 Closing report | section-level |
| [SRC139-S381](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.2 No settlement workflow | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
