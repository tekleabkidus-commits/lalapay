"""Authored work breakdown for E13-E18; no application code is generated."""
import json
from pathlib import Path

def lines(value):
    return [x.strip() for x in value.strip().split('\n') if x.strip()]

def task(id, title, summary, sources, deps, deliverables, steps, tests, handoff, boundary):
    return dict(id=id, title=title, summary=summary, sources=sources.split(), dependencies=deps.split(),
                deliverables=lines(deliverables), steps=lines(steps), tests=lines(tests),
                ui_handoff=lines(handoff), boundary=boundary)

def stage(id,title,objective,deps,sources,risks,gates,substages):
    return dict(id=id,title=title,objective=objective,dependencies=deps.split(),sources=sources.split(),
                risks=lines(risks),gates=lines(gates),substages=substages)

stages=[]
stages.append(stage('E13','Fraud, risk and governed debt resolution',
 'Deliver evidence-based risk operations and the separately governed write-off/recovery workflows without granting the risk system financial authority.',
 'E8 E12','domains/15 domains/30 domains/06 security/05 security/13 database/09 operations/10 api/05',
 '''False positives can harm legitimate agents; preserve baseline, evidence and review history.
An approval made against obsolete policy, changed evidence or revoked authority must not execute.
Write-off and external recovery can be falsely presented as a float posting; keep their accounting bases distinct.''',
 '''Fraud consequences use only the documented Agents API and allowed lifecycle outcomes.
DEC-025 loss allocation and recovery consent remain open; both execution policies default disabled.
Partial collection and dispute-resolution replacement mechanics remain disabled until separately specified.''',[
 task('E13.01','Signal catalog and versioned evaluation','Implement every documented fraud signal family with reproducible source windows and false-positive controls.',
 'domains/15 domains/08 domains/09 domains/14 database/09 backend/06','E8 E12',
 '''Signal registry mapped to every row of domains/15 §3.
Versioned tenant rule configurations and SaaS templates.
Append-only signal evidence with source identifiers, windows and configuration versions.
Scheduled and event-triggered evaluators with lag and error metrics.''',
 '''Inventory the entire source signal table, including duplicate references, customization, manual activity, concentration, circular flow and staff behavior.
For each signal record calculation, input owner, threshold basis, minimum sample, severity and permitted target.
Read immutable payment/reason snapshots and explicit read models; preserve manual and routed source separation.
Use bounded tenant-scoped jobs with idempotent evaluation identity and recorded window boundaries.
Store supporting evidence and the exact rule version so a reviewer can reproduce the result.
Account for provider outage and low-volume false positives before flags become actionable.
Instrument coverage gaps and delayed evaluators; absence of data must not look like a clean risk score.''',
 '''A seeded example triggers each catalog signal at the expected threshold.
A low-sample or documented legitimate-use counterexample does not automatically punish the agent.
Replaying the same evaluation produces no duplicate effective signal.
Changing current configuration does not rewrite historical signal evidence.
Foreign-tenant inputs cannot be read or attached by tenant evaluators.''',
 '''Expose safe evidence summaries, rule/window versions, severity and as-of time to U13.
Expose unavailable or stale computation explicitly instead of a zero-risk badge.''',
 'Signal computation does not post money, edit transactions or silently change lifecycle state.'),
 task('E13.02','Risk cases and governed consequences','Build assignment, evidence review and case decisions while preserving the narrow automatic-action boundary.',
 'domains/15 domains/02 security/05 api/05 domains/21','E13.01',
 '''Tenant-scoped case commands and queries.
Append-only notes, evidence links, reviewer assignments and state history.
Explicit integration with authorized Agents lifecycle operations.
Audited SaaS cross-tenant analytic queries with flag-only output.''',
 '''Translate the owner case transition table into validated commands; keep these states separate from generic dual-approval states.
Authorize every assignment, evidence access, decision and consequence independently.
Version case mutations and reject stale decisions rather than overwriting another review.
Implement false-positive dismissal with retained reasons and original signal evidence.
Call the documented Agents authority for permitted BLOCKED/RISK_FROZEN consequences; record correlation and the resulting operation.
Keep cross-tenant clustering behind audited SaaSContext and flag-only behavior.
Expose queue ageing and action failure as operational work rather than fabricating successful enforcement.''',
 '''Unauthorized staff cannot assign or decide a case through direct API calls.
Two simultaneous decisions cannot erase the losing review.
Dismissal retains the original evidence and reason history.
Fraud cannot suspend, activate or financially adjust an agent through an invented consequence.
Cross-tenant analytics produces no tenant-visible foreign evidence or automatic punishment.''',
 '''Provide case list filters, detail timeline, evidence permissions and allowed actions for U13.
Distinguish risk decision success from a pending or failed downstream lifecycle operation.''',
 'Do not equate a risk case decision with a dual approval or a financial correction.'),
 task('E13.03','Debt policy and write-off case preparation','Model effective loss-policy versions and full-obligation proposals with sealed evidence.',
 'domains/30 domains/06 database/02 database/03 security/13 api/05','E13.02 E3',
 '''Debt policy versions with approved party consent and disabled defaults.
Full-amount write-off case schema and active-case uniqueness.
Case create/submit/reject/withdraw commands with sealed payload hashes.
Evidence and policy version validation shared with execution.''',
 '''Use the exact debt policy and case fields from database/02 and domains/30; do not create another feature-catalog key.
Require effective policy evidence for the specified loss-bearing party, including that party's authorized consent.
Create cases only for an eligible same-tenant obligation with exact original linkage and currency.
Seal full amount, reason, evidence hashes, policy version and allocation at submission.
Keep material payload changes out of submitted cases; use withdrawal/reproposal with historical links.
Use the generic dual-control mechanism with two distinct authorized people, current MFA and the exact payload.
Retain retired policies, denied proposals and observations; alert on ageing even while policy approval is missing.''',
 '''No policy, unconsented third-party liability or retired policy prevents execution eligibility.
Partial, zero, excess, wrong-currency and foreign-tenant proposals fail.
Two concurrent active cases for the same obligation cannot both be created.
Editing evidence after sealing invalidates authority instead of changing approved meaning.
Maker-as-checker and permissions revoked after approval are rejected.''',
 '''U13 receives policy-disabled explanations, full obligation basis, evidence status and case actions.
No agent-facing write-off approval screen is introduced.''',
 'A policy description in this playbook is not consent, loss allocation or activation approval.'),
 task('E13.04','Atomic write-off execution and recovery races','Resolve an eligible full obligation as written off without a ledger entry or lifecycle release.',
 'domains/30 domains/06 backend/04 qa/05 qa/06 api/05','E13.03',
 '''One execution command using FloatLedger-owned obligation mutation primitives.
Atomic case, obligation, approval, audit and outbox outcome.
Permanent replay and active-case supersession behavior.
Write-off versus credit/recovery concurrency harness.''',
 '''Acquire tenant reporting admission and account serialization before obligation, case and approval locks in canonical order.
Revalidate policy effectiveness, payload, current permissions, MFA and distinct approvers at execution.
Refuse write-off if AVAILABLE can now recover the full obligation; route staff to explicit Flow-23 evaluation.
Atomically mark the outstanding obligation WRITTEN_OFF and consume its approval with the case outcome.
Leave posted reversal linkage null and all float numbers unchanged; emit only documented case/obligation evidence.
If recovery won first, supersede the proposal and invalidate unused approval without another financial effect.
On uncertain outcomes, reread the permanent case identity and committed state before retrying.''',
 '''A full 10,000-birr write-off changes no ledger row or float number.
Recovery-first and write-off-first schedules each produce one coherent obligation outcome.
Duplicate execution after cache expiry cannot write off or recover twice.
Crash at each write rolls back or commits the entire outcome and evidence together.
The agent remains frozen and unrelated restrictions remain present.
An older written-off obligation does not prevent eligible recovery of newer outstanding obligations.''',
 '''Return authoritative resolution state and an explicit no-float-change explanation to U13/U3.
Display superseded cases and the operation that won the race.''',
 'No fabricated top-up, balancing adjustment, automatic unblock or reporting-owned source mutation.'),
 task('E13.05','Later external recovery, disputes and debt reporting facts','Record a separately approved full external receipt and immutable dispute facts without reopening the obligation.',
 'domains/30 backend/04 api/05 domains/20 domains/26 domains/17','E13.04',
 '''Policy-gated external recovery proposal/approval/record commands.
Permanent receipt identity and normalized external-reference deduplication.
Immutable dispute evidence and current verification projection.
Separate report events for gross write-off, verified recovery and net unrecovered loss.''',
 '''Require approved full-recovery policy, actual receipt evidence and the authorized recipient's identity.
Seal original case, full amount/currency, policy, receipt date, external scope/token and clean evidence hashes.
Record one receipt under tenant admission and canonical account/obligation/case/recovery/approval locking.
Keep the obligation WRITTEN_OFF and agent float unchanged; later normal credits retain their usual meaning.
Treat partial receipts as observations and escalations while structured partial recovery stays disabled.
Implement dispute append with current version, fresh authorization/MFA and durable replay backstop.
Preserve original RECORDED receipt while its verification projection becomes DISPUTED; publish correction candidates through report source events.
Leave receipt replacement or restoration of verified status disabled pending an explicit policy contract.''',
 '''One verified full external receipt is recognized once after duplicate requests and cache expiry.
A later float credit does not become external recovery of written-off debt.
Partial, wrong-recipient and duplicate-reference receipts produce no recognition or float change.
A disputed receipt remains historically recorded and drops out of verified-recovery totals.
Replay of the same dispute produces one fact and cannot restore verification.
Concurrent statement capture sees a consistent admitted receipt/dispute outcome.''',
 '''Expose gross write-off, verified external recovery and net unrecovered amounts as separate measures.
U13 shows disabled recovery policy, evidence-only observations and immutable disputed receipts.''',
 'This workflow records external evidence; it does not move money or authorize external cash refunds.')]))

