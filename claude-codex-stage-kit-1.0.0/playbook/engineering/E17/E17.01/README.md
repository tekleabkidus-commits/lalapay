# E17.01 — Provider questionnaire and written capability evidence

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Collect and map confirmed integration behavior without implementing unknown provider-specific flows.

Parent stage: [E17](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E5](../../E05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Provider evidence register with document version and confirmation date.
- [ ] Completed capability questionnaire with unknown values explicit.
- [ ] Contract gap list and implementation eligibility decision.
- [ ] Credential/callback/environment requirements and contact escalation draft.

## Implementation procedure

1. Read the full provider questionnaire and record exact answers with provider-origin evidence.
2. Map withdrawal mode, cancellation/refund safety, status lookup visibility and acknowledgement semantics.
3. Capture amount scale, currency, signature/raw-body format, timeout/retry, external-reference and rate-limit contracts.
4. Record webhook event ordering, replay, reversal/revocation and optional statement/list capability.
5. Separate confirmed answers from proposed defaults and unresolved commercial terms.
6. Stop provider-specific implementation where written semantics are missing; keep generic harness work progressing.
7. Prepare external questions for authorized human dispatch rather than assuming a letter has been sent.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E17.01-AC01 | Every enabled capability has an identifiable evidence source. | NOT RUN |
| E17.01-AC02 | Unknown cancellation/refund behavior keeps unsafe withdrawal modes disabled. | NOT RUN |
| E17.01-AC03 | RECEIVED_ONLY without usable status lookup cannot enable PSP deposits. | NOT RUN |
| E17.01-AC04 | Provider statement ingestion is absent unless capability is confirmed. | NOT RUN |
| E17.01-AC05 | No Paydrom-specific executable behavior is derived from assumptions. | NOT RUN |

## UI and cross-team handoff

- U17 shows evidence/unknown/certification states per capability and integration.
- U5 credential setup distinguishes sandbox and production availability.

## Boundary and prohibited shortcuts

Preparing an engagement document does not establish that a provider has agreed, replied or certified.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| docs-external/integration/04 | 1.1.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md) · [Section guide](../../../reference/source-guides/docs-external-integration-04.md) |
| docs-external/partners/05 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/partners/05-PAYDROM-PARTNER-BRIEF.md) · [Section guide](../../../reference/source-guides/docs-external-partners-05.md) |
| docs-external/partners/06 | 1.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/partners/06-PAYDROM-QUESTION-LETTER.md) · [Section guide](../../../reference/source-guides/docs-external-partners-06.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
