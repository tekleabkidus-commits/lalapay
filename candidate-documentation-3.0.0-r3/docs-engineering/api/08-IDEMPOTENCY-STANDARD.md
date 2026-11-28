---
doc_id: api/08
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.3.0
---

# API 08 — IDEMPOTENCY STANDARD
## The two kinds of idempotency and where each is mandatory

**Classification:** NORMATIVE. Normative owner of idempotency semantics platform-wide: the expiring response cache, the permanent finality dedup class, key rules per endpoint family, and provider-side key policy. Tables: `database/02 §5.11`. Backstop mapping per flow: `backend/04 §30.2`.
**Source requirements:** Spec §30.1, §30.9, §39.27, §46.5.9; V4 idempotency partition correction (§53 history).

---

## 1. Purpose

Guarantee that any duplicate submission — client retry, double-tap, network replay, queue redelivery, credential-rotated retry — produces at most one financial effect, while keeping the *convenience* layer (cached responses) honestly separated from the *safety* layer (permanent uniqueness).

## 2. The two kinds (normative — never conflate)

```text
KIND 1 — EXPIRING RESPONSE CACHE (convenience)
  idempotency_records: (integration_id|credential, operation_type, key) UNIQUE
  Stores response for replay to the same caller. TTL-bounded; purged.
  Expiry may NEVER be the thing preventing a second financial effect.

KIND 2 — PERMANENT FINALITY DEDUP (safety; never expires)
  • ledger UNIQUE (transaction_reference, entry_type)      [finality types]
  • external_transaction_refs unique scope                 [refs registry]
  • provider_intents UNIQUE (integration_id, provider_intent_reference)
  • inbound callback inbox UNIQUE (integration_id, provider_event_ref)
  • pending_reversals UNIQUE (original_ledger_entry_id)
  • float_transfers UNIQUE (tenant_id, client_intent_reference), permanent FT ref
    and FT-OUT/IN ledger operation refs; one posted correction per original
  • one executed debt write-off case per obligation; one recorded full external
    recovery per written-off case; permanent scoped external receipt reference
  • one-unrevoked-assignment / assignee-once partial uniques
```

Invariant (Spec §46.5.9): after Kind-1 expiry, a replayed request may miss the cache — it must then be *rejected or no-op'd by Kind-2 + CAS guards*, never re-executed financially. Every financial endpoint therefore has both layers; tests inject cache expiry and assert Kind-2 holds (`qa/06`).

## 3. Key requirements per surface/endpoint family

| Family | Key required? | Scope of uniqueness |
|---|---|---|
| Provider public API financial ops (session create, credit instructions, holds) | MANDATORY header `Idempotency-Key` | (api_credential, operation_type, key) |
| Iframe mutating ops (create deposit/withdrawal, submit payment) | MANDATORY (client-generated UUID per attempt-intent) | (session, operation_type, key) — session implies tenant |
| Agent portal financial actions (confirm, PNF, claim, manual submit, reason actions) | MANDATORY | (agent credential, operation_type, key) |
| Backoffice financial staff ops (topup, deduction, adjustment, reversal, obligations, frozen exits) | MANDATORY | (user, operation_type, key) |
| Agent parent-to-child transfer create/confirm/withdraw | MANDATORY | (agent credential, operation_type, key); permanent tenant/client-intent reference binds actor and exact payload independently of credential |
| Staff transfer correction, debt write-off, external recovery recording and policy approval | MANDATORY | (user, operation_type, key); permanent transfer/case/receipt reference + approval CAS |
| Backoffice config CRUD | RECOMMENDED (mandatory where side effects fan out: reason edits, capability edits) | (user, operation_type, key) |
| System workers | N/A — CAS + Kind-2 are the mechanism (`backend/05 §5.4`) |

Key format: opaque string ≤ 128 chars; server treats it as bytes (no parsing). Clients generate a fresh key per *user intent*, reuse it across retries of that intent, and never reuse across intents (`frontend/08` binds this to submit-button lifecycle).

## 4. Semantics (normative behavior table)

```text
First arrival        → process; store (key, request_hash, response) on completion
Same key + same hash → replay stored response verbatim (200-class as stored),
                       header Idempotent-Replay: true
Same key + DIFFERENT hash → 422 IDEMPOTENCY_PAYLOAD_MISMATCH (never execute,
                       never replay — the client has a bug or an attack is live)
Same key, first still in flight → 409 processing-in-progress (Retry-After) —
                       implemented via row claim (INSERT first, process after),
                       so two concurrent same-key requests serialize on the
                       unique constraint rather than double-executing
Key absent where mandatory → 400 validation error naming the header
```

`request_hash` covers the canonicalized financial payload (amount, currency, references, versions) — not volatile metadata. Responses stored only for terminal outcomes; guard rejections (409/422 class) are cached too (they are deterministic answers to that intent).

## 5. Interaction with CAS guards

Idempotency middleware wraps the pipeline *outside* the transaction (`backend/03 §9`); the closure's CAS/uniques remain the truth. Ordering: claim key row → run handler → store response. A crash between handler commit and response store leaves key claimed without response: the reconciliation of in-flight-claims (age sweep) re-derives the response from committed state or marks the claim replayable-safe — the financial effect is already exactly-once via Kind-2; only response replay fidelity is at stake.

## 6. Provider-side (outbound) key policy

