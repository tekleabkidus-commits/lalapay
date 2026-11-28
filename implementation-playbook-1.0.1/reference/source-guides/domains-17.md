# Source guide — domains/17

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md](../baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md). SHA-256: `187586f5814bfcae74a9328ecfaea733248618021d446236c55ffa2d3137139c`.

Primary planning allocation: [E11](../../engineering/E11/README.md). Consuming work packages: [E8.09](../../engineering/E08/E8.09/README.md), [E9.05](../../engineering/E09/E9.05/README.md), [E11.01](../../engineering/E11/E11.01/README.md), [E11.02](../../engineering/E11/E11.02/README.md), [E11.03](../../engineering/E11/E11.03/README.md), [E11.04](../../engineering/E11/E11.04/README.md), [E11.06](../../engineering/E11/E11.06/README.md), [E11.07](../../engineering/E11/E11.07/README.md), [E13.05](../../engineering/E13/E13.05/README.md), [U11.01](../../ui/U11/U11.01/README.md), [U11.02](../../ui/U11/U11.02/README.md), [U11.03](../../ui/U11/U11.03/README.md), [U11.04](../../ui/U11/U11.04/README.md), [U11.05](../../ui/U11/U11.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC055-S001: Document preamble and metadata](#src055-s001)
- [SRC055-S002: DOMAINS 17 — REALTIME + NOTIFICATIONS](#src055-s002)
- [SRC055-S003: Server-side realtime synchronization and the notification pipeline](#src055-s003)
- [SRC055-S004: 1. Purpose](#src055-s004)
- [SRC055-S005: 2. Authority & flow (normative)](#src055-s005)
- [SRC055-S006: 3. Event envelope (normative)](#src055-s006)
- [SRC055-S007: 4. Channels & authorization (normative)](#src055-s007)
- [SRC055-S008: 5. Delivery semantics contract (what clients must assume)](#src055-s008)
- [SRC055-S009: 6. Reconnect / reconciliation protocol (normative contract)](#src055-s009)
- [SRC055-S010: 7. Notification pipeline](#src055-s010)
- [SRC055-S011: 8. Failure modes](#src055-s011)
- [SRC055-S012: 9. Observability](#src055-s012)
- [SRC055-S013: 10. Tests / acceptance criteria](#src055-s013)
- [SRC055-S014: 11. Dependencies / implementation notes](#src055-s014)
- [SRC055-S015: 12. Release 2.0 event registry and audience rules](#src055-s015)

<a id="src055-s001"></a>

## SRC055-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/17
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.5.0
---


---

<a id="src055-s002"></a>

## SRC055-S002 — DOMAINS 17 — REALTIME + NOTIFICATIONS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 17 — REALTIME + NOTIFICATIONS

---

<a id="src055-s003"></a>

## SRC055-S003 — Server-side realtime synchronization and the notification pipeline

Original source lines 11–17. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Server-side realtime synchronization and the notification pipeline

**Classification:** NORMATIVE. Normative owner of: the realtime event envelope, channel authorization, the reconnect/reconciliation protocol contract, and the notification pipeline (channels, preference hierarchy, delivery logging). Client behavior: `frontend/06`. Transport infra: `infrastructure/05`. Outbox source: `backend/05 §3`. Telegram channel: `domains/16`.
**Source requirements:** Spec §11A (all), §10.3, §11 (notifications), §37A.4; master prompt §26.

---


---

<a id="src055-s004"></a>

## SRC055-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Deliver UI synchronization and human alerts fast and safely under one non-negotiable rule: **realtime is never financial authority** (Spec §11A.3) — every event is a hint to re-fetch or a versioned projection, and every notification is informational.


---

<a id="src055-s005"></a>

## SRC055-S005 — 2. Authority & flow (normative)

Original source lines 22–33. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Authority & flow (normative)

```text
Financial/state commit → outbox row (only source)
→ publisher (backend/05 §3) → realtime transport (Redis-backed broadcast)
→ tenant/agent-scoped private channel → client invalidation/re-fetch
Notifications: same outbox → notification builder job → channel dispatchers
               (in-app persist, push, Telegram) → delivery logs
```

No event is emitted from anywhere but the outbox pipeline; a UI update without a committed row is impossible by construction.


---

<a id="src055-s006"></a>

## SRC055-S006 — 3. Event envelope (normative)

Original source lines 34–52. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Event envelope (normative)

```json
{
  "event_id": "uuid",            // dedup key (at-least-once transport)
  "event_type": "withdrawal.payout_claimed",
  "schema_version": 1,
  "tenant_id": 42,
  "resource_type": "WITHDRAWAL",
  "resource_id_ref": "WD-…",     // public reference, never numeric PK
  "resource_version": 17,
  "occurred_at": "…",
  "payload": { /* minimal projection; masked fields only; no amounts unless
                 the channel's audience is entitled (agent's own resources) */ }
}
```

Rules: minimal payload (clients re-fetch for detail); `schema_version` bumps follow TOLERATE-before-ENABLE (`database/11 §7` spirit); event_type registry is the Kernel constant (`backend/03 §7`) — registry additions from the audit corrections: `withdrawal.exception_review_entered`, `withdrawal.exception_resolved` (staff + tenant-webhook classes; R3-002); additions from release 1.5.0 (CHG-0005): `tenant.feature_changed` (staff realtime + Health + agent-portal banner for agent-facing keys, `domains/28 §6`), `deposit.provider_reversal_reported` (staff realtime + tenant-webhook class, `domains/25 §4.2`), `withdrawal.cancelled` gains payload field `cancel_origin ∈ {PLAYER, AGENT, STAFF, SYSTEM}` (`domains/27 §7`; wire form in `api/07 §7`), `funding_request.submitted | .under_review | .approved | .rejected | .executed | .withdrawn` (agent channel + staff finance queue, `domains/29 §7`), `emergency_control.changed` payload gains `scope_kind` (`domains/23 §4`); payloads never contain data the *channel audience* couldn't fetch via API (authorization parity rule — the channel is scoped, but parity is still enforced at build time).


---

<a id="src055-s007"></a>

## SRC055-S007 — 4. Channels & authorization (normative)

Original source lines 53–65. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Channels & authorization (normative)

```text
private-tenant.{tenant}.agent.{agent}     agent's own resources + presence acks
private-tenant.{tenant}.staff             backoffice operational stream (perm-filtered
                                          event families at subscription and each delivery)
private-tenant.{tenant}.staff.health      health/alert stream
private-saas.health                       SaaS platform stream (SaaS realm)
presence-tenant.{tenant}.agents           presence fan-in channel (domains/13)
```

Authorization callback verifies: session realm, subscriber tenant == channel tenant (hard fail + S-event on mismatch — `security/04 §3.7`), agent id match for agent channels, staff permission families for staff channels, revalidated per event at delivery (including revocation/deny/boundary changes). Subscription alone never authorizes all future payloads. Iframe clients get **no broadcast channel** in V1 — checkout state uses polling/refresh on the session API (simpler auth surface; sufficient cadence; interpretation fixed here, revisit only with a session-scoped channel design).


---

<a id="src055-s008"></a>

## SRC055-S008 — 5. Delivery semantics contract (what clients must assume)

Original source lines 66–69. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Delivery semantics contract (what clients must assume)

At-least-once (dedup on event_id), unordered (order via resource_version), lossy across disconnects (gaps possible) — therefore the reconnect protocol below is mandatory, and **any** decision-relevant render re-fetches authority (`frontend/06` implements; Spec §11A.5).


---

<a id="src055-s009"></a>

## SRC055-S009 — 6. Reconnect / reconciliation protocol (normative contract)

Original source lines 70–83. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Reconnect / reconciliation protocol (normative contract)

```text
On (re)connect: client calls GET /sync/state?since=<last_event_at>&scope=…
Server returns: current resource_versions for the subscriber's live scope
                (assigned deposits/withdrawals, float numbers' version,
                 lifecycle, counters) + server_time
Client: diffs versions → re-fetches stale resources → resumes stream
Manual Refresh (frontend/06 §4) calls the same endpoint — one reconciliation
mechanism, two triggers (Spec §11A manual-refresh-as-reconciliation).
```

`/sync/state` is rate-limited per session and cheap by design (version projection query, no heavy joins).


---

<a id="src055-s010"></a>

## SRC055-S010 — 7. Notification pipeline

Original source lines 84–91. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Notification pipeline

- **Builder** consumes outbox events per notification-worthy map; renders per-channel templates (localized; masked data; minimal PII — Telegram strictest, `domains/16 §5`).
- **Channels:** in-app (persisted rows + realtime nudge), browser/PWA push, Telegram, sound/vibration are *client-side renderings* of in-app/push (never separate server channels).
- **Preference hierarchy (normative):** SaaS floor (non-disablable classes) → tenant policy → user preference. **Critical in-app assignment notifications cannot be disabled** by tenant or user (Spec/master prompt §7.7); Telegram/push are user-optional per tenant policy (toggle: `domains/28 §3` key `telegram_notifications` — the critical in-app class stays non-disablable regardless of the key).
- **Delivery logs:** per attempt (channel, status, latency, error) — Telegram/push failures alert on rates but **never affect financial state** (Spec §11A.7).
- **Retry:** per-channel bounded retries (`backend/05 §5.5`); Telegram outage isolation via its queue (`backend/05 §4`).


---

<a id="src055-s011"></a>

## SRC055-S011 — 8. Failure modes

Original source lines 92–95. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Failure modes

Transport down: commits unaffected; clients fall back to Manual Refresh/poll (`frontend/06 §6` degraded mode); backlog drains with event_id dedup. Builder lag: in-app rows late, financial guards untouched. Push credential issues: channel-level alert, others unaffected.


---

<a id="src055-s012"></a>

## SRC055-S012 — 9. Observability

Original source lines 96–99. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Observability

Publish→deliver latency histograms, channel subscription counts/denials (S on denials), event volume by type, reconnect/sync call rates, notification delivery success per channel, non-disablable-class delivery audit.


---

<a id="src055-s013"></a>

## SRC055-S013 — 10. Tests / acceptance criteria

Original source lines 100–103. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Tests / acceptance criteria

`qa/10`+`qa/07`: channel-auth matrix incl. cross-tenant denial; envelope schema contract tests per event type; duplicate/out-of-order delivery client-contract fixtures; reconnect protocol correctness (gap injection ⇒ full recovery via /sync/state); preference-hierarchy matrix incl. non-disablable enforcement; payload-parity audit (generated: event payload fields ⊆ audience-fetchable fields). Acceptance: every event_type in the registry has envelope test + at least one consumer; /sync/state covers every scope the portal renders.


---

<a id="src055-s014"></a>

## SRC055-S014 — 11. Dependencies / implementation notes

Original source lines 104–107. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Dependencies / implementation notes

`backend/05`, `frontend/06/08`, `domains/13/16`, `infrastructure/05`, `security/04`. Implementation: one `EventPublisher` + per-channel `NotificationDispatcher`s; templates versioned; the notification-worthy map lives beside the event registry.


---

<a id="src055-s015"></a>

## SRC055-S015 — 12. Release 2.0 event registry and audience rules

Original source lines 108–124. Mapping: document-level fallback. Review queue: E8.09, E9.05, E11.01, E11.02, E11.03, E11.04, E11.06, E11.07, E13.05, U11.01, U11.02, U11.03, U11.04, U11.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Release 2.0 event registry and audience rules

| Event | Resource | Entitled audience / effect |
|---|---|---|
| `debt_write_off.case_changed` | DEBT_WRITE_OFF_CASE | staff with debt_writeoffs.view; invalidate case, never a balance update |
| `pending_reversal.written_off` | PENDING_REVERSAL | authorized staff + owning agent safe obligation-status projection; no false recovered/paid label |
| `debt_write_off.recovery_recorded` | DEBT_WRITE_OFF_RECOVERY | staff with debt_writeoffs.view; external receipt evidence, no agent float change |
| `debt_write_off.recovery_disputed` | DEBT_WRITE_OFF_RECOVERY | authorized finance/risk queue; immutable receipt dispute annotation |
| `debt_policy.changed` | DEBT_POLICY | authorized policy staff and health coverage; no loss bearer details to agents |
| `float_transfer.posted` | FLOAT_TRANSFER | source/destination own projections and staff float_transfers.view; each agent gets only their own resulting balance and permitted labels |
| `float_transfer.case_changed` | FLOAT_TRANSFER | creator/correction staff, permitted recipient history where posted; no financial effect implied |
| `transfer_policy.changed` | TRANSFER_POLICY | eligible parent policy/limit invalidation; no hidden child obligations exposed |
| `statement.revised` | STATEMENT | authorized tenant finance or credential-lineage subscribers only; wakeup to durable revision notice, revision is resource_version |

These supplement §3 and are the canonical wire event names; owners must not invent a parallel `debt_writeoff.*` or per-transition `float_transfer.*` event enum. Lifecycle `case_changed` payloads carry a typed `transition`, prior/current state and resource version, with safe projection only. Recovery and policy changes use their dedicated rows above. Write them to the outbox in the same commit as the fact. Flow25 also emits existing `agent.float_changed` for both affected accounts after all in-commit Flow23 recovery, so notifications display actual post-recovery balances. Party projections differ; never broadcast both balances into each agent's channel. A shared staff channel must enforce delivery-time per-event permission filtering, not assume every subscriber may view every case. No transfer/debt details go to public provider webhooks.

`statement.revised` uses schema_version2 and a STATEMENT resource shape distinct from deposit/withdrawal webhook payloads; it is optional notification only. `api/02` v2 durable notice polling is sufficient for reconciliation if notifications are disabled or lost. A notice consumer replaces its day revision and deduplicates notice_id; it must never credit/debit money again because a statement changed. Phase rollout tolerates new event types before enabling producers.
