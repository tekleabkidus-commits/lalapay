# Source guide — domains/22

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/22-SUPPORT-LOOKUP.md](../baseline-2.1.0/docs-engineering/domains/22-SUPPORT-LOOKUP.md). SHA-256: `395e4535ef700b0548bb01f096a81654f252a860ef41172e5b39c187734a6bb9`.

Primary planning allocation: [E14](../../engineering/E14/README.md). Consuming work packages: [E14.07](../../engineering/E14/E14.07/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U14.06](../../ui/U14/U14.06/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U14.08](../../ui/U14/U14.08/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U14.13](../../ui/U14/U14.13/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC060-S001: Document preamble and metadata](#src060-s001)
- [SRC060-S002: DOMAINS 22 — SUPPORT LOOKUP](#src060-s002)
- [SRC060-S003: The unified investigation surface: search, immutable timelines, sensitive gating, and the dispute posture](#src060-s003)
- [SRC060-S004: 1. Purpose](#src060-s004)
- [SRC060-S005: 2. Capability (normative)](#src060-s005)
- [SRC060-S006: 3. Sensitive gating](#src060-s006)
- [SRC060-S007: 4. Dispute posture (normative, V1-locked)](#src060-s007)
- [SRC060-S008: 5. Errors / Observability / Tests](#src060-s008)
- [SRC060-S009: 6. Dependencies](#src060-s009)

<a id="src060-s001"></a>

## SRC060-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/22
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src060-s002"></a>

## SRC060-S002 — DOMAINS 22 — SUPPORT LOOKUP

Original source lines 10–10. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 22 — SUPPORT LOOKUP

---

<a id="src060-s003"></a>

## SRC060-S003 — The unified investigation surface: search, immutable timelines, sensitive gating, and the dispute posture

Original source lines 11–17. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The unified investigation surface: search, immutable timelines, sensitive gating, and the dispute posture

**Classification:** NORMATIVE. Normative owner of the support-lookup capability and the V1 dispute posture. UI: `frontend/03` (Support Lookup page). Timeline source: `transaction_state_events` + linked records.
**Source requirements:** Spec §25 (all), §41 (no player dispute UI — locked), §12.13, §14.3, §16.15 player-facing rules; `database/02 §5.14`.

---


---

<a id="src060-s004"></a>

## SRC060-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give support/ops staff one place to answer "what happened with this payment?" — complete, chronological, immutable — without creating a parallel mutation surface or leaking sensitive data beyond need.


---

<a id="src060-s005"></a>

## SRC060-S005 — 2. Capability (normative)

Original source lines 22–27. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Capability (normative)

**Search:** by player-payment public ref (DP/WD/MD), player provider-id (via vault token exact-match — `database/02 §6`), agent ref; results tenant-scoped, uniform-404 beyond scope. FT, DWO and DWR references link to their dedicated transfer/debt pages only when the caller also holds `float_transfers.view` or `debt_writeoffs.view` respectively (`domains/30–31`). The lookup resolver applies this permission before returning even a masked hit, link, count or autocomplete suggestion; ordinary SUP defaults confer neither permission.
**Timeline view:** merged chronology per transaction: state events (with cause: AGENT/STAFF/SYSTEM/PROVIDER + actor where permitted), submission/claim records, snapshots (account shown, destination masked, reason snapshots with labels-at-time), provider-operation outcomes (coarse: attempted/succeeded/ambiguous — no raw payloads), notification deliveries, linked records (related manual deposit ↔ dead deposit, `domains/09 §7`; obligation links). Rendering is **read-only** — no action exists on this surface (mutations live on their owning pages with their own gates; lookup never becomes a side-door).
**Player-context view:** a player's transaction list within tenant (volume/pattern context for the case at hand).


---

<a id="src060-s006"></a>

## SRC060-S006 — 3. Sensitive gating

Original source lines 28–31. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Sensitive gating

Base `support_lookup.view`: masked everything. `support_lookup.view_sensitive`: unmask specific fields per need (full refs, destination, holder) — every reveal audited (`domains/21 §3`). A sensitive-lookup grant does not supply transfer/debt permissions or access to their private evidence. Provider payloads, staff internal notes on fraud cases, and cross-tenant anything are never on this surface (fraud workspace and SaaS analytics have their own gates).


---

<a id="src060-s007"></a>

## SRC060-S007 — 4. Dispute posture (normative, V1-locked)

Original source lines 32–35. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Dispute posture (normative, V1-locked)

No player-facing dispute UI exists (Spec §41): disputes arrive through the tenant's own support channels; staff investigate here; resolution uses the existing governed mechanisms only — manual deposit (late payment), resolve-on-behalf, frozen-review exits, risk/reversal processes, or the dedicated governed debt/transfer-correction pages where separately authorized. This surface therefore needs a **case-note affordance**: free-text investigation notes attached to a lookup subject (append-only, audited, staff-visible) so multi-touch support work has continuity — interpretation fixed here as the minimal V1 addition that keeps dispute handling out of ad-hoc tools without building a ticketing system.


---

<a id="src060-s008"></a>

## SRC060-S008 — 5. Errors / Observability / Tests

Original source lines 36–39. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Errors / Observability / Tests

Standard catalog; metrics: lookup volume, reveal rates per staff (feeds S14-class analytics), note volume. Tests: search scoping fuzz; timeline completeness on golden journeys (every §2 element present for seeded fixtures); read-only assertion (no mutation route on the surface — route audit); reveal audit emission; note append-only property. Acceptance: a seeded messy case (expired→manual recovery with supersede + a frozen withdrawal resolved PAID) renders a complete, self-explanatory timeline.


---

<a id="src060-s009"></a>

## SRC060-S009 — 6. Dependencies

Original source lines 40–42. Mapping: document-level fallback. Review queue: E14.07, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dependencies

`database/02 §5.14/§6`, `domains/07/09/10/11/21`, `security/03/04`, `frontend/03`.
