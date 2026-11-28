# Source guide — docs-external/integration/02

Baseline version: **2.1.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/02-INTEGRATION-GUIDE.md](../baseline-2.1.0/docs-external/integration/02-INTEGRATION-GUIDE.md). SHA-256: `d7bb7cccd2ccf2f4331bd811622d3e179e9303849d8dfb9adc7faa0475ef1841`.

Primary planning allocation: [E17](../../engineering/E17/README.md). Consuming work packages: [E14.04](../../engineering/E14/E14.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC144-S001: Document preamble and metadata](#src144-s001)
- [SRC144-S002: Lala Pay — Integration Guide](#src144-s002)
- [SRC144-S003: For betting providers, PAMs, and payment orchestrators](#src144-s003)
- [SRC144-S004: 1. What Lala Pay is](#src144-s004)
- [SRC144-S005: 2. Environments & credentials](#src144-s005)
- [SRC144-S006: 3. Authenticating requests](#src144-s006)
- [SRC144-S007: 4. The deposit flow](#src144-s007)
- [SRC144-S008: 5. The withdrawal flow](#src144-s008)
- [SRC144-S009: 6. Webhooks to you (optional, recommended)](#src144-s009)
- [SRC144-S010: 6A. Reconciliation v2 — snapshots and statement revisions](#src144-s010)
- [SRC144-S011: 6A.1 Capture limits and retry behavior (CHG-0008)](#src144-s011)
- [SRC144-S012: 7. Callbacks from you (if your model pushes events)](#src144-s012)
- [SRC144-S013: 8. Idempotency — the rules that keep money safe](#src144-s013)
- [SRC144-S014: 9. Errors](#src144-s014)
- [SRC144-S015: 10. Going live](#src144-s015)
- [SRC144-S016: 11. Support](#src144-s016)

<a id="src144-s001"></a>

## SRC144-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/integration/02
doc_version: 2.1.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src144-s002"></a>

## SRC144-S002 — Lala Pay — Integration Guide

Original source lines 10–10. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Integration Guide

---

<a id="src144-s003"></a>

## SRC144-S003 — For betting providers, PAMs, and payment orchestrators

Original source lines 11–17. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## For betting providers, PAMs, and payment orchestrators

**Audience:** partner engineering teams. **Companion artifacts:** `01-lalapay-openapi.yaml` (machine-readable contract — authoritative for shapes), `03-CERTIFICATION-GUIDE.md`, `04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md`.
**Internal source (Lala Pay only, not distributed):** engineering library `api/02`, `api/06–09`, `domains/18–19`.

---


---

<a id="src144-s004"></a>

## SRC144-S004 — 1. What Lala Pay is

Original source lines 18–33. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. What Lala Pay is

Lala Pay connects your players to a managed network of human payment agents across Ethiopian rails (Telebirr, CBE, M-Pesa, and bank transfers). You integrate **one payment product**; underneath it, Lala Pay handles agent routing, the player checkout experience, verification, and settlement-free prepaid agent accounting. Adding a new underlying bank or wallet on our side requires no new integration on yours.

Integration surface, end to end:

```text
Your server ──(server-to-server)──▶ Create checkout session
Your cashier page ──▶ embeds the returned iframe URL
Player pays / receives money via a Lala Pay agent
Lala Pay ──▶ credits/debits the player wallet through your wallet API (adapter)
Lala Pay ──(webhooks + status API)──▶ your systems stay informed
```

Two integration halves: **(a) this API** — you create sessions and consume events; **(b) the wallet adapter** — Lala Pay calls *your* wallet/PAM API to credit players and hold/confirm/release withdrawals. Half (b) is built by Lala Pay from your documentation; the Capability Questionnaire tells us what your API supports.


---

<a id="src144-s005"></a>

## SRC144-S005 — 2. Environments & credentials

Original source lines 34–37. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Environments & credentials

Two fully separated environments — sandbox and production — with distinct, environment-locked credentials. You receive: a key ID, a signing secret (shown once), and your callback ingress URL. Sandbox first, always: production credentials issue only after certification (`03-CERTIFICATION-GUIDE.md`).


---

<a id="src144-s006"></a>

## SRC144-S006 — 3. Authenticating requests

Original source lines 38–50. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Authenticating requests

Every request carries three headers:

```text
X-LalaPay-Key-Id:     your key id
X-LalaPay-Timestamp:  Unix seconds (must be within ±300s of server time)
X-LalaPay-Signature:  hex(HMAC-SHA256(secret,
                         METHOD + "\n" + PATH + "\n" + TIMESTAMP + "\n" + SHA256_HEX(BODY)))
```

Empty bodies hash the empty string. Signature failures return `401` and are security-monitored — a spike on your key ID triggers our contact procedures. During secret rotation both old and new secrets verify for a short overlap window, so rotate without downtime.


---

<a id="src144-s007"></a>

## SRC144-S007 — 4. The deposit flow

Original source lines 51–60. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. The deposit flow

1. **Create a session** — `POST /v1/checkout-sessions` with `direction: DEPOSIT`, the player's ID in your system, and the amount policy (`FIXED` for an amount your cashier already collected, `RANGE` to let the player choose within bounds). Mandatory `Idempotency-Key`. The response contains `embed_url` and the one-time `token`.
2. **Embed the iframe** at `embed_url` in your cashier. Register your cashier page's origins with Lala Pay in advance — our frame policy only permits registered parents. The iframe handles everything player-facing: method selection, the assigned agent's payment details, transaction-ID submission, progress, and outcomes.
3. **Listen (optionally) to iframe events** via `postMessage` (`checkout.ready`, `checkout.resize`, `checkout.state`, `checkout.close` — see the Iframe Embedding Reference). **These are informational UI signals only** — never treat them as financial truth.
4. **Financial truth arrives server-side:** Lala Pay calls your wallet API's credit operation with an idempotency reference. Exactly one successful credit per deposit is our contract. The credited amount can legitimately differ from the requested amount (a *customized deposit* — the agent confirmed what was actually received); credit exactly the amount in our call.
5. **Stay synchronized** via webhooks (§6) and `GET /v1/transactions/{ref}`.

Timing rules worth knowing: unpaid sessions expire (tenant-configured, default 20 minutes) with no side effects; once the player has been shown an agent's payment details, that deposit is never reassigned to a different agent — before or after payment (structural platform rule).


---

<a id="src144-s008"></a>

## SRC144-S008 — 5. The withdrawal flow

Original source lines 61–69. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. The withdrawal flow

1. Your side verifies the player's balance, then creates a session with `direction: WITHDRAWAL`.
2. When the withdrawal starts, Lala Pay calls your wallet API to **hold/reserve** the amount (or your declared equivalent — see the questionnaire's withdrawal-mode section). The player must not be able to spend held funds.
3. The player provides/confirms their payout destination in the iframe; a Lala Pay agent pays them externally and records the payout reference.
4. On agent confirmation, Lala Pay calls your **finalize** operation to permanently deduct the held amount. On cancellation, we call your **release** operation and the player's balance is restored. Both carry idempotency references; both must be safe under retry.
5. Status meanwhile is always available via API/webhooks; internal review states surface as `PROCESSING`.
6. **Player-initiated cancel.** While no payout can have begun (the checkout shows the withdrawal as waiting for or assigned to an agent, `cancellable: true`), the player may cancel from the checkout itself; we release the hold to proven finality and you see `withdrawal.cancelled` with `cancel_origin: PLAYER`. From the moment an agent starts paying, the player can no longer cancel — `cancel_origin` on any later cancellation is `AGENT`, `STAFF`, or `SYSTEM`. Player cancels are never counted against agents. (Your tenant may switch this feature off.)


---

<a id="src144-s009"></a>

## SRC144-S009 — 6. Webhooks to you (optional, recommended)

Original source lines 70–73. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Webhooks to you (optional, recommended)

Register HTTPS endpoints and event subscriptions; we sign every delivery (`X-Signature`, `X-Timestamp` — scheme in the OpenAPI `WebhookEnvelope` description). Your obligations as receiver: verify the signature over the raw body, **deduplicate on `event_id`**, tolerate out-of-order delivery (discard stale via `resource_version`), and respond 2xx quickly (process asynchronously). Sustained failures back off, then auto-disable your endpoint with notification; a redelivery button exists in the tenant backoffice.


---

<a id="src144-s010"></a>

## SRC144-S010 — 6A. Reconciliation v2 — snapshots and statement revisions

Original source lines 74–93. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6A. Reconciliation v2 — snapshots and statement revisions

Three read-only endpoints are available in the **v2 contract** when `tenant_reconciliation_feed` is enabled. Checkout, status lookup and callbacks remain v1. The v1 list/statement closure guarantee is withdrawn from the proposed launch contract; migrate and recertify per §10 and integration/14 before enabling v2. This documentation does not claim a live migration occurred.

- `GET /v2/transactions?finalized_from&finalized_to[&direction&cursor&limit]` returns a captured view of entitled terminal transactions in a finality window (maximum31 days, page maximum200). Finality is distinct from request creation and commit visibility. Every page binds one snapshot_id and a proven horizon; the server never assumes a short delay proves completeness. Snapshots expire after24 hours; on expired-cursor validation error restart the traversal and deduplicate by public_ref. Changes to live provider evidence may appear in a new snapshot, never alter a saved one.
- `GET /v2/statements/{YYYY-MM-DD}[?revision=N&cursor=...&limit=...]` uses the timezone/window stored for that historical day. OPEN means the day is in progress; CLOSING means it ended but completeness/publication is pending; FINAL means an immutable revision was published. `closed` remains a compatibility alias for state==FINAL. Keep polling when CLOSING; do not finalize your own reconciliation from a preview. An unavailable preview has null totals, not zero. Every page binds the same revision; an explicit revision retrieves the older preserved statement after a replacement.
- `GET /v2/statement-notices[?cursor=...&limit=...]` discovers replacements reliably. Save notice_id and next_cursor; next_cursor remains the polling position even with has_more:false. Notifications are optional. No cursor means enumerate retained notices; an expired cursor means rescan and deduplicate. Credential rotation keeps the same lineage and notice history.

**Recommended loop:** consume webhooks for quick UI updates; fetch yesterday until FINAL; fetch all pages of that revision; verify totals/digest; reconcile public_ref, provider_finality and confirmed deposit C to your wallet. Save day/revision/digest. Poll notices daily and after reconnecting. On a replacement, verify the complete referenced revision and atomically **replace** the previous day's contribution; never append both versions or credit a wallet because a notice arrived. Duplicate notices are no-ops. If already on a newer revision, do not downgrade. A single-lineage statement excludes other credentials and manual/agent funding; it is not the whole tenant's float report.

**Money example — shared fixture:** five withdrawals of2,000 birr become terminal on the statement day: four confirmed with provider_finality FINALIZED, one cancelled. Requested amount for this finality cohort =10,000; confirmed =8,000; cancelled =2,000; counts5/4/1. The requests may have been created yesterday. Do not label10,000 as new requests created today. An exception credit with provider_finality NONE is included in confirmed amount but appears in a separately named provider-unfinalized count/amount; it is not proof that your wallet finalized.

**Correction example:** a2,000-birr exception in revision1 is NONE. Later provider proof leads to revision2 with FINALIZED. The old revision retains its content. Replace the row's classification; do not credit2,000 again. Provider reversal case status is excluded from the canonical statement row and arrives through its separate event/case.

**Zero activity:** a checked day with no entitled terminal transactions returns FINAL, row_count0, all count fields0, all ETB amount totals `"0.00"`, rows[] and a real digest. This differs from missing configuration or unavailable data.

**Verify the digest:** concatenate every page's rows in served order and form exactly `{schema_version,day,timezone,window,currency,revision,supersedes_revision,row_count,totals,rows}`. Apply UTF-8 [RFC8785 JSON canonicalization](https://www.rfc-editor.org/rfc/rfc8785), SHA-256 and lowercase hex; compare `sha256:<hex>`. Exclude generated_at, digest, state, closed, meta, correction_notice and pagination. Money is always an exact-scale string. Do not re-sort rows. Canonical JSON needs a conforming library; general-purpose sorted JSON is not sufficient for all numbers/Unicode.

The three reusable fixtures in `fixtures/` are also embedded as OpenAPI examples: `five-withdrawals-final-v2.json`, `zero-activity-final-v2.json`, and `customization-exception-final-v2.json`. Every total and digest is derived from the supplied rows. The certification suite requires client reproduction, revision replacement, and isolation checks.


---

<a id="src144-s011"></a>

## SRC144-S011 — 6A.1 Capture limits and retry behavior (CHG-0008)

Original source lines 94–99. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6A.1 Capture limits and retry behavior (CHG-0008)

The server persists a complete snapshot for your normalized feed query or daily statement. Pagination limits response size; they do not guarantee that every requested range fits the deployment's qualified capture limits. A known oversized feed query returns `VALIDATION_FAILED` with range-narrowing guidance. Transient capture contention or deadline failure returns `SERVICE_UNAVAILABLE`; honor `Retry-After`.

A daily statement stays CLOSING until the entire day is proven. A previous FINAL revision remains available while a correction is pending. The server never silently truncates a day or changes an existing snapshot. A later correction to an older transaction is discovered through statement revision notices, not by advancing a timestamp-only feed cursor. The v2 response shape and v1 checkout/callback contracts remain unchanged.


---

<a id="src144-s012"></a>

## SRC144-S012 — 7. Callbacks from you (if your model pushes events)

Original source lines 100–105. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Callbacks from you (if your model pushes events)

If your wallet API notifies asynchronously, you POST to your dedicated `/v1/callbacks/{integration}` ingress: signed raw body, timestamped, with your unique `provider_event_ref`. We deduplicate on that reference — replays are acknowledged and never reprocessed, so retry freely. What a 2xx from us *means* (financial finality vs delivery receipt) is fixed for your integration during certification and never ambiguous.

**If you emit reversals or revocations** (questionnaire Part 5.4): a `player_credit.reversed` event on a deposit we already confirmed, or a `withdrawal_hold.revoked` event on a hold we still rely on, must carry our reference (or your mapped reference), the exact amount and currency of the original, your reason code, and your event id. We validate the content against the original operation — a mismatch is quarantined and never applied. Neither event moves agent money automatically: a reversal opens a review case on our side (you will see `deposit.provider_reversal_reported` if subscribed); a revocation cancels a withdrawal that had not started paying, or routes one that had into a controlled review. Replays are acknowledged and ignored.


---

<a id="src144-s013"></a>

## SRC144-S013 — 8. Idempotency — the rules that keep money safe

Original source lines 106–113. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Idempotency — the rules that keep money safe

- `Idempotency-Key` is mandatory on session creation. Same key + same payload ⇒ original response replayed. Same key + different payload ⇒ rejected.
- `provider_intent_reference` is **permanently** unique per integration — it survives credential rotation and any cache expiry. One intent, one session, forever.
- Reconciliation endpoints are read-only: no idempotency key. The same statement revision always has the same digest; a later replacement has its own revision and digest.
- Money strings carry exactly the currency's minor-unit digits (`"1500.00"` for ETB); any other scale is rejected with `VALIDATION_FAILED` (`fields.amount = SCALE`).
- On *your* wallet API we require the mirror-image guarantees; the questionnaire captures exactly what your API provides, and our adapter compensates where it can. One thing we never do: treat a timeout as failure. If our call to you times out, we query status or retry with the same reference — never blind-retry with a new one.


---

<a id="src144-s014"></a>

## SRC144-S014 — 9. Errors

Original source lines 114–117. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Errors

All non-2xx responses use the problem envelope (OpenAPI `Problem`). Branch on `code`, never on `message`. `retryable: true` means backoff-and-retry is appropriate; `429` includes `Retry-After`. Keep `correlation_id` in your logs — it's how our support finds your request instantly.


---

<a id="src144-s015"></a>

## SRC144-S015 — 10. Going live

Original source lines 118–121. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Going live

Complete the sandbox certification suite (`03-CERTIFICATION-GUIDE.md`), return the capability questionnaire, register production callback URLs and webhook endpoints, receive production credentials, and run the joint controlled-transaction check with our team. Checklist form in the certification guide.


---

<a id="src144-s016"></a>

## SRC144-S016 — 11. Support

Original source lines 122–124. Mapping: document-level fallback. Review queue: E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Support

integrations@lalapay.example · include `correlation_id` and `public_ref` in every report. Sandbox is available 24/7; certification support is business hours EAT.
