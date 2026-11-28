---
doc_id: domains/22
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# DOMAINS 22 — SUPPORT LOOKUP
## The unified investigation surface: search, immutable timelines, sensitive gating, and the dispute posture

**Classification:** NORMATIVE. Normative owner of the support-lookup capability and the V1 dispute posture. UI: `frontend/03` (Support Lookup page). Timeline source: `transaction_state_events` + linked records.
**Source requirements:** Spec §25 (all), §41 (no player dispute UI — locked), §12.13, §14.3, §16.15 player-facing rules; `database/02 §5.14`.

---

## 1. Purpose

Give support/ops staff one place to answer "what happened with this payment?" — complete, chronological, immutable — without creating a parallel mutation surface or leaking sensitive data beyond need.

## 2. Capability (normative)

**Search:** by player-payment public ref (DP/WD/MD), player provider-id (via vault token exact-match — `database/02 §6`), agent ref; results tenant-scoped, uniform-404 beyond scope. FT, DWO and DWR references link to their dedicated transfer/debt pages only when the caller also holds `float_transfers.view` or `debt_writeoffs.view` respectively (`domains/30–31`). The lookup resolver applies this permission before returning even a masked hit, link, count or autocomplete suggestion; ordinary SUP defaults confer neither permission.
**Timeline view:** merged chronology per transaction: state events (with cause: AGENT/STAFF/SYSTEM/PROVIDER + actor where permitted), submission/claim records, snapshots (account shown, destination masked, reason snapshots with labels-at-time), provider-operation outcomes (coarse: attempted/succeeded/ambiguous — no raw payloads), notification deliveries, linked records (related manual deposit ↔ dead deposit, `domains/09 §7`; obligation links). Rendering is **read-only** — no action exists on this surface (mutations live on their owning pages with their own gates; lookup never becomes a side-door).
**Player-context view:** a player's transaction list within tenant (volume/pattern context for the case at hand).

## 3. Sensitive gating

Base `support_lookup.view`: masked everything. `support_lookup.view_sensitive`: unmask specific fields per need (full refs, destination, holder) — every reveal audited (`domains/21 §3`). A sensitive-lookup grant does not supply transfer/debt permissions or access to their private evidence. Provider payloads, staff internal notes on fraud cases, and cross-tenant anything are never on this surface (fraud workspace and SaaS analytics have their own gates).

## 4. Dispute posture (normative, V1-locked)

No player-facing dispute UI exists (Spec §41): disputes arrive through the tenant's own support channels; staff investigate here; resolution uses the existing governed mechanisms only — manual deposit (late payment), resolve-on-behalf, frozen-review exits, risk/reversal processes, or the dedicated governed debt/transfer-correction pages where separately authorized. This surface therefore needs a **case-note affordance**: free-text investigation notes attached to a lookup subject (append-only, audited, staff-visible) so multi-touch support work has continuity — interpretation fixed here as the minimal V1 addition that keeps dispute handling out of ad-hoc tools without building a ticketing system.

## 5. Errors / Observability / Tests

Standard catalog; metrics: lookup volume, reveal rates per staff (feeds S14-class analytics), note volume. Tests: search scoping fuzz; timeline completeness on golden journeys (every §2 element present for seeded fixtures); read-only assertion (no mutation route on the surface — route audit); reveal audit emission; note append-only property. Acceptance: a seeded messy case (expired→manual recovery with supersede + a frozen withdrawal resolved PAID) renders a complete, self-explanatory timeline.

## 6. Dependencies

`database/02 §5.14/§6`, `domains/07/09/10/11/21`, `security/03/04`, `frontend/03`.
