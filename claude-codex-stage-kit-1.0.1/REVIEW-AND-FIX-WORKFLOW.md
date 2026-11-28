# LalaPay review, fix and continuity workflow

This workflow is shared by Claude and Codex. It supports fresh chats, independent checking, source-grounded suggestions and authorized local fixes. Start from the [kit index](README.md), select one ready stage/substage, and use the [continuity register](CONTINUITY-REGISTER.md) to recover current work. The SESSION-CONTRACT.md file is mandatory reading for either model.

## 1. Choose the session mode from the actual request

| Mode | Work to perform | Honest output boundary |
| --- | --- | --- |
| Inspect and review | Read source requirements, inspect the supplied repository/diff/evidence, identify gaps and assess acceptance. | Findings and evidence limits; no claims of edits or test execution unless performed. |
| Review and fix | Review first, then apply confirmed reversible local corrections within the authorized stage and source requirements, and verify them. | Distinguish applied fixes, unresolved findings, unrun checks and owner decisions. |
| Design or implement | Build the selected ready work package, including its required states, contracts, tests and documentation; self-review. | An implementation claim needs file evidence; verification and independent acceptance remain distinct. |
| Chat-only review | Review the actual attached sources/code/results and return findings, focused patches and exact verification instructions. | Patches are proposed until applied elsewhere; inaccessible repository behavior and unexecuted tests remain unverified. |

The user permits both models to suggest and fix. That permission does not erase a narrower instruction such as “review only,” “do not edit” or “work only on this substage.” Follow the current request and carried-forward explicit constraints. If the mode is not narrowed, use the stage prompt's review-and-fix workflow for confirmed local defects, and record optional changes as suggestions.

## 2. Prepare the fresh-chat packet

The packet must identify its stage/substage, date and application code snapshot. Attach files rather than relying on the prior chat's memory. For a repository-connected session, use paths and verify they are readable. For a chat-only session, upload only applicable, sanitized files that the review actually needs; referencing a local path in a message does not make the file accessible.

Include the following:

1. The selected stage's Claude prompt and current stage handoff, plus each selected substage description, development prompt and current substage handoff.
2. This workflow, SESSION-CONTRACT.md and the continuity register, including current editor ownership and predecessor readiness.
3. The applicable normative owner documents and amendments, relevant source gap entries, stage source-reading list, source-unit/acceptance rows and paired engineering/UI contracts. If the full playbook is attached, still identify the precise reading scope; do not assume a ZIP has been extracted or read.
4. The actual application code snapshot or fixed diff under review, with base and head commit plus uncommitted patch where applicable. Include surrounding code, relevant manifests, migrations, schema/DTO/permission contracts and tests needed to assess behavior. A diff alone may omit the context needed for a reliable finding.
5. Open findings, decision records, prior review resolutions and evidence for existing work. Include failed results, skipped checks and warnings as well as successes.
6. Relevant test commands and raw results with environment/build identity. For UI, include screen contracts, state/role matrix and screenshots or browser evidence for the exact build. For finance, include the applicable invariant/race/transaction evidence. For a missing tool/environment, provide the limitation explicitly.
7. The requested deliverable and authorized mode, files/modules the session may edit, and any active parallel work or user restrictions.

Do not attach secrets, production credential files, unnecessary personal records, unrelated source trees or the rejected demo. Use synthetic or appropriately redacted evidence without changing facts needed for the review. If a redaction prevents a conclusion, record that limit.

If the packet is too large, split by dependency-ready substage. Carry forward the stage handoff and shared contract, and add exact cross-substage interfaces required for that slice. Maintain a reading log with supplied/read/unread/missing artifacts. Smaller scope must not silently drop source obligations; keep all unreviewed obligations in the handoff.

## 3. Establish the verified starting state

Read before changing anything. Confirm the active work package, source authority, current repository identity and editor ownership. Inspect the actual implementation for each current handoff claim. A useful starting matrix is:

| Requirement or deliverable | Source and acceptance ID | Observed files/behavior | Existing claim | Current evidence assessment | Next action |
| --- | --- | --- | --- | --- | --- |
| Exact scoped requirement | Owner document/section plus scenario | Paths and relevant behavior, or inspected search scope | Previous handoff state | Confirmed present; partial; inspected missing; unknown; or evidence stale | Review, implement, reproduce, rerun or obtain a precise missing artifact |

