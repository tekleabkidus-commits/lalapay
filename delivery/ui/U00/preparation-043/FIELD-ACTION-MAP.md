# Withdrawal destination, hold and player cancellation overlay

All 29 existing fields and 12 actions in CO017–026 have source annotations. Original objects/routes/permissions remain unchanged; two LOCAL actions retain null permission and two new-request actions retain null routes. No financial command is implemented.

## Authority qualifications

- DRAFT_REVIEW_VERSUS_STORED_DESTINATION: Frontend full pre-create review is not a full stored snapshot read entitlement. Review permitted draft/prefill only; persisted snapshot unmask rules and confirmed masked echo remain binding. Exact provider-prefill/draft projection remains open. Source: SRC074-U0026, SRC139-U0945, SRC048-U0109, SRC074-U0033.
- PLAYER_WINDOW_VERSUS_PROJECTED_PROCESSING: The player-safe Processing display may cover legal pre-processing substates and forbidden internal processing/frozen/recovery states. Never derive legality from that display; use explicit current cancellable:true plus server guards. resource_version is required where listed; player assignment_version is not. Source: SRC065-U0011, SRC065-U0012, SRC065-U0030, SRC074-U0030, SRC012-U0023.
- IMMUTABILITY_COPY_IS_NOT_UNCONDITIONAL_CANCELLATION: Wrong-details cancellation/new-request copy is prospective and subject to the legal guarded cancellation path. It does not authorize editing/redirect of unsafe destination, cancellation from protected states or a replacement request before original uncertainty is resolved. Source: SRC074-U0026, SRC048-U0109, SRC065-U0011, SRC065-U0014.
- PENDING_IS_NOT_RETURNED_FUNDS: Accepted cancel is pending until proven release/refund; prospective confirmation copy is not terminal returned-funds assurance. Entry feature OFF leaves pending cancellation completion intact. Source: SRC065-U0014, SRC065-U0034, SRC074-U0030, SRC074-U0031.
- CAPS_THROTTLES_AND_DEFAULTS: Tenant-local daily cancel cap (interim default 3, DEC-019 open) and iframe per-session 5/hour ceiling are separate. Use server window_ends_at for applicable limit guidance; elapsed time or default configuration grants no retry authority. Source: SRC065-U0025, SRC065-U0047, SRC012-U0020, SRC015-U0029.

## UIINV-CO-017 — Withdrawal destination entry

| Field | Presentation | Source constraint |
| --- | --- | --- |
| per-method destination | AUTHORIZED_DRAFT_INPUT | Collect destination for the current session-permitted method. Server validates per method and snapshots before routing; a draft input is untrusted and not proof of destination ownership. No URL/parent/client-storage authority or invented account lookup. Exact input formats and DTO remain owner contracts. |
| format validation | SERVER_OWNED_FORMAT_GUIDANCE | Use actual method validation guidance and safe fields errors. Local format checks are convenience, not automated holder verification or server acceptance. Do not invent a regex, rail lookup or known-account signal. |
| provider source prefill if supplied | PERMITTED_PREFILL_NOT_DEFAULT_POLICY | Provider-supplied or player-entered destination are supported; default source remains open. Use only the current authorized prefill contract where actually supplied, never arbitrary query/parent data. No stored full-destination read entitlement is created. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Continue | Local draft step; original LOCAL route and null permission remain. | Current authorized session and permitted input context; format guidance is not server validation or a financial grant. | Advance to the holder step with safe draft memory; no create, snapshot update or provider hold. | Missing method/prefill/schema remains owner-bound; on session loss clear unauthorized detail rather than restoring client-stored secrets. |

## UIINV-CO-018 — Withdrawal holder name entry

| Field | Presentation | Source constraint |
| --- | --- | --- |
| holder name | AUTHORIZED_DRAFT_INPUT | Collect holder name for the selected method under the current session. Required schema and source prefill are owner-defined; no player-identity endpoint or proof of account ownership is implied. Keep sensitive draft in permitted memory only. |
| tenant-enforced matching guidance | CONDITIONAL_MATCHING_GUIDANCE | Show matching guidance only where tenant enforcement and supporting data exist. The agent identifies the protected CANCEL-locked mismatch reason; no automated name verification is claimed where the rail exposes no name data. Evidence policy for such rails remains an open business decision. |
| provider prefill if supplied | PERMITTED_PREFILL_NOT_DEFAULT_POLICY | Use an actually supplied and authorized provider prefill under the current session. Both provider and player source paths are supported; the default-source decision is unresolved. Do not retrieve arbitrary player history or restore secrets from storage. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Review destination | Local review step; original LOCAL route and null permission remain. | Review actual current destination/holder/method/amount context, with permitted prefill and conditional matching guidance. | Present explicit pre-create immutability review; no command or stored destination read. | Local navigation is not accepted destination_confirmed or server ownership/name verification. Material edits require renewed review under the future contract. |

