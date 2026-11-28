---
doc_id: docs-external/integration/13
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.2.0
---

# Lala Pay — Iframe Embedding Reference
## For frontend teams embedding the Lala Pay checkout

**Audience:** partner frontend engineers. **Companion:** `02-INTEGRATION-GUIDE.md §4–5` (the server-side half). Nothing in this document changes financial outcomes — that is the point of the design.

---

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

## 2. Origin registration

Our frame policy (`frame-ancestors`) permits only origins registered for your integration. Register every origin that will embed the checkout — including staging domains and WebView origin schemes — via your integration contact **before** testing there; an unregistered parent renders a refused frame, not an error event. Origin changes take effect within minutes and are environment-specific (sandbox origins ≠ production origins).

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

## 4. The one rule that matters

**Events are informational UI signals — never financial truth.** Do not credit, release, or display "money received" states in *your* wallet UI from a postMessage. Financial truth reaches your backend server-side (wallet API calls + webhooks + `GET /v1/transactions/{ref}`). When `checkout.state` reports `completed`, update presentation according to your backend's verified state; `deposit.confirmed` is a server webhook, not a postMessage event. A compromised parent page can fake any message; our server-side contract is immune to that — keep yours immune too.

## 5. Sizing & responsive behavior

The checkout is mobile-first and self-sizing: honor `checkout.resize` and avoid fixed heights beyond the initial `min-height`. Widths from 320px are supported. Inside mobile WebViews: enable JavaScript, DOM storage, and third-party-cookie settings are irrelevant by design — the checkout never depends on cross-site cookies.

## 6. Reload, resume, multiple tabs

The checkout is resume-safe: reloading the iframe (or the parent) within the session lifetime restores the true current state from the server — a player mid-payment returns to exactly where the transaction stands. Opening the same `embed_url` in two tabs is safe: the first submission wins and the second tab converges to the real state on its next interaction. After expiry, the checkout shows the terminal expired view; create a fresh session for a new attempt — never re-show an old `embed_url`.

## 7. Errors & support handoff

The closed event catalog in §3 has no `checkout.error` event. `checkout.close` with `reason: error` is a coarse UI signal; use authenticated backend/session status to determine safe retry, and create a new session only when the prior flow is terminal or invalid. Never duplicate an unresolved financial request because an iframe closed. Terminal problem states (payment not found, disputes) show your configured support contact inside the checkout — the player arrives at your support channel already holding the transaction reference.

## 8. Don'ts (each has broken a real integration somewhere)

Don't proxy or rewrite `embed_url` · don't inject scripts/styles into the frame · don't read frame contents (cross-origin, and by design) · don't translate the checkout yourself — pass `locale` at session creation · don't build a "confirm" button in the parent that pretends to act on the checkout · don't log `embed_url`s (they're session-bearing).
