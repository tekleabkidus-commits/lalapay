# Source guide — api/02

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/api/02-PROVIDER-PUBLIC-API.md](../baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md). SHA-256: `3fc0ab0b2fb103033d8ec43c3f3fc94caeab1b580f29fe834fa4057b57170163`.

Primary planning allocation: [E14](../../engineering/E14/README.md). Consuming work packages: [E9.01](../../engineering/E09/E9.01/README.md), [E14.03](../../engineering/E14/E14.03/README.md), [E14.04](../../engineering/E14/E14.04/README.md), [E17.03](../../engineering/E17/E17.03/README.md), [U5.02](../../ui/U05/U5.02/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U14.06](../../ui/U14/U14.06/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U14.08](../../ui/U14/U14.08/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U14.13](../../ui/U14/U14.13/README.md), [U17.03](../../ui/U17/U17.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC008-S001: Document preamble and metadata](#src008-s001)
- [SRC008-S002: API 02 — PROVIDER PUBLIC API](#src008-s002)
- [SRC008-S003: The machine surface for betting providers/tenant backends: sessions, status, and callback ingress](#src008-s003)
- [SRC008-S004: 1. Purpose](#src008-s004)
- [SRC008-S005: 2. Authentication](#src008-s005)
- [SRC008-S006: 3. Endpoint catalog](#src008-s006)
- [SRC008-S007: 4. Worked example — `POST /v1/checkout-sessions`](#src008-s007)
- [SRC008-S008: 5. Status projection rules](#src008-s008)
- [SRC008-S009: 6. Tests / acceptance criteria](#src008-s009)
- [SRC008-S010: 7. Reconciliation feed — `GET /v2/transactions` (CHG-0007)](#src008-s010)
- [SRC008-S011: 7.1 Basis and version boundary](#src008-s011)
- [SRC008-S012: 7.2 Request, snapshot and row contract](#src008-s012)
- [SRC008-S013: 7.3 Consumer loop](#src008-s013)
- [SRC008-S014: 8. Daily statement — `GET /v2/statements/{YYYY-MM-DD}`](#src008-s014)
- [SRC008-S015: 8.1 Exact response and totals](#src008-s015)
- [SRC008-S016: 8.2 Closure, canonical contents and retention](#src008-s016)
- [SRC008-S017: 8.3 Corrections and durable notices](#src008-s017)
- [SRC008-S018: 8.4 Feature, scope and relationship to float control](#src008-s018)
- [SRC008-S019: 9. Required acceptance evidence](#src008-s019)
- [SRC008-S020: 10. Adversarial requirements](#src008-s020)
- [SRC008-S021: 11. Open decisions](#src008-s021)
- [SRC008-S022: 12. Dependencies](#src008-s022)

<a id="src008-s001"></a>

## SRC008-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: api/02
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src008-s002"></a>

## SRC008-S002 — API 02 — PROVIDER PUBLIC API

Original source lines 10–10. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# API 02 — PROVIDER PUBLIC API

---

<a id="src008-s003"></a>

## SRC008-S003 — The machine surface for betting providers/tenant backends: sessions, status, and callback ingress

Original source lines 11–17. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The machine surface for betting providers/tenant backends: sessions, status, and callback ingress

**Classification:** NORMATIVE endpoint catalog for the `provider` surface, and (since release 1.5.0, §7–§8) normative owner of the **tenant reconciliation feed** — the list and daily-statement endpoints on the finality time basis (feature `tenant_reconciliation_feed`, `domains/28 §3`). Conventions inherit `api/01`; auth/signing per `backend/08 §6` + `api/07 §2`; tenant derivation from credential only (`backend/07 §5`). Outbound adapter calls are NOT this surface (`domains/19`).
**Source requirements:** Spec §28.1 (session creation server-to-server), §30 (idempotency/callbacks), §26, §34.3–34.4 (reconciliation; the feed is the tenant-side counterpart of the journal-based provider-side mechanism); `database/02 §5.11–5.12`; `spec/ERRATA-V4.4.md` entry 13 (addition — Spec §30 has no list/statement endpoint).

---


---

<a id="src008-s004"></a>

## SRC008-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give tenant/provider backends the minimal, hardened machine API: create checkout sessions, query transaction status they're entitled to, receive our webhooks (`api/07 §7`), and send us callbacks (`api/07 §2` — ingress documented there; listed here for surface completeness).


---

<a id="src008-s005"></a>

## SRC008-S005 — 2. Authentication

Original source lines 22–25. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Authentication

Per-integration API credential: key ID + request signature (HMAC over method+path+timestamp+body digest; scheme constant across this surface), timestamp replay-window, credential→integration→tenant binding; per-credential rate ceilings + anomaly telemetry (`backend/08 §6`). Sandbox and production credentials are distinct and environment-locked.


---

<a id="src008-s006"></a>

## SRC008-S006 — 3. Endpoint catalog

Original source lines 26–41. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Endpoint catalog

| Endpoint | Purpose | Key contract points |
|---|---|---|
| `POST /v1/checkout-sessions` | create deposit/withdrawal session | §4 worked example |
| `GET /v1/checkout-sessions/{token_ref}` | session state + bound transaction player-safe status | entitlement: creating credential lineage (§5; rotation continuity); uniform 404 otherwise |
| `POST /v1/checkout-sessions/{token_ref}/revoke` | invalidate a session | idempotent; live bound transactions unaffected (state machines continue, `domains/18 §8`) |
| `GET /v1/transactions/{public_ref}` | status of a transaction created via this credential's sessions | player-safe state projection only (frozen/recovery ⇒ `PROCESSING`); entitlement-scoped |
| `POST /v1/callbacks/{integration}` | inbound PSP/provider events | full contract in `api/07 §2` |
| `GET /v1/health` | credential-scoped integration health snapshot | circuit states, callback lag class — coarse, no internals |
| `GET /v2/transactions` | **reconciliation feed** — finalized transactions in a finality-time window | §7; feature `tenant_reconciliation_feed`; credential-lineage entitlement; cursor pagination |
| `GET /v2/statements/{YYYY-MM-DD}` | **daily statement** — each published FINAL revision is immutable | §8; state, revision, per-direction totals, `sha256` digest |
| `GET /v2/statement-notices` | Durable published-replacement discovery | §8.3; credential-lineage scope, cursor, no financial action |

No player CRUD or agent visibility is introduced. Reporting is limited to the versioned reconciliation endpoints of §7–§8; checkout/status/callbacks retain v1. The legacy reconciliation proposal is superseded by the explicit migration contract in §7.1.


---

<a id="src008-s007"></a>

## SRC008-S007 — 4. Worked example — `POST /v1/checkout-sessions`

Original source lines 42–63. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Worked example — `POST /v1/checkout-sessions`

- **Auth:** §2 signature; **Idempotency:** `Idempotency-Key` MANDATORY (`api/08 §3`); a bound `provider_intent_reference` (when the provider model uses intents) registers in `provider_intents` (Kind-2 — a second live intent is impossible across rotations, `api/08 §7`).
- **Request:**

```json
{
  "direction": "DEPOSIT",
  "player": {"provider_player_id": "P-88231"},
  "amount_policy": {"type": "FIXED", "amount": {"amount": "1500.00", "currency": "ETB"}},
  "methods": ["TELEBIRR", "CBE"],
  "locale": "am",
  "provider_intent_reference": "INT-2291",
  "return_context": {"opaque": "…"}
}
```

- **Validation:** direction enum; player id format per adapter; amount within tenant/method bounds; methods ⊆ tenant-enabled; currency = tenant currency; intent-ref uniqueness (409 `EXTERNAL_REFERENCE_ALREADY_USED`-class conflict on duplicates → returns the existing session per idempotent-intent semantics when hashes match, else conflict).
- **Response `201`:** `{session: {token, embed_url, expires_at, direction, amount_policy, methods}}` — the only time the raw token leaves us (stored hashed thereafter).
- **Errors:** `VALIDATION_FAILED`, `FEATURE_DISABLED` (method/direction off), `PROVIDER_UNAVAILABLE` (circuit OPEN blocks new sessions, Spec §26.6), 429.
- **Audit:** session-create audited with credential identity; **Rate limit:** per-credential profile; **Security notes:** payload tenant claims ignored/cross-checked (`backend/07 §5`); no PII beyond provider player id accepted.


---

<a id="src008-s008"></a>

## SRC008-S008 — 5. Status projection rules

Original source lines 64–67. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Status projection rules

`GET` endpoints return the player-safe projection (`domains/18 §6` allowlist): status (with the generic-Processing collapses), amounts, method, timestamps, terminal outcomes — never agent identity (beyond deposit snapshot payment details inside the session flow itself), internal states, or staff data. Entitlement is credential-lineage: you see only what your sessions created.


---

<a id="src008-s009"></a>

## SRC008-S009 — 6. Tests / acceptance criteria

Original source lines 68–71. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Tests / acceptance criteria

Signature matrix (tamper/skew/rotation-overlap); mandatory-key enforcement; intent-dedup across rotation; entitlement fuzz (foreign refs ⇒ uniform 404); projection allowlist audit; circuit-refusal behavior. Acceptance: OpenAPI parity; every endpoint's contract points trace to `domains/18–19` rules. Feed/statement tests: §9.


---

<a id="src008-s010"></a>

## SRC008-S010 — 7. Reconciliation feed — `GET /v2/transactions` (CHG-0007)

Original source lines 72–73. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Reconciliation feed — `GET /v2/transactions` (CHG-0007)


---

<a id="src008-s011"></a>

## SRC008-S011 — 7.1 Basis and version boundary

Original source lines 74–79. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 7.1 Basis and version boundary

Webhooks are unordered notifications, not a complete ledger. The feed includes terminal requests created through the authenticated credential lineage, with immutable first-terminal `finalized_at` inside `[finalized_from,finalized_to)`. This timestamp is the recorded DB event instant after writer admission (`domains/20 §2.9`), **not commit time and not creation day**. Unfinalized requests (`finalized_at IS NULL`) are absent. Status-by-reference remains `/v1/transactions/{public_ref}` for current state. Existing §5 lineage entitlement, including secret/credential rotation continuity, is retained on v1; “creating credential” means that lineage, not unrelated credentials of the same integration. V2 does not broaden it.

Reconciliation moves to **wire version 2** because snapshot/replacement semantics and digest definition change. Existing checkout, status, callbacks and webhooks retain their `/v1` contracts. `/v1/transactions` list and `/v1/statements/{day}` are deprecated and unavailable for production launch until an independently certified legacy compatibility plan exists; they cannot serve falsely final data. Migration/notice commitments follow `api/10` and external integration/14. This documentation does not claim any endpoint was deployed.


---

<a id="src008-s012"></a>

## SRC008-S012 — 7.2 Request, snapshot and row contract

Original source lines 80–89. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 7.2 Request, snapshot and row contract

`GET /v2/transactions?finalized_from=<UTC>&finalized_to=<UTC>&direction=DEPOSIT|WITHDRAWAL&cursor=<opaque>&limit=<n>`; signature auth §2, no Idempotency-Key, existing feed rate sub-ceiling. Maximum requested span 31 days; limit 100 default, 200 maximum (DEC-023). `from` inclusive and `to` exclusive. The server caps `to` at the **durably proven checkpoint** H, echoed as `meta.horizon`, never at `now()-G`. An on-demand request may trigger the first finite checkpoint/capture after the provisioning sentinel per domains/20; the sentinel is never serialized as a horizon. If capture cannot establish a checkpoint covering a nonempty requested interval, return retryable `SERVICE_UNAVAILABLE` with `Retry-After`; an empty scope inside a proven interval returns an empty page.

The first request obtains a durable scoped `report_captures` snapshot through the admission/capture protocol (`domains/20 §2.9`; `database/02 §5.19`). Every page uses its immutable projected contents in ascending `(finalized_at,source_type,id)` source order (source_type DEPOSIT before WITHDRAWAL for a timestamp tie), with a retained ordinal. Cursor binds authenticated lineage, normalized query, snapshot_id, horizon, page position and schema version. A changed filter/lineage, tampered cursor or expired snapshot returns `VALIDATION_FAILED`; never silently restart halfway. Snapshot TTL is 24 hours after creation, returned as `meta.expires_at`; on expiry restart from the first page and replace/deduplicate ingestion by public reference. Snapshot creation may reuse a matching persisted capture, but may never live-query later pages. Each new feed traversal may observe later provider-finality evidence; existing traversals remain stable. Capture means the complete normalized bounded query, including eligible rows older than a previously advanced tenant checkpoint. The checkpoint is an admission floor, not proof of coverage for another lineage, day or query. Per-tier whole-capture row/byte limits and attempt budgets follow domains/20 §2.9.4 and infrastructure/12 §11; response pagination does not bound capture work. A known oversized investigative query returns VALIDATION_FAILED with safe range-narrowing guidance; transient contention or deadline failure returns SERVICE_UNAVAILABLE with Retry-After. Never silently truncate results or substitute a partial capture. Reuse requires matching normalized scope, immutable content/version coverage and valid retention.

Canonical row allowlist (`FinalizedTransaction`): `public_ref`, `direction`, terminal public `status`, `requested_amount` Money, optional `confirmed_amount` Money for confirmed deposits, `method`, `created_at`, `updated_at`, `finalized_at`, `resource_version`, optional `provider_intent_reference`, optional `return_context`, withdrawal `provider_finality: NONE|FINALIZED`, and `cancel_origin` only for cancelled withdrawals. Monetary values are exact-scale strings. No `cancellable`, internal state, staff identifier, risk field, account PII or **`provider_reversal_status`** is included. Rows persist these exact projected values. A later Flow-24 reconfirmation can change provider_finality/resource_version in live status; it does not alter a prior snapshot. A provider reversal after terminal is a separate case/event, excluded from canonical row shape.

Entitlement is credential **lineage** in the source query: other tenants/lineages are absent; rotation retains lineage. `meta` is `{snapshot_id,horizon,expires_at,next_cursor,has_more}`. Read errors: `FEATURE_DISABLED`, `VALIDATION_FAILED`, `RATE_LIMITED`, `UNAUTHENTICATED`, `SERVICE_UNAVAILABLE`; foreign by-ref lookup remains uniform 404. Server current time and the effective normalized window are retained in capture metadata for audit.


---

<a id="src008-s013"></a>

## SRC008-S013 — 7.3 Consumer loop

Original source lines 90–93. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 7.3 Consumer loop

Use webhooks for prompt UI updates. Reconcile yesterday's **FINAL** statement revision, record its scope/day/revision/digest, and poll §8.3 notices for later replacements. Feed snapshots support investigation and replay; a timestamp-only incremental cursor cannot discover a changed projection on an old finalized day. Use the revision notices/current status for that case. Reconciliation compares player-wallet activity, not agent-float transfers or debt write-offs.


---

<a id="src008-s014"></a>

## SRC008-S014 — 8. Daily statement — `GET /v2/statements/{YYYY-MM-DD}`

Original source lines 94–97. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Daily statement — `GET /v2/statements/{YYYY-MM-DD}`

Day means the stored historical tenant window, resolved from effective `tenant_settings_history` and persisted as `statement_day_windows`; echo its timezone and UTC bounds. Do not use current tenant timezone to reinterpret an earlier day. Query parameters: `revision` (positive integer; omit for latest published revision), `cursor`, `limit` (100 default/200 maximum). All pages bind scope/day/revision/capture; a page cannot switch to a newer revision after another has been published.


---

<a id="src008-s015"></a>

## SRC008-S015 — 8.1 Exact response and totals

Original source lines 98–120. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.1 Exact response and totals

`DailyStatement` is `{schema_version:2,canonicalization:"RFC8785",day,timezone,window:{from,to},currency,state,closed,revision,supersedes_revision,row_count,totals,rows,digest,generated_at,preview_available,correction_notice,meta}`. State is OPEN/CLOSING/FINAL; closed is exactly `(state == FINAL)` for compatibility. FINAL has revision>=1, row_count/totals/digest present and non-null. For OPEN/CLOSING, revision/supersedes_revision are null; a captured preview has provisional totals/digest and `preview_available:true`. With no complete preview, use `preview_available:false`, row_count/totals/digest null and rows[] — unavailable is not zero. `correction_notice` is null for initial publication, otherwise §8.3 shape. `meta` includes next_cursor, has_more, snapshot_id and for provisional snapshots expires_at. Page row length is distinct from whole-artifact row_count.

All totals are **for rows whose finality is in this statement's window**, even the field named requested_amount. They are not a same-day request-creation report. The exact totals shape is:

| Direction / field | Definition |
|---|---|
| deposits.count | All terminal deposit rows |
| deposits.requested_amount | Sum R over those rows, including unsuccessful |
| deposits.confirmed_count / confirmed_amount | Projection CONFIRMED; amount C |
| deposits.not_confirmed_count | Terminal remainder: PAYMENT_NOT_FOUND/EXPIRED/FAILED |
| withdrawals.count / requested_amount | All terminal withdrawal rows / their requested amount |
| withdrawals.confirmed_count / confirmed_amount | Projection CONFIRMED, **including exception credits**; use withdrawal amount |
| withdrawals.confirmed_provider_finalized_count / confirmed_provider_finalized_amount | Confirmed rows with provider_finality FINALIZED — proven wallet-finalized subset |
| withdrawals.confirmed_provider_unfinalized_count / confirmed_provider_unfinalized_amount | Confirmed rows with provider_finality NONE — exception subset; never label wallet-finalized |
| withdrawals.cancelled_count / cancelled_amount | CANCELLED rows and their requested amounts |
| withdrawals.failed_count / failed_amount | FAILED rows and their requested amounts |

Counts are nonnegative integers; amounts are exact currency-scale strings. Deposits count = confirmed_count + not_confirmed_count. Withdrawal count = confirmed_count + cancelled_count + failed_count; confirmed count/amount each equals finalized plus unfinalized subset. Withdrawal requested_amount = confirmed_amount + cancelled_amount + failed_amount. Deposits requested total need not equal confirmed total because customization and failed requests exist.

**Shared fixture `five-withdrawals-final-v2.json` (external integration/fixtures):** five 2,000-birr withdrawals all terminal that day, four confirmed with FINALIZED and one cancelled. row_count5; requested_amount10,000; confirmed_amount8,000; provider-finalized amount8,000; cancelled_amount2,000; counts5/4/1. Their creation dates may differ from the statement day. Fixture `zero-activity-final-v2.json`: a fully checked day with no entitled terminal rows is FINAL, row_count0, all counts0, all money `"0.00"` for ETB, rows[], and a valid digest over the empty statement content. It is not 404, missing data, or “not configured.” The third fixture adds customized deposit and exception credit for the distinct bases.


---

<a id="src008-s016"></a>

## SRC008-S016 — 8.2 Closure, canonical contents and retention

Original source lines 121–132. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.2 Closure, canonical contents and retention

Before window end state OPEN. After end state CLOSING until the `domains/20 §2.9` gate drains and an atomic capture with H>=window.to is verified and published. Failure stays CLOSING with ops alert/status reason; no elapsed grace or row-ID maximum establishes completeness. For an already FINAL day undergoing correction, continue serving the existing FINAL revision, mark correction pending in response metadata, and publish the replacement only when verified. Each daily capture covers one complete lineage/day (or the separate tenant-control/day), with all relevant historical source-version corrections. Oversize or cancellation leaves the day CLOSING, or the old FINAL revision available with correction pending; a day is never silently split into independently final fragments. A largest supported day that cannot meet the qualified capture budgets prevents publication enablement for that tier.

Each revision persists all header and canonical row values, totals and canonical bytes. The digest is `sha256:` plus lowercase hex of UTF-8 RFC 8785 JSON Canonicalization Scheme for exactly this object:

`{schema_version,day,timezone,window,currency,revision,supersedes_revision,row_count,totals,rows}`

Rows are concatenated across pages in served ordinal order. Exclude digest, generated_at, state, closed, meta, correction_notice and pagination from the hashed object; `canonicalization` identifies the rule rather than being hashed. For previews revision and supersedes_revision are null and the digest is informational. Counts/revisions are JSON-safe integers, money stays string; opaque return_context must be canonicalizable JSON and is persisted from the capture without lossy transformations. Implementations must use conforming RFC8785 tooling, not assume arbitrary JSON key sorting matches every Unicode/number case. Official algorithm: [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785).

Every published revision is immutable. A new revision supersedes, never rewrites; same scope/day/revision always gives identical rows/totals/digest. Nightly artifact verification hashes stored bytes and independently recalculates totals. Source comparison recognizes explained later mutations and schedules correction; unexplained differences are M1. `source_max_ledger_id` is an audit aid only. Scheduled/on-demand publication converge by DB uniqueness. Retain all issued revisions and notices for at least the existing 400-day availability and applicable financial retention; historical revision request outside retained availability is RESOURCE_NOT_FOUND, future day VALIDATION_FAILED.


---

<a id="src008-s017"></a>

## SRC008-S017 — 8.3 Corrections and durable notices

Original source lines 133–140. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.3 Corrections and durable notices

`GET /v2/statement-notices?cursor=<opaque>&limit=<n>` (same feature, auth, lineage, rate/error envelope; default100/max200) returns `{data:[StatementNotice],meta:{next_cursor,has_more}}`. Notice shape: `{notice_id,day,revision,supersedes_revision,digest,published_at,reason}`; only replacement revisions (revision>=2), safe reason text without PII. Notices persist atomically with publication, ordered by a per-lineage publication sequence protected by a publication lock; a sequence allocated before commit alone is not a safe cursor. Cursor is lineage-bound and exclusive-after; response always returns the last scanned position, even with has_more:false, so it can be polled later. Starting without cursor enumerates all retained notices; retained cursor expiry returns VALIDATION_FAILED and requires rescan/dedup. Rotation inherits the same lineage.

Consumers persist notice_id and fetched revision/digest. Fetch the specific revision, finish all pages, verify digest/totals, then transactionally remove the previous contribution and replace it with the new complete day. A repeated notice/revision is a no-op. If already on a newer revision, retain the older notice as processed without downgrading. A gap in revision sequence requires retrieving the latest and its chain; it never justifies appending both amounts. Notices never instruct a wallet credit/debit. Optional UI alerts/webhooks cannot replace this pull contract.

Example: revision1 has a 2,000-birr exception credit with NONE. The provider later proves finalization. Revision1 remains NONE; revision2 supersedes it with FINALIZED and adjusted subset totals, while total confirmed stays2,000. The consumer replaces that row's classification; no second 2,000-birr credit occurs. A separate deposit-provider-reversal case leaves provider_reversal_status outside both revisions' row shape.


---

<a id="src008-s018"></a>

## SRC008-S018 — 8.4 Feature, scope and relationship to float control

Original source lines 141–146. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.4 Feature, scope and relationship to float control

`tenant_reconciliation_feed` gates all three v2 read endpoints. OFF gives FEATURE_DISABLED uniformly, while capture/publication/notices continue so re-enablement exposes preserved revisions. ACTIVE provider credential dependency unchanged. A by-revision lookup checks tenant+lineage before lookup; another scope is uniformly RESOURCE_NOT_FOUND.

The player statement excludes agent-float transfers and obligation write-offs. Tenant float control (`domains/26`) covers all agent ledgers and may include manual deposits/other credential lineages. Never assert one credential's statement equals whole-tenant provider or float totals without scope/source bridge reconciliation.


---

<a id="src008-s019"></a>

## SRC008-S019 — 9. Required acceptance evidence

Original source lines 147–150. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Required acceptance evidence

`qa/08` and fixture files define expected results, not executed tests. Required: OpenAPI/schema fixture validation; recompute all totals/digests; five-withdrawals/zero-activity/customization-exception fixtures; strict day-creation distinction; cross-midnight assignment and delta fixtures in `domains/24`; guard coverage; multi-short-statement transaction exceeding G; closer/draining writer and fresh capture snapshot; feed paging while new rows arrive; revision paging while provider_finality changes; duplicate correction/notice and correction racing capture/publication; no cursor skipping late commits; failover/crash before/after capture/publication; timezone-history/DST/change; lineage/rotation isolation; forbidden projection fields; retained revision fetch; disabled feature behavior. Certification E6 exercises the externally visible subset.


---

<a id="src008-s020"></a>

## SRC008-S020 — 10. Adversarial requirements

Original source lines 151–154. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Adversarial requirements

Foreign-reference oracle: query-scoped entitlement and uniform errors. False finality by stalled writer: guarded admission and drain, failure remains CLOSING. Mutable row replay: persisted full canonical content per capture/revision. Notice or cursor tampering: authenticated opaque cursor bound to lineage/scope/query. Double counting corrections: atomic day replacement and notice dedup. Backdated imports: protected event-time floor and audited correction route. G elapsed is never a bypass.


---

<a id="src008-s021"></a>

## SRC008-S021 — 11. Open decisions

Original source lines 155–158. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Open decisions

DEC-023 keeps limits (31 days/200 rows/400 availability days) as interim product values; exact retention follows D-50.8. DEC-024 is the admission/capture closure design, requiring implementation proof. Signed statement push remains out of scope; notices are pulled. No SaaS billing policy is implied.


---

<a id="src008-s022"></a>

## SRC008-S022 — 12. Dependencies

Original source lines 159–164. Mapping: document-level fallback. Review queue: E9.01, E14.03, E14.04, E17.03, U5.02, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Dependencies

`domains/20/24/26/28`, `database/01 §10`, `database/02 §5.19`, `backend/04–07`, `api/01/07–10`, `security/04/06`, `operations/03`, `qa/05–09`, external integration/01–03/12/14 and its shared fixture files.

Projection-change clarification: excluding provider_reversal_status does not exempt included fields such as updated_at or resource_version. If a case update changes any included canonical value, the guarded source-version mechanism schedules a replacement; prior revisions remain immutable. If no included value changes, no replacement is needed for that case alone.
