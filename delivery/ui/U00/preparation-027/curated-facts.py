"""Individually authored remaining checkout facts, with domains18 authority preserved."""
FACTS={}
def unit(identity,rows):FACTS[identity]=[dict(zip(('facet','anchor','requirement'),row.split('|',2))) for row in rows.strip().splitlines()]
unit('SRC074-U0004','''
classification|NORMATIVE for screen inventory, copy contracts, and resume semantics|Frontend05 governs the checkout screen inventory and experience, with source contracts rather than a prototype supplying behavior.
authority|the authority for everything trust-related|Domains18 owns session/trust semantics; frontend05 cannot make a public reference, browser input or parent message an authenticator.
inheritance|Inherits `frontend/01 §4`|Checkout follows shared source-rendered money, versioned intent, keyed error/copy and accessibility rules within its separate bundle/session-token boundary.
polling|bundle-budget + polling cadence|Use the owner-defined small-bundle boundary and authoritative session polling guidance; no new numeric budget or polling interval is invented by this fact.
''')
unit('SRC074-U0007','''
scope|inside a betting site's iframe|Checkout is the branded embedded player transaction experience, not a staff portal, player history or dispute-management application.
truth|incapable of asserting anything financial the session doesn't|Reload/app-switch resilience cannot manufacture financial status or amounts beyond the authenticated session and bound transaction projection.
''')
unit('SRC074-U0009','''
branding|Tenant branding via session-derived theme|Branding is derived from the authenticated session theme, not trusted tenant identity supplied in a URL or parent message.
language|language per session/tenant|Use session/tenant language authority and keyed strings without inventing which languages are enabled.
polling|tightens during active waits|Polling follows supplied session-API cadence hints during active waits and relaxes at terminal states; iframe has no broadcast channel in V1.
state|pure render of session+transaction state|Every screen renders authenticated current state, including direct reload/resume rather than replaying completed form steps.
support|support screen reachable from every state|Support remains reachable with authorized tenant links and the transaction public reference for quoting; the reference is never status-read authority by itself.
money|amounts always rendered from server strings|Render supplied exact decimal strings through shared formatting, with no browser financial arithmetic or derived authoritative amount.
''')
unit('SRC074-U0011','''
journey|Loading → Method Selection → Amount → Routing → Payment Instructions|Inventory the deposit loading, method, amount, routing and assigned payment-instruction stages as source-dependent screens, not a compulsory replay after resume.
journey|TX ID Entry (+ optional proof) → Payment Submitted (waiting)|Payment-reference entry advances to submitted waiting only after authoritative submission; proof is optional and cannot be made a prerequisite by this diagram.
branches|Confirmed |Confirmed, payment-not-found, expired and error/no-agent are separate diagram outcomes under the owning domain projection; do not turn the diagram into a client state machine or reroute a submitted deposit.
''')
unit('SRC074-U0012','''
loading|session validation|Loading validates the session before rendering trusted financial context; session-store failure fails closed rather than accepting cached authority.
session-error|invalid/expired session → terminal error screen|Invalid/expired/revoked session handling follows SESSION_INVALID and the domain18 lifetime. A still-live transaction is not automatically public after session expiry.
return|postMessage close event per `domains/18 §7`|Provide Return to site using the owned close protocol and matched exact target origin when available; no wildcard or invented parent trust is implied.
''')
unit('SRC074-U0013','''
methods|enabled deposit methods (session-filtered)|Method selection renders only the session-filtered allowed deposit methods; client or parent preferences cannot extend the allowlist.
maintenance|maintenance-flagged methods shown disabled with notice|Show session-supplied maintenance methods disabled with explanatory copy, while server entry and capability checks remain authoritative.
''')
unit('SRC074-U0014','''
amount|session amount policy + method limits|Amount entry follows supplied session policy and method bounds; exact policy evaluation remains server-side.
input|decimal input with currency|Provide a visibly labeled decimal amount input with its supplied currency and method-specific hints, preserving decimal strings.
limits|friendly limits copy|Render player-safe cap/limit guidance from the catalog code and supplied policy/window fields, without exposing private server counters or inventing limits.
validation|bound by session amount policy|Contradictory client amount submissions are rejected and counted by the server; the UI cannot repair financial authority toward a browser claim.
''')
unit('SRC074-U0015','''
routing|brief spinner state|Routing visibly waits for an authoritative outcome and cannot claim an assignment or new eligible agent locally.
assigned|assigned → instructions|An assigned outcome renders the saved payment-instruction snapshot; it does not permit client substitution of destination details.
no-agent|`NO_AGENT_AVAILABLE` → dedicated screen|No-agent outcome has its own try-later screen and no queue/waitlist in V1; detailed retry guidance remains the explicit ODR50.6 owner hook.
retry|retry creates a *new* request|A new business attempt requires a fresh server-created session under domains18. Never reuse a consumed one-session/one-transaction intent or silently replay creation.
''')
unit('SRC074-U0020','''
terminal|terminal|Payment-not-found is a terminal deposit result from the authoritative projection, not an invitation to amend the old deposit's financial outcome in checkout.
guidance|re-check payment, contact support with ref|Show recheck-payment and support guidance with the public reference; any later verified-cash recovery belongs to the authorized agent/support procedure.
''')
unit('SRC074-U0021','''
expiry|window-passed copy|Display the authoritative expired outcome and elapsed-window explanation; a local countdown does not decide the expiry/submission race.
late-payment|if you already paid, contact support|If cash was sent after expiry, direct the player to support. Domains09 requires the agent to verify receipt and create the separately authorized linked manual deposit; the old terminal state remains unchanged and staff do not create that manual deposit on behalf of agents in V1.
new-request|new-request CTA|A new-request affordance begins a fresh session/intent through its owner flow, without reopening the expired deposit or reusing its consumed session.
''')
unit('SRC074-U0022','''
provider-error|provider-unavailable (circuit) → try-later|A provider-unavailable class gives safe try-later guidance, with current backend/provider readiness authoritative; no invented automatic retry or financial success follows.
support-error|correlation-tagged support copy|Generic errors expose the safe correlation identifier in support detail with catalog-keyed plain language, never tokens, internal states or sensitive payloads.
''')
unit('SRC074-U0024','''
journey|Loading → Method → Destination → Holder Name → Confirm Destination|Inventory the withdrawal method/destination/holder and explicit destination-review stages, with values and validation supplied by session and method contracts.
journey|Provider Hold (spinner) → Waiting Assignment → Processing|Hold, assignment wait and processing progress are authoritative projections; hold success is not inferred from a spinner or parent callback.
branches|Confirmed |Confirmed, cancelled and error are separate withdrawal diagram outcomes. Funds-returned copy waits for release finality; frozen/recovery still use the existing generic player Processing projection.
''')
unit('SRC074-U0035','''
responsive|Fluid layout for narrow embeds|Checkout remains fluid in narrow embeds with content/action parity for the same authorized player, not fixed desktop dimensions.
height|parent-frame height negotiation via postMessage protocol|Use versioned ready/resize events with height to the session-matched exact origin; inbound hints never set financial data, state or commands.
touch|touch-first inputs|Inputs and dialog actions retain source-defined44px targets, keyboard visibility, associated labels/errors and accessible focus behavior.
platform|WebView quirks (in-app browsers)|Treat WebView and keyboard issues under frontend07's actual platform register; preserve its no-iframe-service-worker rule. The frontend05 section5 pointer does not import agent presence, PWA install, cached API data or /sync/state into checkout.
''')
unit('SRC074-U0037','''
required-test|Screen-flow E2E both directions incl. every terminal|Exercise both checkout directions with all owner-defined terminal branches; listed scenarios are required integration evidence, not passed tests.
required-test|reload at every screen ⇒ correct render|Verify reload/app-switch resume at every screen renders current authorized state without step replay or persistent sensitive drafts.
required-test|duplicate-ref and no-agent branches|Exercise duplicate reference correction until expiry and no-agent fresh-session/new-request handling without waitlist or consumed-session reuse.
required-test|customized display cases|Check the source requested/credited customized pair with exact supplied money strings and no client credit calculation.
required-test|generic-Processing assertion for frozen/recovery fixtures|Prove frozen/recovery player views remain generic Processing and disclose no investigation status or staff evidence.
required-test|destination-immutability copy present at confirm|Verify destination review explicitly states immutability and wrong-details cancellation before the authoritative create step.
required-test|bundle-size budget|Verify the agreed small-checkout bundle/dependency boundary; no numeric budget is fabricated where the cited architecture provides a qualitative requirement.
required-test|postMessage protocol contract tests|Test matched exact target origin, versioned ready/resize/state/close shapes, no sensitive payload and inbound command/state rejection under domains18.
acceptance|all copy keys localized|Audit that all display data derives from the permitted session/transaction API and all copy is keyed/localized. Actual language-pack delivery, complete projection/cancel/session matrices and real AT/device/deployed checks remain separate gates.
''')
unit('SRC074-U0039','''
owner|`domains/18` (authority), `api/06`|Domains18 owns trust/session/resume, api06 owns endpoint/DTO/projection contracts. The inventory does not bind a guessed route or elevate public references to credentials.
dependencies|`domains/07/08/10`, `frontend/01/07/09/10`|Deposit/customization/withdrawal and architecture/mobile/security/accessibility owners remain dependencies. Real session authorization and secure Files need E2 evidence, with applicable later runtime/provider joins still gated.
''')
