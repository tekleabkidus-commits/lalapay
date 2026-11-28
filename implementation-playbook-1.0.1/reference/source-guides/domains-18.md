# Source guide — domains/18

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/18-IFRAME.md](../baseline-2.1.0/docs-engineering/domains/18-IFRAME.md). SHA-256: `2e80446a0a2b889dc7b785b34d35e93328d5dcea6a401a2b1587430b5c5658e3`.

Primary planning allocation: [E9](../../engineering/E09/README.md). Consuming work packages: [E9.01](../../engineering/E09/E9.01/README.md), [E9.02](../../engineering/E09/E9.02/README.md), [E9.05](../../engineering/E09/E9.05/README.md), [U9.01](../../ui/U09/U9.01/README.md), [U9.02](../../ui/U09/U9.02/README.md), [U9.03](../../ui/U09/U9.03/README.md), [U9.04](../../ui/U09/U9.04/README.md), [U9.05](../../ui/U09/U9.05/README.md), [U9.06](../../ui/U09/U9.06/README.md), [U9.07](../../ui/U09/U9.07/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC056-S001: Document preamble and metadata](#src056-s001)
- [SRC056-S002: DOMAINS 18 — IFRAME](#src056-s002)
- [SRC056-S003: Checkout-session authority, embedding security, and the parent-frame protocol](#src056-s003)
- [SRC056-S004: 1. Purpose](#src056-s004)
- [SRC056-S005: 2. Session lifecycle (normative)](#src056-s005)
- [SRC056-S006: 3. Authority rules (normative, the anti-tamper core)](#src056-s006)
- [SRC056-S007: 4. Origin & embedding policy](#src056-s007)
- [SRC056-S008: 5. Rate limiting & abuse](#src056-s008)
- [SRC056-S009: 6. Status-view mode](#src056-s009)
- [SRC056-S010: 7. postMessage protocol (normative)](#src056-s010)
- [SRC056-S011: 8. Failure modes](#src056-s011)
- [SRC056-S012: 9. Observability](#src056-s012)
- [SRC056-S013: 10. Tests / acceptance criteria](#src056-s013)
- [SRC056-S014: 11. Dependencies / implementation notes](#src056-s014)

<a id="src056-s001"></a>

## SRC056-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/18
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src056-s002"></a>

## SRC056-S002 — DOMAINS 18 — IFRAME

Original source lines 9–9. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 18 — IFRAME

---

<a id="src056-s003"></a>

## SRC056-S003 — Checkout-session authority, embedding security, and the parent-frame protocol

Original source lines 10–16. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Checkout-session authority, embedding security, and the parent-frame protocol

**Classification:** NORMATIVE. Normative owner of: checkout-session lifecycle and authority rules, origin/embedding policy, and the postMessage protocol. Table: `database/02 §5.12`. UX over this model: `frontend/05`. Browser-security hardening details: `frontend/09` + `security/07`.
**Source requirements:** Spec §6, §28 (all), §37A.6, §30.9 (intents); `backend/07 §5` derivation row.

---


---

<a id="src056-s004"></a>

## SRC056-S004 — 1. Purpose

Original source lines 17–20. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Let tenants embed checkout anywhere their sites run while the platform trusts none of it: the browser context, URL, origin header, and parent page are all untrusted inputs — the server-created session row is the only financial context authority (Spec §28.1).


---

<a id="src056-s005"></a>

## SRC056-S005 — 2. Session lifecycle (normative)

Original source lines 21–41. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src056-s006"></a>

## SRC056-S006 — 3. Authority rules (normative, the anti-tamper core)

Original source lines 42–45. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Authority rules (normative, the anti-tamper core)

Never authoritative: URL/query params, Origin/Referer beyond the §4 gate, postMessage content, hidden fields, client-computed amounts, localStorage anything. Always recomputed server-side from the session row + live transaction state: tenant, player, allowed methods, amount bounds, current step legality. A request whose parameters contradict the session is rejected and counted (S-telemetry on rates); nothing "corrects" toward client claims.


---

<a id="src056-s007"></a>

## SRC056-S007 — 4. Origin & embedding policy

Original source lines 46–49. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Origin & embedding policy

Per-tenant `iframe_allowed_origins` (SaaS-managed, Spec §6): enforced two ways — CSP `frame-ancestors` on iframe responses built from the tenant's list, and Origin-header validation on session-scoped API calls (hardening layers; the session token remains the authenticator — origin checks reduce abuse surface, they don't grant trust). Non-embedded direct open is allowed only if tenant policy permits (config; default deny → blank interstitial). All other apps ship deny-framing (`frontend/01 §2` CSP split).


---

<a id="src056-s008"></a>

## SRC056-S008 — 5. Rate limiting & abuse

Original source lines 50–53. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Rate limiting & abuse

Strict per-session and per-IP throttles on the iframe surface (`backend/02 §6` profile; values in `security/06`); session-creation rate ceilings per credential; enumeration hardening: session tokens unguessable, transaction refs viewable only through their session (uniform 404 otherwise); proof-upload constraints (size/type/scan pipeline via Files module).


---

<a id="src056-s009"></a>

## SRC056-S009 — 6. Status-view mode

Original source lines 54–57. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Status-view mode

Read-only rendering of a bound transaction's player-safe state (the `frontend/05` state screens) for: post-consumption session lifetime, and reload/resume. Exposes only player-visible fields (no agent identity beyond the snapshot's payment details on deposits, no internal states — frozen/recovery render as Processing per `domains/10 §8.2`).


---

<a id="src056-s010"></a>

## SRC056-S010 — 7. postMessage protocol (normative)

Original source lines 58–68. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. postMessage protocol (normative)

```text
iframe → parent:  checkout.ready {height} · checkout.resize {height}
                  · checkout.state {status: player-visible enum}
                  · checkout.close {reason: completed|cancelled|error}
parent → iframe:  (nothing trusted; optional checkout.focus hint tolerated)
```

Rules: iframe posts only to the session's matched embedding origin (exact targetOrigin, never `*`); inbound messages are hints at most — no state, no data, no commands accepted; payloads carry no PII/amounts beyond the coarse status enum; protocol versioned in the ready event.


---

<a id="src056-s011"></a>

## SRC056-S011 — 8. Failure modes

Original source lines 69–72. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Failure modes

Session store latency ⇒ iframe fails closed (loading → error, no cached trust); origin-list misconfig ⇒ embed blocked loudly (operator-visible error page + tenant health note); emergency controls ⇒ new sessions refused per scope while live transactions continue their state machines (Spec §21 boundary).


---

<a id="src056-s012"></a>

## SRC056-S012 — 9. Observability

Original source lines 73–76. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Observability

Session funnel (created→consumed→terminal), tamper-rejection counters (S), origin-block counts, token-auth failures, resume rates, per-tenant embed health.


---

<a id="src056-s013"></a>

## SRC056-S013 — 10. Tests / acceptance criteria

Original source lines 77–80. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Tests / acceptance criteria

`qa/09`+`qa/07`: tamper matrix (every §3 non-authoritative input contradicting session ⇒ reject+count); one-session-one-transaction; consumed/expired/revoked behaviors; origin matrix (allowed/disallowed embed, API-origin mismatch); token hashing (no plaintext at rest/logs — scans); postMessage targetOrigin discipline + inbound-ignore proof; status-view field-exposure audit (player-visible allowlist); throttle behavior. Acceptance: derivation row (`backend/07 §5`) holds — no code path reads tenant from anything but the session; `frontend/05` renders exclusively from session+transaction APIs (its static audit).


---

<a id="src056-s014"></a>

## SRC056-S014 — 11. Dependencies / implementation notes

Original source lines 81–83. Mapping: document-level fallback. Review queue: E9.01, E9.02, E9.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Dependencies / implementation notes

`database/02 §5.12`, `backend/07 §5`, `api/06`, `frontend/05/09`, `security/06/07`, `domains/07/10` (player-visible state maps). Implementation: `CheckoutSessionGuard` middleware owns token→session→context; the player-visible field allowlists are shared constants with `frontend/05` (generated types).
