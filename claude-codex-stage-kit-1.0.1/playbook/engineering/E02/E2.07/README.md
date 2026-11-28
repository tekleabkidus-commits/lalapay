# E2.07 — Implement private Files service, immutable evidence and scanned availability

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver the reusable Files module for proof, branding, export and evidence classes, with authorized upload/completion/read contracts, synchronous digest sealing, asynchronous scanning and policy-governed retention.

Parent stage: [E2](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E2.06](../E2.06/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Files-owned upload-intent, completion and current entity-authorized read/download services; no direct storage SDK usage in feature modules.
- [ ] Private environment-separated buckets and least-privilege runtime, lifecycle/hygiene and scan-role policies with exact environment/class/tenant/entity/UUID keys.
- [ ] Immutable file-version metadata and authoritative persisted-byte SHA-256 returned at completion, independently of asynchronous scan state.
- [ ] UPLOADED/PENDING, AVAILABLE/PASSED and QUARANTINED/FAILED lifecycle handling, idempotent scan jobs and backlog recovery.
- [ ] Owner-specific proof/evidence availability gates and immutable digest bindings for funding, debt/recovery, reviews and certification artifacts.
- [ ] Class-based retention/orphan/missing-object controls, reference-preserving expiry, sensitive-access audit and operational metrics.

## Implementation procedure

1. Register only the proof, branding, export and evidence classes from backend/09. Proof and externally sourced evidence require scanning, branding follows its upload-time scan policy, and internally generated exports use the documented no-malware-scan path after successful generation. Classify sensitive proof/evidence as C3 and resolve permission from the referencing entity/action rather than inventing a blanket Files permission; client uploads cannot masquerade as internally generated exports.
2. Provision one private bucket per canonical infrastructure plane with public access blocked, provider encryption and the documented role split: runtime has no LIST/DELETE, lifecycle has policy-prefix LIST/DELETE and scan workers can read sealed pending objects. Use write-once UUID keys with environment, class, authenticated tenant and entity binding; original filenames remain safe metadata.
3. Authorize upload initiation against current tenant, actor and owning entity/assignment, validate class/type/size/rate limits and return a short-lived signed PUT bound to the exact destination, content type and size ceiling, or the documented small direct-upload path. Do not enable anonymous branding or generic user storage listing.
4. At upload completion, inspect actual persisted bytes and size/MIME/content rather than trusting headers or client hashes. Perform required validation, image re-encoding/EXIF removal and permitted transformations before sealing the final persisted object/version. Compute authoritative SHA-256 synchronously over those final immutable bytes and persist/return the digest with the completion receipt.
5. Treat completion and scan availability as separate facts: a sealed upload is UPLOADED with scan_status PENDING and a usable digest for owner payload binding, but it is not servable or sufficient for an owner requiring AVAILABLE evidence. Duplicate completion of the same intent returns the same immutable file/version/digest without replacing bytes or generating a different bound receipt.
6. Persist scan work through the durable DB/outbox contract and execute on the maintenance scan lane once E5 transport is integrated. Scan the exact sealed bytes and mark PASSED/AVAILABLE or FAILED/QUARANTINED; scanners never rewrite digest-bound proof/evidence. A desired post-sealing transform quarantines it; permitted branding derivatives use new keys.
7. Enforce each source workflow's exact evidence checkpoint. Ordinary deposit optional-proof outage behavior may continue as its owner allows. Funding submission waits for completed upload and its authoritative digest, but may proceed while scanning is PENDING; funding review and approval require supplied proof to be AVAILABLE, and QUARANTINED automatically rejects with the source-defined non-resubmittable blocklist behavior. A permitted proofless funding request uses the canonical null digest. Frozen/debt/recovery and other evidence-required actions wait for AVAILABLE at their own documented checkpoint. Immutable approval payloads bind the sealed version/digest and later corrections add evidence rather than overwriting it.
8. Authorize each new download issuance against current tenant, referencing entity, actor and sensitive-view/export policy. Serve only AVAILABLE objects with short-lived single-object signed GET URLs; generated exports are requester-bound and branding uses a bounded private delivery policy. Audit sensitive URL issuance while redacting URLs, object credentials and raw PII from logs, errors and browser-persistent storage.
9. Apply approved per-class retention values and any retained reference, submitted proof/evidence, pending case, legal/offboarding or artifact-lifetime obligations before lifecycle deletion; missing policy values remain explicit decisions, never guessed short TTLs. Preserve DB reference trails and expired-state rendering. Statement canonical bytes/revisions remain in PostgreSQL even when a named-revision CSV/PDF rendering expires.
10. Implement grace-window orphan reporting/policy deletion, premature missing-object integrity alerts, prefix-scoped audited offboarding export/purge and scan/storage outage recovery. Reconcile PENDING backlog and safely replay duplicate scan/completion jobs, distinguishing an identical proof digest used in another source from permission to merge file identities or bypass fraud checks.
11. Record upload, scan, quarantine, issuance, backlog, storage and lifecycle metrics. Prove the selected storage/scanning platform supports the required controls before enabling real uploads; E1 branding remains an interface-only contract until these controls are available, and production scan/cleanup acceptance additionally requires the E5 worker integration.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E2.07-AC01 | Anonymous GET/LIST on every bucket fails; runtime cannot LIST/DELETE and lifecycle rights cannot delete outside approved prefixes. | NOT RUN |
| E2.07-AC02 | A forged cross-tenant entity/key, wrong environment prefix or different assignment cannot obtain upload or download authorization; foreign and nonexistent entities return uniform safe not-found behavior. | NOT RUN |
| E2.07-AC03 | A signed PUT used for another key, oversized content or disallowed actual MIME/content is rejected and cannot create an AVAILABLE file. | NOT RUN |
| E2.07-AC04 | Completion computes SHA-256 from final stored bytes after allowed pre-sealing transformation; a false client digest is never authoritative, and the digest exists before the asynchronous scanner finishes. | NOT RUN |
| E2.07-AC05 | Repeating upload completion produces the same file/version/digest receipt; attempting to replace sealed bytes or rebind that receipt to different content fails. | NOT RUN |
| E2.07-AC06 | PENDING and QUARANTINED objects cannot be downloaded or pass a checkpoint requiring AVAILABLE. Funding can submit with a sealed authoritative digest while scan is PENDING, but cannot enter review or approve supplied proof until AVAILABLE; quarantine automatically rejects with the required non-resubmittable digest blocklist and security signal. A configured proofless request requires no nonexistent file. | NOT RUN |
| E2.07-AC07 | Scanner outage leaves uploads sealed and pending with backlog alarms: an owner-permitted optional-proof deposit path remains usable, while required funding/debt/recovery decisions wait without losing their draft or creating duplicate effects. | NOT RUN |
| E2.07-AC08 | A scanner that wants to rewrite sealed proof bytes must quarantine rather than mutate them; a legitimate branding derivative uses another immutable key and leaves the original digest unchanged. | NOT RUN |
| E2.07-AC09 | Permission revocation after upload denies every new signed-URL issuance; issued links remain bounded by their configured short TTL and cannot fetch another object. Sensitive issuance is audited without logging the signed URL. | NOT RUN |
| E2.07-AC10 | Identical proof bytes in separate authorized submissions retain distinct entity/file bindings and can feed duplicate-evidence signals; they do not expose another tenant's file or automatically establish valid funding. | NOT RUN |
| E2.07-AC11 | Retention expiry preserves the DB reference and expired UI state, pending retained evidence is not prematurely purged, and deleting a disposable statement export leaves its canonical PostgreSQL revision/digest intact. | NOT RUN |
| E2.07-AC12 | Storage loss before approved retention raises an integrity alert; orphan cleanup waits its grace/policy checks and scan/completion retries after worker restart are idempotent. | NOT RUN |
| E2.07-AC13 | Storage outage returns safe non-cacheable read/upload errors; evidence-independent financial recovery continues while evidence-required actions fail closed at their documented checkpoint. | NOT RUN |
| E2.07-AC14 | A browser upload cannot claim the internally generated export exemption; a valid requester-authorized generated export becomes available only after successful generation with its revision metadata, while expiry removes no canonical statement data. | NOT RUN |

## UI and cross-team handoff

- Provide authorized file-class/size/type constraints, upload intent/progress/completion digest, scanning, available, quarantine, failed upload, expired and missing-integrity states.
- Separate Uploaded and Processing from Ready to use; explain a mandatory evidence blocker without a bypass, preserve draft data during scan/storage outage and allow optional-proof continuation only when the source workflow allows it.
- Evidence previews and downloads use current permissioned application endpoints; do not expose raw storage keys, public buckets or reusable long-lived signed URLs.
- Bind approval previews to the immutable file version/digest and show later attachments as new evidence history; exports identify the source statement revision and their own availability/expiry.

## Boundary and prohibited shortcuts

This is the full reusable Files/evidence service, distinct from E4's column-value PII vault. It introduces no public upload/read surface or interactive hard-delete action for financial evidence. E1 branding stays interface-only until this service is ready; E5 supplies running scan/outbox/cleanup transport before runtime file availability and operational completion can be claimed.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../../reference/source-guides/security-08.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../../reference/source-guides/security-09.md) |
| infrastructure/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/07-OBJECT-STORAGE.md) · [Section guide](../../../reference/source-guides/infrastructure-07.md) |
| infrastructure/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) · [Section guide](../../../reference/source-guides/infrastructure-02.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| qa/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) · [Section guide](../../../reference/source-guides/qa-07.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-12.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S010](../../../reference/source-guides/implementation-01.md) | E2 — Identity, IAM/RBAC, dual approval | section-level |
| [SRC139-S096](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.7 Mandatory external transaction ID | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S264](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.5 Proof storage | section-level |
| [SRC139-S282](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.12 File/proof security | section-level |
| [SRC139-S310](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.6 PII Snapshot Retention and Crypto-Erasure | section-level |
| [SRC139-S375](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 48.2 Retention | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
