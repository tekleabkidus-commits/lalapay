# U4 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.0 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **U4 — Agents, hierarchy and payment accounts** only, plus the narrow integration changes its verified dependencies require.

Specify safe roster, lifecycle, hierarchy and immutable account-management surfaces.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../playbook/ui/U04/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E4](../../engineering/E04/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Stage-specific review focus

1. Review agent roster, creation and detail tabs against E4 lifecycle and required fields, with activation distinguished from actual routing eligibility.
2. Inspect lifecycle action dialogs and disposition previews for current affected work, authority, version changes and session revocation behavior.
3. Review hierarchy browser, reparent preview and historical relationships without inferring parent access to child financial information or mutations.
4. Inspect agent-owned payment account creation and new-version flows for immutable historical account snapshots, masking and supported method-specific contracts.
5. Review staff payment-account approval queues and account history separately from agent forms and tenant payment-method adoption settings.
6. Keep lifecycle restrictions, emergency stops, presence and payment-account readiness distinct in badges, allowed actions and explanatory copy.

## Failure probes that must be considered

1. Change lifecycle or hierarchy after a disposition/reparent preview opens; verify stale rejection and explicit review of refreshed consequences.
2. Create a new payment-account version during an in-flight payment; verify historical payment instructions remain bound to their original snapshot.
3. Use parent hierarchy membership to attempt child detail or account access without the required permission; verify no implicit visibility.
4. Revoke the agent session during an account change or lifecycle action; verify safe form state and no unauthorized cached detail or retry.
5. Activate an agent with other routing prerequisites absent; verify the UI does not claim the agent is ready to receive work.

## Scope-specific repair boundaries

- Claude or Codex may correct evidenced lifecycle copy, stale preview handling, masked account displays and role-separated navigation.
- Do not rewrite account history, infer financial hierarchy permissions or invent lifecycle dispositions to complete a design.
- Do not collapse lifecycle freeze into emergency control or presence status; contract and policy changes remain explicitly tracked suggestions.

## Complete substage inventory

| Substage | Required scope | Prompt / live handoff |
| --- | --- | --- |
| U4.01 — Agent roster, creation and detail workspace | Give staff a scoped operational record for each agent. | [Dedicated prompt](U4.01/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U4.01/SESSION-HANDOFF.md) |
| U4.02 — Lifecycle changes and disposition preview | Show what each lifecycle transition will do to existing work. | [Dedicated prompt](U4.02/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U4.02/SESSION-HANDOFF.md) |
| U4.03 — Hierarchy history and reparenting | Make current direct relationships and historical effective parents explicit. | [Dedicated prompt](U4.03/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U4.03/SESSION-HANDOFF.md) |
| U4.04 — Agent payment account management | Allow versioned account changes while preserving live deposit snapshots. | [Dedicated prompt](U4.04/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U4.04/SESSION-HANDOFF.md) |
| U4.05 — Staff account approvals and method adoption | Give staff controlled account review and tenant payment-method settings. | [Dedicated prompt](U4.05/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U4.05/SESSION-HANDOFF.md) |

Read the full description, procedures, tests and screen contracts of each selected substage. Review stage coverage across every child; mark untouched children NOT_REVIEWED. Select a dependency-ready batch using the live handoff and user scope; do not claim full-stage completion from one finished child.

## Stage acceptance gates

- Every lifecycle/action matrix is represented
- Account snapshot/version contract verified
- Hierarchy creates no implicit permissions

## Recorded stage risks

- Lifecycle and emergency stop confused
- Account edits rewrite live payment details
- Hierarchy interpreted as financial visibility

## Required evidence and continuity emphasis

- Integrated immutable-account and lifecycle-preview tests tied to E4 server behavior and the reviewed UI revision.
- Redacted role/hierarchy access tests showing permitted parent navigation separately from denied child financial information.
- Accessible interaction evidence for roster filters, hierarchy navigation, approval queues and narrow-screen account/lifecycle dialogs.

- Record implementation and evidence for each lifecycle action, hierarchy change and payment-account version transition.
- Carry forward exact E4 preview/action contracts, authority dependencies and any unresolved method-specific account requirements.
- Identify which agent/staff screens are design-only, connected to real contracts or fully exercised across stale and revoked states.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| frontend/02 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/02-AGENT-PORTAL-UX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) |
| frontend/03 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) |
| domains/02 | NORMATIVE / 2.0.0 | [docs-engineering/domains/02-AGENTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) |
| domains/03 | NORMATIVE / 2.0.0 | [docs-engineering/domains/03-AGENT-HIERARCHY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/03-AGENT-HIERARCHY.md) |
| domains/04 | NORMATIVE / 1.0.0 | [docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) |
| api/04 | NORMATIVE / 2.0.0 | [docs-engineering/api/04-AGENT-PORTAL-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| domains/23 | NORMATIVE / 2.0.0 | [docs-engineering/domains/23-EMERGENCY-CONTROLS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |
| domains/31 | NORMATIVE / 1.0.0 | [docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) |
| backend/09 | NORMATIVE / 2.0.0 | [docs-engineering/backend/09-FILE-STORAGE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) |
| frontend/04 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/04-SAAS-ADMIN-UX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
