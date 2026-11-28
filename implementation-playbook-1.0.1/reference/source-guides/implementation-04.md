# Source guide — implementation/04

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md](../baseline-2.1.0/docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md). SHA-256: `b0bea9cc4077ac889707134a68d5216b4f6d869f39448d441df661ea1417330f`.

Primary planning allocation: [E16](../../engineering/E16/README.md). Consuming work packages: [E0.06](../../engineering/E00/E0.06/README.md), [E16.06](../../engineering/E16/E16.06/README.md), [E18.02](../../engineering/E18/E18.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC083-S001: Document preamble and metadata](#src083-s001)
- [SRC083-S002: IMPLEMENTATION 04 — CODE REVIEW CHECKLISTS](#src083-s002)
- [SRC083-S003: Per-PR-type review checklists; the Financial PR checklist is strict by design](#src083-s003)
- [SRC083-S004: 1. General rules for all reviews](#src083-s004)
- [SRC083-S005: 2. Financial PR checklist (strict)](#src083-s005)
- [SRC083-S006: 3. API PR checklist](#src083-s006)
- [SRC083-S007: 4. Frontend PR checklist](#src083-s007)
- [SRC083-S008: 5. Security PR checklist](#src083-s008)
- [SRC083-S009: 6. Migration PR checklist](#src083-s009)
- [SRC083-S010: 7. Provider adapter PR checklist](#src083-s010)
- [SRC083-S011: 8. Queue/worker PR checklist](#src083-s011)
- [SRC083-S012: 9. Realtime PR checklist](#src083-s012)
- [SRC083-S013: 10. Acceptance criteria for this document](#src083-s013)
- [SRC083-S014: 11. Open decisions](#src083-s014)
- [SRC083-S015: 12. Dependencies / implementation notes](#src083-s015)
- [SRC083-S016: 13. Release-2.0 review additions (CHG-0007)](#src083-s016)

<a id="src083-s001"></a>

## SRC083-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: implementation/04
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src083-s002"></a>

## SRC083-S002 — IMPLEMENTATION 04 — CODE REVIEW CHECKLISTS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# IMPLEMENTATION 04 — CODE REVIEW CHECKLISTS

---

<a id="src083-s003"></a>

## SRC083-S003 — Per-PR-type review checklists; the Financial PR checklist is strict by design

Original source lines 11–18. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Per-PR-type review checklists; the Financial PR checklist is strict by design

**Classification:** NORMATIVE. A PR merges only when its applicable checklist(s) are affirmed by the reviewer(s); multiple types can apply to one PR (apply all).
**Source requirements:** Spec §29.12–29.15, §35, §37A.17, §43, §46; master prompt §47.
**Depends on:** `implementation/03` (the standards being checked), `backend/04`, `database/11`, `api/08–09`, `security/12`.

---


---

<a id="src083-s004"></a>

## SRC083-S004 — 1. General rules for all reviews

Original source lines 19–25. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. General rules for all reviews

- Reviewer ≠ author; financial and migration PRs require a reviewer from the designated financial/database owner group (CODEOWNERS).
- CI green is a precondition, not a substitute: checklists cover what automation cannot judge.
- "N/A" answers must say *why* in the PR description.
- A checklist item answered dishonestly is treated as a process incident (see `security/12`), not a style issue — this platform's failure mode is financial loss.


---

<a id="src083-s005"></a>

## SRC083-S005 — 2. Financial PR checklist (strict)

Original source lines 26–56. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Financial PR checklist (strict)

Applies to any PR touching: FloatLedger, ledger/exposure/hold/PendingReversal code or tables, any of the 25 flows, obligation-only write-off/later-recovery commands, deposit/withdrawal/manual-deposit state machines, provider finality handling, reconciliation repair paths.

**Pattern conformance**
- [ ] Every money mutation follows `backend/04 §4` phases exactly; identify the flow number(s) implemented/modified in the PR description.
- [ ] Transaction closures are pure DB: no provider/HTTP, Redis, queue dispatch, notification, or filesystem calls inside (DS-B7). Grep-verified, not assumed.
- [ ] Canonical lock order (`backend/04 §5`) respected; any new lock acquisition justified against the order; no new deadlock cycle introduced.
- [ ] All state transitions are CAS-guarded (`WHERE id=? AND status=? [AND assignment_version=?]`); affected-row-count checked and zero-row treated as lost race, not success.
- [ ] AVAILABLE checks go through FloatLedger's API only (DS-B11); no local re-computation.

**Finality & idempotency**
- [ ] Exactly one ledger finality effect per transaction/entry-type preserved; the unique constraint path is identified.
- [ ] Idempotency per `api/08`: key scope correct; payload-mismatch rejected; permanent-dedup vs expiring-cache used correctly (Spec §30.9).
- [ ] Provider calls: ProviderOperation row persisted before the call; timeout mapped to AMBIGUOUS, never FAILED; recovery path (status lookup / same-key retry) exists and is tested.
- [ ] Crash points enumerated: reviewer can answer "what happens if we die *here*?" at every phase boundary, and the answer is in the PR (recovery notes or test).

**Invariants & tests**
- [ ] Affected Spec §46 invariants listed; each has a passing property/constraint test in this PR or an existing cited test.
- [ ] Concurrency tests updated/added per `qa/06` for any new race surface (double-click, duplicate callback, worker overlap).
- [ ] No test weakened/deleted without explicit justification and QA-owner sign-off.

**Ledger & audit**
- [ ] Ledger writes are append-only; nothing updates/deletes ledger, snapshot, or event rows; balance_after chain computed under the account lock.
- [ ] Audit event(s) + transaction_state_event(s) written in the same commit as the mutation, with actor/reason/correlation fields (Spec §35).
- [ ] Reports/KPI classification impact considered: manual-deposit exclusion and snapshot-sourcing not violated (Spec §15.5, §38.1).

**Authorization & tenancy**
- [ ] Permission checks present and correct (which permission string? cite `security/03` catalog); dual-approval/MFA re-auth wired where the action is on the dangerous list.
- [ ] TenantContext enforced; new queries are tenant-scoped; composite tenant FKs used for new financial child tables.


---

<a id="src083-s006"></a>

## SRC083-S006 — 3. API PR checklist

Original source lines 57–66. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. API PR checklist

- [ ] Endpoint documented in the owning `/api` doc in the same PR (method, auth, authorization, request/response, errors, idempotency, rate class).
- [ ] Form Request with explicit allow-list; no mass assignment (DS-B3).
- [ ] Error responses use `api/09` codes only; new codes added to the catalog here.
- [ ] Object-level authorization (BOLA) test added: foreign-tenant and foreign-user access attempts return the uniform not-found behavior (Spec §37A.2, §37A.21).
- [ ] Idempotency required on financial mutations; version tokens (assignment/reason/resource) validated where applicable.
- [ ] Rate-limit class assigned (Spec §37.6); pagination/filters bounded; no unbounded exports.
- [ ] Versioning per `api/10`: breaking change ⇒ new version path/negotiation, migration notes included.


---

<a id="src083-s007"></a>

## SRC083-S007 — 4. Frontend PR checklist

Original source lines 67–77. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Frontend PR checklist

- [ ] State handling per `frontend/08`; no financial value stored as mutable local truth; realtime handled as invalidation (DS-F2/F3).
- [ ] Mutations send required version tokens; 409 path implemented (auto-refresh + user message), tested.
- [ ] Dangerous-action UX per the owning UX doc (exact wording/confirmation pattern), and the server remains the enforcement.
- [ ] No `dangerouslySetInnerHTML`/inline handlers; user content escaped; CSP-compatible (DS-F6).
- [ ] Permission gates via shared components; direct-URL access to a hidden route still safe (API-enforced), verified.
- [ ] Money formatting via shared utility; no float parsing (DS-F8); timestamps via shared TZ utility (DS-F10).
- [ ] Keyboard path + focus management + ARIA verified for new interactive elements (DS-F7); empty/loading/error states present.
- [ ] Multi-tab behavior considered for new mutating screens (stale-view convergence per `frontend/06`).


---

<a id="src083-s008"></a>

## SRC083-S008 — 5. Security PR checklist

Original source lines 78–90. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Security PR checklist

Applies to auth/authz, session, MFA, permission-resolution, secrets, crypto, PII, headers/CSP, rate limiting.

- [ ] Threat framing: which `security/02` threat(s) does this change touch; what's the failure mode if wrong?
- [ ] Deny-by-default preserved; no permission check moved client-side; resolver precedence (boundary→role→override, deny wins) untouched or re-tested.
- [ ] Anti-self-escalation invariants re-tested if permission admin surfaces changed (Spec §5.5).
- [ ] Secrets: none in code/config/logs/fixtures; KMS/secret-store refs only; rotation path unaffected or updated (`security/09`).
- [ ] PII: masked-by-default rendering; vault/side-table pattern respected; crypto-erasure path preserved (Spec §38.6).
- [ ] Session/MFA changes reviewed against fixation/replay; step-up re-auth events recorded.
- [ ] New/changed headers, CSP, CORS reviewed against `security/06–07`; iframe changes never widen frame-ancestors beyond per-tenant allowlist.
- [ ] `qa/09` tests added for the changed control.


---

<a id="src083-s009"></a>

## SRC083-S009 — 6. Migration PR checklist

Original source lines 91–100. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Migration PR checklist

- [ ] Follows `database/11` phase discipline; this PR is a single phase (EXPAND *or* ENABLE *or* CONTRACT), stated in the description.
- [ ] Lint-clean: no float money, no native ENUM state machines, no destructive change to financial/append-only tables; CHECK-list widening precedes writer enablement.
- [ ] Locking impact assessed: long-lock operations (index builds, table rewrites) use CONCURRENTLY/safe patterns; expected runtime on production-scale data stated.
- [ ] Backfill jobs are batched, resumable, and idempotent; run outside the migration transaction where required.
- [ ] Rollback story stated: what happens if we deploy-then-rollback code with this schema live (TOLERATE window verified).
- [ ] Grants updated for new tables (append-only ⇒ no UPDATE/DELETE for `app_rw`); composite tenant FKs for financial children.
- [ ] `database/02`/`database/03` updated in the same PR if the normative shape changed.


---

<a id="src083-s010"></a>

## SRC083-S010 — 7. Provider adapter PR checklist

Original source lines 101–111. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Provider adapter PR checklist

- [ ] Capability matrix row (`domains/19`) filled from documentation/sandbox evidence — links attached; no assumed capabilities (Spec §27.3 discipline generalized).
- [ ] `withdrawal_mode`, `status_lookup_visibility`, `callback_ack_semantics` declared and consumed by the orchestrator correctly (RECEIVED_ONLY-without-status ⇒ PSP deposits disabled path verified).
- [ ] All canonical operations implemented or explicitly declared absent with orchestrator-visible gating.
- [ ] Idempotency: native vs emulated declared; emulated + COMPLETED_ONLY ⇒ NOT_FOUND stays AMBIGUOUS (index glossary rule) tested.
- [ ] Callback verification: signature scheme, replay shield via inbox uniqueness, tenant binding.
- [ ] Error mapping table 4xx/5xx→catalog codes complete; ambiguity classes correct.
- [ ] Passes the full `qa/08` contract suite + Spec §44 certification list in sandbox; evidence linked.
- [ ] Log redaction verified for adapter payloads (Spec §32).


---

<a id="src083-s011"></a>

## SRC083-S011 — 8. Queue/worker PR checklist

Original source lines 112–120. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Queue/worker PR checklist

- [ ] Job idempotent under at-least-once + duplicate delivery; dedup via DB constraint/idempotency record, not queue features (DS-B18).
- [ ] Payload is IDs/DTOs only; re-loads state under lock; no serialized Eloquent financial models (DS-B8).
- [ ] Retry/backoff/max-attempts + dead-letter behavior defined; DEAD outcomes alert (outbox pattern) rather than vanish.
- [ ] Singleton/overlap guard for scheduled financial jobs (DS-B19); safe under worker restart mid-run (chaos case cited).
- [ ] Queue named per `backend/05` topology; priority/isolation impact on financial queues considered.
- [ ] Tenant context bound in the job middleware; metrics (processed/failed/latency) emitted.


---

<a id="src083-s012"></a>

## SRC083-S012 — 9. Realtime PR checklist

Original source lines 121–129. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Realtime PR checklist

- [ ] Events written via outbox only, inside the owning commit; never published directly from request/closure code.
- [ ] Envelope conforms to `domains/17` (event_id, type, schema_version, tenant, resource, resource_version, minimal payload); payload carries no PII beyond the minimal projection.
- [ ] Channel authorization: agent/tenant scoping proven; a subscription test for foreign-tenant/foreign-agent rejection added.
- [ ] Consumers tolerate duplicates + out-of-order (version comparison); reconnect reconciliation unaffected or updated.
- [ ] Nothing in the event is treated as financial authority downstream (spot-check consumer usage).
- [ ] Schema_version bumped on shape change with tolerant-reader notes.


---

<a id="src083-s013"></a>

## SRC083-S013 — 10. Acceptance criteria for this document

Original source lines 130–133. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Acceptance criteria for this document

Every DS rule in `implementation/03` is verifiable by CI or appears in at least one checklist above; every checklist item is checkable in ≤5 minutes by a competent reviewer or points to the test that checks it. Mapping maintained in `97-CONSISTENCY-MATRIX.md`.


---

<a id="src083-s014"></a>

## SRC083-S014 — 11. Open decisions

Original source lines 134–137. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Open decisions

None.


---

<a id="src083-s015"></a>

## SRC083-S015 — 12. Dependencies / implementation notes

Original source lines 138–141. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Dependencies / implementation notes

Checklists live as PR templates in the repository, generated from this document; drift between templates and this file is a documentation defect (this file wins).


---

<a id="src083-s016"></a>

## SRC083-S016 — 13. Release-2.0 review additions (CHG-0007)

Original source lines 142–153. Mapping: document-level fallback. Review queue: E0.06, E16.06, E18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Release-2.0 review additions (CHG-0007)

- [ ] Enumerate every affected financial writer and verify writer admission/drain rules and configured timeout behavior; per-statement/idle timeouts do not establish a total lifetime bound. Explain crash/failover/retry and prepared-transaction handling; point to a multiple-short-statements-over-G test.
- [ ] Per-limit event/date table, persisted timezone history and reassignment release semantics agree across owners and APIs; 2,000→2,500 cross-day rejection changes nothing partially.
- [ ] FINAL stores complete canonical content, not source IDs; provider reversal status is excluded from row shape; later mutable finality yields a versioned replacement, no silent mutation.
- [ ] OPEN/CLOSING/FINAL, fail-CLOSING alert, pinned revision cursors, durable correction notice, old-version retrieval and replace-not-add consumer behavior are tested. Zero-activity FINAL is a genuine empty artifact, distinct from unavailable.
- [ ] Totals use the shared five×2,000 fixture and identical field/date definitions; provider-unfinalized exceptions separate; creation day is not assumed equal to finality day.
- [ ] Write-off changes obligation/case only, full amount, distinct approvers, approved loss policy; no float delta or auto-unblock; recovery/write-off and duplicate approval races covered. Later recovery needs its separate policy and no partial collection.
- [ ] Transfer lock-order graph covers all existing flows, corrections, hierarchy changes and recipient recovery. Both legs, refs, currency/tenant checks, twelve-entry-type readers and default-OFF feature are updated together. No generic one-leg reversal.
- [ ] Transfer preview shows gross/debt/net consequences from the server; stale/worsened preview requires reconfirmation; correction insufficient AVAILABLE leaves both balances unchanged and case actionable.
- [ ] Business metrics separate volume, float, billed, collected, outstanding and MRR; source/date/availability envelopes agree. Missing pricing/billing is NOT_CONFIGURED/null, with separate audited permissions.
- [ ] Documentation release audit makes no new runtime PASS claim without actual evidence; commercial and technical enablement gates remain explicit.
