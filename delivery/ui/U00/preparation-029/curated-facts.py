"""Authored transfer, limit and statement obligations; source inventory only."""
FACTS={}
def unit(identity,rows):FACTS[identity]=[dict(zip(('facet','anchor','requirement'),row.split('|',2))) for row in rows.strip().splitlines()]
unit('SRC071-U0065','''
owner|Owner: `domains/31`, Flow 25; API `api/04`|Domain31 owns transfer semantics and Flow25 owns atomic posting; api04/catalog and backend03 own actual bindings, not this inventory.
direction|parent-to-direct-child movement|Normal transfer is current parent to direct child within one tenant/currency and distinct accounts; hierarchy grants no standing access, guarantee or debt liability.
feature|`parent_subagent_transfers` is effective|The effective feature requires SaaS boundary, tenant setting and explicit agent allowance with the approved policy; cached visibility does not authorize execution.
permission|`agent_float.transfer_to_child`|The canonical agent allowance/permission and current MFA gate this specific operation, without granting staff funding, child-initiated or sibling transfers.
lifecycle|lifecycle, hierarchy, emergency|Sender must be ACTIVE with no OUTSTANDING obligation or independent block; recipient ACTIVE or explicitly approved risk-frozen exception only. Reparenting and either party's applicable stop invalidate normal execution.
limits|configured limit checks|Positive string min/max/daily amount and integer daily count are explicit owner configuration, with dedicated transfer consumption at successful execution; no monetary defaults or assignment-cap reuse.
default|Feature default is OFF|Keep transfer initiation disabled/absent until effective opt-in; existing posted receipts remain readable and authorized staff correction follows its distinct gates after OFF.
configuration|mandatory transfer limits are unconfigured|Do not expose an enabled form when required transfer policy limits are absent. Ordinary policy change alone cannot approve the risk-recipient exception, which requires its separate mandatory dual/MFA approval.
''')
unit('SRC071-U0066','''
recipient|server-supplied eligible direct child|Choose from the authenticated server's eligible direct-child projection with enough permitted identity to disambiguate; arbitrary account IDs do not authorize a transfer.
input|amount and optional note|Preserve exact currency-scale amount strings and optional note. Existing transfer intent money/counterparty are immutable; changed inputs require withdrawal and a new intent.
preview|server preview showing the parent's debit and resulting own availability|Render supplied parent debit and own AVAILABLE before/after; preview reserves no float and book balance alone is not spendable eligibility.
gross|recipient gross credit|Label the supplied recipient credit as gross, not promised spendable net funds; the browser performs no debit/credit/availability arithmetic.
warning|safe warning when recovery may consume incoming credit|Display the safe owner-provided recovery warning when applicable and require explicit acknowledgement before confirmation.
privacy|never reveals the child's exact debt, recovery amount or resulting balances|Keep exact child debt/recovery/net balances out of parent preview/history/notifications/errors; only the recipient and authorized staff receive detailed consequences.
mfa|MFA step-up and explicit confirmation|Confirmation requires current session-bound MFA, explicit consent to the reviewed material facts and acknowledgement of any present warning; same unchanged MFA/network intent retains its key.
binding|Private server-side impact versions/hash bind the full evaluation|The private binding covers actor/accounts/obligations/relationship/policy/amount and warning evaluation. Client-supplied flags or displayed fields cannot substitute for server verification.
token|preview/version tokens are carried unchanged|Carry the supplied opaque preview/version material unchanged in its ratified DTO; frontend/domain detail versus api04's compact resource_version/payload_hash shape requires owner binding, not an invented preview endpoint.
stale|Changed impact requires refresh and a new explicit confirmation|Changed impact refuses the commit, refreshes the preview and clears consent without disclosing private debt in errors. A definitive rejected attempt uses a fresh request key while retaining the owned transfer reference.
risk-policy|risk-frozen recipient is allowed only under the owner's explicit opt-in rule|Default risk-frozen-recipient policy is false; the approved exception permits incoming recovery but never releases the recipient's lifecycle restriction.
''')
unit('SRC071-U0067','''
example|parent 30,000 birr, child 2,000; transfer 5,000|The no-obligation example specifies one atomic5000out/in pair and own results25000/7000; it is expected source data, not client-calculated or executed evidence.
own-scope|Each party sees its own resulting balance|Each party receives only its own resulting account balance; the numerical example does not authorize parent access to the child balance.
recovery|gross credit 5,000 may be followed by recovery in the same commit|For an explicitly permitted risk-frozen recipient, full eligible recovery may accompany gross credit in the same transaction; the transfer pair remains distinct from legitimate recovery entries.
visibility|only the recipient and authorized staff see exact recovery|Parent sees gross amount and safe recovery flag; recipient/staff can see exact recovery and resulting child availability under their scope.
copy|Never label the gross credit “5,000 ready to spend”|Do not label gross transferred money as available to spend without the recipient's own authoritative net result; credit notifications likewise use committed permitted values.
''')
unit('SRC071-U0068','''
normal-state|`DRAFT → POSTED`|Normal DRAFT moves no funds and holds none; successful atomic execution posts both legs and any required recovery before POSTED is rendered.
terminal|`WITHDRAWN`/`REJECTED` before posting|Owned normal drafts may be withdrawn/rejected before posting; terminal pre-post outcomes contain no ledger entries or partial debt.
guard|ordinary guard failures leave DRAFT actionable|Ordinary failed confirmation leaves the draft usable, with source error guidance and a new reviewed attempt after a definitive rejection; it is not an automatic terminal REJECTED transfer.
correction-state|correction approval states from the owner map|Correction-only APPROVAL_PENDING/APPROVED and terminal SUPERSEDED states follow domain31's map. Normal agent transfer does not acquire a invented maker/checker intermediate state.
uncertainty|“checking result”|An uncertain network outcome displays checking result and resolves the existing intent/receipt; it never asserts rollback, failure or POSTED without authoritative evidence.
retry|original key|Retry only the same unchanged uncertain intent with its original key, distinguishing it from a definitively rejected/reviewed attempt. Permanent creator-bound identity survives request-cache expiry and credential rotation.
no-optimism|No optimistic balance changes, offline queue|Do not update balances optimistically, queue offline transfers, or submit a second transfer to undo uncertain delivery.
receipt|shared `FT-…` reference, time, gross amount, direction, masked counterparty|The posted receipt displays shared reference/time/gross/direction and safely scoped counterparty data as received; no extra sensitive navigation or title data.
leg|viewer's own ledger leg|Each agent sees its own leg and own account outcome. The reference cannot be used to inspect the other party's full ledger or another child's data.
recovery-view|Parent receipts use the safe recovery flag|Parent receipts retain safe recovery context; recipient receipts may display their own exact recovery/net result. Both legs and detailed recipient consequences together require authorized staff.
immutability|Neither party can edit or cancel a posted transfer|POSTED is permanent, with no agent edit/cancel/partial reversal or parent acting as child to retrieve funds.
correction|correction is an authorized staff process|Only a full, evidence/reason-bound, distinct maker/checker/MFA staff correction against the original transfer is allowed, with a new linked FT reference; original remains POSTED and correction-of-correction is unsupported.
correction-failure|can fail for insufficient recipient availability|Correction rechecks full source AVAILABLE and zero outstanding debt plus applicable emergency/financial-write guards; insufficient resources move nothing and leave APPROVED retryable/withdrawable/rejectable, with no partial clawback or automatic debt.
''')
unit('SRC071-U0070','''
basis|per-limit basis table|Render each limit's actual owner-defined consumption/release basis; daily amount, count, concurrency and transfer allowances are separate measures.
history|which event consumed the allowance in history|Show the consumption event and its persisted historical settings/time window; current tenant timezone cannot rewrite previous day labels or headroom.
assignment|created Monday 23:58 and assigned Tuesday 00:03|The named cross-midnight request consumes Tuesday's assignment allowance, not Monday's creation allowance; timestamps/cap day are server-admitted facts.
redirect|prior count consumption remains recorded|Reassignment consumes the new agent's assignment day while prior count remains recorded; amount releases use the original consumption window under the per-limit table.
delta|adds only 500 to Tuesday's upward-delta allowance|A2000Monday assignment increased to2500Tuesday consumes only the500upward delta on Tuesday, with the original amount on its original day; render supplied amounts without browser subtraction.
atomic-refusal|no amount, exposure, hold or cap consumption is partly changed|A refused increase changes none of the amount/exposure/hold/cap financial state and causes no provider call; the supplied current record stays actionable under its owner.
honesty|must not understate actual receipt to bypass the cap|Cap guidance must not invite a lower false received amount or another command that bypasses the binding cap; actual cash is reported honestly through the authorized resolution path.
''')
unit('SRC071-U0071','''
states|**Open**, **Closing**, and **Final**|Render server OPEN/CLOSING/FINAL distinctions; closed compatibility is true only for a published FINAL revision, never from elapsed browser time.
closing-copy|The day has ended; we are checking that all entries are included.|Use the specified Closing meaning and safe server status reason while capture/verification/publication remain pending; an ended day alone is not complete evidence.
no-countdown|No guaranteed completion countdown|Do not promise publication by a grace timer or countdown. Failure/missing history/capture incompleteness stays CLOSING or unavailable as supplied.
window|persisted timezone/window|Show the stored historical timezone/window and its supplied basis, including historical changes/DST; never reinterpret old statements with today's settings.
identity|revision and publication time|Display supplied revision/publication identity and provisional versus final context. A correction pending against an existing FINAL leaves that published revision available.
pagination|final downloads pin one revision across all pages|Pages/downloads remain bound to one scope/day/revision/capture; publication of a newer revision cannot silently mix rows into an existing traversal.
notice|corrected final statement shows its notice/reason|Show safe correction notice/reason and superseded revision with durable owner discovery; optional realtime notifications are not the only correction path.
history|access to both versions|Preserve access to both immutable retained revisions and their source trace; corrections describe evidence and do not instruct a wallet credit/debit or client money adjustment.
no-swap|never replace already displayed rows beneath the user without notice|Present a clear new-revision notice before replacing the displayed artifact; no silent refresh can rewrite an immutable selected revision.
zero|An empty FINAL day says “No activity”|A verified empty FINAL day shows No activity and supplied zero counts/string amounts with valid complete artifact identity, not unavailable.
unavailable|missing/failed statement says unavailable or Closing|Missing or failed coverage is unavailable/CLOSING per the server, never zero. Absent complete preview uses empty rows plus unavailable flags and null totals/digest, not a fabricated empty FINAL.
binding|`api/02 §8`, `domains/20`|Api02 supplies provider-lineage daily statement semantics and excludes agent-float transfers; the agent's own account statement needs its own authenticated route/DTO/scope mapping. Do not bind the agent portal to provider endpoints or conflate player finality totals with own-account ledger statements.
''')
unit('SRC071-U0072','''
required-test|transfer duplicate click, stale preview|Exercise duplicate clicks/uncertainty/permanent replay and changed-impact preview/consent refusal; no duplicate leg or partial result may arise.
required-test|parent-child change, feature OFF, blocked sender|Cover hierarchy change, feature revoke and blocked/indebted sender after preview, including authorized history and separate correction semantics after feature OFF.
required-test|permitted debt recipient|Exercise explicitly opted-in risk recipient with safe parent warning, acknowledgement and recipient-only exact recovery/net outcome; default refusal and changed recovery also remain required.
required-test|insufficient available float|Cover book-balance versus AVAILABLE and concurrent amount/count headroom refusal with atomic no-effect outcomes and no automatic debt.
required-test|both receipt parties, correction linkage|Verify both own-party receipts, safe parent/private recipient split, immutable original and exactly one full linked correction with source approval/evidence/availability guards.
required-test|no cross-child ledger access|Check foreign/cross-child/tenant/currency/creator references fail safely and parent hierarchy conveys no other ledger entitlement.
required-test|statement all three states, correction notice, pinned pagination and true zero day|Exercise OPEN/CLOSING/FINAL, correction pending/new revision notice, immutable pinned pages and a verified zero day distinct from unavailable/incomplete coverage.
required-test|cross-midnight delta refusal|Run cross-midnight assignment and upward-delta day attribution, refusal with no partial financial changes and honest amount guidance.
evidence|not evidence of tests executed by this documentation release|These are required future software scenarios with actual auth/Files/financial/runtime contracts; this source reconciliation and existing local examples do not establish their execution or stage acceptance.
''')
