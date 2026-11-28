# Source guide — frontend/05

Baseline version: **1.1.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md](../baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md). SHA-256: `2d6f271b8fbbd2d9ab01ec3f587952a1456ef06de44bae6304c6bbb79658d882`.

Primary planning allocation: [U9](../../ui/U09/README.md). Consuming work packages: [E9.03](../../engineering/E09/E9.03/README.md), [E9.04](../../engineering/E09/E9.04/README.md), [E9.05](../../engineering/E09/E9.05/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U9.01](../../ui/U09/U9.01/README.md), [U9.02](../../ui/U09/U9.02/README.md), [U9.03](../../ui/U09/U9.03/README.md), [U9.04](../../ui/U09/U9.04/README.md), [U9.05](../../ui/U09/U9.05/README.md), [U9.06](../../ui/U09/U9.06/README.md), [U9.07](../../ui/U09/U9.07/README.md), [U17.01](../../ui/U17/U17.01/README.md), [U17.02](../../ui/U17/U17.02/README.md), [U17.03](../../ui/U17/U17.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC074-S001: Document preamble and metadata](#src074-s001)
- [SRC074-S002: FRONTEND 05 — IFRAME CHECKOUT UX](#src074-s002)
- [SRC074-S003: The player-facing embedded checkout: every screen of both flows, resume behavior, and terminal-state contracts](#src074-s003)
- [SRC074-S004: 1. Purpose](#src074-s004)
- [SRC074-S005: 2. Global behavior](#src074-s005)
- [SRC074-S006: 3. Deposit flow screens](#src074-s006)
- [SRC074-S007: 4. Withdrawal flow screens](#src074-s007)
- [SRC074-S008: 5. Resume & lifecycle resilience (normative)](#src074-s008)
- [SRC074-S009: 6. Responsive/embedding notes](#src074-s009)
- [SRC074-S010: 7. Tests / acceptance criteria](#src074-s010)
- [SRC074-S011: 8. Dependencies](#src074-s011)

<a id="src074-s001"></a>

## SRC074-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/05
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---


---

<a id="src074-s002"></a>

## SRC074-S002 — FRONTEND 05 — IFRAME CHECKOUT UX

Original source lines 10–10. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 05 — IFRAME CHECKOUT UX

---

<a id="src074-s003"></a>

## SRC074-S003 — The player-facing embedded checkout: every screen of both flows, resume behavior, and terminal-state contracts

Original source lines 11–17. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The player-facing embedded checkout: every screen of both flows, resume behavior, and terminal-state contracts

**Classification:** NORMATIVE for screen inventory, copy contracts, and resume semantics. Session/security model: `domains/18` (the authority for everything trust-related); this document is the experience over that model. Inherits `frontend/01 §4` cross-cutting rules; bundle-budget + polling cadence per `frontend/01 §2` / `domains/17 §4`.
**Source requirements:** Spec §28 (iframe), §12 (deposit UX points), §13.5 (customized display), §16.1–16.2, §33 player-visible states; master prompt §7.10.

---


---

<a id="src074-s004"></a>

## SRC074-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Carry a player through cash deposit/withdrawal inside a betting site's iframe: minimal, branded, resilient to reloads and app-switching, honest about states, and structurally incapable of asserting anything financial the session doesn't.


---

<a id="src074-s005"></a>

## SRC074-S005 — 2. Global behavior

Original source lines 22–25. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Global behavior

Tenant branding via session-derived theme; language per session/tenant; server-state polling cadence tightens during active waits (submitted/processing) and relaxes on terminal; every screen is a pure render of session+transaction state — reload/resume lands on the correct screen always (§5); support screen reachable from every state (tenant links + the transaction public ref for quoting); amounts always rendered from server strings.


---

<a id="src074-s006"></a>

## SRC074-S006 — 3. Deposit flow screens

Original source lines 26–45. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Deposit flow screens

```text
Loading → Method Selection → Amount → Routing → Payment Instructions
→ TX ID Entry (+ optional proof) → Payment Submitted (waiting)
→ Confirmed | Payment Not Found | Expired | Error/NoAgent
```

- **Loading:** session validation; invalid/expired session → terminal error screen with "return to site" (postMessage close event per `domains/18 §7`).
- **Method Selection:** enabled deposit methods (session-filtered), maintenance-flagged methods shown disabled with notice.
- **Amount:** bound by session amount policy + method limits; decimal input with currency; player-side caps violations render friendly limits copy.
- **Routing:** brief spinner state; outcome branches: assigned → instructions; `NO_AGENT_AVAILABLE` → dedicated screen ("no agents available right now — try again shortly"; retry creates a *new* request; ODR §50.6 retry-guidance hook).
- **Payment Instructions:** the snapshot card — method, account holder, account identifier (full — the player must pay it), amount, **countdown timer** prominent, "details won't change for this payment" assurance (Spec §12.5), copy-buttons for identifier/amount, "I have paid" CTA → TX entry.
- **TX ID Entry:** mandatory reference input (method format hints), optional proof upload (size/type client-checks; failures keep submission valid — proof optional, `domains/07 §13`); duplicate-reference rejection renders inline ("this transaction ID was already used — check the ID"; stays on entry until expiry).
- **Payment Submitted:** waiting state — "the agent is confirming your payment", elapsed indicator, no countdown (submission stops expiry, `domains/07 §5.3`); polling tight.
- **Confirmed:** success + credited amount; customized case renders "requested {R} / credited {C}" with method note (`domains/08 §5`).
- **Payment Not Found:** guidance copy (re-check payment, contact support with ref); terminal.
- **Expired:** window-passed copy; "if you already paid, contact support" (late-payment recovery is agent/support-side, `domains/09 §7`); new-request CTA.
- **Error states:** provider-unavailable (circuit) → try-later; generic error → correlation-tagged support copy.


---

<a id="src074-s007"></a>

## SRC074-S007 — 4. Withdrawal flow screens

Original source lines 46–61. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Withdrawal flow screens

```text
Loading → Method → Destination → Holder Name → Confirm Destination
→ Provider Hold (spinner) → Waiting Assignment → Processing
→ Confirmed | Cancelled | Error
```

- **Destination + Holder:** per-method destination input (format validation), holder name field (matching guidance where tenant enforces, `domains/10 §9.2`); source prefill per ODR §50.4 hook when provider supplies it.
- **Confirm Destination:** full review + **"details cannot be changed after this step — wrong details will cancel the withdrawal"** contract copy (Spec §16.2); explicit confirm.
- **Provider Hold:** spinner; `HOLD_FAILED` → dedicated error (balance/provider message class, retry-new-request).
- **Waiting Assignment / Processing:** single progressive screen family — status line ("finding an agent" → "your withdrawal is being processed"), elapsed time, calm-copy; **FROZEN_FOR_REVIEW and RECOVERY_PENDING render as the same generic Processing** (Spec §16.15 player-facing rule) — no investigation language ever.
- **Confirmed:** paid confirmation + destination masked echo.
- **Cancel button (CHG-0005, feature `player_withdrawal_cancel`, `domains/27 §7`):** `NORMATIVE:` rendered only while the projection carries `cancellable: true` (never inferred from status); a confirmation step states "your balance will be released back to your account"; on `INVALID_STATE_TRANSITION` the copy is "your withdrawal is being processed"; on `LIMIT_EXCEEDED` the copy names the reset time from `window_ends_at`; on `FEATURE_DISABLED` the button disappears and the projection is re-fetched. After cancel the pending → cancelled sequence renders with copy key `player_cancelled`; provider-initiated cancellation renders `provider_cancelled` (`domains/25 §5`).
- **Cancelled:** reason *category-level* player-safe copy (destination-issue → "the payout details couldn't be used — start a new withdrawal with corrected details"; system/agent-side → neutral "couldn't be completed; funds returned"), funds-returned assurance post-release finality.


---

<a id="src074-s008"></a>

## SRC074-S008 — 5. Resume & lifecycle resilience (normative)

Original source lines 62–65. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Resume & lifecycle resilience (normative)

Reload, parent-page navigation return, or app-switch return → session lookup → render current state screen directly (no step replay); in-progress inputs (amount, destination form) restore from server-held draft where the API persists them or restart the step cleanly — never from client storage (`frontend/08 §2` draft rules; iframe stores nothing sensitive); back-button within iframe is state-safe (terminal states are one-way); expired *session* with a live *transaction* → status-view mode via transaction public-ref lookup within origin rules (`domains/18 §6`).


---

<a id="src074-s009"></a>

## SRC074-S009 — 6. Responsive/embedding notes

Original source lines 66–69. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Responsive/embedding notes

Fluid layout for narrow embeds; parent-frame height negotiation via postMessage protocol (`domains/18 §7`); touch-first inputs; WebView quirks (in-app browsers) covered in `frontend/07 §5`.


---

<a id="src074-s010"></a>

## SRC074-S010 — 7. Tests / acceptance criteria

Original source lines 70–73. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Tests / acceptance criteria

Screen-flow E2E both directions incl. every terminal; resume matrix (reload at every screen ⇒ correct render); duplicate-ref and no-agent branches; customized display cases; generic-Processing assertion for frozen/recovery fixtures; destination-immutability copy present at confirm; bundle-size budget; postMessage protocol contract tests. Acceptance: no screen renders data not derivable from session+transaction APIs (static audit), all copy keys localized.


---

<a id="src074-s011"></a>

## SRC074-S011 — 8. Dependencies

Original source lines 74–76. Mapping: document-level fallback. Review queue: E9.03, E9.04, E9.05, U0.01, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies

`domains/18` (authority), `api/06`, `domains/07/08/10`, `frontend/01/07/09/10`.
