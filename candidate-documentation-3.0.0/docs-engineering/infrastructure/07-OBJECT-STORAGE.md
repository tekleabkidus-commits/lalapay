---
doc_id: infrastructure/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# INFRASTRUCTURE 07 — OBJECT STORAGE
## Bucket architecture, access policy, lifecycle implementation, scanning integration, and delivery paths

**Classification:** NORMATIVE for bucket/access/lifecycle architecture. File-subsystem design (classes, key layout, upload/read flows, retention semantics): `backend/09` (owner — this document provisions what that design requires). File/PII controls: `security/08`.
**Source requirements:** Spec §29.1 (private S3-compatible/Laravel object storage — locked), §37.5, §37A.12, §48.3; `backend/09` throughout.

---

## 1. Bucket architecture (normative)

One private bucket per environment plane (`infrastructure/02 §2.1`), with the `{env}/{class}/t{tenant}` key schema of `backend/09 §4` inside it — prefix-based organization over bucket-per-class because lifecycle rules, IAM prefixes, and offboarding purges all operate on prefixes, and bucket sprawl multiplies misconfiguration surface. All buckets: private ACLs, public access blocked at the account/platform level, versioning **off** for content (write-once keys make it redundant; deletion protection comes from lifecycle policy + restricted delete permissions), default provider-side encryption on. `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for the managed-storage offering's ACL/lifecycle/signed-URL capabilities — add as V16 to the `infrastructure/01 §3` register (fallback: external S3-compatible provider configured through Laravel's storage layer, same architecture).

## 2. Access policy (normative)

Three principals, least privilege:

| Principal | Rights | Notes |
|---|---|---|
| app runtime | PUT via pre-signed issuance, GET via pre-signed issuance, no LIST, no DELETE | the Files module is the only SDK caller (`backend/09 §13`) |
| lifecycle/hygiene role | LIST + DELETE within policy prefixes | used by orphan sweep + offboarding purge only |
| scan worker role | GET on sealed `PENDING` objects; PUT only to new derivative keys for classes permitting derivatives | bounded to the scan pipeline |

No human principal has standing read on content prefixes; break-glass access follows `security/09` (recorded, time-boxed). Cross-environment access is impossible by plane separation, and additionally awkward by the `env` key prefix even under misconfiguration (`backend/09 §4.3` defense-in-depth).

## 3. Lifecycle implementation

Per-class prefix rules implementing `backend/09 §7` with values from ODR §50.8: `export/` expires in days; `proof/` and `evidence/` per financial-evidence class; `branding/` exempt until tenant offboarding. Offboarding (Spec §48.3): export-then-purge executed by the lifecycle role under the offboarding runbook, scope-audited by prefix. Where the managed offering lacks native prefix-lifecycle granularity (V16), the fallback is the hygiene sweep job (`backend/09 §8`) performing policy deletes — same semantics, application-scheduled.

## 4. Scanning integration

The scan pipeline (`backend/09 §5` step 4) runs on the `maintenance` scan lane (`infrastructure/06 §1`) with the scan worker role: fetch sealed PENDING object → scan its persisted bytes (provider selection is the `backend/09 §12` technical decision; must be callable from worker compute) → flip DB status without rewriting digest-bound proof/evidence. Image transformations occur before digest sealing (`backend/09 §5`); permitted branding derivatives receive new keys. Quarantined objects remain stored under restricted prefix visibility for forensics, never servable. Scan throughput scales with the lane; backlog age alarms per `backend/09 §10`.

## 5. Delivery paths

Signed GET URLs (minutes-TTL) for all permissioned reads (`backend/09 §6`); branding uses the longer-bounded-TTL or edge-cache pattern — if edge caching is used, cache keys must include the object's content-hash key so rotation is immediate, and the origin remains the private bucket via signed origin-fetch (no public origin ever). Upload path is signed-PUT direct to storage (`backend/09 §5`), keeping bodies off web compute (`infrastructure/03 §3.4`).

## 6. Capacity & monitoring

Growth tracking per class prefix (storage bytes/object counts as monthly gauges); cost/size review joins the `infrastructure/10` capacity worksheet. Alerts: storage API error rates, scan backlog age, lifecycle-job failures, orphan/missing integrity counts (`backend/09 §8`), unexpected public-access flag changes (config-drift class, page).

## 7. Tests / acceptance criteria

Public-access probe (anonymous GET/LIST on every bucket fails) in the pipeline's DAST stage; principal-rights tests (runtime cannot LIST/DELETE; lifecycle role bounded to prefixes); lifecycle rehearsal per class in staging (object past TTL disappears, DB renders "expired" per `backend/09 §11`); offboarding purge rehearsal (prefix-scoped, audited); signed-URL TTL expiry test; scan-outage chaos case inherited from `backend/09 §11`. Acceptance: V16 resolved in the register; every `backend/09 §3` class has a live lifecycle rule or documented sweep fallback before `implementation/06 §5` closes.

## 8. Dependencies

`backend/09` (design owner), `infrastructure/02` (planes), `infrastructure/03` (edge delivery), `infrastructure/06` (scan lane), `security/08–09`, `operations` offboarding runbook, ODR §50.8 (retention values).