stages.append(stage('E14','Reports, statements, closing and support',
 'Deliver complete scoped financial evidence, revision-safe reconciliation feeds, operational reports and truthful business metrics.',
 'E8 E11 E13','domains/20 domains/26 domains/22 api/02 api/03 database/02 infrastructure/12 operations/03',
 '''A tenant checkpoint is not proof that a requested lineage/day/filter was captured.
Mutable source joins can corrupt historical statements and amounts.
Reporting load can starve financial writers without enforced budgets and independently effective cancellation.''',
 '''No FINAL publication until complete scope, historical basis and source-version evidence are verified.
Required row/byte ceilings and measured per-tier capture qualification precede enablement.
Commercial metrics remain NOT_CONFIGURED until approved sources and pricing exist.''',[
 task('E14.01','Report catalog and immutable source contracts','Create report definitions, source lineage and permission boundaries across every documented report family.',
 'domains/20 database/09 api/05 frontend/03 domains/29 domains/30 domains/31','E8 E13',
 '''Report catalog with family, dimensions, bases, filters, view/export permissions and freshness.
Column-by-column source lineage and snapshot contracts.
Projection/read-model schema with rebuild and lag behavior.
Fixture set separating requested, confirmed, manual, reversal, funding, transfer and debt amounts.''',
 '''Enumerate every report family and dimension in domains/20 including funding, reversals, float control, debt and transfers.
Trace each column to an immutable assignment/reason/parent/config snapshot or approved source contract.
Define creation versus finality versus posting time explicitly and preserve tenant historical windows.
Keep requested and confirmed amounts distinct and attach currency to each monetary measure.
Separate manual deposits from main KPIs, obligations from spendable float and transfers from new funding.
Build tenant-scoped read models with as-of/lag metadata and deterministic rebuilds.
Generate report-specific permission and source-parity tests from the catalog.''',
 '''Current agent hierarchy/configuration changes cannot rewrite historical groupings.
Manual activity never enters the routed-performance KPI through joins or exports.
Requested 2,000 and confirmed 2,500 remain distinguishable throughout each report.
Cross-currency values are not silently summed.
Rebuilding projections produces equal results and exposes missing source history as unavailable.''',
 '''U14 renders catalog-owned amount/time labels, filters, freshness and source explanations.
View and export capabilities are separate and server-authorized.''',
 'Reporting may persist its read models and artifacts but never repair source money or obligations.'),
 task('E14.02','Complete capture admission and historical scopes','Implement the 2.1 bounded complete-scope protocol against the actual primary database and pooler.',
 'domains/20 database/01 database/02 backend/04 infrastructure/12 qa/06','E14.01 E3',
 '''PROVIDER_LINEAGE, FLOAT_CONTROL and FEED normalized scope resolvers.
Shared-writer/exclusive-capture admission and drain integration.
Immutable capture rows/control inputs, coverage evidence and atomic checkpoints.
Versioned row/byte policy, coalescing, cooldown, watchdog and uncertain-commit recovery.''',
 '''Inventory all report-affecting writers from E3/E6/E7/E8/E13 and reject any bypass path before capture is enabled.
Resolve authenticated scope, full query range and historical day basis before admission; tenant safe_through cannot raise a query lower bound.
Plan indexed capture work and check advisory estimates without treating estimates as proof of completeness.
Acquire bounded exclusive transaction admission after prior writers drain; establish a fresh primary snapshot and strict-before-H cutoff.
Copy every included canonical row/control input and verify ordinal/count/byte completeness inside the gate.
Commit capture and checkpoint atomically; perform serialization, RFC8785 canonicalization and hashing after gate release.
Enforce actual ceilings, one attempt per tenant, coalescing, fair retry/cooldown and independent cancellation across multistatement/commit time.
Resolve uncertain outcome by stable capture ID on the primary; suspend affected capture attempts when release cannot be proven.''',
 '''Old-day source finality corrections remain present after another scope advanced H.
Different credentials, filters and historical intervals require their own complete coverage.
An event exactly at old safe_through is included in the next applicable scan; an event at H belongs later.
Oversize aborts leave no partial capture/checkpoint and daily state remains CLOSING.
Concurrent request floods respect cooldown and do not starve financial writers.
Client crash or cancellation uncertainty cannot be reported as a proven rollback without primary evidence.''',
 '''Expose capture pending, unavailable, too-large, retry-after and prior-FINAL availability to U14/U15.
Give safe range-narrowing guidance for feeds, never a silently truncated daily statement.''',
 'No timestamp-only delta, outside-gate live backfill, partial FINAL day or elapsed-G completeness shortcut.'),
 task('E14.03','Daily revisions, canonical totals and correction notices','Publish and retain immutable complete daily statement revisions with durable discovery of corrections.',
 'domains/20 api/02 api/05 security/03 docs-external/integration/01 docs-external/integration/fixtures/customization-exception-final-v2 docs-external/integration/fixtures/five-withdrawals-final-v2 docs-external/integration/fixtures/zero-activity-final-v2','E14.02',
 '''OPEN/CLOSING/FINAL publication state machinery and revision storage.
Independent exact-decimal totals and canonical allowlist/digest validation.
Correction-request version coverage and retained replacement notices.
Duplicate publication convergence and evidence-retention references.
Manual source-backed correction request with reports.statements.correct, current MFA and independent dual approval.''',
 '''Store immutable historical window bounds and require H at or beyond the window end before FINAL.
Represent unavailable preview as unavailable with null totals/digest rather than a false zero day.
Independently derive row_count and all status/finality totals from captured rows before hashing.
Use the canonical allowlist and RFC8785 then SHA-256 exactly; exclude live risk/staff/PII/reversal projection fields.
Publish the first FINAL as revision 1; later complete replacements carry supersedes_revision and immutable notices.
Implement api/05 §9.1 POST /backoffice/v1/statements/{publication_id}/corrections with revision, source_type, source_ref, source_version, reason and evidence_refs, Idempotency-Key, current permission/MFA and independent checker. Seal approved source-backed recapture intent; never accept arbitrary replacement canonical rows.
At manual correction execution recheck actor authority, lineage/scope, publication revision, source version and any applicable current correction policy/evidence. Stale or changed facts require owner-governed refusal/reproposal; approval is not an editing bypass.
Clear only correction requests whose approved source versions are demonstrably included in the capture.
Preserve previous revisions and their referenced captures; new source changes after capture remain pending.
Make public consumers replace the previous day's contribution atomically rather than add both revisions.''',
 '''All three release fixtures match schema, independent totals and digest.
Changing a row with stale totals fails even after recalculating a digest.
A proven zero day has real zero totals and digest; absent coverage does not.
Correction arriving between capture and publication survives for the next revision.
Old revisions remain byte-identical after live finality changes.
Duplicate publication/notices never trigger player credit or debit.
Manual replacement fails with missing permission/MFA, self-checker, changed source/revision/scope or changed applicable policy/evidence; no arbitrary row or financial mutation occurs.''',
 '''U14 distinguishes open/closing/final, preview availability, active revision and pending replacement.
Show exact download revision and immutable correction reasons with notice discovery.''',
 'Statement replacement is evidence publication, never a second financial posting.'),
 task('E14.04','Reconciliation feeds and revision-bound pagination','Serve authenticated tenant/lineage feed queries and statement notices from retained snapshots.',
 'api/02 api/08 api/10 docs-external/integration/01 docs-external/integration/02 docs-external/integration/14','E14.03 E5',
 '''v2 feed/statement/notice endpoints matching packaged OpenAPI.
Opaque query/scope/revision-bound keyset cursors.
Credential lineage isolation and immutable traversal semantics.
Expiry, retention, safe error and rate-limit behavior.''',
 '''Implement exact endpoint/query/response contracts from api/02 and external OpenAPI; preserve v1 checkout/callback compatibility.
Bind scope and credential lineage from verified credentials rather than client-supplied tenant identity.
Normalize filter/range once and bind every page to its capture or explicit statement revision.
Validate cursor tampering, expiry, query mismatch and scope mismatch with the source error catalog.
Apply documented range/page limits separately from full-capture capacity ceilings.
Retain public publication evidence longer than feed-only snapshots where artifacts still reference it.
Implement durable notice polling with resumable cursor and duplicate-safe consumption examples.''',
 '''Pagination during new finality or correction events contains one consistent snapshot/revision.
A cursor cannot move to another tenant, lineage, direction, range or revision.
Expired feed-only data does not delete evidence referenced by published statements.
Replaying notice pages allows a client to converge without double counting.
Known oversized scope and transient contention return different documented retry guidance.''',
 '''U5/U14 expose credential capability, selected revision, retention and safe download failures.
Integration documentation includes full traversal and replace-on-notice examples.''',
 'A response page-size limit is not a full capture size budget or completeness guarantee.'),
 task('E14.05','Tenant float control and period closing','Reconstruct historical opening, movements, closing and memo facts from complete daily evidence.',
 'domains/26 domains/20 domains/05 domains/06 domains/30 domains/31 database/03','E14.03',
 '''Tenant control projection and historical cutoff evidence contracts.
Daily closing artifact with exact control identity and memo lines.
Period assembly from pinned complete daily artifacts.
Rebuild, drift detector and statement correction integration.''',
 '''Implement the exact control identity from domains/26, distinguishing external funding from internal transfers.
Prove opening and cutoff balances from retained history; current mutable account state is insufficient.
Capture outstanding/posting/write-off/recovery memo facts on their own documented event bases.
Keep transfer legs net zero at tenant level while separately showing recipient PendingReversal recovery.
Assemble monthly/period results outside the gate from a complete contiguous retained daily manifest including proven zero days, with explicit incomplete-day handling.
Sum movement columns only; take opening from the first boundary and closing liability and stock memo values from the final boundary. Never sum daily balances or outstanding-debt stocks as period movement.
Persist the month's immutable constituent capture/revision IDs and digests, output revision and replacement link in governed report/export metadata. Do not fabricate a monthly statement_day_windows day or reuse daily publication schema as a month.
Make projector rebuild idempotent and reconcile it to full ledger replay and obligation evidence.
Route valid later source changes into explicit replacement artifacts rather than overwriting closed history.''',
 '''Opening plus classified movements equals closing to exact currency scale.
A transfer has zero tenant net movement while recipient recovery is shown separately.
Write-off alters obligation memo totals without altering float liability.
Missing opening basis or an incomplete daily artifact prevents a complete period claim.
Later mutation of present balances cannot change a downloaded historical close.
Two days with closing balance 100 then 150 yield final stock 150, not 250; movement is derived separately and zero days remain in the contiguous manifest.
A replaced daily constituent creates a traced new period artifact without changing earlier issued contents; unretained constituents prevent issuance.''',
 '''U14 shows opening/movement/closing identity, independent memo lines and incomplete source days.
Period export identifies the exact revisions of contributing daily statements.''',
 'FloatControl is a read-side projection, not a second ledger or an inferred current-balance snapshot.'),
 task('E14.06','SaaS operational and commercial source contracts','Expose truthful business metrics with explicit availability, time basis, currency and source lineage.',
 'domains/20 api/03 frontend/04 security/13 98','E14.04 E14.05',
 '''Operational production-population and activity metric queries.
Commercial provider interfaces with disabled/unconfigured defaults.
Metric envelope with availability, as_of, source and basis.
Historical classification/exclusion version evidence and source reconciliation.''',
 '''Use the complete metric catalog from domains/20 §8; keep activity and lifecycle ACTIVE distinct.
Determine qualifying production population from certified integration and lifecycle history, excluding SANDBOX activity.
Preserve approved versioned exclusions for misclassified test traffic rather than inventing a tenants.is_test field.
Serve operational metrics under audited SaaSContext and the exact two capability pairs in the owner.
Keep billed, collected, outstanding, overdue and MRR tied to explicit billing/receipt/contract sources.
Return NOT_CONFIGURED/null until pricing and commercial source contracts are approved; no transaction-volume revenue estimate.
Represent stale known values with as-of timestamps and unavailable incomplete source with null/reason.
Retain formula/configuration/source versions for exported figures and test period comparison boundaries.''',
 '''Mixed SANDBOX and PRODUCTION transactions count only the documented population.
Missing first-ACTIVE history yields unavailable onboarding metrics rather than inference.
Five 2,000 withdrawals distinguish demand 10,000 from confirmed 8,000 and neither becomes revenue.
Invoice 1,000 with verified receipt 600 yields the source-defined billed/collected/outstanding bases.
An annual recurring 12,000 normalizes to 1,000 MRR; setup fees are excluded.
Tenant permissions never grant cross-tenant commercial visibility.''',
 '''U14/U15 receive AVAILABLE, STALE, NOT_CONFIGURED and UNAVAILABLE with safe reasons.
Render source/basis/as-of metadata and maintain separate operational and commercial permissions.''',
 'Commercial schemas do not implement invoicing, charging, collections or an approved pricing agreement.'),
 task('E14.07','Support lookup and governed exports','Provide support investigations and secure downloadable reports with source-safe masking and retention.',
 'domains/22 domains/20 backend/09 security/08 api/05 docs-external/tenant/08','E14.01 E14.04',
 '''Support query services for all owner-listed lookup keys.
Unified transaction/state/operation timeline with permitted evidence links.
Asynchronous CSV/XLSX export jobs and private artifact lifecycle.
Export audit, renewed download authorization and retention handling.
Source-required append-only support-note affordance with an explicit pending API/permission contract.''',
 '''Inventory all lookup keys from domains/22 and implement indexed tenant-scoped queries for each.
Assemble timelines from immutable state events, ledger linkage, operations and safe audit summaries.
Ratify the domains/22 case-note capability against api/05/security owners before implementation; keep note append separately authorized, versioned and audited, with no financial mutation.
Separate staff investigative data from provider/player public projections and mask sensitive identifiers by default.
Authorize report viewing, export creation and subsequent download independently with current permissions.
Serialize monetary values as exact strings; preserve basis/currency and protect CSV cells from formula interpretation.
Store tenant/environment scoped artifacts with signed access, explicit expiry and audited retrieval.
Surface export failure, cancellation, oversized ranges, storage unavailability and source freshness without false success.
Retain issued statement evidence according to its stronger retention contract rather than generic export purge rules.''',
 '''Each documented lookup key finds expected records without cross-tenant existence leakage.
Revoking export/download permission prevents later access to queued/completed private artifacts.
Money survives CSV/XLSX round-trip at exact scale and untrusted cells do not execute formulas.
Storage outage gives recoverable export/download failure and no fabricated complete file.
Support read roles cannot mutate financial records through query services.''',
 '''U14 provides permissioned lookup, safe timeline, export job states and actionable errors.
Keep sensitive reveal actions separately permissioned and audited.''',
 'Support and export workflows cannot silently correct the investigated transaction.')]))

