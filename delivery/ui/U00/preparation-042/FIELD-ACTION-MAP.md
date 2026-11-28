# Checkout session, support, resume and embedding overlay

All 18 existing fields and 7 actions in CO001/002/027–030 have source annotations. Original objects, routes and permissions remain unchanged; CO029 retains zero actions and three LOCAL actions retain null permission. These annotations do not implement a session, communication channel or financial command.

## Authority qualifications

- SESSION_EOL_CONTROLLING_OWNER: Raw frontend05U33 says expired session with live transaction can use status-view/public-ref lookup within origin rules. Controlling trust owner domains18U9 explicitly limits post-consumption status-view to session end-of-life and thereafter requires fresh session or tenant UI. No ref-only publicly pollable transaction or origin-as-auth inference. Source: SRC074-U0033, SRC056-U0009, SRC056-U0018.
- PAYMENT_WINDOW_IS_NOT_SESSION_EOL: Accepted submission stops payment-window expiry/countdown. Preacceptance/lost-race expiry/late-paid support and session end-of-life are separate. Current corrected034 PLAYER sequence remains unchanged. Source: SRC074-U0018, SRC074-U0021, SRC056-U0009.
- SUPPORT_REACHABILITY_IS_NOT_NEW_AUTHORITY: Support should be reachable from each source-defined state, but its API is still session authenticated. Safe help/return context does not authorize new status/support/evidence reads after end-of-life; exact permitted fallback targets remain owner contracts. Source: SRC074-U0009, SRC012-U0007, SRC012-U0019, SRC056-U0009.

## UIINV-CO-001 — Session loading

| Field | Presentation | Source constraint |
| --- | --- | --- |
| direction | SESSION_BOUND_PROJECTION | Render direction from the authenticated server-created session. Browser URL/query/parent/hidden fields cannot change direction, tenant or player. Credential-authenticated tenant/provider backend creates the session; the browser supplies no tenant authority. Exact direction DTO remains unratified. |
| amount policy | SESSION_BOUND_POLICY | Render the session amount policy and allowed bounds; later values must remain within that server policy. No client-computed financial truth or URL/parent override. This bootstrap concept supplies no deposit/withdrawal creation command or local arithmetic. |
| methods/maintenance flags | CURRENT_SESSION_ALLOWLIST | Render methods and maintenance flags supplied by current authorized bootstrap. Session allowlist and live legality remain server-owned; local method visibility is not a permission/feature grant and parent hints cannot enable an excluded method. Exact method/flag schema stays open. |
| branding/theme references | SESSION_DERIVED_THEME_CONTEXT | Use session-derived tenant branding/theme references under current permitted asset contracts. Untrusted URL/parent values cannot choose another tenant or load arbitrary assets; bootstrap references do not grant unrestricted Files read. Exact asset routes/safety/theme schema remain owner gates. |
| locale | SESSION_TENANT_LOCALE | Render language from session/tenant context with reviewed copy. This is a supplied locale projection, not proof of complete translation or permission to persist sensitive session context. Parent data does not override session authority. |
| expiry | SESSION_EXPIRY_CONTEXT | Preserve source session expiry/end-of-life separately from transaction payment-window timestamps. CONSUMED session permits bound status view only until session end-of-life; afterward fresh session or tenant UI is required. Accepted payment submission stops its payment-window expiry/countdown; never resurrect that countdown or infer session authority from a live transaction. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Bootstrap session | Current creating-session bearer via Authorization header, not staff permission, cookie or tenant supplied by browser. | Server-created session lookup/current token validity, separately enforced Origin hardening and tenant embedding policy; current session row derives TenantContext. Expired/revoked/invalid yields SESSION_INVALID. Exact DTO/auth/header/bootstrap handling remains E2 contract. | Return permitted direction/policy/method flags/theme/locale/expiry from session. No new transaction, extra history/list or financial command. Current scene is rendered only from session plus player-safe transaction APIs. | Session store latency fails closed loading→error, never cached trust. No token-refresh loop masking revocation, public-reference poll or automatic second create. Safe return/help requires permitted target context. |

## UIINV-CO-002 — Invalid/expired/revoked session terminal error

