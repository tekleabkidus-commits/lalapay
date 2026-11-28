# U4.01 — Agent roster, creation and detail workspace

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Give staff a scoped operational record for each agent.

Parent stage: [U4](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E4](../../../engineering/E04/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Agents roster, Create agent, Agent detail tabs including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Agent roster, creation and detail workspace, traced to the cited domain owners.
- [ ] Contract fixture set for the listed agent roster, creation and detail workspace success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Agent roster, creation and detail workspace: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Agents roster, Create agent, Agent detail tabs. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Design roster filters and server sort/pagination with safe masked identity.
3. Create agent workflow captures owner-defined fields and verifies provisioning output rather than inventing active balances.
4. Populate profile, lifecycle, accounts, float, overrides, hierarchy, Telegram, sessions, performance and risk tabs under independent permissions.
5. Show child/parent relationship as organization context; no implied child ledger visibility or guarantee.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Agents roster

| Concern | Contract |
| --- | --- |
| Audience | Authorized tenant agent managers and staff |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent ref and safe profile
- lifecycle
- presence
- AVAILABLE
- open work
- rank
- account/limit/hierarchy/Telegram/session/risk tabs
- creation verification

**Actions and interactions**

- Create permitted agent
- Filter roster
- Open tabs
- Navigate permitted operations

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- A missing permission removes the matching tab data as well as action.
- New pending agent has no invented AVAILABLE balance or active assignment.
- Foreign agent ref yields uniform safe not-found without roster leakage.

### Create agent

| Concern | Contract |
| --- | --- |
| Audience | Authorized tenant agent managers and staff |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent ref and safe profile
- lifecycle
- presence
- AVAILABLE
- open work
- rank
- account/limit/hierarchy/Telegram/session/risk tabs
- creation verification

**Actions and interactions**

- Create permitted agent
- Filter roster
- Open tabs
- Navigate permitted operations

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- A missing permission removes the matching tab data as well as action.
- New pending agent has no invented AVAILABLE balance or active assignment.
- Foreign agent ref yields uniform safe not-found without roster leakage.

### Agent detail tabs

| Concern | Contract |
| --- | --- |
| Audience | Authorized tenant agent managers and staff |
| Permission rule | Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission. |
| API contract | Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- agent ref and safe profile
- lifecycle
- presence
- AVAILABLE
- open work
- rank
- account/limit/hierarchy/Telegram/session/risk tabs
- creation verification

**Actions and interactions**

- Create permitted agent
- Filter roster
- Open tabs
- Navigate permitted operations

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation and failure handling**

- A missing permission removes the matching tab data as well as action.
- New pending agent has no invented AVAILABLE balance or active assignment.
- Foreign agent ref yields uniform safe not-found without roster leakage.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U4.01-AC01 | A missing permission removes the matching tab data as well as action. | NOT RUN |
| U4.01-AC02 | New pending agent has no invented AVAILABLE balance or active assignment. | NOT RUN |
| U4.01-AC03 | Foreign agent ref yields uniform safe not-found without roster leakage. | NOT RUN |
| U4.01-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U4.01-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Agents roster, Create agent, Agent detail tabs to Authorized tenant agent managers and staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: agent ref and safe profile|lifecycle|presence|AVAILABLE|open work|rank|account/limit/hierarchy/Telegram/session/risk tabs|creation verification. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

## Boundary and prohibited shortcuts

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| domains/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/03-AGENT-HIERARCHY.md) · [Section guide](../../../reference/source-guides/domains-03.md) |
| domains/04 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) · [Section guide](../../../reference/source-guides/domains-04.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC139-S011](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3. Multi-Tenant Hierarchy | section-level |
| [SRC139-S015](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.4 Agent and sub-agent | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
