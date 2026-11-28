---
doc_id: api/06
doc_version: 1.1.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.0.0
---

# API 06 — IFRAME API
## The session-token surface: everything the checkout iframe calls

**Classification:** NORMATIVE endpoint catalog for the `iframe` surface. Conventions `api/01`; authority model `domains/18` (this catalog implements it); UI consumer `frontend/05`.
**Source requirements:** Spec §28, §12/§13/§16 player actions, §20.1 caps; `domains/17 §4` polling decision.

---

## 1. Purpose

The minimal player-context API: bootstrap a session, create/advance a transaction within it, and poll status — with every request authenticated by the session token and every parameter validated against the session row.

## 2. Authentication

`Authorization: Bearer <session_token>` (opaque, hashed at rest; header not cookie — `frontend/09 §4`); invalid/expired/revoked ⇒ `SESSION_INVALID`; strict per-session + per-IP throttles; Origin validation as hardening (`domains/18 §4`).

## 3. Endpoint catalog

| Endpoint | Purpose / contract points |
|---|---|
| `GET /checkout/v1/session` | bootstrap: direction, amount policy, methods (maintenance-flagged), branding/theme refs, locale, expiry; drives `frontend/05 §2` |
| `POST /checkout/v1/deposits` | create deposit within session (amount ⊆ policy; method ⊆ allowlist; caps §20.1 ⇒ friendly `LIMIT_EXCEEDED`); mandatory idempotency key; consumes session (`domains/18 §2` one-session-one-transaction); routing outcome in response or via first poll (`NO_AGENT_AVAILABLE` as state) |
| `GET /checkout/v1/transaction` | the poll: player-safe projection of the bound transaction (state, snapshot payment card for deposits, countdown timestamps server-computed, terminal outcomes incl. requested/credited pair) — cadence guidance via `Retry-After`-style hint header |
| `POST /checkout/v1/deposits/submit-payment` | external reference (+ optional `proof_upload_id`); duplicate ⇒ `EXTERNAL_REFERENCE_ALREADY_USED` inline (stays AWAITING, `domains/07 §5.4`); CAS-guarded vs expiry |
| `POST /checkout/v1/uploads` | proof upload intent → signed-URL flow (Files pipeline; size/type server-verified; scan async — submission never blocks on scan) |
| `POST /checkout/v1/withdrawals` | create within session: destination + holder (format per method), explicit `destination_confirmed: true` required (the `frontend/05 §4` contract step); mandatory key; consumes session; hold outcome via poll (`HOLD_FAILED` terminal projection) |
| `GET /checkout/v1/support-context` | tenant support links + the transaction public ref for quoting |
| `POST /checkout/v1/withdrawals/cancel` | **player-initiated cancel** (CHG-0005; feature `player_withdrawal_cancel`, `domains/27`): session bearer bound to the withdrawal the session created; mandatory idempotency key; `resource_version` per `api/01 §4`; legal only while the projection carries `cancellable: true` (server truth = `domains/27 §3` window; Flow 10 player actor path); responses: 202-style pending (`CANCEL_PENDING` projection), `INVALID_STATE_TRANSITION` (lost the race to "start processing" — player copy "being processed"), `LIMIT_EXCEEDED` (`player_withdrawal_cancels_per_day`), `FEATURE_DISABLED`, `SESSION_INVALID`; iframe-profile ceiling 5/hour per session (`security/06 §3`) |

Nothing else exists: no player identity endpoints, no history, no lists — one session, one transaction, its status, and (since 1.5.0) its player-initiated cancel while cancellable (deliberate minimality; the betting site owns the player relationship).

## 4. Projection rules (restated binding)

Responses draw exclusively from the `domains/18 §6` player-visible allowlist; FROZEN_FOR_REVIEW / RECOVERY_PENDING project as `PROCESSING`; cancellation reasons project category-level player-safe copy keys (`frontend/05 §4` — incl. `player_cancelled` and `provider_cancelled`, CHG-0005); the withdrawal projection carries an explicit `cancellable: true|false` field (`domains/27 §7`) so the UI never infers legality; no internal identifiers, agent identity (beyond the deposit payment snapshot), or staff data ever.

## 5. Errors

`SESSION_INVALID`, `VALIDATION_FAILED` (+fields), `LIMIT_EXCEEDED` (with `limit_key`/`window_ends_at`, `api/09 §3.2`), `FEATURE_DISABLED` (cancel endpoint), `EXTERNAL_REFERENCE_ALREADY_USED`, `NO_AGENT_AVAILABLE` (as state), `PROVIDER_UNAVAILABLE`, `INVALID_STATE_TRANSITION` (resume desync ⇒ client re-polls), 429. Tamper-pattern rejections increment the S-counter without distinctive responses (`domains/18 §3`).

## 6. Tests / acceptance criteria

Session matrix (valid/expired/revoked/consumed); tamper matrix (every non-authoritative input contradiction); one-session-one-transaction; caps/limits; duplicate-ref; destination-confirmation requirement; projection allowlist audit (generated against `domains/18` constants); poll-hint behavior; throttle tests. Acceptance: OpenAPI parity; `frontend/05` builds with zero out-of-catalog calls; the static "renders only session+transaction data" audit passes against this catalog.

## 7. Dependencies

`api/01/08/09`, `domains/07/08/10/18`, `frontend/05`, `backend/09` (Files), `security/06`.