| Field | Presentation | Source constraint |
| --- | --- | --- |
| return to site | SAFE_LOCAL_RETURN_CONTEXT | Invalid/expired/revoked session uses terminal safe error and source close reason error. Only an established matched embedding origin may receive close; no wildcard, guessed Referrer/query return target or arbitrary redirect. If safe target context is unavailable, remain fail-closed under the owner contract; no new session/read authority is inferred. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Return to site | Local source close event; original permission remains null and grants no session read or financial cancellation. | A source-safe terminal error and an already established matched embedding origin; exact permitted parent protocol. Do not infer target from untrusted query/Referrer or use wildcard when session validation failed. | checkout.close with reason error to the matched origin, when available under owner contract. Closing UI does not cancel/reverse transaction or create a fresh session. No redirect or target API is invented. | If origin/context is unavailable keep safe fail-closed presentation under owner contract; never broadcast token/PII or claim transaction cancellation merely because the frame closed. |

## UIINV-CO-027 — Checkout support from every state

| Field | Presentation | Source constraint |
| --- | --- | --- |
| tenant support links | PERMITTED_SUPPORT_CONTEXT | Support is reachable from every owner-defined state through permitted tenant links. The support-context API still requires current session bearer; session end-of-life does not authorize a new read by public reference. Safe help/return context and actual approved external targets must be ratified; do not restore old privileged data or invent a support channel. |
| transaction public reference for quoting | PUBLIC_QUOTATION_IDENTIFIER | Display the current authorized transaction public reference for quoting to tenant support. It is not a session token, credential, general history lookup or authorization to poll after end-of-life. Parent message payloads do not receive it or other PII/amounts under the coarse protocol. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Read support context | Current session bearer with bound tenant/player/transaction, no staff permission or public-ref-only authority. | Authenticate every request through current session row; consumed status-view limited to session lifetime, current player-safe projection and exact owner scope. | Return permitted tenant support links and transaction public reference for quoting. No player identity/history/list API, unrestricted evidence or implicit support message is supplied. | Expired/revoked/end-of-life session cannot be revived by quoting reference or Origin. Fresh session/tenant UI governs further status reads; safe support reachability must not restore old privileged state or invent an endpoint. |
| Open tenant support link | Local approved tenant link; original permission remains null, not a new read/communication grant. | Current permitted support context and actual approved safe external target; do not accept arbitrary parent/query or source text as executable navigation. No automatic tenant/support message or data transmission is implemented. | Open the permitted tenant help target only under its ratified link contract; reference is quoted as navigation/support context, not authorization. This overlay sends no message and creates no dispute/billing workflow. | Missing/unsafe target remains unbound with safe guidance. Session loss does not justify retrieving private support data by reference or leaking a bearer token in URL/title/log/parent payload. |

## UIINV-CO-028 — Resume/current-state status-view interstitial

| Field | Presentation | Source constraint |
| --- | --- | --- |
| current player-safe state | CURRENT_BOUND_STATUS_PROJECTION | After reload/app switch/navigation return, resolve the session and current bound transaction then directly render its player-safe state, without replaying steps/commands. FROZEN_FOR_REVIEW and RECOVERY_PENDING appear as PROCESSING, not internal risk/recovery details. Session end-of-life needs a fresh session or tenant UI despite broad frontend05 expired-session prose. |
| server-held draft where persisted | AUTHORIZED_SERVER_DRAFT | Restore amount/destination inputs only from an authorized server-held draft where the API actually persists them. No local/session storage, parent message, query or previously cached trust supplies a missing draft. Persisted draft shape and scope remain unratified; restoring a draft does not submit it. |
| clean step restart if no draft | STATE_SAFE_LOCAL_RESTART | When no server draft exists, restart the permitted current step cleanly after authoritative lookup. Never replay a financial command, reconstruct sensitive inputs from client storage or treat CONSUMED as authority for a second create. New business attempt requires a newly server-created session; terminal back-navigation is one-way. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Bootstrap session | Current authenticated session bearer; no browser-supplied tenant or origin-based trust. | Reload/app switch/parent navigation return resolves current session. CONSUMED may retain bound status-view until end-of-life; a new business attempt requires a fresh backend-created session. | Render current scene directly; restore only persisted authorized server draft or restart permitted step cleanly. No step replay, offline queue or duplicate create. Terminal screens remain one-way. | Controlling domains18U9 qualifies frontend05U33 broad expired-session/ref wording: after end-of-life fresh session or tenant UI required. No cached trust/public-ref polling or secret client-storage restoration. |
| Read player-safe transaction | Current session bearer bound to its single transaction and permitted status-view lifetime. | Current session/transaction relation and player-visible allowlist; poll hints from server, not parent commands. No transaction ref-only endpoint, arbitrary assignment or tenant selection. | Return player-safe state/payment snapshot/owner timestamps/outcomes; frozen/recovery project PROCESSING. Accepted payment submission has no payment-window countdown; session expiry is separate. Explicit cancellable projection, if supplied, is not inferred from status and no cancel action is added here. | On resume desync refresh/poll current authorized state; on session end-of-life use fresh session/tenant UI. Never replay command, expose internal states/evidence or turn stale parent status into financial truth. |