stages.append(stage('E15','Reconciliation, health and operational control',
 'Make every invariant observable and actionable through read-only detectors, governed worker recovery, emergency controls and tested runbooks.',
 'E14','operations/01 operations/02 operations/03 operations/04 domains/23 infrastructure/08 api/03',
 '''Automatic reconciliation repair can conceal financial damage.
Emergency switches can accidentally release a paid withdrawal if state-specific dispositions are bypassed.
An apparently healthy dashboard can hide a missing detector or stale feed.''',
 '''Detector completeness must map every relevant invariant to enforcement or a monitored suite.
Recovery runs through owning application commands with the original guards.
Emergency controls use exact scopes and frozen-work exemptions from domains/23.''',[
 task('E15.01','Reconciliation detectors and mismatch evidence','Implement the full detector catalog, including new transfer, debt, cap and artifact checks.',
 'operations/03 database/02 qa/05 domains/26 domains/20','E14',
 '''Detector inventory with invariant IDs, cadence, source and severity.
Read-only financial-role connections and persisted mismatch evidence.
Full/incremental ledger, state, provider-coupling and projection suites.
Suite-liveness alarms and replayable investigation queries.''',
 '''Map every invariant and owner detector requirement to a specific suite or database constraint.
Implement ledger replay, available/exposure/hold hygiene, external-reference and operation-effect coupling checks.
Add transfer conservation, write-off/recovery integrity, cap-basis completeness and business-source health suites.
Distinguish immutable artifact digest corruption from legitimate later source change requiring a replacement revision.
Persist M1-M5 class, severity, scope, evidence rows, correlation and runbook linkage.
Execute through roles unable to write financial or obligation tables; findings create incidents/cases only.
Monitor missing schedules and stale scans as failures independent of the most recent clean result.''',
 '''Each mismatch class injected into synthetic fixtures is detected with the expected escalation.
Detector role cannot edit ledger, obligation, transfer or payment state.
One missing detector run triggers a liveness alert despite previous clean results.
Legitimate post-terminal finality change is a correction candidate, not a claim old bytes changed.
An orphan transfer leg or changed artifact digest becomes an integrity incident.''',
 '''U15 shows detector as-of time, evidence, scope, severity and read-only investigation links.
A clean result cannot hide an overdue suite.''',
 'Optional provider statement ingestion requires documented capability; journal reconciliation is the baseline.'),
 task('E15.02','Health aggregation and alert routing','Build health measurements and escalation paths from real subsystem facts.',
 'operations/02 infrastructure/08 api/03 domains/19 backend/05','E15.01',
 '''Health source registry covering provider, queues, database, Redis and captures.
Threshold/age/configuration versions and source freshness.
Alert routing, acknowledgement and escalation evidence.
Health API read models with tenant and platform scope boundaries.''',
 '''Implement every Health Center dimension from operations/02 using its actual source owner.
Expose callback/operation ambiguity, frozen work, PendingReversal age, outbox/recovery lag and capture backlog independently.
Include financial lock wait, capture exclusive hold, cancellation failures and missing coverage in the alert model.
Propagate tenant and correlation IDs while avoiding secrets or raw payment evidence in logs.
Separate unhealthy, unknown and stale status; do not invent a composite numeric health score.
Wire severity to the documented response role and runbook; test notification delivery and escalation on non-acknowledgement.
Link SaaS business operational views to these measurements without granting extra tenant mutation authority.''',
 '''A stale metric source becomes unknown/stale instead of healthy zero.
Seeded provider ambiguity, recovery lag and frozen-age breaches route correctly.
Report watchdog failure suspends capture attempts and raises the appropriate incident.
Tenant observers see only their own scoped metrics.
Alert payloads contain usable correlations without credential or evidence leaks.''',
 '''U15 receives independent health cards, source timestamps, drilldowns and safe incident references.
Business dashboard links to source health instead of calculating a new health score.''',
 'Alerts report system facts; they do not imply automatic financial remediation.'),
 task('E15.03','Emergency scope resolution and state-aware containment','Implement pause controls and exact in-flight consequences for platform, tenant and finer scopes.',
 'domains/23 domains/02 domains/10 backend/06 security/05 api/03 api/05','E15.02',
 '''Versioned scope resolver and pause configuration history.
New-entry gates for documented directions, methods, providers, rails and agents.
State-aware containment workers and frozen-action allowlist.
Dual-controlled dangerous actions, reason capture and reversible configuration changes.''',
 '''Inventory all owner-defined scope types including agent, threshold and rail additions.
Resolve overlapping controls consistently before entry eligibility and record applied scope evidence.
Enforce gates in backend commands and workers, not only navigation or disabled UI controls.
Apply exact in-flight disposition rules; PROCESSING containment follows freezing rather than unsafe cancellation.
Preserve the agent-scoped stop distinction: already-assigned in-flight deposit confirmation/withdrawal start or claim follows domains/23 instead of inventing a lifecycle freeze; use the separate lifecycle command if the incident requires those effects.
For normal and corrective internal transfers, recheck platform/tenant/either-party stops at draft and posting, including drafts created earlier and already APPROVED corrections. These are not protected in-flight player payouts and refusal posts neither leg.
Ignore nonmatching payment direction/method/rail/integration/threshold dimensions for internal transfers; display only the applicable financial-write stop and keep transfer policy limits distinct.
Keep documented recovery/frozen-resolution exemptions available under their full state and approval guards.
Make sweeps idempotent, tenant-bound, auditable and observable for delayed dispositions.
Record every activation/change/release with authorization, MFA/dual control where required and immutable reason history.''',
 '''Overlapping global and tenant scopes cannot be bypassed by changing the request surface.
New routing stops while permitted in-flight completion follows the source disposition matrix.
A PROCESSING withdrawal is never released as unpaid merely because a pause is enabled.
Frozen-work exemptions do not bypass proof, claim or approval checks.
Repeated sweep and release requests produce one durable effective change.
An agent-only stop preserves the documented already-assigned in-flight actions while refusing new entry; it does not silently invoke a different lifecycle transition.
Sender-only and recipient-only stops each block transfer draft/posting; an earlier draft or APPROVED correction does not bypass the stop.
An unrelated payment method/rail/direction/integration/threshold stop does not block an internal same-currency transfer.''',
 '''U15 shows scope preview, affected entry points, current version and documented in-flight consequences.
Dangerous confirmation text names actual impact rather than promising reversal of completed money.''',
 'Emergency release reopens eligibility only as documented; it does not reverse transactions or erase incidents.'),
 task('E15.04','Recovery runbooks and operator command boundaries','Turn each operations runbook into executable evidence-backed procedures and scoped operator actions.',
 'operations/04 operations/05 operations/06 operations/07 operations/08 operations/09 operations/10 operations/11 security/11','E15.03',
 '''Runbook registry covering each packaged procedure and release additions.
Scoped diagnostic commands and owner-authorized recovery entry points.
Incident evidence collection and escalation templates.
Staging drill scripts with expected outcomes and abort criteria.''',
 '''For each runbook record trigger, prerequisites, diagnostic evidence, role, safe action, stop condition and recovery verification.
Cover provider/database/Redis/queue failures, frozen withdrawals, pending reversals, security events and commercial-source failures.
Use ProviderOperation recovery identity and known outcomes; never issue a new payment intent merely to clear a queue.
For uncertain capture cancellation identify the exact attempt/transaction, verify primary outcome and lock release, and suspend retries when unresolved.
Preserve mandatory evidence gates during storage failure while respecting optional-proof payment rules.
Verify recovery through invariant replay, detector state and customer-visible authoritative status.
Practice escalation handoffs and retain a timestamped command/outcome timeline with secrets redacted.''',
 '''Every runbook has a staged fault and a reproducible verified recovery path.
Provider success with lost response completes once without a second external intent.
Uncertain database commit is not labeled rolled back solely because the client timed out.
Redis or Telegram loss never produces a compensating financial entry.
Frozen exit cannot be executed without exact required evidence and distinct approvals.''',
 '''U15 links health and mismatch detail to the correct versioned runbook.
Expose command progress and verified outcome separately from operator acknowledgement.''',
 'No direct database repair scripts, arbitrary session killing or manual ledger edits as ordinary runbook steps.'),
 task('E15.05','Operational handover and sustained monitoring','Prove staffing, alert ownership and routine checks are usable before formal hardening and cutover.',
 'operations/01 operations/02 operations/03 infrastructure/08 docs-external/tenant/16 implementation/06','E15.04',
 '''Daily/shift operational checklists and named role ownership.
Escalation map with business-owned values marked pending where unresolved.
Incident communications drafts and support evidence rules.
Operations acceptance record linking drills, dashboards and remaining actions.''',
 '''Map routine operational tasks to accountable roles without fabricating staff names or staffing approval.
Define shift handover of unresolved ambiguity, frozen work, debt cases, correction notices and source outages.
Reconcile SLA communication values with business decisions before making external promises.
Document access provisioning/revocation and emergency backup operators under least privilege.
Train operators using synthetic scenarios and require observed execution of critical runbooks.
Record gaps as owned blockers with affected capability and follow-up evidence, rather than marking training complete by document delivery.
Prepare release candidate operating evidence for E16 and E18.''',
 '''An operator unfamiliar with implementation can identify and escalate each seeded incident class.
Handover retains ownership of unresolved money and capture outcomes.
Revoked operator access cannot trigger a recovery action.
Communications distinguish confirmed facts, investigation status and proposed targets.
Missing staffed coverage remains an explicit launch blocker.''',
 '''U18 training materials cover real documented screens and source-owned behavior only.
U15 retains support links and escalation states for unresolved work.''',
 'Documentation preparation does not certify staffing, operational rehearsal or service-level performance.')]))