Every outbound financial call carries the ProviderOperation's persisted key (`backend/04` Phase A). Same-key retry legality is capability-gated (`domains/19 §5` `native_idempotency`); EMULATED requires certified dedup semantics; NONE forbids blind retry entirely. Keys are stable across our process restarts by construction (persisted before first attempt).

## 7. Credential rotation semantics

*Source: Spec §30.9, §39.27.* Kind-1 records scoped by credential intentionally miss after rotation — by design, this only costs response-replay convenience. Kind-2 (`provider_intents` and friends) is credential-independent, so a rotated-credential retry of the same intent still cannot create a second live intent. Documented explicitly so rotation runbooks (`security/09`) don't "fix" the cache miss.

## 8. Retention & purge

Kind-1 TTL per family (financial ops ≥ the longest legitimate client-retry horizon; config values in `infrastructure/06` env config); hourly purge job (`backend/05 §7`). Kind-2 never purges (schema-guaranteed, `database/11 §4.3` additive-only list).

## 9. Errors

`IDEMPOTENCY_PAYLOAD_MISMATCH` (422, non-retryable, security-interest counter), in-flight 409 (retryable after), missing-key 400. Catalog: `api/09`.

## 10. Observability

Replay rate per endpoint (client retry health), mismatch count (alert on spikes — fraud/bug indicator), in-flight-claim age sweep results, cache hit/miss around rotations.

## 11. Tests / acceptance criteria

`qa/06` per mandatory endpoint: duplicate (same hash) ⇒ one effect + replay; mismatch ⇒ 422 + zero effect; concurrent same-key ⇒ serialized single execution; cache-expiry injection ⇒ Kind-2 holds; rotation scenario ⇒ no second intent. Acceptance: §3 table ↔ route middleware parity check in CI; every flow's Kind-2 backstop row in `backend/04 §30.2` has a covering test.

## 12. Dependencies / implementation notes

`database/02 §5.11`; `backend/03 §9`; `backend/04 §30.2`; `domains/19 §5`. Implementation: one middleware + one `IdempotencyStore`; claim-first design (§4) is mandatory — check-then-act variants are rejected in review.

## 12.1 Transfer, write-off and later-recovery contracts (CHG-0007)

Explicit staff PendingReversal evaluation (`domains/06`, Flow 23) requires an operation_reference independent of the request key. `obligation_evaluation_runs` is a permanent execution receipt unique on tenant/operation_reference, written with the full FIFO results in one account-locked commit, including no-op results. Replay returns the receipt after payload/actor checks; it never evaluates new obligations under a previously completed intent.

Transfer creation requires permanent `client_intent_reference` in addition to the request key; a replay after Kind-1 expiry returns the existing FT intent for the same actor/payload, never a newly allocated transfer. Reuse with a different actor or payload fails tenant/object authorization or payload mismatch without disclosing another actor's data. Normal confirm is DRAFT→POSTED; staff correction is APPROVED→POSTED with a unique posted correction per original. Both legs use immutable `operation_reference = FT-reference + '-OUT'/'-IN'`; pair integrity commits with the transfer. These references cannot be reused for unrelated staff adjustments.

Write-off creation and execution use the same permanent DWO case identity. Active-case uniqueness prevents competing proposals, and one executed case plus the obligation's OUTSTANDING→WRITTEN_OFF CAS prevents repeated closure. Historical rejected/withdrawn/superseded cases do not prohibit a new properly authorized proposal for a still-OUTSTANDING obligation. Direct reversal/obligation creation cannot bypass a historical written-off row.

Later full external receipt recording has a permanent DWR reference, one RECORDED receipt per executed write-off, and unique tenant/scoped normalized receipt token. A duplicate approval, receipt upload, request-key expiry or credential change cannot count the receipt twice. Receipt disputes/superseding evidence attach to that record and never create another recovered amount.

Guard rejections remain cached per intent attempt. A retry after available funds, policy or preview changes uses a fresh request key with the **same permanent transfer/case reference**, and when required a newly approved payload; it does not generate a new financial intent solely to escape a cached rejection. Crash between commit and cached response is reconstructed from the permanent resource/paired ledger facts. All retries reenter the report-admission gate and use fresh admitted event time (`backend/04 §4/§5`).


## Addendum (audit P0-003/R-003) — staff/batch Kind-2

Staff and batch ledger operations (Flows 17–21: top-up, deduction, adjustments, commission, direct reversal) carry a permanent Kind-2 in the ledger row itself: `operation_reference` + `ux_ledger_operation_ref (tenant_id, operation_reference)` (`database/03 §4`). The Kind-1 cache remains the response-replay convenience; expiry can never permit a second financial effect on these operations. The `idempotency_records` scope model is `(scope_realm, scope_id, operation_type, key)` per the corrected DDL (`database/02 §5.11`) — claim-first serialization binds on every surface.


**CHG-0005 note:** the funding-request execution (`domains/29 §5`) uses the Flow 17/18 Kind-2 mechanism with `operation_reference = 'FFR-' + request reference` (`backend/04 §30.2`); the reconciliation feed endpoints (`api/02 §7–§8`) are read-only and carry no idempotency key — published statement revision downloads return their stored canonical content/digest (`domains/20 §2.9`); explicit replacement revisions have distinct identities and preserve earlier artifacts; the player cancel endpoint (`api/06 §3`) uses the iframe session scope.