## UIINV-CO-029 — Allowed-origin failure / direct-open interstitial

| Field | Presentation | Source constraint |
| --- | --- | --- |
| blank interstitial if direct-open forbidden | POLICY_GATED_DIRECT_OPEN | Non-embedded direct opening is allowed only by actual tenant policy; default deny renders a blank interstitial. No query/origin/parent parameter supplies that policy. This annotation changes no current scaffold CSP or tenant allowlist. |
| operator-visible origin misconfiguration error | SAFE_OPERATOR_CONFIGURATION_FAILURE | Allowed-origin misconfiguration blocks embedding with operator-visible error/tenant health context. Keep this distinct from default-deny direct-open blank interstitial. Actual operator visibility/diagnostic target remains permission-bound; player output must not expose allowlists, tokens or private configuration. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |

No original action; none added.

## UIINV-CO-030 — Narrow embed resize/focus interaction

| Field | Presentation | Source constraint |
| --- | --- | --- |
| fluid narrow layout | RESPONSIVE_PRESENTATION_REQUIREMENT | Preserve player content/action parity in narrow embeds, touch-first fields and source-safe state rendering. This is a layout requirement for later keyboard/WebView/device evidence, not an executed responsive qualification or permission to expose extra fields. |
| touch-first inputs | ACCESSIBLE_LOCAL_INPUT_PRESENTATION | Provide touch-first inputs and state-safe keyboard/focus interaction under existing accessibility owners. Input text remains untrusted, session-bound and not financial authority; no event from parent submits or changes money. Actual device/AT/locale qualification remains open. |
| height-only ready/resize | BOUNDED_PARENT_LAYOUT_PROTOCOL | Source ready/resize events negotiate height only; ready also carries protocol version as required by the owner, with exact version member/type still unratified. Use the session matched exact targetOrigin, never wildcard. No amount, token, PII, detailed reference or internal state is added to layout messages. |
| coarse player-visible status | BOUNDED_PARENT_STATUS_PROTOCOL | checkout.state carries only the player-visible status enum; internal frozen/recovery states remain PROCESSING under the projection owner. Close reasons are bounded completed/cancelled/error; receipt of a message never proves ledger/provider finality. Exact allowed enum/schema and current session-origin mapping require ratified contracts. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Post ready/resize/state/close | Local exact matched targetOrigin protocol; original permission null does not grant tenant, financial or session authority. | Use source allowed event kinds/payloads and current matched session embedding origin, never wildcard. Ready protocol version and exact schema remain unratified. Parent optional focus hint is a hint only; no inbound state/data/financial command is accepted. | Send only permitted height/coarse player enum/bounded close reason; no PII/amount/token/public reference/internal outcome. This is a source contract, not an implemented postMessage channel, transaction cancellation or confirmed settlement. | Missing/mismatched origin/context blocks unsafe sending; unexpected inbound messages do not change state or trigger API work. Resize/focus/close never bypasses session end-of-life or current server legality. |

## Validation and remaining contracts

51 captured contexts plus 468 inherited contexts give 519 unique exact file/text/register identities. All 25 literal field/action calls, four catalog guidance records and three authority qualifications were reconstructed. This establishes source identity and structure, not owner agreement or runtime acceptance.

Session row and current transaction supply authority. A consumed session supports its bound status view only until session end-of-life; later reads require a fresh session or tenant UI. Payment-window expiry and session end-of-life differ. Safe support reachability grants no new API authorization. Parent messaging is limited to the reviewed height/coarse-state/close protocol with exact matched origin; version wire member, safe failed-bootstrap return context and real CSP/tenant policy remain open.

Current 041 software and 037–040 source overlays remain unchanged. No software tests, runtime, browser or ports; stable 4870 untouched. Original inventory and all Auth/DTO/source/Files/policy/financial/provider/audit/AT/device/locale/runtime/U0 gates remain OPEN. No new semantic facts or whole units accepted.
