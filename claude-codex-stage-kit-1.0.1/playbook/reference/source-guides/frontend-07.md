# Source guide — frontend/07

Baseline version: **1.0.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md](../baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md). SHA-256: `2c4457ff0ba5ccdbdc1f6cdc642832118569ba0f57ea2035b60b357e81e5f4a6`.

Primary planning allocation: [U16](../../ui/U16/README.md). Consuming work packages: [E9.06](../../engineering/E09/E9.06/README.md), [E10.02](../../engineering/E10/E10.02/README.md), [E11.04](../../engineering/E11/E11.04/README.md), [E16.06](../../engineering/E16/E16.06/README.md), [U9.01](../../ui/U09/U9.01/README.md), [U9.02](../../ui/U09/U9.02/README.md), [U9.03](../../ui/U09/U9.03/README.md), [U9.04](../../ui/U09/U9.04/README.md), [U9.05](../../ui/U09/U9.05/README.md), [U9.06](../../ui/U09/U9.06/README.md), [U9.07](../../ui/U09/U9.07/README.md), [U10.01](../../ui/U10/U10.01/README.md), [U10.03](../../ui/U10/U10.03/README.md), [U11.01](../../ui/U11/U11.01/README.md), [U11.02](../../ui/U11/U11.02/README.md), [U11.03](../../ui/U11/U11.03/README.md), [U11.04](../../ui/U11/U11.04/README.md), [U11.05](../../ui/U11/U11.05/README.md), [U16.01](../../ui/U16/U16.01/README.md), [U16.02](../../ui/U16/U16.02/README.md), [U16.03](../../ui/U16/U16.03/README.md), [U16.04](../../ui/U16/U16.04/README.md), [U16.05](../../ui/U16/U16.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC076-S001: Document preamble and metadata](#src076-s001)
- [SRC076-S002: FRONTEND 07 — PWA / MOBILE BEHAVIOR](#src076-s002)
- [SRC076-S003: The agent portal as an installable PWA: caching boundaries, offline posture, app-switching, and platform quirks](#src076-s003)
- [SRC076-S004: 1. Purpose](#src076-s004)
- [SRC076-S005: 2. Scope decision (normative)](#src076-s005)
- [SRC076-S006: 3. Service-worker caching boundary (normative)](#src076-s006)
- [SRC076-S007: 4. Install & manifest](#src076-s007)
- [SRC076-S008: 5. Offline posture (normative)](#src076-s008)
- [SRC076-S009: 6. App/bank-switching behavior](#src076-s009)
- [SRC076-S010: 7. Platform quirks register](#src076-s010)
- [SRC076-S011: 8. Update strategy (normative)](#src076-s011)
- [SRC076-S012: 9. Tests / acceptance criteria](#src076-s012)
- [SRC076-S013: 10. Dependencies](#src076-s013)

<a id="src076-s001"></a>

## SRC076-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/07
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---


---

<a id="src076-s002"></a>

## SRC076-S002 — FRONTEND 07 — PWA / MOBILE BEHAVIOR

Original source lines 10–10. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 07 — PWA / MOBILE BEHAVIOR

---

<a id="src076-s003"></a>

## SRC076-S003 — The agent portal as an installable PWA: caching boundaries, offline posture, app-switching, and platform quirks

Original source lines 11–17. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The agent portal as an installable PWA: caching boundaries, offline posture, app-switching, and platform quirks

**Classification:** NORMATIVE for caching/offline rules and app-switching behavior. Applies to agent-portal (the PWA); backoffice/saas-admin are responsive web apps without install (decision below); iframe-checkout is never a PWA. Presence coupling: `domains/13 §5`. Realtime/degraded modes: `frontend/06 §6`.
**Source requirements:** Spec §11A, presence grace requirements; master prompt §7.11.

---


---

<a id="src076-s004"></a>

## SRC076-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make the portal feel native on the phones agents actually work from — installable, resilient to app-switching into banking apps, fast on weak networks — without the PWA layer ever caching its way into financial staleness.


---

<a id="src076-s005"></a>

## SRC076-S005 — 2. Scope decision (normative)

Original source lines 22–25. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope decision (normative)

PWA = agent-portal only. Backoffice/SaaS admin: responsive, no service worker beyond trivial asset caching (staff work on desktops/laptops; install adds update-lag risk for dangerous surfaces with no payoff). Iframe: no service worker at all (embedded context; caching adds tamper/staleness surface for zero benefit).


---

<a id="src076-s006"></a>

## SRC076-S006 — 3. Service-worker caching boundary (normative)

Original source lines 26–36. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Service-worker caching boundary (normative)

```text
CACHED (cache-first, versioned):  app shell, JS/CSS bundles, fonts, icons,
                                  static branding assets
NETWORK-ONLY (never cached):      every /api response, /sync/state, auth,
                                  uploads, signed URLs
```

No API response is ever served from SW cache — financial data staleness must come only from the visible, timestamped in-memory cache (`frontend/08`), never invisibly from a worker. Navigation requests: network-first with shell fallback (offline shell renders the §5 posture). This boundary is a lint/audit rule on the SW config.


---

<a id="src076-s007"></a>

## SRC076-S007 — 4. Install & manifest

Original source lines 37–40. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Install & manifest

Standard manifest (tenant-brandable name/icons/theme within platform constraints), standalone display, portrait-primary but rotation-tolerant; contextual install prompt (after first successful session, dismiss-respected); installed vs tab detection only for chrome adjustments (safe-areas, back handling) — capabilities identical.


---

<a id="src076-s008"></a>

## SRC076-S008 — 5. Offline posture (normative)

Original source lines 41–44. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Offline posture (normative)

The portal is **online-first with honest degradation**, never offline-capable for actions: offline ⇒ read-only shell with last in-memory data stamped stale (`frontend/06 §6` full-API-unreachable mode), all mutations disabled with "reconnect to act" messaging, reconnect auto-runs the sync protocol. **No queued-offline financial actions, ever** — a queued confirm/claim replayed later is a stale-intent hazard the CAS layer would reject anyway; we don't build the footgun (interpretation fixed here).


---

<a id="src076-s009"></a>

## SRC076-S009 — 6. App/bank-switching behavior

Original source lines 45–48. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. App/bank-switching behavior

Backgrounding (visibility hidden) during own in-flight work: presence extended grace holds work context (`domains/13 §5`, incl. its new-routing exclusion); on return: visibility handler triggers immediate /sync/state reconciliation + returning-context banner ("still processing WD-…", `frontend/02 §7`); timers re-derive from server timestamps on return (never locally elapsed — background throttling makes local timers lie). OS-killed app on return = cold start into resume (state from server; nothing lost by design).


---

<a id="src076-s010"></a>

## SRC076-S010 — 7. Platform quirks register

Original source lines 49–55. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Platform quirks register

- **iOS Safari/PWA:** no reliable Web Push below supported iOS versions — feature-detect; Telegram/in-app carry criticals regardless (`domains/17 §7`); storage eviction tolerated (nothing critical persisted); 100vh/safe-area handling in design-system.
- **Android WebView contexts** (portal opened inside another app): install unavailable, push unavailable — degrade silently; all function intact.
- **Keyboard handling:** inputs scroll-into-view above keyboard; numeric/tel input modes on amount/reference fields; no fixed-position action bars hidden behind keyboards (design-system pattern).
- **Background throttling:** heartbeats pause when hidden by OS policy — presence grace absorbs (`domains/13`); no wake-lock requests (battery respect).


---

<a id="src076-s011"></a>

## SRC076-S011 — 8. Update strategy (normative)

Original source lines 56–59. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Update strategy (normative)

SW updates on navigation/periodic check; new version ⇒ non-blocking "Update available — Refresh" toast (ties into the existing Refresh affordance); **forced activation only via a kill-switch flag** for security-critical releases (config-served minimum-version check → blocking update screen). Skip-waiting default off (mid-task reload is worse than one-version lag given API compatibility rules, `database/11 §7` spirit applied to API/client).


---

<a id="src076-s012"></a>

## SRC076-S012 — 9. Tests / acceptance criteria

Original source lines 60–63. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Tests / acceptance criteria

SW config audit (no API routes cacheable — generated test); offline-mode E2E (actions disabled, honest staleness, recovery sync); backgrounding E2E (grace + return reconciliation + server-derived timers); install/standalone smoke on iOS+Android matrices; update-flow tests incl. kill-switch; WebView degradation smoke. Acceptance: zero financial data in Cache Storage/IndexedDB after a full journey (automated storage scan, extends `frontend/08 §8`).


---

<a id="src076-s013"></a>

## SRC076-S013 — 10. Dependencies

Original source lines 64–66. Mapping: document-level fallback. Review queue: E9.06, E10.02, E11.04, E16.06, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U10.01, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Dependencies

`frontend/02/06/08/09`, `domains/13/17`, `infrastructure/02` (min-version config).
