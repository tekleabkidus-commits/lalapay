---
doc_id: backend/08
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# BACKEND 08 — AUTHENTICATION & AUTHORIZATION
## Identity mechanics per realm: guards, sessions, MFA, credentials, and the authz wiring

**Classification:** NORMATIVE for authentication mechanics and session policy. Permission semantics: `security/03` (this document wires, that one decides). Surfaces/guards table: `backend/02 §6`. Threats: `security/01–02`.
**Source requirements:** Spec §5.1–5.3, §37.1–37.3, §37A.7–37A.9, §37A.19; `backend/07 §5` derivation coupling.

---

## 1. Purpose

Fix how each actor class proves identity, how sessions live and die, how MFA enrolls and steps up, and how machine credentials work — so `security/03`'s model always executes against a correctly identified principal in a correctly derived tenant.

## 2. Realms & guards

| Realm | Principal | Mechanism |
|---|---|---|
| `auth:agent` | agents | session-cookie SPA auth (Laravel session guard), agent user table, tenant fixed at login |
| `auth:tenant_user` | tenant staff | same mechanism, separate table/guard — **no shared user table** with agents (distinct realms, Spec §5.1) |
| `auth:saas_user` | SaaS staff | separate guard + table; hardware-key MFA strongly preferred |
| iframe session | player context | opaque session token (server-to-server created), hashed at rest (`database/02 §5.12`), no cookies across embedder boundaries |
| provider API | machine | per-integration credentials + request signing (`api/07 §2` inbound; outbound per adapter) |
| internal | ops | network policy + ops auth (`backend/02 §6`) |

Session-cookie SPA choice (vs bearer JWTs) rationale: revocability (instant server-side kill — required for lifecycle changes/session revocation, Spec §37.1), no token storage in JS-accessible surfaces (`frontend/09` no-secrets-in-localStorage rule falls out for free), CSRF handled by the framework's XSRF pairing. Stateless JWTs are rejected for user realms (revocation latency is unacceptable for BLOCKED agents).

## 3. Password & credential policy

Current-Laravel-default hashing (argon2id/bcrypt per framework support); breach-list screening on set/change; rate-limited login with per-account + per-IP throttles and lockout-with-notification (credential-stuffing posture, Spec §37A.8); no security questions; reset via single-use, short-TTL, hashed tokens; all auth events audited (success/fail/lockout/reset) with device/IP.

## 4. Sessions

Server-side sessions; rotation on privilege change and login (fixation defense); absolute + idle lifetimes per realm (staff shorter than agents; SaaS shortest — values in config, `infrastructure/02`); concurrent-session visibility + revoke-others in profile (`user_sessions` visibility table, `database/02 §6`); **lifecycle coupling:** agent → SUSPENDED/BLOCKED/RISK_FROZEN triggers session revocation via the `agent.status_changed` fan-out consumer (`backend/05 §6`) — a blocked agent's portal dies within the fan-out latency, and every request re-checks lifecycle at the Policy layer anyway (defense pair).

## 5. MFA

- **Enrollment:** TOTP baseline all realms; WebAuthn/security-key supported and default-required for SaaS realm; recovery codes (one-time, hashed).
- **Login-time MFA:** required for staff/SaaS; tenant-config for agents (default on for agents holding `manual_deposits.create`).
- **Step-up:** dangerous actions demand fresh verification per `security/03 §5`; step-up bound to session + recorded in `mfa_reauth_events`; intent replay via same idempotency key (`api/09`).
- Rate-limited verification attempts; enrollment changes are themselves dangerous-classed (step-up + audit).

## 6. Machine credentials (provider API)

Per-integration credential records (`api_credentials`) hold metadata + KMS refs only — no secret material in PostgreSQL (`database/02 §6`; Spec §37.3). Dual-secret rotation windows supported natively (`api/07 §9`); scopes bind credential → integration → tenant (derivation row, `backend/07 §5`); per-credential rate ceilings + anomaly alerts (unusual volume/geography → S-event, compromised-credential runbook `operations/11` hooks).

## 7. Authorization wiring

Guard resolves principal → TenantContext derivation middleware → Policy layer calls the `security/03` resolver → step-up gate for dangerous routes (route metadata) → handler-level dual-control guards inside transactions. Order is fixed by `backend/02 §6`; an endpoint missing Policy or step-up metadata fails the architecture scan (`security/03 §12`).

## 8. Errors

`UNAUTHENTICATED`, `SESSION_INVALID`, `MFA_REAUTH_REQUIRED`, `FORBIDDEN`, lockout responses (429/423-class with safe messaging), all per `api/09`; auth error bodies never distinguish user-exists/doesn't (enumeration hardening).

## 9. Observability

Auth funnel metrics per realm (success/fail/lockout/MFA-fail), session population, revocation latency (status-change → session-dead histogram — SLO'd), credential anomaly scores, step-up demand/success rates.

## 10. Edge cases / failure modes

Redis/session-store outage ⇒ auth fails closed (no sessionless fallback); KMS outage ⇒ provider calls fail AMBIGUOUS-safe upstream (no plaintext fallback); clock skew and TOTP windows bounded; WebAuthn unavailable clients fall back per realm policy (never silently weaker for SaaS). Agent device loss ⇒ staff-assisted MFA reset (dangerous-classed, audited, identity-verification procedure in `operations/01`).

## 11. Tests / acceptance criteria

Per realm: login/lockout/reset/rotation/fixation/concurrent-revoke suites; lifecycle-revocation latency test; step-up expiry matrix; enumeration-response uniformity; credential rotation overlap (`qa/09`). Acceptance: guard↔surface parity (architecture test), zero secret material in DB dumps (scan), revocation SLO met in staging soak.

## 12. Dependencies / implementation notes

`security/03`, `backend/02 §6`, `backend/07 §5`, `api/07/09`, `database/02 §4.2/§6`, `security/09` (KMS), `frontend/09`. Ships in Foundation with Identity module; WebAuthn for SaaS before first production tenant.
