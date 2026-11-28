# E10.04 — Weighted candidate selection and stable policy evaluation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Choose among eligible agents using versioned configurable weights without coupling fairness to financial correctness.

Parent stage: [E10](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E10.03](../E10.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Versioned routing policy and optimistic guarded configuration API.
- [ ] Candidate ordering from rank input, workload, recency and method boosts.
- [ ] Stable deterministic tie-break and policy snapshot per selection decision.
- [ ] RoutingWeight interface with explicit neutral pre-E12 implementation and replacement contract.

## Implementation procedure

1. Read one audited routing configuration snapshot per candidate computation.
2. Compose tenant-configurable rank/live-weight, inverse workload, recency fairness and specialist boost inputs.
3. Apply stable hash tie-break so equal inputs do not flap unpredictably across retries.
4. Define behavior for missing/unpublished rank through an explicit neutral adapter until E12, with visible implementation status.
5. Preserve hard-gate filtering before every weighted ordering and during each commit attempt.
6. Guard policy edits by routing configuration permissions, MFA and optimistic version.
7. Instrument candidate attempts, stale-data waste, assignment share versus intended weight and starvation indicators.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E10.04-AC01 | Identical inputs/config/version produce deterministic candidate ordering. | NOT RUN |
| E10.04-AC02 | Zero/ineligible candidates cannot gain eligibility through a large boost. | NOT RUN |
| E10.04-AC03 | High-workload agent receives the configured workload penalty on synthetic fixture. | NOT RUN |
| E10.04-AC04 | Conflicting policy edits yield a stale-version response, not lost updates. | NOT RUN |
| E10.04-AC05 | Statistical fixture demonstrates intended selection share and recency fairness within declared test tolerances. | NOT RUN |
| E10.04-AC06 | Neutral rank adapter cannot be reported as computed official rank. | NOT RUN |

## UI and cross-team handoff

- Provide configuration field definitions, effective inherited values, preview diagnostics and stale-edit state.
- Do not expose live routing weight as an official human ranking badge.

## Boundary and prohibited shortcuts

The source defines configurable structure, not universal magic constants; policy owners must supply/version values before affected enablement.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| qa/11 | 1.3.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-11.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S018](../../../reference/source-guides/implementation-01.md) | E10 — Routing & Presence | section-level |
| [SRC139-S148](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17. Routing Engine | section-level |
| [SRC139-S149](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.1 Two-stage model | section-level |
| [SRC139-S153](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.4 Weighted routing | section-level |
| [SRC139-S154](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.5 Workload | section-level |
| [SRC139-S155](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.6 Real-time presence vs scheduled ranking | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
