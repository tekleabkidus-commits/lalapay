# U4.02 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **U4.02 — Lifecycle changes and disposition preview** only, plus the narrow integration changes its verified dependencies require.

Show what each lifecycle transition will do to existing work.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../../playbook/ui/U04/U4.02/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E4](../../../engineering/E04/SESSION-HANDOFF.md), [U0](../../U00/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Parent-stage review context (apply only where it intersects this substage)

1. Review agent roster, creation and detail tabs against E4 lifecycle and required fields, with activation distinguished from actual routing eligibility.
2. Inspect lifecycle action dialogs and disposition previews for current affected work, authority, version changes and session revocation behavior.
3. Review hierarchy browser, reparent preview and historical relationships without inferring parent access to child financial information or mutations.
4. Inspect agent-owned payment account creation and new-version flows for immutable historical account snapshots, masking and supported method-specific contracts.
5. Review staff payment-account approval queues and account history separately from agent forms and tenant payment-method adoption settings.
6. Keep lifecycle restrictions, emergency stops, presence and payment-account readiness distinct in badges, allowed actions and explanatory copy.

## Parent-stage failure probes (apply only where it intersects this substage)

1. Change lifecycle or hierarchy after a disposition/reparent preview opens; verify stale rejection and explicit review of refreshed consequences.
2. Create a new payment-account version during an in-flight payment; verify historical payment instructions remain bound to their original snapshot.
3. Use parent hierarchy membership to attempt child detail or account access without the required permission; verify no implicit visibility.
4. Revoke the agent session during an account change or lifecycle action; verify safe form state and no unauthorized cached detail or retry.
5. Activate an agent with other routing prerequisites absent; verify the UI does not claim the agent is ready to receive work.

## Parent-stage repair boundaries (apply only where it intersects this substage)

- Claude or Codex may correct evidenced lifecycle copy, stale preview handling, masked account displays and role-separated navigation.
- Do not rewrite account history, infer financial hierarchy permissions or invent lifecycle dispositions to complete a design.
- Do not collapse lifecycle freeze into emergency control or presence status; contract and policy changes remain explicitly tracked suggestions.

Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.

## Required deliverables to inspect or produce

- Annotated field-level screen specifications for Lifecycle action dialogs, Restricted agent banner, Session-revocation state including copy, navigation and role visibility.
- Complete state/action/error matrix for Lifecycle changes and disposition preview, traced to the cited domain owners.
- Contract fixture set for the listed lifecycle changes and disposition preview success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- Reviewable implementation handoff for Lifecycle changes and disposition preview: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Required implementation behavior to check

1. Create an explicit field-to-projection, action-to-command and permission mapping for Lifecycle action dialogs, Restricted agent banner, Session-revocation state. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Bind each transition and allowed work action to domains/02 matrix including PENDING, ACTIVE, SUSPENDED, BLOCKED and RISK_FROZEN.
3. Show block/risk-freeze severe dialogs with consequence and session effects; never add a generic force-active button.
4. Distinguish suspension from emergency exclusion and risk-release from debt outcome.
5. Risk workflows offer only sanctioned BLOCKED/RISK_FROZEN consequences; verify each affected transaction follows its owning state.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Required acceptance outcomes

| Stable test ID | Expected observable outcome |
| --- | --- |
| U4.02-AC01 | BLOCKED/RISK_FROZEN revoke agent sessions instead of rendering stale editable portal. |
| U4.02-AC02 | SUSPENDED permission exceptions follow the exact source matrix. |
| U4.02-AC03 | Releasing one restriction leaves independent stop/debt/lifecycle restrictions visible. |
| U4.02-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. |
| U4.02-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. |

Treat these as required scenarios, not evidence that tests were executed. Add justified regression cases for confirmed defects; retain existing IDs and distinguish added cases.

## Work-package boundary

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action.

## UI and integration handoff

- Assign Lifecycle action dialogs, Restricted agent banner, Session-revocation state to Authorized tenant lifecycle/risk staff; affected agents; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: current and proposed lifecycle|reason|per-state open-work disposition|evidence|MFA requirement|remaining independent restrictions. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

### Screen contract U4.02-SC01: Lifecycle action dialogs

**Actors**

Authorized tenant lifecycle/risk staff; affected agents

**Fields**

- current and proposed lifecycle
- reason
- per-state open-work disposition
- evidence
- MFA requirement
- remaining independent restrictions

**Actions**

- Review transition
- Submit permitted status action
- Inspect resulting work
- Request separate release

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- BLOCKED/RISK_FROZEN revoke agent sessions instead of rendering stale editable portal.
- SUSPENDED permission exceptions follow the exact source matrix.
- Releasing one restriction leaves independent stop/debt/lifecycle restrictions visible.

**Permissions**

Use canonical security/03 and security/13 permissions for the owning surface; derive agent actions from lifecycle, current assignment and explicit allowances. A missing per-action mapping is a contract gate, never a new inferred permission.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U4.02-SC02: Restricted agent banner

**Actors**

agent-portal: own still-authenticated agent in a lifecycle state permitting session

**Fields**

- own lifecycle
- safe restriction explanation
- permitted work summary
- support link

**Actions**

- Read restriction explanation
- Open only remaining permitted own work
- Contact tenant support

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- BLOCKED/RISK_FROZEN revoke agent sessions instead of rendering stale editable portal.
- SUSPENDED permission exceptions follow the exact source matrix.
- Releasing one restriction leaves independent stop/debt/lifecycle restrictions visible.

**Permissions**

Own lifecycle projection; BLOCKED/RISK_FROZEN sessions are revoked, not editable pages.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U4.02-SC03: Session-revocation state

**Actors**

agent-portal: agent whose session was revoked

**Fields**

- generic revoked-session message
- safe support link

**Actions**

- Return to login
- Open safe public support

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.
- Scope check: render only this screen's declared application/actor action set; another realm's actions are absent, and direct requests remain server-denied.

**Validation**

- BLOCKED/RISK_FROZEN revoke agent sessions instead of rendering stale editable portal.
- SUSPENDED permission exceptions follow the exact source matrix.
- Releasing one restriction leaves independent stop/debt/lifecycle restrictions visible.

**Permissions**

No authenticated operational commands after revocation.

**Api**

Use the matching api/03 SaaS, api/04 agent, api/05 backoffice or api/06 checkout owner section. Compact catalog groups require exact route/DTO/error/pagination ratification before integration; do not infer URLs from a screen name.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


## Parent-stage evidence and continuity context (apply only where it intersects this substage)

- Integrated immutable-account and lifecycle-preview tests tied to E4 server behavior and the reviewed UI revision.
- Redacted role/hierarchy access tests showing permitted parent navigation separately from denied child financial information.
- Accessible interaction evidence for roster filters, hierarchy navigation, approval queues and narrow-screen account/lifecycle dialogs.

- Record implementation and evidence for each lifecycle action, hierarchy change and payment-account version transition.
- Carry forward exact E4 preview/action contracts, authority dependencies and any unresolved method-specific account requirements.
- Identify which agent/staff screens are design-only, connected to real contracts or fully exercised across stale and revoked states.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| frontend/02 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/02-AGENT-PORTAL-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) |
| frontend/03 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) |
| domains/02 | NORMATIVE / 2.0.0 | [docs-engineering/domains/02-AGENTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) |
| domains/03 | NORMATIVE / 2.0.0 | [docs-engineering/domains/03-AGENT-HIERARCHY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/03-AGENT-HIERARCHY.md) |
| domains/04 | NORMATIVE / 1.0.0 | [docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) |
| api/04 | NORMATIVE / 2.0.0 | [docs-engineering/api/04-AGENT-PORTAL-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| domains/23 | NORMATIVE / 2.0.0 | [docs-engineering/domains/23-EMERGENCY-CONTROLS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
