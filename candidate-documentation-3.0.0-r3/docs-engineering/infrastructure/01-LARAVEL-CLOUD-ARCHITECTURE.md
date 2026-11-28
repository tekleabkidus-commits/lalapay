---
doc_id: infrastructure/01
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# INFRASTRUCTURE 01 — LARAVEL CLOUD ARCHITECTURE
## Hosting topology on Laravel Cloud: components, allocation, and the verification register

**Classification:** NORMATIVE for topology decisions; every Laravel Cloud capability claim below that depends on current platform features is marked `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` (VERIFY) and must be confirmed at implementation time — do not build on unverified assumptions (Spec §29.15.11; master prompt §38). Laravel Cloud is the locked hosting direction (master prompt §2); this document does not relitigate it.
**Source requirements:** Spec §29 (Laravel/Cloud sections), §37.4–37.5; master prompt §3/§38.

---

## 1. Purpose

Map the platform onto Laravel Cloud primitives: what runs where, what the managed services provide, and which capabilities require verification before runbooks and pipelines are finalized.

## 2. Topology

```text
Web compute        HTTP surfaces (all six route files) — autoscaling web tier
Worker compute     queue workers per topology (backend/05 §4) + outbox publisher
                   + scheduler runner — separately scaled worker tier(s)
PostgreSQL         managed Postgres (financial authority) — infrastructure/04
Redis/cache        managed Redis-compatible layer — infrastructure/05
Object storage     private S3-compatible buckets — infrastructure/07
Edge               TLS, domains, static assets — infrastructure/03
```

Decisions: one application (modular monolith) deployed to web + worker roles from one artifact; workers segmented by queue class so `financial-recovery` scales/isolates independently (`backend/05 §4` rationale); the outbox publisher runs as a dedicated long-running worker command with shard parameter; the scheduler runs on a single leader instance (overlap-guarded tasks tolerate accidental duplication anyway — `backend/05 §7`).

## 3. Verification register (the VERIFY list)

| # | Capability assumed | Used by |
|---|---|---|
| V1 | Dedicated long-running worker commands (non-queue daemons) for the outbox publisher — VERIFY | `backend/05 §3` |
| V2 | Per-queue worker pools with independent scaling + per-pool timeout/`retry_after` config — VERIFY | `backend/05 §4`, `infrastructure/06` |
| V3 | Deploy hook ordering (migrate-then-release vs release-then-migrate) and rolling behavior — VERIFY | `database/11 §6`, `infrastructure/11` |
| V4 | Managed Postgres: version, extension availability (pgcrypto for gen_random_uuid), `lock_timeout`/session settings, PITR window, replica offering — VERIFY | `infrastructure/04/09` |
| V5 | Managed Redis: persistence options, eviction policy control, pub/sub throughput for broadcast — VERIFY | `infrastructure/05` |
| V6 | WebSocket/broadcast hosting (native Reverb-class support vs external) — VERIFY | `domains/17`, `infrastructure/05` |
| V7 | Secrets management: per-environment secret store + rotation workflow (KMS-class refs) — VERIFY | `security/09` |
| V8 | Private networking/IP restriction for the internal surface — VERIFY | `api/03 §3`, `infrastructure/03` |
| V9 | Scheduled-command leader election / single-runner guarantees — VERIFY | `backend/05 §7` |
| V10 | Log/metric export paths to the observability stack — VERIFY | `infrastructure/08` |

Rule: each VERIFY item is a pre-production checklist row (`implementation/06`); a failed verification triggers the documented fallback (e.g., V6 → self-managed Reverb on worker compute; V8 → app-layer auth hardening + signed internal tokens) — fallbacks are named per row in the checklist, not improvised.

## 4. Environment/runtime baseline

Latest stable Laravel major officially supported by Laravel Cloud at deployment time (verified baseline Laravel 13.x); latest production-stable PHP supported by both; version pins recorded per release; upgrades follow the platform's supported path with staging soak.

## 5. Tests / acceptance criteria

Infra smoke suite per environment (each topology component reachable with expected config); VERIFY register fully dispositioned before production (checklist gate); fallback designs exist in writing for every VERIFY row. 

## 6. Dependencies

`infrastructure/02–11`, `backend/05`, `database/11`, `security/09`, `implementation/06`.