Do not write “not implemented” merely because no code was attached. Write “implementation unknown: repository was not supplied.” Conversely, a file with a feature name does not prove it implements the requirement. Follow the relevant call path, state transition, query/constraint, worker or rendered interaction.

A dirty working tree is part of the baseline, not a problem to erase. Record ownership and identity of its changes. Resolve uncertainty about concurrent editing before modifying overlapping files. Start from a fixed snapshot for independent review and re-review the integrated diff after changes.

## 4. Review requirements through behavior

Review in the order that exposes material defects early:

1. **Readiness and source contracts:** prerequisite implementation and evidence, explicit boundaries, unresolved API/schema/permission decisions, controlling amendments and approved interim behavior.
2. **Architecture and ownership:** owner APIs, module boundaries, trusted tenant context, service/data authority, migration/compatibility constraints and actual integration points.
3. **State and financial correctness where applicable:** permitted transitions, exact money, permanent effects, ledger ownership, account/hold/obligation relationships, ordering, limits, current authority, idempotency, provider ambiguity and crash/replay behavior.
4. **Security and privacy:** authenticated actor and tenant, object/reference isolation, denied read/mutation paths, MFA and distinct approval actors, permission revocation, protected evidence, secret handling and audited sensitive actions.
5. **UI behavior where applicable:** source-defined application and actor, correct fields and amounts, meaningful state coverage, permitted actions, typed contract, stale/version conflict handling, realtime refetch, responsive behavior and accessibility. Review server enforcement separately from hidden controls.
6. **Durability and operations:** audit/outbox coupling, worker retry/dead-letter, recovery and reconciliation, history/report classification, observability, bounded work and source-defined operational gates.
7. **Tests and evidence:** required positive/negative cases, regression specificity, real database/browser/concurrency evidence where necessary, reproducibility and evidence freshness.
8. **Documentation and handoff:** exact changes, source links, contract/runbook updates, open gaps and next-chat continuity.

Use the full source checklists applicable to the work. This order is a practical review sequence, not a substitute for them. Do not label a requirement “irrelevant” merely because it is hard, currently unimplemented or later in the roadmap. Record non-applicability only with an explicit scope/source rationale.

## 5. Record actionable findings

Use stable IDs across sessions, for example `E7-F001` or `U9-F003`, without renumbering earlier findings. If the kit supplies an established ID convention, continue it. Each finding must contain the fields below, preferably in a separate clearly anchored entry or the stage's findings section.

```markdown
### <STAGE>-F<NUMBER>: <concrete defect or evidence gap>

- Category: confirmed defect | suspected defect | missing evidence | suggestion | decision required
- Severity: critical | high | medium | low | informational
- Status: open | investigating | fixed-pending-verification | closed-verified | blocked | accepted-risk | rejected | deferred
- First reported / last updated: <actual dates, time zone, session IDs>
- Reporter / implementer / reviewer: <actual actor labels; unassigned when absent>
- Stage / substage / paired work: <IDs>
- Reviewed snapshot: <repository/worktree, base/head commit, relevant dirty patch identity>
- Controlling requirement: <source path, section/line or unit ID; amendment and precedence where relevant>
- Implementation location: <file and line/symbol/route; inspected scope for a missing item>
- Expected behavior: <source-backed outcome and guards>
- Actual behavior or missing evidence: <specific observation; distinguish inference>
- Reproduction: <minimal inputs, actor/tenant/state, steps, timing/concurrency or unavailable prerequisite>
- Evidence: <test/output/screenshot/diff paths and exact identity; no invented artifacts>
- Impact and affected scope: <user/data/money/security/operational consequence; conditions>
- Confidence / uncertainty: <what is proven, inferred and still unknown>
- Proposed correction: <smallest complete correction, alternatives if a decision is needed>
- Compatibility and dependencies: <affected contracts/migrations/callers/UI and predecessor effects>
- Verification plan: <original reproduction plus meaningful regressions and source acceptance IDs>
- Fix evidence: <applied commit/patch and changed files, or NOT_APPLIED>
- Retest evidence: <actual commands, snapshot, environment, timestamp, result and artifacts, or NOT_RUN>
- Closure basis: <reviewer and evidence; pending if unresolved>
- Next action / owner: <concrete step, dependency and actual or unassigned owner>
```

