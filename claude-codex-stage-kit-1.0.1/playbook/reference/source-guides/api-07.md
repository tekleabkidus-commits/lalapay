# Source guide — api/07

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/api/07-WEBHOOKS-CALLBACKS.md](../baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md). SHA-256: `dd7c56da6354020d6d4ac98adb359beee4b49e8ab73c3ba9411ded9edaae807b`.

Primary planning allocation: [E5](../../engineering/E05/README.md). Consuming work packages: [E5.04](../../engineering/E05/E5.04/README.md), [E5.07](../../engineering/E05/E5.07/README.md), [E6.07](../../engineering/E06/E6.07/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E11.01](../../engineering/E11/E11.01/README.md), [E17.02](../../engineering/E17/E17.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC013-S001: Document preamble and metadata](#src013-s001)
- [SRC013-S002: API 07 — WEBHOOKS & CALLBACKS](#src013-s002)
- [SRC013-S003: Inbound provider/PSP callbacks and outbound tenant webhooks: security, dedup, ack semantics, delivery](#src013-s003)
- [SRC013-S004: 1. Purpose](#src013-s004)
- [SRC013-S005: 2. Inbound callbacks — pipeline (normative)](#src013-s005)
- [SRC013-S006: 3. Ordering & out-of-order events](#src013-s006)
- [SRC013-S007: 4. Idempotent effect chain](#src013-s007)
- [SRC013-S008: 5. Ack semantics policy (normative)](#src013-s008)
- [SRC013-S009: 6. Duplicate/replay handling summary](#src013-s009)
- [SRC013-S010: 7. Outbound tenant webhooks](#src013-s010)
- [SRC013-S011: 8. Errors & observability](#src013-s011)
- [SRC013-S012: 9. Tests / acceptance criteria](#src013-s012)
- [SRC013-S013: 10. Dependencies / implementation notes](#src013-s013)
- [SRC013-S014: Addendum (audit P1-005/INV-020/DEC-012) — callback content validation](#src013-s014)
- [SRC013-S015: 12. Versioned statement notices (CHG-0007)](#src013-s015)

<a id="src013-s001"></a>

## SRC013-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: api/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.5.0
---


---

<a id="src013-s002"></a>

## SRC013-S002 — API 07 — WEBHOOKS & CALLBACKS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# API 07 — WEBHOOKS & CALLBACKS

---

<a id="src013-s003"></a>

## SRC013-S003 — Inbound provider/PSP callbacks and outbound tenant webhooks: security, dedup, ack semantics, delivery

Original source lines 11–17. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Inbound provider/PSP callbacks and outbound tenant webhooks: security, dedup, ack semantics, delivery

**Classification:** NORMATIVE. Normative owner of: inbound callback transport rules (verification, replay window, inbox, ack policy) and outbound webhook delivery (signing, retries, logs). Callback *meaning* is capability-declared (`domains/19 §5`); inbox table `database/02 §5.10`; delivery tables §4.8 there.
**Source requirements:** Spec §26.8, §30.4–30.6, §37A.10–37A.11; `backend/04` Phase-C-via-callback paths.

---


---

<a id="src013-s004"></a>

## SRC013-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make inbound financial signals unforgeable, unreplayable, and exactly-once in effect; make outbound notifications reliable, signed, and honestly at-least-once — with neither direction ever becoming a financial authority beyond its declared semantics.


---

<a id="src013-s005"></a>

## SRC013-S005 — 2. Inbound callbacks — pipeline (normative)

Original source lines 22–42. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Inbound callbacks — pipeline (normative)

```text
POST /provider/callbacks/{integration}
1. Resolve integration from path+credential      → tenant derived (backend/07 §5)
2. Verify signature over RAW body (constant-time; scheme per adapter config:
   HMAC-SHA256 baseline; provider-mandated schemes via adapter)
3. Verify timestamp within replay window (default ±300s; per-adapter config)
4. INSERT inbound_provider_callbacks — UNIQUE (integration_id, provider_event_ref)
     duplicate ⇒ acknowledge per §5 policy, DO NOT reprocess (Spec §37A.10)
5. Enqueue processing job (payload = inbox row id + tenant_id) — heavy work
   never inline in the HTTP handler
6. Respond per §5 ack policy
Processing job: map event → Phase-C execution of the owning flow (CAS-guarded,
ledger-unique backstopped) → record processing_result on the inbox row
```

Event classes added by CHG-0005 (`domains/25 §3`, capability-gated): `player_credit.reversed`, `withdrawal_hold.revoked` — content validated per the INV-020 addendum against the original credit/hold; a second event for the same original records `SUPERSEDED`; neither class ever writes the ledger from this pipeline (the processing job opens a case / applies the `domains/25 §5` state disposition).

Rules: signature failure ⇒ 401 + security event + counter (never an inbox row that could be replayed into effect); timestamp violation ⇒ 400 + security counter; unparseable body ⇒ 400, raw stored in quarantine log (redaction rules apply); events referencing unknown transactions ⇒ inbox-recorded, alert-classed, never guessed onto a transaction (reconciliation picks them up — `operations/03` orphan-event class).


---

<a id="src013-s006"></a>

## SRC013-S006 — 3. Ordering & out-of-order events

Original source lines 43–46. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Ordering & out-of-order events

No ordering is assumed from any provider. Each event maps to a CAS-guarded transition: an out-of-order earlier-state event against an advanced transaction no-ops (guard rejection recorded as processing_result `SUPERSEDED`); a later-state event arriving early (e.g., finality before our intent's Phase-B response lands) executes Phase C legitimately — the flows are single-writer-safe by design (`backend/04 §4` rule 4). Contradictory finality-grade events follow `domains/19 §6.1`.


---

<a id="src013-s007"></a>

## SRC013-S007 — 4. Idempotent effect chain

Original source lines 47–50. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Idempotent effect chain

Three layers, all mandatory: inbox uniqueness (transport dedup) → flow CAS (state dedup) → Kind-2 finality uniques (financial dedup, `api/08 §2`). A replayed, re-signed, in-window duplicate therefore costs one inbox-conflict lookup and nothing else.


---

<a id="src013-s008"></a>

## SRC013-S008 — 5. Ack semantics policy (normative)

Original source lines 51–59. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Ack semantics policy (normative)

Our 2xx to an inbound callback means, and only means, what the integration's declared `callback_ack_semantics` says (`domains/19 §5`):

- `FINANCIAL_FINALITY`: we return 2xx **only after** the inbox row is durably committed AND, where the provider contract requires synchronous finality acknowledgment, after the Phase-C commit — adapter config chooses inline-process-then-ack for these providers (bounded work: the Phase-C closure only); otherwise inbox-commit-then-ack with async processing.
- `RECEIVED_ONLY`: 2xx after inbox commit; processing async; our ack never asserts financial state.
Failure to process after ack (RECEIVED_ONLY) is ours to recover via the inbox `processed_at IS NULL` sweep — never by asking the provider to resend.
Non-2xx responses: providers are expected to retry; our replay shield makes their retry policy safe regardless.


---

<a id="src013-s009"></a>

## SRC013-S009 — 6. Duplicate/replay handling summary

Original source lines 60–63. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Duplicate/replay handling summary

Same `provider_event_ref`: acknowledged (2xx, per §5) with zero reprocessing — deliberate, so provider retry storms drain harmlessly. Same *business event* under a new event_ref (provider-side re-issue): flow CAS + Kind-2 absorb it; processing_result records `SUPERSEDED`/`NO_OP`. Signature-valid but window-expired replays: rejected 400 + security counter (replay-attack telemetry, Spec §37A.11).


---

<a id="src013-s010"></a>

## SRC013-S010 — 7. Outbound tenant webhooks

Original source lines 64–75. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Outbound tenant webhooks

*Envelope additions (R3-002/R2-004; CHG-0005): withdrawal events carry `provider_finality: NONE|FINALIZED`; event catalog includes `withdrawal.exception_resolved`; `withdrawal.cancelled` carries `cancel_origin: PLAYER | AGENT | STAFF | SYSTEM` (additive — `domains/27 §7`); `deposit.provider_reversal_reported` is a subscribable class (`domains/25 §4.2`; payload carries `provider_reversal_status`). A `CONFIRMED`-status event with `provider_finality: NONE` means the provider wallet was never finalized (lapsed-hold CREDIT_AGENT resolution) — receivers must reconcile on the flag, not the status alone.*

*(Optional per-tenant feature — toggle: `domains/28 §3` key `outbound_webhooks`; OFF stops new deliveries, in-flight retries drain; notify tenant systems of transaction terminal states; never a financial mechanism. Webhooks are at-least-once and unordered notifications — the reconciliation truth for a tenant is the feed, `api/02 §7–§8`.)*

- **Config:** `webhook_endpoints` per tenant: URL (https mandatory; SSRF egress policy — no private ranges, DNS-pinned resolution, `security/06`), secret ref (KMS), event-type subscription list, active flag.
- **Delivery:** outbox consumer builds envelope `{event_id, event_type, occurred_at, tenant_id, resource_type, resource_ref, resource_version, payload}` (minimal projection — no PII beyond masked forms); signs `X-Signature: HMAC-SHA256(secret, timestamp + '.' + raw_body)` + `X-Timestamp`; POST with tight timeouts.
- **Retries:** jittered exponential backoff schedule (e.g., 1m/5m/30m/2h/6h ×N — values in config), per-endpoint circuit breaker on sustained failure, then endpoint auto-disable + tenant notification + Health entry.
- **Log:** every attempt in `webhook_deliveries` (code, latency, next_retry, final_state — Spec §30.6); tenant-visible delivery log + manual redelivery button (permissioned, replays the same event_id — consumer-side dedup is the tenant's contract obligation, documented in their integration guide).
- **At-least-once, unordered** — stated contractually; `resource_version` lets consumers discard stale.


---

<a id="src013-s011"></a>

## SRC013-S011 — 8. Errors & observability

Original source lines 76–79. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Errors & observability

Inbound: signature-fail rate, window-fail rate, duplicate rate, orphan-event count, processing lag (inbox age unprocessed), SUPERSEDED counts. Outbound: delivery success rate, retry depth distribution, circuit/disable events, oldest-undelivered age. Alerts: inbound processing lag, signature-fail spikes (S-class), outbound endpoint auto-disables.


---

<a id="src013-s012"></a>

## SRC013-S012 — 9. Tests / acceptance criteria

Original source lines 80–83. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Tests / acceptance criteria

`qa/08`/`qa/09`: signature tamper matrix (body, timestamp, key rotation overlap — dual-secret acceptance window during rotation), replay in/out of window, duplicate event_ref storm, out-of-order pairs per flow, unknown-transaction event, RECEIVED_ONLY crash-after-ack recovery via sweep; outbound: retry schedule, breaker, redelivery dedup, SSRF egress denial (private-range URL rejected at config *and* at send). Acceptance: every Phase-C-via-callback path in `backend/04` has an inbound contract test; §5 policy provable per declared semantics.


---

<a id="src013-s013"></a>

## SRC013-S013 — 10. Dependencies / implementation notes

Original source lines 84–88. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Dependencies / implementation notes

`domains/19`, `api/08`, `backend/05` (consumer + sweep jobs), `database/02 §5.10/§4.8`, `security/06`, `operations/03`. Implementation: one inbound controller per surface rule (`backend/02 §6` provider stack) delegating to adapter-specific verifiers; raw-body capture before any middleware body parsing (signature fidelity); dual-secret rotation support from day one.



---

<a id="src013-s014"></a>

## SRC013-S014 — Addendum (audit P1-005/INV-020/DEC-012) — callback content validation

Original source lines 89–92. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (audit P1-005/INV-020/DEC-012) — callback content validation

Before any callback-carried outcome reaches a Phase-C commit, its financial content is compared to the intent it finalizes: amount, currency, our reference, and player binding must equal the ProviderOperation/intent row. Any mismatch is a **contradiction case**: the operation stays/moves AMBIGUOUS, a P1 alert fires, the callback is stored with a MISMATCH mark — the content is never applied. Transport validity (signature, window, dedup) does not exempt content validation. Tamper-matrix rows added to `qa/08`/`qa/09`.


---

<a id="src013-s015"></a>

## SRC013-S015 — 12. Versioned statement notices (CHG-0007)

Original source lines 93–95. Mapping: document-level fallback. Review queue: E5.04, E5.07, E6.07, E7.10, E11.01, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Versioned statement notices (CHG-0007)

Statement correction truth is the v2 notice endpoint in `api/02`, not the v1 transaction webhook stream. Optional `statement.revised` has a separate schema_version2 STATEMENT envelope per `domains/17 §12`, scoped to the same immutable credential lineage as the artifact. Do not serialize it through TransactionStatus or confuse its revision with a withdrawal resource version. Enabling the channel requires advertised support and certification; existing v1 event consumers remain unchanged. Financial source corrections enqueue durable correction evidence in the same admitted commit, and publication creates the revision+notice atomically. A missed notification cannot hide a replacement from notice polling. Transfer and debt events are tenant/agent private and never appear on the provider's public event catalog.
