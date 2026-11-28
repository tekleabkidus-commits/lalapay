# Source guide — infrastructure/03

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/infrastructure/03-NETWORK-AND-EDGE.md](../baseline-2.1.0/docs-engineering/infrastructure/03-NETWORK-AND-EDGE.md). SHA-256: `b967283abeea018a3e059d490a7ee38394bbb4ead7e7abbcf3fb6bb9c7245659`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.03](../../engineering/E00/E0.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC090-S001: Document preamble and metadata](#src090-s001)
- [SRC090-S002: INFRASTRUCTURE 03 — NETWORK AND EDGE](#src090-s002)
- [SRC090-S003: Domains, TLS, surface exposure, IP controls, security headers at the edge, rate-limit placement, and static-asset delivery](#src090-s003)
- [SRC090-S004: 1. Surface exposure model (normative)](#src090-s004)
- [SRC090-S005: 2. TLS and domains](#src090-s005)
- [SRC090-S006: 3. Edge vs application responsibilities (normative)](#src090-s006)
- [SRC090-S007: 4. Static assets and the PWA](#src090-s007)
- [SRC090-S008: 5. Egress](#src090-s008)
- [SRC090-S009: 6. Tests / acceptance criteria](#src090-s009)
- [SRC090-S010: 7. Dependencies](#src090-s010)

<a id="src090-s001"></a>

## SRC090-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: infrastructure/03
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src090-s002"></a>

## SRC090-S002 — INFRASTRUCTURE 03 — NETWORK AND EDGE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# INFRASTRUCTURE 03 — NETWORK AND EDGE

---

<a id="src090-s003"></a>

## SRC090-S003 — Domains, TLS, surface exposure, IP controls, security headers at the edge, rate-limit placement, and static-asset delivery

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Domains, TLS, surface exposure, IP controls, security headers at the edge, rate-limit placement, and static-asset delivery

**Classification:** NORMATIVE for surface-exposure rules, TLS posture, and edge-header responsibilities. Application-layer security headers/CSP content: `security/06–07` (owners); DDoS/abuse thresholds: Spec §37A.14 with values in `security/06`.
**Source requirements:** Spec §6.3 (HTTPS only, frame-ancestors), §37.6, §37A.13–37A.14; `api/01` (surface inventory), `infrastructure/01 §3` (V8).

---


---

<a id="src090-s004"></a>

## SRC090-S004 — 1. Surface exposure model (normative)

Original source lines 18–32. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Surface exposure model (normative)

The six route surfaces (`backend/02 §6`) map to exposure classes:

| Surface | Hostname pattern | Exposure | Extra controls |
|---|---|---|---|
| Iframe checkout | per-tenant checkout host or path-scoped | public | CSP `frame-ancestors` from `iframe_allowed_origins`; session-token auth only |
| Provider API | `api.` host, explicit `/v1` payment routes and `/v2` reconciliation routes (`api/10`) | public to partners | OAuth M2M; optional per-integration IP allowlist; optional mTLS (Spec §29.10-lineage) |
| Webhook/callback receivers | `api.` host, dedicated paths | public to partners | signature verification; inbox dedup; per-integration secrets |
| Agent portal API + PWA | agent host | public (agents are field users) | session auth, device management, rate classes |
| Tenant backoffice | backoffice host | public with hardening | MFA per role policy; optional tenant IP restrictions (config) |
| SaaS admin + internal ops API | internal host | **restricted**: private networking / IP allowlist per V8; fallback = signed internal tokens + strict allowlist at app layer (`infrastructure/01 §3` V8 fallback) | strongest session policy |

Rule: no surface is reachable on a hostname not assigned to it (host-based routing rejects mismatches before the app router); health endpoints are unauthenticated but information-free.


---

<a id="src090-s005"></a>

## SRC090-S005 — 2. TLS and domains

Original source lines 33–36. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. TLS and domains

TLS everywhere, platform-managed certificates (`VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for custom-domain + per-tenant-hostname issuance limits — add as V12 to the register if per-tenant checkout hostnames are used; the fallback is path-scoped tenant checkout under one host, which the checkout-session design supports without change). Minimum TLS version per current best practice; HSTS on all surfaces (preload only for stable apex domains); no mixed content (CSP enforced). Tenant white-labeling of the *checkout host* is a branding option, not a security boundary — the checkout session token remains the only authority (`domains/18`).


---

<a id="src090-s006"></a>

## SRC090-S006 — 3. Edge vs application responsibilities (normative)

Original source lines 37–43. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Edge vs application responsibilities (normative)

1. **Edge terminates TLS, routes by host, serves static assets, and applies coarse volumetric limits** (connection/request-rate ceilings per IP — Spec §37A.14 posture). What the Laravel Cloud edge natively provides vs what requires app-layer middleware is V13 — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION`.
2. **Fine-grained rate limiting stays in the application** (per tenant/credential/session/agent/endpoint-risk-class — Spec §37.6), because those keys are authenticated identities the edge cannot know. Edge limits are a shield in front of app limits, never a replacement.
3. **Security headers:** transport-level headers (HSTS) at the edge; content headers (CSP incl. per-tenant `frame-ancestors`, X-Content-Type-Options, referrer policy) are emitted by the application per surface (`security/06–07` own the values) since they are tenant/surface-dependent. The iframe surface's per-tenant CSP is generated from `iframe_allowed_origins` (`database/08 §8`) — never hand-configured at the edge.
4. **Request-body/size limits** per surface at the edge where supported (uploads go via signed-PUT to storage, `backend/09 §5`, keeping large bodies off web compute entirely).


---

<a id="src090-s007"></a>

## SRC090-S007 — 4. Static assets and the PWA

Original source lines 44–47. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Static assets and the PWA

Frontend bundles served via the platform's asset/CDN path (V14 — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for CDN behavior and cache-invalidation on deploy, interacting with `frontend/07 §8` PWA update flow); immutable content-hashed filenames; service-worker update semantics owned by `frontend/07`. Branding assets are **not** static bundle assets — they serve via the signed-URL path (`backend/09 §6.4`).


---

<a id="src090-s008"></a>

## SRC090-S008 — 5. Egress

Original source lines 48–51. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Egress

Outbound calls (providers, Telegram) originate from platform egress; where partners require IP allowlisting (Spec §56-lineage: provider may need only allowlisting), stable egress IPs are required — V15, `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` (fallback: documented NAT/proxy layer). SSRF posture (Spec §37A.11): application-layer allowlist of outbound destinations per integration config; no user-influenced URLs are fetched by the backend.


---

<a id="src090-s009"></a>

## SRC090-S009 — 6. Tests / acceptance criteria

Original source lines 52–55. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Tests / acceptance criteria

Host-mismatch probes (each surface's routes 404/reject on other hostnames); TLS/HSTS scan per hostname in the pipeline's DAST stage (`security/12`); per-tenant `frame-ancestors` emission test (origin added/removed in config reflects at the surface — `qa/10` iframe matrix hook); edge-limit trip test without app-limit interference; egress-IP stability check in provider certification where allowlisting is used. Acceptance: V8, V12–V15 rows resolved in the `infrastructure/01 §3` register before `implementation/06 §5` closes.


---

<a id="src090-s010"></a>

## SRC090-S010 — 7. Dependencies

Original source lines 56–59. Mapping: document-level fallback. Review queue: E0.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`infrastructure/01` (register), `security/06–07` (header/CSP values), `api/01` (surface inventory), `backend/09` (asset/upload paths), `frontend/07` (PWA update), `domains/18–19`.
