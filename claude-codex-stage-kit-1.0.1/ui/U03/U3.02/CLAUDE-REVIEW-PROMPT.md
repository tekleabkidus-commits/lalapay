# U3.02 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **U3.02 — Ledger, entries and own statement navigation** only, plus the narrow integration changes its verified dependencies require.

Expose immutable signed history, its source and balance readback.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../../playbook/ui/U03/U3.02/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E3](../../../engineering/E03/SESSION-HANDOFF.md), [U0](../../U00/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Parent-stage review context (apply only where it intersects this substage)

1. Inspect agent dashboard and commitments presentation for the four distinct float numbers and authoritative units/basis; obligations must not be netted into available money by the client.
2. Review own-agent ledger versus staff agent-ledger screens and entry detail for separate read permissions, immutable provenance and safe statement navigation.
3. Review staff top-up, deduction, adjustment and full-reversal forms separately, including reason/evidence, approval requirements and authoritative operation receipts.
4. Inspect pending reversals, full obligation creation, explicit recovery evaluation and risk-release review for distinct domain states and no implied automatic financial recovery.
5. Review manual externally calculated commission credit, batch/period history and reporting; require the missing exact command/period contract and do not introduce a calculation engine.
6. Check E3 integration and the own-agent statement contract gap; provider credential-lineage statements and all-agent control reports are not agent entitlements.

## Parent-stage failure probes (apply only where it intersects this substage)

1. Provide fixtures where book balance, reservations, risk/other commitments and available float differ; verify labels and no client-generated spendable balance.
2. Lose the response to a financial posting or receive approval-pending; verify no premature receipt, balance update or repeated new intent.
3. Open another agent's entry reference with own-agent authority; verify safe denial without leaking balances or staff actions.
4. Reject a full reversal or obligation evaluation on changed facts; verify refreshed consequences and preservation of the prior immutable ledger.
5. Submit a commission form without a ratified period/batch identity or with duplicate intent; verify the UI does not fabricate contract fields or duplicate credits.

## Parent-stage repair boundaries (apply only where it intersects this substage)

- Claude or Codex may fix source-backed money formatting, field provenance, ledger scope and command-state defects with focused regression evidence.
- Do not add balance editing, partial reversal, netted obligation arithmetic or automatic commission calculation outside the owning source contracts.
- Do not grant staff mutations to agent views or integrate guessed commission/statement endpoints; record the exact pending contract instead.

Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.

## Required deliverables to inspect or produce

- Annotated field-level screen specifications for Agent ledger, Staff agent ledger, Ledger entry detail including copy, navigation and role visibility.
- Complete state/action/error matrix for Ledger, entries and own statement navigation, traced to the cited domain owners.
- Contract fixture set for the listed ledger, entries and own statement navigation success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- Reviewable implementation handoff for Ledger, entries and own statement navigation: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Required implementation behavior to check

1. Create an explicit field-to-projection, action-to-command and permission mapping for Agent ledger, Staff agent ledger, Ledger entry detail. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. List all twelve entry types including exception credit, both adjustment signs, both reversal signs and transfer IN/OUT.
3. Explain entry/source links, counterpart receipt and reversal chain without editing history.
4. Use server pagination and shared decimal formatting; history filters preserve persisted time basis.
5. Link issued daily statements to U14 immutable-publication work; do not label a live ledger list FINAL.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Required acceptance outcomes

| Stable test ID | Expected observable outcome |
| --- | --- |
| U3.02-AC01 | Every twelve-type fixture renders its correct signed amount and source. |
| U3.02-AC02 | A reversal leaves the original entry visible and unchanged. |
| U3.02-AC03 | Agent opens only own transfer leg and own recovery entries; staff access remains scoped. |
| U3.02-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. |
| U3.02-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. |

Treat these as required scenarios, not evidence that tests were executed. Add justified regression cases for confirmed defects; retain existing IDs and distinguish added cases.

## Work-package boundary

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action.

## UI and integration handoff

- Assign Agent ledger, Staff agent ledger, Ledger entry detail to Own agent; staff holding balance/ledger permissions; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: entry public ref|one of twelve entry types|signed exact-scale amount|currency|posting time|balance_after|transaction/FT/operation link|reversal linkage|date window|revision when issued. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

### Screen contract U3.02-SC01: Agent ledger

**Actors**

agent-portal: own agent

**Fields**

- entry public ref
- typed signed amount/currency
- posting time
- own balance_after
- permitted source/transfer link
- reversal linkage
- selected date basis

**Actions**

- Filter own ledger
- Open own entry
- Request own masked export only when owning contract permits

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- Every twelve-type fixture renders its correct signed amount and source.
- A reversal leaves the original entry visible and unchanged.
- Agent opens only own transfer leg and own recovery entries; staff access remains scoped.

**Permissions**

api/04 own-account ledger; no staff ledger operations.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U3.02-SC02: Staff agent ledger

**Actors**

backoffice: tenant staff holding agents.view_ledger and separately agents.view_balance as needed

**Fields**

- agent identity
- entry public ref
- typed signed amount/currency
- posting time
- own balance_after
- permitted source/transfer link
- reversal linkage
- selected date basis

**Actions**

- Filter permitted agent ledger
- Open permitted entry
- Request masked export if ledger.export

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- Every twelve-type fixture renders its correct signed amount and source.
- A reversal leaves the original entry visible and unchanged.
- Agent opens only own transfer leg and own recovery entries; staff access remains scoped.

**Permissions**

agents.view_ledger; agents.view_balance for balances; ledger.export separately; no implied mutation.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U3.02-SC03: Own ledger entry detail

**Actors**

agent-portal: own agent

**Fields**

- entry public ref
- typed signed amount/currency
- posting time
- own balance_after
- permitted source/transfer link
- reversal linkage
- selected date basis

**Actions**

- Open permitted own source
- Return to own ledger

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- Every twelve-type fixture renders its correct signed amount and source.
- A reversal leaves the original entry visible and unchanged.
- Agent opens only own transfer leg and own recovery entries; staff access remains scoped.

**Permissions**

Self-account scope only; source links are separately authorized.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U3.02-SC04: Staff ledger entry detail

**Actors**

backoffice: permitted tenant ledger viewer

**Fields**

- agent identity
- entry public ref
- typed signed amount/currency
- posting time
- own balance_after
- permitted source/transfer link
- reversal linkage
- selected date basis

**Actions**

- Inspect immutable entry
- Open separately permitted original/source
- Return to ledger

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- Every twelve-type fixture renders its correct signed amount and source.
- A reversal leaves the original entry visible and unchanged.
- Agent opens only own transfer leg and own recovery entries; staff access remains scoped.

**Permissions**

agents.view_ledger; balances/evidence require independent rights.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


## Parent-stage evidence and continuity context (apply only where it intersects this substage)

- E3-integrated ledger and posting tests with exact input/output assertions and authoritative transaction or receipt references in redacted form.
- Role-separated agent/staff screenshots and permission-denial traces for ledger detail, reversals and commission controls.
- Keyboard and responsive checks for long amounts, negative/refusal states, obligation detail and ambiguous financial results.

- List every displayed financial number's server field, basis and freshness, plus any unresolved projection contract.
- Separate ledger read completion from each money-command and obligation workflow's implementation and executed evidence.
- Carry forward commission and own-statement contract gaps, test fixtures, changed-intent rules and confirmed versus suspected defects.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| frontend/02 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/02-AGENT-PORTAL-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) |
| frontend/03 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) |
| domains/05 | NORMATIVE / 2.0.0 | [docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) |
| domains/06 | NORMATIVE / 2.0.0 | [docs-engineering/domains/06-PENDING-REVERSALS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) |
| backend/11 | NORMATIVE / 1.0.1 | [docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) |
| api/04 | NORMATIVE / 2.0.0 | [docs-engineering/api/04-AGENT-PORTAL-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
