# E16.06 — Migration, rollback and complete browser qualification

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Prove mixed-version deployment and all documented UI journeys before accepting a release candidate.

Parent stage: [E16](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E16.02](../E16.02/README.md), [E16.04](../E16.04/README.md), [E16.05](../E16.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] EXPAND/TOLERATE/ENABLE/CONTRACT migration and rollback evidence.
- [ ] Old/new worker, API, event and frontend compatibility matrix.
- [ ] Four-app browser/accessibility/responsive journey results.
- [ ] Release candidate acceptance dossier with remaining gates.

## Implementation procedure

1. Run clean install and upgrade from the supported predecessor using real migrations and database roles.
2. Exercise N/N+1 workers and clients against tolerant schema/event states with financial traffic in flight.
3. Verify feature disable/rollback leaves committed money and evidence valid; destructive CONTRACT is separately gated.
4. Complete every UI stage/substage on target browsers including mobile Safari and restricted iframe cookies.
5. Test keyboard/focus/screen-reader/error announcements, responsive tables, reconnect and offline non-mutation behavior.
6. Verify assets for existing checkout sessions remain available through deployment.
7. Collect failed/skipped scenarios and source deviations in the release dossier; require qualified review of remaining risk.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E16.06-AC01 | Rollback cannot erase ledger entries, transfer legs, cases or published revisions. | NOT RUN |
| E16.06-AC02 | Older tolerant consumers survive newly introduced documented entry/state values. | NOT RUN |
| E16.06-AC03 | An in-progress checkout survives the supported asset retention/deployment window. | NOT RUN |
| E16.06-AC04 | No offline client queues a financial command for automatic later execution. | NOT RUN |
| E16.06-AC05 | All documented critical browser journeys and accessibility requirements have actual results. | NOT RUN |
| E16.06-AC06 | A source blocker cannot be waived by calling an incomplete item out of scope. | NOT RUN |

## UI and cross-team handoff

- U16 owns detailed browser evidence and U18 consumes the accepted interface build.
- Every screen's real API behavior is verified before its integration milestone passes.

## Boundary and prohibited shortcuts

No release declaration from screenshots, generated tests or a successful build alone.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| database/11 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/11-MIGRATION-STANDARDS.md) · [Section guide](../../../reference/source-guides/database-11.md) |
| infrastructure/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) · [Section guide](../../../reference/source-guides/infrastructure-11.md) |
| qa/10 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) · [Section guide](../../../reference/source-guides/qa-10.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../../reference/source-guides/frontend-07.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |
| frontend/10 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) · [Section guide](../../../reference/source-guides/frontend-10.md) |
| implementation/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md) · [Section guide](../../../reference/source-guides/implementation-04.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S024](../../../reference/source-guides/implementation-01.md) | E16 — Hardening | section-level |
| [SRC139-S229](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.15 Deployment / Migration Safety | section-level |
| [SRC139-S270](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A. Application Security and Penetration-Testing Program | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
