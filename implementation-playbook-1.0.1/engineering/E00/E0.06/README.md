# E0.06 — Complete continuous integration and the first deployment rehearsal

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make every foundation rule demonstrable and ship a harmless health vertical slice through the full non-production delivery path.

Parent stage: [E0](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E0.05](../E0.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] CI lanes for unit, PostgreSQL integration, architecture, migration, documentation and security checks.
- [ ] Locked-dependency audit, secret scan and static analysis output artifacts.
- [ ] Health/readiness endpoints, structured metrics scaffold and non-production deployment configuration.
- [ ] Foundation completion record with command outputs, build revision, environment identity and unresolved infrastructure prerequisites.

## Implementation procedure

1. Run tests against PostgreSQL rather than substituting SQLite for constraint and locking behavior.
2. Add secret/dependency/SAST scans and enforce required checks on proposed changes.
3. Publish machine-readable test and lint reports with revision identities instead of handwritten PASS claims.
4. Deploy the health slice to the configured non-production target through the same migration-role separation used by CI.
5. Exercise failed readiness, application rollback and missing configuration behavior.
6. Review every E0 gate and leave any environment-dependent check explicitly pending until it is executed.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E0.06-AC01 | A seeded secret and known disallowed dependency fixture block the check pipeline. | NOT RUN |
| E0.06-AC02 | A unit pass cannot conceal a failed PostgreSQL integration lane. | NOT RUN |
| E0.06-AC03 | The deployed health endpoint reports only safe operational data. | NOT RUN |
| E0.06-AC04 | Application rollback after a harmless EXPAND migration succeeds. | NOT RUN |
| E0.06-AC05 | The completion record distinguishes proposed, implemented, executed and passed checks and contains no fabricated runtime evidence. | NOT RUN |

## UI and cross-team handoff

- Deliver API health behavior and frontend build integration notes.
- No user-visible payment workflow should be claimed; later UI substages receive a stable backend integration target.

## Boundary and prohibited shortcuts

A health deployment is foundation evidence only; no financial, authentication or production-readiness gate is waived.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../../reference/source-guides/implementation-03.md) |
| implementation/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md) · [Section guide](../../../reference/source-guides/implementation-04.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| security/12 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/12-SECURE-SDLC.md) · [Section guide](../../../reference/source-guides/security-12.md) |
| qa/01 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/01-QA-STRATEGY.md) · [Section guide](../../../reference/source-guides/qa-01.md) |
| qa/03 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/03-INTEGRATION-TESTS.md) · [Section guide](../../../reference/source-guides/qa-03.md) |
| infrastructure/08 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/08-OBSERVABILITY.md) · [Section guide](../../../reference/source-guides/infrastructure-08.md) |
| infrastructure/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) · [Section guide](../../../reference/source-guides/infrastructure-11.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S008](../../../reference/source-guides/implementation-01.md) | E0 — Foundation & CI skeleton | section-level |
| [SRC139-S214](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29. Technology, Laravel, and Laravel Cloud Standards | section-level |
| [SRC139-S221](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.7 Laravel Cloud deployment architecture | section-level |
| [SRC139-S225](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.11 Dependency/package policy | section-level |
| [SRC139-S229](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.15 Deployment / Migration Safety | section-level |
| [SRC139-S283](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.13 Infrastructure exposure | section-level |
| [SRC139-S287](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.17 Secure development pipeline | section-level |
| [SRC139-S414](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 51. Laravel / Laravel Cloud Verification Notes | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
