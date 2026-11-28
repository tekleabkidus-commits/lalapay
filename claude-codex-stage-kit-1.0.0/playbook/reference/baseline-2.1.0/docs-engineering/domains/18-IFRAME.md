---
doc_id: domains/18
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# DOMAINS 18 — IFRAME
## Checkout-session authority, embedding security, and the parent-frame protocol

**Classification:** NORMATIVE. Normative owner of: checkout-session lifecycle and authority rules, origin/embedding policy, and the postMessage protocol. Table: `database/02 §5.12`. UX over this model: `frontend/05`. Browser-security hardening details: `frontend/09` + `security/07`.
**Source requirements:** Spec §6, §28 (all), §37A.6, §30.9 (intents); `backend/07 §5` derivation row.

---

## 1. Purpose

Let tenants embed checkout anywhere their sites run while the platform trusts none of it: the browser context, URL, origin header, and parent page are all untrusted inputs — the server-created session row is the only financial context authority (Spec §28.1).

## 2. Session lifecycle (normative)

```text
Tenant/provider backend → server-to-server CREATE SESSION
  (credential-authenticated; tenant derived from credential — never payload;
   inputs: player provider-id, direction, amount policy, method allowlist,
   locale; provider intent bound where applicable — provider_intents Kind-2)
→ session row: ACTIVE, token minted (opaque, high-entropy, stored HASHED),
  expires_at (short; direction-tuned defaults)
→ tenant embeds iframe URL carrying the token
→ iframe API calls authenticate by token → session row → TenantContext
→ CONSUMED on transaction creation (one session : one transaction intent);
  EXPIRED by sweep; REVOKED by tenant/staff/emergency action
Post-consumption: the bound transaction's status remains viewable through the
session's status-view mode until session end-of-life; after that, status-view
requires a fresh session or the tenant's own UI (interpretation fixed here —
transactions never become publicly pollable by ref alone).
```

Rules: amount/method/player are session-bound — client submissions must fall inside session policy (violations: `VALIDATION_FAILED` + tamper counter); one-session-one-transaction (a second create on a CONSUMED session ⇒ 409; new business attempt = new session); token never appears in logs (hashed at rest, redacted in transit logging).

## 3. Authority rules (normative, the anti-tamper core)

Never authoritative: URL/query params, Origin/Referer beyond the §4 gate, postMessage content, hidden fields, client-computed amounts, localStorage anything. Always recomputed server-side from the session row + live transaction state: tenant, player, allowed methods, amount bounds, current step legality. A request whose parameters contradict the session is rejected and counted (S-telemetry on rates); nothing "corrects" toward client claims.

## 4. Origin & embedding policy

Per-tenant `iframe_allowed_origins` (SaaS-managed, Spec §6): enforced two ways — CSP `frame-ancestors` on iframe responses built from the tenant's list, and Origin-header validation on session-scoped API calls (hardening layers; the session token remains the authenticator — origin checks reduce abuse surface, they don't grant trust). Non-embedded direct open is allowed only if tenant policy permits (config; default deny → blank interstitial). All other apps ship deny-framing (`frontend/01 §2` CSP split).

## 5. Rate limiting & abuse

Strict per-session and per-IP throttles on the iframe surface (`backend/02 §6` profile; values in `security/06`); session-creation rate ceilings per credential; enumeration hardening: session tokens unguessable, transaction refs viewable only through their session (uniform 404 otherwise); proof-upload constraints (size/type/scan pipeline via Files module).

## 6. Status-view mode

Read-only rendering of a bound transaction's player-safe state (the `frontend/05` state screens) for: post-consumption session lifetime, and reload/resume. Exposes only player-visible fields (no agent identity beyond the snapshot's payment details on deposits, no internal states — frozen/recovery render as Processing per `domains/10 §8.2`).

## 7. postMessage protocol (normative)

```text
iframe → parent:  checkout.ready {height} · checkout.resize {height}
                  · checkout.state {status: player-visible enum}
                  · checkout.close {reason: completed|cancelled|error}
parent → iframe:  (nothing trusted; optional checkout.focus hint tolerated)
```

Rules: iframe posts only to the session's matched embedding origin (exact targetOrigin, never `*`); inbound messages are hints at most — no state, no data, no commands accepted; payloads carry no PII/amounts beyond the coarse status enum; protocol versioned in the ready event.

## 8. Failure modes

Session store latency ⇒ iframe fails closed (loading → error, no cached trust); origin-list misconfig ⇒ embed blocked loudly (operator-visible error page + tenant health note); emergency controls ⇒ new sessions refused per scope while live transactions continue their state machines (Spec §21 boundary).

## 9. Observability

Session funnel (created→consumed→terminal), tamper-rejection counters (S), origin-block counts, token-auth failures, resume rates, per-tenant embed health.

## 10. Tests / acceptance criteria

`qa/09`+`qa/07`: tamper matrix (every §3 non-authoritative input contradicting session ⇒ reject+count); one-session-one-transaction; consumed/expired/revoked behaviors; origin matrix (allowed/disallowed embed, API-origin mismatch); token hashing (no plaintext at rest/logs — scans); postMessage targetOrigin discipline + inbound-ignore proof; status-view field-exposure audit (player-visible allowlist); throttle behavior. Acceptance: derivation row (`backend/07 §5`) holds — no code path reads tenant from anything but the session; `frontend/05` renders exclusively from session+transaction APIs (its static audit).

## 11. Dependencies / implementation notes

`database/02 §5.12`, `backend/07 §5`, `api/06`, `frontend/05/09`, `security/06/07`, `domains/07/10` (player-visible state maps). Implementation: `CheckoutSessionGuard` middleware owns token→session→context; the player-visible field allowlists are shared constants with `frontend/05` (generated types).
