# E16 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **E16 — Security, concurrency, resilience and capacity qualification** only, plus the narrow integration changes its verified dependencies require.

Execute the full release qualification program against a production-shaped staging configuration, preserving financial correctness under every stress and failure.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../playbook/engineering/E16/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E15](../E15/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Stage-specific review focus

1. Reconcile source requirements, all 25 financial flows, R1–R58 and browser/security/chaos cases to executable tests and release-candidate evidence; skipped/unrun remain incomplete.
2. Inspect security and tenant isolation across every realm, file, API, browser, webhook, export and dangerous action; assess current critical/high findings at the source release bar.
3. Review independent-session concurrency barriers and crash windows before/after financial/provider/outbox/capture commit, with final invariant replay rather than exception-free assertions.
4. Check measured load/fairness under hot accounts/tenants and largest complete lineage/day/control/feed scopes, including concurrent writers and capture storms.
5. Inspect restore of database, object evidence, keys/config and immutable captures/notices, forward recovery across the restore point and measured RPO/RTO.
6. Review N/N+1 migration/worker/client compatibility, application rollback, checkout asset retention and complete responsive/accessibility/browser qualification.

## Failure probes that must be considered

1. Choose a named race marked PASS and reproduce both winner orders with independent sessions and controlled barriers; compare expected end state and full invariants.
2. Restore from before a provider success while retaining later evidence; recover forward without repeating the external operation or losing finality.
3. Overload the largest indivisible capture and force watchdog/commit failure; qualification must fail honestly without truncating a FINAL artifact.
4. Run old/new workers across an EXPAND migration while financial work and iframe sessions remain active; no history deletion or unsupported event crash.
5. Test offline/reconnect, restricted iframe cookies, keyboard/focus and screen reader paths on required browsers; no automatic queued offline money commands.

## Scope-specific repair boundaries

- Fix confirmed local defects and weak evidence-producing tests, then rerun impacted source scenarios and invariants; preserve original failures in the review record.
- Do not weaken source acceptance thresholds, replace PostgreSQL locking tests with mocks, delete failing tests or count NOT_RUN as PASS.
- Keep business capacity/RPO/RTO targets labeled proposed until approved and measured; do not assert production capacity from fixture size.
- No production chaos, destructive restore or live traffic test is authorized by this review session; use explicitly available isolated environments.

## Complete substage inventory

| Substage | Required scope | Prompt / live handoff |
| --- | --- | --- |
| E16.01 — Traceable release test inventory and fixtures | Close the mapping from every source requirement and named test to an executable test and owned release evidence. | [Dedicated prompt](E16.01/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E16.01/SESSION-HANDOFF.md) |
| E16.02 — Security and tenant isolation qualification | Execute authorization, browser, secret, file and financial abuse testing with independent review. | [Dedicated prompt](E16.02/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E16.02/SESSION-HANDOFF.md) |
| E16.03 — Concurrency and crash-window proof | Exercise named races with actual concurrent transactions and process interruptions. | [Dedicated prompt](E16.03/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E16.03/SESSION-HANDOFF.md) |
| E16.04 — Load, fairness and bounded capture qualification | Measure each scale tier with correctness checks and configured complete-scope size ceilings. | [Dedicated prompt](E16.04/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E16.04/SESSION-HANDOFF.md) |
| E16.05 — Chaos, backup and disaster recovery rehearsal | Prove recovery across subsystem loss and restored histories without losing financial or publication evidence. | [Dedicated prompt](E16.05/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E16.05/SESSION-HANDOFF.md) |
| E16.06 — Migration, rollback and complete browser qualification | Prove mixed-version deployment and all documented UI journeys before accepting a release candidate. | [Dedicated prompt](E16.06/CLAUDE-REVIEW-PROMPT.md) · [Handoff](E16.06/SESSION-HANDOFF.md) |

Read the full description, procedures, tests and screen contracts of each selected substage. Review stage coverage across every child; mark untouched children NOT_REVIEWED. Select a dependency-ready batch using the live handoff and user scope; do not claim full-stage completion from one finished child.

## Stage acceptance gates

- All mandatory named scenarios need executable evidence; skipped tests remain incomplete.
- No open critical/high security findings at the source release bar.
- Tier capture ceilings remain unqualified until measured with the largest supported indivisible scopes.

## Recorded stage risks

- Passing documentation fixtures does not establish application behavior.
- Latency can improve while financial safety is damaged; correctness remains part of every result.
- Rollback and restore can lose provider truth or immutable publication evidence if tested only on an empty system.

## Required evidence and continuity emphasis

- Machine-readable requirement/flow/race/test mapping with real command outputs and retained failures/skips.
- Concurrent schedule/crash traces, post-run ledger/state/artifact invariant results and security findings with file/line/source evidence.
- Load histograms/topology, actual watchdog release and restore/RPO/RTO measurements plus browser/accessibility traces.

- Record candidate revision, exact environments/configuration, test IDs/results and stale evidence that must rerun after a fix.
- List all remaining critical/high findings, failed races, unqualified capture tiers and unavailable browser/restore environments with owners/actions.
- Separate code complete, reviewed, runtime verified, performance qualified and release eligible; hand E18 only evidence-backed statuses.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| qa/01 | NORMATIVE / 1.0.1 | [docs-engineering/qa/01-QA-STRATEGY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/01-QA-STRATEGY.md) |
| qa/04 | NORMATIVE / 2.0.0 | [docs-engineering/qa/04-STATE-MACHINE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) |
| qa/05 | NORMATIVE / 2.0.0 | [docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) |
| qa/06 | NORMATIVE / 2.1.0 | [docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) |
| qa/07 | NORMATIVE / 2.0.0 | [docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) |
| qa/08 | NORMATIVE / 2.0.0 | [docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) |
| qa/09 | NORMATIVE / 1.2.1 | [docs-engineering/qa/09-SECURITY-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) |
| qa/10 | NORMATIVE / 1.2.1 | [docs-engineering/qa/10-FRONTEND-E2E-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) |
| qa/11 | NORMATIVE / 1.3.0 | [docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md) |
| qa/12 | NORMATIVE / 1.1.1 | [docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) |
| security/10 | NORMATIVE / 1.0.1 | [docs-engineering/security/10-SECURITY-TESTING-PENTEST.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/10-SECURITY-TESTING-PENTEST.md) |
| infrastructure/12 | NORMATIVE / 2.1.0 | [docs-engineering/infrastructure/12-SCALE-TARGETS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| database/05 | NORMATIVE / 2.0.0 | [docs-engineering/database/05-WITHDRAWAL-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) |
| qa/02 | NORMATIVE / 1.1.1 | [docs-engineering/qa/02-UNIT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/02-UNIT-TESTS.md) |
| qa/03 | NORMATIVE / 1.1.1 | [docs-engineering/qa/03-INTEGRATION-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/03-INTEGRATION-TESTS.md) |
| implementation/05 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/05-DEFINITION-OF-DONE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) |
| 97 | NORMATIVE / 2.1.0 | [docs-engineering/97-CONSISTENCY-MATRIX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/97-CONSISTENCY-MATRIX.md) |
| security/01 | EXPLANATORY / 1.0.0 | [docs-engineering/security/01-SECURITY-ARCHITECTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/01-SECURITY-ARCHITECTURE.md) |
| security/02 | NORMATIVE / 1.0.1 | [docs-engineering/security/02-THREAT-MODEL.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/02-THREAT-MODEL.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |
| security/04 | NORMATIVE / 2.0.0 | [docs-engineering/security/04-MULTI-TENANT-ISOLATION.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) |
| security/05 | NORMATIVE / 2.0.0 | [docs-engineering/security/05-FINANCIAL-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) |
| security/06 | NORMATIVE / 2.0.0 | [docs-engineering/security/06-API-WEBHOOK-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) |
| security/07 | NORMATIVE / 1.0.0 | [docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md) |
| security/08 | NORMATIVE / 1.0.0 | [docs-engineering/security/08-FILE-AND-PII-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) |
| security/09 | NORMATIVE / 1.0.0 | [docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) |
| security/12 | NORMATIVE / 1.1.1 | [docs-engineering/security/12-SECURE-SDLC.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/12-SECURE-SDLC.md) |
| database/01 | NORMATIVE / 2.1.0 | [docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) |
| domains/30 | NORMATIVE / 1.0.0 | [docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) |
| domains/31 | NORMATIVE / 1.0.0 | [docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) |
| domains/20 | NORMATIVE / 2.1.0 | [docs-engineering/domains/20-REPORTING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) |
| infrastructure/10 | NORMATIVE / 2.1.0 | [docs-engineering/infrastructure/10-SCALING-CAPACITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/10-SCALING-CAPACITY.md) |
| infrastructure/04 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/04-POSTGRESQL-INFRASTRUCTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/04-POSTGRESQL-INFRASTRUCTURE.md) |
| infrastructure/05 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md) |
| infrastructure/06 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md) |
| infrastructure/09 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/09-BACKUP-DR.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/09-BACKUP-DR.md) |
| operations/04 | OPERATIONAL / 1.2.0 | [docs-engineering/operations/04-RUNBOOKS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/04-RUNBOOKS.md) |
| operations/06 | OPERATIONAL / 1.1.0 | [docs-engineering/operations/06-DATABASE-OUTAGE-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/06-DATABASE-OUTAGE-RUNBOOK.md) |
| operations/07 | OPERATIONAL / 1.0.0 | [docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md) |
| operations/08 | OPERATIONAL / 1.1.0 | [docs-engineering/operations/08-QUEUE-BACKLOG-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/08-QUEUE-BACKLOG-RUNBOOK.md) |
| security/11 | NORMATIVE / 1.0.1 | [docs-engineering/security/11-INCIDENT-RESPONSE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/11-INCIDENT-RESPONSE.md) |
| database/11 | NORMATIVE / 2.1.0 | [docs-engineering/database/11-MIGRATION-STANDARDS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/11-MIGRATION-STANDARDS.md) |
| infrastructure/11 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) |
| frontend/07 | NORMATIVE / 1.0.1 | [docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) |
| frontend/09 | NORMATIVE / 1.0.1 | [docs-engineering/frontend/09-FRONTEND-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) |
| frontend/10 | NORMATIVE / 1.1.1 | [docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) |
| implementation/04 | NORMATIVE / 2.0.0 | [docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
