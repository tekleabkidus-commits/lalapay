# E9.03 — Deposit checkout, immutable instructions and submission

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Connect secure sessions to the complete routed-deposit journey and truthful customized terminal receipt.

Parent stage: [E9](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E9.02](../E9.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Session bootstrap and within-policy deposit creation endpoints.
- [ ] Player-safe transaction polling and immutable payment-card projection.
- [ ] Submit-payment/reference/proof endpoints with feature gates.
- [ ] Requested-versus-credited terminal receipt and support context.

## Implementation procedure

1. Render allowed amount/method selection only from session bootstrap and enforce all choices again server-side.
2. Create and consume the session through E6 command, preserving player creation-cap semantics.
3. Render agent payment account only from assignment snapshot with authoritative expiry_at/server_time countdown.
4. Submit mandatory external reference and optional proof through E6 CAS/registry flow without replaying payment creation.
5. Return safe no-agent, expired, PNF, confirming, confirmed and definitive-failure mappings with support instructions.
6. Show requested R and credited C for customization; do not create player approval/dispute workflow.
7. Apply proof toggle OFF as hidden optional upload, keeping valid reference submission available.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E9.03-AC01 | Browser amount/method/player tampering is rejected even when hidden fields are altered. | NOT RUN |
| E9.03-AC02 | Live account edits after assignment never change displayed instructions. | NOT RUN |
| E9.03-AC03 | Expiry versus submitted request reconciles the winning server state. | NOT RUN |
| E9.03-AC04 | Duplicate reference remains inline-correctable while AWAITING_PAYMENT. | NOT RUN |
| E9.03-AC05 | Optional upload failure does not block valid declaration; unapproved private proof is never publicly served. | NOT RUN |
| E9.03-AC06 | Customized terminal receipt shows exact R/C without amount recomputation in JavaScript. | NOT RUN |

## UI and cross-team handoff

- Supply all deposit screens, copy/copy-feedback, countdown, loading/empty/error/retry and responsive proof states.
- Include support public reference on terminal and delayed confirmation screens.

## Boundary and prohibited shortcuts

NO_AGENT_AVAILABLE starts a new authorized business attempt; the old consumed session/request is never silently reused or rerouted.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-08.md) |
| frontend/05 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md) · [Section guide](../../../reference/source-guides/frontend-05.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S017](../../../reference/source-guides/implementation-01.md) | E9 — Iframe checkout | section-level |
| [SRC139-S090](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.1 Deposit initiation | section-level |
| [SRC139-S094](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.5 Deposit payment-account snapshot | section-level |
| [SRC139-S207](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28. Iframe Checkout Flow | section-level |
| [SRC139-S209](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28.2 Deposit iframe | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
