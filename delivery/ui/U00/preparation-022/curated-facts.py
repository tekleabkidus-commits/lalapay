"""Individually authored addendum facts, each anchored to frozen frontend03 text."""
FACTS={}
def unit(identity,rows):FACTS[identity]=[dict(zip(('facet','anchor','requirement'),row.split('|',2))) for row in rows.strip().splitlines()]
unit('SRC072-U0042','''
component|design-system dangerous-dialog|Staff dangerous actions use the shared dangerous-dialog component.
consent|type-to-confirm on the most severe: block, reversal, emergency|The named severe action classes require typed confirmation in addition to their owner-defined guards.
audit|every mutation shows the audit note|Every mutation displays the audit notice; a local notice is not an emitted audit fact.
collection|all lists virtualize + server-filter|Staff lists use virtualization and server filtering; a client fixture does not establish server query integration.
money|shared decimal renderer|Every money figure uses the common decimal-string renderer with no client financial truth calculation.
privacy|masked-by-default everywhere with audited reveal components|Sensitive information is masked by default; reveal uses the separately authorized audited component.
''')
unit('SRC072-U0044','''
required-test|every action node × permission present/absent|Generate the render matrix from the security staff catalog for each action with permission present and absent.
required-test|self-approval block and hash-drift rejection|Dual-flow end-to-end scenarios must reject self-approval and changed sealed payloads.
required-test|freeze-queue exit trio journeys|Exercise the three frozen financial resolution journeys under their distinct owner semantics.
required-test|on-behalf journeys|Exercise the separate confirm/custom and PNF on-behalf journeys.
required-test|emergency-control frozen-exemption copy assertion|Verify emergency-control copy preserves the source-defined exemption for existing frozen-review resolution.
required-test|reason-page protected-row lock tests|Verify protected reason rows stay locked.
required-test|reports basis-label presence scan|Check that reports show their basis labels.
acceptance|zero staff mutation reachable without its catalog permission|Route-by-permission audit must establish that every reachable staff mutation has its canonical permission; rendering alone is insufficient.
acceptance|consequence copy matches domain-doc semantics|Each dialog's consequences must match the domain owner using linked fixtures; this row states required validation, not executed evidence.
''')
unit('SRC072-U0048','''
field|persisted historical timezone and UTC boundaries|Statement screens show the saved historical timezone and UTC window, never derive an old day from today's timezone.
state|OPEN/Closing data is provisional|Show OPEN, CLOSING and FINAL distinctly; previews from OPEN/CLOSING remain provisional.
field|revision, publication timestamp and download action|Display the supplied revision and publication time with the authorized artifact download.
uncertainty|Still closing|If completeness is uncertain, show Still closing and link the support or operations case.
prohibition|do not offer “force final.”|No user action or elapsed interval may bypass proof of statement completeness.
artifact|saved canonical rows and totals|FINAL renders the saved canonical artifact content rather than new live query totals.
pagination|Pagination and exports pin one revision|Pagination and exports remain bound to one immutable revision.
correction|new revision with supersedes link and durable notice|Publish corrections as new revisions with supersedes linkage and durable notices.
history|retain and label the old revision|Keep the previous revision accessible and labeled rather than overwrite it.
authority|with evidence, reason and audit|Manual staff correction follows api05 section9.1: reports.statements.correct, MFA, idempotency and independent dual approval to recapture corrected authoritative records; api02 owns publication semantics.
money|never execute a second wallet operation|Reporting correction does not repeat or introduce a wallet operation.
''')
unit('SRC072-U0049','''
fixture|five requests ×2,000, four completed, one cancelled|Retain the exact source five-withdrawal fixture values; they are specified expectations, not computed client money or live test evidence.
basis|requested 10,000 if viewing creation-based requests|The creation-based demand view counts requested10,000 for the fixture's five requests.
basis|confirmed 8,000 and cancelled 2,000|The finality view counts confirmed8,000 and cancelled2,000 only when those terminal events belong to its selected window.
time|request and completion days need not match|Request-creation day and terminal-event day are separate bases; api02 statement requested totals also use its finality-selected rows.
field|provider-unfinalized agent credits have their own field and label|Exceptional provider-unfinalized agent credits remain a separately labeled subset and must not be labeled wallet-finalized.
zero|valid empty artifact and zero-valued totals|A fully verified zero-activity FINAL day has a valid empty artifact and zero totals.
unavailable|“not available” is different from zero|Unavailable or incomplete data cannot be rendered as confirmed zero activity.
''')
unit('SRC072-U0050','''
limit|consumption event/day from `domains/24`|Limit editing and rejection displays name the owner-defined event and stored consumption day.
limit|effective policy and server reset window|Show effective policy and the authoritative reset window; do not invent a browser clock reset.
time|Daily assignment counters are not request-creation counters|Assignment consumption is attributed to its own event, not to request creation.
failure|unsuccessful 2,000→2,500 cross-day increase leaves the request unchanged|A rejected cross-day increase leaves the submitted request, original exposure/assignment and prior consumption unchanged, with no accepted new-day delta.
guidance|normal evidence and resolution path|Guide staff to the authorized evidence and resolution workflow after cap rejection.
truth|never advise an agent to enter a false received amount|No copy may suggest misreporting received money to bypass a cap.
''')
unit('SRC072-U0052','''
navigation|routes `/debt-writeoffs` and `/debt-writeoffs/{ref}`|Provide tenant debt write-off list/detail routes under domains30; page routes are not proof of API implementation.
permission|Read permission `debt_writeoffs.view`|Read access requires the exact view permission and separately authorized sensitive evidence access.
permission|proposal/notes `debt_writeoffs.propose`|Case proposals and appended notes require the propose permission.
permission|submission as first approver additionally `debt_writeoffs.approve`|A submitting first approver holds propose plus approve; the independent checker holds approve and is a distinct person, not a mandatory third actor.
policy|`debt_writeoffs.policy.manage` with two distinct authorized holders|Policy configuration uses its dedicated permission, fresh MFA and mandatory independent approval under the security owner.
enablement|loss-bearing party and authority are explicitly approved|Keep write-off creation/execution disabled until the effective policy has explicit loss-bearing authority; selecting another party alone cannot give its consent.
read-only|page may show existing cases while creation/execution are disabled|Existing authorized cases remain readable while the missing-policy explanation accompanies disabled creation/execution.
''')
unit('SRC072-U0053','''
field|original obligation/entry, agent, original amount, full remaining amount, age|Show the original obligation and entry, agent, supplied original/full remaining amount and age.
evidence|recovery efforts and immutable evidence links|Show recovery efforts and immutable evidence links through the authorized evidence contract.
field|policy version/loss bearer, maker/checker identities and timeline|Show sealed policy version/loss bearer, approver identities and timeline.
state|OPEN editing|OPEN permits gathering evidence and editing before submission under the owner map.
state|APPROVAL_PENDING submitted evidence|APPROVAL_PENDING represents sealed submitted evidence; new notes cannot edit the sealed payload.
state|APPROVED awaiting or retrying execution|APPROVED may await or retry execution with current owner guards; previous approval alone cannot override them.
state|EXECUTED terminal|EXECUTED is terminal, with original history preserved.
state|REJECTED/WITHDRAWN/SUPERSEDED with reasons|Show the three named nonexecuted terminal outcomes with their reasons.
amount|No partial amount input|Do not expose partial write-off amount entry; the domain derives the immutable full obligation amount.
dispute|Mark receipt disputed|For a mistaken RECORDED recovery, offer only the separately authorized dispute annotation with debt_writeoffs.record_recovery, fresh MFA and current projection version; api05 explicitly requires no new dual approval to flag evidence disputed.
contract|`POST /backoffice/v1/debt-recoveries/{ref}/disputes`|The exact owner route accepts version, reason and evidence with Idempotency-Key; this fact records the contract and does not bind or execute it.
dispute|original receipt remains RECORDED|A dispute preserves original RECORDED status and immutable receipt fields.
projection|live verification badge becomes DISPUTED|The current verification badge becomes DISPUTED and excludes that amount from verified-recovery totals.
history|Preserve the receipt and linked immutable dispute evidence|Retain the original receipt, linked immutable dispute evidence and prior published artifacts.
prohibition|Receipt replacement, restoring verified status and dispute-resolution actions remain disabled|Keep replacement, restoration and resolution disabled pending explicit policy; notes/evidence may be appended through their own permission.
prohibition|no resolve button or second recovery amount|Do not show a dispute resolve button or create a second recovery amount.
approval|rechecks the exact payload and current obligation version|Independent approval rechecks the exact sealed payload and current obligation version.
race|makes an old proposal inapplicable, not a write-off success|If recovery already satisfied the obligation, supersede the old proposal; do not report write-off success.
''')
unit('SRC072-U0054','''
consequence|This does not pay the debt, add float, or restore the agent's access.|Explain first that write-off records the full amount under its approved policy without paying debt, adding float or restoring access.
measure|Written-off and recovered badges/amounts are distinct|Keep written-off and recovered statuses and supplied amounts separate.
guard|If AVAILABLE now covers the debt, write-off is refused|Refuse write-off when existing AVAILABLE can fully recover the obligation; owner execution establishes this, not UI arithmetic.
evaluator|`ledger.reverse` with MFA|Authorized staff with ledger.reverse and fresh MFA may request the existing outstanding-obligation evaluator, then refresh the case.
evaluator|full oldest-first recovery without a fabricated top-up|Evaluation uses existing AVAILABLE and full oldest-first recovery, with no arbitrary obligation selector, amount or fabricated credit.
lifecycle|release-risk-freeze action remains separate|Risk-freeze release remains a separate authorized operation checking all obligations and facts.
recovery|separately approved recovery policy, full amount, evidence and dual approval|Later external recovery recording requires its separate approved policy, full amount, genuine receipt evidence, debt_writeoffs.record_recovery and distinct dual approval.
enablement|show escalation guidance and keep the financial action disabled|When recovery policy is missing, keep recording disabled and offer the source-defined escalation/evidence path.
prohibition|not present it as a top-up or a reopening of the old obligation|External recovery recording is neither a float top-up nor reopening the written-off obligation.
''')
unit('SRC072-U0055','''
example|10,000-birr obligation|The source10,000-birr example is conditional on an approved loss policy and independent review; it does not assign an actual loss bearer.
history|Original ledger history remains visible and unchanged|The original ledger history remains visible and unchanged after write-off.
lifecycle|balance and restrictions do not change automatically|Write-off does not automatically change float balances or release lifecycle restrictions.
''')
unit('SRC072-U0057','''
navigation|`/float/transfers[/{ref}]` with `float_transfers.view`|Tenant staff transfer list/detail requires float_transfers.view; the source page route grants no mutation authority.
query|time, parent/child, kind/status and shared FT reference|Filter own-tenant transfers by the named time, parties, kind/status and shared reference dimensions.
field|both balanced ledger legs, gross movement, recipient recovery|Authorized staff see both supplied ledger legs, gross movement and separate recipient recovery.
history|actor/relationship snapshot|Show the actor and relationship snapshot that authorized the historical transfer.
measure|excluded from tenant top-up totals and revenue|Transfer is internal movement and is excluded from external top-up and revenue totals; any separate legitimate recovery stays separately reported.
''')
unit('SRC072-U0058','''
permission|`float_transfers.correct` requires evidence, reason, MFA and independent approval|Full staff correction requires its exact permission, evidence, reason, fresh MFA and distinct maker/checker approval.
amount|Full original amount only|Correction uses the original full amount, tenant and currency derived by the owner, with no editable partial amount.
direction|original recipient to original sender|The correction countertransfer swaps the original recipient/sender using the original relationship snapshot; it grants no arbitrary reverse or sibling funding.
history|linking both receipts without modifying the original POSTED record|Link original and correction receipts while leaving original POSTED history immutable.
preview|availability and recovery consequences|Show the owner-supplied availability and possible recipient-recovery consequences; changed account/obligation impact requires fresh approval.
guard|Insufficient original-recipient AVAILABLE refuses execution|Insufficient original-recipient AVAILABLE refuses correction without either balance moving; domains31 also requires no source outstanding obligation and current execution guards.
retry|reviewable/retryable/withdrawable under the owner|Blocked approved cases remain reviewable, retryable or withdrawable under their owner; rejection remains through the existing inbox.
prohibition|Never offer generic reversal of a single leg|No generic reversal of one transfer leg is allowed.
prohibition|correction-of-correction or partial correction|No correction-of-correction or partial correction is available.
approval|general dual-approval inbox supplies approve/reject|Use the existing dual-approval inbox for approve/reject, with no separate bypass button.
emergency|Tenant/platform financial stops and a stop on either party gate correction execution|Applicable tenant/platform or either-party stops block correction posting; provider payment dimensions do not incidentally apply to an internal transfer.
retry|visible and retryable after the stop lifts|An approved case remains visible and can retry after the applicable stop lifts with all execution guards rechecked.
policy|distinct `TRANSFER_POLICY_APPROVE`|Risk-frozen-recipient opt-in is a distinct policy approval action; ordinary transfer policy edits do not grant this exception or agent allowance.
permission|`settings.features.edit` and a checker also holding `agents.risk_freeze`|The risk-recipient policy maker/checker use settings.features.edit with MFA, and the distinct checker also holds agents.risk_freeze.
''')
unit('SRC072-U0059','''
required-test|write-off policy absent, self-approval denial|Validate absent-policy blocking and distinct-person approval for write-off.
required-test|full recovery vs write-off race|Validate both outcomes of full recovery racing write-off without duplicate resolution.
required-test|retry/withdraw/reject|Validate permitted retry, withdrawal and rejection under current owner guards.
required-test|later recovery policy gate, no auto-unblock|Validate later external-recovery policy gating and absence of automatic access restoration.
required-test|transfer full correction, insufficient recipient, duplicate checker|Validate full correction, insufficient original-recipient funds and duplicate checker attempts.
required-test|permissions and invariant/statement links|Validate permissions, transfer invariants and statement links.
required-test|corrections retain old statement revisions|Validate preservation of old statement revisions when corrections publish replacements.
evidence|required validation scenarios, not executed test results|These source scenarios remain unexecuted requirements here; named facts and existing local examples do not close them.
''')
