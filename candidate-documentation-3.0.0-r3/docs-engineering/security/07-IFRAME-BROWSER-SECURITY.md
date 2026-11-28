---
doc_id: security/07
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# SECURITY 07 — IFRAME / BROWSER SECURITY
## The embedded-checkout threat deep-dive: hostile parents, hostile networks, hostile browsers

**Classification:** NORMATIVE threat analysis complementing `domains/18` (session model — owner) and `frontend/09` (client rules — owner). This document owns the embedding-specific threat rationale and the residual acceptances.
**Source requirements:** Spec §28, §37A.6; `domains/18`, `frontend/05/09`.

---

## 1. Threat frame

The checkout runs inside pages we don't control, on devices we don't control, over networks we don't control. The design goal is therefore *containment*: nothing the hostile environment can do converts into unauthorized financial effect — the worst achievable outcome is denial or deception of *that player in that session*, bounded by session policy.

## 2. Threat → containment analysis

**Hostile/compromised parent page** — can: overlay/redress our frame, read nothing inside it (cross-origin), navigate/resize, fake our UI entirely beside us. Containment: session-bound server recomputation means an overlaid click still commits only session-legal operations (`domains/18 §3`); context re-statement on confirms (`frontend/09 §5`) fights deception; a *fully fake* checkout beside ours is indistinguishable to us — residual accepted and bounded: the fake collects what the player types, but cannot create sessions (server-to-server only) or move platform money; tenant education + branding consistency are the soft mitigations. postMessage: outbound-only trust, exact targetOrigin (`domains/18 §7`).

**Token interception attempts** — token travels in the embed URL once (frame src) then in headers: referrer-leak closed (`Referrer-Policy: no-referrer` on iframe responses), history exposure bounded by short TTL + hashing at rest + single-transaction consumption; token in parent's DOM (it embedded the URL) is inherent to the model — bounded by TTL, session policy caps, and one-session-one-transaction (`domains/18 §2`). Residual accepted: a fully compromised parent can act *as that player's session within its policy* — equivalent to the player themselves being phished; no cross-session/cross-tenant amplification exists.

**Hostile network (MitM-ish, captive portals)** — TLS+HSTS; mixed-content impossible (no http subresources); failure mode is denial, not tamper.

**Hostile browser/extensions** — can read/inject within the frame on the player's own machine: same trust class as the player; no secrets beyond the session token exist client-side; financial truth untouched. In-app WebViews (`frontend/07 §7`) inherit this class.

**Clickjack-into-our-frame vs our-frame-into-others** — inbound framing controlled by frame-ancestors from the tenant list; our apps never load foreign frames (no third-party embeds anywhere in checkout — CSP frame-src 'none').

## 3. Hardening inventory (this surface's specific set)

`frame-ancestors <tenant list>` · `Referrer-Policy: no-referrer` · `frame-src 'none'` · sandboxed/absent third-party content · re-encoded-image-only proof previews (`infrastructure/07 §3`) · no cookies (header token, `frontend/09 §4`) · strict throttles (`security/06 §3`) · tamper counters without oracles (`api/06 §5`) · minimal bundle (no dependency surface it doesn't need, `frontend/01 §2`).

## 4. Tests / acceptance criteria

Redressing exercise in pentest scope (`security/10` — manual, with a hostile-parent harness page); referrer-leak probes; header-shape suite (this surface's specific set above); WebView smoke matrix; the fake-sibling tabletop documented with tenant-guidance artifact. Acceptance: the two named residuals are recorded acceptances in `security/01 §5` with their bounding arguments; everything else has a mechanism + test.

## 5. Dependencies

`domains/18`, `frontend/01/05/07/09`, `security/06/10`, `infrastructure/03/07`.
