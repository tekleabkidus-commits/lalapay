# Source guide — api/01

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/api/01-API-ARCHITECTURE.md](../baseline-2.1.0/docs-engineering/api/01-API-ARCHITECTURE.md). SHA-256: `3a3d61ff76832a066904039ccbcf3e45f68c3c8f65f0f8d1655dfc71e1a342bb`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.05](../../engineering/E00/E0.05/README.md), [E3.01](../../engineering/E03/E3.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC007-S001: Document preamble and metadata](#src007-s001)
- [SRC007-S002: API 01 — API ARCHITECTURE](#src007-s002)
- [SRC007-S003: Shared contract conventions for all six surfaces](#src007-s003)
- [SRC007-S004: 1. Purpose](#src007-s004)
- [SRC007-S005: 2. Money (normative — restated because everything depends on it)](#src007-s005)
- [SRC007-S006: 3. Identifiers & references](#src007-s006)
- [SRC007-S007: 4. Timestamps, versions, envelopes](#src007-s007)
- [SRC007-S008: 5. Lists: pagination, filtering, sorting](#src007-s008)
- [SRC007-S009: 6. Mutations](#src007-s009)
- [SRC007-S010: 7. Rate limiting](#src007-s010)
- [SRC007-S011: 8. Content & transport](#src007-s011)
- [SRC007-S012: 9. Documentation & generation (normative toolchain rule)](#src007-s012)
- [SRC007-S013: 10. Tests / acceptance criteria](#src007-s013)
- [SRC007-S014: 11. Dependencies](#src007-s014)

<a id="src007-s001"></a>

## SRC007-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: api/01
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.1
---


---

<a id="src007-s002"></a>

## SRC007-S002 — API 01 — API ARCHITECTURE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# API 01 — API ARCHITECTURE

---

<a id="src007-s003"></a>

## SRC007-S003 — Shared contract conventions for all six surfaces

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Shared contract conventions for all six surfaces

**Classification:** NORMATIVE. Normative owner of: cross-surface API conventions (money wire format, pagination, filtering, timestamps, references, request/response shapes, rate-limit headers). Surface↔guard mapping: `backend/02 §6`. Errors: `api/09`. Idempotency: `api/08`. Versioning: `api/10`. Per-surface endpoint catalogs: `api/02–06`.
**Source requirements:** Spec §30 (all), §30.10 (money), §37A.21; `backend/03 §2` pipeline.

---


---

<a id="src007-s004"></a>

## SRC007-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Fix the conventions once so the five endpoint catalogs stay compact and no surface invents its own dialect.


---

<a id="src007-s005"></a>

## SRC007-S005 — 2. Money (normative — restated because everything depends on it)

Original source lines 22–25. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Money (normative — restated because everything depends on it)

Every monetary value on the wire is `{"amount": "1500.00", "currency": "ETB"}` — decimal **string**, explicit currency, never a JSON number (Spec §30.10). This section owns the wire *shape*; **scale, exactness, and rounding are owned by `backend/11 §6`** (exactly `minor_units` fractional digits for the stated currency; OpenAPI `Money.amount` pattern `^\d{1,16}(\.\d{1,4})?$` with the per-currency exactness note). Inputs violating format/scale ⇒ `VALIDATION_FAILED` with `fields.amount = "SCALE"`. No endpoint accepts or returns numeric money; contract tests enforce schema-wide.


---

<a id="src007-s006"></a>

## SRC007-S006 — 3. Identifiers & references

Original source lines 26–29. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Identifiers & references

Public opaque references only (`DP-…`, `WD-…`, `MD-…`, `DWO-…`, `DWR-…`, `FT-…`, agent/tenant public refs); numeric PKs never appear in any payload or URL (`security/04 §3.17`). Policy/approval identifiers labeled `id` on the wire are opaque public UUIDs, resolved to internal BIGINT only after tenant authorization; report publication/capture IDs are UUIDs. Resource URLs: `/…/{public_ref}`; uniform-404 semantics on all lookups (`api/09 §2`).


---

<a id="src007-s007"></a>

## SRC007-S007 — 4. Timestamps, versions, envelopes

Original source lines 30–33. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Timestamps, versions, envelopes

Timestamps ISO-8601 UTC. Every resource payload carries `resource_version` (+ `assignment_version`/`reason_version` where the domain defines them); every mutating request carries the versions its contract lists (`frontend/08 §4`; FormRequest-required, `backend/03 §2`). Success envelope: resource or `{data, meta}` for lists; errors: the `api/09 §1` problem envelope. Correlation: `X-Correlation-Id` accepted-or-minted, always echoed.


---

<a id="src007-s008"></a>

## SRC007-S008 — 5. Lists: pagination, filtering, sorting

Original source lines 34–37. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Lists: pagination, filtering, sorting

Cursor pagination (`?cursor=…&limit=`; server caps limit per endpoint) — offset pagination prohibited on operational tables (deep-offset cost + drift under live inserts); filters are per-endpoint allowlisted params (`security/04 §3.13`); sorts from an allowlisted column set; `meta: {next_cursor, has_more}`. Exports are asynchronous jobs, never streaming mega-responses (`domains/20`).


---

<a id="src007-s009"></a>

## SRC007-S009 — 6. Mutations

Original source lines 38–41. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Mutations

POST for commands (verbs in path for non-CRUD transitions: `/withdrawals/{ref}/claim-payout`), idempotency keys per `api/08 §3`, MFA step-up via `MFA_REAUTH_REQUIRED` replay contract, dual-control actions return the pending-approval representation (`202`-style with approval resource) rather than blocking. No PUT/PATCH on financial state (transitions are commands, not edits); config CRUD uses standard REST with `STALE_RESOURCE_VERSION` optimistic guards.


---

<a id="src007-s010"></a>

## SRC007-S010 — 7. Rate limiting

Original source lines 42–45. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Rate limiting

Per-surface throttle profiles (`backend/02 §6`; values `security/06`): standard headers `RateLimit-Limit/Remaining/Reset`; 429 with `Retry-After`. Financial mutation endpoints additionally carry per-actor sustained-rate ceilings (abuse posture) independent of burst limits.


---

<a id="src007-s011"></a>

## SRC007-S011 — 8. Content & transport

Original source lines 46–49. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Content & transport

JSON UTF-8 only (uploads via signed-URL flows through Files, never multipart into financial endpoints); TLS everywhere; response compression on list endpoints; strict `Content-Type` validation (mismatch ⇒ 415); request size caps per surface.


---

<a id="src007-s012"></a>

## SRC007-S012 — 9. Documentation & generation (normative toolchain rule)

Original source lines 50–53. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Documentation & generation (normative toolchain rule)

Every endpoint is defined in an OpenAPI source-of-truth per surface; the typed frontend `api-client` (`frontend/01 §2`) and contract tests generate from it; per-endpoint docs in `api/02–06` are the human view of the same source — drift between spec, OpenAPI, and code fails CI (the tri-parity pattern used throughout the library).


---

<a id="src007-s013"></a>

## SRC007-S013 — 10. Tests / acceptance criteria

Original source lines 54–57. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Tests / acceptance criteria

Schema-wide contract tests: money-format enforcement, ref-opacity scan, envelope conformance, cursor behavior under live-insert fixtures, version-field presence on every mutation contract, correlation echo. Acceptance: OpenAPI↔code parity green; no numeric-money or numeric-PK occurrences (generated scans).


---

<a id="src007-s014"></a>

## SRC007-S014 — 11. Dependencies

Original source lines 58–61. Mapping: document-level fallback. Review queue: E0.05, E3.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Dependencies

`api/02–10`, `backend/02/03`, `frontend/01/08`, `security/06`.
