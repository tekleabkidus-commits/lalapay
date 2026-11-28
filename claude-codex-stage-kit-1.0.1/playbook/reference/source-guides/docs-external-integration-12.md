# Source guide — docs-external/integration/12

Baseline version: **2.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/12-SANDBOX-GUIDE.md](../baseline-2.1.0/docs-external/integration/12-SANDBOX-GUIDE.md). SHA-256: `aa34f20e2778b2cb00d33fa5e7607b71764e97ab9e019e6044d396b5597460ba`.

Primary planning allocation: [E17](../../engineering/E17/README.md). Consuming work packages: [E17.03](../../engineering/E17/E17.03/README.md), [U17.02](../../ui/U17/U17.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC147-S001: Document preamble and metadata](#src147-s001)
- [SRC147-S002: Lala Pay — Sandbox Guide](#src147-s002)
- [SRC147-S003: Test data, fault triggers, and how to drive every certification scenario yourself](#src147-s003)
- [SRC147-S004: 1. Sandbox basics](#src147-s004)
- [SRC147-S005: 2. Test players](#src147-s005)
- [SRC147-S006: 3. Fault triggers — the amount convention](#src147-s006)
- [SRC147-S007: 4. Driving the scripted player and agent](#src147-s007)
- [SRC147-S008: 5. Testing your callback ingress (callback-model integrations)](#src147-s008)
- [SRC147-S009: 6. Webhook testing toward you](#src147-s009)
- [SRC147-S010: 7. Secret rotation drill (A3)](#src147-s010)
- [SRC147-S011: 8. Rate-limit sandbox (G1)](#src147-s011)
- [SRC147-S012: 9. Mapping to certification](#src147-s012)
- [SRC147-S013: 10. Reconciliation v2 scenario controls (required sandbox build)](#src147-s013)

<a id="src147-s001"></a>

## SRC147-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/integration/12
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src147-s002"></a>

## SRC147-S002 — Lala Pay — Sandbox Guide

Original source lines 10–10. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Sandbox Guide

---

<a id="src147-s003"></a>

## SRC147-S003 — Test data, fault triggers, and how to drive every certification scenario yourself

Original source lines 11–17. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Test data, fault triggers, and how to drive every certification scenario yourself

**Audience:** partner engineers. **Companion:** `03-CERTIFICATION-GUIDE.md` (this guide tells you how to *trigger* each of its scenarios on demand).
**Internal note (Lala Pay):** this document is the **normative contract for the sandbox build** — the E5 FakeProvider/sandbox implementation and `qa/08` harness must realize exactly these triggers; changes flow through this doc and the certification guide together.

---


---

<a id="src147-s004"></a>

## SRC147-S004 — 1. Sandbox basics

Original source lines 18–24. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Sandbox basics

- Base URL and credentials per your onboarding email; sandbox credentials never work in production and vice versa.
- Money is simulated; no real rails are touched. Amount limits mirror production defaults.
- **Data reset:** your integration's sandbox data can be reset from the partner portal (or by request); resets clear transactions/sessions but keep credentials and configuration. Nightly automatic cleanup removes transactions older than 14 days.
- Everything is inspectable: request/response logs by `correlation_id` are visible in your sandbox portal for 14 days.


---

<a id="src147-s005"></a>

## SRC147-S005 — 2. Test players

Original source lines 25–36. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Test players

Deterministic player IDs control lookup behavior on your simulated wallet (when testing against our hosted wallet simulator; if we integrate *your* sandbox wallet, your own test players apply and these IDs are unused):

| Player ID | Behavior |
|---|---|
| `SBX-PLAYER-OK` | exists; lookups succeed |
| `SBX-PLAYER-NONE` | not found (drives scenario B2) |
| `SBX-PLAYER-SLOW` | lookup responds after 8s (latency handling) |

Any other `SBX-PLAYER-*` ID exists with default behavior — use distinct IDs per test run for clean logs.


---

<a id="src147-s006"></a>

## SRC147-S006 — 3. Fault triggers — the amount convention

Original source lines 37–56. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Fault triggers — the amount convention

Faults are triggered by the **decimal cents of the transaction amount**. Whole-birr amounts (`.00`) behave normally; the cents select the scripted behavior of the *simulated* counterpart (agent/provider side), so you can drive every path from session creation alone:

| Amount ends | Simulated behavior | Certifies |
|---|---|---|
| `.00` | happy path: agent confirms exact amount promptly | C1 / D1 |
| `.11` | customized deposit: agent confirms **half** the requested amount | C2 |
| `.22` | agent reports payment not found | C3 |
| `.33` | player never pays; session runs to expiry (expiry shortened to 2 min in sandbox) | C5 / B6 |
| `.41` | wallet credit/finalize call **times out once**, then succeeds on retry/status | C6 / D3 / F1 |
| `.42` | wallet call returns **5xx twice**, then succeeds | C7 |
| `.51` | withdrawal: hold fails | D4 |
| `.52` | withdrawal: cancellation path exercised before payout | D2 |
| `.61` | our webhook to you is **delivered twice** | E1 |
| `.62` | two webhooks delivered **out of order** (later state first) | E2 |
| `.71` | duplicate external transaction ID is attempted by the scripted player | C4 |

Combine freely across separate sessions; triggers are per-transaction and don't leak.


---

<a id="src147-s007"></a>

## SRC147-S007 — 4. Driving the scripted player and agent

Original source lines 57–62. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Driving the scripted player and agent

For deposits, the scripted player automatically "pays" and submits a synthetic external transaction ID ~20 seconds after session consumption (except `.33`). The submitted ID appears in your session state (`GET /v1/checkout-sessions/{token_ref}`) so you can assert on it. For duplicate-ID tests (`.71`), the same ID is submitted on a second session — create both sessions within 10 minutes.

For withdrawals, the scripted agent claims payout ~20 seconds after processing begins, with a synthetic payout reference, then the finalize call fires toward the wallet (subject to your `.41/.42` triggers).


---

<a id="src147-s008"></a>

## SRC147-S008 — 5. Testing your callback ingress (callback-model integrations)

Original source lines 63–66. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Testing your callback ingress (callback-model integrations)

From the sandbox portal (or the trigger endpoint documented there) you can make Lala Pay's simulator **send your integration's ingress a scripted event**: choose event type, transaction, and one of — normal · duplicate (same `provider_event_ref` twice, drives E3) · bad signature (E4) · stale timestamp. For E5 (ack-semantics crash drill), the portal's "ack-recovery drill" replays the finality event after a simulated processing crash so you can observe single-effect convergence.


---

<a id="src147-s009"></a>

## SRC147-S009 — 6. Webhook testing toward you

Original source lines 67–70. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Webhook testing toward you

Register any HTTPS endpoint (tunneling tools are fine in sandbox). The portal shows every delivery attempt, signature inputs, and lets you **redeliver** any event manually — the redelivered event carries the same `event_id`, which is exactly how you prove your dedup (E1).


---

<a id="src147-s010"></a>

## SRC147-S010 — 7. Secret rotation drill (A3)

Original source lines 71–74. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Secret rotation drill (A3)

The portal's "rotate sandbox secret" issues a new secret with a 15-minute overlap window during which both verify. Run traffic through the window to certify zero-downtime rotation.


---

<a id="src147-s011"></a>

## SRC147-S011 — 8. Rate-limit sandbox (G1)

Original source lines 75–78. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Rate-limit sandbox (G1)

Sandbox rate ceilings are deliberately low (documented in the portal) so you can hit 429 cheaply and verify your `Retry-After` handling without load tooling.


---

<a id="src147-s012"></a>

## SRC147-S012 — 9. Mapping to certification

Original source lines 79–82. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Mapping to certification

The original session/payment scenarios map to triggers above; reconciliation E6 uses §10 below; the certification session simply executes them jointly with evidence capture. If you can run §3's table green by yourself, certification is a formality.


---

<a id="src147-s013"></a>

## SRC147-S013 — 10. Reconciliation v2 scenario controls (required sandbox build)

Original source lines 83–98. Mapping: document-level fallback. Review queue: E17.03, U17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Reconciliation v2 scenario controls (required sandbox build)

The authenticated sandbox portal must offer scoped scenario controls, with scenario ID and correlation log export. They are unavailable in production; no amount convention is overloaded for these multi-transaction scenarios.

| Control | Deterministic setup / expected observation |
|---|---|
| Seed shared statement fixtures | Load the three fixture histories in `fixtures/` into a dedicated lineage; five withdrawals, zero day, customized deposit plus exception. Preserve stated dates/amounts and exact expected totals. |
| Hold financial writer / release commit / release abort | Pause after admitted terminal work before commit across the configured day boundary; client sees CLOSING until drain/capture succeeds. Show gate/capture IDs in sandbox logs. |
| Delay checkpoint capture / fail capture | Keep a day CLOSING with safe reason; resume publishes one complete revision, no false zeros. |
| Multiple short statements beyond G | Writer remains active longer than the operational target without an individually slow/idle statement; closure still waits or reports CLOSING. |
| Reconfirm exception after publication | Seed provider_finality NONE, publish revision1, then prove FINALIZED and publish revision2 + durable notice. Old rows/digest remain retrievable. |
| Publish while client pages / replay notice | Revision-bound pages remain stable; replay does not double count. Polling cursor from an earlier empty page discovers new notice. |
| Expire feed snapshot | Cursor fails with VALIDATION_FAILED and safe restart guidance; no partial automatic restart. |
| Historical timezone / isolation | Change settings under the historical-window policy; old windows unchanged. Try another lineage/tenant cursor; fail uniformly. |

Fault controls implement the writer/capture lifecycle; they may not merely mock the HTTP state while bypassing the financial transaction. Their existence and outcomes must be verified during certification, not inferred from these specifications.
