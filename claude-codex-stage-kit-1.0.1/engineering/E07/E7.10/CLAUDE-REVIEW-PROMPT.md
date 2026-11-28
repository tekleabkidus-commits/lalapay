# E7.10 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **E7.10 — Hold horizon, renewal, revocation and release evidence** only, plus the narrow integration changes its verified dependencies require.

Complete the hold-lifetime regime and the state-by-state authenticated provider revocation behavior.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../../playbook/engineering/E07/E7.10/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E6](../../E06/SESSION-HANDOFF.md), [E7.09](../E7.09/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Parent-stage review context (apply only where it intersects this substage)

1. Compare the complete withdrawal state-by-actor matrix with immutable destination, assignment chain and provider-held amount contracts.
2. Verify all three documented provider hold modes and capability-specific confirmation/release semantics, with PROCESSING treated as possibly paid.
3. Reconcile all eight protected reasons including hold horizon, player cancellation and hold revocation addenda; check actor restrictions and reason/version handshake.
4. Inspect assignment/start-processing/redirect/claim boundaries, pre-processing player cancel and exact cancellation/hold-horizon races.
5. Review frozen entry and independently approved exits with evidence, current permissions, payout knowledge and safe original operation identity.
6. Check post-payout Flow 24 exception semantics and cross-type exclusivity between normal withdrawal credit and exception credit; every finality writer participates in report admission.

## Parent-stage failure probes (apply only where it intersects this substage)

1. Race player cancellation with start-processing/claim/hold revocation in both winner orders; no unsafe refund or two payers may result.
2. Race redirect against the original assignee's payout claim and retry with stale assignment/reason versions; only one current authorized action wins.
3. Lose provider confirmation after payout is claimed, then exhaust hold horizon; do not release the player's hold on ambiguity.
4. Race normal confirmation against an approved exception settlement; the cross-entry-type guard permits exactly one withdrawal credit.
5. Apply emergency mass-cancel to PROCESSING, FROZEN_FOR_REVIEW and PAYOUT_CLAIMED+ fixtures; only the source-defined containment transitions are possible.

## Parent-stage repair boundaries (apply only where it intersects this substage)

- Fix state/actor/reason guards, capability gates and normal/exception exclusivity locally with the canonical financial owner.
- Do not release a hold after payout claim, interpret PROCESSING as unpaid, or use administrative cancellation to bypass frozen review.
- Flow 24 is withdrawal post-payout exception handling only; preserve distinct approval, case and withdrawal state vocabularies.
- Keep unsafe provider refund modes, loss ownership and destination/handover policy decisions explicit rather than choosing business outcomes in code.

Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.

## Required deliverables to inspect or produce

- Continuous hold-horizon worker with capability-supported renewal.
- State-by-revocation dispatcher and content-validation contradiction path.
- Initial/redirect minimum-headroom gate fixtures shared with E10.
- Complete withdrawal release/credit conservation and operational handoff evidence.

## Required implementation behavior to check

1. Snapshot hold_expires_at and reject routing candidates below tenant_min_hold_headroom in both stages.
2. Cancel held/assigned rows approaching horizon while hold is provably live; freeze PROCESSING; preserve post-payout protection.
3. Attempt renewal only where capability explicitly supports it, outside financial locks with persisted operation recovery.
4. Authenticate/deduplicate revocation and verify tenant/reference/amount/currency before applying any disposition.
5. HOLD_PENDING becomes HOLD_FAILED; held/assigned cancellation uses the event itself as finality and sends no release call.
6. PROCESSING freezes with PROVIDER_HOLD_REVOKED; claimed/confirm/recovery routes to Flow 24 with lapsed disposition.
7. Already frozen, exception, cancellation or terminal states retain revocation as case evidence without unauthorized transition.
8. Verify every actor/state/revocation path, concurrency race, finality-kind and writer-admission correction hook; deliver E10/E11/E14 consumer fixtures.

## Required acceptance outcomes

| Stable test ID | Expected observable outcome |
| --- | --- |
| E7.10-AC01 | Every domains/25 state row has a revocation fixture with exactly the expected transition/no-op. |
| E7.10-AC02 | Revocation versus claim chooses freeze or later exception and never releases after payout. |
| E7.10-AC03 | Revocation cancellation records one release-grade event and makes zero provider release calls. |
| E7.10-AC04 | Insufficient hold horizon rejects initial and redirected candidates. |
| E7.10-AC05 | Horizon cancellation versus player cancel yields one cause and one release. |
| E7.10-AC06 | Revocation with wrong amount/currency is MISMATCH, P1 and no financial effect. |
| E7.10-AC07 | All terminal normal/exception credit states conserve exactly one credit across both types; cancelled paths have exactly one release-grade artifact. |

Treat these as required scenarios, not evidence that tests were executed. Add justified regression cases for confirmed defects; retain existing IDs and distinguish added cases.

## Work-package boundary

No hold-horizon, emergency or revocation worker may auto-cancel frozen/claimed/exception states or treat provider occurrence time as admitted ledger/finality time.

## UI and integration handoff

- Supply safe provider_cancelled/player_cancelled projections, staff horizon/renewal evidence and stale-action fixtures.
- Mark live routing and delivery verification as downstream E10/E11 work while making all protection contracts executable now.

## Parent-stage evidence and continuity context (apply only where it intersects this substage)

- Provider mode/hold equivalence tests and R30–R34 cancellation race results.
- Independent-session redirect/claim and normal/exception credit exclusivity traces with ledger replay.
- Frozen exit MFA/dual/evidence/revocation tests and complete protected-reason seed parity.

- Carry all eight reason IDs, actor permissions, assignment/resource versions and the complete withdrawal transition matrix to the next session.
- Record actual mode-by-mode FakeProvider evidence and every unresolved frozen/exception/hold-horizon scenario.
- Provide U7 truthful state/action visibility, stale-intent handling and protected review requirements without exposing internal secrets or inventing payer certainty.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| domains/10 | NORMATIVE / 2.0.0 | [docs-engineering/domains/10-WITHDRAWALS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) |
| domains/11 | NORMATIVE / 2.0.0 | [docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) |
| domains/24 | NORMATIVE / 2.0.0 | [docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) |
| domains/25 | NORMATIVE / 1.0.0 | [docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) |
| domains/27 | NORMATIVE / 1.0.0 | [docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| database/05 | NORMATIVE / 2.0.0 | [docs-engineering/database/05-WITHDRAWAL-SCHEMA.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) |
| api/04 | NORMATIVE / 2.0.0 | [docs-engineering/api/04-AGENT-PORTAL-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| api/06 | NORMATIVE / 1.1.0 | [docs-engineering/api/06-IFRAME-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) |
| qa/04 | NORMATIVE / 2.0.0 | [docs-engineering/qa/04-STATE-MACHINE-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) |
| qa/05 | NORMATIVE / 2.0.0 | [docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) |
| qa/06 | NORMATIVE / 2.1.0 | [docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) |
| database/02 | NORMATIVE / 2.1.0 | [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| domains/19 | NORMATIVE / 1.5.0 | [docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) |
| backend/06 | NORMATIVE / 1.0.0 | [docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) |
| api/07 | NORMATIVE / 2.0.0 | [docs-engineering/api/07-WEBHOOKS-CALLBACKS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) |
| qa/08 | NORMATIVE / 2.0.0 | [docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
