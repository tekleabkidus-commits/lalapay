"""Manually reconciled source facts. Each anchor must occur in its exact frozen source unit.

This is semantic preparation, not executable product behavior or completed source coverage.
No default classification is assigned to units absent from FACTS.
"""
FACTS = {}
def unit(identity, rows):
    FACTS[identity] = [dict(zip(('facet','anchor','requirement'), row.split('|',2))) for row in rows.strip().splitlines()]

unit('SRC071-U0033', '''
field|reference|Show the deposit reference.
field|status timeline (state events)|Show a timeline sourced from state events.
field|amount requested|Show the requested amount separately from confirmed outcomes.
field|method|Show the payment method.
privacy|player masked ref|Show the player reference masked.
state|payment window countdown (AWAITING/none)|Show the payment window countdown only in the indicated waiting context, not as terminal truth.
field|external ref|The submission block includes the external reference.
field|proof thumbnail if any|The submission block can show an optional proof thumbnail under the owning Files/reveal rules.
field|submitted_at|The submission block includes the submitted-at time.
field|SLA timer|The submission block includes the SLA timer.
state|player pays the account shown at assignment|Explain that payment details are the assignment snapshot.
state|confirmed amount + customization presentation|Confirmed outcomes show the actual confirmed amount and customization presentation.
state|PNF/EXPIRED/FAILED|Resolution presentation distinguishes the named non-confirmed outcomes.
''')
unit('SRC071-U0034', '''
action|constants map yields them|Render only the action set supplied by the owning constants map; do not derive new actions from this inventory.
authority|server CAS is truth|The server's compare-and-swap check remains authoritative when an action races a state change.
''')
unit('SRC071-U0035', '''
action|Confirm exact|PAYMENT_SUBMITTED permits the exact-confirmation entry.
action|Confirm different amount|PAYMENT_SUBMITTED permits the different-amount confirmation entry.
action|Payment not found|PAYMENT_SUBMITTED permits the payment-not-found entry.
''')
unit('SRC071-U0036', '''
state|All other statuses: no actions|Outside the permitted submitted state, deposit details remain a read-only timeline.
''')
unit('SRC071-U0037', '''
field|shows amount|The exact-confirmation dialog restates the amount being confirmed.
field|player ref|The exact-confirmation dialog restates the permitted player reference.
field|method|The exact-confirmation dialog restates the method.
action|I verified this exact amount arrived in my account|Require explicit affirmation that this exact amount arrived in the agent account.
state|in-flight|Submitting enters the frontend/08 mutation state discipline; a clicked button is not payment success.
''')
unit('SRC071-U0038', '''
field|amount input (decimal-string field)|The different-amount input is decimal text; no binary floating point or fabricated financial calculation.
consequence|releases {R−C} back to Available|The downward review explains credit and released reservation using owner-authoritative consequences.
consequence|holds additional {C−R} from Available|The upward review explains credit, additional hold and current own availability using owner-authoritative consequences.
error|INSUFFICIENT_AVAILABLE_FLOAT|Render insufficient availability inline while preserving retry, exact, downward and PNF choices where still allowed.
error|cap-rejected increase|A cap refusal leaves the deposit actionable and its original reservation unchanged.
field|server limit/reset details|Show supplied limit and reset facts, rather than computing them in the UI.
action|never silently submit the smaller amount|Do not substitute a smaller confirmation after a refused increase.
action|direct the agent to support with evidence|If the higher amount was actually received, direct evidence to support instead of encouraging a false confirmation.
''')
unit('SRC071-U0039', '''
consequence|player will be notified; the reference stays recorded|The PNF confirmation explains notification and preservation of the reference.
field|optional note|The PNF note is optional.
action|confirm|Require confirmation of the PNF action.
action|link to Manual Deposit prefilled with related-deposit|After a terminal late-payment case, offer the source-authorized related manual-deposit entry; its grant/eligibility gates still apply.
''')
unit('SRC071-U0040', '''
error|409s auto-refresh the record|A conflict refetches current deposit truth; this is not permission to resubmit automatically.
state|expiry-while-open flips the screen live to EXPIRED|If expiry occurs while open, show the current expired state and retire stale available actions.
''')
unit('SRC071-U0042', '''
field|reference|Show the withdrawal reference.
field|status timeline|Show its status timeline.
field|amount|Show the authoritative withdrawal amount.
field|method|Show its payment method.
privacy|unmasked to the current assignee only|Only the current assignee receives the unmasked payout destination through audited reveal.
field|holder name + match guidance|Show holder name and the applicable matching guidance where tenant policy enforces it.
internal|assignment_version (internal; drives actions)|Carry assignment version for action correctness without exposing it as product copy.
field|redirect-count context|Show redirection context under the tenant handover policy.
field|live reasons|Use current live reasons in the reason picker.
field|versions|Retain each reason's supplied version for action correctness.
field|shown action|Show the resulting action supplied for each reason.
''')
unit('SRC071-U0044', '''
action|Start processing|AGENT_ASSIGNED exposes Start processing according to the owner state map.
action|Report issue|AGENT_ASSIGNED exposes Report issue through the reason picker.
consequence|resulting CANCEL/REDIRECT before submit|Show whether the selected reason cancels or redirects before submission.
''')
unit('SRC071-U0045', '''
action|Enter payout reference|PROCESSING exposes claim entry through the payout reference.
action|Report issue|PROCESSING also offers the mapped issue-report entry.
consequence|Have you already sent money for this withdrawal?|Before a destructive PROCESSING choice, ask whether money was already sent and direct a sent-money case to the payout reference.
action|I have NOT sent money|Require explicit no-money-sent affirmation to continue with cancellation or redirection.
''')
unit('SRC071-U0046', '''
state|PAYOUT_CLAIMED|Claimed-and-later views are read-only with finalization language as provided by the owner map.
state|FROZEN_FOR_REVIEW|Frozen agent detail is a generic locked card.
privacy|no investigation detail|The agent must not receive investigation detail beyond locked status.
''')
unit('SRC071-U0047', '''
field|payout reference input (mandatory; method-format hint)|Claim requires a payout reference and the method's format hint.
field|optional proof|Claim proof is optional under this source contract; the owning Files API still controls upload handling.
consequence|reference must be the real transaction ID|Tell the agent to use the real transaction ID and warn that duplicates are rejected.
error|EXTERNAL_REFERENCE_ALREADY_USED|A duplicate is a hard inline error with support guidance.
''')
unit('SRC071-U0048', '''
field|grouped by category|Group reasons by their supplied category.
field|label + resulting action chip|Each reason shows its label and resulting action.
error|REASON_CONFIGURATION_CHANGED|On this 409, refetch reason configuration and rerender it.
action|explicit re-confirmation|Require fresh review of the changed reason facts; never auto-resubmit.
''')