Do not invent a reproduction to make a concern look confirmed. A source-level contradiction may be confirmed by two exact citations without an executable reproduction; label it a documentation/contract finding. A potential runtime bug with inaccessible execution should name the static evidence and remain qualified.

Use severity consistently:

| Severity | Typical basis in the affected scope |
| --- | --- |
| Critical | A credible path to irreversible or material financial corruption, unauthorized cross-tenant/privileged action, secret compromise, or unsafe release of a source-defined critical operation. Explain the concrete path and conditions. |
| High | A required core workflow, invariant, authorization boundary or recovery path is broken under a plausible supported condition; completion of the affected work is blocked. |
| Medium | A required behavior or meaningful failure state is incomplete or incorrect, with bounded impact or a documented safe fallback. |
| Low | A limited usability, maintainability or documentation defect that does not conceal a higher-severity requirement failure. |
| Informational | A non-defect observation or optional improvement. Use a suggestion record when a scope decision is needed. |

Severity does not replace evidence or make a proposed policy authoritative. Missing evidence can block a required acceptance gate without proving a critical runtime bug. Do not close required defects merely by lowering severity or moving them to “suggestions.” An authorized risk acceptance must cite the actual decision, permitted scope and expiry; it cannot waive immutable source obligations or fabricate provider/business approval.

## 6. Apply an authorized correction

For each confirmed defect selected for fixing:

1. Confirm the source requirement, current observed behavior and edit ownership. Read the surrounding implementation and directly affected callers before proposing a patch.
2. Identify the minimal complete change and relevant regression. For a risky failure, create or identify a test that demonstrates it when practical; record whether it failed before the fix. Do not force a meaningless test for a harmless textual correction.
3. Check compatibility and data implications. Preserve tenant boundaries, immutable history, idempotency/finality references, exact public state/permission names and required approval behavior. A destructive or production migration needs separate actual authorization; prepare safe local changes and the execution plan first.
4. Apply the correction with directly necessary contracts/types, UI states, tests, metrics/runbooks and derived documentation. Never weaken an assertion, suppress a failure, bypass a gate or remove a scenario solely to obtain a pass.
5. Inspect the resulting diff for accidental scope expansion, credentials/personal data, generated-file drift and unrelated edits. Preserve work by other actors. If a broader defect is found, record and propose it; fix it only when it is a necessary authorized dependency.
6. Run the original reproduction and applicable neighboring regressions. Add actual PostgreSQL, worker, browser or concurrency execution where the claim requires it. Record failures and unavailable environments honestly.
7. Update the finding to fixed-pending-verification until the required retest and review evidence exists. Link the exact final code/patch identity. A fix that changes after its passing result needs affected evidence revalidated.
8. Update stage/substage handoffs, related contracts and the next-chat packet. If another model reviews, supply the before/after diff, source references and raw results at a fixed snapshot.

For chat-only sessions, provide an exact unified diff or clearly named complete replacement file, with a base-snapshot expectation, application instructions and verification commands. Include any assumptions that must be checked before application. Do not claim to have applied or executed it. The receiving model inspects the actual repository, adapts only as required by verified context, applies the patch, runs checks and records the resulting identity and evidence.

## 7. Propose improvements without silently changing policy

Either model may suggest a better structure, clearer flow, missing usability affordance, test strategy, observability improvement or other source-compatible refinement. Separate necessary conformance work from optional suggestions. Use stable suggestion/decision IDs and retain their history.

A useful suggestion record contains: problem and affected users/roles; source compatibility; before/after behavior; expected benefit; tradeoffs and added complexity; scope and rough effort with uncertainty; dependencies and risks; verification plan; recommendation; actual decision actor/date; and status. Default status is proposed. Do not add an optional enhancement to “already built” or treat it as a committed requirement before its disposition is clear.

If a suggestion changes fees, limits, money semantics, write-off/recovery policy, approval actors, permissions, provider capability, public contracts or release enablement, open a controlled decision. Present alternatives and the recommended safe interim behavior from the source. Continue unrelated ready work. An agent may make routine technical implementation choices within the approved constraints; it must not invent a business or provider decision to keep coding.