stages.append(stage('E16','Security, concurrency, resilience and capacity qualification',
 'Execute the full release qualification program against a production-shaped staging configuration, preserving financial correctness under every stress and failure.',
 'E15','qa/01 qa/04 qa/05 qa/06 qa/07 qa/08 qa/09 qa/10 qa/11 qa/12 security/10 infrastructure/12',
 '''Passing documentation fixtures does not establish application behavior.
Latency can improve while financial safety is damaged; correctness remains part of every result.
Rollback and restore can lose provider truth or immutable publication evidence if tested only on an empty system.''',
 '''All mandatory named scenarios need executable evidence; skipped tests remain incomplete.
No open critical/high security findings at the source release bar.
Tier capture ceilings remain unqualified until measured with the largest supported indivisible scopes.''',[
 task('E16.01','Traceable release test inventory and fixtures','Close the mapping from every source requirement and named test to an executable test and owned release evidence.',
 'qa/01 qa/02 qa/03 qa/04 qa/05 qa/06 implementation/05 97','E15',
 '''Executable test inventory with source-section IDs and implementation owners.
Production-shaped synthetic factories and deterministic seed scenarios.
Coverage matrix for state transitions, financial invariants and tenant boundaries.
Release result manifest with build/configuration identity and unresolved tests.''',
 '''Import the complete qa/01–12 scenario inventories, including all addenda, into a tracked test register.
Map valid and invalid state edges, approval replay, money precision, caps and writer admission to owning implementation tests.
Create deterministic data shapes for empty, single, boundary, high-volume and historic correction cases.
Run real PostgreSQL constraint/lock tests under the selected pooler mode; retain seeds and race barriers.
Keep documentation-verifier results separate from runtime, security, browser and load result categories.
Record actual command, environment, commit, configuration and result for each scenario.
Route missing tests and ambiguous expected outcomes back to the source owner before any release claim.''',
 '''A skipped or absent mandatory scenario makes the release inventory incomplete.
Each financial invariant links to either an enforced constraint and test or a detector and test.
Test fixtures do not contain production data or secrets.
Changing the implementation commit invalidates unsupported inherited result claims.
All R54–R58 follow-up cases appear in the runtime qualification inventory.''',
 '''U16 receives the UI/browser matrix and traceable scenario IDs rather than an undifferentiated pass label.
Release dashboards distinguish planned, running, passed, failed and blocked evidence.''',
 'Coverage allocation is not test execution or proof that every requirement has been correctly implemented.'),
 task('E16.02','Security and tenant isolation qualification','Execute authorization, browser, secret, file and financial abuse testing with independent review.',
 'qa/07 qa/09 security/01 security/02 security/03 security/04 security/05 security/06 security/07 security/08 security/09 security/10 security/12','E16.01',
 '''Threat-to-control-to-test matrix and independent assessment scope.
Tenant/role/override/MFA/dual-approval abuse suite.
API/webhook/iframe/PII/storage and secret-management attack tests.
Finding register with reproducible evidence, fixes and retest outcomes.''',
 '''Review trust boundaries across four apps, six API surfaces, providers, workers and storage.
Exercise credential-derived tenancy, uniform foreign-resource behavior, RBAC deny precedence and anti-escalation rules.
Attempt stale/replayed/changed-payload approvals, revoked grants, self-approval and sensitive action without current MFA.
Test signatures, raw-body verification, time windows, inbox deduplication, secret rotation and callback mismatch containment.
Test hostile iframe origins, forged messages, token leakage, session replay and third-party-cookie restrictions.
Exercise upload content/type/size/scan gates, signed download authorization, masking and audited sensitive reveals.
Perform dependency/static/secret scanning and independent pentest; retest fixes and document residual lower-severity decisions.''',
 '''No tenant can read or mutate another tenant through any surface or background command.
Compromised frontend assumptions cannot bypass server-side authorization.
Changing evidence or permissions invalidates a previously usable approval.
Webhook amount/currency contradiction never creates a financial finality effect.
No critical/high finding remains open at the source release bar.
Logs, bundles, browser URLs and exported artifacts do not reveal protected secrets.''',
 '''U16 verifies forbidden/revoked/stale/MFA states and secure browser behavior in all four apps.
Error messages preserve safe support correlation without existence or secret leakage.''',
 'A written threat model or scanner-only result does not replace the independent security work required by the source.'),
 task('E16.03','Concurrency and crash-window proof','Exercise named races with actual concurrent transactions and process interruptions.',
 'qa/05 qa/06 backend/04 database/01 domains/30 domains/31 domains/20','E16.01',
 '''Deterministic multiprocess race harness and barrier schedules.
Complete named-race results including release 2.0 and R54–R58.
Crash injection around provider phases, approval consumption and capture/publication.
Post-run full ledger replay, obligation and artifact consistency evidence.''',
 '''Implement every named race in qa/06 using independent database sessions and controlled barriers.
Run both winner orders for confirmation/expiry, redirect/claim, credit/reversal, write-off/recovery and transfer/correction races.
Exercise canonical two-account ordering with concurrent hierarchy changes and recipient debt evaluation.
Inject crashes before/after financial commit, provider success, outbox publish, capture commit and notice publication.
Prove one-effect identity survives request-cache expiry, retry and duplicate job/callback delivery.
Include historical corrections, new lineage/filter requests and exact cutoff equality from R54–R58.
After each schedule replay ledgers, validate state/coupling/approvals and inspect complete capture/checkpoint outcomes.''',
 '''100-way routing cannot reserve more than AVAILABLE.
Redirect versus payout claim cannot produce two valid payers.
Transfer and full correction always have equal opposite atomic legs.
Write-off and Flow-23 recovery never both resolve one obligation.
Interrupted capture cannot advance a partial checkpoint or publish partial FINAL.
Passing a race requires expected end state plus zero invariant drift, not absence of exceptions.''',
 '''U16 receives retry/conflict/recovery-state scenarios driven by actual backend race outcomes.
Browser confirmation never substitutes for database one-effect proof.''',
 'Do not replace concurrency tests with sequential mocks or loosen locks to make test timing pass.'),
 task('E16.04','Load, fairness and bounded capture qualification','Measure each scale tier with correctness checks and configured complete-scope size ceilings.',
 'qa/11 infrastructure/10 infrastructure/12 domains/20 infrastructure/04 infrastructure/05 infrastructure/06','E16.03',
 '''Versioned capacity policy and real dataset-shape worksheet.
Launch/M12 scenario profiles and histograms for all source workloads.
Largest-supported-day/feed capture row/byte and watchdog evidence.
Tier qualification decision with failures and corrective work.''',
 '''Parameterize workload from infrastructure/12 and label interim business targets as proposed until owners approve.
Run routing, confirmation/claim, sync/reconnect, outbox, presence, provider recovery and report/export workloads.
Measure financial action and gate wait/hold latency together under hot-account and hot-tenant concentration.
Qualify the largest complete lineage/day, tenant-control/day and normalized feed scope at required multipliers.
Flood same-tenant multi-credential/filter/backfill requests to prove coalescing, one attempt, cooldown and writer headroom.
Measure aborted, oversize and stalled attempts through actual transaction release including commit; verify cancellation independently of client timeouts.
Run invariant/reconciliation batteries after ramp/soak and preserve query plans, hardware/topology/configuration, histograms and raw outcomes.
Leave unsupported indivisible days unqualified; record engineering redesign work rather than truncating content.''',
 '''Latency passes only when ledger, obligation, cap and artifact correctness also pass.
Largest supported complete scopes fit measured row/byte policy with concurrent writers.
Oversize refusal preserves old FINAL and leaves replacement/day pending.
Attempt storms cannot consume back-to-back exclusive admission indefinitely.
Cancellation release beyond target is recorded as an incident and qualification failure.
No unmeasured size ceiling is presented as production capacity.''',
 '''U16/U14 test large tables and feeds, retry guidance and continued access to prior artifacts under contention.
User-visible performance messages avoid promising unmeasured completion times.''',
 'Financial lock weakening, outside-gate live reads or page truncation are not performance fixes.'),
 task('E16.05','Chaos, backup and disaster recovery rehearsal','Prove recovery across subsystem loss and restored histories without losing financial or publication evidence.',
 'qa/12 infrastructure/09 operations/04 operations/06 operations/07 operations/08 security/11','E16.03 E16.04',
 '''Complete fault-injection inventory and expected safe outcomes.
Backup coverage and isolated restore procedure for all evidence stores.
Provider-truth forward recovery and checkpoint/artifact reconciliation.
Measured RPO/RTO drill results and unresolved restoration gaps.''',
 '''Inject every source fault row: primary interruption, Redis/queue/provider/storage/realtime/Telegram loss, rolling deploy and missed scheduler.
Restore databases, object evidence, keys/configuration and immutable captures/notices in a production-controlled rehearsal plane as required.
Seed operations on both sides of the restore point and recover forward using retained provider truth and permanent operation identity.
Reconcile restored checkpoint/capture/revision history before serving newly verified FINAL statements.
Respect mandatory funding/debt/correction evidence gates during storage failures and preserve optional proof behavior elsewhere.
Measure RPO/RTO, restoration order, access controls and backup integrity instead of copying target values as results.
Assert full invariant replay after recovery and retain evidence for required repeated drills and scale promotion.''',
 '''Provider success across the restore point is not lost or executed a second time.
Redis and Telegram outages leave financial truth intact.
Missing referenced artifact bytes cannot be advertised as a complete statement download.
Old restored checkpoint plus later provider evidence converges through forward reconciliation.
Every backup class needed for approvals/cases/captures can be restored and verified.
Recorded RPO/RTO measures are distinguished from interim commitments.''',
 '''U16 verifies degraded-mode and resumed-state UX after actual faults.
U18 receives operator training evidence and recovery restrictions.''',
 'Never restore production data into ordinary development/staging or manually edit ledger history to reconcile a restore.'),
 task('E16.06','Migration, rollback and complete browser qualification','Prove mixed-version deployment and all documented UI journeys before accepting a release candidate.',
 'database/11 infrastructure/11 qa/10 frontend/07 frontend/09 frontend/10 implementation/04 implementation/05','E16.02 E16.04 E16.05',
 '''EXPAND/TOLERATE/ENABLE/CONTRACT migration and rollback evidence.
Old/new worker, API, event and frontend compatibility matrix.
Four-app browser/accessibility/responsive journey results.
Release candidate acceptance dossier with remaining gates.''',
 '''Run clean install and upgrade from the supported predecessor using real migrations and database roles.
Exercise N/N+1 workers and clients against tolerant schema/event states with financial traffic in flight.
Verify feature disable/rollback leaves committed money and evidence valid; destructive CONTRACT is separately gated.
Complete every UI stage/substage on target browsers including mobile Safari and restricted iframe cookies.
Test keyboard/focus/screen-reader/error announcements, responsive tables, reconnect and offline non-mutation behavior.
Verify assets for existing checkout sessions remain available through deployment.
Collect failed/skipped scenarios and source deviations in the release dossier; require qualified review of remaining risk.''',
 '''Rollback cannot erase ledger entries, transfer legs, cases or published revisions.
Older tolerant consumers survive newly introduced documented entry/state values.
An in-progress checkout survives the supported asset retention/deployment window.
No offline client queues a financial command for automatic later execution.
All documented critical browser journeys and accessibility requirements have actual results.
A source blocker cannot be waived by calling an incomplete item out of scope.''',
 '''U16 owns detailed browser evidence and U18 consumes the accepted interface build.
Every screen's real API behavior is verified before its integration milestone passes.''',
 'No release declaration from screenshots, generated tests or a successful build alone.')]))