unit('SRC072-U0035', '''
field|ref|The shared frozen-case header contains its reference.
field|amount|The shared frozen-case header contains its amount.
field|agent|The shared frozen-case header contains its agent projection.
field|frozen age|The shared frozen-case header contains its frozen age.
field|attachments/notes mandatory|The frozen-exit evidence checklist requires attachments and notes.
field|reason text mandatory|A reason is mandatory for the exit request.
action|MFA step-up|Require the owning current MFA step-up before the maker submits.
state|pending card with payload summary|Show the pending approval card with its payload summary after submission.
role|different|A different authorized holder reviews the same case; the initiating holder cannot self-approve.
field|exact payload (hash-matched)|The checker reviews the exact bound payload; the private hash is not product copy.
action|approve/reject with reason|The checker can approve or reject with reason under the source permission gates.
authority|server CHECK is truth|The visible self-approval block supplements the authoritative server check.
''')
unit('SRC072-U0036', '''
action|withdrawals.resolve_frozen_paid|Verified PAID is a separate permission-gated exit.
field|staff-entered payout reference field|Collect the staff-entered payout reference.
error|duplicate-rejection warning|Warn that duplicate payout references are rejected.
consequence|credits agent float at provider finality|Explain that agent float is credited at provider finality, not at approval click.
''')
unit('SRC072-U0037', '''
action|Verified UNPAID|Verified UNPAID to Redirect is a separate source-defined exit; the abbreviated permission name is not expanded here.
consequence|reassigns to a new agent; all prior assignees excluded|Explain that redirection selects a new agent and excludes all prior assignees.
''')
unit('SRC072-U0038', '''
action|Verified UNPAID|Verified UNPAID to Cancel is the third separate source-defined exit; the abbreviated permission name is not expanded here.
consequence|returns funds to player after provider release|Explain that the return occurs after provider release.
action|No fourth action exists|The frozen case has exactly the three owner-defined exit flows, with no additional case action invented.
''')
unit('SRC072-U0040', '''
state|PAYMENT_SUBMITTED|Resolve-on-behalf is entered from Deposit Detail in the submitted state.
field|unavailable-agent context banner|Explain unavailable-agent context at entry.
field|evidence mandatory|On-behalf confirmation/customization requires evidence.
consequence|this debits the agent's float|Explain the debit and the requirement for evidence that the agent actually received the money.
role|maker/checker as §4 frame|Confirmation/customization uses the shared distinct-holder maker/checker flow.
role|single approver|PNF on behalf uses one approver under its exact permission.
field|evidence encouraged|PNF evidence is encouraged; do not silently turn this source wording into a mandatory field.
consequence|standard PNF consequence copy|PNF on behalf carries the ordinary payment-not-found consequences.
''')

