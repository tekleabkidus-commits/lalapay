"""Individually authored backoffice catalog facts; literal frozen anchors only."""
FACTS={}
def unit(identity,rows):FACTS[identity]=[dict(zip(('facet','anchor','requirement'),row.split('|',2))) for row in rows.strip().splitlines()]

unit('SRC072-U0004','''
authority|Policy-gated server-side|Every backoffice action is server Policy-gated; PermissionGate only controls rendering and cannot authorize a command.
authority|`security/03 §3`|Permission strings come from the security03 staff catalog rather than a UI-created role or grant.
realtime|staff channel|The application inherits the staff realtime channel and frontend06/08 reconciliation rules.
''')
unit('SRC072-U0009','''
field|tenant identity, environment badge|Show the owning tenant identity and environment badge in the staff header.
action|staff notification bell|Provide the staff notification bell for staff-channel families.
action|global search (refs: DP-/WD-/MD-/agent)|Global search supports the named reference families and agent lookup within authorized scope.
state|Updated Ns ago|Display actual supplied freshness, not a synthetic timestamp represented as live data.
action|Refresh|Expose manual refresh through the owning reconciliation contract.
navigation|Operate|The Operate group contains Dashboard, Deposits, Manual Deposits, Withdrawals, Frozen Reviews, Pending Reversals and Debt Write-offs.
navigation|**Agents**|The Agents group contains Agents, Payment Accounts, Hierarchy, Float Management and Float Transfers.
navigation|Configure|The Configure group contains Withdrawal Reasons, Routing, Presence, Ranking, Payment Methods, Notifications, Telegram, Branding and Settings.
navigation|Risk & Insight|The Risk and Insight group contains Fraud and Risk, Reports, Support Lookup and Audit.
navigation|Admin|The Admin group contains Users, Roles, Permissions, Emergency Controls and System Health.
''')
unit('SRC072-U0012','''
field|tenant KPIs (volumes, funnel, SLA breaches, no-agent rate)|Dashboard displays the four named tenant KPI families from owner projections.
field|health strip (frozen count+age, recovery-pending, obligations, outbox/provider health)|Dashboard shows the named health indicators without deriving financial truth in the client.
field|alert feed|Include the operational alert feed.
action|jump-ins only|Dashboard actions navigate to the appropriate work; this row does not authorize direct financial mutations.
''')
unit('SRC072-U0013','''
field|ref, status, amount R/C, method, agent, player masked, timers|Deposit rows show reference, status, requested/confirmed supplied amounts, method, agent, masked player and owner-defined timers; submitted deposits never auto-expire.
query|filters: status/method/agent/date/customization/resolved-by-staff|Support the six named server-filter dimensions, including customization and staff resolution.
navigation|row → Deposit Detail|The selected row opens its authorized deposit detail, without treating a reference as permission.
field|full timeline|The detail includes the full authorized timeline.
field|submission block incl. proof view|Provide submission details and the permission-gated proof view through the owning Files/projection contract.
privacy|`deposits.view_player_details`/`deposits.view_payment_proof`|Unmasked player details and payment proof require their respective named permissions; the slash does not mean either permission grants both.
field|snapshot copy|Show the assignment/submission snapshot copy supplied by its owner.
authority|`deposits.resolve_on_behalf_confirm` dual|On-behalf confirm/custom uses its named permission and dual control with the section5 evidence/consequence contract.
authority|`…_pnf` single|On-behalf PNF uses the separate PNF permission and single-approver flow, with the section5 and domain evidence qualifications retained.
''')
unit('SRC072-U0014','''
structure|separate table|Manual deposits remain structurally separate from standard deposits under domains09 section8.
query|supersede-flagged|Manual-deposit filters include the supersede flag.
action|read + report links|This inventory row supplies read and report navigation, not a generic staff manual-deposit command.
''')
unit('SRC072-U0015','''
field|ref, status, amount, method, agent, version/redirect count, ages|Withdrawal rows show the named supplied identity/state/money/assignment/version/age fields.
query|status families|Filters include the owner-defined status families.
field|timeline|Withdrawal detail includes the authorized timeline.
privacy|destination masked|Payout destination is masked by default.
authority|`withdrawals.view_sensitive`, audited|Unmask requires the named permission and an audited reveal operation.
field|reason snapshots per assignment|Show the historical reason snapshot for each assignment, not a replacement using current configuration.
field|claim block (payout ref)|The detail includes the claim's payout reference block.
authority|`withdrawals.cancel`|Cancel-with-reason requires withdrawals.cancel and the PROCESSING already-sent/unpaid guard where applicable.
authority|`withdrawals.freeze`, PROCESSING only|Manual freeze is restricted to PROCESSING and requires withdrawals.freeze; the row does not allow generic freeze from every state.
authority|`withdrawals.resolve_post_payout_exception`, runbook-linked|Post-payout exception entry requires its named permission and links the owning runbook rather than exposing ordinary cancel/reassign controls.
''')
unit('SRC072-U0016','''
structure|dedicated queue|Frozen reviews have a dedicated operational queue.
state|age escalation badges (P2/P1)|The queue shows owner-defined frozen-age escalation badges, including P2 and P1.
field|agent claim data, timeline, attachments|Each case has an evidence workspace with claim data, timeline and attachments.
action|the three exits as separate flows|Expose exactly the three section4 financial exits as separate flows; this does not suppress required evidence/read controls.
''')
unit('SRC072-U0017','''
field|agent, original entry link, amount, age, status, posted link|Pending reversals list the six named obligation fields and entry links from domains06.
field|eligible-entry picker, full-amount prefill, evidence; MFA|Creating an obligation uses an eligible-entry picker, full amount, evidence and MFA.
authority|`ledger.create_pending_reversal`|Obligation creation requires the named ledger permission.
navigation|linked debt-resolution case entry|Provide navigation to the associated debt-resolution case.
state|separate OUTSTANDING, POSTED (recovered) and WRITTEN_OFF outcome filters|Keep outstanding, recovered and written-off outcome filters separate.
financial|never combining written-off amounts with recovery|Written-off amounts must not be counted or labeled as recovered money.
authority|`agents.release_risk_freeze`|Release-risk-freeze requires its own permission and is a separate action from obligation resolution.
action|zero-outstanding verification and a separate reason/decision|The release screen checks zero outstanding and captures a separate reason/decision; satisfying an obligation does not automatically release restrictions.
''')
unit('SRC072-U0018','''
field|status, presence, AVAILABLE, open work, rank|The agent roster presents the five supplied operational fields and filters.
navigation|profile, lifecycle|Agent detail includes profile and lifecycle tabs.
action|transition buttons per `domains/02 §2` matrix|Lifecycle actions follow the owner transition matrix and reason-dialog requirements.
safety|block/risk-freeze dangerous-framed|Blocking and risk freezing use the dangerous-action frame.
field|float (four numbers + statement + staff ops entry)|The float tab shows four owner-defined figures, statement and staff-operations navigation.
navigation|limits/overrides, hierarchy, Telegram|Provide the named account/configuration/relationship integrations as tabs, subject to their separate gates.
action|sessions (revoke)|The sessions area provides owner-gated revocation.
field|performance, risk flags|Expose authorized performance and risk flags in agent detail.
''')
unit('SRC072-U0019','''
action|top-up / deduction / adjustment / reversal forms|Float Management supplies separate forms for the four named ledger operation types.
field|per-type required fields from `domains/05 §6`|Required fields follow the owning operation type rather than a generic free-form ledger edit.
authority|MFA step-up|Staff ledger operations require the prescribed MFA step-up.
authority|optional dual-approval flow when threshold configured|When the applicable threshold is configured, the owner-defined dual flow applies; the UI cannot decide a new threshold or bypass it.
navigation|pending-approvals inbox included|Include the pending-approvals inbox for applicable operations.
navigation|funding reports links|Provide links to funding reports.
''')
unit('SRC072-U0020','''
authority|`agent_payment_accounts.approve`|The payment-account approval queue requires its named approval permission.
state|SLA aging|Show the owner-defined age/SLA state for queued account reviews.
navigation|account browser|Provide the authorized payment-account browser.
navigation|ceiling-config view|Provide the ceiling configuration view without inventing an edit permission from this row.
''')
unit('SRC072-U0021','''
field|code, label, category, action, impact, active, version, protected-lock icon|The reason table shows all eight named configuration fields/indicators.
action|create/edit dialogs|Provide distinct create/edit reason dialogs through the reason owner's contract.
authority|action/impact changes MFA-framed|Action and impact changes receive MFA framing, with server authority still decisive.
state|version-bump notice|Explain the version change caused by relevant edits.
authority|protected rows read-only on action|Protected reason actions cannot be edited, including the protected addenda reasons.
localization|text-customizable|Protected reason text may be customized without unlocking its fixed action.
action|reorder drag with sort-only note|Reordering shows the sort-only distinction; it is not a financial behavior change.
''')
unit('SRC072-U0022','''
field|policy editors (weights, thresholds, caps)|Routing, presence and ranking editors show the owner-defined weights, thresholds and caps without inventing values.
state|config-version display|Display the configuration version being reviewed.
audit|audited saves|Configuration saves are audited operations.
state|`STALE_RESOURCE_VERSION` handling|Handle stale configuration versions through the owning refresh/review contract rather than overwriting silently.
authority|`ranking.run_now`|The ranking run-now control requires its named permission.
navigation|runs history|Provide ranking run history.
authority|`ranking.override_agent` / `ranking.remove_override`|Creating and removing ranking overrides use their respective named permissions.
field|expiry note, badge preview|The override editor explains expiry and previews the badge.
''')
unit('SRC072-U0023','''
field|signal feed|Fraud and Risk contains the authorized signal feed.
query|rule, subject, severity|The signal feed supports the three named filter dimensions.
action|open/review/confirm/dismiss with notes|Flag workflow exposes the four named stages/actions with notes under owner transitions.
authority|`fraud.rules.edit` / `fraud.thresholds.edit`|Rule and threshold editing require their respective permissions.
navigation|cherry-picking cases view|Include the domains11 section9 cherry-picking cases view.
''')
unit('SRC072-U0024','''
structure|catalog per `domains/20`|Reports follow the owner report catalog, not a UI-invented report list.
field|amount basis|Every report labels its amount basis.
field|creation/finality date basis|Every report labels whether its dates reflect creation or finality; those windows need not coincide.
field|currency and source separation|Reports label currency and preserve the separation of financial sources.
state|OPEN/CLOSING/FINAL and revision notices|Daily statements expose their persisted state and revision notices under section6A; provisional data must not be labeled final.
authority|`reports.<id>.export`|Report export requires the specific catalog report export permission; the placeholder is not a literal grant.
audit|audited, tenant-scoped artifacts|Export requests are audited and their artifacts stay tenant-scoped.
''')
unit('SRC072-U0025','''
action|unified ref/player search|Support Lookup searches references and players within authorized scope.
field|immutable timeline view|Search opens the supplied immutable timeline view.
authority|`support_lookup.view_sensitive`|Sensitive expansions require the named permission; ordinary lookup does not authorize unmasking.
''')
unit('SRC072-U0026','''
query|actor/entity/action/time filters|The audit browser supports the four named filter dimensions.
field|before/after diff view|Provide the audit event's before/after difference view.
authority|export gated|Audit export remains permission-gated; this row does not supply a new permission string.
''')
unit('SRC072-U0027','''
authority|grant-boundary view|Role editing is bounded by the tenant's owning grant boundary.
state|not granted to your tenant|Render out-of-boundary permissions locked with the stated explanation.
authority|no-self rule surfaced|The user overrides editor visibly surfaces the no-self rule and relies on server enforcement.
authority|dangerous grants MFA-framed|Dangerous grants use the required MFA frame.
navigation|dual-approval inbox for maker/checker items|Maker/checker items appear in the user/role area and contextually in their originating workflows.
''')
unit('SRC072-U0028','''
structure|catalog-driven list rendered from the effective-feature projection|The feature list renders the owner effective-feature projection and its catalog.
authority|not available to your tenant|An excised boundary feature is locked with the stated tenant-availability explanation.
field|tenant setting, per-key config|Show the tenant setting and each key's owner-defined configuration.
financial|proof threshold as string money|Money-valued proof thresholds remain decimal strings, not browser float calculations.
state|effectively off: <dependency>|Show the effective dependency-off explanation for unavailable dependent features.
authority|`settings.features.edit`|Feature setting changes require the named permission.
authority|MFA-framed for money-adjacent keys|Money-adjacent keys use the applicable MFA frame.
state|in-flight work continues|Every change shows the in-flight-work notice; UI toggles do not imply cancellation of existing work.
state|`STALE_RESOURCE_VERSION` refetch|Version conflict triggers the owning refetch/review path.
structure|never lists a key absent from the catalog|Do not list or fabricate a feature key missing from the catalog.
''')
unit('SRC072-U0029','''
field|closing statement per tenant-local day/month|Float Control presents the owner statement for the applicable tenant-local day/month, preserving persisted historical windows.
navigation|twelve-type drill-down to entries|Provide drill-down from the twelve owner entry types to their entries.
financial|memo lines (never netted)|Memo lines remain separate and are never netted into balances or totals.
navigation|outstanding-obligations list|Memo lines link to the outstanding-obligations list.
field|evidence-coverage gauge|Show the supplied evidence-coverage gauge.
authority|`reports.float_control.export`, dangerous class, masked, string money|Float-control export uses the named permission and dangerous class, masked data and decimal-string money.
state|data as of|Show the projector-supplied data-as-of label.
''')
unit('SRC072-U0030','''
state|review-SLA countdown|The finance queue shows the owner review-SLA countdown.
action|claim-for-review|Provide the owner-gated claim-for-review action.
privacy|scanned proof only|The evidence viewer shows only scanned proof admitted by the funding owner; this does not define admission policy for unrelated upload types.
state|proof digest reuse flagged|Flag reused proof digests from owner detection.
authority|approve (MFA; dual where D-50.9/DEC-022 requires|Approval uses MFA and the required D-50.9/DEC-022 dual-control conditions; the UI does not invent threshold values.
navigation|dual inbox item surfaces here|Applicable dual-approval items appear in the funding queue context.
action|reject with reason|Rejection requires a reason.
authority|approve control is disabled for the request's reviewer on cash-outs|A cash-out reviewer cannot approve that request; the control visibly reflects the owner segregation rule.
financial|resulting `AVAILABLE` impact line|Show the supplied resulting AVAILABLE consequence of approval.
state|never renders a float balance change before `EXECUTED`|Do not render an executed float change while a funding request remains in a pre-execution state.
''')
unit('SRC072-U0031','''
field|event content vs original credit|The provider-reversal workbench compares event content with the original credit.
field|player/agent history|Include the authorized player and agent history.
authority|`RESOLVED_AGENT_RECREDITED` — dual, MFA, evidence mandatory|The agent-recredit verdict requires evidence, MFA and independent dual control through its owner flow.
action|`RESOLVED_NO_RECREDIT` — case outcome + lifecycle action|The no-recredit verdict records its case outcome and applicable lifecycle action, not an inferred direct ledger edit.
structure|no direct ledger control exists on this screen|Do not expose direct ledger controls on the provider-reversal case workbench.
''')
unit('SRC072-U0032','''
scope|per method/direction/provider/all|Tenant emergency controls support the owner-defined method, direction, provider and all scopes.
scope|**agent**|The owner-defined agent scope is supported.
financial|`block_above`/`block_below` as string money|Threshold controls use the named comparisons with decimal-string money.
scope|platform surface only — **rail**|Rail scope belongs only to the platform surface and is not exposed as a tenant control.
field|impact preview|Show the supplied emergency impact preview before action.
field|reason mandatory|Emergency activation/deactivation requires a reason.
authority|`emergency.activate/deactivate`|Activation and deactivation use their respective owner permissions.
safety|frozen-exemption notice|Every cancellation-affecting control shows the frozen-exemption/allowlist notice required by the source.
''')
unit('SRC072-U0033','''
scope|tenant-visible Health Center|System/Integration Health presents only the tenant-visible health projection.
field|provider circuits, callback lag, outbox lag, queue depths, no-agent rate|Show the five named provider and queue health families.
field|frozen/recovery/obligation gauges with thresholds|Show the supplied frozen, recovery and obligation gauges and thresholds without inventing numeric policy.
''')
