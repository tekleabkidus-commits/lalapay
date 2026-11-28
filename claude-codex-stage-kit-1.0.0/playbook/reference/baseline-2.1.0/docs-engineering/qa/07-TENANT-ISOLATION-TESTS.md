---
doc_id: qa/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# QA 07 — TENANT ISOLATION TESTS
## The 17-surface isolation suite, generated from the inventory

**Classification:** NORMATIVE. Implements the `security/04 §3` surface inventory as executable tests. No-acceptable-risk suite (`security/12 §3`): red blocks always.
**Source requirements:** `security/04 §3` (the inventory), `backend/07`, Spec §37A.1–37A.4/§37A.21.

---

## 1. Method

The `security/04 §3` table is the test source: each of the 17 rows generates cases from its "test hook" column. Cross-tenant probing is the shape everywhere — set up tenants A and B with realistic data, act as A, attempt to reach/affect B by every path the row describes, assert uniform denial (404/403 with no distinguishing signal, no timing oracle).

## 2. Suite (per inventory row)

R1 HTTP/IDOR: every API resource, foreign-tenant ref ⇒ uniform 404 (generated over the route catalog). R2 writes: composite-FK foreign inserts rejected. R3 workers: forged/omitted tenant_id in job payload ⇒ throw; worker-reuse bleed (two jobs, different tenants, same worker process ⇒ no context leak). R4 schedulers: tenant-iterating task binds per chunk (no ambient default). R5 exports: artifact keys tenant-prefixed, download re-auth denies foreign. R6 cache: prefix discipline (unprefixed key attempt fails lint+runtime sample). R7 realtime: subscribe to foreign channel ⇒ denied + S-event. R8 notifications: builder without context throws; recipient resolution stays in-tenant. R9 storage: foreign-object signed-URL denied. R10 callbacks: credential-A payload claiming tenant-B refs ⇒ mismatch S-event, no cross-effect. R11 iframe: origin/param spoof ⇒ session-row authority holds. R12 registry oracle: cross-tenant reference existence not observable (identical response shape). R13 search: filter-injection scope-widening blocked. R14 audit/support: foreign timeline unreachable. R15 SaaS: SaaSContext capability required + audit emitted; normal repos still throw inside it. R16 backups: single-tenant extraction drill produces only that tenant's data (coupled to `infrastructure/09`). R17 ID space: no numeric PK in any payload (scan).

## 3. Compensating-detection tests

Canary-tenant probe (`security/04 §5`): sentinel rows in a canary tenant + automated cross-read attempts from other tenants ⇒ zero reads; `MissingTenantContext`/`TenantMismatch` both surface as failures (not empty results); scope-parity check (every tenant-keyed table has a scoped model).

## 4. Acceptance criteria

Inventory↔suite parity (generated — every §3 row has cases; adding a surface without a case fails CI, mirroring `security/04 §4`); zero cross-tenant success in a full staging soak; canary probes clean per release; the four-layer defense (`backend/07 §4.3`) each independently exercised.

## 5. Dependencies

`security/04`, `backend/07`, `database/02`, `domains/17/18`, `infrastructure/07/09`, `qa/01`.


## Addendum (CHG-0005) — release 1.5.0 rows

- **Feature-boundary excision isolation** (`domains/28 §5`): excising a key from tenant A's boundary makes A's effective feature OFF and leaves tenant B untouched; A's `tenant_features` row remains (never rewritten); `FEATURE_DISABLED` bodies are uniform across tenants (no tenant-foreign facts).
- **Reconciliation feed isolation** (`api/02 §7`): credential X of tenant A cannot list or fetch rows created by credential Y of tenant A (lineage), nor any row of tenant B (uniform 404 / empty page, same latency class); statement for a day contains only lineage rows; cursor tokens from one credential are rejected by another; `public_ref` probing across tenants yields uniform 404.
- **Funding-request isolation** (`domains/29`): finance users of tenant A never see tenant B's queue; proof object keys are tenant-prefixed (`backend/09 §4`) and signed reads refuse cross-tenant keys; `ux_ffr_proof_digest` is tenant-scoped (identical bytes in two tenants are two rows).
- **Emergency rail scope** (`domains/23 §3.3`): a platform rail control affects every tenant's methods of that code; a tenant-level method control never crosses tenants.

## Release 2.0 conformance obligations (CHG-0007)

Fuzz each new table/endpoint/cursor reference across tenants, credential lineages, agents and staff realms. Parent can discover only eligible direct child labels and read only own-party transfer history; child debt/balance stays private. A staff metrics permission cannot post transfer/writeoff. Published statement pages cannot swap capture/revision or lineage; rotated credentials retain correct lineage with fresh signed cursor and no other root. All unauthorized-to-know refs yield uniform404.