unit('SRC073-U0029', '''
scope|existing Dashboard|Operational and commercial performance extend the existing dashboard; they do not create tenant operations or a billing implementation.
authority|domains/20 §8|Definitions belong to reporting domains/20, not frontend-created formulas.
field|definition|Each card or drill-down shows the metric definition.
field|source|Each card or drill-down identifies its source.
field|[from,to)|Show the interval or as-of basis explicitly.
field|currency|Show currency without silently mixing currencies.
field|filters|Show the metric's filters.
field|last successful data timestamp|Show the last successful source timestamp.
authority|server values only|Values are supplied by the server; the UI performs no revenue arithmetic.
''')
unit('SRC073-U0032', '''
field|Onboarded tenant count|Count production tenants whose recorded first-ever ACTIVE transition is at or before as-of, including later inactive tenants; do not infer this from current ACTIVE status.
field|active tenant count|Activity means at least one created player request during the interval.
field|request counts and requested amounts by creation|Requested metrics use creation time and remain separate from finality metrics.
field|finalized counts/confirmed amounts by finality|Finalized metrics use finality time and exclude provider-unfinalized exceptions from that total.
field|provider-unfinalized exceptions|Present the exceptional unfinalized amounts separately.
field|last activity and trends|Show supplied last-activity and trend data.
state|Manual deposits remain separate|Keep manual deposits separate from ordinary request metrics.
scope|Never label transaction volume as revenue|Do not relabel volume as revenue.
scope|sum different currencies|Do not sum currencies without an explicit owner-sourced FX policy.
''')
unit('SRC073-U0033', '''
field|Tenant last-activity changes|Show supplied last-activity changes as attention cues.
field|health indicators|Health indicators come from the existing Health Center.
field|anomalies using existing Health Center thresholds|Use owner thresholds for anomalies rather than a frontend risk score.
privacy|Link only permitted aggregate health|Attention links must remain within permitted aggregate health access.
state|not proof of churn|Inactivity is a review cue, not evidence of lost subscription.
action|No automatic suspension or message|The dashboard must not automatically suspend or message a tenant.
''')
unit('SRC073-U0034', '''
field|Billed fees by invoice issuance|Billed fees are tied to invoice issuance.
field|collected payments by posted receipt|Collections are tied to posted receipts, not invoices.
field|outstanding/overdue invoices as-of|Outstanding and overdue amounts have an as-of basis.
field|normalized recurring contract revenue (MRR)|MRR comes from normalized recurring contract revenue.
dependency|approved pricing and trusted billing/receipt/contract source|Commercial data requires the approved policy and trusted sources.
scope|Usage charges and one-time fees are excluded from MRR|Exclude nonrecurring and usage charges from MRR.
scope|Billed amounts are not cash collected|Keep billed amounts and collected cash distinct.
scope|agent float and payment volume are never revenue|Never treat float or transaction volume as revenue.
''')
unit('SRC073-U0035', '''
state|NOT_CONFIGURED|Show Not configured, no numeric value, and the missing-dependency explanation.
state|UNAVAILABLE|Show unavailable with diagnostic correlation when the source is unavailable.
state|STALE|Show the last known value visibly stale with its source timestamp.
state|AVAILABLE with a true zero|Render a supplied true zero as zero; do not confuse it with missing data.
scope|synthetic estimates|Do not invent estimates or infer commercial fees from payment volume.
action|link to the owning policy process|Configuration points to the policy owner; this dashboard is not a pricing editor.
''')
unit('SRC073-U0038', '''
scope|SANDBOX integrations are excluded|Exclude SANDBOX integrations even when a tenant also has production integrations.
state|unproven classifications show Unavailable with coverage|Missing proof of classification yields Unavailable with coverage rather than an assumed production count.
scope|ACTIVE alone|Current ACTIVE lifecycle status alone is neither onboarding history nor current activity.
''')

