# Source guide — security/01

Baseline version: **1.0.0**. Classification: **EXPLANATORY**.

Unmodified source: [docs-engineering/security/01-SECURITY-ARCHITECTURE.md](../baseline-2.1.0/docs-engineering/security/01-SECURITY-ARCHITECTURE.md). SHA-256: `a5b6cce198a425e9aec1d8eb776309df1e7dc82cda45a23a0ac4de3cd1e4b786`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E2.01](../../engineering/E02/E2.01/README.md), [E16.02](../../engineering/E16/E16.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC123-S001: Document preamble and metadata](#src123-s001)
- [SRC123-S002: SECURITY 01 — SECURITY ARCHITECTURE](#src123-s002)
- [SRC123-S003: The defense-in-depth model, trust boundaries, and the control-ownership map](#src123-s003)
- [SRC123-S004: 1. Purpose](#src123-s004)
- [SRC123-S005: 2. Trust boundaries](#src123-s005)
- [SRC123-S006: 3. Layered model (per request/actor)](#src123-s006)
- [SRC123-S007: 4. Control-ownership map (normative)](#src123-s007)
- [SRC123-S008: 5. Residual-risk register (standing)](#src123-s008)
- [SRC123-S009: 6. Acceptance criteria](#src123-s009)

<a id="src123-s001"></a>

## SRC123-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/01
doc_version: 1.0.0
status: EXPLANATORY
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src123-s002"></a>

## SRC123-S002 — SECURITY 01 — SECURITY ARCHITECTURE

Original source lines 9–9. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 01 — SECURITY ARCHITECTURE

---

<a id="src123-s003"></a>

## SRC123-S003 — The defense-in-depth model, trust boundaries, and the control-ownership map

Original source lines 10–16. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The defense-in-depth model, trust boundaries, and the control-ownership map

**Classification:** Explanatory frame + NORMATIVE control-ownership map. Individual controls are owned where the map points; this document is how a security engineer finds everything and verifies nothing is unowned.
**Source requirements:** Spec §37, §37A (all); the security-relevant sections across the library.

---


---

<a id="src123-s004"></a>

## SRC123-S004 — 1. Purpose

Original source lines 17–20. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

One page of truth for "where is X defended?": the trust boundaries, the layered model, and the map from every control family to its normative owner.


---

<a id="src123-s005"></a>

## SRC123-S005 — 2. Trust boundaries

Original source lines 21–32. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Trust boundaries

```text
UNTRUSTED: browsers (all four apps' clients), embedding parent pages, provider
           callbacks pre-verification, uploaded files, all user input
SEMI:      authenticated actors within their permission envelope (any credential
           may be compromised — hence step-up, dual control, analytics)
TRUSTED:   the application against its own PostgreSQL under TenantContext;
           KMS-held secrets
Financial truth: PostgreSQL only (Spec §29.4 — the root axiom every layer serves)
```


---

<a id="src123-s006"></a>

## SRC123-S006 — 3. Layered model (per request/actor)

Original source lines 33–36. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Layered model (per request/actor)

Edge (volumetric, TLS — `infrastructure/03`) → surface guard+derivation (`backend/02 §6`, `backend/07 §5`) → authn (`backend/08`) → authz (`security/03`) → step-up/dual (`security/03 §5–6`) → input validation (`backend/03 §3`) → transaction guards (CAS/AVAILABLE/registry — `backend/04`) → DB constraints (`database/02–03`) → detection (audit/S-events/fraud/reconciliation — `domains/15/21`, `operations/03`). The financial two-layer minimum: `security/05 §3`.


---

<a id="src123-s007"></a>

## SRC123-S007 — 4. Control-ownership map (normative)

Original source lines 37–59. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Control-ownership map (normative)

| Family | Owner |
|---|---|
| Tenant isolation (17 surfaces) | `security/04` |
| Financial attack↔control↔test | `security/05` |
| RBAC/dangerous/dual/MFA | `security/03` (+ `backend/08` mechanics) |
| API hardening classes | `security/06` |
| Iframe/browser | `security/07` (+ `domains/18`, `frontend/09`) |
| Files & PII | `security/08` (+ `database/02 §3.10`, `infrastructure/07`) |
| Secrets/keys | `security/09` |
| Callback/webhook integrity | `api/07` |
| Idempotency safety | `api/08` |
| Audit & security events | `domains/21` |
| Fraud detection | `domains/15` |
| Emergency response levers | `domains/23` |
| Testing/pentest program | `security/10` + `qa/09` |
| Incident response | `security/11` + `operations/11` |
| SDLC gates | `security/12` |
| Client-side | `frontend/09` |

Completeness rule: a control mentioned anywhere without an owner row here is a consistency-matrix defect.


---

<a id="src123-s008"></a>

## SRC123-S008 — 5. Residual-risk register (standing)

Original source lines 60–63. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Residual-risk register (standing)

Insider with legitimate dangerous permissions (mitigated: dual, analytics, audit — not eliminated); wrong dual-control verdicts (registry retro-detection, `domains/10 §8.7`); provider-side compromise beyond our boundary (capability gating + reconciliation bound the blast); social engineering of staff (procedural — `operations/01` training hooks); the ODR-open recourse gaps (`98` register). Reviewed quarterly with the pentest cycle.


---

<a id="src123-s009"></a>

## SRC123-S009 — 6. Acceptance criteria

Original source lines 64–66. Mapping: document-level fallback. Review queue: E2.01, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Acceptance criteria

Map complete vs library (generated check); every §5 residual has an explicit acceptance or roadmap owner; new modules add ownership rows in-PR (the `security/04 §4` pattern generalized).
