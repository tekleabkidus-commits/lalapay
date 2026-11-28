# E10 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **E10 — Live routing, presence and operational eligibility** only, plus the narrow integration changes its verified dependencies require.

Replace deterministic test candidate ports with live Redis-backed presence and shared two-stage routing while preserving all E6/E7 in-lock financial and eligibility guards.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../playbook/engineering/E10/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E7](../E07/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Stage-specific review focus

1. Inspect server-timed tenant-scoped multi-device presence, grace windows and honest derived lifecycle/emergency restrictions.
2. Verify every routing hard gate occurs in prefilter and again under commit locks; Redis/presence cannot override PostgreSQL AVAILABLE or current lifecycle.
3. Review deposit versus withdrawal eligibility, method/account availability, caps, parent lineage and provider/feature/emergency conditions.
4. Check versioned weighted selection, stable audit attribution, fairness configuration and exclusion of invented cash liquidity or hardcoded rank policy.
5. Trace routing retries/exhaustion, held withdrawal windows and redirect-chain exclusions without duplicate assignment/exposure.
6. Confirm real routing replaces deterministic E6/E7 fixtures and Redis outage refuses new routing while existing assignments/provider recovery stay operable.

## Failure probes that must be considered

1. Race 100 candidate assignments against a hot account and stale prefilter availability; commit guards must prevent over-reservation.
2. Disconnect Redis after candidate selection or expire one device while another is active; derived presence and outage posture must match source rules.
3. Change lifecycle, payment account, feature, hierarchy or emergency stop between prefilter and commit; stale eligibility cannot bind an assignment.
4. Exhaust candidates during a held withdrawal and retry a redirect chain; preserve hold/recovery semantics without choosing an excluded agent.
5. Change ranking weight policy during selection and replay the audit; the selected policy/version must remain explainable without changing financial correctness.

## Scope-specific repair boundaries

- Fix central eligibility, presence derivation and candidate/commit integration locally; measure fairness separately from money invariants.
- Do not bypass hard gates when Redis is missing, substitute cached balance truth or create a physical-cash liquidity subsystem.
- Do not cancel assigned work because presence drops or treat emergency stop as lifecycle freeze.
- Keep numeric weights and business capacity targets versioned and source/owner-approved rather than inventing new policy.

## Complete substage inventory

| Substage | Required scope | Prompt / live handoff |
| --- | --- | --- |
| E10.01 — Presence state engine, devices and authenticated inputs | Derive one honest agent availability state from tenant-scoped server-timed device signals. | [Dedicated prompt](E10.01/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E10.01/SESSION-HANDOFF.md) |
| E10.02 — Grace windows, outage posture and presence analytics | Handle real mobile work patterns while proving fail-closed new routing and durable aggregate accuracy. | [Dedicated prompt](E10.02/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E10.02/SESSION-HANDOFF.md) |
| E10.03 — Shared deposit and withdrawal eligibility gates | Implement the canonical hard-gate set as one reusable policy object evaluated both before and during binding. | [Dedicated prompt](E10.03/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E10.03/SESSION-HANDOFF.md) |
| E10.04 — Weighted candidate selection and stable policy evaluation | Choose among eligible agents using versioned configurable weights without coupling fairness to financial correctness. | [Dedicated prompt](E10.04/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E10.04/SESSION-HANDOFF.md) |
| E10.05 — Routing retries, exhaustion and assignment integration | Complete operational routing for new deposits, held withdrawals and redirected withdrawal chains. | [Dedicated prompt](E10.05/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E10.05/SESSION-HANDOFF.md) |
| E10.06 — Routing/presence concurrency qualification and operational handoff | Demonstrate that live routing degrades safely and accurately reflects configured agent capacity and availability. | [Dedicated prompt](E10.06/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E10.06/SESSION-HANDOFF.md) |

Read the full description, procedures, tests and screen contracts of each selected substage. Review stage coverage across every child; mark untouched children NOT_REVIEWED. Select a dependency-ready batch using the live handoff and user scope; do not claim full-stage completion from one finished child.

## Stage acceptance gates

- All hard gates are implemented once and exercised both in prefilter and in-lock commit paths.
- Redis loss rejects new routing while existing assignments and provider recovery remain unaffected.
- Production candidate selection replaces all E6/E7 deterministic test bindings.
- Routing weights/configuration are versioned and audited; no hardcoded invented rank weights or cash liquidity subsystem.

## Recorded stage risks

- Presence Redis truth can disappear; fallback to stale PostgreSQL or client online state would misroute.
- Ranking score never overrides a hard eligibility gate.
- Multi-device/mobile grace must retain work context without falsely admitting background agents to new work.
- Withdrawal routing uses caps and horizon but no float balance/reservation.
- E12 official ranks are not available yet: any neutral rank adapter must remain explicit and subsequently replaced/qualified.

## Required evidence and continuity emphasis

- Prefilter-to-commit race tests and independent ledger/AVAILABLE replay after concurrent assignments.
- Presence multi-device/time/grace and Redis outage/recovery results.
- Selection audit fixtures, candidate exhaustion/redirect tests and measured qualification outputs.

- Record each hard gate and its two enforcement locations, plus any surviving deterministic routing adapters.
- Carry device/grace/outage contracts and actual Redis failure results to U10 and operations.
- Separate measured routing throughput/fairness from proposed targets and list hot-account/race coverage still missing.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| domains/12 | NORMATIVE / 2.0.0 | [docs-engineering/domains/12-ROUTING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) |
| domains/13 | NORMATIVE / 1.1.0 | [docs-engineering/domains/13-PRESENCE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/13-PRESENCE.md) |
| domains/24 | NORMATIVE / 2.0.0 | [docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| infrastructure/05 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md) |
| api/04 | NORMATIVE / 2.0.0 | [docs-engineering/api/04-AGENT-PORTAL-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| qa/06 | NORMATIVE / 2.1.0 | [docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) |
| qa/11 | NORMATIVE / 1.3.0 | [docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| database/02 | NORMATIVE / 2.1.0 | [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) |
| backend/07 | NORMATIVE / 2.0.0 | [docs-engineering/backend/07-TENANT-CONTEXT.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) |
| frontend/06 | NORMATIVE / 1.1.1 | [docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md) |
| frontend/07 | NORMATIVE / 1.0.1 | [docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) |
| backend/05 | NORMATIVE / 2.0.0 | [docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) |
| operations/07 | OPERATIONAL / 1.0.0 | [docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md) |
| domains/02 | NORMATIVE / 2.0.0 | [docs-engineering/domains/02-AGENTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) |
| domains/04 | NORMATIVE / 1.0.0 | [docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) |
| domains/14 | NORMATIVE / 2.0.0 | [docs-engineering/domains/14-RANKING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) |
| security/13 | NORMATIVE / 2.0.0 | [docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) |
| domains/10 | NORMATIVE / 2.0.0 | [docs-engineering/domains/10-WITHDRAWALS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) |
| domains/07 | NORMATIVE / 2.0.0 | [docs-engineering/domains/07-DEPOSITS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) |
| backend/06 | NORMATIVE / 1.0.0 | [docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) |
| qa/12 | NORMATIVE / 1.1.1 | [docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) |
| infrastructure/12 | NORMATIVE / 2.1.0 | [docs-engineering/infrastructure/12-SCALE-TARGETS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) |
| operations/02 | NORMATIVE / 1.2.1 | [docs-engineering/operations/02-HEALTH-CENTER.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) |
| implementation/05 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/05-DEFINITION-OF-DONE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