## UIINV-CO-019 — Immutable withdrawal destination confirmation

| Field | Presentation | Source constraint |
| --- | --- | --- |
| full destination review | PRECREATE_REVIEW_NOT_STORED_UNMASK_GRANT | Review the permitted pre-create draft in full as the checkout copy owner requires. This does not grant a full stored destination API: immutable stored snapshots follow the assigned-agent/permissioned support-risk unmask rule. Reload may restore only an actually persisted authorized draft; never bypass that rule for a consumed session. Exact prefill/draft projection is still open. |
| method | SESSION_BOUND_REVIEW_VALUE | Show the selected permitted withdrawal method from the current session/draft. Create revalidates withdrawal enablement and policy. A reviewed method or parent hint is not a feature/capability grant. |
| holder name | PRECREATE_REVIEW_VALUE | Review the actual current holder input or authorized prefill. Confirmation does not certify automated name/account matching. Material draft changes require renewed review under the eventual command contract. |
| amount/currency | SESSION_BOUND_MONEY_REVIEW | Review the exact amount/currency under session policy, tenant currency and player/method limits; no client financial arithmetic, FX or invented provider balance. Actual serialization/bounds/current authority remain owner contracts. |
| details cannot be changed after this step — wrong details will cancel the withdrawal | EXPLICIT_IMMUTABILITY_CONFIRMATION_COPY | Preserve this contract copy and require explicit destination_confirmed:true for create. It warns that wrong destination requires guarded cancellation and a new request; it is not a promise of immediate cancellation from any later state. Snapshot is never edited/reused; player cancellation is forbidden from PROCESSING and protected states. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Confirm/create withdrawal | Current valid unexpired creating session bearer, tenant/method/amount policy and explicit destination_confirmed:true; no staff permission. | Server validates active tenant, operational provider path, currency/method/player limits and destination. Mandatory key scoped to session/operation/intent; authoritative snapshot before routing. Exact DTO/headers and eventual error envelope remain unratified. | Create consumes session and begins hold. Poll current bound transaction; route only after proven hold. Destination snapshot is immutable. No client financial finality or agent float reserve. | Same unchanged uncertain intent keeps key while resolving status; in-flight conflict follows Retry-After, mismatch never retries automatically. HOLD_PENDING ambiguity is not HOLD_FAILED or a reason for a new create; a new business attempt requires new session. |

## UIINV-CO-020 — Provider hold wait

| Field | Presentation | Source constraint |
| --- | --- | --- |
| hold spinner | PROVIDER_HOLD_PENDING_PROJECTION | Show permitted pending status until server proves hold/debit finality. Ambiguous provider outcome remains HOLD_PENDING recovery; no routing or success is inferred from spinner duration, timeout, local request acceptance or parent message. No provider balance is invented. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Read player-safe transaction | Current bearer bound to the one session-created withdrawal within permitted status-view lifetime. | Authenticate each read, current transaction relation/player-safe projection; use server poll hints. | Render proven hold state or safe pending/terminal outcome; no routing before hold proof. | Timeout or ambiguous provider result remains unknown/pending, not failure/refund. Session end-of-life requires fresh session or tenant UI; no public-reference poll. |

## UIINV-CO-021 — Withdrawal hold failed

| Field | Presentation | Source constraint |
| --- | --- | --- |
| balance/provider message class | PLAYER_SAFE_HOLD_FAILED_CLASS | Show the current owner-projected terminal HOLD_FAILED balance/provider message class. Internal PROVIDER_AMBIGUOUS instead remains pending; do not expose provider debug text or infer failure from transport timeout. HOLD_FAILED is not agent-attributed. |
| retry-new-request guidance | NEW_AUTHORIZED_INTENT_GUIDANCE | After proven terminal hold failure, guide a separately authorized new request/session. Preserve the original null route until a real target is ratified. Unknown hold outcome must first resolve through authorized status; do not create a replacement merely to escape uncertainty. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Read support context | Current session bearer and permitted tenant/player/transaction support context. | Authenticate read and session lifetime; support from every state is not new API authorization after EOL. | Return permitted tenant links and public reference for quotation; no support message or player history. | Missing/expired safe help context requires owner fallback; do not derive authority from public reference or arbitrary return link. |
| Retry new request | Original null route remains unbound; a new backend-created session and new business intent need actual owner contracts. | Only after authoritative terminal HOLD_FAILED and separately valid current authorization; never while original hold outcome is ambiguous. | Guide a new attempt with its own reviewed destination and key, without editing/reusing the old withdrawal or consumed session. | No endpoint is invented from a compact source row. Preserve unresolved original intent and poll/tenant UI path instead of double creation. |

