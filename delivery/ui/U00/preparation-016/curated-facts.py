"""Individually authored source facts; anchors must match frozen unit text exactly.
No default classification or implementation acceptance is assigned to absent units.
"""
FACTS={}
def unit(identity,rows):FACTS[identity]=[dict(zip(('facet','anchor','requirement'),row.split('|',2))) for row in rows.strip().splitlines()]

unit('SRC071-U0009','''
field|tenant branding|The agent header shows tenant branding from its owning configuration projection.
state|connection indicator|The header communicates connection state.
state|Updated Ns ago|Show freshness for the last received data under frontend06; do not present a synthetic timestamp as live truth.
action|Refresh|Make manual refresh reachable from the header under the owning reconciliation contract.
action|notification bell (center drawer)|The notification bell opens the notification center drawer.
action|presence/BUSY toggle|The header offers the owner-gated presence/BUSY control.
action|profile menu|Provide the profile menu on the agent surface.
responsive|sidebar → bottom tabs on mobile|The agent navigation adapts from a sidebar to bottom tabs on mobile.
navigation|Dashboard, Deposits, Withdrawals|Include the three named primary destinations.
authority|Manual Deposit (grant-gated)|The Manual Deposit navigation is grant-gated.
authority|Transfers where enabled|Show transfer navigation only under the applicable enabled capability.
navigation|Performance, More|Provide Performance and the grouped More destinations specified by this row.
state|SUSPENDED/PENDING|Render a persistent explanatory lifecycle banner for suspended or pending agent states.
authority|BLOCKED/RISK_FROZEN never render|Blocked or risk-frozen agent sessions cannot render this shell; session revocation belongs to the backend owner.
''')
unit('SRC071-U0011','''
authority|all server-gated|Every inventory action requires its server gate; the page route is not permission.
authority|AgentCapabilityGate|UI affordances mirror the owning AgentCapabilityGate rather than inventing role inheritance.
''')
unit('SRC071-U0014','''
route|`/login`|The Login/MFA page destination is /login, not an API binding.
field|credentials|The login flow collects credentials using the owning authentication contract.
action|optional TOTP step|The flow can require a TOTP step as determined by the authentication owner; optional here does not authorize bypassing a challenge.
state|lockout messaging|Lockout messages follow backend08 section3.
privacy|no enumeration hints|Login messages must not reveal account existence.
''')
unit('SRC071-U0015','''
route|`/`|The agent dashboard page is the root destination.
field|today counters (assigned/completed/pending action)|Show the three named counters for the applicable day from owner projections.
field|AVAILABLE headline + three components compact|Prominently show AVAILABLE and compact owner-defined components; do not compute the balance in the browser.
field|SLA-at-risk list|The dashboard includes the supplied list of assignments at risk of breaching SLA.
field|alerts feed|The dashboard includes an alerts feed.
action|jump-ins only|Dashboard actions navigate to the relevant work; this row does not authorize direct financial mutations.
''')
unit('SRC071-U0016','''
route|`/deposits`|Assigned Deposits uses the /deposits page destination.
scope|active assignments|The list shows active assignments in the authorized agent scope.
realtime|live list|The list follows live update and manual-refresh behavior inherited from frontend06.
field|status badge, amount, method|Each assignment presents its status, supplied decimal amount and payment method.
state|countdown-to-expiry|Show the applicable waiting payment countdown; submitted deposits never auto-expire under domains07.
state|SLA timer for submitted|Submitted deposits show the separate SLA timer.
action|filters status/method|Users can filter by status and method through the eventual owner query contract.
performance|virtualized|The assigned-deposit list virtualizes its supplied rows.
navigation|row → details|A row opens the corresponding authorized detail page; the public reference grants no authority.
''')
unit('SRC071-U0017','''
route|`/deposits/{ref}`|Deposit Details uses the page route with the public deposit reference.
scope|§4 below|The page's data and action contracts come from frontend02 section4, including the previously qualified semantic004 facts; this row alone does not define new fields or actions.
''')
unit('SRC071-U0018','''
route|`/withdrawals`|Assigned Withdrawals uses the /withdrawals page destination.
realtime|live list|Render the authorized assigned-withdrawal list with inherited live refresh behavior.
field|status, amount, method, assignment age|Each row shows the supplied status, decimal amount, method and assignment age.
navigation|row → details|A row opens its authorized withdrawal detail page without making the reference an authorization token.
''')
unit('SRC071-U0019','''
route|`/withdrawals/{ref}`|Withdrawal Details uses the page route with the public withdrawal reference.
scope|§5 below|Its data and action behavior comes from frontend02 section5 and the owning withdrawal state map, not from the route alone.
''')
unit('SRC071-U0020','''
route|`/manual-deposit`|The Manual Deposit wizard uses the /manual-deposit page destination.
authority|hidden entirely without `manual_deposits.create`|Hide the wizard without the named grant; authenticated server checks still decide command authority.
scope|§6 below|The wizard follows frontend02 section6 and its cited manual-deposit owner rather than a generic payment form.
''')
unit('SRC071-U0021','''
route|`/manual-deposit/history`|Manual Deposit History has the named page destination.
privacy|own manual deposits list|Show only the authorized agent's own manual deposit history.
state|statuses|The history shows the owner-supplied manual-deposit statuses.
''')
unit('SRC071-U0022','''
route|`/accounts`|Payment Accounts uses the /accounts page destination.
field|accounts grouped by method|Group the authorized accounts by payment method.
field|status, masked identifier, version note, ceiling meters|Show status, masked identifier, public version note and supplied ceiling meters; hidden raw identifiers are not presentation data.
action|add (→ approval)|Adding an account enters the owner-defined approval process.
action|activate/deactivate within ceilings|Activation and deactivation are subject to owner-defined ceilings and authorization.
action|edit-as-new-version|Editing creates a new version under domains04 rather than changing assigned historical account details.
state|live deposits keep old details|Explain that live deposits keep the account details captured for their assignments.
''')
unit('SRC071-U0023','''
route|`/float`|Digital Float/Ledger uses the /float page destination.
field|four numbers prominently|Show the four owner-defined float figures prominently using their domains05 labels and supplied values.
field|active exposures (per deposit)|Provide an active-exposure drill-down grouped by deposit.
field|active holds (per source)|Provide an active-hold drill-down grouped by source.
state|obligations banner if any|Display an obligations banner when supplied obligations exist; this is not permission to show another agent's debt.
field|entry, signed amount, balance_after, counterpart ref|Statement rows show the named supplied fields with clear amount/sign and balance basis.
action|date filter|Provide a date filter under the statement owner's persisted-window contract.
action|export request|An export request follows the owning authorized export/Files workflow; this inventory does not supply a download route.
''')
unit('SRC071-U0024','''
route|`/float/transfers`|Float Transfers uses the /float/transfers page destination.
privacy|own incoming/outgoing transfer history and receipt|Show only the viewer's authorized incoming/outgoing history and receipt perspective.
field|both gross movement and any linked recovery|Represent gross movement and linked recovery according to the viewer's permitted projection; the parent sees only the safe recovery indication, not exact child debt/net balance.
scope|new parent-to-child transfer wizard under §6B|The new transfer entry follows the distinct section6B feature/grant/allowance/hierarchy/preview/MFA contract.
''')
unit('SRC071-U0025','''
route|`/performance`|Performance uses the /performance page destination.
privacy|own KPIs per current config|Render the agent's own KPIs from current owner-defined configuration and projections.
field|published rank + confidence/probation badge|Show the published rank with its supplied confidence or probation badge; do not compute a rank client-side.
action|period selector|Provide the owner-defined reporting period selector.
authority|read-only|Performance is a read-only view and grants no ranking or financial mutation.
''')
unit('SRC071-U0026','''
route|`/ranking`|Ranking uses the /ranking page destination.
privacy|per tenant visibility policy|Tenant visibility policy determines which leaderboard information the viewer may receive.
state|own position highlighted|Highlight the viewer's own position in the permitted leaderboard projection.
''')
unit('SRC071-U0027','''
route|`/activity`|Activity/Presence uses the /activity page destination.
privacy|own presence timeline (aggregates)|Show the viewer's own aggregated presence timeline.
field|BUSY schedule note|Display the supplied BUSY schedule note.
action|BUSY toggle mirrors header|The page and header controls mirror the same owner-defined BUSY state and authority.
''')
unit('SRC071-U0028','''
route|`/telegram`|Telegram connections use the /telegram page destination.
field|connection state per account (primary/secondary)|Show connection state separately for each primary or secondary account.
action|connect flow (deep-link + live status via linking events)|Connecting uses the owner's deep-link and linking-event flow, not a locally inferred connected state.
action|disconnect|Provide the owner-authorized disconnect operation.
action|re-link on stale|Offer the owner-defined re-link path when the connection is stale.
''')
unit('SRC071-U0029','''
route|`/notifications`|Notifications uses the /notifications page destination.
field|center full view + preferences|Provide both the full notification center and preferences.
authority|locked rows rendered locked|Protected preference rows are visibly locked according to the owning notification hierarchy.
''')
unit('SRC071-U0030','''
route|`/profile`|Profile/Security uses the /profile page destination.
field|display info|Show the viewer's supplied profile information.
action|password change|Password changes follow the authentication owner's validation and reauthentication requirements.
action|MFA enrollment|MFA enrollment follows the owner's enrollment flow and does not arise from a local toggle.
field|sessions list|Show the authorized session list with the owner's safe display projection.
action|revoke-others|Provide the owner-defined revoke-other-sessions operation under backend08 section4.
''')
unit('SRC071-U0031','''
route|`/support`|Support uses the /support page destination.
field|tenant support links/contacts (branding-config)|Render tenant-configured support contacts and safe links; do not invent recipients or contact them during preparation.
''')