stages.append(stage('E17','Evidence-based provider integration and certification',
 'Implement real adapters only from confirmed contracts and certify capabilities in sandbox before production enablement.',
 'E5 E7 E9 E14','domains/19 qa/08 docs-external/integration/02 docs-external/integration/03 docs-external/integration/04 docs-external/partners/05 docs-external/partners/06',
 '''Invented provider semantics can release held funds or repeat a completed external operation.
Transport acknowledgement can be confused with wallet finality.
Sandbox success does not establish commercial agreement or production credentials.''',
 '''Paydrom-specific behavior requires written provider documentation (D-50.10); interface/harness preparation may start after E5.
Capability evidence must establish withdrawal mode, status visibility, callback acknowledgement and safe cancellation.
Certification and production enablement are separate per-integration gates.''',[
 task('E17.01','Provider questionnaire and written capability evidence','Collect and map confirmed integration behavior without implementing unknown provider-specific flows.',
 'domains/19 docs-external/integration/04 docs-external/partners/05 docs-external/partners/06 98','E5',
 '''Provider evidence register with document version and confirmation date.
Completed capability questionnaire with unknown values explicit.
Contract gap list and implementation eligibility decision.
Credential/callback/environment requirements and contact escalation draft.''',
 '''Read the full provider questionnaire and record exact answers with provider-origin evidence.
Map withdrawal mode, cancellation/refund safety, status lookup visibility and acknowledgement semantics.
Capture amount scale, currency, signature/raw-body format, timeout/retry, external-reference and rate-limit contracts.
Record webhook event ordering, replay, reversal/revocation and optional statement/list capability.
Separate confirmed answers from proposed defaults and unresolved commercial terms.
Stop provider-specific implementation where written semantics are missing; keep generic harness work progressing.
Prepare external questions for authorized human dispatch rather than assuming a letter has been sent.''',
 '''Every enabled capability has an identifiable evidence source.
Unknown cancellation/refund behavior keeps unsafe withdrawal modes disabled.
RECEIVED_ONLY without usable status lookup cannot enable PSP deposits.
Provider statement ingestion is absent unless capability is confirmed.
No Paydrom-specific executable behavior is derived from assumptions.''',
 '''U17 shows evidence/unknown/certification states per capability and integration.
U5 credential setup distinguishes sandbox and production availability.''',
 'Preparing an engagement document does not establish that a provider has agreed, replied or certified.'),
 task('E17.02','Adapter implementation and signature/scale fidelity','Implement confirmed provider transport behind the generic operation journal and permanent intent contracts.',
 'domains/19 backend/04 backend/11 api/07 api/08 security/06 database/08','E17.01 E7',
 '''Provider adapter behind existing interfaces.
Exact-scale amount conversion and signature verification/generation.
Sandbox-only credentials, endpoint configuration and secret rotation.
Journal-correlated request/response evidence with redaction.''',
 '''Translate only confirmed provider operations into existing canonical interface methods and capability modes.
Use persisted operation identity/idempotency keys for every retry; keep provider HTTP outside database closures.
Preserve exact monetary scale and currency; reject unsupported conversion instead of rounding silently.
Verify raw callback signatures, timestamps and replay rules before inbox acceptance.
Map definitive success/failure/ambiguity to canonical outcomes without using transport status as wallet truth.
Implement status lookup and recovery ladder according to evidence visibility and finality rules.
Keep sandbox secrets/callbacks separate, redact payloads and exercise rotation/overlap/revocation.''',
 '''Repeated network retries carry the same permanent operation identity.
Lost success response becomes recoverable ambiguity rather than false failure.
Wrong amount/currency freezes/escalates contradiction without posting.
Signatures fail for modified raw bytes, expired timestamps or invalid secrets.
Unsupported scale/currency is rejected before external financial execution.''',
 '''U17 receives safe diagnostic references and canonical outcomes, never raw provider secrets.
Customer screens remain driven by internal authoritative state while recovery is pending.''',
 'Do not bypass generic journal, finality deduplication or capability gates with adapter-specific direct writes.'),
 task('E17.03','Sandbox contract and financial certification','Run the full provider certification checklist against the real sandbox adapter.',
 'qa/08 docs-external/integration/03 docs-external/integration/12 domains/19 api/02','E17.02 E9 E14',
 '''Per-capability sandbox certification results and captured contract evidence.
Callback duplicate/order/signature/finality and recovery scenarios.
Withdrawal hold/cancel/refund/horizon and post-payout exception results.
Reconciliation v2 fixture/pagination/revision consumer conformance results.''',
 '''Run every mandatory scenario in qa/08 and the external certification guide, preserving exact request/response evidence safely.
Test duplicates before and after idempotency response-cache expiry and verify one ledger/provider effect.
Exercise all supported withdrawal modes plus explicitly unsupported capability rejections.
Inject provider timeouts, callback-before-response, success-response loss, conflicting amounts and late finality.
Verify hold horizon, cancellation safety and frozen/exception paths without assuming release is safe after payout.
Traverse feeds/statements/notices and independently verify totals/digest and revision replacement semantics.
Record capability exceptions as disabled/failed with remediation and rerun corrected scenarios.''',
 '''Certification has no silent skipped mandatory scenario for an enabled capability.
Sandbox deposit and withdrawal each produce exactly one correct finality effect.
Unsupported modes are rejected through the same production-shaped gate.
Ambiguous operations recover without creating new payment intents.
Statements and notices remain consistent through provider finality correction.''',
 '''U17 displays scenario-level pass/fail/blocked evidence and disabled capabilities.
U9 payment screens are exercised with actual sandbox recovery and rejection outcomes.''',
 'A FakeProvider pass or documentation fixture pass does not count as real adapter sandbox certification.'),
 task('E17.04','Production configuration and controlled integration enablement','Prepare production configuration and explicit per-integration activation evidence.',
 'domains/19 infrastructure/02 security/09 docs-external/tenant/07 implementation/06','E17.03',
 '''Production configuration manifest and secret provisioning checklist.
Certified adapter/capability version pinning and change controls.
Rollback/disable and monitoring readiness for the integration.
Activation evidence packet with outstanding business and operational gates.''',
 '''Pin the certified adapter build, provider contract version and permitted capability matrix.
Provision production secrets and callback URLs through the approved environment plane when authorized.
Verify production credential ownership, rotation, endpoint reachability and tenant/lineage binding.
Configure limits, hold/SLA budgets, circuit thresholds and operational contacts from approved values.
Rehearse disable/pause and recovery behavior without destroying existing operation history.
Require integration and tenant activation gates from onboarding/production checklists before live traffic.
Retain a change-control procedure requiring renewed evidence for provider contract or capability changes.''',
 '''Staging credentials and callback URLs cannot authenticate in the production plane.
An uncertified capability cannot be enabled by a settings/UI override.
Disabling new traffic preserves recovery of already-issued operations.
Production configuration matches the certified assumptions and approved tenant policy.
Missing business agreement or launch sign-off keeps live activation pending.''',
 '''U17/U18 show configuration readiness separately from sandbox certification and live activation.
Expose capability reasons and safe disable controls to authorized operators.''',
 'This documentation task prepares activation work; it does not provision secrets, contact providers or enable live payments.')]))