## UIINV-CO-022 — Waiting assignment / processing

| Field | Presentation | Source constraint |
| --- | --- | --- |
| finding an agent / your withdrawal is being processed | PLAYER_SAFE_PROGRESS_PROJECTION | Render the server progression from finding an agent to processing. FROZEN_FOR_REVIEW and RECOVERY_PENDING remain generic Processing, without investigation detail or inferred cancellation legality. Do not expose assignments/internal state to derive a button. |
| elapsed time | NONFINALIZING_SERVER_TIME_CONTEXT | Use owner-supplied elapsed/time context as informational display. No timer proves payout, triggers cancel, releases a hold or expires a frozen/recovery state. Exact timestamp/clock/schema and locale treatment remain open. |
| calm status copy | PLAYER_SAFE_NEUTRAL_COPY | Use calm generic processing language with support reachable under session authority. Never reveal investigation/recovery details or promise a completion time or returned funds before verified finality. |
| cancellable boolean | EXPLICIT_SERVER_BOOLEAN_ONLY | Render the player cancel control only for explicit current cancellable:true, never generic Processing, substate, elapsed time or local feature defaults. Server window is PLAYER_BALANCE_HELD or AGENT_ASSIGNED only; current feature/capability/session/rate gates still apply. Missing, stale or malformed permission must not enable a command. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Read player-safe transaction | Current bound session bearer; no internal assignment or financial authority. | Session lifetime and player-safe allowlist on each read; current boolean is explicit and server poll cadence applies. | Render neutral progress/elapsed context and only currently projected permissible action; frozen/recovery stay Processing. | Status text/substate/timer does not authorize cancellation or establish payout finality; missing/malformed permission fails closed. |

## UIINV-CO-023 — Player cancellation confirmation

| Field | Presentation | Source constraint |
| --- | --- | --- |
| your balance will be released back to your account | PROSPECTIVE_CANCEL_CONFIRMATION_COPY | Preserve the source confirmation promise as prospective: an accepted cancel begins pending release/refund. Do not present funds as already returned, a wallet balance or terminal CANCELLED until proven finality. Losing the start-processing race instead renders the current being-processed result. |
| cancellable boolean | CURRENT_RECONFIRMED_SERVER_BOOLEAN | Opening a dialog is no durable permission. Submit must use current creating-session authority, explicit cancellable:true and owner resource version; server rechecks strict window and feature/capability. No player assignment_version or agent unpaid-confirmation/reason selector is invented. |
| window_ends_at limit reset time | SERVER_CAP_RESET_CONTEXT | On LIMIT_EXCEEDED display reset time from owner window_ends_at with correct locale/timezone. Cap uses tenant-local calendar day; interim daily default 3 is not hardcoded authority. Per-session 5/hour iframe ceiling is a separate throttle, not the daily cap. Missing reset data is not guessed and a timer does not authorize retry. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Cancel creating-session withdrawal | Creating-session bearer for its withdrawal; explicit cancellable:true; effective player_withdrawal_cancel and release/refund capability. No agent allowance or player assignment_version. | Mandatory session/operation intent key and resource_version. Server CAS permits only PLAYER_BALANCE_HELD or AGENT_ASSIGNED, plus current cap/throttle/feature/session gates. Player reason is protected PLAYER_CANCELLED_SYSTEM; no agent/staff reason chooser or unpaid confirmation. | Accepted request is pending; Flow 10 records PLAYER cause, revokes assignment and releases/refunds to proven CANCELLED finality. Destination/registry and agent float stay unchanged. No optimistic returned funds. | Lost start-processing race: INVALID_STATE_TRANSITION, current being-processed copy/refetch. LIMIT_EXCEEDED uses server reset time; FEATURE_DISABLED hides button/refetches. Same-key in-flight is Retry-After, not stale state; payload mismatch never auto-retries. Unknown result retains unchanged intent identity and resolves current truth, not fresh cancel taps. |

## UIINV-CO-024 — Withdrawal cancellation pending

| Field | Presentation | Source constraint |
| --- | --- | --- |
| cancellation in progress | NONTERMINAL_RELEASE_PENDING | After accepted cancellation show the owner pending sequence while provider release/refund is unresolved. No optimistic CANCELLED or funds-returned assertion. Feature OFF after entry does not stop pending cancellation; no repeated fresh-intent taps or release action is exposed. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Read player-safe transaction | Current bound session bearer within status-view lifetime. | Current player-safe state and server poll guidance; no new cancel/release authority. | Render pending until proven release/refund finality, then cancelled copy. Entry toggle OFF does not abort in-progress cancellation. | Timeout is not proof of restored funds; never replay release, locally finalize or resume privileged reads after session EOL. |

