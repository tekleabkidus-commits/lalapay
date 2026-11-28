# Source guide — domains/16

Baseline version: **1.0.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/16-TELEGRAM.md](../baseline-2.1.0/docs-engineering/domains/16-TELEGRAM.md). SHA-256: `b90104fb32c9b643a63f8491818b68b61ab02683f810095cd96797935d1543ac`.

Primary planning allocation: [E11](../../engineering/E11/README.md). Consuming work packages: [E11.05](../../engineering/E11/E11.05/README.md), [E11.06](../../engineering/E11/E11.06/README.md), [E11.07](../../engineering/E11/E11.07/README.md), [U11.01](../../ui/U11/U11.01/README.md), [U11.02](../../ui/U11/U11.02/README.md), [U11.03](../../ui/U11/U11.03/README.md), [U11.04](../../ui/U11/U11.04/README.md), [U11.05](../../ui/U11/U11.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC054-S001: Document preamble and metadata](#src054-s001)
- [SRC054-S002: DOMAINS 16 — TELEGRAM](#src054-s002)
- [SRC054-S003: Tenant-bot notification channel: linking, delivery, outage tolerance, and the notification-only boundary](#src054-s003)
- [SRC054-S004: 1. Purpose](#src054-s004)
- [SRC054-S005: 2. The boundary (normative, absolute)](#src054-s005)
- [SRC054-S006: 3. Tenant bot model](#src054-s006)
- [SRC054-S007: 4. Linking (normative flow)](#src054-s007)
- [SRC054-S008: 5. Message content (minimal-PII rule)](#src054-s008)
- [SRC054-S009: 6. Delivery & outage tolerance](#src054-s009)
- [SRC054-S010: 7. Security](#src054-s010)
- [SRC054-S011: 8. Observability / Tests](#src054-s011)
- [SRC054-S012: 9. Dependencies / implementation notes](#src054-s012)

<a id="src054-s001"></a>

## SRC054-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/16
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.0.0
---


---

<a id="src054-s002"></a>

## SRC054-S002 — DOMAINS 16 — TELEGRAM

Original source lines 10–10. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 16 — TELEGRAM

---

<a id="src054-s003"></a>

## SRC054-S003 — Tenant-bot notification channel: linking, delivery, outage tolerance, and the notification-only boundary

Original source lines 11–17. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Tenant-bot notification channel: linking, delivery, outage tolerance, and the notification-only boundary

**Classification:** NORMATIVE. Normative owner of Telegram integration rules. Pipeline position: `domains/17 §7`. Queue isolation: `backend/05 §4`. Table: `database/02 §6` (`agent_telegram_connections`).
**Source requirements:** Spec §10 (all), §11A.7, §29.4 (authority list).

---


---

<a id="src054-s004"></a>

## SRC054-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give agents fast, familiar push notifications through each tenant's own Telegram bot — while keeping Telegram categorically outside the trust boundary: it notifies, it never acts.


---

<a id="src054-s005"></a>

## SRC054-S005 — 2. The boundary (normative, absolute)

Original source lines 22–25. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. The boundary (normative, absolute)

Telegram must never: confirm deposits, claim payouts, submit PNF, change any financial or lifecycle state, or serve as an authentication factor. No inbound Telegram message is ever mapped to a platform command; the bot's inbound handling is limited to the linking handshake and static help replies. (Spec §10.4; authority list §29.4.) Deep links in messages open the **portal** (authenticated there) — the link carries only a resource public-ref route, never an action or token that performs one.


---

<a id="src054-s006"></a>

## SRC054-S006 — 3. Tenant bot model

Original source lines 26–29. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Tenant bot model

One bot per tenant (tenant-configured token via `telegram.edit_bot` (+ the `telegram.*` set); token in KMS, `security/09`); SaaS provides setup guidance; bot identity is part of tenant branding. Platform-level shared bot is rejected (cross-tenant identity confusion + single-token blast radius).


---

<a id="src054-s007"></a>

## SRC054-S007 — 4. Linking (normative flow)

Original source lines 30–41. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Linking (normative flow)

```text
Portal (authenticated agent) → "Connect Telegram" → server mints single-use,
short-TTL linking token → deep link t.me/{bot}?start={token} → agent hits Start
→ bot receives /start token + sender's NUMERIC Telegram ID → server validates
token (unused, unexpired, tenant/agent bound) → stores (tenant, agent,
numeric_id) → confirmation both sides.
```

Rules: **numeric ID only, never username** (usernames mutate — Spec §10.1); token single-use + TTL (default 10 min); re-link replaces after explicit confirmation; **secondary accounts** supported (multiple numeric IDs per agent, one primary; each linked via its own token); disconnect available portal-side and via bot `/stop` (soft: `disconnected_at`); all link/unlink events audited.


---

<a id="src054-s008"></a>

## SRC054-S008 — 5. Message content (minimal-PII rule)

Original source lines 42–45. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Message content (minimal-PII rule)

Templates carry: event class, resource public-ref, masked amounts per tenant policy (default: amount shown for the agent's own assignments — their working data), masked counterparty forms only, deep link. Never: full player identifiers, unmasked destinations/accounts, references beyond our public refs, staff identities. Localized per tenant/agent language.


---

<a id="src054-s009"></a>

## SRC054-S009 — 6. Delivery & outage tolerance

Original source lines 46–49. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Delivery & outage tolerance

Dispatched from the isolated `queue:telegram` (`backend/05 §4`); bounded retries with backoff on 429/5xx honoring Telegram retry-after; per-tenant send-rate ceilings; sustained failure ⇒ channel circuit + Health alert + fallback reliance on in-app/push (which carry the critical class anyway — `domains/17 §7`). **Delivery failure never blocks or alters anything** (Spec §11A.7); blocked-bot / deleted-account responses mark the connection stale and notify the agent in-portal to re-link.


---

<a id="src054-s010"></a>

## SRC054-S010 — 7. Security

Original source lines 50–53. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Security

Webhook (if used for inbound linking confirmations) follows `api/07 §2` verification with Telegram's secret-token header; token storage KMS-only; linking tokens hashed at rest; anomalous linking patterns (one numeric ID across many agents/tenants) are fraud signals (`domains/15`; account-sharing indicator).


---

<a id="src054-s011"></a>

## SRC054-S011 — 8. Observability / Tests

Original source lines 54–57. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Observability / Tests

Delivery success/latency per tenant, circuit states, stale-connection counts, linking funnel. Tests: linking token matrix (reuse, expiry, cross-agent), numeric-ID-only storage assertion, boundary tests (inbound message → provably no state change; command-shaped messages ignored + logged), outage simulation (queue drains later; zero financial impact), minimal-PII template audit (generated field scan), secondary/primary semantics.


---

<a id="src054-s012"></a>

## SRC054-S012 — 9. Dependencies / implementation notes

Original source lines 58–63. Mapping: document-level fallback. Review queue: E11.05, E11.06, E11.07, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Dependencies / implementation notes

`domains/17`, `backend/05`, `security/09`, `frontend/02` (connection UX). Implementation: one `TelegramDispatcher` adapter; template registry shared with the notification builder; per-tenant bot clients cached with token-version invalidation.


**Toggle (CHG-0005):** `domains/28 §3` key `telegram_notifications` — OFF stops new Telegram deliveries and new link-token issuance; connections are retained (`agent_telegram_connections` never delete); critical in-app notifications are unaffected (`domains/17 §7`).
