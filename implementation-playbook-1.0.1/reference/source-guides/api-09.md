# Source guide — api/09

Baseline version: **1.4.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/api/09-ERROR-CATALOG.md](../baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md). SHA-256: `a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.05](../../engineering/E00/E0.05/README.md), [E1.05](../../engineering/E01/E1.05/README.md), [E2.03](../../engineering/E02/E2.03/README.md), [E2.04](../../engineering/E02/E2.04/README.md), [U0.04](../../ui/U00/U0.04/README.md), [U1.03](../../ui/U01/U1.03/README.md), [U7.02](../../ui/U07/U7.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC015-S001: Document preamble and metadata](#src015-s001)
- [SRC015-S002: API 09 — ERROR CATALOG](#src015-s002)
- [SRC015-S003: Stable problem codes: status, meaning, retryability, UX, audit](#src015-s003)
- [SRC015-S004: 1. Envelope (normative)](#src015-s004)
- [SRC015-S005: 2. Uniform-404 rule](#src015-s005)
- [SRC015-S006: 3. Catalog](#src015-s006)
- [SRC015-S007: 3.1 State & concurrency](#src015-s007)
- [SRC015-S008: 3.2 Financial guards](#src015-s008)
- [SRC015-S009: 3.3 AuthN/AuthZ](#src015-s009)
- [SRC015-S010: 3.4 Resources & validation](#src015-s010)
- [SRC015-S011: 3.5 Routing & availability](#src015-s011)
- [SRC015-S012: 3.6 Internal (alarm-class; bodies still safe)](#src015-s012)
- [SRC015-S013: 4. Mapping rules](#src015-s013)
- [SRC015-S014: 5. Tests / acceptance criteria](#src015-s014)
- [SRC015-S015: 6. Dependencies / implementation notes](#src015-s015)
- [SRC015-S016: Addendum (DEC-014) — public projection of EXCEPTION states](#src015-s016)

<a id="src015-s001"></a>

## SRC015-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: api/09
doc_version: 1.4.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.3.0
---


---

<a id="src015-s002"></a>

## SRC015-S002 — API 09 — ERROR CATALOG

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# API 09 — ERROR CATALOG

---

<a id="src015-s003"></a>

## SRC015-S003 — Stable problem codes: status, meaning, retryability, UX, audit

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Stable problem codes: status, meaning, retryability, UX, audit

**Classification:** NORMATIVE. Normative owner of the platform error-code catalog and the error envelope. Every API surface, frontend, and test suite consumes these codes; no endpoint invents codes outside this file (adding one = PR amending this file + the consistency matrix).
**Source requirements:** Spec §30.7–30.8, §37A.21; error references accumulated across `backend/04`, `domains/05–11`, `api/08`.

---


---

<a id="src015-s004"></a>

## SRC015-S004 — 1. Envelope (normative)

Original source lines 18–34. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Envelope (normative)

RFC 9457-style problem body on every non-2xx:

```json
{
  "code": "STALE_ASSIGNMENT_VERSION",
  "message": "This request was reassigned. Refresh to see current state.",
  "detail": null,
  "correlation_id": "01J…",
  "retryable": false,
  "resource_version": 42
}
```

Rules: `code` is the stable machine contract (never renamed; deprecation = new code + CONTRACT-lagged removal); `message` is safe, localized upstream by clients using `code`; `detail` never leaks internals/tenant-foreign facts; `resource_version` present when a refresh resolves the conflict (frontends auto-refetch on it — `frontend/08`); validation errors add a `fields` map. Internal causes live in logs keyed by `correlation_id`, never in the body (Spec §30.8).


---

<a id="src015-s005"></a>

## SRC015-S005 — 2. Uniform-404 rule

Original source lines 35–38. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Uniform-404 rule

Cross-tenant, nonexistent, and unauthorized-to-know resources are indistinguishable: same `RESOURCE_NOT_FOUND` 404, same latency class (Spec §37A.21; `backend/07 §4.3`). `TENANT_NOT_FOUND` is used only on surfaces where tenant identity is itself the addressed resource (SaaS admin, provider credential resolution).


---

<a id="src015-s006"></a>

## SRC015-S006 — 3. Catalog

Original source lines 39–42. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Catalog

Columns: HTTP · retryable (client semantics) · UX guidance · audit/alert class (– / A=audit interest / S=security event / P=paging metric).


---

<a id="src015-s007"></a>

## SRC015-S007 — 3.1 State & concurrency

Original source lines 43–53. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.1 State & concurrency

| Code | HTTP | Retry | UX | Class |
|---|---|---|---|---|
| `INVALID_STATE_TRANSITION` | 409 | after refresh | refresh record; action no longer applies | A |
| `STALE_ASSIGNMENT_VERSION` | 409 | after refresh | auto-refetch; card updates/disappears | A |
| `REASON_CONFIGURATION_CHANGED` | 409 | after refresh | re-fetch reasons; re-confirm shown action (`domains/11 §6`) | A |
| `STALE_RESOURCE_VERSION` | 409 | after refresh | generic optimistic-lock conflict (config edits, rank overrides) | – |
| `UNPAID_CONFIRMATION_REQUIRED` | 422 | with input | show §16.16 dialog; require explicit confirmation (`domains/10 §7`) | A |
| `PROCESSING_IN_PROGRESS` | 409 | Retry-After | same idempotency key in flight (`api/08 §4`) | – |


---

<a id="src015-s008"></a>

## SRC015-S008 — 3.2 Financial guards

Original source lines 54–66. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.2 Financial guards

| Code | HTTP | Retry | UX | Class |
|---|---|---|---|---|
| `INSUFFICIENT_AVAILABLE_FLOAT` | 422 | after float change | show AVAILABLE; upward-confirm keeps deposit actionable (`domains/08 §4.3`) | A |
| `EXTERNAL_REFERENCE_ALREADY_USED` | 409 | no | reference rejected; correct or contact support | S |
| `IDEMPOTENCY_PAYLOAD_MISMATCH` | 422 | no | client bug/attack; do not auto-retry (`api/08 §4`) | S |
| `LIMIT_EXCEEDED` | 422 | no | bounds, live counts, player caps (`domains/24 §9`): payload names `limit_key`, `bound`, `window_kind`, `window_ends_at` (cap-day end instant, UTC) so UIs render "resets at 00:00 EAT" — CHG-0005 | A |
| `CAP_EXCEEDED` | 422 | no | daily amounts/counts, on-behalf (`domains/24 §9`); same payload fields as `LIMIT_EXCEEDED` — CHG-0005 | A |
| `RELATED_DEPOSIT_INELIGIBLE` | 422 | no | linkage rules (`domains/09 §5.5`) | A |
| `DUAL_APPROVAL_REQUIRED` | 403 | after approval | maker/checker pending state UX | A |
| `DUAL_APPROVAL_INVALID` | 409 | no | approver=initiator / payload drift (`database/02 §5.13`) | S |


---

<a id="src015-s009"></a>

## SRC015-S009 — 3.3 AuthN/AuthZ

Original source lines 67–77. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.3 AuthN/AuthZ

| Code | HTTP | Retry | UX | Class |
|---|---|---|---|---|
| `UNAUTHENTICATED` | 401 | after login | session expired → re-auth flow | – |
| `FORBIDDEN` | 403 | no | permission denied; no capability enumeration in detail | S |
| `MFA_REAUTH_REQUIRED` | 403 | after step-up | step-up modal, then replay intent (same idempotency key) | A |
| `SESSION_INVALID` | 401 | no | iframe/portal session gone; restart flow | – |
| `TENANT_MISMATCH` | 403 | no | (should be invisible to honest clients) | S |
| `SOD_CONFLICT` | — informational (never blocks; not an HTTP error) | — | separation-of-duties detection at permission resolution (`security/13 §5`): surfaces on the permission-audit report and as a security event; listed here so no one HTTP-ifies it — CHG-0005 | S |


---

<a id="src015-s010"></a>

## SRC015-S010 — 3.4 Resources & validation

Original source lines 78–87. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.4 Resources & validation

| Code | HTTP | Retry | UX | Class |
|---|---|---|---|---|
| `RESOURCE_NOT_FOUND` | 404 | no | uniform semantics (§2) | – |
| `TENANT_NOT_FOUND` | 404 | no | §2 scope note | S (provider surface) |
| `VALIDATION_FAILED` | 422 | with input | `fields` map drives inline errors | – |
| `FEATURE_DISABLED` | 403 | no | tenant toggle off (`domains/28 §5` — uniform body, no distinctive tamper response) or capability gate off (`domains/19 §5`) | – |
| `PLAYER_NOT_FOUND` | 422 | with input | lookup failed; re-check Player ID | A |


---

<a id="src015-s011"></a>

## SRC015-S011 — 3.5 Routing & availability

Original source lines 88–98. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.5 Routing & availability

| Code | HTTP | Retry | UX | Class |
|---|---|---|---|---|
| `NO_AGENT_AVAILABLE` | 200-with-state* | later | terminal deposit state, retry-later copy (*creation succeeds; state conveys outcome — `domains/07 §5.2`) | P (rate) |
| `ROUTING_EXHAUSTED` | — internal/state | — | withdrawal redirect exhaustion (Spec §16.13): exhaustion policy path engages (`domains/10`, `domains/12 §exhaustion`); staff surfaces show the exhausted queue, player sees pending/support copy — never surfaced raw to agents | P (rate) + Health Center gauge |
| `PROVIDER_UNAVAILABLE` | 503 | later | circuit OPEN; new sessions blocked (`domains/19 §6.4`) | P |
| `PROVIDER_AMBIGUOUS` | — internal | — | never surfaced raw; player/agent see pending states | P |
| `RATE_LIMITED` | 429 | Retry-After | throttle profiles (`security/06`) | S (spikes) |
| `SERVICE_UNAVAILABLE` | 503 | later | generic maintenance/emergency control | P |


---

<a id="src015-s012"></a>

## SRC015-S012 — 3.6 Internal (alarm-class; bodies still safe)

Original source lines 99–102. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.6 Internal (alarm-class; bodies still safe)

`MISSING_TENANT_CONTEXT` (500, pages — always a defect, `backend/07 §9`), `INTERNAL_ERROR` (500, correlation-only), `OUTBOX_DEAD` / reconciliation mismatch classes (not API errors — ops alerts, listed here so no one HTTP-ifies them).


---

<a id="src015-s013"></a>

## SRC015-S013 — 4. Mapping rules

Original source lines 103–106. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Mapping rules

Kernel/Errors exceptions map 1:1 to codes (`backend/03 §8`); one renderer owns the envelope; provider-surface responses additionally follow any PSP-mandated envelope adaptations per adapter contract without changing our `code` vocabulary (adapter maps outward). Frontends switch on `code` only — never on message text or status alone.


---

<a id="src015-s014"></a>

## SRC015-S014 — 5. Tests / acceptance criteria

Original source lines 107–110. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Tests / acceptance criteria

Contract tests render every code with envelope-schema validation; per-endpoint error matrices in `qa/03` reference codes from this file only (lint: unknown-code detection); security-class codes assert their event emission. Acceptance: grep-level parity between this catalog, Kernel/Errors constants, and frontend error maps (CI check).


---

<a id="src015-s015"></a>

## SRC015-S015 — 6. Dependencies / implementation notes

Original source lines 111–115. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dependencies / implementation notes

Consumed by everything; owned constants in Kernel/Errors (`backend/02 §2`). Localization tables key on `code` per client language; `message` in the body is the English fallback.



---

<a id="src015-s016"></a>

## SRC015-S016 — Addendum (DEC-014) — public projection of EXCEPTION states

Original source lines 116–118. Mapping: document-level fallback. Review queue: E0.05, E1.05, E2.03, E2.04, U0.04, U1.03, U7.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (DEC-014) — public projection of EXCEPTION states

**Player-facing** projection: `EXCEPTION_REVIEW → PROCESSING`; `EXCEPTION_RESOLVED_CREDIT_AGENT → CONFIRMED`; `EXCEPTION_RESOLVED_UNPAID → FAILED`. **Provider-facing** surfaces (status API + webhooks) additionally carry `provider_finality: NONE | FINALIZED` and emit `withdrawal.exception_resolved` — because a CREDIT_AGENT resolution on a lapsed hold means the provider wallet was **never finalized** (the player's balance was restored provider-side); a tenant treating our CONFIRMED as "wallet debited" would mis-reconcile (R2-004; loss is tenant-borne per DEC-003). Internal names never surface (`api/02 §5` rule).
