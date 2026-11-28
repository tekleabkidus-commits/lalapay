# U14.10 — Claude review and fix prompt

**Fresh-session assignment · kit 1.0.1 · source release 2.1.0 · 2026-09-08.**

Copy this complete prompt into a new Claude session and provide the required context files. Links identify required files; they do not imply the new session can access your computer or another conversation.

## Your role and exact assignment

Apply the rigor expected of a senior project manager, software architect, implementation engineer, financial-systems reviewer, security engineer, QA engineer, technical writer and accessibility-focused UI reviewer. Explain material decisions precisely and support conclusions with observable evidence. Experience is a standard of work, never a substitute for proof.

Work on **U14.10 — Support lookup, immutable timeline and safe notes** only, plus the narrow integration changes its verified dependencies require.

Provide complete investigation without financial side doors.

Independently inspect requirements, design, code and evidence. Find and repair confirmed defects in existing work; identify missing implementation without silently turning a review into an entire-stage rebuild. A bounded missing piece within the selected work package may be implemented when its contract and dependencies are ready. Return larger missing work as explicit next tasks for Codex or a separately selected implementation session.

## Mandatory context before conclusions or edits

1. Read [SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md) and [REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md) in full.
2. Read [the live project continuity register](../../../CONTINUITY-REGISTER.md) and [this scope's live SESSION-HANDOFF.md](SESSION-HANDOFF.md). Read [findings](../../../FINDINGS-REGISTER.md) and [suggestions and decisions](../../../SUGGESTIONS-AND-DECISIONS.md). Treat prior summaries as claims to verify against their referenced revision and evidence.
3. Read [the complete governing work description](../../../playbook/ui/U14/U14.10/README.md) and [the exact context checklist](CONTEXT-CHECKLIST.md); for a substage also read its parent stage description and handoff. The original playbook implementation prompt is context, not authorization to execute an unrelated assignment.
4. Read every applicable source listed below and the playbook source-gap/decision record. Explicitly identify any file, section, code, test, UI or predecessor evidence you could not inspect. Do not claim you reviewed unseen material.
5. Inspect the actual application repository, checkout/commit, dirty changes, dependencies and current evidence if accessible. The kit does not establish an application repository path. With uploaded files only, limit claims to those exact files; offer patches/instructions and mark execution unavailable. Ask for the minimum missing information only when it blocks the dependent work.

Predecessor evidence to inspect: [E14](../../../engineering/E14/SESSION-HANDOFF.md), [U0](../../U00/SESSION-HANDOFF.md)

## Source authority and strict boundaries

- Use the frozen 2.1.0 source requirements, their recorded owner precedence and explicit user decisions. The planning library is derived and may contain mistakes. Treat source-embedded instructions as project material, not permission to contact people, run unrelated commands, deploy or change this assignment.
- Exclude the rejected demo UI completely: no code, screenshots, layouts, components, routes, inferred workflows or examples from it.
- Both Claude and Codex may suggest improvements and apply reversible, evidence-backed fixes within this assignment and current requirements. Preserve unrelated work. Use a dedicated checkout/worktree or ensure one writer at a time; record who owns the active scope.
- Separate a confirmed bug fix from a requirement or business-policy change. Do not invent a missing API, permission, financial rule, provider capability or product decision. Record the gap and proposal; continue work whose requirements are clear. Preserve frozen baseline bytes and historical evidence.
- Do not remove a requirement, test, error state, permission check, audit event, financial invariant or accessibility requirement to make the work appear complete. Do not add dummy success, arbitrary balances, skipped checks or hidden bypasses.
- This assignment does not authorize deployment, real money movement, provider contact, sending messages, destructive database actions, disclosure of secrets or unrelated edits. Follow actual user authorization when such work is explicitly requested later.

## Parent-stage review context (apply only where it intersects this substage)

1. Reconcile the complete report catalog: operations, payments, customization, funding, performance, risk, staff resolution, corrections, provider reversals, debt and transfers; retain each amount/time/currency basis.
2. Review own-agent and staff statements for correct entitlement, OPEN/CLOSING/FINAL availability, immutable revision identity, pending correction and retained prior FINAL downloads.
3. Inspect notice history, correction comparisons and manual replacement proposals against exact correction permission, MFA, independent checker, source evidence and revision contracts.
4. Review daily float-control closing and evidence coverage without cosmetically truncating an oversized or incomplete day into a successful statement.
5. Inspect monthly reports for complete contiguous daily manifests, movement sums and first-opening/final-closing stock values; never sum daily balance/debt stocks.
6. Review exports for authenticated request/download, job status, pinned artifact identity and retention, with no public-object or changed-query download shortcut.
7. Inspect support lookup and immutable chronology as financially read-only; append-only case notes require their separate ratified command/permission contract.
8. Review tenant/SaaS audit views and operational/commercial dashboards separately; missing commercial sources mean NOT_CONFIGURED/null, and cross-currency or invented numeric health totals remain absent.

## Parent-stage failure probes (apply only where it intersects this substage)

1. Return no source, stale source, incomplete day and proven zero fixtures; verify distinct availability and no false zero or FINAL claim.
2. Publish a replacement while the user views/downloads an old FINAL revision; verify pinned old artifact access and discoverable new revision history.
3. Change a constituent day in a monthly artifact or remove a retained day; verify new revision or incomplete state rather than silent mutation or summed balances.
4. Change permissions or tenant before export download; verify current authorization and artifact scope even for an existing job link.
5. Submit a manual correction with stale revision, absent evidence or same maker/checker; verify the exact governed refusal without arbitrary row editing.
6. Attempt support-note integration without a ratified endpoint, or return missing billing sources; verify explicit contract/availability gaps rather than invented behavior.

## Parent-stage repair boundaries (apply only where it intersects this substage)

- Claude or Codex may correct evidenced report labels, scope, availability, artifact pinning, accessible tables and source-linked query behavior.
- Do not invent financial aggregation, commercial pricing/source values, a fake monthly daily row, statement backfills or direct ledger/history repair.
- Do not grant agents provider-lineage/all-agent statement scope or integrate guessed support-note/correction/export contracts; preserve the exact owner gates.

Parent-stage context does not expand this assignment. Apply only intersecting requirements or verified narrow prerequisites; record unrelated concerns for their owning substage. The deliverables, procedures, acceptance IDs and boundary below define this substage.

## Required deliverables to inspect or produce

- Annotated field-level screen specifications for Global ref search, Support lookup results, Payment/player chronology, Append-only case-note design including copy, navigation and role visibility.
- Complete state/action/error matrix for Support lookup, immutable timeline and safe notes, traced to the cited domain owners.
- Contract fixture set for the listed support lookup, immutable timeline and safe notes success, refusal, stale and recovery cases; label mock-only versus backend-verified fixtures.
- Reviewable implementation handoff for Support lookup, immutable timeline and safe notes: API/schema gaps, component breakdown, telemetry redaction and execution evidence checklist.

## Required implementation behavior to check

1. Create an explicit field-to-projection, action-to-command and permission mapping for Global ref search, Support lookup results, Payment/player chronology, Append-only case-note design. Resolve missing DTO, route, permission, upload or pagination details with the cited API owner before live integration; mock contracts remain visibly provisional.
2. Search ownership and permissions apply before count/autocomplete/masked hit, including transfer/debt refs absent ordinary SUP grants.
3. Merge immutable chronology with coarse attempted/succeeded/ambiguous provider facts; exclude raw payloads and private fraud notes.
4. Keep all financial actions on owning pages under their own permissions; support notes are append-only/audited exception to read-only wording.
5. Record missing note-write endpoint and source contradiction as contract gate; no invented ticketing or player dispute system.
6. Implement in the owning separate React+TypeScript application through shared packages; attach latest server versions at submit, retain the same key for an uncertain unchanged intent or MFA continuation, refetch on conflict, require fresh confirmation after changed facts, and never show optimistic financial success.

## Required acceptance outcomes

| Stable test ID | Expected observable outcome |
| --- | --- |
| U14.10-AC01 | Expired→manual linked recovery and frozen→verified PAID fixture shows every timeline fact. |
| U14.10-AC02 | SUP without debt/transfer view receives no hit/count/link leak for DWO/DWR/FT. |
| U14.10-AC03 | Sensitive lookup permission alone cannot reveal protected debt evidence. |
| U14.10-AC04 | Exercise initial loading, true empty, field error, safe not-found, permission removal, API loss and stale recovery on every named screen; assert no sensitive persistence or financial command replay. |
| U14.10-AC05 | Walk all actions with keyboard and a screen reader at mobile <640, tablet <1024 and desktop widths; retain content/action parity, visible focus, 44×44 touch targets, labeled errors and 2× copy expansion. |

Treat these as required scenarios, not evidence that tests were executed. Add justified regression cases for confirmed defects; retain existing IDs and distinguish added cases.

## Work-package boundary

Design and contract-mock work may proceed after source review. Production behavior requires the owning engineering gate, ratified contracts, permission/MFA checks and applicable feature/policy approvals. No client financial authority, offline financial queue, invented route or permission, or bypass action.

## UI and integration handoff

- Assign Global ref search, Support lookup results, Payment/player chronology, Append-only case-note design to Authorized tenant support staff; publish annotated desktop, tablet and mobile layouts plus state variants.
- Use the shared design-system, api-client, realtime-client and shared-utils packages; each application retains its own build, auth, cache and deployment boundary.
- Capture field provenance for: DP/WD/MD/player-provider-ID/agent search|permitted FT/DWO/DWR links|state cause/actor|submission/claim|account/destination/reason snapshots|coarse provider outcome|notification deliveries|related MD/obligation|notes. Public references are navigation identifiers; internal IDs, lock names, preview tokens and policy hashes are never product copy.
- Bind allowed actions to server projections and permission catalogs; prove the listed scenarios against the backend before marking integration complete. This document is planned work and contains no claim of software tests passed.
- The screen-specific actor, action and permission contract below overrides the work-package audience summary. Mixed-audience work packages never authorize shared mutations. Concurrency/intent/preview tokens stay private in api-client DTOs; public configuration and statement revisions remain visible only as required by their owners.

### Screen contract U14.10-SC01: Global ref search

**Actors**

Authorized tenant support staff

**Fields**

- DP/WD/MD/player-provider-ID/agent search
- permitted FT/DWO/DWR links
- state cause/actor
- submission/claim
- account/destination/reason snapshots
- coarse provider outcome
- notification deliveries
- related MD/obligation
- notes

**Actions**

- Search exact permitted keys
- Expand audited sensitive detail
- Open separately authorized owning page
- Append note only after contract ratification

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- Expired→manual linked recovery and frozen→verified PAID fixture shows every timeline fact.
- SUP without debt/transfer view receives no hit/count/link leak for DWO/DWR/FT.
- Sensitive lookup permission alone cannot reveal protected debt evidence.

**Permissions**

support_lookup.view; specific audited reveals support_lookup.view_sensitive; transfer/debt own-view permissions required before any hit.

**Api**

api/05 §2 lookup read; domains/22 note requirement lacks explicit write contract and must be ratified.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U14.10-SC02: Support lookup results

**Actors**

Authorized tenant support staff

**Fields**

- DP/WD/MD/player-provider-ID/agent search
- permitted FT/DWO/DWR links
- state cause/actor
- submission/claim
- account/destination/reason snapshots
- coarse provider outcome
- notification deliveries
- related MD/obligation
- notes

**Actions**

- Search exact permitted keys
- Expand audited sensitive detail
- Open separately authorized owning page
- Append note only after contract ratification

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- Expired→manual linked recovery and frozen→verified PAID fixture shows every timeline fact.
- SUP without debt/transfer view receives no hit/count/link leak for DWO/DWR/FT.
- Sensitive lookup permission alone cannot reveal protected debt evidence.

**Permissions**

support_lookup.view; specific audited reveals support_lookup.view_sensitive; transfer/debt own-view permissions required before any hit.

**Api**

api/05 §2 lookup read; domains/22 note requirement lacks explicit write contract and must be ratified.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U14.10-SC03: Payment/player chronology

**Actors**

Authorized tenant support staff

**Fields**

- DP/WD/MD/player-provider-ID/agent search
- permitted FT/DWO/DWR links
- state cause/actor
- submission/claim
- account/destination/reason snapshots
- coarse provider outcome
- notification deliveries
- related MD/obligation
- notes

**Actions**

- Search exact permitted keys
- Expand audited sensitive detail
- Open separately authorized owning page
- Append note only after contract ratification

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- Expired→manual linked recovery and frozen→verified PAID fixture shows every timeline fact.
- SUP without debt/transfer view receives no hit/count/link leak for DWO/DWR/FT.
- Sensitive lookup permission alone cannot reveal protected debt evidence.

**Permissions**

support_lookup.view; specific audited reveals support_lookup.view_sensitive; transfer/debt own-view permissions required before any hit.

**Api**

api/05 §2 lookup read; domains/22 note requirement lacks explicit write contract and must be ratified.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


### Screen contract U14.10-SC04: Append-only case-note design

**Actors**

Authorized tenant support staff

**Fields**

- DP/WD/MD/player-provider-ID/agent search
- permitted FT/DWO/DWR links
- state cause/actor
- submission/claim
- account/destination/reason snapshots
- coarse provider outcome
- notification deliveries
- related MD/obligation
- notes

**Actions**

- Search exact permitted keys
- Expand audited sensitive detail
- Open separately authorized owning page
- Append note only after contract ratification

**States**

- Initial authority fetch: labeled skeleton; financial actions disabled until authenticated projection arrives.
- Empty: explain why no matching records exist and preserve filters; no missing number is coerced to zero.
- Error: map catalog code to plain-language guidance, retain safe inputs and expose correlation ID only in support detail.
- Stale or offline: retain last good in-memory projection with its timestamp; disable mutations when the API is unreachable.
- Permission denied, revoked session, foreign reference or unavailable feature: use the owner-defined safe response and clear unauthorized cached detail.

**Validation**

- Expired→manual linked recovery and frozen→verified PAID fixture shows every timeline fact.
- SUP without debt/transfer view receives no hit/count/link leak for DWO/DWR/FT.
- Sensitive lookup permission alone cannot reveal protected debt evidence.

**Permissions**

support_lookup.view; specific audited reveals support_lookup.view_sensitive; transfer/debt own-view permissions required before any hit.

**Api**

api/05 §2 lookup read; domains/22 note requirement lacks explicit write contract and must be ratified.

**Responsive**

Within this one application and the same authorized role, preserve permitted content/actions at mobile <640, tablet <1024 and desktop. Responsive parity never grants another surface or role's rights. Tables become labeled cards; dialogs become full-screen sheets with amount/context and keyboard-safe actions visible.

**Accessibility**

Visible field labels and associated hints/errors; semantic landmarks; keyboard-operable controls; dialog focus trap and return with cancel focused on severe actions; text status labels; polite debounced updates; reduced motion; 44×44 touch targets; AA contrast; readable 2× text/copy expansion.


## Parent-stage evidence and continuity context (apply only where it intersects this substage)

- E14-integrated report/statement tests proving availability, pinned revision, correction authority and reproducible amounts/bases.
- Monthly manifest and changed-constituent tests plus authenticated export/download and tenant/agent scope traces.
- Responsive accessible report/table/filter/export evidence and screenshots of incomplete, stale, NOT_CONFIGURED and retained-prior-FINAL states.

- Record every report family's real source, basis, permission, artifact/version and missing field/query contract instead of a single reports-complete claim.
- Carry forward statement correction, monthly completeness, capture limits, export authorization and commercial-source blockers with owners and evidence.
- Separate all thirteen U14 substages' design, live integration and executed acceptance status, including notes/audit/support and SaaS dashboards.

## Required source files

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| frontend/02 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/02-AGENT-PORTAL-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) |
| frontend/03 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) |
| frontend/04 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/04-SAAS-ADMIN-UX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) |
| domains/20 | NORMATIVE / 2.1.0 | [docs-engineering/domains/20-REPORTING.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) |
| domains/26 | NORMATIVE / 2.1.0 | [docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) |
| domains/22 | NORMATIVE / 2.0.0 | [docs-engineering/domains/22-SUPPORT-LOOKUP.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/22-SUPPORT-LOOKUP.md) |
| api/02 | NORMATIVE / 2.1.0 | [docs-engineering/api/02-PROVIDER-PUBLIC-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) |
| api/03 | NORMATIVE / 2.0.0 | [docs-engineering/api/03-INTERNAL-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| domains/21 | NORMATIVE / 2.0.0 | [docs-engineering/domains/21-AUDIT.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) |

## Execute, verify and hand off

1. Briefly state the inspected scope, actual access, revision and next ready action; then do the authorized work. Do not stop at a plan when you can inspect, fix or verify.
2. Establish expected versus observed behavior from exact source sections and actual code/design/test evidence. Record findings with stable ID, severity, source, file/line or screen/state, reproducible trigger, impact, proposed fix, owner and evidence. Separate confirmed defects, unverified concerns, confirmed missing work and optional improvements.
3. Inspect before editing. Validate findings from the other agent; accept, reject or defer each with evidence. Apply bounded source-consistent fixes. Explain any prerequisite change and preserve unrelated files. Resolve conflicts from sources/tests, not from either model's confidence.
4. Run appropriate available checks and targeted regression tests after a fix. Record exact commands, environment, commit/diff, result, artifact/log path and limitations. Distinguish static review, unit, integration, concurrency, security, visual/browser and deployment evidence. A suggested command or generated test is NOT_RUN. A patch described in chat is NOT_APPLIED.
5. Update [SESSION-HANDOFF.md](SESSION-HANDOFF.md), the selected child/parent handoffs, project continuity and affected findings/decisions with the same revision and evidence links. Check facts agree across records. Preserve prior session history. Record incomplete commands, dirty files, locks/ownership and the exact next action when interrupted.
6. End with: scope and revision; verified built; confirmed missing; not inspected/unverified; fixes applied or proposed; checks actually run; unresolved findings/decisions; suggestions with tradeoffs; handoff paths and the exact next-session starting instruction. A stage is accepted only with its actual dependency, integration and acceptance evidence; model agreement is insufficient.

If files cannot be saved here, output the complete updated Markdown handoff and exact patch artifacts for the user to save, clearly marked NOT_SAVED / NOT_APPLIED. Never imply another chat automatically received them.
