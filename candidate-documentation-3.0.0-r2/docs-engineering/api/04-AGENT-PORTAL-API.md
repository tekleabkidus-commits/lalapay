---
doc_id: api/04
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# API 04 — AGENT PORTAL API
## The `agent` surface: everything the portal calls

**Classification:** NORMATIVE endpoint catalog for the `agent` surface. Conventions `api/01`; auth `backend/08 §2`; every mutation binds to its `backend/03 §4` command (the flow column there is authoritative); UI consumer `frontend/02`.
**Source requirements:** Spec §11A, §12–§16 agent actions; `domains/02 §3` gate.

---

## 1. Purpose

Catalog the agent's API so portal and backend teams share one contract: reads for every screen, mutations 1:1 with the financial command inventory, and the sync protocol.

## 2. Reads

| Endpoint | Feeds |
|---|---|
| `GET /agent/v1/me` | identity, lifecycle, grants, tenant branding/locale (bootstrap) |
| `GET /agent/v1/sync/state?since&scope` | the reconciliation protocol (`domains/17 §6`) |
| `GET /agent/v1/deposits?status&cursor` · `GET /deposits/{ref}` | lists + detail (`frontend/02 §3–4`) |
| `GET /agent/v1/withdrawals…` · `/{ref}` | idem (§5 there); detail includes destination unmasked for current assignee (server-audited reveal) |
| `GET /agent/v1/withdrawal-reasons` | active reasons with `{id, code, version, label, category, action}` (`domains/11 §6.1`) |
| `GET /agent/v1/manual-deposits…` + `GET /manual-deposit/eligibility` | history; allowance/caps/related-deposit candidates (`domains/09 §5`) |
| `GET /agent/v1/float` · `/float/ledger?cursor` | four numbers + drill-downs + statement (`domains/05 §3/§7.3`) |
| `GET /agent/v1/accounts` | payment accounts + ceilings (`domains/04`) |
| `GET /agent/v1/performance` · `/ranking` | KPIs, published rank, leaderboard per policy (`domains/14`) |
| `GET /agent/v1/notifications?cursor` · prefs get | center + hierarchy-rendered prefs |
| `GET /agent/v1/telegram` | connection states |

## 3. Mutations (command bindings; all carry mandatory idempotency keys where flagged in `api/08 §3`)

| Endpoint | Command → Flow |
|---|---|
| `POST /agent/v1/deposits/{ref}/confirm` | ConfirmDepositExact → 2 (body: `{}` + versions) |
| `POST /agent/v1/deposits/{ref}/confirm-custom` | ConfirmDepositCustomized → 3/4 (body: confirmed amount) |
| `POST /agent/v1/deposits/{ref}/payment-not-found` | MarkPaymentNotFound → 6 |
| `POST /agent/v1/manual-deposits` (+ `POST /{ref}/submit`) | Create/SubmitManualDeposit → 5 (wizard `frontend/02 §6`; submit requires MFA step-up) |
| `POST /agent/v1/withdrawals/{ref}/start-processing` | StartProcessingWithdrawal (body: assignment_version) |
| `POST /agent/v1/withdrawals/{ref}/report-issue` | Redirect/CancelWithdrawalWithReason → 9/10 (body: reason_id+reason_version+assignment_version+`agent_confirmed_unpaid` when PROCESSING — absent ⇒ `UNPAID_CONFIRMATION_REQUIRED`) |
| `POST /agent/v1/withdrawals/{ref}/claim-payout` | ClaimPayout → 11 (§4 worked example) |
| Accounts: `POST /accounts` · `/{id}/activate` · `/deactivate` · `/versions` | account lifecycle (`domains/04 §2`) |
| `POST /agent/v1/presence/busy` (on/off) · heartbeat/activity beacons | presence inputs (`domains/13 §4`) |
| Telegram: `POST /telegram/link-token` · `DELETE /telegram/{connection}` | linking lifecycle (`domains/16 §4`) |
| Notification prefs put; profile/security ops | per `frontend/02 §3` rows |
| **Funding requests (CHG-0005, `domains/29 §7`; features `agent_topup_requests`/`agent_cashout_requests` via allowance `funding_requests.create`):** `POST /agent/v1/funding-requests` (body: `kind`, `amount` string money, `agent_bank_ref`, `proof_upload_id`; mandatory idempotency key; MFA step-up) · `POST /agent/v1/funding-requests/{ref}/withdraw` (SUBMITTED/UNDER_REVIEW/APPROVED, CAS and linked-approval settlement) · `GET /agent/v1/funding-requests[/{ref}]` (own rows, status timeline) | SubmitFundingRequest / WithdrawFundingRequest — **workflow rows, no flow**; the money moves only when finance executes Flow 17/18 (`api/05 §3`). Errors: `FEATURE_DISABLED`, `VALIDATION_FAILED` (unmet allowance/dependency), `INVALID_STATE_TRANSITION` (an open request of that kind exists — `ux_ffr_one_open_per_agent_kind`), `SERVICE_UNAVAILABLE` (agent-scoped emergency stop, `domains/23 §3.1`), `VALIDATION_FAILED` with `fields.amount` (amount outside the per-key `tenant_features.config` bounds `min_amount`/`max_amount` for that kind, `domains/28 §7`) |

