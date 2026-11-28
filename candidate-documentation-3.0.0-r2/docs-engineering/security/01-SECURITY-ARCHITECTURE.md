---
doc_id: security/01
doc_version: 1.0.0
status: EXPLANATORY
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# SECURITY 01 — SECURITY ARCHITECTURE
## The defense-in-depth model, trust boundaries, and the control-ownership map

**Classification:** Explanatory frame + NORMATIVE control-ownership map. Individual controls are owned where the map points; this document is how a security engineer finds everything and verifies nothing is unowned.
**Source requirements:** Spec §37, §37A (all); the security-relevant sections across the library.

---

## 1. Purpose

One page of truth for "where is X defended?": the trust boundaries, the layered model, and the map from every control family to its normative owner.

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

## 3. Layered model (per request/actor)

Edge (volumetric, TLS — `infrastructure/03`) → surface guard+derivation (`backend/02 §6`, `backend/07 §5`) → authn (`backend/08`) → authz (`security/03`) → step-up/dual (`security/03 §5–6`) → input validation (`backend/03 §3`) → transaction guards (CAS/AVAILABLE/registry — `backend/04`) → DB constraints (`database/02–03`) → detection (audit/S-events/fraud/reconciliation — `domains/15/21`, `operations/03`). The financial two-layer minimum: `security/05 §3`.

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

## 5. Residual-risk register (standing)

Insider with legitimate dangerous permissions (mitigated: dual, analytics, audit — not eliminated); wrong dual-control verdicts (registry retro-detection, `domains/10 §8.7`); provider-side compromise beyond our boundary (capability gating + reconciliation bound the blast); social engineering of staff (procedural — `operations/01` training hooks); the ODR-open recourse gaps (`98` register). Reviewed quarterly with the pentest cycle.

## 6. Acceptance criteria

Map complete vs library (generated check); every §5 residual has an explicit acceptance or roadmap owner; new modules add ownership rows in-PR (the `security/04 §4` pattern generalized).
