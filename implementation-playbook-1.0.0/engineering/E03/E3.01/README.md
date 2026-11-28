# E3.01 — Implement Money, Rate, Percent and wire exactness

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make currency-scale exact arithmetic the only representation accepted by financial modules, APIs and adapter contracts.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E2](../../E02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Immutable Money, Rate, Percent and currency-catalog interfaces.
- [ ] Exact-scale input/output validation and safe minor-unit conversion.
- [ ] HALF_UP and deterministic largest-remainder allocation implementation.
- [ ] Money lint and property-test corpus covering scale, precision and currency mismatch.

## Implementation procedure

1. Use decimal strings/integer minor units and bcmath or an approved exact library; isolate all bc operations in the Money implementation.
2. Normalize internal Money values but require the exact enabled currency scale on wire input.
3. Implement same-currency addition/subtraction/comparison and one final HALF_UP rounding after sufficient intermediate precision.
4. Implement Percent at four decimals and Rate at up to six decimals without storing them in money columns.
5. Enforce V1 ETB-only enablement and refuse a currency whose minor units exceed any financial column scale.
6. Publish typed serialization and forbid PHP/JavaScript floats in every financial arithmetic path.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.01-AC01 | Addition/subtraction remain exact and associative across randomized valid amounts. | NOT RUN |
| E3.01-AC02 | HALF_UP handles .005/.015 and negative-half boundaries once at final rounding. | NOT RUN |
| E3.01-AC03 | Largest-remainder allocation is deterministic and its parts sum exactly to the input. | NOT RUN |
| E3.01-AC04 | ETB '1500.00' is accepted while JSON number 1500 and wire '1500.0' are rejected. | NOT RUN |
| E3.01-AC05 | Cross-currency arithmetic fails as a programming error; a three-decimal currency cannot be enabled before schema widening. | NOT RUN |
| E3.01-AC06 | Unauthorized bc calls or float Money signatures fail static lint. | NOT RUN |

## UI and cross-team handoff

- Provide exact decimal-string/currency schemas and formatting-only helpers for UI briefs.
- Displayed localized money must never be parsed back or used to calculate spendable balances.

## Boundary and prohibited shortcuts

This is arithmetic infrastructure, not FX, automatic commission calculation or a settlement engine.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/01 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/01-API-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/api-01.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../../reference/source-guides/implementation-03.md) |
| qa/02 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/02-UNIT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-02.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
