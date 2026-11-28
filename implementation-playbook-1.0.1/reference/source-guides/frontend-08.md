# Source guide — frontend/08

Baseline version: **1.2.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md](../baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md). SHA-256: `bd7b9d3ff37c8d349ca039c741aff17b532d92c564a57b3ad40c558e5d80f11a`.

Primary planning allocation: [U0](../../ui/U00/README.md). Consuming work packages: [E2.04](../../engineering/E02/E2.04/README.md), [E9.05](../../engineering/E09/E9.05/README.md), [E11.03](../../engineering/E11/E11.03/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U0.02](../../ui/U00/U0.02/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U0.04](../../ui/U00/U0.04/README.md), [U1.01](../../ui/U01/U1.01/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U2.02](../../ui/U02/U2.02/README.md), [U8.06](../../ui/U08/U8.06/README.md), [U11.01](../../ui/U11/U11.01/README.md), [U11.02](../../ui/U11/U11.02/README.md), [U11.03](../../ui/U11/U11.03/README.md), [U11.04](../../ui/U11/U11.04/README.md), [U11.05](../../ui/U11/U11.05/README.md), [U13.05](../../ui/U13/U13.05/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U16.01](../../ui/U16/U16.01/README.md), [U16.02](../../ui/U16/U16.02/README.md), [U16.03](../../ui/U16/U16.03/README.md), [U16.04](../../ui/U16/U16.04/README.md), [U16.05](../../ui/U16/U16.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC077-S001: Document preamble and metadata](#src077-s001)
- [SRC077-S002: FRONTEND 08 — FRONTEND STATE MANAGEMENT](#src077-s002)
- [SRC077-S003: State taxonomy, server-state discipline, version plumbing, and the idempotency-key lifecycle](#src077-s003)
- [SRC077-S004: 1. Purpose](#src077-s004)
- [SRC077-S005: 2. State taxonomy (normative)](#src077-s005)
- [SRC077-S006: 3. Server-state cache rules](#src077-s006)
- [SRC077-S007: 4. Version plumbing (normative)](#src077-s007)
- [SRC077-S008: 5. Idempotency-key lifecycle (normative)](#src077-s008)
- [SRC077-S009: 6. Mutation UX states](#src077-s009)
- [SRC077-S010: 7. Persistence & hygiene](#src077-s010)
- [SRC077-S011: 8. Tests / acceptance criteria](#src077-s011)
- [SRC077-S012: 9. Dependencies / implementation notes](#src077-s012)
- [SRC077-S013: 10. Immutable artifact and financial-preview caches (CHG-0007)](#src077-s013)

<a id="src077-s001"></a>

## SRC077-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/08
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---


---

<a id="src077-s002"></a>

## SRC077-S002 — FRONTEND 08 — FRONTEND STATE MANAGEMENT

Original source lines 10–10. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 08 — FRONTEND STATE MANAGEMENT

---

<a id="src077-s003"></a>

## SRC077-S003 — State taxonomy, server-state discipline, version plumbing, and the idempotency-key lifecycle

Original source lines 11–17. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## State taxonomy, server-state discipline, version plumbing, and the idempotency-key lifecycle

**Classification:** NORMATIVE. Normative owner of client state rules across all four apps. Realtime integration: `frontend/06 §3`. Security constraints on storage: `frontend/09`.
**Source requirements:** Spec §29.4, §11A.3–11A.5, §30.9–30.10; master prompt §7.12; `api/08–09`.

---


---

<a id="src077-s004"></a>

## SRC077-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Classify every piece of client state, fix who owns it and how long it lives, and make the two failure-prone plumbing concerns — versions and idempotency keys — mechanical rather than per-feature improvisation.


---

<a id="src077-s005"></a>

## SRC077-S005 — 2. State taxonomy (normative)

Original source lines 22–34. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. State taxonomy (normative)

| Class | Examples | Owner/store | Rules |
|---|---|---|---|
| **Server state** | transactions, float numbers, accounts, reasons, ranks | server-state cache (query library) keyed by resource | never mutated locally; changes only via invalidate→re-fetch; TTL+event-driven; **the only source for decision-relevant renders** |
| **Local UI state** | open drawers, table filters, tabs | component/app store | free-form; never derived financial meaning |
| **Session state** | identity, permissions snapshot, tenant branding | app bootstrap cache | refreshed on auth events; permission snapshot is render-hinting only — server enforces (`frontend/01 §5`) |
| **Realtime state** | connection status, last-sync ts, pending invalidations | realtime-client | per `frontend/06 §2` |
| **Cached reference data** | methods, reason lists (+versions), labels | server-state cache, longer TTL | version-bearing; 409s force refresh (`domains/11 §6`) |
| **Form drafts** | manual-deposit wizard, config editors | in-memory (+ optional sessionStorage for non-sensitive fields only) | sensitive fields (refs, identifiers) never persisted; cleared on submit/expiry; drafts are inputs, never displayed as truth |

**Prohibitions:** no financial state duplicated into mutable client stores; no localStorage for anything sensitive (`frontend/09`); no client-derived amounts/eligibility (Spec §29.4 list) — display math via shared decimal utils only.


---

<a id="src077-s006"></a>

## SRC077-S006 — 3. Server-state cache rules

Original source lines 35–38. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Server-state cache rules

Normalized per-resource entries carrying `{data, resource_version, fetched_at}`; list queries store id+version projections referencing entries (one truth per resource across all views); invalidation by (resource_type, ref) from realtime or from any 409; background refetch on window focus for critical scopes; optimistic updates **prohibited for financial mutations** (server round-trip is the truth; UI shows in-flight state instead) — allowed only for trivial UI-preference writes.


---

<a id="src077-s007"></a>

## SRC077-S007 — 4. Version plumbing (normative)

Original source lines 39–42. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Version plumbing (normative)

Every fetched resource exposes its versions; every mutation component reads them from the cache entry **at submit time** (not from mount-time props — stale-prop hazard); the api-client attaches them to the request DTO; on 409 the client auto-invalidates from the error envelope's `resource_version` and re-renders — the user re-confirms against fresh state (never auto-resubmit; `domains/11 §6.6` generalized to all versioned actions).


---

<a id="src077-s008"></a>

## SRC077-S008 — 5. Idempotency-key lifecycle (normative)

Original source lines 43–54. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Idempotency-key lifecycle (normative)

```text
User intent begins (opens confirm dialog / starts wizard final step)
→ mint key (uuid) bound to that intent instance
Retry of the SAME intent (network error, MFA step-up replay) → SAME key
User cancels/edits inputs → intent ends → next attempt = NEW key
Success/definitive rejection → key retired
```

Implementation: `useIntent()` hook owns mint/retire; the api-client requires a key on mutation endpoints flagged mandatory (`api/08 §3`) — omitting it is a type error. MFA `MFA_REAUTH_REQUIRED` replays through the same intent (key preserved), matching `api/09 §3.3`.


---

<a id="src077-s009"></a>

## SRC077-S009 — 6. Mutation UX states

Original source lines 55–58. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Mutation UX states

Every financial mutation renders: idle → confirming (dangerous-action dialog where classed) → in-flight (button locked, spinner, no duplicate submits — key protects anyway; UI prevents anxiety-clicks) → terminal (success invalidates affected scopes; failure maps catalog code to inline guidance). In-flight across navigation: intents survive route changes within the session; abandoned in-flight resolves via cache invalidation when the event lands.


---

<a id="src077-s010"></a>

## SRC077-S010 — 7. Persistence & hygiene

Original source lines 59–62. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Persistence & hygiene

On logout/session-expiry: purge all caches, drafts, keys. On tenant-branding/user switch (SaaS impersonation): full cache namespace reset (tenant-keyed cache namespaces prevent bleed — mirror of `security/04 §3.6` client-side). Memory bounds: LRU caps per store; list virtualization pairs with windowed cache retention.


---

<a id="src077-s011"></a>

## SRC077-S011 — 8. Tests / acceptance criteria

Original source lines 63–66. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Tests / acceptance criteria

Version-plumbing suite: stale-prop regression (mutate after background refresh ⇒ submits latest version); 409 auto-refetch + no-auto-resubmit; idempotency lifecycle matrix (retry-same-key, edit-new-key, step-up-same-key) with network mocks asserting key headers; optimistic-update ban lint (mutation hooks for financial endpoints reject optimistic config); draft-hygiene (sensitive fields absent from any storage API — automated storage scan in E2E); logout purge completeness. Acceptance: api-client type-level key enforcement in place; single-truth property (two views of one resource render identical data by construction) demonstrated in tests.


---

<a id="src077-s012"></a>

## SRC077-S012 — 9. Dependencies / implementation notes

Original source lines 67–73. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Dependencies / implementation notes

`frontend/01/06/09`, `api/08–09`, `domains/11/17`. Implementation: TanStack-Query-class library for the server-state cache (adapter-wrapped so the discipline, not the library, is the contract); stores per app remain minimal — most "state management" is cache configuration, by design.


**CHG-0005 additions:** `NORMATIVE:` money strings held in state are the `backend/11 §6` exact-scale form and are submitted unchanged — the client never performs monetary arithmetic, rounding, or re-formatting of a submitted amount (display formatting is a rendering concern, never parsed back — `backend/11 §8`). `NORMATIVE:` the **effective-feature projection** (keys → effective ON/OFF + config) is server state delivered with the bootstrap/`/sync/state` and invalidated by `tenant.feature_changed`; affordances read it; a `FEATURE_DISABLED` response triggers invalidate-and-refetch (`domains/28 §5.4`).


---

<a id="src077-s013"></a>

## SRC077-S013 — 10. Immutable artifact and financial-preview caches (CHG-0007)

Original source lines 74–78. Mapping: document-level fallback. Review queue: E2.04, E9.05, E11.03, U0.01, U0.02, U0.03, U0.04, U1.01, U1.04, U2.02, U8.06, U11.01, U11.02, U11.03, U11.04, U11.05, U13.05, U14.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Immutable artifact and financial-preview caches (CHG-0007)

Cache FINAL statements by tenant + day/report kind + revision (and cursor), not just day. Store their immutable header/row/totals payload as received; live transaction resources must not mutate a saved statement projection. Latest-revision metadata has a separate invalidatable key and surfaces a correction notice. Unavailable/stale metric envelopes retain their availability flags; never coerce null to zero.

Transfer previews and debt-case approval payloads are versioned server state. Changes to amount/recipient end the transfer intent and require a fresh preview; worse recovery/availability consequences require explicit reconfirmation. Both transfers and write-offs have uncertain-response recovery via their original intent/receipt, never optimistic balance updates. A write-off result invalidates obligation totals and case status, but the UI must not invent a float balance delta or lifecycle transition.
