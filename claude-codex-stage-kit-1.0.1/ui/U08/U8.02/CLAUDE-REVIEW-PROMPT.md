# U8.02 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **U8.02 — Manual history and late-payment investigation** only, plus the narrow integration changes its verified dependencies require.

Keep manual payments structurally distinct and explain supersede links.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../../playbook/ui/U08/U8.02/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E8](../../../engineering/E08/SESSION-HANDOFF.md), [U0](../../U00/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Parent-stage review context (apply only where it intersects this substage)

1. Review manual player lookup, input/review/MFA and own versus tenant histories; linked late-payment recovery must follow ratified eligibility and retain the FAILED_PROVIDER source conflict until resolved.
2. Inspect agent funding top-up/cash-out request wizards and timelines separately from float execution; a submitted request is not a reserve or completed money movement.
3. Review funding reviewer rejection, first approval and independent checker as distinct actors/actions; upload completion and scan-clean review gates must follow the funding-specific contract.
4. Inspect parent/direct-child recipient eligibility, private signed preview and MFA confirmation without revealing child debt or internal account/obligation versions in visible or accessibility text.
5. Review transfer receipts, uncertain-result recovery and staff transfer browser separately; changed consequences require a refreshed server preview and explicit reconfirmation.
6. Inspect transfer policy, risk-recipient exception and full correction workbenches against E8 prerequisites and explicit enablement; no transfer may become enabled merely because its design is complete.
7. Track the unresolved transfer preview-refresh DTO rather than inventing another route or turning immutable drafts into mutable commands.

## Parent-stage failure probes (apply only where it intersects this substage)

1. Try linked manual recovery for a source-conflicted eligibility case; verify the affected branch stays pending a decision without an unlinked credit workaround.
2. Submit funding with incomplete proof, then inspect uploaded-but-unscanned proof at later gates; verify the distinct source-defined submission and review outcomes.
3. Change hierarchy, either-party stop, permission, policy or availability after a transfer preview; verify stale rejection and refreshed explicit confirmation.
4. Lose a transfer confirmation response, refresh and retry unchanged intent; verify one authoritative outcome rather than duplicate posting.
5. Inspect transfer preview DOM, tooltips, screen-reader text and logs for child debt or private intent/impact metadata leakage.

## Parent-stage repair boundaries (apply only where it intersects this substage)

- Claude or Codex may fix evidenced wizard, proof-state, preview privacy and uncertain-result defects while preserving E8 financial invariants.
- Do not invent partial corrections, permissive recovery eligibility, transfer limits, debt disclosure or default enablement; unresolved policy/contract choices remain separately recorded.
- Do not use generic all-files-clean-before-submit behavior in place of the funding owner rules or collapse maker/reviewer/checker responsibilities.

Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.

## Required deliverables to inspect or produce

- Annotated field-level screen specifications for Own manual history, Tenant manual deposits, Linked late-payment detail including copy, navigation and role visibility.
- Complete state/action/error matrix for Manual history and late-payment investigation, traced to the cited domain owners.
- Contract fixture set for the listed manual history and late-payment investigation success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- Reviewable implementation handoff for Manual history and late-payment investigation: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Required implementation behavior to check

1. Create an explicit field-to-projection, action-to-command and permission mapping for Own manual history, Tenant manual deposits, Linked late-payment detail. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Give manual records separate navigation/data sources rather than inserting them in routed queues.
3. Display late-payment original ref, original terminal state and new MD outcome side by side.
4. Show supersede flag/evidence where owner requires, without deleting or relabeling prior history.
5. Link report source separation and performance exclusion with user-facing explanations.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Required acceptance outcomes

| Stable test ID | Expected observable outcome |
| --- | --- |
| U8.02-AC01 | Expired DP plus confirmed MD remains two linked immutable records. |
| U8.02-AC02 | Manual history cannot inflate routed completion/performance counters. |
| U8.02-AC03 | Foreign agent related-deposit ref is not listed or revealed. |
| U8.02-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. |
| U8.02-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. |

Treat these as required scenarios, not evidence that tests were executed. Add justified regression cases for confirmed defects; retain existing IDs and distinguish added cases.

## Work-package boundary

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action.

## UI and integration handoff

- Assign Own manual history, Tenant manual deposits, Linked late-payment detail to Own agent; permitted tenant staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: MD ref/status|manual amount|provider finality|related DP link|reason|supersede flag|proof permission|staff/agent actor. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

### Screen contract U8.02-SC01: Own manual history

**Actors**

agent-portal: own agent

**Fields**

- own MD ref/status/amount
- related own DP
- safe provider-pending/final outcome
- own reason/proof availability

**Actions**

- Filter own MD history
- Open own MD detail
- Open permitted linked dead DP

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- Expired DP plus confirmed MD remains two linked immutable records.
- Manual history cannot inflate routed completion/performance counters.
- Foreign agent related-deposit ref is not listed or revealed.

**Permissions**

Own manual rows under api/04; no staff report access.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U8.02-SC02: Tenant manual deposits

**Actors**

backoffice: tenant staff with manual_deposits.view

**Fields**

- MD ref/status/amount
- agent
- source=manual
- related DP
- supersede flag
- staff-permitted evidence

**Actions**

- Filter tenant MD list
- Open staff MD detail
- Open separately permitted report

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- Expired DP plus confirmed MD remains two linked immutable records.
- Manual history cannot inflate routed completion/performance counters.
- Foreign agent related-deposit ref is not listed or revealed.

**Permissions**

manual_deposits.view; report/export/evidence separate.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U8.02-SC03: Agent linked late-payment detail

**Actors**

agent-portal: own agent

**Fields**

- own DP/MD refs
- original dead DP status
- new MD outcome
- actual credited amount
- safe supersede notice

**Actions**

- Inspect own immutable DP/MD link
- Open permitted own evidence
- Return to own history

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- Expired DP plus confirmed MD remains two linked immutable records.
- Manual history cannot inflate routed completion/performance counters.
- Foreign agent related-deposit ref is not listed or revealed.

**Permissions**

Own related DP and MD records only; manual create requires separate allowance.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U8.02-SC04: Staff linked late-payment detail

**Actors**

backoffice: tenant staff with both relevant transaction read permissions

**Fields**

- tenant DP/MD refs
- agent
- original terminal state
- manual outcome
- staff-safe supersede/evidence facts

**Actions**

- Inspect immutable DP/MD chronology
- Reveal permitted evidence
- Open governed owner page

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- Expired DP plus confirmed MD remains two linked immutable records.
- Manual history cannot inflate routed completion/performance counters.
- Foreign agent related-deposit ref is not listed or revealed.

**Permissions**

deposits.view/manual_deposits.view and separate proof permissions.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


## Parent-stage evidence and continuity context (apply only where it intersects this substage)

- E8-integrated manual/funding/transfer results proving correct intent, independent approval and source-specific evidence handling.
- Redacted privacy inspection and role-separated agent, finance reviewer, checker and staff transfer screenshots.
- Integrated stale-preview, either-party-stop and uncertain-response traces plus keyboard/mobile confirmation tests.

- Record manual deposits, funding and transfers as separate work streams with their own prerequisite, design, integration and evidence status.
- Carry forward proof gates, preview-token handling, current limits/feature state and every unresolved linkage or refresh contract without exposing secrets.
- List each tested financial refusal/race and remaining full-correction or approval scenario with exact next reproducible action.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| frontend/02 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/02-AGENT-PORTAL-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) |
| frontend/03 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) |
| domains/09 | NORMATIVE / 1.1.0 | [docs-engineering/domains/09-MANUAL-DEPOSITS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) |
| domains/29 | NORMATIVE / 2.0.0 | [docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) |
| domains/31 | NORMATIVE / 1.0.0 | [docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) |
| domains/28 | NORMATIVE / 2.0.0 | [docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) |
| api/04 | NORMATIVE / 2.0.0 | [docs-engineering/api/04-AGENT-PORTAL-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| domains/20 | NORMATIVE / 2.1.0 | [docs-engineering/domains/20-REPORTING.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
