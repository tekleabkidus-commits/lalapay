# Source guide — backend/09

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/backend/09-FILE-STORAGE.md](../baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md). SHA-256: `5e3155ac61c54b218cf76bae83db65d1b73597ed55ec949c6996d43cfd31c1af`.

Primary planning allocation: [E2](../../engineering/E02/README.md). Consuming work packages: [E1.04](../../engineering/E01/E1.04/README.md), [E2.07](../../engineering/E02/E2.07/README.md), [E4.04](../../engineering/E04/E4.04/README.md), [E6.03](../../engineering/E06/E6.03/README.md), [E8.01](../../engineering/E08/E8.01/README.md), [E8.03](../../engineering/E08/E8.03/README.md), [E9.03](../../engineering/E09/E9.03/README.md), [E14.07](../../engineering/E14/E14.07/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U4.04](../../ui/U04/U4.04/README.md), [U8.03](../../ui/U08/U8.03/README.md), [U9.03](../../ui/U09/U9.03/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U16.03](../../ui/U16/U16.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC025-S001: Document preamble and metadata](#src025-s001)
- [SRC025-S002: BACKEND 09 — FILE STORAGE](#src025-s002)
- [SRC025-S003: Private object storage: proof uploads, branding assets, exports — key layout, upload/read flows, scanning, signed access, retention, crypto-erasure interplay](#src025-s003)
- [SRC025-S004: 1. Purpose](#src025-s004)
- [SRC025-S005: 2. Scope / Non-goals](#src025-s005)
- [SRC025-S006: 3. File classes](#src025-s006)
- [SRC025-S007: 4. Key layout (normative)](#src025-s007)
- [SRC025-S008: 5. Upload flow](#src025-s008)
- [SRC025-S009: 6. Read flow](#src025-s009)
- [SRC025-S010: 7. Retention, lifecycle, and erasure](#src025-s010)
- [SRC025-S011: 8. Hygiene & failure modes](#src025-s011)
- [SRC025-S012: 9. Authorization summary](#src025-s012)
- [SRC025-S013: 10. Observability](#src025-s013)
- [SRC025-S014: 11. Tests / acceptance criteria](#src025-s014)
- [SRC025-S015: 12. Open decisions](#src025-s015)
- [SRC025-S016: 13. Dependencies / implementation notes](#src025-s016)
- [SRC025-S017: 14. Retained artifacts and evidence bindings](#src025-s017)

<a id="src025-s001"></a>

## SRC025-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: backend/09
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.2.0
---


---

<a id="src025-s002"></a>

## SRC025-S002 — BACKEND 09 — FILE STORAGE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# BACKEND 09 — FILE STORAGE

---

<a id="src025-s003"></a>

## SRC025-S003 — Private object storage: proof uploads, branding assets, exports — key layout, upload/read flows, scanning, signed access, retention, crypto-erasure interplay

Original source lines 11–18. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Private object storage: proof uploads, branding assets, exports — key layout, upload/read flows, scanning, signed access, retention, crypto-erasure interplay

**Classification:** NORMATIVE. Normative owner of object-storage key layout, upload/read flow design, and file-class policies. Object-storage *infrastructure* (bucket provisioning, replication, platform capabilities): `infrastructure/07`. File/PII security controls: `security/08` (owner of the control statements; this doc implements them architecturally).
**Source requirements:** Spec §29.1 (locked direction: private S3-compatible/Laravel object storage), §37.5 (proof storage), §37A.12 (file/proof security), §38.6, §48.2–48.3.
**Depends on:** `backend/05` (scan/cleanup jobs), `backend/07` (tenant scoping), `database/04 §4.3` (proof references), `security/08`, `infrastructure/07`.

---


---

<a id="src025-s004"></a>

## SRC025-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Define the platform's file subsystem end to end: what file classes exist, how keys are laid out so tenant isolation is structural, how uploads and reads flow (with scanning and signed URLs), and how retention/erasure work — so no feature ever improvises its own file handling.


---

<a id="src025-s005"></a>

## SRC025-S005 — 2. Scope / Non-goals

Original source lines 23–26. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: file classes, key schema, upload flow, read flow, scanning, lifecycle/retention, export files, branding assets, failure modes. Not in scope: bucket/IAM provisioning (`infrastructure/07`), CDN concerns for public-ish branding delivery (also `infrastructure/07`), the PII vault for *field* data (`database/09 §7` — the vault is for column values; this doc is for *files*).


---

<a id="src025-s006"></a>

## SRC025-S006 — 3. File classes

Original source lines 27–37. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. File classes

| Class | Examples | Visibility | Scanned | Retention class |
|---|---|---|---|---|
| `proof` | deposit payment proof screenshots (Spec §12.9), freeze-review and debt write-off/recovery evidence attachments (`domains/30`; entity types `debt_write_off_case`, `debt_write_off_recovery`), agent funding-request proofs (`domains/29 §6` — bank slip / transfer screenshot; entity_type `funding_request`) | permissioned staff + owning agent | yes (mandatory before viewable) | financial-evidence class (ODR §50.8) |
| `branding` | tenant logos, favicons, PWA icons (Spec §4.1) | rendered in tenant surfaces | yes (upload-time) | life of tenant + offboarding rules |
| `export` | report/CSV exports (Spec §23) | requesting user only, short-lived | n/a (generated internally) | days (config) |
| `evidence` | certification evidence, go-live records, incident artifacts | SaaS/permissioned | yes if externally sourced | audit class |

No other class may be introduced without a row here (docs-lint). All classes live in **private** buckets; nothing is ever world-readable; no predictable public URLs (Spec §37.5).


---

<a id="src025-s007"></a>

## SRC025-S007 — 4. Key layout (normative)

Original source lines 38–52. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Key layout (normative)

```text
{env}/{class}/t{tenant_id}/{yyyy}/{mm}/{entity_type}/{entity_id}/{uuid}[.ext]
e.g.  prod/proof/t42/2026/08/deposit/918273/6f0c….png
```

Rules:

1. **Tenant segment is mandatory** for tenant-scoped classes — isolation is verifiable by prefix, enabling per-tenant lifecycle rules, offboarding export/purge (Spec §48.3), and prefix-scoped access policies in `infrastructure/07`.
2. Object names are UUIDs — never user-supplied filenames (original filename, content type, and size are DB metadata). No enumeration surface.
3. `env` segment prevents sandbox/production cross-reads even under a misconfigured client.
4. Keys are write-once: replacement uploads are new keys; DB references update; old keys expire by lifecycle — no in-place overwrite (immutability mirrors the platform's append-only posture).
5. The DB row (e.g., `deposit_payment_submissions.proof_object_key`, branding asset columns, an `export_files` record) is the authority for existence and authorization context; an object without a referencing row is an orphan (hygiene sweep, §8).


---

<a id="src025-s008"></a>

## SRC025-S008 — 5. Upload flow

Original source lines 53–77. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Upload flow

```text
1. Client requests upload intent (authenticated, permissioned endpoint)
   → server validates: class, entity binding, content-type allowlist,
     max size per class (Spec §37.5 limits), tenant context
2. Server issues short-lived signed PUT (or accepts direct upload ≤ small-size
   threshold through the app) bound to the exact key + content-type + size cap
3. Client uploads; server records the file row status=UPLOADED, scan_status=PENDING
4. Scan job (queue: maintenance/scan lane, backend/05) runs malware/content scan
   → PASSED: status=AVAILABLE   → FAILED: status=QUARANTINED + security signal
   Digest rule (CHG-0006 / RV-002): the object's content digest (sha256) is computed
   SYNCHRONOUSLY at upload completion, over the bytes as PERSISTED — any validation,
   stripping, or re-encoding happens BEFORE persist, and for digest-consuming classes
   (proof) the stored object is byte-stable thereafter: the scan reads those bytes and
   NEVER rewrites the object (a transform it would want = QUARANTINED instead). The
   digest is stored on the file row at persist time and returned to the client with the
   upload result, so consumers can bind it before any scan finishes (funding-request
   payload hash, domains/29 §3/§6; signal S23, domains/15). Scan state gates USE
   (review/serve), never the digest's existence.
5. Only AVAILABLE files are ever servable; PENDING renders as "processing"
```

Rules: signed-PUT is the default (keeps large bodies off app compute); the signature binds key/type/size so a client cannot upload something else under the grant; upload intents expire in minutes; per-agent/per-session upload rate limits apply (Spec §37.6). Image validation/re-encoding/EXIF removal occurs before immutable upload completion and digest calculation. The scanner reads sealed bytes; it never replaces digest-bound proof/evidence. Branding derivatives may use new object keys under their class policy.


---

<a id="src025-s009"></a>

## SRC025-S009 — 6. Read flow

Original source lines 78–84. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Read flow

1. Every read goes through a permissioned application endpoint that authorizes the *referencing entity* (e.g., `deposits.view_payment_proof` on that deposit, tenant-scoped) — never authorization-by-key-knowledge.
2. The endpoint returns a **short-lived signed GET URL** (minutes) scoped to the single object (Spec §37.5); the app never streams large files through itself except for the small-size direct path.
3. Signed-URL issuance is auditable for sensitive classes (proof/evidence views appear in audit per Spec §35's proof-viewing intent); URLs are excluded from logs (redaction boundary, Spec §32).
4. Branding assets: same private storage; delivery to browsers uses signed URLs with longer-but-bounded TTL or an edge-cache pattern defined in `infrastructure/07` — never a public bucket.


---

<a id="src025-s010"></a>

## SRC025-S010 — 7. Retention, lifecycle, and erasure

Original source lines 85–91. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Retention, lifecycle, and erasure

1. Lifecycle rules are configured **per class prefix** (`infrastructure/07` implements; values are ODR §50.8): expiry deletes objects; the DB row persists with the key and renders as "expired" (`database/04 §10` pattern) — financial rows never lose their reference trail.
2. **Tenant offboarding** (Spec §48.3): export-then-purge by tenant prefix under the offboarding runbook; audit records the purge action and scope.
3. **Crypto-erasure interplay:** files are not in the field-vault system, but sensitive-file classes may be envelope-encrypted with per-tenant/per-class keys (`security/09` key hierarchy) so class-level erasure = key destruction, mirroring Spec §38.6 semantics. Whether `proof` is encrypted-at-rest beyond provider-side encryption is a `security/08` control decision this architecture supports either way.
4. Deletion is lifecycle/policy-driven only; no interactive hard-delete endpoint exists for financial-evidence classes.


---

<a id="src025-s011"></a>

## SRC025-S011 — 8. Hygiene & failure modes

Original source lines 92–95. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Hygiene & failure modes

Orphan sweep (scheduler, `backend/06` template): objects without DB rows past a grace window ⇒ report + policy delete; DB rows whose objects are missing before retention expiry ⇒ P2 integrity alert. Scan-service outage: uploads accept, files stay PENDING (unservable) — ordinary deposit submission may continue with optional proof (Spec §12.9); funding requests with required proof and debt write-off/recovery decisions requiring evidence wait for the required available, scanned evidence. Backlog alarms. Storage outage: uploads fail gracefully with retry UX; reads fail with a non-cacheable error; evidence-independent financial recovery continues. A decision whose owner requires evidence fails closed until the sealed evidence is available and verified; it cannot bypass the requirement during an outage. Signed-URL leak: bounded by TTL + single-object scope; sensitive-class issuance audit gives forensics.


---

<a id="src025-s012"></a>

## SRC025-S012 — 9. Authorization summary

Original source lines 96–99. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Authorization summary

Upload: permissioned per class + entity (agent uploads proof only to own assigned deposit's submission; staff evidence per workbench permissions). Read: entity-level permission each time (§6.1). Admin/list surfaces are permission-filtered DB queries — storage listing APIs are never exposed to users.


---

<a id="src025-s013"></a>

## SRC025-S013 — 10. Observability

Original source lines 100–103. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Observability

Metrics: uploads by class/outcome, scan latency + backlog, QUARANTINED count (security signal feed), signed-URL issuance rates by class, orphan/missing counts from hygiene, storage error rates. Alerts: scan backlog age, QUARANTINED spike, integrity-alert (missing object), storage error-rate threshold (Health Center, Spec §36).


---

<a id="src025-s014"></a>

## SRC025-S014 — 11. Tests / acceptance criteria

Original source lines 104–107. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Tests / acceptance criteria

Key-layout property test (every issued key parses to the schema; tenant segment always present); cross-tenant read attempt via forged entity id ⇒ uniform-404 (`qa/07` extension); signed-PUT abuse tests (wrong type/size/key rejected); PENDING-unservable test; QUARANTINED-unservable + signal test; lifecycle test (expired object ⇒ row renders "expired", flows unaffected); offboarding export/purge rehearsal test; storage-outage chaos case (`qa/12`): evidence-independent flows complete, while evidence-required decisions remain pending without lost state or duplicate effects. Acceptance: every file touchpoint in `/frontend` and `/domains` docs resolves to a class in §3 (docs-lint sweep at Batch 16 audit).


---

<a id="src025-s015"></a>

## SRC025-S015 — 12. Open decisions

Original source lines 108–111. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Open decisions

Retention values per class (ODR §50.8); proof at-rest encryption depth (security-owner, `security/08`); malware-scanning provider selection (technical, `infrastructure/07` — must run within Laravel Cloud-compatible architecture, `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for native storage/scanning capabilities).


---

<a id="src025-s016"></a>

## SRC025-S016 — 13. Dependencies / implementation notes

Original source lines 112–115. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Dependencies / implementation notes

Deploys in E0 (skeleton + branding) and E6 (proof path). The Files module (`backend/01 §4`) owns this subsystem; feature modules hold only object-key references and call Files' API for intents/URLs — direct storage-SDK usage outside the Files module is a dependency-lint violation (`implementation/02 §3.7` applied to storage).


---

<a id="src025-s017"></a>

## SRC025-S017 — 14. Retained artifacts and evidence bindings

Original source lines 116–119. Mapping: document-level fallback. Review queue: E1.04, E2.07, E4.04, E6.03, E8.01, E8.03, E9.03, E14.07, U1.02, U4.04, U8.03, U9.03, U14.09, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Retained artifacts and evidence bindings

Canonical statement bytes are stored in PostgreSQL (`database/02 §5.19`); downloaded CSV/PDF renderings are disposable exports of a named revision. Their expiry never deletes the canonical revision. Debt evidence has financial-evidence retention and tenant/role filtering; replacing an upload before sealing is allowed, but a submitted payload digest binds the final immutable file version. Later corrections add evidence and audit history rather than overwriting a prior approved attachment.
