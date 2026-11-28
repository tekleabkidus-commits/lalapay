# UI implementation contract

## Source-derived product surfaces

Build four separate React/TypeScript applications and independently deployable bundles as specified in frontend/01: agent portal, tenant backoffice, SaaS admin and iframe checkout. Share design-system, typed API, realtime and formatting/i18n packages; preserve distinct auth and framing boundaries. Do not create a single shared runtime whose role switch substitutes for security separation.

The UI library is derived exclusively from frontend/01–10, owner domains, API/security contracts, external handbooks and amendments in the frozen 2.1.0 sources. The user rejected the prototype as an authority; no screen, field, workflow or gap is filled from it.

## Required screen contract

Each U-substage description contains screen contracts with audience, fields, actions, permissions, API owner, visible states, validation, responsive behavior and accessibility. The [screen inventory](../registers/SCREEN-INVENTORY.csv) makes them searchable. Screen contracts are work packages; repeated appearances of a screen describe different feature integration/qualification responsibilities and are not automatically distinct routes.

For each real route/component, finalize these details in the contract worksheet:

1. App/surface, actor, tenant context, navigation entry, route identity and deep-link authorization.
2. Source owner, read model/endpoint, schema version, field types, units/currency/basis, masking and source freshness.
3. Fields, defaults, required/optional values, allowed ranges/formats, disabled conditions, help text and source-backed validation.
4. Actions, exact permission and feature/policy capability, current MFA/approval requirements, payload/version tokens and intent idempotency.
5. Initial loading, refreshing, empty, no-result filter, partial source, error, stale, offline, reconnecting, forbidden, revoked session, unavailable and NOT_CONFIGURED states where meaningful.
6. Submitting, approval pending, executing, ambiguous/recovery pending, conflict/refetch, authoritative success and failure behavior as the owning domain permits.
7. Row/detail/timeline/modal/drawer interactions, navigation/focus restoration, pagination/filter/sort and export lifecycle.
8. Mobile/narrow/desktop arrangements, touch targets, long references/amounts, zoom, keyboard order, screen-reader labels/status announcements and reduced-motion behavior.
9. Evidence upload completion, scan/review gates, previews, retries, permissioned download/reveal and failure handling according to the specific workflow.
10. Browser/E2E and accessibility scenarios with accepted backend fixtures plus actual integrated evidence.

An internal endpoint group listed in a source is not a complete DTO. Where exact schema/route is absent, mark CONTRACT_REQUIRED, write and ratify it with its owner, generate types, then integrate. Do not invent endpoint spelling, state labels or permission strings in a UI implementation.

## Shared interaction rules

Backend responses own balances, eligibility, allowed actions, financial states and confirmed amounts. Client arithmetic is display formatting only through shared exact decimal utilities. Do not optimistically show a money movement, receipt, approval execution or payment completion. A tap acknowledgement and transport HTTP success are not provider financial finality.

Carry current resource_version, assignment_version and reason_version where required. On conflict, preserve safe user context, refetch authoritative state and require a fresh action against the resulting contract; do not silently resend a dangerous mutation with a changed payload. Keep one idempotency identity per user intent and use the owner replay contract.

Realtime messages invalidate/refetch; they are not financial truth. Reconnect and Manual Refresh reconcile versions/authoritative state with bounded polling and multi-tab/device convergence. Manual Refresh never reissues financial commands. Offline/PWA behavior never queues financial mutations for later automatic replay. Cached screens show stale/offline status and respect sensitive-data retention rules.

Permission-gated controls improve usability, but the server enforces every action and sensitive read. Render forbidden and revoked-authority outcomes safely. MFA and dual approval require server-confirmed actors and evidence; a client role selector or success animation never supplies authority. Approval/case/payment/publication states are distinct domains and must not share invented generic labels.

## Financial and operational displays

Keep requested versus confirmed amounts, creation/finality/posting day, currencies, gross transfers, funding, debt obligations, write-off, verified later recovery and spendable float distinct. Mask evidence/identifiers by default and authorize reveal/download/export separately. Historical tables read immutable snapshots and state history; current configuration does not relabel old evidence.

Statements expose OPEN/CLOSING/FINAL, unavailable preview versus proven zero, revision and supersedes history, pending correction, notice discovery and exact artifact identity. Old FINAL stays downloadable while replacement is pending. Large feed guidance narrows ranges; an indivisible oversized day cannot be cosmetically truncated into a successful close.

SaaS operational/commercial metrics display source, basis, as-of and AVAILABLE/STALE/NOT_CONFIGURED/UNAVAILABLE. Unknown commercial source produces null and Not configured, not zero revenue. No cross-currency total or invented numeric health score.

## Checkout and browser boundaries

The server-issued checkout session is sole authority for tenant/player/amount/context. Enforce origin, message-source, event allowlist, token and CSP framing rules. Staff apps deny framing; checkout follows tenant-authorized embedding. Do not place secrets in URLs, rely on unrestricted third-party cookies, or treat parent-page messages as a financial instruction.

After session end, follow domains/18: a public reference alone is not authorization for status polling. Use a fresh authorized session or tenant UI according to the source owner. No-agent retry requires the source-defined fresh session/request rather than reusing a consumed session. Session creation/reload/resume, expiry, live in-flight transaction, return-to-site and support lookup are separate cases and need separate browser evidence.

## Accessibility and responsive acceptance

Follow the precise supported browser/PWA/accessibility matrix and budgets in frontend/07/10. Test semantic labels, table relationships, keyboard order, dialogs/focus return, safe error summaries, live announcements, contrast/non-color cues, text zoom, reduced motion, long translations, narrow screens and touch behavior. Money and status must remain legible without horizontal-control traps. A visual screenshot is useful evidence but does not prove keyboard or screen-reader operation.

## UI completion

Each source screen/section is reviewed against the inventory, each exact contract is ratified, every meaningful action state is implemented, all required roles and browsers are exercised, and matching backend behavior is verified. Design/mock-contract completion and integrated completion are recorded separately. Apply the [source frontend DoD](../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) and [UI source gap register](SOURCE-GAPS-AND-DECISIONS.md).