unit('SRC074-U0016', '''
field|method|The payment snapshot card shows the method.
field|account holder|The card shows the account holder.
privacy|account identifier (full|Show the full account identifier from this deposit's authorized snapshot so the player can pay it.
field|amount|Show the authoritative amount.
field|countdown timer|Keep the payment-window countdown prominent; it does not finalize a payment.
state|details won't change for this payment|Explain that these snapshot details stay fixed for this payment.
action|copy-buttons for identifier/amount|Provide copy actions for the snapshot identifier and amount under the owning safety rules.
action|I have paid|This CTA proceeds to transaction-ID entry; it is not financial confirmation.
''')
unit('SRC074-U0017', '''
field|mandatory reference input|Require the external transaction reference.
field|method format hints|Show the method's reference format hints.
field|optional proof upload|Proof is optional for this player submission; this does not imply staff/funding proof rules are identical.
validation|size/type client-checks|Client checks cover size/type while the server remains authoritative.
error|failures keep submission valid|An optional proof failure does not by itself invalidate payment-reference submission.
error|duplicate-reference rejection renders inline|Show duplicate reference guidance inline and stay on entry until expiry.
''')
unit('SRC074-U0018', '''
state|the agent is confirming your payment|Payment Submitted is a waiting state with this meaning.
field|elapsed indicator|Show elapsed waiting time.
state|no countdown|After submission stops expiry, replace the expiry countdown with the elapsed waiting presentation.
integration|polling tight|Use the owning active-wait polling guidance; do not invent an interval here.
''')
unit('SRC074-U0019', '''
field|credited amount|Confirmed displays the credited amount from the terminal projection.
field|requested {R} / credited {C}|Customized confirmation shows both requested and credited amounts.
field|method note|Include the method note associated with customization.
''')
unit('SRC074-U0025', '''
field|destination input|Collect a destination with method-specific format validation.
field|holder name field|Collect holder name.
validation|where tenant enforces|Show matching guidance when enforced by tenant policy, without inventing a policy default.
field|source prefill|Only use provider-supplied prefill through the named owner hook; no fabricated provider data.
''')
unit('SRC074-U0026', '''
field|full review|Restate the full destination before confirmation.
consequence|details cannot be changed after this step|Explain destination immutability and the consequence of wrong details.
action|explicit confirm|Require explicit destination confirmation before proceeding.
''')
unit('SRC074-U0027', '''
state|spinner|Provider Hold has a waiting presentation.
error|HOLD_FAILED|A failed hold leads to a dedicated balance/provider message class.
action|retry-new-request|Retry is a new business request, governed by a new session under domains/18; it is not replay of the consumed session.
''')
unit('SRC074-U0028', '''
state|finding an agent|Waiting Assignment uses calm agent-finding language.
state|your withdrawal is being processed|Processing uses generic processing language.
field|elapsed time|Show elapsed time in this progressive screen family.
privacy|FROZEN_FOR_REVIEW and RECOVERY_PENDING|Both internal states must look like the same generic Processing state to the player.
privacy|no investigation language ever|Do not expose investigation details through visible or accessible player copy.
''')
unit('SRC074-U0029', '''
state|paid confirmation|Only the authoritative confirmed projection produces paid confirmation.
privacy|destination masked echo|The terminal destination echo is masked.
''')
unit('SRC074-U0030', '''
authority|cancellable: true|Render Cancel only from the explicit cancellable projection, never inferred from status.
consequence|your balance will be released back to your account|The cancellation confirmation describes the intended balance release, not a completed release.
error|INVALID_STATE_TRANSITION|If processing wins the race, show the processing explanation.
error|LIMIT_EXCEEDED|A cancellation limit refusal shows the supplied reset time from window_ends_at.
error|FEATURE_DISABLED|Remove Cancel and refetch the projection when its feature is disabled.
state|pending → cancelled|Preserve the pending-to-cancelled sequence until authoritative completion.
field|player_cancelled|Use the player-cancellation copy key for player-initiated cancellation.
field|provider_cancelled|Use the provider-cancellation copy key for provider-initiated cancellation.
''')
unit('SRC074-U0031', '''
privacy|category-level|Cancellation reason copy must be player-safe and category-level.
consequence|destination-issue|A destination issue directs the player to a new withdrawal with corrected details.
consequence|system/agent-side|System/agent-side cancellation uses neutral could-not-complete language.
state|post-release finality|Only after provider release finality may the UI assure that funds were returned.
''')
unit('SRC074-U0033', '''
state|render current state screen directly (no step replay)|Reload and navigation/app-switch return look up current session state and render it directly.
field|server-held draft where the API persists them|Restore in-progress inputs only from an owner-persisted server draft; otherwise restart the step cleanly.
privacy|never from client storage|Do not restore sensitive iframe inputs from persistent browser storage.
state|terminal states are one-way|The iframe back action must preserve terminal finality.
authority|expired *session* with a live *transaction*|This paragraph's reference-lookup wording is overridden by its named trust owner domains/18: expired session status needs a fresh session or the tenant UI, never ref-only public polling.
''')
