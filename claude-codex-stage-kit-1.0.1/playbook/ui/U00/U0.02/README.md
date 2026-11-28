# U0.02 — Design tokens and accessible primitives

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Define reusable visual rules before independently styled screens proliferate.

Parent stage: [U0](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E0](../../../engineering/E00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Design-system component library, Financial dialog gallery including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Design tokens and accessible primitives, traced to the cited domain owners.
- [ ] Contract fixture set for the listed design tokens and accessible primitives success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Design tokens and accessible primitives: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Design-system component library, Financial dialog gallery. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Design buttons, inputs, decimal-string amount fields, comboboxes, status badges, tables/cards, tabs, timelines, drawers and upload rows.
3. Specify dangerous-dialog tiers with consequence-first wording, amount/target restatement, audit notice and cancel-first focus; severe Enter submission is unavailable.
4. Define financial state labels from server constants; use text with colors and show OPEN/CLOSING/FINAL and written-off/recovered distinctly.
5. Build masking/reveal patterns, immutable revision notices, stale banners, skeletons and server-metric availability components.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Design-system component library

| Concern | Contract |
| --- | --- |
| Audience | Design and frontend engineers |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- color and contrast tokens
- typography and density
- spacing and 44×44 target tokens
- breakpoints
- status labels and icons
- focus and motion tokens
- form error text
- money and date render examples

**Actions and interactions**

- Inspect components
- Switch states and viewport
- Run keyboard walkthrough
- Review localization

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Contrast and focus tests pass across light/dark tokens where shipped.
- Dialog fixtures announce financial consequences and never focus severe confirm by default.
- 2× expansion and reduced motion preserve all actions without clipping.

### Financial dialog gallery

| Concern | Contract |
| --- | --- |
| Audience | Design and frontend engineers |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- color and contrast tokens
- typography and density
- spacing and 44×44 target tokens
- breakpoints
- status labels and icons
- focus and motion tokens
- form error text
- money and date render examples

**Actions and interactions**

- Inspect components
- Switch states and viewport
- Run keyboard walkthrough
- Review localization

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- Contrast and focus tests pass across light/dark tokens where shipped.
- Dialog fixtures announce financial consequences and never focus severe confirm by default.
- 2× expansion and reduced motion preserve all actions without clipping.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U0.02-AC01 | Contrast and focus tests pass across light/dark tokens where shipped. | NOT RUN |
| U0.02-AC02 | Dialog fixtures announce financial consequences and never focus severe confirm by default. | NOT RUN |
| U0.02-AC03 | 2× expansion and reduced motion preserve all actions without clipping. | NOT RUN |
| U0.02-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U0.02-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Design-system component library, Financial dialog gallery to Design and frontend engineers; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: color and contrast tokens|typography and density|spacing and 44×44 target tokens|breakpoints|status labels and icons|focus and motion tokens|form error text|money and date render examples. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

## Boundary and prohibited shortcuts

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action. U0 upload/asset components and authenticated action examples use labeled contract fixtures only. Live authenticated reads/mutations require E2 authority, and live uploads/previews/downloads require the E2 Files package; the early design/build scaffold does not authorize these integrations.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/01 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/frontend-01.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/frontend-08.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |
| frontend/10 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) · [Section guide](../../../reference/source-guides/frontend-10.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../../reference/source-guides/implementation-03.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC072-S009](../../../reference/source-guides/frontend-03.md) | 6. Cross-cutting staff UX rules | section-level |
| [SRC139-S276](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.6 XSS | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
