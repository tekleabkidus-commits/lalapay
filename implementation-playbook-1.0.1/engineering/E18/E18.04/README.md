# E18.04 — Progressive opening and live verification

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Open authorized production traffic in documented increments while continuously checking money and operational evidence.

Parent stage: [E18](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E18.03](../E18.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Authorized cutover record and controlled opening sequence.
- [ ] First real transaction/reconciliation evidence under approved scope.
- [ ] Continuous stop/continue decision log.
- [ ] Per-tenant/per-capability activation history.

## Implementation procedure

1. At the approved window recheck release identity, gate status, staffing and emergency controls.
2. Apply the source progressive-opening sequence and conservative approved limits.
3. Observe each authorized first deposit/withdrawal through provider finality, ledger effect, audit and reconciliation.
4. Monitor ambiguity, frozen work, lock/capture wait, source freshness and queue health throughout the opening.
5. Compare closing/control evidence to observed activity; do not broaden traffic on an unexplained mismatch.
6. Pause or abort on the source thresholds and preserve operator/financial evidence for investigation.
7. Record every capability/tenant expansion and the qualifying evidence before proceeding.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E18.04-AC01 | Each observed first operation has one valid finality effect and no unaccounted balance movement. | NOT RUN |
| E18.04-AC02 | An integrity mismatch stops further expansion and invokes the proper containment path. | NOT RUN |
| E18.04-AC03 | Disabled capabilities remain disabled through tenant setup and credential issuance. | NOT RUN |
| E18.04-AC04 | Old FINAL revisions stay available during delayed correction/capture work. | NOT RUN |
| E18.04-AC05 | Cutover decisions are attributable to authorized roles with timestamps and evidence. | NOT RUN |

## UI and cross-team handoff

- U18/U15 provide real health/readiness status and clear affected-capability messages.
- Customer success is shown only after the authoritative backend outcome.

## Boundary and prohibited shortcuts

These are future execution instructions subject to the source launch gates, not actions performed by generating documentation.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| implementation/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md) · [Section guide](../../../reference/source-guides/implementation-07.md) |
| operations/01 | 1.1.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/01-OPERATIONS-GUIDE.md) · [Section guide](../../../reference/source-guides/operations-01.md) |
| operations/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) · [Section guide](../../../reference/source-guides/operations-02.md) |
| operations/03 | 1.6.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/03-RECONCILIATION.md) · [Section guide](../../../reference/source-guides/operations-03.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../../reference/source-guides/domains-23.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S026](../../../reference/source-guides/implementation-01.md) | E18 — Production readiness & go-live | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
