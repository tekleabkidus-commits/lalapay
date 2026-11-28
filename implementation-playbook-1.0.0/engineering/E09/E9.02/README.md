# E9.02 — Iframe authentication, origin policy and parent protocol

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Secure the browser frame and session API independently of the untrusted embedding page.

Parent stage: [E9](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E9.01](../E9.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] CheckoutSessionGuard bearer authentication and tenant binding.
- [ ] Per-tenant exact-origin validation and CSP frame-ancestors builder.
- [ ] Minimal versioned ready/resize/state/close postMessage contract.
- [ ] Token log/referrer/browser-storage hygiene controls.

## Implementation procedure

1. Authenticate every iframe call with bearer token and resolve allowed context from its row.
2. Enforce tenant allowed embedding origins and direct-open default-deny policy without treating origin as identity.
3. Apply per-session/IP throttles, security headers and iframe-only CSP exception; staff surfaces remain deny-framed.
4. Restrict outbound parent events to matched exact targetOrigin, version and coarse status/height/reason fields.
5. Treat inbound focus as an optional hint only; reject/ignore all financial action/context messages.
6. Ensure tokens are redacted from URLs/referrers/analytics/error tracking and never written to localStorage.
7. Keep third-party-cookie-free header authentication compatible with documented browser behavior.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E9.02-AC01 | Allowed versus disallowed origin matrix matches both iframe response CSP and session API guard. | NOT RUN |
| E9.02-AC02 | Forged parent messages cannot change amount/player/method/state or execute commands. | NOT RUN |
| E9.02-AC03 | No outbound targetOrigin wildcard or sensitive payload exists. | NOT RUN |
| E9.02-AC04 | Third-party cookies blocked still allow valid bearer flow. | NOT RUN |
| E9.02-AC05 | Direct navigation is denied unless tenant policy explicitly permits it. | NOT RUN |
| E9.02-AC06 | Token guesses and foreign transaction refs yield uniform safe errors with rate limits. | NOT RUN |

## UI and cross-team handoff

- Provide parent integration example with exact event schema, responsive height and accessible return/close behavior.
- Browser errors state actionable embed/session failure without exposing security internals.

## Boundary and prohibited shortcuts

Do not infer security from a trusted-looking parent domain; the stored session remains sole financial context authority.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/18 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/18-IFRAME.md) · [Section guide](../../../reference/source-guides/domains-18.md) |
| security/07 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md) · [Section guide](../../../reference/source-guides/security-07.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