When models disagree, preserve both exact positions and testable consequences. Check the controlling owner and amendments, obtain a minimal reproduction or measurement, and ask for the narrow decision only if evidence/source authority cannot settle it. Do not give either model an automatic veto or accept a change based on its asserted seniority.

## 8. Close a finding and assess the stage

A finding may be closed-verified only when the relevant correction is present at an identified snapshot, the original failure is addressed, required regressions have actual passing evidence, and the review record states its scope and limits. If only a documentation error was involved, cite the exact corrected text and appropriate validation; do not invent runtime tests. If execution is unavailable, retain fixed-pending-verification or the equivalent kit status.

Rejected findings need a concrete rebuttal using sources or reproducible evidence. Deferred findings retain impact, owner, dependency and destination work-package ID; moving them must not orphan a required source obligation. Blocked findings name the missing decision/access/environment and next action. Risk acceptance requires an actual authorized record and does not make the implementation conformant or a forbidden action permitted.

Before marking a substage complete, reconcile every deliverable, implementation step, acceptance scenario, applicable source requirement, finding and required handoff. Inspect both code and evidence. Preserve unresolved/unrun items individually rather than hiding them behind an overall percentage.

Before marking an entire stage complete, reconcile all of its substages and dependencies, matching engineering/UI integration, source-defined exit criteria, actual tests, unresolved decisions and required reviews. A backend-ready milestone can unblock UI work while the full stage remains pending. A mock UI can support design review while integrated acceptance remains pending. Qualification of a feature and permission to activate it are separate. An AI review does not replace any required human business, security or release approval.

## 9. End every session with a durable handoff

Update live files even if no code changed. The stage handoff summarizes the whole stage; the substage handoff preserves the exact detailed work and evidence for each touched slice. The continuity register identifies the latest records, editor ownership and next ready work. Do not regenerate these live records from the planning playbook's initial status tables.

The handoff must distinguish:

- **Built and evidenced:** exact files/behavior, source mapping and applicable passing evidence.
- **Built but not fully verified:** implementation evidence plus the precise unrun, stale or unavailable check.
- **Partial work:** completed pieces and missing required pieces, with current branch/patch identity.
- **Confirmed missing:** requirement and inspected scope that establishes the absence.
- **Unknown:** the exact access or evidence gap preventing a conclusion.
- **Intentionally disabled:** controlling contract/policy/provider gate, required decision/evidence and permitted interim behavior.
- **Remaining defects and suggestions:** stable IDs, severity/status, owner and next action.
- **Session continuation:** worktree/branch/commit and dirty state, running processes, unapplied patches, ownership transfer and first safe next action.

Append the session history with what changed and why. Preserve earlier evidence and state transitions. When an earlier claim is corrected, identify the old claim and the new evidence explicitly. Use actual timestamps with time zones; the date this kit was generated is not the date a future test ran.

If interrupted or near the context limit, stop editing at a recoverable point. Record the exact unfinished operation, last completed check, uncommitted files and next command/action before starting a new chat. Do not leave a half-applied patch described as a completed fix. If file writes are unavailable, return the handoff Markdown/patch for the user or next repository-connected session to save, and mark persistence unverified.

## 10. Example of an honest cross-model handoff

The following is a formatting example, not a statement about actual LalaPay implementation or test results:

```text
Scope: U7 selected substage; exact source references are in the attached handoff.
Reviewed snapshot: <actual application commit and dirty patch hash>.
Confirmed present: <inspected component/API files and behavior>.
Finding: <stable ID>, <specific conflict-state defect>, <source citation>.
Fix: proposed patch attached; this chat cannot write to the repository.
Tests: NOT_RUN here. Run <specific command> against <identified fixture/state>.
Missing evidence: current server permission-denial test and browser focus result.
Suggestion: <stable ID> remains proposed; it is not required product policy.
Next editor: Codex, after ownership transfer is recorded.
Next action: inspect the actual component and source, apply the patch if compatible,
run the original reproduction and relevant regression, update the finding and
both handoffs with the real code identity/results, then provide a fixed review packet.
Acceptance: pending; no application or UI completion has been asserted.
```

The same process works with Codex proposing the fix and Claude applying it when Claude has the necessary repository tools and authorization. The quality control is the source-and-evidence chain, supported by explicit ownership and durable records.
