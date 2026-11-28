# Source guide — security/06

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/06-API-WEBHOOK-SECURITY.md](../baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md). SHA-256: `9ad343d280d6208eff14205710885ee1db5ebd7773fdc4080e9ef495253059fc`.

Primary planning allocation: [E5](../../engineering/E05/README.md). Consuming work packages: [E5.04](../../engineering/E05/E5.04/README.md), [E9.01](../../engineering/E09/E9.01/README.md), [E16.02](../../engineering/E16/E16.02/README.md), [E17.02](../../engineering/E17/E17.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC128-S001: Document preamble and metadata](#src128-s001)
- [SRC128-S002: SECURITY 06 — API / WEBHOOK SECURITY](#src128-s002)
- [SRC128-S003: The API hardening catalog: OWASP classes mapped to mechanisms, plus throttle-profile ownership](#src128-s003)
- [SRC128-S004: 1. Purpose](#src128-s004)
- [SRC128-S005: 2. Hardening catalog (class → mechanism → owner → test hook)](#src128-s005)
- [SRC128-S006: 3. Throttle-profile value register (normative values; tunable-class config)](#src128-s006)
- [SRC128-S007: 4. Tests / acceptance criteria](#src128-s007)
- [SRC128-S008: 5. Dependencies](#src128-s008)
- [SRC128-S009: Release 2.0 surfaces](#src128-s009)

<a id="src128-s001"></a>

## SRC128-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/06
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---


---

<a id="src128-s002"></a>

## SRC128-S002 — SECURITY 06 — API / WEBHOOK SECURITY

Original source lines 10–10. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 06 — API / WEBHOOK SECURITY

---

<a id="src128-s003"></a>

## SRC128-S003 — The API hardening catalog: OWASP classes mapped to mechanisms, plus throttle-profile ownership

Original source lines 11–17. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The API hardening catalog: OWASP classes mapped to mechanisms, plus throttle-profile ownership

**Classification:** NORMATIVE. Owns: the hardening-class catalog (each class → mechanism → owner → test) and the throttle-profile value register. Webhook/callback integrity mechanics: `api/07` (owner, referenced).
**Source requirements:** Spec §37A.5–37A.13, §37A.21; master prompt §35 list.

---


---

<a id="src128-s004"></a>

## SRC128-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Ensure every classic API attack class has a named mechanism, an owner, and a binding test — and centralize the throttle values every surface references.


---

<a id="src128-s005"></a>

## SRC128-S005 — 2. Hardening catalog (class → mechanism → owner → test hook)

Original source lines 22–43. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Hardening catalog (class → mechanism → owner → test hook)

| Class | Mechanism | Owner | Test |
|---|---|---|---|
| BOLA/IDOR | derivation-before-controller + scope + uniform 404 + opaque refs | `backend/07`, `api/09 §2` | foreign-ref fuzz (`qa/07`) |
| BFLA (function-level) | Policy on every route + step-up metadata scan | `security/03 §12` | route×permission audit |
| SQL injection | parameterized-only; raw SQL sanctioned-repos w/ review flag | `backend/07 §4.4`, `implementation/03` | sqlmap pass + static scan (`security/10`) |
| XSS (stored/reflected) | escape-by-default, no raw HTML anywhere, CSP | `frontend/09 §2–3` | DOM-XSS hunt (`security/10`) |
| CSRF | XSRF pairing (cookie realms); header-token iframe realm | `frontend/09 §4` | mutation-without-token matrix |
| SSRF | outbound egress allowlist = declared provider endpoints + webhook targets w/ private-range denial + pinned DNS resolution | `api/07 §7`; egress config `infrastructure/03` | private-range fixtures (`qa/09`) |
| Request smuggling | single edge→app HTTP path (platform-managed); no custom proxies; smuggling probes in DAST | `infrastructure/03` | DAST probe set |
| Mass assignment | `$guarded=['*']` + explicit DTOs | `backend/02 §4` | attribute-injection fuzz |
| Credential stuffing | per-account+IP throttles, lockout+notify, breach-list | `backend/08 §3` | stuffing simulation |
| Session fixation/theft | rotation, HttpOnly, revocation SLO | `backend/08 §4` | fixation suite |
| Replay | timestamps+windows+inbox (callbacks); idempotency claim-first (APIs) | `api/07 §2`, `api/08 §4` | replay matrices |
| Enumeration/oracles | uniform 404, uniform auth errors, no distinctive tamper responses | `api/09 §2`, `backend/08 §8`, `api/06 §5` | response-uniformity probes |
| Object-storage access | signed-URL re-auth flows | `infrastructure/07 §2` | foreign-object fuzz |
| Abuse/velocity | two-tier throttling + sustained ceilings + per-credential anomaly | §3 here + `backend/08 §6` | limit-behavior suites |
| Verbose errors/leakage | envelope discipline, correlation-only internals | `api/09 §1` | leakage scans |

Completeness rule: DAST/pentest findings that reveal an uncatalogued class add a row in the same remediation PR.


---

<a id="src128-s006"></a>

## SRC128-S006 — 3. Throttle-profile value register (normative values; tunable-class config)

Original source lines 44–57. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Throttle-profile value register (normative values; tunable-class config)

| Profile | Defaults (burst / sustained) |
|---|---|
| iframe (per session) | 30/min · 300/hr; session-create per credential: 60/min; `POST /checkout/v1/withdrawals/cancel`: 5/hr per session (CHG-0005, `api/06 §3`) |
| agent | 120/min · plus per-action financial ceilings (confirm/claim: 10/min) |
| staff | 240/min · export requests 10/hr |
| saas | 240/min · impersonation starts 10/day |
| provider (per credential) | contract-tiered; default 300/min · anomaly-alert at 3× baseline; reconciliation surfaces (`GET /v2/transactions`, `GET /v2/statements/*`, `GET /v2/statement-notices`): shared 60/min, with statement requests additionally 30/hr per credential; snapshot/page/notice polling consumes the same shared ceiling (CHG-0007, `api/02 §7–§8`). Any still-served v1 compatibility route shares this budget, never a fresh bypass allowance |
| internal | unthrottled, network-fenced |
| auth endpoints (all realms) | 5/min per account · 20/min per IP · lockout per `backend/08 §3` |

Edge coarse ceilings sit above all (`infrastructure/03 §4`). Changes follow the tunable change-log discipline (`infrastructure/02 §2`).


---

<a id="src128-s007"></a>

## SRC128-S007 — 4. Tests / acceptance criteria

Original source lines 58–61. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Tests / acceptance criteria

Every catalog row's test hook exists and gates (`qa/09` index); throttle behaviors (429 shape, Retry-After, header trio) contract-tested per profile; the uniformity probes run in DAST each release. Acceptance: zero uncatalogued findings open past remediation SLA; register values reflected in deployed config (drift check).


---

<a id="src128-s008"></a>

## SRC128-S008 — 5. Dependencies

Original source lines 62–65. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Dependencies

`api/01/06–09`, `backend/02/07/08`, `frontend/09`, `infrastructure/03/07`, `qa/07/09`, `security/10/12`.


---

<a id="src128-s009"></a>

## SRC128-S009 — Release 2.0 surfaces

Original source lines 66–68. Mapping: document-level fallback. Review queue: E5.04, E9.01, E16.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Release 2.0 surfaces

V2 feed snapshot cursors bind credential, lineage, filters, horizon, snapshot and expiry; revision cursors additionally bind publication/revision. Durable notices are scoped to lineage and use commit-serialized sequences. Reusing a foreign cursor gives uniform validation failure without revealing another scope. First-party transfer/debt mutations have mandatory idempotency, MFA/dual as catalogued and bounded rate/payload limits. Provider credentials cannot call them. New recipient queries do not expose balance/debt. Metric responses enforce SaaS capabilities and bounded date windows. Per-surface certificates and fuzz fixtures are mandatory before enablement.
