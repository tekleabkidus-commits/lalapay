# U7 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **U7 — Withdrawals, reasons, frozen review and cancellation** only, plus the narrow integration changes its verified dependencies require.

Specify every agent and staff withdrawal interaction with explicit paid/unpaid safety and finality.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../playbook/ui/U07/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E7](../../engineering/E07/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Stage-specific review focus

1. Review assigned-agent and staff withdrawal detail, destination and payout-claim flows with current assignment and immutable destination evidence.
2. Inspect payout reference claims, issue reason selection and PROCESSING unpaid attestation so that paid/unpaid declarations cannot be confused.
3. Review reason administration including the complete protected set of eight and actor-specific system reasons; stale older prose must not remove later protected reasons.
4. Inspect staff cancellation, manual freeze and frozen investigation for exact eligibility, evidence and three independent dual-controlled exits.
5. Review post-payout exception workspaces and their owner-defined outcomes separately from unpaid cancellation or deposit reversals; Flow24 belongs here.
6. Ensure agent and player finality cards disclose only their permitted projection, without frozen-investigation details or unverified statements that funds returned.

## Failure probes that must be considered

1. Change reason/version or assignment after a reason is selected; verify refreshed explicit selection rather than submission under changed semantics.
2. Try unpaid cancellation after payout evidence or a paid claim; verify the backend refusal is faithfully rendered without a UI workaround.
3. Attempt frozen exit approval with the same decision maker or missing evidence; verify independent-actor and evidence gates remain effective.
4. Delay provider release/finality after player or staff cancellation; verify pending language does not promise successful funds return.
5. Inspect frozen/post-payout details from agent/player views; verify no staff-only evidence or internal verdict metadata leaks.

## Scope-specific repair boundaries

- Claude or Codex may correct source-backed withdrawal state/action mapping, protected-reason rendering and role-safe finality copy.
- Do not invent an unpaid attestation, manual paid override, self-approval exception or extra frozen exit to make a blocked flow complete.
- Do not expose investigation details to agent/player surfaces or equate approval, provider acknowledgement and financial finality.

## Complete substage inventory

| Substage | Required scope | Prompt / live handoff |
| --- | --- | --- |
| U7.01 — Withdrawal queues, assignment and destination | Show exactly the current assignment and safe destination access. | [Dedicated prompt](U7.01/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U7.01/SESSION-HANDOFF.md) |
| U7.02 — Payout claim and issue safety attestation | Prevent destructive action after money may have been sent. | [Dedicated prompt](U7.02/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U7.02/SESSION-HANDOFF.md) |
| U7.03 — Withdrawal reason administration and protected set | Keep action, impact and historic snapshots separate. | [Dedicated prompt](U7.03/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U7.03/SESSION-HANDOFF.md) |
| U7.04 — Staff cancellation and manual freeze | Give staff the correct intervention for each live withdrawal state. | [Dedicated prompt](U7.04/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U7.04/SESSION-HANDOFF.md) |
| U7.05 — Frozen review and three dual-controlled exits | Design one evidence workspace with exactly three governed decisions. | [Dedicated prompt](U7.05/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U7.05/SESSION-HANDOFF.md) |
| U7.06 — Post-payout exceptions and safe finality states | Expose exceptional operator resolution without showing false refunds or double credits. | [Dedicated prompt](U7.06/CLAUDE-REVIEW-PROMPT.md) · [Handoff](U7.06/SESSION-HANDOFF.md) |

Read the full description, procedures, tests and screen contracts of each selected substage. Review stage coverage across every child; mark untouched children NOT_REVIEWED. Select a dependency-ready batch using the live handoff and user scope; do not claim full-stage completion from one finished child.

## Stage acceptance gates

- Full withdrawal status/action matrix specified
- Three frozen exits and two post-payout outcomes governed
- Payout and release finality never guessed

## Recorded stage risks

- Cancellation after money sent
- Reason configuration changes silently alter chosen outcome
- Frozen investigation leaks to agent/player

## Required evidence and continuity emphasis

- Integrated E7 paid/unpaid, stale reason, frozen-exit and post-payout tests with redacted immutable evidence references.
- Separate staff, agent and player screen captures plus access tests demonstrating controlled investigation visibility.
- Keyboard/screen-reader and responsive checks for payout attestation, reason picker, severe confirmations and cancellation-pending states.

- Keep the full withdrawal status/action/reason/actor matrix, including all eight protected reasons and three frozen exits, in the session record.
- Record payout, cancellation, release, frozen review and post-payout exception evidence independently, tied to E7 behavior.
- Preserve unresolved provider finality contracts, rejected action reproductions and next required role-specific tests.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| frontend/02 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/02-AGENT-PORTAL-UX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) |
| frontend/03 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) |
| domains/10 | NORMATIVE / 2.0.0 | [docs-engineering/domains/10-WITHDRAWALS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) |
| domains/11 | NORMATIVE / 2.0.0 | [docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) |
| domains/27 | NORMATIVE / 1.0.0 | [docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) |
| api/04 | NORMATIVE / 2.0.0 | [docs-engineering/api/04-AGENT-PORTAL-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| security/08 | NORMATIVE / 1.0.0 | [docs-engineering/security/08-FILE-AND-PII-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) |
| api/09 | NORMATIVE / 1.4.0 | [docs-engineering/api/09-ERROR-CATALOG.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) |
| frontend/04 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/04-SAAS-ADMIN-UX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) |
| api/03 | NORMATIVE / 2.0.0 | [docs-engineering/api/03-INTERNAL-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) |
| domains/23 | NORMATIVE / 2.0.0 | [docs-engineering/domains/23-EMERGENCY-CONTROLS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |
| domains/25 | NORMATIVE / 1.0.0 | [docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) |
| operations/09 | OPERATIONAL / 1.5.0 | [docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) |
| api/06 | NORMATIVE / 1.1.0 | [docs-engineering/api/06-IFRAME-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