## UIINV-CO-025 — Withdrawal confirmed

| Field | Presentation | Source constraint |
| --- | --- | --- |
| paid confirmation | SERVER_PROVEN_CONFIRMED_OUTCOME | Render paid success only from the current authorized confirmed projection after provider finality. An agent payout claim, spinner, local callback, parent message or stale response is not confirmation. Protected ambiguity remains Processing. No agent float or provider balance is computed/displayed here. |
| masked destination echo | SERVER_MASKED_STORED_DESTINATION | Confirmed withdrawal echoes only the permitted masked destination. Do not retrieve/store full snapshot and CSS-hide it, offer reveal by analogy to staff controls, or reuse the pre-create full draft as a post-create entitlement. Actual safe projection/masking needs its owner DTO. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Read player-safe transaction | Current bound session bearer and safe terminal projection. | Authorize current read; server-confirmed finality and masked destination only. | Show paid confirmation and masked echo; terminal one-way. No receipt/Files/unmasked destination grant added. | Local taps/messages/old draft do not establish finality or access; session EOL uses fresh session/tenant UI. |

## UIINV-CO-026 — Withdrawal cancelled

| Field | Presentation | Source constraint |
| --- | --- | --- |
| category-level player-safe reason | PLAYER_SAFE_REASON_CATEGORY | Use current projected category-level copy keys, not internal reason text, staff/agent identity or investigation detail. Player/provider cancellation keys remain distinct. No selectable protected reason list is added to player UI. |
| destination-issue guidance | CORRECTED_NEW_REQUEST_ONLY | Explain that payout details could not be used and a corrected new withdrawal is needed after legal cancellation finality. Protected destination-unsafe reasons remain CANCEL-locked; never edit old snapshot or redirect an identified unsafe destination. New session/route authority must be ratified. |
| neutral system/agent-side guidance | NEUTRAL_PLAYER_SAFE_OUTCOME_COPY | Render neutral could-not-complete guidance from the authorized category; no investigation detail or agent penalty explanation. Any funds-returned wording is restricted to proven release/refund finality and must not appear for pending cancellation. |
| funds returned after release finality | SERVER_PROVEN_RELEASE_OUTCOME | Show returned-funds assurance only after actual release/refund finality supports terminal CANCELLED. Cancellation request acceptance is pending, not proof. Agent float is unchanged; no client balance arithmetic or inferred refund after timeout. |
| player_cancelled / provider_cancelled copy keys | OWNER_PROJECTED_DISTINCT_CANCEL_ORIGIN | Select player_cancelled or provider_cancelled from the current player-safe projection as specified. Do not infer cause from a local tap, race timing or parent message; CAS determines the winning cause. Exact category/key envelope remains a DTO gate. |

| Action | Authority | Preconditions | Outcome | Uncertainty |
| --- | --- | --- | --- | --- |
| Read player-safe transaction | Current bound session bearer and player-safe terminal projection. | Current cancellation category/origin and proven release/refund finality; no raw internal reason or staff identity. | Show correct player/provider/category copy and funds-returned assurance only when proven. | Do not infer the winning cancel cause from local intent or timeout. Missing safe projection is not permission to expose internal fields or poll by public reference. |
| Start corrected new withdrawal | Original null route remains unbound; new valid backend-created session and separate request required. | Old cancellation is terminal on proven release/refund; new request must pass current policy/limits/destination confirmation and authority. | Start only the separately ratified new-intent flow; old payout snapshot/request remain immutable and are never reused. | Wrong destination does not authorize immediate cancel from PROCESSING/protected states, a redirect, snapshot editing or automatic new create after ambiguous outcome. |

## Validation and remaining contracts

113 captured contexts plus 519 inherited contexts give 632 unique exact file/text/register identities. All 41 literal field/action calls, nine catalog guidance records and five authority qualifications were reconstructed. This establishes source identity and structure, not owner agreement or runtime acceptance.

Current creating-session authority and explicit server cancellable boolean govern player actions. Pre-create draft review is not a stored snapshot unmask grant. Confirmed hold precedes routing, ambiguous hold stays pending, and cancellation stays pending until proven release/refund. Player window excludes PROCESSING/protected states despite generic player-visible Processing. Wrong destination never permits snapshot editing or unsafe redirect. New attempts require fresh authorization/session and preserve original null routes. Conditional name matching, provider prefill, defaults and exact DTO/capability remain open.

Current 041 software and 037–042 source overlays remain unchanged. No software tests, runtime, browser or ports; stable 4870 untouched. Original inventory and all Auth/DTO/source/Files/policy/financial/provider/audit/AT/device/locale/runtime/U0 gates remain OPEN. No new semantic facts or whole units accepted.
