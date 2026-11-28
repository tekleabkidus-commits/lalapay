---
doc_id: domains/16
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.0.0
---

# DOMAINS 16 — TELEGRAM
## Tenant-bot notification channel: linking, delivery, outage tolerance, and the notification-only boundary

**Classification:** NORMATIVE. Normative owner of Telegram integration rules. Pipeline position: `domains/17 §7`. Queue isolation: `backend/05 §4`. Table: `database/02 §6` (`agent_telegram_connections`).
**Source requirements:** Spec §10 (all), §11A.7, §29.4 (authority list).

---

## 1. Purpose

Give agents fast, familiar push notifications through each tenant's own Telegram bot — while keeping Telegram categorically outside the trust boundary: it notifies, it never acts.

## 2. The boundary (normative, absolute)

Telegram must never: confirm deposits, claim payouts, submit PNF, change any financial or lifecycle state, or serve as an authentication factor. No inbound Telegram message is ever mapped to a platform command; the bot's inbound handling is limited to the linking handshake and static help replies. (Spec §10.4; authority list §29.4.) Deep links in messages open the **portal** (authenticated there) — the link carries only a resource public-ref route, never an action or token that performs one.

## 3. Tenant bot model

One bot per tenant (tenant-configured token via `telegram.edit_bot` (+ the `telegram.*` set); token in KMS, `security/09`); SaaS provides setup guidance; bot identity is part of tenant branding. Platform-level shared bot is rejected (cross-tenant identity confusion + single-token blast radius).

## 4. Linking (normative flow)

```text
Portal (authenticated agent) → "Connect Telegram" → server mints single-use,
short-TTL linking token → deep link t.me/{bot}?start={token} → agent hits Start
→ bot receives /start token + sender's NUMERIC Telegram ID → server validates
token (unused, unexpired, tenant/agent bound) → stores (tenant, agent,
numeric_id) → confirmation both sides.
```

Rules: **numeric ID only, never username** (usernames mutate — Spec §10.1); token single-use + TTL (default 10 min); re-link replaces after explicit confirmation; **secondary accounts** supported (multiple numeric IDs per agent, one primary; each linked via its own token); disconnect available portal-side and via bot `/stop` (soft: `disconnected_at`); all link/unlink events audited.

## 5. Message content (minimal-PII rule)

Templates carry: event class, resource public-ref, masked amounts per tenant policy (default: amount shown for the agent's own assignments — their working data), masked counterparty forms only, deep link. Never: full player identifiers, unmasked destinations/accounts, references beyond our public refs, staff identities. Localized per tenant/agent language.

## 6. Delivery & outage tolerance

Dispatched from the isolated `queue:telegram` (`backend/05 §4`); bounded retries with backoff on 429/5xx honoring Telegram retry-after; per-tenant send-rate ceilings; sustained failure ⇒ channel circuit + Health alert + fallback reliance on in-app/push (which carry the critical class anyway — `domains/17 §7`). **Delivery failure never blocks or alters anything** (Spec §11A.7); blocked-bot / deleted-account responses mark the connection stale and notify the agent in-portal to re-link.

## 7. Security

Webhook (if used for inbound linking confirmations) follows `api/07 §2` verification with Telegram's secret-token header; token storage KMS-only; linking tokens hashed at rest; anomalous linking patterns (one numeric ID across many agents/tenants) are fraud signals (`domains/15`; account-sharing indicator).

## 8. Observability / Tests

Delivery success/latency per tenant, circuit states, stale-connection counts, linking funnel. Tests: linking token matrix (reuse, expiry, cross-agent), numeric-ID-only storage assertion, boundary tests (inbound message → provably no state change; command-shaped messages ignored + logged), outage simulation (queue drains later; zero financial impact), minimal-PII template audit (generated field scan), secondary/primary semantics.

## 9. Dependencies / implementation notes

`domains/17`, `backend/05`, `security/09`, `frontend/02` (connection UX). Implementation: one `TelegramDispatcher` adapter; template registry shared with the notification builder; per-tenant bot clients cached with token-version invalidation.


**Toggle (CHG-0005):** `domains/28 §3` key `telegram_notifications` — OFF stops new Telegram deliveries and new link-token issuance; connections are retained (`agent_telegram_connections` never delete); critical in-app notifications are unaffected (`domains/17 §7`).
