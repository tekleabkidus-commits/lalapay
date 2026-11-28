# E9.06 — Checkout browser, accessibility and security evidence

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Close checkout with contract and actual browser evidence across supported embedded/mobile environments.

Parent stage: [E9](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E9.05](../E9.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Executed browser/device/embedded-origin E2E matrix.
- [ ] Keyboard, screen-reader, focus, responsive and localization verification record.
- [ ] API/OpenAPI parity and player projection exposure audit.
- [ ] Integration handoff examples and unresolved-provider/configuration gate checklist.

## Implementation procedure

1. Exercise normal/custom deposit, expiry/submit, PNF, no-agent, withdrawal confirm/cancel and recovery-safe screens.
2. Test Safari/iOS, mobile bank-app switching, third-party-cookie blocking, reload and hostile parent messaging.
3. Verify focus flow, validation announcements, contrast, touch targets and content at narrow widths.
4. Check all iframe network calls against api/06 catalog and generated OpenAPI types.
5. Scan token/PII leakage in browser console, logs, postMessage and support payloads.
6. Verify feature ON/OFF/boundary/capability combinations and safe continuation of already accepted work.
7. Record screenshots, trace IDs, test environment and exact build; keep unrun browser combinations explicitly pending.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E9.06-AC01 | All catalog endpoints have positive, denied, malformed and stale-state integration cases. | NOT RUN |
| E9.06-AC02 | Keyboard-only user completes both payment journeys and encounters properly announced errors. | NOT RUN |
| E9.06-AC03 | Layout remains usable at source-defined mobile widths and text expansion. | NOT RUN |
| E9.06-AC04 | Hostile parent/tampered token matrix changes no financial context. | NOT RUN |
| E9.06-AC05 | Real browser reload/reconnect produces no duplicate requests/credits/releases. | NOT RUN |
| E9.06-AC06 | Accessibility and security findings have evidence-backed disposition before stage acceptance. | NOT RUN |

## UI and cross-team handoff

- Deliver source-based verified player screen inventory and test fixtures to its separate UI stages.
- Integration guide describes only supported parent events and safe token handling.

## Boundary and prohibited shortcuts

E9 proves checkout software against FakeProvider; it is not real provider certification or production go-live approval.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |
| qa/10 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) · [Section guide](../../../reference/source-guides/qa-10.md) |
| frontend/10 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) · [Section guide](../../../reference/source-guides/frontend-10.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../../reference/source-guides/frontend-07.md) |
| security/07 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md) · [Section guide](../../../reference/source-guides/security-07.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| docs-external/integration/01 | 2.1.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/integration/01-lalapay-openapi.yaml) · [Section guide](../../../reference/source-guides/docs-external-integration-01.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S017](../../../reference/source-guides/implementation-01.md) | E9 — Iframe checkout | section-level |
| [SRC139-S048](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 6. Protected Iframe Administration | section-level |
| [SRC139-S051](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 6.3 Iframe security design | section-level |
| [SRC139-S207](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28. Iframe Checkout Flow | section-level |
| [SRC139-S211](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 28.4 Iframe security | section-level |
| [SRC139-S267](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.8 Iframe/browser security | section-level |
| [SRC139-S355](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.15 Cross-origin iframe/browser restrictions | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
