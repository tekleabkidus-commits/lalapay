# E14.03 — Daily revisions, canonical totals and correction notices

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Publish and retain immutable complete daily statement revisions with durable discovery of corrections.

Parent stage: [E14](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E14.02](../E14.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] OPEN/CLOSING/FINAL publication state machinery and revision storage.
- [ ] Independent exact-decimal totals and canonical allowlist/digest validation.
- [ ] Correction-request version coverage and retained replacement notices.
- [ ] Duplicate publication convergence and evidence-retention references.
- [ ] Manual source-backed correction request with reports.statements.correct, current MFA and independent dual approval.

## Implementation procedure

1. Store immutable historical window bounds and require H at or beyond the window end before FINAL.
2. Represent unavailable preview as unavailable with null totals/digest rather than a false zero day.
3. Independently derive row_count and all status/finality totals from captured rows before hashing.
4. Use the canonical allowlist and RFC8785 then SHA-256 exactly; exclude live risk/staff/PII/reversal projection fields.
5. Publish the first FINAL as revision 1; later complete replacements carry supersedes_revision and immutable notices.
6. Implement api/05 §9.1 POST /backoffice/v1/statements/{publication_id}/corrections with revision, source_type, source_ref, source_version, reason and evidence_refs, Idempotency-Key, current permission/MFA and independent checker. Seal approved source-backed recapture intent; never accept arbitrary replacement canonical rows.
7. At manual correction execution recheck actor authority, lineage/scope, publication revision, source version and any applicable current correction policy/evidence. Stale or changed facts require owner-governed refusal/reproposal; approval is not an editing bypass.
8. Clear only correction requests whose approved source versions are demonstrably included in the capture.
9. Preserve previous revisions and their referenced captures; new source changes after capture remain pending.
10. Make public consumers replace the previous day's contribution atomically rather than add both revisions.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E14.03-AC01 | All three release fixtures match schema, independent totals and digest. | NOT RUN |
| E14.03-AC02 | Changing a row with stale totals fails even after recalculating a digest. | NOT RUN |
| E14.03-AC03 | A proven zero day has real zero totals and digest; absent coverage does not. | NOT RUN |
| E14.03-AC04 | Correction arriving between capture and publication survives for the next revision. | NOT RUN |
| E14.03-AC05 | Old revisions remain byte-identical after live finality changes. | NOT RUN |
| E14.03-AC06 | Duplicate publication/notices never trigger player credit or debit. | NOT RUN |
| E14.03-AC07 | Manual replacement fails with missing permission/MFA, self-checker, changed source/revision/scope or changed applicable policy/evidence; no arbitrary row or financial mutation occurs. | NOT RUN |

## UI and cross-team handoff

- U14 distinguishes open/closing/final, preview availability, active revision and pending replacement.
- Show exact download revision and immutable correction reasons with notice discovery.

## Boundary and prohibited shortcuts

Statement replacement is evidence publication, never a second financial posting.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../../reference/source-guides/api-02.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| docs-external/integration/01 | 2.1.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/01-lalapay-openapi.yaml) · [Section guide](../../../reference/source-guides/docs-external-integration-01.md) |
| docs-external/integration/fixtures/customization-exception-final-v2 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/fixtures/customization-exception-final-v2.json) · [Section guide](../../../reference/source-guides/docs-external-integration-fixtures-customization-exception-final-v2.md) |
| docs-external/integration/fixtures/five-withdrawals-final-v2 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/fixtures/five-withdrawals-final-v2.json) · [Section guide](../../../reference/source-guides/docs-external-integration-fixtures-five-withdrawals-final-v2.md) |
| docs-external/integration/fixtures/zero-activity-final-v2 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/fixtures/zero-activity-final-v2.json) · [Section guide](../../../reference/source-guides/docs-external-integration-fixtures-zero-activity-final-v2.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S013](../../../reference/source-guides/api-05.md) | 9.1 Manual statement correction | section-level |
| [SRC029-S037](../../../reference/source-guides/database-02.md) | 5.19 Report admission, durable captures and statement revisions (owner domains/20) | section-level |
| [SRC032-S022](../../../reference/source-guides/database-05.md) | Release 2.0 consumption and projection clarification | section-level |
| [SRC080-S022](../../../reference/source-guides/implementation-01.md) | E14 — Reporting, Support Lookup, Closing | section-level |
| [SRC080-S033](../../../reference/source-guides/implementation-01.md) | Release-2.1 review follow-up (CHG-0008) | section-level |
| [SRC139-S180](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 23. Reports | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
