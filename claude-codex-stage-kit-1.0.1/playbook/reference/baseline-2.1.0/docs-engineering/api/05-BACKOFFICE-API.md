---
doc_id: api/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.4.0
---

# API 05 — BACKOFFICE API
## The `backoffice` surface: tenant staff operations, configuration, and the dual-control endpoints

**Classification:** NORMATIVE endpoint catalog for the `backoffice` surface. Conventions `api/01`; permissions per row from `security/03 §3`; command bindings from `backend/03 §4–5`; UI consumer `frontend/03`.
**Source requirements:** Spec §5, §12.13, §16.15, §21–§25, §35–§36, §38.4, §47.

---

## 1. Purpose

Catalog the staff API: operational reads for every backoffice page, the dangerous/dual-controlled mutations with their exact workflow shapes, and configuration CRUD.

## 2. Operational reads (compact)

Dashboards/KPIs; deposits+manual+withdrawals lists/details (sensitive expansions permission-split: `…view_sensitive` variants return unmasked fields, each access audited); frozen queue (+ age escalation data); pending-reversal obligations; agents roster/detail (+ float drill-downs, sessions); accounts approval queue; reasons table; routing/presence/ranking config+runs; fraud signals/flags/cases; reports catalog+export-job status; support lookup (`GET /support/lookup?ref|player` → immutable timeline, Spec §25); audit browser; health center (Spec §36). All cursor-paginated, allowlist-filtered.

## 3. Mutation catalog (permission → command)

