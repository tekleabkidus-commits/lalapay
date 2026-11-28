# Source guide — docs-external/integration/13

Baseline version: **2.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/13-IFRAME-EMBEDDING-REFERENCE.md](../baseline-2.1.0/docs-external/integration/13-IFRAME-EMBEDDING-REFERENCE.md). SHA-256: `ed6562e3273e327013f8f4d2b732b990ec5dc2990b31862e461e1e47550b6434`.

Primary planning allocation: [E9](../../engineering/E09/README.md). Consuming work packages: [U17.01](../../ui/U17/U17.01/README.md), [U17.02](../../ui/U17/U17.02/README.md), [U17.03](../../ui/U17/U17.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC148-S001: Document preamble and metadata](#src148-s001)
- [SRC148-S002: Lala Pay — Iframe Embedding Reference](#src148-s002)
- [SRC148-S003: For frontend teams embedding the Lala Pay checkout](#src148-s003)
- [SRC148-S004: 1. Embedding](#src148-s004)
- [SRC148-S005: 2. Origin registration](#src148-s005)
- [SRC148-S006: 3. postMessage events — the contract](#src148-s006)
- [SRC148-S007: 4. The one rule that matters](#src148-s007)
- [SRC148-S008: 5. Sizing & responsive behavior](#src148-s008)
- [SRC148-S009: 6. Reload, resume, multiple tabs](#src148-s009)
- [SRC148-S010: 7. Errors & support handoff](#src148-s010)
- [SRC148-S011: 8. Don'ts (each has broken a real integration somewhere)](#src148-s011)

<a id="src148-s001"></a>

## SRC148-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/integration/13
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.2.0
---


---

<a id="src148-s002"></a>

## SRC148-S002 — Lala Pay — Iframe Embedding Reference

Original source lines 10–10. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Iframe Embedding Reference

---

<a id="src148-s003"></a>

## SRC148-S003 — For frontend teams embedding the Lala Pay checkout

Original source lines 11–16. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## For frontend teams embedding the Lala Pay checkout

**Audience:** partner frontend engineers. **Companion:** `02-INTEGRATION-GUIDE.md §4–5` (the server-side half). Nothing in this document changes financial outcomes — that is the point of the design.

---


---

<a id="src148-s004"></a>

## SRC148-S004 — 1. Embedding

Original source lines 17–31. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Embedding

Your server creates the session (`POST /v1/checkout-sessions`) and passes `embed_url` to your page. Embed it directly:

```html
<iframe
  src="{embed_url}"
  allow="clipboard-write"
  style="width:100%; border:0; min-height:480px"
  title="Lala Pay Checkout">
</iframe>
```

Rules: HTTPS parent pages only; the `embed_url` is single-purpose and expires with the session — never cache or reuse it; never pass the raw session `token` to the browser (only `embed_url` belongs there); do not sandbox-attribute the iframe in ways that block same-iframe navigation or form submission.


---

<a id="src148-s005"></a>

## SRC148-S005 — 2. Origin registration

Original source lines 32–35. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Origin registration

Our frame policy (`frame-ancestors`) permits only origins registered for your integration. Register every origin that will embed the checkout — including staging domains and WebView origin schemes — via your integration contact **before** testing there; an unregistered parent renders a refused frame, not an error event. Origin changes take effect within minutes and are environment-specific (sandbox origins ≠ production origins).


---

<a id="src148-s006"></a>

## SRC148-S006 — 3. postMessage events — the contract

Original source lines 36–75. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. postMessage events — the contract

*(Regenerated from the internal protocol owner — audit CON-010/P2-001. Event vocabulary is intentionally minimal and carries **no amounts and no PII**.)*

The checkout posts events to the parent window. **Always verify `event.origin` is the Lala Pay checkout origin for your environment before reading any message**; our messages are posted to your registered origin only — never `*`.

Envelope:

```json
{
  "source": "lalapay-checkout",
  "version": 1,
  "event": "checkout.state",
  "session_ref": "cs_ref_…",
  "data": { }
}
```

| Event | When | `data` |
|---|---|---|
| `checkout.ready` | UI loaded and interactive | `{height}` px |
| `checkout.resize` | content height changed | `{height}` px — apply to the iframe |
| `checkout.state` | the player-visible status changed | `{status}` — the coarse player-visible enum only (e.g. `awaiting_payment`, `submitted`, `processing`, `completed`, `not_found`, `expired`, `cancelled`). **Never amounts, never internal state names** |
| `checkout.close` | flow ended | `{reason: "completed" \| "cancelled" \| "error"}` |

Listener sketch:

```js
window.addEventListener("message", (e) => {
  if (e.origin !== LALAPAY_CHECKOUT_ORIGIN) return;
  const m = e.data;
  if (m?.source !== "lalapay-checkout") return;
  if (m.event === "checkout.resize" || m.event === "checkout.ready")
    iframe.style.height = m.data.height + "px";
  // UI reactions only — see §4
});
```

Unknown `event` values must be ignored (the catalog is additive; `version` bumps only on breaking envelope changes, per `14-API-VERSIONING-POLICY.md`).


---

<a id="src148-s007"></a>

## SRC148-S007 — 4. The one rule that matters

Original source lines 76–79. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. The one rule that matters

**Events are informational UI signals — never financial truth.** Do not credit, release, or display "money received" states in *your* wallet UI from a postMessage. Financial truth reaches your backend server-side (wallet API calls + webhooks + `GET /v1/transactions/{ref}`). When `checkout.state` reports `completed`, update presentation according to your backend's verified state; `deposit.confirmed` is a server webhook, not a postMessage event. A compromised parent page can fake any message; our server-side contract is immune to that — keep yours immune too.


---

<a id="src148-s008"></a>

## SRC148-S008 — 5. Sizing & responsive behavior

Original source lines 80–83. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Sizing & responsive behavior

The checkout is mobile-first and self-sizing: honor `checkout.resize` and avoid fixed heights beyond the initial `min-height`. Widths from 320px are supported. Inside mobile WebViews: enable JavaScript, DOM storage, and third-party-cookie settings are irrelevant by design — the checkout never depends on cross-site cookies.


---

<a id="src148-s009"></a>

## SRC148-S009 — 6. Reload, resume, multiple tabs

Original source lines 84–87. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Reload, resume, multiple tabs

The checkout is resume-safe: reloading the iframe (or the parent) within the session lifetime restores the true current state from the server — a player mid-payment returns to exactly where the transaction stands. Opening the same `embed_url` in two tabs is safe: the first submission wins and the second tab converges to the real state on its next interaction. After expiry, the checkout shows the terminal expired view; create a fresh session for a new attempt — never re-show an old `embed_url`.


---

<a id="src148-s010"></a>

## SRC148-S010 — 7. Errors & support handoff

Original source lines 88–91. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Errors & support handoff

The closed event catalog in §3 has no `checkout.error` event. `checkout.close` with `reason: error` is a coarse UI signal; use authenticated backend/session status to determine safe retry, and create a new session only when the prior flow is terminal or invalid. Never duplicate an unresolved financial request because an iframe closed. Terminal problem states (payment not found, disputes) show your configured support contact inside the checkout — the player arrives at your support channel already holding the transaction reference.


---

<a id="src148-s011"></a>

## SRC148-S011 — 8. Don'ts (each has broken a real integration somewhere)

Original source lines 92–94. Mapping: document-level fallback. Review queue: U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Don'ts (each has broken a real integration somewhere)

Don't proxy or rewrite `embed_url` · don't inject scripts/styles into the frame · don't read frame contents (cross-origin, and by design) · don't translate the checkout yourself — pass `locale` at session creation · don't build a "confirm" button in the parent that pretends to act on the checkout · don't log `embed_url`s (they're session-bearing).
