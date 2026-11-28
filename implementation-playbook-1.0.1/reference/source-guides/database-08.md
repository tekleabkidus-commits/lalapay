# Source guide — database/08

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md](../baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md). SHA-256: `bf6e4db09ac658f25762134d2cea18a6241e32477df53d6188851a08130e6ef1`.

Primary planning allocation: [E5](../../engineering/E05/README.md). Consuming work packages: [E5.01](../../engineering/E05/E5.01/README.md), [E5.03](../../engineering/E05/E5.03/README.md), [E5.04](../../engineering/E05/E5.04/README.md), [E7.02](../../engineering/E07/E7.02/README.md), [E17.02](../../engineering/E17/E17.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC035-S001: Document preamble and metadata](#src035-s001)
- [SRC035-S002: DATABASE 08 — PROVIDER INTEGRATION SCHEMA](#src035-s002)
- [SRC035-S003: Provider + integration + iframe/checkout table group: definitions, capabilities, operation journal, inbox, idempotency, webhooks, API logs, checkout sessions](#src035-s003)
- [SRC035-S004: 1. Purpose](#src035-s004)
- [SRC035-S005: 2. Scope / Non-goals](#src035-s005)
- [SRC035-S006: 3. Catalog & binding tables](#src035-s006)
- [SRC035-S007: 4. `provider_operations` — the outbound journal](#src035-s007)
- [SRC035-S008: 5. `inbound_provider_callbacks` — the inbox](#src035-s008)
- [SRC035-S009: 6. Idempotency stores](#src035-s009)
- [SRC035-S010: 7. Webhooks & API logs](#src035-s010)
- [SRC035-S011: 8. Iframe / checkout group](#src035-s011)
- [SRC035-S012: 9. Query paths and indexes](#src035-s012)
- [SRC035-S013: 10. Authorization](#src035-s013)
- [SRC035-S014: 11. Concurrency](#src035-s014)
- [SRC035-S015: 12. Audit & observability](#src035-s015)
- [SRC035-S016: 13. Edge cases / failure modes](#src035-s016)
- [SRC035-S017: 14. Tests / acceptance criteria](#src035-s017)
- [SRC035-S018: 15. Open decisions](#src035-s018)
- [SRC035-S019: 16. Dependencies / implementation notes](#src035-s019)
- [SRC035-S020: 17. Reconciliation v2 lineage and evidence](#src035-s020)

<a id="src035-s001"></a>

## SRC035-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/08
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.5.0
---


---

<a id="src035-s002"></a>

## SRC035-S002 — DATABASE 08 — PROVIDER INTEGRATION SCHEMA

Original source lines 10–10. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 08 — PROVIDER INTEGRATION SCHEMA

---

<a id="src035-s003"></a>

## SRC035-S003 — Provider + integration + iframe/checkout table group: definitions, capabilities, operation journal, inbox, idempotency, webhooks, API logs, checkout sessions

Original source lines 11–17. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Provider + integration + iframe/checkout table group: definitions, capabilities, operation journal, inbox, idempotency, webhooks, API logs, checkout sessions

**Classification:** NORMATIVE sub-owner (under `database/02`) for the provider-integration and iframe/checkout table groups' column semantics and query paths. Shapes fixed by `database/02 §5.9–5.12, §6`. Capability semantics + gating: `domains/19` (owner); callback/webhook behavior: `api/07`; idempotency policy: `api/08`; checkout-session behavior: `domains/18`.
**Source requirements:** Spec §26 (all), §27.3, §28.1, §30.1–30.9, §32, §37A.10, §39.26–39.27.

---


---

<a id="src035-s004"></a>

## SRC035-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Full physical semantics for the tables through which all external financial reality flows — the journal that makes provider ambiguity recoverable, the inbox that makes replay harmless, the dual idempotency stores, and the checkout-session rows that are the iframe's only truth.


---

<a id="src035-s005"></a>

## SRC035-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Tables: `provider_definitions`, `provider_adapter_versions`, `tenant_provider_integrations`, `provider_capabilities`, `provider_operations`, `inbound_provider_callbacks`, `idempotency_records`, `provider_intents`, `webhook_endpoints`, `webhook_deliveries`, `api_logs`, `tenant_iframe_configurations`, `iframe_allowed_origins`, `checkout_sessions`, `checkout_events`. Adapter code contracts: `domains/19`. External-reference registry: `database/03 §7`.


---

<a id="src035-s006"></a>

## SRC035-S006 — 3. Catalog & binding tables

Original source lines 26–35. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Catalog & binding tables

**`provider_definitions`** — `code TEXT UNIQUE` (stable, e.g. `FAKE`, later real adapters), `display_name`, `integration_pattern` (`STANDARD_CONTRACT/ADAPTER/PSP_CALLBACK`, Spec §26.2), `active`. SaaS-managed only.

**`provider_adapter_versions`** — `provider_id`, `semver`, `changelog`, `certified BOOLEAN`, `certified_at`, `certification_evidence_ref`; `UNIQUE (provider_id, semver)`. An integration pins a certified version; uncertified versions are sandbox-only (gate in `domains/19`).

**`tenant_provider_integrations`** — `tenant_id`, `provider_id`, `adapter_version_id`, `environment CHECK ('SANDBOX','PRODUCTION')`, `status` (`DRAFT/TESTING/CERTIFIED/ENABLED/DISABLED/DEGRADED`), `credential_id` FK (`database/07 §7`), endpoint config JSONB (base URLs, callback URL registered with provider), `circuit_state` (`CLOSED/OPEN/HALF_OPEN`) + `circuit_opened_at` (Spec §30.5 — operational, Redis-mirrored for hot reads but DB-authoritative for state over restarts), timestamps; `UNIQUE (tenant_id, id)` anchor, `UNIQUE (tenant_id, provider_id, environment)`. Sandbox/production separation is structural: separate rows, separate credentials, separate callback secrets (Spec §28/§54 decision lineage).

**`provider_capabilities`** — one row per integration (UNIQUE (integration_id)); typed columns per `database/02 §6`: `withdrawal_mode`, `status_lookup_visibility`, `callback_ack_semantics`, plus `native_idempotency TEXT CHECK (IN ('NATIVE','EMULATED','NONE'))` (tri-state per owner `domains/19 §5` — audit P1-006/CON-006), `refund_idempotency BOOLEAN`, `refund_status_lookup BOOLEAN`, `hold_lifetime_seconds INTEGER NULL`, `hold_renewal_supported BOOLEAN`, `transaction_list BOOLEAN` (statement/listing capability — R3-001), `emits_credit_reversal_events BOOLEAN NOT NULL DEFAULT FALSE`, `emits_hold_revocation_events BOOLEAN NOT NULL DEFAULT FALSE`, `reversal_reference_model TEXT CHECK (IN ('OUR_REFERENCE','PROVIDER_REF','BOTH'))` nullable (`domains/25 §3`, CHG-0005), `numeric_representation TEXT CHECK (IN ('decimal_string','minor_unit_integer','float_json'))` (`backend/11 §7`), and booleans `supports_player_lookup`, `supports_balance_inquiry`, `supports_manual_deposit`, `supports_status_lookup`, `supports_webhooks`, `currency_list JSONB`. Parity with `domains/19 §5` is docs-lint-checked. Written only from certification evidence, never assumption (Spec §27.3 discipline). **Gating consequences are computed in `domains/19`** — the canonical examples this schema must make queryable: `callback_ack_semantics='RECEIVED_ONLY' AND supports_status_lookup=FALSE ⇒ PSP-mode deposits disabled`; `withdrawal_mode='DEBIT_AND_REFUND' AND refund unsupported ⇒ withdrawals disabled by default (ODR §50.1.6 exception governance)`.


---

<a id="src035-s007"></a>

## SRC035-S007 — 4. `provider_operations` — the outbound journal

Original source lines 36–45. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. `provider_operations` — the outbound journal

DDL: `database/02 §5.9`. Elaborations:

- **Row-before-call invariant:** the journal row (PENDING) commits *before* any HTTP attempt (`backend/04` phase structure); a crash before the call leaves PENDING for the recovery scan; a crash after an unanswered call leaves IN_FLIGHT→AMBIGUOUS. `AMBIGUOUS` is a first-class outcome, never coerced to FAILED (Spec §30.2, §40.7).
- `idempotency_key` is generated once at row creation and reused verbatim across every retry of that operation — the `UNIQUE (integration_id, idempotency_key, operation_type)` makes accidental key regeneration visible as a constraint error instead of a silent double-spend risk.
- `payload_hash` pins what was sent; retries with a mutated payload are a code bug surfaced by hash comparison in the retry path.
- Resolution of AMBIGUOUS: status lookup where `supports_status_lookup`, subject to `status_lookup_visibility` (COMPLETED_ONLY + emulated idempotency ⇒ NOT_FOUND remains AMBIGUOUS — glossary rule, `00-README §8`); otherwise same-key safe retry per adapter declaration; escalation to RECOVERY_PENDING on the owning transaction after policy attempts.
- Retention: financial operation rows permanent (finality evidence, `database/02 §5.9` note); `lookupPlayer`/`getTransactionStatus` rows retention-bounded.


---

<a id="src035-s008"></a>

## SRC035-S008 — 5. `inbound_provider_callbacks` — the inbox

Original source lines 46–49. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. `inbound_provider_callbacks` — the inbox

DDL: `database/02 §5.10`. Elaborations: `ux_inbox_event (integration_id, provider_event_ref)` is the replay shield (Spec §37A.10) — a replayed valid callback re-acknowledges from the existing row with zero re-processing. Signature verification result is recorded (`signature_valid`) even for rejected callbacks (forensics); invalid-signature rows are stored but never processed and feed the security signal (`security/06`). Processing is asynchronous-safe: the inbox insert + ack happen in the receiving request; the semantic effect runs through the owning flow's CAS guards, so a callback can never *directly* mutate financial state — it is evidence that the flows consume (`api/07`). Where `callback_ack_semantics='FINANCIAL_FINALITY'`, the ack is only sent after the finality effect commits (ordering owned by `api/07`).


---

<a id="src035-s009"></a>

## SRC035-S009 — 6. Idempotency stores

Original source lines 50–53. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Idempotency stores

DDL: `database/02 §5.11`; policy owner `api/08`. Operational notes: `idempotency_records` is the **expiring convenience cache** for API response replay (`ux_idem` scoped by the realm/scope_id + operation + key defined in `api/08`; payload-mismatch under an existing key ⇒ `IDEMPOTENCY_PAYLOAD_MISMATCH`, Spec §30.1); purge job on `expires_at`. `provider_intents` is the **permanent finality dedup**: `(integration_id, provider_intent_reference)` uniqueness survives credential rotation (Spec §39.27) and cache expiry — a provider retrying an old intent after both can still not create a second live intent; the row binds to its checkout session/transaction (`bound_resource_*`). Never conflate the two stores (Spec §30.9 is explicit); tests assert the survival matrix.


---

<a id="src035-s010"></a>

## SRC035-S010 — 7. Webhooks & API logs

Original source lines 54–59. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Webhooks & API logs

**`webhook_endpoints`** — per integration: `url`, `secret_ref` (secret store), `event_types JSONB`, `active`, `signing_alg`. **`webhook_deliveries`** — append-only per Spec §30.6: `endpoint_id`, `event_id` (outbox linkage), `payload_hash`, `signature_meta`, `attempt_no`, `response_code`, `response_ms`, `next_retry_at`, `final_state` (`PENDING/DELIVERED/EXHAUSTED`); `UNIQUE (endpoint_id, event_id, attempt_no)`. Retry scheduling scans `ix (next_retry_at) WHERE final_state='PENDING'` (`database/10 §4`); EXHAUSTED alerts (delivery is at-least-once; receiver idempotency is their contract, `api/07`).

**`api_logs`** — redacted-at-write (authorization headers, secrets, tokens, sensitive account fields — Spec §32) request/response JSONB with `direction`, `surface`, `integration_id`, `status_code`, `duration_ms`, `correlation_id`. RANGE-partitioned monthly, short retention (`database/02 §8`). Redaction happens in the logging middleware *before* persistence — an unredacted row is a security incident, not a cleanup task.


---

<a id="src035-s011"></a>

## SRC035-S011 — 8. Iframe / checkout group

Original source lines 60–67. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Iframe / checkout group

**`tenant_iframe_configurations`** — UNIQUE(tenant_id); technical config (session TTLs, event options, sandbox flags). Writable only through SaaS-permissioned endpoints (Spec §6.1 — app-enforced + audited; tenant surfaces have no write path by construction). **`iframe_allowed_origins`** — `UNIQUE (tenant_id, origin)`, normalized origin strings; consumed by CSP `frame-ancestors` emission and postMessage target validation (`security/07`).

**`checkout_sessions`** — DDL `database/02 §5.12`. Elaborations: `session_token_hash` stores the hash only (token itself is the opaque bearer, one render); `amount_policy JSONB` carries the provider-contract amount rules (fixed amount vs bounded range) that the server validates — the browser proposes nothing (Spec §28.1/§28.3-lineage); `status` transitions `ACTIVE→CONSUMED` on transaction creation (one deposit/withdrawal per session), `→EXPIRED` by TTL sweep, `→REVOKED` by staff/provider; the bound transaction back-references the session (`deposit_requests.checkout_session_id`). Resume behavior (Spec §28.5) re-reads the session + bound transaction — never browser state.

**`checkout_events`** — append-only UI event log per session (`event_type`, `occurred_at`, minimal metadata): diagnostics for iframe session failures (Health Center input, Spec §36) and abuse analysis (repeated abandoned sessions per player, Spec §22.2). Not a financial record.


---

<a id="src035-s012"></a>

## SRC035-S012 — 9. Query paths and indexes

Original source lines 68–79. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Query paths and indexes

| Consumer | Query shape | Index |
|---|---|---|
| Recovery worker | PENDING/AMBIGUOUS ops by age | `ix_provop_recovery` |
| Callback receiver | dedup probe + insert | `ux_inbox_event` |
| Webhook retry worker | due deliveries | partial `next_retry_at` index (§7) |
| Circuit evaluation | recent op outcomes per integration | `ix (integration_id, created_at)` on provider_operations (`database/10 §4`) |
| Session validation | token hash lookup | `UNIQUE (session_token_hash)` |
| Session expiry sweep | ACTIVE past `expires_at` | partial `ix (expires_at) WHERE status='ACTIVE'` (`database/10 §4`) |
| Integration health | ops/error rates, delivery health | partitioned scans on api_logs/deliveries within recent partitions |


---

<a id="src035-s013"></a>

## SRC035-S013 — 10. Authorization

Original source lines 80–83. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Authorization

Integration/credential/iframe administration: SaaS or explicitly permissioned tenant integration roles per Spec §5.4 API/integrations + §6.1; capability rows writable only by the certification pipeline identity; logs readable under `integrations.logs.view` with redaction guaranteed at write time.


---

<a id="src035-s014"></a>

## SRC035-S014 — 11. Concurrency

Original source lines 84–87. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Concurrency

Journal rows: single-writer per operation (creation in-flow; status updates CAS `PENDING→IN_FLIGHT→…`); inbox: insert-or-conflict, no locks; intents/idempotency: uniqueness arbitration; circuit state: CAS on `circuit_state` with Redis mirror refreshed after commit; session consume: CAS `ACTIVE→CONSUMED` — double-submit from two tabs yields one transaction (Spec §28-lineage).


---

<a id="src035-s015"></a>

## SRC035-S015 — 12. Audit & observability

Original source lines 88–91. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Audit & observability

Config mutations audited (Spec §35: provider/API configuration, credential metadata, iframe configuration). Metrics: op outcomes by type/status, AMBIGUOUS age, inbox replay count, signature failures, delivery exhaustion, circuit transitions, session creation/consumption/expiry rates, per-integration latency (Health Center, Spec §36).


---

<a id="src035-s016"></a>

## SRC035-S016 — 13. Edge cases / failure modes

Original source lines 92–95. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Edge cases / failure modes

Provider retries an intent post-rotation (Spec §39.27): intents permanence answers it. Callback for an unknown ref: stored, unprocessed, alerted (possible provider misconfig or attack). Conflicting provider signals (callback says success, lookup says not found): both recorded; resolution policy in `domains/19` — the schema guarantees neither overwrites the other. Adapter version upgrade with in-flight ops: ops pin nothing to the version — journal rows are version-agnostic evidence; behavioral gating rechecks capabilities at each action.


---

<a id="src035-s017"></a>

## SRC035-S017 — 14. Tests / acceptance criteria

Original source lines 96–99. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Tests / acceptance criteria

Constraint tests for every unique above; replay-storm test (N identical callbacks ⇒ one processing); intent-survival matrix (rotation × cache-expiry × retry); RECEIVED_ONLY-no-status gating test (PSP deposits disabled); session double-consume race; redaction test (seed sensitive fields, assert absent at rest — Spec §44 redaction item); partition-pruning EXPLAIN tests for api_logs. Acceptance: every `domains/19` gating rule reads only columns defined here; every Spec §30 mechanism maps to a table+constraint row in `97-CONSISTENCY-MATRIX.md`.


---

<a id="src035-s018"></a>

## SRC035-S018 — 15. Open decisions

Original source lines 100–103. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Open decisions

ODR §50.1.6 (DEBIT_AND_REFUND exception governance — schema stores the mode; governance gates the enable). Paydrom specifics: no columns speculate beyond the declared capability set; anything Paydrom-specific waits for documentation (Spec §27.3).


---

<a id="src035-s019"></a>

## SRC035-S019 — 16. Dependencies / implementation notes

Original source lines 104–107. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Dependencies / implementation notes

Deploys in E5 (provider group) and E9 (iframe group). Capability writes go exclusively through the certification pipeline service — enforced by grants (only its role has UPDATE on `provider_capabilities`) — making "assumed capabilities" structurally awkward, as intended.


---

<a id="src035-s020"></a>

## SRC035-S020 — 17. Reconciliation v2 lineage and evidence

Original source lines 108–111. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E7.02, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Reconciliation v2 lineage and evidence

Provider credentials carry the immutable lineage in `database/02 §5.19`/`database/07`; rotation preserves its entitlement while current credential revocation/permission checks still apply. Snapshot, artifact and notice rows remain scoped to that lineage and tenant. Internal transfers, write-offs and external recovery evidence create no provider wallet operation and no provider transaction-feed row. The three shared public response fixtures and exact totals schema are owned by `api/02` and the external OpenAPI.