## 4. Worked example — `POST /withdrawals/{ref}/claim-payout`

**Auth:** agent session; assignee binding checked in Policy, re-guarded in-flow. **Idempotency:** mandatory key. **Request:** `{"assignment_version": 3, "payout_reference": "TB-99120044", "proof_upload_id": null}`. **Responses:** `200` withdrawal resource (status `PAYOUT_CLAIMED`, new resource_version); `409 STALE_ASSIGNMENT_VERSION` / `INVALID_STATE_TRANSITION` (auto-refetch contract); `409 EXTERNAL_REFERENCE_ALREADY_USED` (hard inline, `frontend/02 §5`); `422 VALIDATION_FAILED` (format). **Audit:** in-flow (Flow 11). **Rate:** agent profile + sustained-ceiling. **Security:** reference registered in the unified registry inside the transaction; no trust in any client state.

## 5. Cross-cutting

Every mutation response returns the fresh resource (versions included) so the cache heals in one round trip; all list reads cursor-paginated; lifecycle gate (`domains/02 §3`) yields `FORBIDDEN`/`INVALID_STATE_TRANSITION` consistently (matrix-tested); no endpoint exposes another agent's data (scope = self; foreign refs uniform-404).

## 6. Tests / acceptance criteria

Per-mutation: command-binding contract (route→command map audit vs `backend/03 §4`), error matrices per `frontend/02` dialog contracts, key-mandatory enforcement; reads: scope fuzz (self-only), projection completeness per screen (generated from `frontend/02 §3` data lists). Acceptance: OpenAPI parity; the portal builds against the generated client with zero out-of-catalog calls.

## 7. Dependencies

`api/01/08/09`, `backend/03 §4`, `domains/02/04/05/07–11/13/16/17`, `frontend/02/06/08`.

## 8. Direct-child transfer contract (CHG-0007)

| Endpoint | Request / result | Authorization |
|---|---|---|
| `GET /agent/v1/float/transfer-recipients?cursor&limit` | minimal eligible direct-child refs/display labels, policy version, allowed amount bounds; no child balance, obligations or player data | authenticated own parent; allowance + effective feature |
| `POST /agent/v1/float/transfers` | draft `{client_intent_reference, recipient_agent_ref, amount, currency, policy_version, note?}` → 201 draft FT reference/version; no float effect | `agent_float.transfer_to_child`; mandatory Idempotency-Key |
| `POST /agent/v1/float/transfers/{ref}/confirm` | `{resource_version,payload_hash}` → 200 POSTED transfer/own fresh balance; executes Flow25 atomically | MFA; owner parent; live feature, policy, hierarchy, lifecycle and AVAILABLE guards |
| `POST /agent/v1/float/transfers/{ref}/withdraw` | own unposted normal draft → WITHDRAWN; no money | owner; CAS; history remains accessible when feature OFF |
| `GET /agent/v1/float/transfers[/{ref}]` | cursor history of transfers where caller is source/destination; own signed amount and balance, related reference and safe participant labels | self-party only; foreign refs uniform404, reads continue after feature OFF |

Draft data is immutable; different amount/recipient requires withdraw/new client intent. Parent cannot select an arbitrary account ID or infer recipient debt. Successful normal transfer result may state that recipient recovery was evaluated without revealing protected debt details; detailed recovery remains the recipient's own and authorized staff's view. A posted replay returns the original transfer without reevaluating creation gates or posting again. Reusing a client intent with a different payload is rejected per `api/08`. Reference is permanently bound to the authenticated creator.

Errors reuse `api/09`: VALIDATION_FAILED (bounds/policy), FEATURE_DISABLED, MFA_REAUTH_REQUIRED, FORBIDDEN, INVALID_STATE_TRANSITION, STALE_RESOURCE_VERSION, INSUFFICIENT_AVAILABLE_FLOAT, SERVICE_UNAVAILABLE. No failed guard creates either ledger leg. Request binding/Flow25 owner: `domains/31`, `backend/04`; endpoint-to-command bindings: `backend/03`.

Funding-request withdrawal in §3 includes APPROVED under the corrected `domains/29 §4` state machine; atomically settle the linked approval before returning. Tests cover every new route, foreign parties, revoked allowance, MFA, feature OFF/replay, stale hierarchy/policy, crash and duplicate confirmation.
