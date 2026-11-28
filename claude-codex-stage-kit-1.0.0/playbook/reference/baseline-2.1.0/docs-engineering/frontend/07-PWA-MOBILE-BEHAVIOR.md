---
doc_id: frontend/07
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---

# FRONTEND 07 — PWA / MOBILE BEHAVIOR
## The agent portal as an installable PWA: caching boundaries, offline posture, app-switching, and platform quirks

**Classification:** NORMATIVE for caching/offline rules and app-switching behavior. Applies to agent-portal (the PWA); backoffice/saas-admin are responsive web apps without install (decision below); iframe-checkout is never a PWA. Presence coupling: `domains/13 §5`. Realtime/degraded modes: `frontend/06 §6`.
**Source requirements:** Spec §11A, presence grace requirements; master prompt §7.11.

---

## 1. Purpose

Make the portal feel native on the phones agents actually work from — installable, resilient to app-switching into banking apps, fast on weak networks — without the PWA layer ever caching its way into financial staleness.

## 2. Scope decision (normative)

PWA = agent-portal only. Backoffice/SaaS admin: responsive, no service worker beyond trivial asset caching (staff work on desktops/laptops; install adds update-lag risk for dangerous surfaces with no payoff). Iframe: no service worker at all (embedded context; caching adds tamper/staleness surface for zero benefit).

## 3. Service-worker caching boundary (normative)

```text
CACHED (cache-first, versioned):  app shell, JS/CSS bundles, fonts, icons,
                                  static branding assets
NETWORK-ONLY (never cached):      every /api response, /sync/state, auth,
                                  uploads, signed URLs
```

No API response is ever served from SW cache — financial data staleness must come only from the visible, timestamped in-memory cache (`frontend/08`), never invisibly from a worker. Navigation requests: network-first with shell fallback (offline shell renders the §5 posture). This boundary is a lint/audit rule on the SW config.

## 4. Install & manifest

Standard manifest (tenant-brandable name/icons/theme within platform constraints), standalone display, portrait-primary but rotation-tolerant; contextual install prompt (after first successful session, dismiss-respected); installed vs tab detection only for chrome adjustments (safe-areas, back handling) — capabilities identical.

## 5. Offline posture (normative)

The portal is **online-first with honest degradation**, never offline-capable for actions: offline ⇒ read-only shell with last in-memory data stamped stale (`frontend/06 §6` full-API-unreachable mode), all mutations disabled with "reconnect to act" messaging, reconnect auto-runs the sync protocol. **No queued-offline financial actions, ever** — a queued confirm/claim replayed later is a stale-intent hazard the CAS layer would reject anyway; we don't build the footgun (interpretation fixed here).

## 6. App/bank-switching behavior

Backgrounding (visibility hidden) during own in-flight work: presence extended grace holds work context (`domains/13 §5`, incl. its new-routing exclusion); on return: visibility handler triggers immediate /sync/state reconciliation + returning-context banner ("still processing WD-…", `frontend/02 §7`); timers re-derive from server timestamps on return (never locally elapsed — background throttling makes local timers lie). OS-killed app on return = cold start into resume (state from server; nothing lost by design).

## 7. Platform quirks register

- **iOS Safari/PWA:** no reliable Web Push below supported iOS versions — feature-detect; Telegram/in-app carry criticals regardless (`domains/17 §7`); storage eviction tolerated (nothing critical persisted); 100vh/safe-area handling in design-system.
- **Android WebView contexts** (portal opened inside another app): install unavailable, push unavailable — degrade silently; all function intact.
- **Keyboard handling:** inputs scroll-into-view above keyboard; numeric/tel input modes on amount/reference fields; no fixed-position action bars hidden behind keyboards (design-system pattern).
- **Background throttling:** heartbeats pause when hidden by OS policy — presence grace absorbs (`domains/13`); no wake-lock requests (battery respect).

## 8. Update strategy (normative)

SW updates on navigation/periodic check; new version ⇒ non-blocking "Update available — Refresh" toast (ties into the existing Refresh affordance); **forced activation only via a kill-switch flag** for security-critical releases (config-served minimum-version check → blocking update screen). Skip-waiting default off (mid-task reload is worse than one-version lag given API compatibility rules, `database/11 §7` spirit applied to API/client).

## 9. Tests / acceptance criteria

SW config audit (no API routes cacheable — generated test); offline-mode E2E (actions disabled, honest staleness, recovery sync); backgrounding E2E (grace + return reconciliation + server-derived timers); install/standalone smoke on iOS+Android matrices; update-flow tests incl. kill-switch; WebView degradation smoke. Acceptance: zero financial data in Cache Storage/IndexedDB after a full journey (automated storage scan, extends `frontend/08 §8`).

## 10. Dependencies

`frontend/02/06/08/09`, `domains/13/17`, `infrastructure/02` (min-version config).
