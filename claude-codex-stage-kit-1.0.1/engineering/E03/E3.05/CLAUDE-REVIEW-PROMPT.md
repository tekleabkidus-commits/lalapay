# E3.05 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **E3.05 — Implement staff funding, adjustments and manual commission posting** only, plus the narrow integration changes its verified dependencies require.

Deliver Flows 17–20 as exact audited primitives with permanent intent identity, explicit directions and manual commission evidence.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../../playbook/engineering/E03/E3.05/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E2](../../E02/SESSION-HANDOFF.md), [E3.04](../E3.04/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Parent-stage review context (apply only where it intersects this substage)

1. Trace exact Money/Rate/Percent representations, currency-scale wire strings and overflow/rounding rules to the single owner; reject binary float arithmetic.
2. Inspect append-only ledger constraints, permanent effect identities, replay projections, account balances, exposures and holds; FloatLedger is the only posting owner.
3. Audit every delivered report-affecting writer for shared tenant admission before financial locks and admitted event time sampled after serialization.
4. Verify canonical advisory/transaction/account/subordinate lock order and the explicit credit-first obligation exception; AVAILABLE decisions use locked PostgreSQL truth.
5. Review staff top-up/deduction/adjustment/manual commission, direct reversal and atomic PendingReversal creation/freeze with full-or-stop credit-first recovery.
6. Inspect per-key Limits resolution, snapshot times, historical windows and serialized headroom, plus tolerant transfer/debt schema without premature orchestration enablement.

## Parent-stage failure probes (apply only where it intersects this substage)

1. Retry staff posting after response-cache expiry and lost response; permanent identity permits one effect and rejects changed payload under the same identity.
2. Race exposure/hold creation and debit adjustments on a hot account; AVAILABLE and ledger balance remain nonnegative with exact replay equality.
3. Race direct reversal with a credit and insufficient-AVAILABLE obligation creation; the entire reversal resolves once or the full obligation and risk restriction commit together.
4. Credit an account with ordered obligations where the next full amount cannot fit; recovery must stop without partial settlement or automatic unfreeze.
5. Hold a writer before/after the capture gate and force retry; event times obey the checkpoint floor and no provider/cache call occurs inside retriable closures.

## Parent-stage repair boundaries (apply only where it intersects this substage)

- Fix owner primitives, constraints and concurrency/replay tests locally; preserve all historical entries and permanent references.
- Do not introduce direct balance writes, partial reversal recovery, automatic unfreeze, client-authoritative arithmetic or alternate ledger writers.
- Manual commission is an externally calculated typed credit with source evidence, not an automatic commission engine or invented API.
- E3 primitives do not enable E8 transfers/E13 debt policy; HTTP financial exposure also waits for actual E2 authority and E5 idempotency integration.

Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.

## Required deliverables to inspect or produce

- ADMIN_TOPUP, ADMIN_DEDUCTION, ADJUSTMENT_CREDIT/DEBIT and COMMISSION_CREDIT command services.
- Immutable permanent-operation receipt/payload binding and replay behavior.
- Reason/evidence/calculation-period requirements and optional-dual threshold adapter.
- Read/history/report classification contracts including manual externally calculated commission.

## Required implementation behavior to check

1. Authorize canonical agents.topup_balance, agents.deduct_balance, ledger.adjust and commission.post permissions with fresh MFA.
2. Require amount/currency/direction, stable operation_reference and exact payload binding; reserve agent/period batch identity for commission.
3. Require the documented reason/evidence fields and commission calculation-period reference; record off-platform funding reference hygiene.
4. Apply optional dual approval only when the configured threshold/policy requires it, consuming approval in the executing transaction.
5. Acquire admission and canonical account locks, guard debit AVAILABLE, append once and update projection/audit/outbox together.
6. Expose through ratified API contracts after E5 response-idempotency middleware is integrated; flag any commission route omitted by compact API catalogs for owner contract completion.

## Required acceptance outcomes

| Stable test ID | Expected observable outcome |
| --- | --- |
| E3.05-AC01 | Replaying a top-up after cache expiry with the same permanent reference appends nothing. |
| E3.05-AC02 | Reusing a staff reference with a changed direction or amount fails payload binding. |
| E3.05-AC03 | A deduction exceeding AVAILABLE is rejected rather than queued or converted to negative balance. |
| E3.05-AC04 | Duplicate commission batch/agent-period execution creates one credit only. |
| E3.05-AC05 | A debit adjustment records mandatory evidence and leaves no partial audit/ledger state on rollback. |
| E3.05-AC06 | Funding, commission and correction types remain separately classified and excluded from performance metrics as specified. |

Treat these as required scenarios, not evidence that tests were executed. Add justified regression cases for confirmed defects; retain existing IDs and distinguish added cases.

## Work-package boundary

No platform cash custody, physical-liquidity tracking, settlement engine or automatic commission engine is introduced. HTTP mutations remain closed until both idempotency kinds are integrated.

## UI and integration handoff

- Supply explicit credit/debit confirmation content, exact amount, reason/evidence fields, current four balances and immutable receipt.
- Commission UI accepts an externally calculated amount/period and history; no automatic formula or engine is implied.

## Parent-stage evidence and continuity context (apply only where it intersects this substage)

- Exact arithmetic and scale fixtures, ledger replay outputs and PostgreSQL immutability/uniqueness results.
- Independent-session barrier schedules for AVAILABLE, reversal and credit-first recovery, with final ledger/obligation/lifecycle assertions.
- Lock/admission traces, permanent idempotency evidence and Limits boundary/history results.

- Map each implemented financial flow and primitive to source, owner code, database constraints and actual replay/race results.
- Record writer-admission coverage and any uncovered migration/import/recovery path; keep final-publication readiness pending when coverage is incomplete.
- Describe remaining E4 lifecycle, E5 endpoint, E8 transfer and E13 debt integrations separately from completed financial core work.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| backend/11 | NORMATIVE / 1.0.1 | [docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) |
| database/01 | NORMATIVE / 2.1.0 | [docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) |
| database/02 | NORMATIVE / 2.1.0 | [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) |
| database/03 | NORMATIVE / 2.0.0 | [docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) |
| domains/05 | NORMATIVE / 2.0.0 | [docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) |
| domains/06 | NORMATIVE / 2.0.0 | [docs-engineering/domains/06-PENDING-REVERSALS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) |
| domains/24 | NORMATIVE / 2.0.0 | [docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) |
| domains/26 | NORMATIVE / 2.1.0 | [docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) |
| domains/30 | NORMATIVE / 1.0.0 | [docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) |
| domains/31 | NORMATIVE / 1.0.0 | [docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) |
| qa/05 | NORMATIVE / 2.0.0 | [docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) |
| qa/06 | NORMATIVE / 2.1.0 | [docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |
| security/13 | NORMATIVE / 2.0.0 | [docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) |
| api/08 | NORMATIVE / 2.0.0 | [docs-engineering/api/08-IDEMPOTENCY-STANDARD.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) |
| 98 | NORMATIVE / 2.1.0 | [docs-engineering/98-OPEN-DECISION-REGISTER.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
