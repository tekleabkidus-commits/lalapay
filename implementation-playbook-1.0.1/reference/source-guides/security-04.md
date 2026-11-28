# Source guide — security/04

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/04-MULTI-TENANT-ISOLATION.md](../baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md). SHA-256: `49bb46f5ae640583e8e3030d95bf7ea55a8bd897de5828760a77df415cdb775f`.

Primary planning allocation: [E1](../../engineering/E01/README.md). Consuming work packages: [E1.01](../../engineering/E01/E1.01/README.md), [E1.04](../../engineering/E01/E1.04/README.md), [E11.02](../../engineering/E11/E11.02/README.md), [E16.02](../../engineering/E16/E16.02/README.md), [U1.01](../../ui/U01/U1.01/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U1.03](../../ui/U01/U1.03/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.09](../../ui/U14/U14.09/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC126-S001: Document preamble and metadata](#src126-s001)
- [SRC126-S002: SECURITY 04 — MULTI-TENANT ISOLATION](#src126-s002)
- [SRC126-S003: Threat-driven verification of tenant boundaries across every subsystem](#src126-s003)
- [SRC126-S004: 1. Purpose](#src126-s004)
- [SRC126-S005: 2. Threat actors & goals](#src126-s005)
- [SRC126-S006: 3. Isolation surface inventory (threat → defense → test)](#src126-s006)
- [SRC126-S007: 4. The completeness rule (normative)](#src126-s007)
- [SRC126-S008: 5. Residual risks & compensating detection](#src126-s008)
- [SRC126-S009: 6. Tests / acceptance criteria](#src126-s009)
- [SRC126-S010: 7. Dependencies](#src126-s010)
- [SRC126-S011: 12. Release 2.0 isolation surfaces](#src126-s011)

<a id="src126-s001"></a>

## SRC126-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/04
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src126-s002"></a>

## SRC126-S002 — SECURITY 04 — MULTI-TENANT ISOLATION

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 04 — MULTI-TENANT ISOLATION

---

<a id="src126-s003"></a>

## SRC126-S003 — Threat-driven verification of tenant boundaries across every subsystem

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Threat-driven verification of tenant boundaries across every subsystem

**Classification:** NORMATIVE for isolation requirements and verification obligations. Mechanism ownership: TenantContext standard (`backend/07`), schema defenses (`database/02 §3.3`), RBAC realms (`security/03`). This document owns the threat mapping and the completeness argument — the checklist that proves no subsystem was forgotten.
**Source requirements:** Spec §29.13, §37A.1–37A.4, §37A.21, §22.4, §11A.6, §37.6; `qa/07` obligations.

---


---

<a id="src126-s004"></a>

## SRC126-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Enumerate every path by which tenant A's data or capability could reach tenant B, name the defense at each, and bind each to a test — so isolation is a verified property, not an architectural hope.


---

<a id="src126-s005"></a>

## SRC126-S005 — 2. Threat actors & goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Threat actors & goals

Malicious/compromised tenant staff (read competitor tenants, escalate via SaaS paths); malicious agent (read other agents/tenants, act cross-tenant); malicious player/iframe embedder (session forging, tenant spoofing via params/origin); compromised provider credential (act as another tenant's integration); careless internal code (unscoped query in a worker/report — the statistically dominant risk).


---

<a id="src126-s006"></a>

## SRC126-S006 — 3. Isolation surface inventory (threat → defense → test)

Original source lines 26–47. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Isolation surface inventory (threat → defense → test)

| # | Surface | Cross-tenant path | Defense | Test hook |
|---|---|---|---|---|
| 1 | HTTP resource access | ID guessing/IDOR | derivation-before-controller + global scope + uniform 404 (`backend/07 §4–5`; `api/09 §2`) | foreign-ID fuzz on every resource (`qa/07`) |
| 2 | Writes/references | FK to foreign tenant row | composite `(tenant_id, id)` FKs | forbidden-insert constraint tests (`database/02 §12`) |
| 3 | Queue workers | payload omits/forges tenant | mandatory tenant_id + job middleware bind; mismatch throws | worker bleed + forged-payload tests |
| 4 | Schedulers/CLI | ambient "current tenant" | explicit iteration/`--tenant` only | architecture test (`backend/07 §6`) |
| 5 | Reports/exports | unscoped aggregates | context-injected predicates; tenant-prefixed artifact keys; download re-auth | export scoping tests + object-key audit |
| 6 | Cache/Redis | key collision/read-across | mandatory `t:{id}:` prefix, lint | prefix lint + runtime sampling |
| 7 | Realtime channels | subscribe to foreign channel | channel-name tenant embed + auth callback verifying subscriber tenant (`domains/17`) | subscription-denial tests (`qa/07`) |
| 8 | Notifications/Telegram | delivery to foreign recipient | builders resolve recipients within context; Telegram links bound (tenant, agent, numeric id) | misdelivery unit matrix |
| 9 | Object storage | key guessing/shared bucket paths | `tenant/{id}/…` prefixes, private buckets, signed URLs post-authz, no public ACLs | signed-URL scope tests; bucket policy audit |
| 10 | Provider callbacks | credential of A claims tenant B refs | tenant from credential only; payload tenant claims cross-checked ⇒ mismatch = security event (`backend/07 §5`) | forged-callback tests (`qa/08`) |
| 11 | Iframe | origin/param spoofing | session row = sole authority; allowed-origin checks are hardening, not authority (`domains/18`) | spoofed-param/origin matrix |
| 12 | External-ref registry | cross-tenant ref probing (existence oracle) | registry scoped `(tenant_id, scope, ref)`; rejections reveal nothing cross-tenant; SaaS duplicate analytics only via SaaSContext, flag-only | oracle-absence test (same response shape) |
| 13 | Search/lookup endpoints | filter injection widening scope | parameter allowlists; predicates composed server-side | filter fuzz |
| 14 | Audit/support lookup | staff reading foreign tenant timelines | audit rows tenant-keyed; support lookup scoped; SaaS reads via capabilities | scoped-view tests |
| 15 | SaaS surfaces | over-broad cross-tenant reads | SaaSContext capability + audit + CrossTenantRepository-only + CODEOWNERS (`backend/07 §8`) | capability-denial + audit-emission tests |
| 16 | Backups/replicas/logs | out-of-band mixing | per-tenant restore procedure (`infrastructure/09`); logs carry tenant_id, access-controlled; replicas inherit scoping via app layer | DR drill includes single-tenant extraction check |
| 17 | ID space | sequential-ID enumeration | numeric PKs never exposed; opaque public refs; uniform 404 | API-shape scan: no `id` leakage in payloads |


---

<a id="src126-s007"></a>

## SRC126-S007 — 4. The completeness rule (normative)

Original source lines 48–51. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. The completeness rule (normative)

Any new subsystem that stores, caches, transmits, or renders tenant data must add a row to §3 **in the same PR** (consistency-matrix enforced). "We forgot exports/notifications/websockets" is the canonical isolation failure mode; this table is the antidote and `qa/07` is generated from it.


---

<a id="src126-s008"></a>

## SRC126-S008 — 5. Residual risks & compensating detection

Original source lines 52–55. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Residual risks & compensating detection

Application-layer scoping bugs despite layers 1–2 ⇒ layer 3 (composite FKs) blocks writes; reads rely on scope + tests, so: canary tenants in staging with sentinel rows + automated cross-read probes run per release; production anomaly detection on `TenantMismatch`/`MissingTenantContext` (both page). SaaSContext misuse ⇒ audit review + per-capability usage baselines (Spec §22.3-style staff analytics applied to SaaS actors).


---

<a id="src126-s009"></a>

## SRC126-S009 — 6. Tests / acceptance criteria

Original source lines 56–59. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Tests / acceptance criteria

`qa/07` implements every §3 test hook; release gate: full isolation suite green + canary probe clean. Acceptance: §3 rows ↔ `qa/07` suites parity (CI check); zero S-class tenant events in staging soak; pen-test scope (`security/10`) explicitly includes rows 1, 7, 9, 10, 11, 12, 17.


---

<a id="src126-s010"></a>

## SRC126-S010 — 7. Dependencies

Original source lines 60–63. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`backend/07`, `database/02`, `security/03`, `domains/17–18`, `infrastructure/07/09`, `qa/07`.


---

<a id="src126-s011"></a>

## SRC126-S011 — 12. Release 2.0 isolation surfaces

Original source lines 64–66. Mapping: document-level fallback. Review queue: E1.01, E1.04, E11.02, E16.02, U1.01, U1.02, U1.03, U1.04, U1.05, U14.01, U14.09. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Release 2.0 isolation surfaces

Composite tenant references cover transfer policies/parties/paired entries/corrections, debt obligations/cases/approvals/receipt evidence and statement captures/publications. Agent recipient search is direct-child label selection, not access to child balance or debt; history is self-party only. Provider statement artifacts and notices additionally enforce immutable credential lineage and signed scope-bound cursors. SaaS commercial metrics require separate view permission+capability and audited filters. No table-id substitution, parent hierarchy, feature toggle or SaaS dashboard permission confers another realm's financial authority.