stages.append(stage('E18','Production readiness, cutover and operating handover',
 'Execute evidence-based launch gates, controlled first-tenant opening and measured hypercare with accountable owners.',
 'E16 E17','implementation/06 implementation/07 docs-external/business/96 docs-external/tenant/07 docs-external/tenant/16 operations/01',
 '''A comprehensive plan can be mistaken for completed business approval, runtime testing or operational staffing.
Cutover can expose unqualified capabilities if readiness is tracked only at whole-platform level.
External communications can promise compliance, capacity or SLA values that have not been established.''',
 '''Every source BLOCKER requires identified evidence and the designated qualified approval.
Feature enablement is separate for write-off, recovery, transfers, statements and commercial metrics.
No production opening before financial/security/operational/provider and business gates are satisfied.''',[
 task('E18.01','Business, policy and tenant readiness register','Resolve the source business gates with accountable owners and documentary evidence.',
 'docs-external/business/96 98 docs-external/tenant/07 docs-external/tenant/16 implementation/06','E16 E17',
 '''Business readiness register preserving every B-item and affected gate.
Tenant policy/agreements and approved loss/authority evidence.
Documented SLA, staffing, rail-risk and support readiness decisions.
Per-feature activation eligibility matrix.''',
 '''Import every business readiness item and decision row without converting interim values into approvals.
Assign accountable business/security/finance/SRE roles and request named owners through the project process.
Obtain qualified evidence for required agreements, operating permissions, rail risk and commercial responsibilities.
Resolve production-dependent limits, retention, RPO/RTO, service-level and hypercare commitments.
Check dual-holder role coverage and tenant activation requirements against security/13.
Keep write-off/recovery, transfers, commercial sources and statement tier qualification independently gated.
Record effective date, reviewer, evidence reference and downstream configuration/docs updates for each resolved decision.''',
 '''Every source business gate has an owner, status and evidence or remains explicitly pending.
Interim defaults are not shown as signed commercial policy.
A tenant cannot enable liability to another party without authorized consent evidence.
Missing staffing/agreements/rail-risk assessment blocks the affected launch stage.
Operational dashboard eligibility remains independent of absent commercial pricing.''',
 '''U18 onboarding displays stage and capability readiness without claiming approval from form completion.
U14/U17 retain NOT_CONFIGURED/disabled states where business evidence is absent.''',
 'This playbook is not legal advice, a license determination, a contract or business sign-off.'),
 task('E18.02','Pre-production evidence review','Assemble and review all engineering, UI, provider, operational and documentation exit evidence.',
 'implementation/06 implementation/05 implementation/04 security/10 infrastructure/12','E18.01',
 '''Completed pre-production checklist with evidence links and reviewers.
Release build/configuration/source version manifest.
Defect and deviation disposition register.
Per-feature readiness decision and cutover prerequisite list.''',
 '''Review every section and additive conformance item of implementation/06 against actual results.
Confirm ledger/state/tenant/security, migration, browser, chaos, load and provider evidence refer to the release candidate.
Verify capture row/byte policy, measured watchdog outcome and complete largest-scope qualification at the intended tier.
Confirm operational procedures, restore drills, secrets separation and monitoring ownership are usable.
Check role-template approvals, permission/catalog parity, safe feature defaults and source change-control records.
Keep failed/skipped/unrun tests visibly unresolved; attach precise remediation and revalidation work.
Record the source-defined reviewers and explicit exit decision before scheduling cutover.''',
 '''A missing or stale test result cannot satisfy a checklist item.
Successful documentation verification is classified separately from runtime readiness.
Unqualified daily capture capacity blocks that feature even when normal report pages work.
An unresolved source BLOCKER cannot be silently downgraded.
Every approved release capability has a matching evidence trail.''',
 '''U18 references the accepted UI/browser build and training documentation.
Launch readiness views distinguish documentary completeness from tested capability.''',
 'The existence of this checklist never marks any entry passed or any reviewer approval granted.'),
 task('E18.03','Cutover rehearsal and first-tenant configuration','Practice the launch sequence, rollback decision points and first-tenant preparation.',
 'implementation/07 infrastructure/11 infrastructure/09 docs-external/tenant/07 security/13','E18.02',
 '''Timed rehearsal script with roles, checks and abort points.
First-tenant configuration/role/limit/credential verification packet.
Backup, rollback and operator access readiness evidence.
Communication drafts and go-live command log template.''',
 '''Rehearse T-minus and T-0 steps from implementation/07 in an appropriate non-production environment.
Confirm named cutover lead, finance observer, integration operator, SRE and security escalation roles.
Verify immutable deployment artifact, migrations, backups and recovery controls before opening traffic.
Prepare first tenant branding, methods, agent accounts, float funding authority, limits and dual-holder access.
Recheck production credential/environment separation and certified capability version.
Define source abort signals and who can pause opening; rehearse rollback without financial history deletion.
Prepare factual customer/operator communications for authorized dispatch at the actual window.''',
 '''Rehearsal follows the same deployment/worker/configuration shape as intended launch.
An operator can execute pause/rollback with current permissions and retained evidence.
Missing dual holders prevents tenant activation.
First-tenant configuration contains no synthetic production money or fake certification flags.
Every abort point leads to a known contained state and verified recovery procedure.''',
 '''U18 onboarding and readiness screens match the actual launch checklist sequence.
Support links, branding, MFA and role-scoped navigation are checked for the first tenant.''',
 'A rehearsal does not authorize live financial traffic or external message dispatch.'),
 task('E18.04','Progressive opening and live verification','Open authorized production traffic in documented increments while continuously checking money and operational evidence.',
 'implementation/07 operations/01 operations/02 operations/03 domains/23','E18.03',
 '''Authorized cutover record and controlled opening sequence.
First real transaction/reconciliation evidence under approved scope.
Continuous stop/continue decision log.
Per-tenant/per-capability activation history.''',
 '''At the approved window recheck release identity, gate status, staffing and emergency controls.
Apply the source progressive-opening sequence and conservative approved limits.
Observe each authorized first deposit/withdrawal through provider finality, ledger effect, audit and reconciliation.
Monitor ambiguity, frozen work, lock/capture wait, source freshness and queue health throughout the opening.
Compare closing/control evidence to observed activity; do not broaden traffic on an unexplained mismatch.
Pause or abort on the source thresholds and preserve operator/financial evidence for investigation.
Record every capability/tenant expansion and the qualifying evidence before proceeding.''',
 '''Each observed first operation has one valid finality effect and no unaccounted balance movement.
An integrity mismatch stops further expansion and invokes the proper containment path.
Disabled capabilities remain disabled through tenant setup and credential issuance.
Old FINAL revisions stay available during delayed correction/capture work.
Cutover decisions are attributable to authorized roles with timestamps and evidence.''',
 '''U18/U15 provide real health/readiness status and clear affected-capability messages.
Customer success is shown only after the authoritative backend outcome.''',
 'These are future execution instructions subject to the source launch gates, not actions performed by generating documentation.'),
 task('E18.05','Hypercare, training and ongoing release governance','Transfer an operated system to steady-state ownership while preserving unresolved financial work and change control.',
 'implementation/07 operations/01 docs-external/agent/10 docs-external/tenant/08 docs-external/tenant/16 implementation/08 docs-external/tenant/09 docs-external/tenant/15 docs-external/web/11','E18.04',
 '''Hypercare rota, clean-day criteria and recurring operational review record.
Role-specific agent/tenant/platform training and support handover.
Validated external integration, handbook, SLA and product-copy revisions.
Post-launch backlog, incident lessons and continuing release process.''',
 '''Apply the source hypercare default only as an interim planning value until the business/cutover owner confirms it.
Review daily reconciliation, aged ambiguity/frozen/obligation work, security alerts and capture/source qualification.
Train each audience against source-derived completed UI workflows using permitted data and role access.
Validate handbooks, integration guide, onboarding and support communication against implemented behavior.
Review sales/deck/website claims against actual enabled capability, provider certification and approved service commitments.
Exit hypercare only after the source clean-day and ownership criteria have evidence; carry unresolved cases with accountable owners.
Retain incident learnings, document version control, provider recertification triggers and change-impact tests for later releases.''',
 '''No aged financial or correction case loses its owner during support handover.
Training includes conflict, recovery, permission and unavailable-state workflows, not only happy paths.
External copy never advertises an unqualified provider, commercial source or performance guarantee.
Hypercare completion has recorded criteria and owner decision rather than elapsed time alone.
A later source/contract change triggers impact review and required retesting.''',
 '''U18 owns audience-specific guides and verified screen help; U15 owns ongoing operator work.
Training assets are derived exclusively from source specifications and implemented, verified behavior.''',
 'No promise of regulatory compliance, SLA attainment or production completion follows from this planning package.')]))

out=Path(__file__).with_name('engineering-e13-e18.json')
out.write_text(json.dumps({'stages':stages},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(f'Wrote {len(stages)} stages and {sum(len(s["substages"]) for s in stages)} substages to {out.name}')