| Group | Endpoints → command (Flow) |
|---|---|
| Lifecycle | `POST /agents/{ref}/status` → ChangeAgentLifecycleStatus (matrix `domains/02 §2`; block/risk-freeze MFA) · `POST /agents/{ref}/release-risk-freeze` (zero-outstanding gate) |
| Ledger ops | `POST /agents/{ref}/float/topup|deduction|adjustment|reversal` → Flows 17/18/20/21 (MFA; optional dual per ODR §50.9 — when configured, returns pending-approval shape §4) |
| Obligations | `POST /pending-reversals` → Flow 22 (MFA; evidence mandatory) · `POST /pending-reversals/evaluate` → existing Flow23 against AVAILABLE (ledger.reverse + MFA; §9) |
| Deposits | `POST /deposits/{ref}/resolve-on-behalf` → Flows 2/3/4/6 variants (`type: CONFIRM_EXACT|CONFIRM_CUSTOM|PNF`; CONFIRM types dual, PNF single; evidence rules `domains/07 §7`) |
| Withdrawals | `POST /withdrawals/{ref}/cancel` (staff cancel, §16.16-equivalent guard) · `/freeze` → Flow 13 · `/frozen/resolve` → Flows 14/15/16 (`verdict: PAID|UNPAID_REDIRECT|UNPAID_CANCEL`; all dual; PAID carries payout_reference) · `/resolve-post-payout-exception` (runbook-bound) |
| Accounts | approve/decline; staff manage/versions (`domains/04`) |
| Reasons | CRUD per `domains/11 §4–5` (action/impact edits MFA; protected rows: writable schema excludes action) |
| Config | routing/presence/ranking policy puts (version-guarded); ranking `POST /ranking/run-now` · override put |
| Fraud | rule CRUD; flag workflow transitions |
| Org | roles/overrides/users CRUD (boundary-intersected; no-self rules) |
| Emergency | `POST /emergency/activate|deactivate` (scope body incl. `scope_kind` AGENT / THRESHOLD (`block_above`/`block_below` string money) — RAIL is platform-only (`api/03`); frozen-exemption server-side, Spec §21; `domains/23 §2`) |
| Exports | `POST /reports/{id}/export` → async job (audited) |
| Dual-control inbox | `GET /approvals?status` · `POST /approvals/{id}/approve|reject` (§4) |
| **Funding requests** (CHG-0005, `domains/29 §7`) | `GET /funding-requests?status&kind&agent` (`funding_requests.view`; finance queue order = `review_sla_at`) · `POST /funding-requests/{ref}/claim-review` (`funding_requests.review`; SUBMITTED → UNDER_REVIEW, CAS) · `POST /funding-requests/{ref}/reject` (`funding_requests.review`; reason mandatory) · `POST /funding-requests/{ref}/approve` (`funding_requests.approve`, MFA; body: `{decision_reason, evidence_refs?}`; executes **Flow 17** (top-up) / **Flow 18** (cash-out, actor-path guards) in the commit that marks EXECUTED — or, where D-50.9/DEC-022 requires dual control, returns the §4 pending-approval shape and the second approver's `POST /approvals/{id}/approve` executes it; the requesting agent is never an approver; reviewer ≠ approver on cash-outs) |
| **Feature toggles** (CHG-0005, `domains/28 §6`) | `GET /features` (effective projection: boundary, tenant, dependencies, config) · `PUT /features/{key}` (`settings.features.edit`; body `{enabled, config?, version}`; MFA for money-adjacent keys; `VALIDATION_FAILED` on unmet dependency; `STALE_RESOURCE_VERSION`) |
| **Float control** (CHG-0005, `domains/26 §7`) | `GET /reports/float-control?period` (`reports.float_control.view`) · export via the Exports row (`reports.float_control.export`) |
| **Provider reversal cases** (CHG-0005, `domains/25 §4.3`) | `POST /deposits/{ref}/provider-reversal/resolve` (`verdict: AGENT_RECREDITED` — dual always, `ledger.reverse` + MFA, executes Flow 21 re-credit path; `verdict: NO_RECREDIT` — `fraud.flag_agent`-class case outcome + lifecycle action per `domains/02`) |

## 4. Dual-control workflow shape (normative contract)

Initiating a dual-classed mutation returns `202 {approval: {id, action_type, resource_ref, payload_summary, payload_hash, status: PENDING, expires_at}}` — nothing executed. A different permission-holder calls `POST /approvals/{id}/approve` (MFA step-up): server validates approver ≠ initiator (CHECK), permission, hash; then **executes the bound command in the same transaction** that marks EXECUTED (`security/03 §6`) and returns the executed resource. Reject/expiry paths return the closed approval. Re-initiation after payload change ⇒ new approval (hash-keyed). `frontend/03 §4` renders exactly this shape.

## 5. Worked example — `POST /withdrawals/{ref}/frozen/resolve` (verdict PAID)

**Permission:** `withdrawals.resolve_frozen_paid` + MFA. **Request:** `{"verdict":"PAID","payout_reference":"TB-88120","evidence_refs":["file:…"],"reason":"bank statement line 14"}` → `202` approval (§4). **Approval execution:** Flow 14 (registry insert — duplicate reference ⇒ execution fails with `EXTERNAL_REFERENCE_ALREADY_USED`; no financial mutation commits. A separate guarded audit settlement marks the unexecuted approval REJECTED with failure reason; the case stays frozen and raises a fraud signal, `domains/10 §8.3`). The generic approval catalog has no FAILED state. **Audit:** initiator+approver+evidence immutable.

## 6. Cross-cutting

Sensitive-read auditing on every `view_sensitive` access; all staff mutations return fresh resources; report exports produce tenant-prefixed artifacts with download re-auth (`security/04 §3.5`); no SaaS-scope route exists here (exclusivity audit's other half, `api/03 §2`).

## 7. Tests / acceptance criteria

*Emergency endpoints: fuzz includes PROCESSING rows — server must freeze (Flow 13, cause EMERGENCY), never cancel (P0-005/INV-017); EXCEPTION_* excluded entirely.*

Permission matrix per row (generated); dual-shape contract incl. self-approve/hash-drift/expiry/failed-execution; frozen-resolve trio incl. duplicate-reference failure; on-behalf trio; emergency frozen-exemption server test; sensitive-access audit emission; exclusivity audit. Acceptance: OpenAPI parity; `frontend/03` builds with zero out-of-catalog calls.

## 8. Dependencies

`api/01/08/09`, `backend/03 §4`, `security/03`, `domains/02/04–11/15/20-equivalents`, `frontend/03`.

## 9. Debt resolution and transfer corrections (CHG-0007)

Paths below have prefix `/backoffice/v1`. Reads are tenant-scoped, cursor-paginated and permission-filtered; all mutations require Idempotency-Key, resource/policy versions, safe exact-scale money and MFA where catalogued.

`policy_id`, approval `id` and policy/approval route `{id}` values are opaque `public_ref` UUID tokens (`api/01`); never expose their internal BIGINT keys. Server resolves them within the authenticated tenant. Case references remain `DWO-…`, external-recovery references `DWR-…` and transfer references `FT-…`. Versions are separate numeric optimistic-concurrency tokens, not entity identifiers.

| Endpoint | Contract / command | Permission |
|---|---|---|
| `POST /pending-reversals/evaluate` | `{agent_ref,operation_reference,reason}` →200 permanent receipt for EvaluateOutstandingObligations; full FIFO recovery from existing AVAILABLE, no synthetic credit; fresh staff intent requires fresh operation_reference | ledger.reverse + MFA |
| `GET /debt-writeoffs[/{ref}]` | case, original obligation, immutable notes, approval/recovery links; masked evidence links authorized separately | debt_writeoffs.view |
| `POST /pending-reversals/{ref}/writeoff` | `{policy_id,reason,evidence_refs}` → 201 OPEN case; amount/currency/original derived from obligation, never client overwritten | debt_writeoffs.propose |
| `POST /debt-writeoffs/{ref}/submit` | seal exact policy+evidence+full obligation payload →202 existing §4 approval shape | debt_writeoffs.propose + debt_writeoffs.approve as first approver |
| `POST /debt-writeoffs/{ref}/withdraw` | permitted unexecuted case →WITHDRAWN; settle approval in same commit | own proposer or debt_writeoffs.approve |
| `POST /debt-writeoffs/{ref}/notes` | append note/evidence; post-seal notes never mutate approved payload | debt_writeoffs.propose |
| `GET/POST /debt-resolution-policies` · `POST /debt-resolution-policies/{id}/submit` | create immutable versioned proposal; independent checker via `/approvals/{id}/approve`; incomplete loss evidence cannot enable | debt_writeoffs.policy.manage, always dual on policy activation/retirement |
| `POST /debt-resolution-policies/{id}/retire` | proposal to retire exact version →202 approval; no history deletion | debt_writeoffs.policy.manage |
| `POST /debt-writeoffs/{ref}/recoveries` · `POST /debt-recoveries/{ref}/submit` | full external receipt evidence proposal then dual approval; only explicit approved recovery policy; no float ledger write | debt_writeoffs.record_recovery |
| `POST /debt-recoveries/{ref}/withdraw` | settle unrecorded proposal + approval | own proposer or debt_writeoffs.record_recovery |
| `POST /debt-recoveries/{ref}/disputes` | `{version,reason,evidence_refs}` →200 immutable dispute annotation; RecordDebtRecoveryDispute; receipt remains RECORDED, live verification becomes DISPUTED, no ledger/receipt-field changes | debt_writeoffs.record_recovery + fresh MFA |
| `GET /float/transfers[/{ref}]` | both signed entries, relation and policy snapshots, correction link, recovery effects | float_transfers.view |
| `POST /float/transfers/{ref}/correction` | full original amount; swapped original accounts derived server-side; evidence/reason →correction draft | float_transfers.correct |
| `POST /float/transfers/{ref}/submit` | correction only, seal →202 dual approval; checker executes Flow25 correction variant | float_transfers.correct |
| `POST /float/transfers/{ref}/withdraw` | unposted correction + linked approval settled atomically | float_transfers.correct |

Execution uses existing `/approvals/{id}/approve`; rejection uses `/approvals/{id}/reject` and atomically settles the subject per its owner. Retryable APPROVED subjects use `POST /debt-writeoffs/{ref}/execute`, `/debt-recoveries/{ref}/execute`, `/float/transfers/{ref}/execute` with the same dangerous execution permission, fresh MFA and existing exact approved hash; no new authorization can be inferred from an old response. Execution-time policy, roles and limits are rechecked. Stale/expired approval cannot execute.

The staff evaluation response contains `{operation_reference,agent_ref,outcome,posted_items,stopped_at_obligation_ref,available_before,available_after,currency,executed_at}`. `outcome` is POSTED or NO_OP; ordered posted_items contain only authorized public obligation/ledger references and decimal-string full amounts. Stopped reference is null if no unpaid obligation remains. Persistent `obligation_evaluation_runs` binds the actor/account/canonical payload; a cached or cache-expired retry returns the same receipt, including a prior NO_OP. An operation_reference reused for changed input is rejected using the standard idempotency mismatch error. No obligation selector or arbitrary amount is accepted, and this command does not unfreeze the agent.

Debt fields/lifecycles: `domains/30`; transfer fields/lifecycles: `domains/31`. Reuse errors `api/09`; missing/incomplete policy and partial requests return VALIDATION_FAILED, not a queued financial action. Exactly one full recovery receipt per write-off; separate externally sourced evidence never substitutes for a bank API success. No platform bank-payment automation or cash-out settlement screen is added.

Recovery-dispute annotation uses Idempotency-Key plus receipt/projection version CAS and its permanent audit fact; cache-expired retries cannot create a second outcome. It requires no new dual approval to flag evidence as disputed. Changing a RECORDED receipt, replacing it, or restoring verified status through a dispute-resolution endpoint is disabled pending an explicit policy decision. Review notes/evidence may be appended to the linked case without modifying receipt amount, reference, recipient or recorded status.

### 9.1 Manual statement correction

`POST /backoffice/v1/statements/{publication_id}/corrections` accepts `{revision,source_type,source_ref,source_version,reason,evidence_refs}` with `reports.statements.correct`, MFA and Idempotency-Key; it returns the existing202 dual approval envelope. The independent checker authorizes recapture from corrected authoritative records, never arbitrary replacement rows. Automatic proven source corrections use the service path and durable source-version dedup instead. Operation state and resulting revision are read from the statement publication; a prior FINAL revision remains available while replacement is pending. Permissions, lineage/scope and revision are rechecked at execution.

Transfer policies: `GET/POST /backoffice/v1/float/transfer-policies`, `POST /float/transfer-policies/{id}/approve|retire`. These versioned config commands require `settings.features.edit`+MFA; a risk-frozen-recipient exception returns202 `TRANSFER_POLICY_APPROVE` and needs the risk-authorized distinct checker in `security/03 §14.1`. No policy edit rewrites already posted transfers; unposted intents must reconfirm the current policy and recipient impact.
