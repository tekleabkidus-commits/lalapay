# E13.02 — Risk cases and governed consequences

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Build assignment, evidence review and case decisions while preserving the narrow automatic-action boundary.

Parent stage: [E13](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E13.01](../E13.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Tenant-scoped case commands and queries.
- [ ] Append-only notes, evidence links, reviewer assignments and state history.
- [ ] Explicit integration with authorized Agents lifecycle operations.
- [ ] Audited SaaS cross-tenant analytic queries with flag-only output.

## Implementation procedure

1. Translate the owner case transition table into validated commands; keep these states separate from generic dual-approval states.
2. Authorize every assignment, evidence access, decision and consequence independently.
3. Version case mutations and reject stale decisions rather than overwriting another review.
4. Implement false-positive dismissal with retained reasons and original signal evidence.
5. Call the documented Agents authority for permitted BLOCKED/RISK_FROZEN consequences; record correlation and the resulting operation.
6. Keep cross-tenant clustering behind audited SaaSContext and flag-only behavior.
7. Expose queue ageing and action failure as operational work rather than fabricating successful enforcement.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E13.02-AC01 | Unauthorized staff cannot assign or decide a case through direct API calls. | NOT RUN |
| E13.02-AC02 | Two simultaneous decisions cannot erase the losing review. | NOT RUN |
| E13.02-AC03 | Dismissal retains the original evidence and reason history. | NOT RUN |
| E13.02-AC04 | Fraud cannot suspend, activate or financially adjust an agent through an invented consequence. | NOT RUN |
| E13.02-AC05 | Cross-tenant analytics produces no tenant-visible foreign evidence or automatic punishment. | NOT RUN |

## UI and cross-team handoff

- Provide case list filters, detail timeline, evidence permissions and allowed actions for U13.
- Distinguish risk decision success from a pending or failed downstream lifecycle operation.

## Boundary and prohibited shortcuts

Do not equate a risk case decision with a dual approval or a financial correction.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/15 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/15-FRAUD-RISK.md) · [Section guide](../../../reference/source-guides/domains-15.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| security/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) · [Section guide](../../../reference/source-guides/security-05.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| domains/21 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) · [Section guide](../../../reference/source-guides/domains-21.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S021](../../../reference/source-guides/implementation-01.md) | E13 — Fraud & Risk Center | section-level |
| [SRC139-S175](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22. Fraud & Risk Center | section-level |
| [SRC139-S178](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22.3 Staff/admin risk signals | section-level |
| [SRC139-S179](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 22.4 Cross-tenant analytics | section-level |
| [SRC139-S302](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Risk/Audit | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
