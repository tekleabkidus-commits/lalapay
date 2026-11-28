# Source guide — infrastructure/07

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/infrastructure/07-OBJECT-STORAGE.md](../baseline-2.1.0/docs-engineering/infrastructure/07-OBJECT-STORAGE.md). SHA-256: `d4425fca1f5cf46edc828c30ce5758ea35bbac13064f245747f691f01bd29da9`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E2.07](../../engineering/E02/E2.07/README.md), [U1.02](../../ui/U01/U1.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC094-S001: Document preamble and metadata](#src094-s001)
- [SRC094-S002: INFRASTRUCTURE 07 — OBJECT STORAGE](#src094-s002)
- [SRC094-S003: Bucket architecture, access policy, lifecycle implementation, scanning integration, and delivery paths](#src094-s003)
- [SRC094-S004: 1. Bucket architecture (normative)](#src094-s004)
- [SRC094-S005: 2. Access policy (normative)](#src094-s005)
- [SRC094-S006: 3. Lifecycle implementation](#src094-s006)
- [SRC094-S007: 4. Scanning integration](#src094-s007)
- [SRC094-S008: 5. Delivery paths](#src094-s008)
- [SRC094-S009: 6. Capacity & monitoring](#src094-s009)
- [SRC094-S010: 7. Tests / acceptance criteria](#src094-s010)
- [SRC094-S011: 8. Dependencies](#src094-s011)

<a id="src094-s001"></a>

## SRC094-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: infrastructure/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src094-s002"></a>

## SRC094-S002 — INFRASTRUCTURE 07 — OBJECT STORAGE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# INFRASTRUCTURE 07 — OBJECT STORAGE

---

<a id="src094-s003"></a>

## SRC094-S003 — Bucket architecture, access policy, lifecycle implementation, scanning integration, and delivery paths

Original source lines 11–17. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Bucket architecture, access policy, lifecycle implementation, scanning integration, and delivery paths

**Classification:** NORMATIVE for bucket/access/lifecycle architecture. File-subsystem design (classes, key layout, upload/read flows, retention semantics): `backend/09` (owner — this document provisions what that design requires). File/PII controls: `security/08`.
**Source requirements:** Spec §29.1 (private S3-compatible/Laravel object storage — locked), §37.5, §37A.12, §48.3; `backend/09` throughout.

---


---

<a id="src094-s004"></a>

## SRC094-S004 — 1. Bucket architecture (normative)

Original source lines 18–21. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Bucket architecture (normative)

One private bucket per environment plane (`infrastructure/02 §2.1`), with the `{env}/{class}/t{tenant}` key schema of `backend/09 §4` inside it — prefix-based organization over bucket-per-class because lifecycle rules, IAM prefixes, and offboarding purges all operate on prefixes, and bucket sprawl multiplies misconfiguration surface. All buckets: private ACLs, public access blocked at the account/platform level, versioning **off** for content (write-once keys make it redundant; deletion protection comes from lifecycle policy + restricted delete permissions), default provider-side encryption on. `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for the managed-storage offering's ACL/lifecycle/signed-URL capabilities — add as V16 to the `infrastructure/01 §3` register (fallback: external S3-compatible provider configured through Laravel's storage layer, same architecture).


---

<a id="src094-s005"></a>

## SRC094-S005 — 2. Access policy (normative)

Original source lines 22–33. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Access policy (normative)

Three principals, least privilege:

| Principal | Rights | Notes |
|---|---|---|
| app runtime | PUT via pre-signed issuance, GET via pre-signed issuance, no LIST, no DELETE | the Files module is the only SDK caller (`backend/09 §13`) |
| lifecycle/hygiene role | LIST + DELETE within policy prefixes | used by orphan sweep + offboarding purge only |
| scan worker role | GET on sealed `PENDING` objects; PUT only to new derivative keys for classes permitting derivatives | bounded to the scan pipeline |

No human principal has standing read on content prefixes; break-glass access follows `security/09` (recorded, time-boxed). Cross-environment access is impossible by plane separation, and additionally awkward by the `env` key prefix even under misconfiguration (`backend/09 §4.3` defense-in-depth).


---

<a id="src094-s006"></a>

## SRC094-S006 — 3. Lifecycle implementation

Original source lines 34–37. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Lifecycle implementation

Per-class prefix rules implementing `backend/09 §7` with values from ODR §50.8: `export/` expires in days; `proof/` and `evidence/` per financial-evidence class; `branding/` exempt until tenant offboarding. Offboarding (Spec §48.3): export-then-purge executed by the lifecycle role under the offboarding runbook, scope-audited by prefix. Where the managed offering lacks native prefix-lifecycle granularity (V16), the fallback is the hygiene sweep job (`backend/09 §8`) performing policy deletes — same semantics, application-scheduled.


---

<a id="src094-s007"></a>

## SRC094-S007 — 4. Scanning integration

Original source lines 38–41. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Scanning integration

The scan pipeline (`backend/09 §5` step 4) runs on the `maintenance` scan lane (`infrastructure/06 §1`) with the scan worker role: fetch sealed PENDING object → scan its persisted bytes (provider selection is the `backend/09 §12` technical decision; must be callable from worker compute) → flip DB status without rewriting digest-bound proof/evidence. Image transformations occur before digest sealing (`backend/09 §5`); permitted branding derivatives receive new keys. Quarantined objects remain stored under restricted prefix visibility for forensics, never servable. Scan throughput scales with the lane; backlog age alarms per `backend/09 §10`.


---

<a id="src094-s008"></a>

## SRC094-S008 — 5. Delivery paths

Original source lines 42–45. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Delivery paths

Signed GET URLs (minutes-TTL) for all permissioned reads (`backend/09 §6`); branding uses the longer-bounded-TTL or edge-cache pattern — if edge caching is used, cache keys must include the object's content-hash key so rotation is immediate, and the origin remains the private bucket via signed origin-fetch (no public origin ever). Upload path is signed-PUT direct to storage (`backend/09 §5`), keeping bodies off web compute (`infrastructure/03 §3.4`).


---

<a id="src094-s009"></a>

## SRC094-S009 — 6. Capacity & monitoring

Original source lines 46–49. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Capacity & monitoring

Growth tracking per class prefix (storage bytes/object counts as monthly gauges); cost/size review joins the `infrastructure/10` capacity worksheet. Alerts: storage API error rates, scan backlog age, lifecycle-job failures, orphan/missing integrity counts (`backend/09 §8`), unexpected public-access flag changes (config-drift class, page).


---

<a id="src094-s010"></a>

## SRC094-S010 — 7. Tests / acceptance criteria

Original source lines 50–53. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Tests / acceptance criteria

Public-access probe (anonymous GET/LIST on every bucket fails) in the pipeline's DAST stage; principal-rights tests (runtime cannot LIST/DELETE; lifecycle role bounded to prefixes); lifecycle rehearsal per class in staging (object past TTL disappears, DB renders "expired" per `backend/09 §11`); offboarding purge rehearsal (prefix-scoped, audited); signed-URL TTL expiry test; scan-outage chaos case inherited from `backend/09 §11`. Acceptance: V16 resolved in the register; every `backend/09 §3` class has a live lifecycle rule or documented sweep fallback before `implementation/06 §5` closes.


---

<a id="src094-s011"></a>

## SRC094-S011 — 8. Dependencies

Original source lines 54–57. Mapping: document-level fallback. Review queue: E2.07, U1.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies

`backend/09` (design owner), `infrastructure/02` (planes), `infrastructure/03` (edge delivery), `infrastructure/06` (scan lane), `security/08–09`, `operations` offboarding runbook, ODR §50.8 (retention values).
