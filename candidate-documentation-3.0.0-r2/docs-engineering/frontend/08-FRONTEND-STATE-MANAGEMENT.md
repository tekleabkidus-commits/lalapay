---
doc_id: frontend/08
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---

# FRONTEND 08 — FRONTEND STATE MANAGEMENT
## State taxonomy, server-state discipline, version plumbing, and the idempotency-key lifecycle

**Classification:** NORMATIVE. Normative owner of client state rules across all four apps. Realtime integration: `frontend/06 §3`. Security constraints on storage: `frontend/09`.
**Source requirements:** Spec §29.4, §11A.3–11A.5, §30.9–30.10; master prompt §7.12; `api/08–09`.

---

## 1. Purpose

Classify every piece of client state, fix who owns it and how long it lives, and make the two failure-prone plumbing concerns — versions and idempotency keys — mechanical rather than per-feature improvisation.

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

## 3. Server-state cache rules

Normalized per-resource entries carrying `{data, resource_version, fetched_at}`; list queries store id+version projections referencing entries (one truth per resource across all views); invalidation by (resource_type, ref) from realtime or from any 409; background refetch on window focus for critical scopes; optimistic updates **prohibited for financial mutations** (server round-trip is the truth; UI shows in-flight state instead) — allowed only for trivial UI-preference writes.

## 4. Version plumbing (normative)

Every fetched resource exposes its versions; every mutation component reads them from the cache entry **at submit time** (not from mount-time props — stale-prop hazard); the api-client attaches them to the request DTO; on 409 the client auto-invalidates from the error envelope's `resource_version` and re-renders — the user re-confirms against fresh state (never auto-resubmit; `domains/11 §6.6` generalized to all versioned actions).

## 5. Idempotency-key lifecycle (normative)

```text
User intent begins (opens confirm dialog / starts wizard final step)
→ mint key (uuid) bound to that intent instance
Retry of the SAME intent (network error, MFA step-up replay) → SAME key
User cancels/edits inputs → intent ends → next attempt = NEW key
Success/definitive rejection → key retired
```

Implementation: `useIntent()` hook owns mint/retire; the api-client requires a key on mutation endpoints flagged mandatory (`api/08 §3`) — omitting it is a type error. MFA `MFA_REAUTH_REQUIRED` replays through the same intent (key preserved), matching `api/09 §3.3`.

## 6. Mutation UX states

Every financial mutation renders: idle → confirming (dangerous-action dialog where classed) → in-flight (button locked, spinner, no duplicate submits — key protects anyway; UI prevents anxiety-clicks) → terminal (success invalidates affected scopes; failure maps catalog code to inline guidance). In-flight across navigation: intents survive route changes within the session; abandoned in-flight resolves via cache invalidation when the event lands.

## 7. Persistence & hygiene

On logout/session-expiry: purge all caches, drafts, keys. On tenant-branding/user switch (SaaS impersonation): full cache namespace reset (tenant-keyed cache namespaces prevent bleed — mirror of `security/04 §3.6` client-side). Memory bounds: LRU caps per store; list virtualization pairs with windowed cache retention.

## 8. Tests / acceptance criteria

Version-plumbing suite: stale-prop regression (mutate after background refresh ⇒ submits latest version); 409 auto-refetch + no-auto-resubmit; idempotency lifecycle matrix (retry-same-key, edit-new-key, step-up-same-key) with network mocks asserting key headers; optimistic-update ban lint (mutation hooks for financial endpoints reject optimistic config); draft-hygiene (sensitive fields absent from any storage API — automated storage scan in E2E); logout purge completeness. Acceptance: api-client type-level key enforcement in place; single-truth property (two views of one resource render identical data by construction) demonstrated in tests.

## 9. Dependencies / implementation notes

`frontend/01/06/09`, `api/08–09`, `domains/11/17`. Implementation: TanStack-Query-class library for the server-state cache (adapter-wrapped so the discipline, not the library, is the contract); stores per app remain minimal — most "state management" is cache configuration, by design.


**CHG-0005 additions:** `NORMATIVE:` money strings held in state are the `backend/11 §6` exact-scale form and are submitted unchanged — the client never performs monetary arithmetic, rounding, or re-formatting of a submitted amount (display formatting is a rendering concern, never parsed back — `backend/11 §8`). `NORMATIVE:` the **effective-feature projection** (keys → effective ON/OFF + config) is server state delivered with the bootstrap/`/sync/state` and invalidated by `tenant.feature_changed`; affordances read it; a `FEATURE_DISABLED` response triggers invalidate-and-refetch (`domains/28 §5.4`).

## 10. Immutable artifact and financial-preview caches (CHG-0007)

Cache FINAL statements by tenant + day/report kind + revision (and cursor), not just day. Store their immutable header/row/totals payload as received; live transaction resources must not mutate a saved statement projection. Latest-revision metadata has a separate invalidatable key and surfaces a correction notice. Unavailable/stale metric envelopes retain their availability flags; never coerce null to zero.

Transfer previews and debt-case approval payloads are versioned server state. Changes to amount/recipient end the transfer intent and require a fresh preview; worse recovery/availability consequences require explicit reconfirmation. Both transfers and write-offs have uncertain-response recovery via their original intent/receipt, never optimistic balance updates. A write-off result invalidates obligation totals and case status, but the UI must not invent a float balance delta or lifecycle transition.
