# E5.07 — Certify FakeProvider and publish the payment integration harness

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Provide deterministic provider behavior, fault injection and a reusable evidence-producing contract battery before real adapter work.

Parent stage: [E5](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E5.06](../E5.06/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Deterministic FakeProvider implementing all adapter methods and the full capability matrix.
- [ ] Scriptable success/failure/timeout/lost-response/callback-order/reversal/hold-revocation fixtures.
- [ ] Contract runner with adapter-version/capability evidence and exact amount round-trip corpus.
- [ ] E6/E7 integration handoff, unresolved real-provider questions and E17 certification template.

## Implementation procedure

1. Parameterize FakeProvider across RESERVE_CONFIRM_RELEASE, DEBIT_AND_REFUND and PSP_CALLBACK without assuming any real provider semantics.
2. Record fake executions/key collisions/references so tests prove actual one-effect behavior rather than checking only responses.
3. Support COMPLETED_ONLY and ACCEPTED_AND_COMPLETED lookup, both acknowledgement meanings and certified/absent idempotency modes.
4. Inject crashes, duplicate callbacks, contradictory contents, response loss and late definitive finality at every operation class.
5. Run the full normalization/idempotency/lookup/ack/refund/reference/error/amount/reversal battery, including 10000 random exact-scale amount round trips.
6. Record independent fake, model, PostgreSQL integration and future real-sandbox evidence separately; hand real-provider questionnaire gaps to E17 and keep Paydrom uncertified.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E5.07-AC01 | Every withdrawal mode exercises its own cancellation/release/refund-safe path. | NOT RUN |
| E5.07-AC02 | Same-key double-send for every financial method produces the declared one execution. | NOT RUN |
| E5.07-AC03 | 10000 amounts including .01/.99 and configured maxima round-trip byte-identically with no float conversion. | NOT RUN |
| E5.07-AC04 | Hold revocation/credit reversal capability fixtures reach the correct owner contract and mismatches never apply. | NOT RUN |
| E5.07-AC05 | Response loss followed by recovery converges on one finality effect in the integrated E6/E7 harness. | NOT RUN |
| E5.07-AC06 | An unproven real-provider capability cannot inherit PASS from FakeProvider or documentation fixtures. | NOT RUN |

## UI and cross-team handoff

- Publish stable fake scenarios for loading, ambiguity, declined capability, stale state and recovery UI tests.
- Sandbox UI must identify simulated operations; future live integration status depends on recorded real certification.

## Boundary and prohibited shortcuts

FakeProvider unblocks development only. Production adapter enablement requires E17 confirmed documentation and provider sandbox evidence, plus the joined E2/E3/payment gates.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../../reference/source-guides/api-07.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../../reference/source-guides/api-08.md) |
| docs-external/integration/03 | 2.1.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/03-CERTIFICATION-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-03.md) |
| docs-external/integration/04 | 1.1.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-04.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-12.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S013](../../../reference/source-guides/implementation-01.md) | E5 — Provider abstraction, FakeProvider, idempotency & journal | section-level |
| [SRC139-S243](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31. API / Developer Portal | section-level |
| [SRC139-S245](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 31.2 Sandbox scenarios | section-level |
| [SRC139-S364](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 44. Definition of Done — Provider Adapter | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
