---
doc_id: domains/17
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.5.0
---

# DOMAINS 17 — REALTIME + NOTIFICATIONS
## Server-side realtime synchronization and the notification pipeline

**Classification:** NORMATIVE. Normative owner of: the realtime event envelope, channel authorization, the reconnect/reconciliation protocol contract, and the notification pipeline (channels, preference hierarchy, delivery logging). Client behavior: `frontend/06`. Transport infra: `infrastructure/05`. Outbox source: `backend/05 §3`. Telegram channel: `domains/16`.
**Source requirements:** Spec §11A (all), §10.3, §11 (notifications), §37A.4; master prompt §26.

---

## 1. Purpose

Deliver UI synchronization and human alerts fast and safely under one non-negotiable rule: **realtime is never financial authority** (Spec §11A.3) — every event is a hint to re-fetch or a versioned projection, and every notification is informational.

## 2. Authority & flow (normative)

```text
Financial/state commit → outbox row (only source)
→ publisher (backend/05 §3) → realtime transport (Redis-backed broadcast)
→ tenant/agent-scoped private channel → client invalidation/re-fetch
Notifications: same outbox → notification builder job → channel dispatchers
               (in-app persist, push, Telegram) → delivery logs
```

No event is emitted from anywhere but the outbox pipeline; a UI update without a committed row is impossible by construction.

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

## 5. Delivery semantics contract (what clients must assume)

At-least-once (dedup on event_id), unordered (order via resource_version), lossy across disconnects (gaps possible) — therefore the reconnect protocol below is mandatory, and **any** decision-relevant render re-fetches authority (`frontend/06` implements; Spec §11A.5).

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

## 7. Notification pipeline

- **Builder** consumes outbox events per notification-worthy map; renders per-channel templates (localized; masked data; minimal PII — Telegram strictest, `domains/16 §5`).
- **Channels:** in-app (persisted rows + realtime nudge), browser/PWA push, Telegram, sound/vibration are *client-side renderings* of in-app/push (never separate server channels).
- **Preference hierarchy (normative):** SaaS floor (non-disablable classes) → tenant policy → user preference. **Critical in-app assignment notifications cannot be disabled** by tenant or user (Spec/master prompt §7.7); Telegram/push are user-optional per tenant policy (toggle: `domains/28 §3` key `telegram_notifications` — the critical in-app class stays non-disablable regardless of the key).
- **Delivery logs:** per attempt (channel, status, latency, error) — Telegram/push failures alert on rates but **never affect financial state** (Spec §11A.7).
- **Retry:** per-channel bounded retries (`backend/05 §5.5`); Telegram outage isolation via its queue (`backend/05 §4`).

## 8. Failure modes

Transport down: commits unaffected; clients fall back to Manual Refresh/poll (`frontend/06 §6` degraded mode); backlog drains with event_id dedup. Builder lag: in-app rows late, financial guards untouched. Push credential issues: channel-level alert, others unaffected.

## 9. Observability

Publish→deliver latency histograms, channel subscription counts/denials (S on denials), event volume by type, reconnect/sync call rates, notification delivery success per channel, non-disablable-class delivery audit.

## 10. Tests / acceptance criteria

`qa/10`+`qa/07`: channel-auth matrix incl. cross-tenant denial; envelope schema contract tests per event type; duplicate/out-of-order delivery client-contract fixtures; reconnect protocol correctness (gap injection ⇒ full recovery via /sync/state); preference-hierarchy matrix incl. non-disablable enforcement; payload-parity audit (generated: event payload fields ⊆ audience-fetchable fields). Acceptance: every event_type in the registry has envelope test + at least one consumer; /sync/state covers every scope the portal renders.

## 11. Dependencies / implementation notes

`backend/05`, `frontend/06/08`, `domains/13/16`, `infrastructure/05`, `security/04`. Implementation: one `EventPublisher` + per-channel `NotificationDispatcher`s; templates versioned; the notification-worthy map lives beside the event registry.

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
