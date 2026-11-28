# E14.05 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **E14.05 — Tenant float control and period closing** only, plus the narrow integration changes its verified dependencies require.

Reconstruct historical opening, movements, closing and memo facts from complete daily evidence.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../../playbook/engineering/E14/E14.05/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E8](../../E08/SESSION-HANDOFF.md), [E11](../../E11/SESSION-HANDOFF.md), [E13](../../E13/SESSION-HANDOFF.md), [E14.03](../E14.03/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Parent-stage review context (apply only where it intersects this substage)

1. Inventory report families, immutable source lineage, scope/permission boundaries, exact money totals and separate operational versus commercial availability.
2. Audit all report-affecting writers and complete scoped capture: shared writer/exclusive closer gate, drain, fresh primary snapshot, full canonical content and atomic checkpoint/capture.
3. Verify safe_through is an admission floor, not proof of other scopes; exact cutoff is strictly before H, and auxiliary append-only interval [previous_safe_through,H) never substitutes for complete capture.
4. Inspect row/byte ceilings, fair coalescing/cooldown, independently effective cancellation through commit and stable-capture-ID resolution of uncertain commit.
5. Review immutable daily revisions, source-version correction requests including pre-FINAL records, canonical digest/totals, approved manual corrections and durable replacement notices.
6. Check revision-bound pagination, complete zero-day/period manifests, movements versus opening/closing/stock memo totals, secure exports and contract-pending append-only support notes.
7. Keep commercial metrics NOT_CONFIGURED until actual approved pricing and source completeness exist; own-agent, provider-lineage and all-agent control entitlements remain distinct.

## Parent-stage failure probes (apply only where it intersects this substage)

1. Hold writers across closer acquisition and place events exactly at the old floor/H; test R54–R58 semantics without omitting equality-at-old-floor or including equality-at-H.
2. Change an old terminal row's canonical finality/version after capture or request a new lineage/filter after tenant H advanced; capture full scoped content and retain uncovered correction requests.
3. Exceed actual row/byte limit, stall through commit or lose commit acknowledgement; no partial checkpoint/FINAL, and uncertain state resolves by stable ID on primary.
4. Flood multi-credential same-tenant capture/filter requests; coalescing/cooldown must preserve writer opportunity and verified cancellation, not just client timeouts.
5. Replace one daily revision in a month containing proven zero days; sum movement lines only, retain first opening/final closing and stock memos, and produce a new immutable period artifact.
6. Replay notices/pages under wrong revision or scope and request support correction without current approval; no mixed revision, cross-scope disclosure or report-origin money mutation.

## Parent-stage repair boundaries (apply only where it intersects this substage)

- Fix local report queries, capture protocol, revision/digest/pagination and correction authorization against exact owner contracts; include targeted concurrency evidence.
- Do not publish partial-day FINAL, use timestamp-only delta/live outside-gate backfill, infer complete scope from tenant H or claim timeouts prove released locks.
- Reporting corrections never move money or edit arbitrary source rows; manual correction requires source identity/version/evidence and independent reports.statements.correct authorization.
- Do not fill missing commercial figures with zero, sum daily balance stocks, invent support note/API contracts or enable an unmeasured capture tier.

Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.

## Required deliverables to inspect or produce

- Tenant control projection and historical cutoff evidence contracts.
- Daily closing artifact with exact control identity and memo lines.
- Period assembly from pinned complete daily artifacts.
- Rebuild, drift detector and statement correction integration.

## Required implementation behavior to check

1. Implement the exact control identity from domains/26, distinguishing external funding from internal transfers.
2. Prove opening and cutoff balances from retained history; current mutable account state is insufficient.
3. Capture outstanding/posting/write-off/recovery memo facts on their own documented event bases.
4. Keep transfer legs net zero at tenant level while separately showing recipient PendingReversal recovery.
5. Assemble monthly/period results outside the gate from a complete contiguous retained daily manifest including proven zero days, with explicit incomplete-day handling.
6. Sum movement columns only; take opening from the first boundary and closing liability and stock memo values from the final boundary. Never sum daily balances or outstanding-debt stocks as period movement.
7. Persist the month's immutable constituent capture/revision IDs and digests, output revision and replacement link in governed report/export metadata. Do not fabricate a monthly statement_day_windows day or reuse daily publication schema as a month.
8. Make projector rebuild idempotent and reconcile it to full ledger replay and obligation evidence.
9. Route valid later source changes into explicit replacement artifacts rather than overwriting closed history.

## Required acceptance outcomes

| Stable test ID | Expected observable outcome |
| --- | --- |
| E14.05-AC01 | Opening plus classified movements equals closing to exact currency scale. |
| E14.05-AC02 | A transfer has zero tenant net movement while recipient recovery is shown separately. |
| E14.05-AC03 | Write-off alters obligation memo totals without altering float liability. |
| E14.05-AC04 | Missing opening basis or an incomplete daily artifact prevents a complete period claim. |
| E14.05-AC05 | Later mutation of present balances cannot change a downloaded historical close. |
| E14.05-AC06 | Two days with closing balance 100 then 150 yield final stock 150, not 250; movement is derived separately and zero days remain in the contiguous manifest. |
| E14.05-AC07 | A replaced daily constituent creates a traced new period artifact without changing earlier issued contents; unretained constituents prevent issuance. |

Treat these as required scenarios, not evidence that tests were executed. Add justified regression cases for confirmed defects; retain existing IDs and distinguish added cases.

## Work-package boundary

FloatControl is a read-side projection, not a second ledger or an inferred current-balance snapshot.

## UI and integration handoff

- U14 shows opening/movement/closing identity, independent memo lines and incomplete source days.
- Period export identifies the exact revisions of contributing daily statements.

## Parent-stage evidence and continuity context (apply only where it intersects this substage)

- Real PostgreSQL/pooler writer/closer barrier and R54–R58 results, including fresh-snapshot/cutoff/old-day changes.
- Capture size/fairness/watchdog/uncertain-commit measurements through transaction completion with configuration/topology identity.
- Independent exact totals and RFC8785 digest checks, immutable revision/pagination/notice replacement tests and monthly zero-day manifest results.
- Scope/permission/export/manual-correction negative tests and NOT_CONFIGURED commercial-source fixtures.

- List the full writer inventory and every delivered capture scope with actual row/byte policy, measured tier and uncovered historical evidence.
- Record checkpoint/capture/revision identities, pending source corrections, notice replacement contract and exact cutoff tests; keep CLOSING/prior FINAL states explicit.
- Carry report entitlement/API gaps, monthly constituent manifests, support-note contract status and operational/commercial availability to U14 and operations.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| domains/20 | NORMATIVE / 2.1.0 | [docs-engineering/domains/20-REPORTING.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) |
| domains/26 | NORMATIVE / 2.1.0 | [docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) |
| domains/22 | NORMATIVE / 2.0.0 | [docs-engineering/domains/22-SUPPORT-LOOKUP.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/22-SUPPORT-LOOKUP.md) |
| api/02 | NORMATIVE / 2.1.0 | [docs-engineering/api/02-PROVIDER-PUBLIC-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) |
| api/03 | NORMATIVE / 2.0.0 | [docs-engineering/api/03-INTERNAL-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) |
| database/02 | NORMATIVE / 2.1.0 | [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) |
| infrastructure/12 | NORMATIVE / 2.1.0 | [docs-engineering/infrastructure/12-SCALE-TARGETS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) |
| operations/03 | NORMATIVE / 1.6.0 | [docs-engineering/operations/03-RECONCILIATION.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/operations/03-RECONCILIATION.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| domains/05 | NORMATIVE / 2.0.0 | [docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) |
| domains/06 | NORMATIVE / 2.0.0 | [docs-engineering/domains/06-PENDING-REVERSALS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) |
| domains/30 | NORMATIVE / 1.0.0 | [docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) |
| domains/31 | NORMATIVE / 1.0.0 | [docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) |
| database/03 | NORMATIVE / 2.0.0 | [docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
