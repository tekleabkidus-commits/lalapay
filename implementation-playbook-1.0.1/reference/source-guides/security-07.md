# Source guide — security/07

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md](../baseline-2.1.0/docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md). SHA-256: `8fa9c489c01f5df454a29b27f6ab6bb28ef28dc51a725517ffa445e320eb070e`.

Primary planning allocation: [E9](../../engineering/E09/README.md). Consuming work packages: [E9.02](../../engineering/E09/E9.02/README.md), [E9.06](../../engineering/E09/E9.06/README.md), [E16.02](../../engineering/E16/E16.02/README.md), [U9.01](../../ui/U09/U9.01/README.md), [U9.02](../../ui/U09/U9.02/README.md), [U9.03](../../ui/U09/U9.03/README.md), [U9.04](../../ui/U09/U9.04/README.md), [U9.05](../../ui/U09/U9.05/README.md), [U9.06](../../ui/U09/U9.06/README.md), [U9.07](../../ui/U09/U9.07/README.md), [U16.03](../../ui/U16/U16.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC129-S001: Document preamble and metadata](#src129-s001)
- [SRC129-S002: SECURITY 07 — IFRAME / BROWSER SECURITY](#src129-s002)
- [SRC129-S003: The embedded-checkout threat deep-dive: hostile parents, hostile networks, hostile browsers](#src129-s003)
- [SRC129-S004: 1. Threat frame](#src129-s004)
- [SRC129-S005: 2. Threat → containment analysis](#src129-s005)
- [SRC129-S006: 3. Hardening inventory (this surface's specific set)](#src129-s006)
- [SRC129-S007: 4. Tests / acceptance criteria](#src129-s007)
- [SRC129-S008: 5. Dependencies](#src129-s008)

<a id="src129-s001"></a>

## SRC129-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E9.02, E9.06, E16.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/07
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src129-s002"></a>

## SRC129-S002 — SECURITY 07 — IFRAME / BROWSER SECURITY

Original source lines 9–9. Mapping: document-level fallback. Review queue: E9.02, E9.06, E16.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 07 — IFRAME / BROWSER SECURITY

---

<a id="src129-s003"></a>

## SRC129-S003 — The embedded-checkout threat deep-dive: hostile parents, hostile networks, hostile browsers

Original source lines 10–16. Mapping: document-level fallback. Review queue: E9.02, E9.06, E16.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The embedded-checkout threat deep-dive: hostile parents, hostile networks, hostile browsers

**Classification:** NORMATIVE threat analysis complementing `domains/18` (session model — owner) and `frontend/09` (client rules — owner). This document owns the embedding-specific threat rationale and the residual acceptances.
**Source requirements:** Spec §28, §37A.6; `domains/18`, `frontend/05/09`.

---


---

<a id="src129-s004"></a>

## SRC129-S004 — 1. Threat frame

Original source lines 17–20. Mapping: document-level fallback. Review queue: E9.02, E9.06, E16.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Threat frame

The checkout runs inside pages we don't control, on devices we don't control, over networks we don't control. The design goal is therefore *containment*: nothing the hostile environment can do converts into unauthorized financial effect — the worst achievable outcome is denial or deception of *that player in that session*, bounded by session policy.


---

<a id="src129-s005"></a>

## SRC129-S005 — 2. Threat → containment analysis

Original source lines 21–32. Mapping: document-level fallback. Review queue: E9.02, E9.06, E16.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Threat → containment analysis

**Hostile/compromised parent page** — can: overlay/redress our frame, read nothing inside it (cross-origin), navigate/resize, fake our UI entirely beside us. Containment: session-bound server recomputation means an overlaid click still commits only session-legal operations (`domains/18 §3`); context re-statement on confirms (`frontend/09 §5`) fights deception; a *fully fake* checkout beside ours is indistinguishable to us — residual accepted and bounded: the fake collects what the player types, but cannot create sessions (server-to-server only) or move platform money; tenant education + branding consistency are the soft mitigations. postMessage: outbound-only trust, exact targetOrigin (`domains/18 §7`).

**Token interception attempts** — token travels in the embed URL once (frame src) then in headers: referrer-leak closed (`Referrer-Policy: no-referrer` on iframe responses), history exposure bounded by short TTL + hashing at rest + single-transaction consumption; token in parent's DOM (it embedded the URL) is inherent to the model — bounded by TTL, session policy caps, and one-session-one-transaction (`domains/18 §2`). Residual accepted: a fully compromised parent can act *as that player's session within its policy* — equivalent to the player themselves being phished; no cross-session/cross-tenant amplification exists.

**Hostile network (MitM-ish, captive portals)** — TLS+HSTS; mixed-content impossible (no http subresources); failure mode is denial, not tamper.

**Hostile browser/extensions** — can read/inject within the frame on the player's own machine: same trust class as the player; no secrets beyond the session token exist client-side; financial truth untouched. In-app WebViews (`frontend/07 §7`) inherit this class.

**Clickjack-into-our-frame vs our-frame-into-others** — inbound framing controlled by frame-ancestors from the tenant list; our apps never load foreign frames (no third-party embeds anywhere in checkout — CSP frame-src 'none').


---

<a id="src129-s006"></a>

## SRC129-S006 — 3. Hardening inventory (this surface's specific set)

Original source lines 33–36. Mapping: document-level fallback. Review queue: E9.02, E9.06, E16.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Hardening inventory (this surface's specific set)

`frame-ancestors <tenant list>` · `Referrer-Policy: no-referrer` · `frame-src 'none'` · sandboxed/absent third-party content · re-encoded-image-only proof previews (`infrastructure/07 §3`) · no cookies (header token, `frontend/09 §4`) · strict throttles (`security/06 §3`) · tamper counters without oracles (`api/06 §5`) · minimal bundle (no dependency surface it doesn't need, `frontend/01 §2`).


---

<a id="src129-s007"></a>

## SRC129-S007 — 4. Tests / acceptance criteria

Original source lines 37–40. Mapping: document-level fallback. Review queue: E9.02, E9.06, E16.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Tests / acceptance criteria

Redressing exercise in pentest scope (`security/10` — manual, with a hostile-parent harness page); referrer-leak probes; header-shape suite (this surface's specific set above); WebView smoke matrix; the fake-sibling tabletop documented with tenant-guidance artifact. Acceptance: the two named residuals are recorded acceptances in `security/01 §5` with their bounding arguments; everything else has a mechanism + test.


---

<a id="src129-s008"></a>

## SRC129-S008 — 5. Dependencies

Original source lines 41–43. Mapping: document-level fallback. Review queue: E9.02, E9.06, E16.02, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Dependencies

`domains/18`, `frontend/01/05/07/09`, `security/06/10`, `infrastructure/03/07`.
