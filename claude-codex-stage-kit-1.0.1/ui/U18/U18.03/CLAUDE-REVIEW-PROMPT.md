# U18.03 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **U18.03 — Agent operating handbook and contextual help** only, plus the narrow integration changes its verified dependencies require.

Provide task-level guidance matching each real screen and financial refusal.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../../playbook/ui/U18/U18.03/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E18](../../../engineering/E18/SESSION-HANDOFF.md), [U0](../../U00/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Parent-stage review context (apply only where it intersects this substage)

1. Review SaaS tenant creation, onboarding checklist and detail/health/settings for explicit core readiness and separately gated optional features.
2. Inspect suspension, reactivation and offboarding reviews for unresolved work, obligations, retained history and current authorized access rather than cosmetic completion.
3. Review agent quick-start and contextual deposit/withdrawal/funding/transfer/statement help against actual implemented behavior, including refusal and uncertain-result recovery.
4. Inspect tenant-role, finance/risk maker-checker and SaaS operator training for correct authority, distinct actor practice and source-defined escalation paths.
5. Review launch evidence packet, support handover and issue intake against four independently versioned apps and matching API compatibility evidence.
6. Keep provider, business, policy, security and operational gates separate; application documentation and AI review do not constitute real launch approval or executed training.

## Parent-stage failure probes (apply only where it intersects this substage)

1. Onboard a tenant with missing provider certification, transfer limits or commercial sources; verify core and optional readiness remain distinct and missing items stay visible.
2. Suspend/offboard a tenant with unresolved obligations, in-flight work or retained statements; verify truthful disposition and authorized historical access.
3. Follow the training instructions against the actual role using a refused or ambiguous transaction; verify help does not promise unavailable actions or finality.
4. Change one application/API version or leave a required scenario unexecuted; verify the launch checklist detects compatibility/evidence gaps.
5. Submit a post-launch issue with sensitive evidence; verify the documented intake requests safe redacted reproducible facts rather than credentials or unsupported workarounds.

## Parent-stage repair boundaries (apply only where it intersects this substage)

- Claude or Codex may fix evidenced onboarding UI, contextual help, training accuracy and support handover gaps in local reviewable changes.
- Do not authorize go-live, enable policy-gated features, waive unresolved financial/security evidence or claim production deployment from this documentation task.
- Do not erase obligations/history in offboarding or invent staff escalation permissions; broader operational suggestions remain proposals with owners.

Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.

## Required deliverables to inspect or produce

- Annotated field-level screen specifications for Agent quick-start, Contextual deposit/withdrawal help, Funding/transfer/statement help, Support contact including copy, navigation and role visibility.
- Complete state/action/error matrix for Agent operating handbook and contextual help, traced to the cited domain owners.
- Contract fixture set for the listed agent operating handbook and contextual help success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- Reviewable implementation handoff for Agent operating handbook and contextual help: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Required implementation behavior to check

1. Create an explicit field-to-projection, action-to-command and permission mapping for Agent quick-start, Contextual deposit/withdrawal help, Funding/transfer/statement help, Support contact. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Create separate training for exact/custom/PNF, paid-versus-unpaid withdrawal claim, late manual and bank-app return.
3. Explain four float numbers, no offline financial queue, refresh behavior and meaning of provider-pending versus confirmed.
4. Cover funding upload-versus-scan, APPROVED-versus-EXECUTED, transfer privacy/net recovery and statement Open/Closing/Final/corrections.
5. Include screenshots only after actual implementation matches accepted UI; documentation mocks remain labeled unimplemented.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Required acceptance outcomes

| Stable test ID | Expected observable outcome |
| --- | --- |
| U18.03-AC01 | Agent practice never suggests lower false amount to bypass cap. |
| U18.03-AC02 | Paid withdrawal training directs real payout reference, not cancel/redirect. |
| U18.03-AC03 | Handbook example does not expose child debt, promise gross spendable transfer or treat Telegram as authority. |
| U18.03-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. |
| U18.03-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. |

Treat these as required scenarios, not evidence that tests were executed. Add justified regression cases for confirmed defects; retain existing IDs and distinguish added cases.

## Work-package boundary

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action.

## UI and integration handoff

- Assign Agent quick-start, Contextual deposit/withdrawal help, Funding/transfer/statement help, Support contact to Agents and sub-agents; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: screen/action context|server state meaning|verification instructions|safe refusal guidance|support ref|device/network tips|optional feature availability. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

### Screen contract U18.03-SC01: Agent quick-start

**Actors**

Agents and sub-agents

**Fields**

- screen/action context
- server state meaning
- verification instructions
- safe refusal guidance
- support ref
- device/network tips
- optional feature availability

**Actions**

- Read contextual guide
- Open current work
- Contact tenant support
- Practice synthetic scenario

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- Agent practice never suggests lower false amount to bypass cap.
- Paid withdrawal training directs real payout reference, not cancel/redirect.
- Handbook example does not expose child debt, promise gross spendable transfer or treat Telegram as authority.

**Permissions**

Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U18.03-SC02: Contextual deposit/withdrawal help

**Actors**

Agents and sub-agents

**Fields**

- screen/action context
- server state meaning
- verification instructions
- safe refusal guidance
- support ref
- device/network tips
- optional feature availability

**Actions**

- Read contextual guide
- Open current work
- Contact tenant support
- Practice synthetic scenario

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- Agent practice never suggests lower false amount to bypass cap.
- Paid withdrawal training directs real payout reference, not cancel/redirect.
- Handbook example does not expose child debt, promise gross spendable transfer or treat Telegram as authority.

**Permissions**

Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U18.03-SC03: Funding/transfer/statement help

**Actors**

Agents and sub-agents

**Fields**

- screen/action context
- server state meaning
- verification instructions
- safe refusal guidance
- support ref
- device/network tips
- optional feature availability

**Actions**

- Read contextual guide
- Open current work
- Contact tenant support
- Practice synthetic scenario

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- Agent practice never suggests lower false amount to bypass cap.
- Paid withdrawal training directs real payout reference, not cancel/redirect.
- Handbook example does not expose child debt, promise gross spendable transfer or treat Telegram as authority.

**Permissions**

Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U18.03-SC04: Support contact

**Actors**

Agents and sub-agents

**Fields**

- screen/action context
- server state meaning
- verification instructions
- safe refusal guidance
- support ref
- device/network tips
- optional feature availability

**Actions**

- Read contextual guide
- Open current work
- Contact tenant support
- Practice synthetic scenario

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- Agent practice never suggests lower false amount to bypass cap.
- Paid withdrawal training directs real payout reference, not cancel/redirect.
- Handbook example does not expose child debt, promise gross spendable transfer or treat Telegram as authority.

**Permissions**

Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


## Parent-stage evidence and continuity context (apply only where it intersects this substage)

- E18-integrated onboarding/lifecycle tests and role-specific walkthrough evidence against the actual reviewed build.
- Versioned four-app launch matrix, compatibility results and linked source/business/provider/security gate evidence with missing items explicit.
- Accessible screenshots and observed training/support exercises covering failures, uncertain finality and retained-history access.

- Record actual build/app/API versions, completed training/evidence and remaining core versus optional launch blockers separately.
- Carry forward tenant lifecycle disposition, support/runbook owners, approved help content and unresolved operational decisions.
- Leave a precise next-session action list for each outstanding launch or handover item, with required evidence and no assumed approvals.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| frontend/02 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/02-AGENT-PORTAL-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) |
| frontend/03 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) |
| frontend/04 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/04-SAAS-ADMIN-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) |
| implementation/06 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) |
| implementation/07 | NORMATIVE / 2.0.0 | [docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md) |
| docs-external/tenant/07 | EXTERNAL / 2.0.0 | [docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md](../../../playbook/reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) |
| docs-external/tenant/08 | EXTERNAL / 2.0.0 | [docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md](../../../playbook/reference/baseline-2.1.0/docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md) |
| docs-external/agent/10 | EXTERNAL / 2.0.0 | [docs-external/agent/10-AGENT-HANDBOOK.md](../../../playbook/reference/baseline-2.1.0/docs-external/agent/10-AGENT-HANDBOOK.md) |
| domains/08 | NORMATIVE / 2.0.0 | [docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) |
| domains/29 | NORMATIVE / 2.0.0 | [docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) |
| domains/31 | NORMATIVE / 1.0.0 | [docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
