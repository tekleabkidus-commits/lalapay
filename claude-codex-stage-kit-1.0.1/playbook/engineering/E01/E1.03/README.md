# E1.03 — Implement typed settings, effective history and historical day windows

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Persist financial configuration changes and validated effective UTC windows so caps and statements never depend on mutable current settings.

Parent stage: [E1](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E1.02](../E1.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Typed settings validators, optimistic versions and append-only settings history.
- [ ] Effective-setting resolver returning source version and binding time.
- [ ] Stored reporting/cap day windows with timezone, local label and UTC bounds.
- [ ] Timezone-change preview/validation contract with transition protection and audit.

## Implementation procedure

1. Inventory every financially relevant setting and its consuming flow's snapshot moment from owner documents.
2. Persist each accepted edit with before/after, actor, version and effective time rather than updating history.
3. Resolve historical settings using the event/binding time supplied by the owning operation.
4. Schedule timezone changes no earlier than the next old-zone midnight and validate contiguous UTC windows.
5. Reject overlapping windows, omitted intervals, ambiguous duplicate labels and repeated edits during transition protection.
6. Expose the stricter inherited/new-window headroom inputs for the Limits module; do not move or rewrite prior consumption.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E1.03-AC01 | Changing expiry or reassignment settings leaves an already bound transaction fixture's snapshot unchanged. | NOT RUN |
| E1.03-AC02 | A 23-hour and 25-hour local day each produces exactly one stored window. | NOT RUN |
| E1.03-AC03 | Eastward and westward timezone changes cannot replenish current daily headroom. | NOT RUN |
| E1.03-AC04 | An overlapping/duplicate-label transition is rejected with actionable validation detail. | NOT RUN |
| E1.03-AC05 | Concurrent settings edits using one version allow one update and return stale-version feedback for the other. | NOT RUN |

## UI and cross-team handoff

- Show current value, effective date, pending timezone change and historical version where relevant.
- Timezone preview must display stored UTC boundaries and explain why a transition is refused; do not calculate historical membership in the browser.

## Boundary and prohibited shortcuts

E1 stores and validates history; E3 Limits and E14 capture consumers perform their own serialized decisions against that history.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../../reference/source-guides/domains-01.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| database/01 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/database-01.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S037](../../../reference/source-guides/database-02.md) | 5.19 Report admission, durable captures and statement revisions (owner domains/20) | section-level |
| [SRC029-S050](../../../reference/source-guides/database-02.md) | Addendum (R-005) — typed tenant settings added by the audit corrections | section-level |
| [SRC080-S009](../../../reference/source-guides/implementation-01.md) | E1 — Tenancy & TenantContext | section-level |
| [SRC139-S010](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.6 Existing transactions preserve history | section-level |
| [SRC139-S014](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.3 Tenant | section-level |
| [SRC139-S024](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 4. Tenant White-Label Customization | section-level |
| [SRC139-S026](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 4.2 Currency | section-level |
| [SRC139-S172](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 20. Transaction Limits | section-level |
| [SRC139-S269](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.10 Time authority | section-level |
| [SRC139-S293](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Platform/Tenant | section-level |
| [SRC139-S303](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.1 Snapshot-at-transaction-time rule | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
