# Source guide — backend/08

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md](../baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md). SHA-256: `e9c6989c0fdf3e0860608dad065cf9167a24665797c5bf2e4511bb3ce12f0b70`.

Primary planning allocation: [E2](../../engineering/E02/README.md). Consuming work packages: [E2.01](../../engineering/E02/E2.01/README.md), [E2.04](../../engineering/E02/E2.04/README.md), [E2.06](../../engineering/E02/E2.06/README.md), [E4.01](../../engineering/E04/E4.01/README.md), [E4.02](../../engineering/E04/E4.02/README.md), [E4.06](../../engineering/E04/E4.06/README.md), [U2.01](../../ui/U02/U2.01/README.md), [U2.02](../../ui/U02/U2.02/README.md), [U2.03](../../ui/U02/U2.03/README.md), [U2.04](../../ui/U02/U2.04/README.md), [U2.05](../../ui/U02/U2.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC024-S001: Document preamble and metadata](#src024-s001)
- [SRC024-S002: BACKEND 08 — AUTHENTICATION & AUTHORIZATION](#src024-s002)
- [SRC024-S003: Identity mechanics per realm: guards, sessions, MFA, credentials, and the authz wiring](#src024-s003)
- [SRC024-S004: 1. Purpose](#src024-s004)
- [SRC024-S005: 2. Realms & guards](#src024-s005)
- [SRC024-S006: 3. Password & credential policy](#src024-s006)
- [SRC024-S007: 4. Sessions](#src024-s007)
- [SRC024-S008: 5. MFA](#src024-s008)
- [SRC024-S009: 6. Machine credentials (provider API)](#src024-s009)
- [SRC024-S010: 7. Authorization wiring](#src024-s010)
- [SRC024-S011: 8. Errors](#src024-s011)
- [SRC024-S012: 9. Observability](#src024-s012)
- [SRC024-S013: 10. Edge cases / failure modes](#src024-s013)
- [SRC024-S014: 11. Tests / acceptance criteria](#src024-s014)
- [SRC024-S015: 12. Dependencies / implementation notes](#src024-s015)

<a id="src024-s001"></a>

## SRC024-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: backend/08
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src024-s002"></a>

## SRC024-S002 — BACKEND 08 — AUTHENTICATION & AUTHORIZATION

Original source lines 9–9. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# BACKEND 08 — AUTHENTICATION & AUTHORIZATION

---

<a id="src024-s003"></a>

## SRC024-S003 — Identity mechanics per realm: guards, sessions, MFA, credentials, and the authz wiring

Original source lines 10–16. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Identity mechanics per realm: guards, sessions, MFA, credentials, and the authz wiring

**Classification:** NORMATIVE for authentication mechanics and session policy. Permission semantics: `security/03` (this document wires, that one decides). Surfaces/guards table: `backend/02 §6`. Threats: `security/01–02`.
**Source requirements:** Spec §5.1–5.3, §37.1–37.3, §37A.7–37A.9, §37A.19; `backend/07 §5` derivation coupling.

---


---

<a id="src024-s004"></a>

## SRC024-S004 — 1. Purpose

Original source lines 17–20. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Fix how each actor class proves identity, how sessions live and die, how MFA enrolls and steps up, and how machine credentials work — so `security/03`'s model always executes against a correctly identified principal in a correctly derived tenant.


---

<a id="src024-s005"></a>

## SRC024-S005 — 2. Realms & guards

Original source lines 21–33. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src024-s006"></a>

## SRC024-S006 — 3. Password & credential policy

Original source lines 34–37. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Password & credential policy

Current-Laravel-default hashing (argon2id/bcrypt per framework support); breach-list screening on set/change; rate-limited login with per-account + per-IP throttles and lockout-with-notification (credential-stuffing posture, Spec §37A.8); no security questions; reset via single-use, short-TTL, hashed tokens; all auth events audited (success/fail/lockout/reset) with device/IP.


---

<a id="src024-s007"></a>

## SRC024-S007 — 4. Sessions

Original source lines 38–41. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Sessions

Server-side sessions; rotation on privilege change and login (fixation defense); absolute + idle lifetimes per realm (staff shorter than agents; SaaS shortest — values in config, `infrastructure/02`); concurrent-session visibility + revoke-others in profile (`user_sessions` visibility table, `database/02 §6`); **lifecycle coupling:** agent → SUSPENDED/BLOCKED/RISK_FROZEN triggers session revocation via the `agent.status_changed` fan-out consumer (`backend/05 §6`) — a blocked agent's portal dies within the fan-out latency, and every request re-checks lifecycle at the Policy layer anyway (defense pair).


---

<a id="src024-s008"></a>

## SRC024-S008 — 5. MFA

Original source lines 42–48. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. MFA

- **Enrollment:** TOTP baseline all realms; WebAuthn/security-key supported and default-required for SaaS realm; recovery codes (one-time, hashed).
- **Login-time MFA:** required for staff/SaaS; tenant-config for agents (default on for agents holding `manual_deposits.create`).
- **Step-up:** dangerous actions demand fresh verification per `security/03 §5`; step-up bound to session + recorded in `mfa_reauth_events`; intent replay via same idempotency key (`api/09`).
- Rate-limited verification attempts; enrollment changes are themselves dangerous-classed (step-up + audit).


---

<a id="src024-s009"></a>

## SRC024-S009 — 6. Machine credentials (provider API)

Original source lines 49–52. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Machine credentials (provider API)

Per-integration credential records (`api_credentials`) hold metadata + KMS refs only — no secret material in PostgreSQL (`database/02 §6`; Spec §37.3). Dual-secret rotation windows supported natively (`api/07 §9`); scopes bind credential → integration → tenant (derivation row, `backend/07 §5`); per-credential rate ceilings + anomaly alerts (unusual volume/geography → S-event, compromised-credential runbook `operations/11` hooks).


---

<a id="src024-s010"></a>

## SRC024-S010 — 7. Authorization wiring

Original source lines 53–56. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Authorization wiring

Guard resolves principal → TenantContext derivation middleware → Policy layer calls the `security/03` resolver → step-up gate for dangerous routes (route metadata) → handler-level dual-control guards inside transactions. Order is fixed by `backend/02 §6`; an endpoint missing Policy or step-up metadata fails the architecture scan (`security/03 §12`).


---

<a id="src024-s011"></a>

## SRC024-S011 — 8. Errors

Original source lines 57–60. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Errors

`UNAUTHENTICATED`, `SESSION_INVALID`, `MFA_REAUTH_REQUIRED`, `FORBIDDEN`, lockout responses (429/423-class with safe messaging), all per `api/09`; auth error bodies never distinguish user-exists/doesn't (enumeration hardening).


---

<a id="src024-s012"></a>

## SRC024-S012 — 9. Observability

Original source lines 61–64. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Observability

Auth funnel metrics per realm (success/fail/lockout/MFA-fail), session population, revocation latency (status-change → session-dead histogram — SLO'd), credential anomaly scores, step-up demand/success rates.


---

<a id="src024-s013"></a>

## SRC024-S013 — 10. Edge cases / failure modes

Original source lines 65–68. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Edge cases / failure modes

Redis/session-store outage ⇒ auth fails closed (no sessionless fallback); KMS outage ⇒ provider calls fail AMBIGUOUS-safe upstream (no plaintext fallback); clock skew and TOTP windows bounded; WebAuthn unavailable clients fall back per realm policy (never silently weaker for SaaS). Agent device loss ⇒ staff-assisted MFA reset (dangerous-classed, audited, identity-verification procedure in `operations/01`).


---

<a id="src024-s014"></a>

## SRC024-S014 — 11. Tests / acceptance criteria

Original source lines 69–72. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Tests / acceptance criteria

Per realm: login/lockout/reset/rotation/fixation/concurrent-revoke suites; lifecycle-revocation latency test; step-up expiry matrix; enumeration-response uniformity; credential rotation overlap (`qa/09`). Acceptance: guard↔surface parity (architecture test), zero secret material in DB dumps (scan), revocation SLO met in staging soak.


---

<a id="src024-s015"></a>

## SRC024-S015 — 12. Dependencies / implementation notes

Original source lines 73–75. Mapping: document-level fallback. Review queue: E2.01, E2.04, E2.06, E4.01, E4.02, E4.06, U2.01, U2.02, U2.03, U2.04, U2.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Dependencies / implementation notes

`security/03`, `backend/02 §6`, `backend/07 §5`, `api/07/09`, `database/02 §4.2/§6`, `security/09` (KMS), `frontend/09`. Ships in Foundation with Identity module; WebAuthn for SaaS before first production tenant.
