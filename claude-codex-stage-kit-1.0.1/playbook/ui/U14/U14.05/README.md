# U14.05 — Daily statements, availability and pinned final revisions

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Treat one published revision as a complete immutable artifact.

Parent stage: [U14](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E14](../../../engineering/E14/README.md), [U0](../../U00/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Annotated field-level screen specifications for Own-agent daily statements, Tenant daily statement publication, Statement revision detail including copy, navigation and role visibility.
- [ ] Complete state/action/error matrix for Daily statements, availability and pinned final revisions, traced to the cited domain owners.
- [ ] Contract fixture set for the listed daily statements, availability and pinned final revisions success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- [ ] Reviewable implementation handoff for Daily statements, availability and pinned final revisions: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Implementation procedure

1. Create an explicit field-to-projection, action-to-command and permission mapping for Own-agent daily statements, Tenant daily statement publication, Statement revision detail. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Render OPEN as provisional and CLOSING as checking completeness with no guaranteed completion countdown or force-final.
3. A complete FINAL no-activity day has zero counts/amounts; unavailable preview has no fabricated zero totals.
4. Pin every page/download to one revision/snapshot and preserve cached full contents against live resource updates.
5. Agent own-statement DTO/entitlement must be confirmed in api/04; public provider-lineage statement is not an all-agent or arbitrary own-ledger entitlement.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Screen and interaction specifications

### Own-agent daily statements

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: own agent |
| Permission rule | api/04 own-account statement entitlement; never provider lineage/all-agent control access. |
| API contract | api/02 §8 owns provider-lineage publication semantics; api/04 own-agent and api/05 staff projection/entitlement mapping must be explicit before live integration. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- own account period
- historical timezone/window
- OPEN/CLOSING/FINAL
- preview availability
- revision/publication
- own canonical rows/totals
- correction notice

**Actions and interactions**

- Select own day
- Page pinned own revision
- Download permitted own revision
- Open notice

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- True zero FINAL renders No activity and a valid empty artifact.
- Incomplete historical day remains CLOSING even after elapsed grace.
- Concurrent source change cannot mix revisions across pages or mutate old displayed rows.

### Tenant daily statement publication

| Concern | Contract |
| --- | --- |
| Audience | backoffice: tenant staff with specific statement report view |
| Permission rule | Exact report catalog view permission; export/correction independently granted. |
| API contract | api/02 §8 owns provider-lineage publication semantics; api/04 own-agent and api/05 staff projection/entitlement mapping must be explicit before live integration. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- declared statement scope
- historical window
- OPEN/CLOSING/FINAL
- preview availability
- revision/publication
- canonical rows/totals
- notice

**Actions and interactions**

- Inspect permitted scoped publication
- Page pinned revision
- Download if authorized
- Open revision notice

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- True zero FINAL renders No activity and a valid empty artifact.
- Incomplete historical day remains CLOSING even after elapsed grace.
- Concurrent source change cannot mix revisions across pages or mutate old displayed rows.

### Own-agent statement revision detail

| Concern | Contract |
| --- | --- |
| Audience | agent-portal: own agent |
| Permission rule | Own-account revision only; no manual replacement permission. |
| API contract | api/02 §8 owns provider-lineage publication semantics; api/04 own-agent and api/05 staff projection/entitlement mapping must be explicit before live integration. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- own period/scope
- revision
- publication time
- own canonical rows/totals
- durable correction notice

**Actions and interactions**

- Inspect pinned own rows
- Open superseded/new own revision
- Download permitted own revision

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- True zero FINAL renders No activity and a valid empty artifact.
- Incomplete historical day remains CLOSING even after elapsed grace.
- Concurrent source change cannot mix revisions across pages or mutate old displayed rows.

### Staff statement revision detail

| Concern | Contract |
| --- | --- |
| Audience | backoffice: authorized scoped statement viewer |
| Permission rule | Catalog view; report export and reports.statements.correct independently required. |
| API contract | api/02 §8 owns provider-lineage publication semantics; api/04 own-agent and api/05 staff projection/entitlement mapping must be explicit before live integration. |
| Responsive behavior | Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible. |
| Accessibility | Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion. |

**Data and fields**

- permitted scope/window
- revision
- publication time
- canonical rows/totals
- durable supersedes notice

**Actions and interactions**

- Inspect pinned permitted rows
- Open both revisions
- Open correction proposal only if separately authorized

**Visible states**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation and failure handling**

- True zero FINAL renders No activity and a valid empty artifact.
- Incomplete historical day remains CLOSING even after elapsed grace.
- Concurrent source change cannot mix revisions across pages or mutate old displayed rows.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| U14.05-AC01 | True zero FINAL renders No activity and a valid empty artifact. | NOT RUN |
| U14.05-AC02 | Incomplete historical day remains CLOSING even after elapsed grace. | NOT RUN |
| U14.05-AC03 | Concurrent source change cannot mix revisions across pages or mutate old displayed rows. | NOT RUN |
| U14.05-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. | NOT RUN |
| U14.05-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. | NOT RUN |

## UI and cross-team handoff

- Assign Own-agent daily statements, Tenant daily statement publication, Statement revision detail to Own agent or independently authorized tenant staff; scope-specific backend projections; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: stored historical timezone/UTC window|OPEN/CLOSING/FINAL|preview_available|snapshot/capture revision|publication time|canonical rows/totals|supersedes/correction notice|download state. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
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
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../../reference/source-guides/frontend-04.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../../reference/source-guides/domains-26.md) |
| domains/22 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/22-SUPPORT-LOOKUP.md) · [Section guide](../../../reference/source-guides/domains-22.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../../reference/source-guides/api-02.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../../reference/source-guides/api-03.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/frontend-08.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC071-S017](../../../reference/source-guides/frontend-02.md) | 6C. Day limits and statements (CHG-0007) | section-level |
| [SRC072-S012](../../../reference/source-guides/frontend-03.md) | 6A. Final statements, corrections and limits (CHG-0007) | section-level |
| [SRC139-S180](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 23. Reports | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
