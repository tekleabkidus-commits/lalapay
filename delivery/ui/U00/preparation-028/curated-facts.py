"""Authored remaining general/manual/funding agent and staff source obligations."""
FACTS={}
def unit(identity,rows):FACTS[identity]=[dict(zip(('facet','anchor','requirement'),row.split('|',2))) for row in rows.strip().splitlines()]
unit('SRC071-U0004','''
classification|NORMATIVE for screen inventory, action availability rules, and dialog contracts|Frontend02 governs agent screen/action/dialog obligations; source naming is not implementation coverage.
inheritance|Rendering rules inherit `frontend/01 §4–5`|Agent rendering inherits the separate app/shared-package boundary, source money/version/permission/copy and accessibility rules.
refresh|live-updating + Manual-Refresh-covered unless marked static|Every nonstatic agent screen participates in authoritative refresh; events invalidate/refetch decision-relevant fields rather than creating financial truth.
state|state discipline inherits `frontend/08`|Keep server state, local UI drafts, session hints and realtime connection state distinct; sensitive draft fields never become persisted financial truth.
authority|this document never restates state machines|Status/action availability derives from canonical lifecycle/deposit/withdrawal maps, not a separately invented UI machine or sparse fixture list.
''')
unit('SRC071-U0007','''
inventory|what each page shows, what each role/status may do there|The complete portal inventory must describe page fields and permitted actions per actual role/status, including refusals and omitted controls.
review|confirm, PNF, claim, cancel/redirect|Financially risky confirmation, PNF, payout-claim and issue paths require their distinct source-defined evidence/consequence/reconfirmation contracts.
''')
unit('SRC071-U0050','''
lookup|Player lookup by ID → provider identity card|The manual-deposit wizard first obtains provider identity by player ID; lookup capability/outage gates creation and the identity card uses its authorized masking contract.
identity|this is the correct player|Require explicit confirmation of the returned player identity before advancing; a typed ID alone is not verified identity.
amount|amount, method|Inputs include exact decimal-string amount and allowed method, with source-defined manual limits and method validation.
reference|external reference (format hints)|A real external reference is mandatory under domains09, with method hints and registry duplicate rejection; no synthetic fallback reference is supplied.
reason|reason code|Use the dedicated manual-deposit reason catalog and note fields; it is distinct from withdrawal reason/action configuration.
linkage|optional related-deposit picker|Related linkage is optional or required by tenant configuration. The picker includes only eligible own expired/PNF deposits, additionally matching the same tenant/player; a live or confirmed record is ineligible.
proof|optional proof|Proof follows applicable tenant policy and secure Files admission; an optional placeholder is not accepted evidence or an uploaded object.
review|all inputs + advisory AVAILABLE impact line|The review restates all inputs and a supplied advisory AVAILABLE impact. Actual float/allowance/lifecycle/cap checks repeat in the committing transaction; the browser does no financial arithmetic.
mfa|MFA step-up → submit|Manual submission requires current session-bound MFA and the unchanged-intent key for MFA/network continuation; changed inputs require fresh review and a new intent.
caps|daily count/amount|Show supplied daily count and amount meters at input step2, using domain24 consumption basis and persisted window rather than browser counters.
failure|cap/registry/float rejections render inline|Render catalog-keyed inline cap, duplicate-reference and AVAILABLE refusals with safe corrective guidance; no lower false cash or unchecked resend bypass.
history|generic "confirming" language|Manual history represents provider-pending/recovery with generic confirming copy. No expiry, PNF or customization is introduced; terminal confirmation requires provider finality and the one manual debit.
''')
unit('SRC071-U0052','''
feature|each rendered only when its key is effective for this agent|Top-up and cash-out choices require their individual effective feature plus agent allowance/lifecycle conditions. Cash-out-only SUSPENDED eligibility and configured policy remain owner rules; no new status grant is inferred.
input|amount (string money, `frontend/08`)|Use supplied currency-scale amount bounds and preserve string input. Cash-out AVAILABLE display is advisory at submission; binding checks occur at finance execution.
reference|bank/transfer reference|Collect the agent bank/transfer reference under the ratified kind-specific contract, without inventing requiredness or automatically asserting settlement.
proof-policy|proof upload when required by policy or voluntarily attached|Policy may require proof or allow none; voluntarily attaching proof invokes the same completed-upload admission requirement as required proof.
upload|attached upload must **complete** before submit is enabled|Block submission while a selected proof still uploads. The authoritative content digest comes from the persisted tenant-owned file row, never a client assertion.
digest|returned content digest is what the payload hash seals|The exact submitted kind/amount/currency/bank-reference/proof-digest tuple is sealed; review matches those values without exposing private hashes as product copy.
scan|scan-pending badge is shown and gates finance review, not submission|Completed upload with pending scan may be submitted with a pending badge; finance evidence review waits for AVAILABLE. QUARANTINED proof triggers the owned rejection/blocklist flow.
proofless|seals a null proof digest|A policy-permitted proofless request seals canonical null and does not wait for a nonexistent upload or AVAILABLE file.
review|the exact payload that will be hashed|The final review restates the exact submitted values. Funding requests are immutable after submission; changes require withdrawal and a new request.
mfa|MFA step-up → submit|Submission uses agent allowance funding_requests.create and current MFA with the original unchanged-intent key; the requesting agent is not a finance approver.
timeline|SUBMITTED → UNDER_REVIEW → APPROVED/REJECTED → EXECUTED|Render the domain29 timeline, including that APPROVED means first approval awaiting a distinct checker only when dual is required; single approvals execute in one commit rather than pausing in APPROVED.
withdrawal|a `SUBMITTED`, `UNDER_REVIEW`, or first-approved (`APPROVED`) request may be withdrawn|Allow the owned request withdrawal in all three named open statuses. Withdrawing a first-approved request atomically settles its linked approval so late checking cannot execute.
no-float|never shows a float change until the request is `EXECUTED`|A funding request reserves or changes no float by existence, submission or first approval. Only finance Flow17/18 execution posts the ledger; no mark-executed UI or external bank-payment workflow is introduced.
realtime|`agent.float_changed` event drives the balance, not the request status|The float event triggers authoritative refetch of balances; neither its event payload nor a request-status label creates a client balance calculation.
one-open|one open request per kind|Disable a new wizard of that kind while SUBMITTED/UNDER_REVIEW/APPROVED exists; the server unique-open rule remains binding, including concurrent submissions.
rejection|renders the reviewer's reason|A rejected request displays the supplied decision reason without modifying the sealed original evidence or request history.
reuse|`rejection_resubmittable`|Use the authoritative resubmittable flag for same-proof guidance. False is a tenant-wide digest blocklist enforced transactionally, not merely advisory copy; true still requires all prior same-digest requests to be withdrawn or resubmittably rejected.
''')
unit('SRC071-U0053','''
feature-copy|explaining what stopped and that in-flight work continues|Feature-change banners explain new entry restrictions and continued in-flight work; existing funding review/approval stays available under its own guards.
projection|effective-feature projection delivered with `/sync/state`|Affordances use a refreshed effective-feature projection and handle FEATURE_DISABLED by refetch; cached permission or settings assumptions cannot grant a feature.
emergency|agent-scoped control shows a scope-explaining banner|Show the actual agent-scoped emergency stop, which is distinct from a lifecycle restriction, feature toggle or circuit breaker.
in-flight|in-flight cards stay actionable|Existing payment cards retain owner-permitted actions during an ordinary entry stop; lifecycle suspension/block and configured incident disposition follow their separate canonical maps.
entry|manual-deposit, funding and normal transfer wizards are disabled|The applicable stop blocks new manual/funding/normal-transfer entry. A pre-stop transfer draft cannot execute while either party is stopped; it has not moved money and is not an in-flight player payout.
limits|`window_ends_at`|Cap refusal copy names the supplied limit key/bound/reset window and formats its local time; no browser reset calculation or invented counter is used.
cancel|no penalty badge|Player cancellation removes the agent card on authoritative cancellation/refetch without an agent performance penalty; player-only protected reason cannot be submitted by an agent.
''')
unit('SRC071-U0055','''
responsive|All lists card-collapse on narrow widths|Narrow agent lists use labeled cards with the same authorized content and actions; desktop density is not a capability boundary.
timer|countdowns/timers visible without scroll on details|Keep applicable supplied timestamps/countdown/elapsed context visible on detail views; return from background re-derives time from server timestamps rather than trusting elapsed browser timers.
dialog|dialogs full-screen sheets on mobile|Financial dialogs become mobile sheets while retaining context, consequences, safe cancellation, focus and reachable actions.
input|numeric keypads for amount/ref inputs|Use appropriate numeric/input-mode hints without changing exact decimal/reference validation or rejecting legitimate source-allowed reference characters.
switching|presence grace|Bank-app switching grace retains current owned work context, never extends ACTIVE eligibility for new routing. Return shows context and runs authoritative reconciliation.
pwa|Install/offline behavior: `frontend/07`|Agent PWA follows the owned install/update/cache/offline posture: no sensitive/API cache or queued offline financial actions, with actual device behavior still requiring validation.
''')
unit('SRC071-U0057','''
loading|skeletons → empty-state with explanation|Lists distinguish authority loading from a proven empty result and provide explanatory empty-state copy without inventing a balance or assignment.
not-found|uniform 404 copy|Details use uniform safe not-found copy for foreign/unavailable references, with no disclosure of another agent's record.
degraded|degraded realtime banners|Realtime loss shows stale/reduced-liveness context with slow poll/Manual Refresh. Full API loss separately disables mutations; realtime disconnection alone is not a fabricated authority denial.
''')
unit('SRC071-U0059','''
reveal|only in assignee context via reveal components|Full sensitive destination/identifier exposure requires current assignee scope and the owned audited reveal path; current examples do not prove secure Files or identity admission.
url|no sensitive values in URLs|Keep sensitive financial/reference/identifier values out of URL/history/title/log/storage surfaces; public navigation references do not grant authority.
clipboard|copy-to-clipboard allowed for payout destination|Allow sanctioned payout-destination copying for the authorized assignee with its real audit event; a local copy control alone does not satisfy audit emission.
screenshots|screenshots not technically preventable|Use source-approved discretion/training copy without claiming the browser can prevent screenshots or enforcing an invented capture ban.
escaping|no dangerouslySetInnerHTML anywhere in this app|Render input as escaped React text with no raw HTML injection path; source data and copy packs never become executable markup.
''')
unit('SRC071-U0061','''
required-test|every status → exact action set|Generate per-screen lifecycle/status render cases from the canonical maps, including every illegal action absence.
required-test|copy/consequence lines|Verify each financial dialog's visible and accessible consequence copy against its owner, including material copy change/revert consent invalidation.
required-test|§16.16 interposition|Exercise processing withdrawal already-sent/not-sent interposition and unpaid confirmation without permitting claim/cancel ambiguity to invent money status.
required-test|409 re-confirmation loops|Exercise conflict refetch and fresh consent to changed facts; ambiguous unchanged intent keeps its key and never optimistically reports financial success.
required-test|wizard validation matrix|Run the complete manual/funding wizard allowed/refused/stale/Files/MFA/duplicate/cap matrix, with server-bound eligibility and source proof distinctions.
required-test|reveal-component audit emission|Verify actual authorized reveal and sanctioned clipboard audit events with denied/revoked assignee scope.
required-test|responsive snapshots at breakpoints|Check source breakpoints, content/action parity, keyboard,44px targets and expanded copy; snapshots alone do not prove assistive-technology operation.
journey|deposit confirm exact; withdrawal assign→process→claim; manual-deposit late-payment recovery|Run all three named golden journeys on a mobile viewport with actual dependency/evidence/finality joins; isolated local dialogs do not satisfy those E2E outcomes.
acceptance|no action button exists for any status outside the maps|Generated action-absence tests must cover every canonical state/role rather than only the fixtures currently demonstrated.
acceptance|Manual Refresh reachable from every screen|Every applicable agent screen exposes Manual Refresh in every connection state; it reconciles reads without repeating financial commands.
''')
unit('SRC071-U0063','''
owner|`api/04`|Api04 owns each agent route/command/DTO/error/projection contract and self scope; compact catalog abbreviations are not permission to invent missing endpoints.
dependencies|`frontend/01/06/07/08/09/10`|Architecture, realtime, PWA, state, security and accessibility plus the cited domain owners remain prerequisites. Actual generated contracts, authenticated E2/Files and applicable runtime joins remain separate gates.
''')
unit('SRC072-U0007','''
scope|monitor money movement, govern configuration|The tenant backoffice inventory supports authorized monitoring and tenant configuration within its tenant boundary, not SaaS platform mutation rights.
permission|every capability mapped to a permission|Every staff action and protected read maps to the canonical permission and feature/policy owner; source inventory never grants runtime authority.
review|dangerous/dual-controlled interventions|Interventions and investigation use their specific dangerous/maker-checker/evidence patterns; real distinct identities, MFA and audit remain authenticated backend obligations.
''')
unit('SRC072-U0046','''
ownership|`security/03`|Canonical staff security and api05 command/DTO/error contracts govern the backoffice; abbreviated domain references remain source pointers, not invented endpoint/status rules.
dependencies|`frontend/01/06/08/09/10`|Backoffice architecture/reconciliation/state/security/accessibility and the named domain owners remain required context with real E2/Files/financial/runtime qualification open.
''')
