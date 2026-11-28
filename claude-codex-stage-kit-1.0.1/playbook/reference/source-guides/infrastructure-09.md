# Source guide — infrastructure/09

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/infrastructure/09-BACKUP-DR.md](../baseline-2.1.0/docs-engineering/infrastructure/09-BACKUP-DR.md). SHA-256: `93f767e72ddc52cfcbff75b8ab41abde3a9ce3221b58a4d7dc394fbcbbd48fec`.

Primary planning allocation: [E16](../../engineering/E16/README.md). Consuming work packages: [E16.05](../../engineering/E16/E16.05/README.md), [E18.03](../../engineering/E18/E18.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC096-S001: Document preamble and metadata](#src096-s001)
- [SRC096-S002: INFRASTRUCTURE 09 — BACKUP & DISASTER RECOVERY](#src096-s002)
- [SRC096-S003: Backup inventory, PITR posture, restore procedures, RPO/RTO targets, DR rehearsal, and the financial rules that constrain recovery](#src096-s003)
- [SRC096-S004: 1. What is backed up (normative inventory)](#src096-s004)
- [SRC096-S005: 2. Restore rules (normative — the financial constraints)](#src096-s005)
- [SRC096-S006: 3. RPO / RTO targets](#src096-s006)
- [SRC096-S007: 4. DR rehearsal (normative cadence)](#src096-s007)
- [SRC096-S008: 5. Failure scenarios → procedures](#src096-s008)
- [SRC096-S009: 6. Monitoring](#src096-s009)
- [SRC096-S010: 7. Tests / acceptance criteria](#src096-s010)
- [SRC096-S011: 8. Dependencies](#src096-s011)
- [SRC096-S012: 9. Retained financial evidence added by release 2.0](#src096-s012)

<a id="src096-s001"></a>

## SRC096-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: infrastructure/09
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src096-s002"></a>

## SRC096-S002 — INFRASTRUCTURE 09 — BACKUP & DISASTER RECOVERY

Original source lines 10–10. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# INFRASTRUCTURE 09 — BACKUP & DISASTER RECOVERY

---

<a id="src096-s003"></a>

## SRC096-S003 — Backup inventory, PITR posture, restore procedures, RPO/RTO targets, DR rehearsal, and the financial rules that constrain recovery

Original source lines 11–17. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Backup inventory, PITR posture, restore procedures, RPO/RTO targets, DR rehearsal, and the financial rules that constrain recovery

**Classification:** NORMATIVE for the backup inventory, restore rules, and rehearsal cadence. Managed-service specifics carry V4/V16 register verification (`infrastructure/01 §3`). Outage runbooks (what operators do live): `operations/06–07`; the never-restore-money rule restated from `implementation/07 §7` and owned financially by `operations/03`.
**Source requirements:** Spec §48.1 (reliability/DR), §34, §37.3; `database/01–03`, `infrastructure/02 §2.3`.

---


---

<a id="src096-s004"></a>

## SRC096-S004 — 1. What is backed up (normative inventory)

Original source lines 18–29. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. What is backed up (normative inventory)

| Asset | Mechanism | Frequency/retention | Notes |
|---|---|---|---|
| PostgreSQL (the financial authority) | managed automated backups + **PITR/WAL** (V4 — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for PITR window and cross-region options) | continuous WAL + daily base; retention ≥ the PITR window commitment in §3 | the only asset whose loss is existential |
| Object storage | provider durability + (if V16 offering supports) cross-region replication for `proof`/`evidence` classes | continuous | `export` class explicitly *not* replicated (regenerable) |
| Secret store | provider-managed durability + documented re-issuance procedure per credential class (`security/09`) | — | secrets are re-issuable; the *inventory* of what must exist is the backed-up artifact (committed manifest) |
| Configuration | committed expected-config manifests per environment (`infrastructure/02 §3`) + IaC/platform config exports | per change | restore = re-apply, drift-checked |
| **Not backed up** | Redis (loss-tolerant by design, `infrastructure/05`), queue store contents (outbox re-publishes, `backend/05 §9`), CI artifacts | — | listed to prevent false reliance |

Backups are encrypted at rest, access-controlled as production (restore capability is itself a dangerous permission — break-glass class, `security/09`), and stored with provider-side separation from the primary (`VERIFY` cross-region/account isolation options under V4).


---

<a id="src096-s005"></a>

## SRC096-S005 — 2. Restore rules (normative — the financial constraints)

Original source lines 30–36. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Restore rules (normative — the financial constraints)

1. **A database restore is a platform-level disaster action, never a data-repair tool.** Restoring to revert money movements is prohibited absolutely (`implementation/07 §7`): wrong states go through state-machine recovery, reconciliation mismatch classes, and audited repair policies (`operations/03`) — never through time travel.
2. **Restore target is always a fresh instance**, verified before promotion: ledger full-replay equality (`operations/03`), invariant sweep (Spec §46 checks), schema-drift check against the release's `schema.sql`, row-count sanity per partition register. Promotion to primary happens only after verification passes.
3. **Post-restore financial reconciliation is mandatory before traffic:** the gap between restore point and failure moment is enumerated from external evidence — ProviderOperation journal gaps, provider-side reconciliation (Spec §34.3), inbox replay from providers where supported, and the outbox/DEAD inventory. Transactions in the gap are resolved *forward* through their recovery states (AMBIGUOUS → status lookup → finality), never assumed lost. This is the DR-specific extension of the standing rule that provider timeout ≠ failure.
4. **Object storage restore** never re-serves unscanned content: restored `proof`/`evidence` objects re-enter servable state only with their DB rows' scan status intact (rows and objects restore from the same timeline or the stricter one wins).


---

<a id="src096-s006"></a>

## SRC096-S006 — 3. RPO / RTO targets

Original source lines 37–40. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. RPO / RTO targets

Targets per Spec §48.1 are business commitments; working defaults until the owner confirms (OPEN BUSINESS DECISION — add to ODR): **RPO ≤ 5 minutes** (PITR/WAL-bound; the true financial RPO is further reduced by §2.3's forward-recovery from provider evidence — money finality is reconstructible beyond the WAL point wherever provider journals exist), **RTO ≤ 4 hours** for full-region restore, minutes for instance failover where the managed offering provides HA standby (V4 `VERIFY`). Measured values from each rehearsal are recorded against these targets (`implementation/06 §5` evidence).


---

<a id="src096-s007"></a>

## SRC096-S007 — 4. DR rehearsal (normative cadence)

Original source lines 41–44. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. DR rehearsal (normative cadence)

Quarterly minimum, plus once before first go-live (`implementation/06 §5`): restore latest production backup into the **DR-rehearsal environment** (access-controlled as production — the sole sanctioned production-data restore target, `infrastructure/02 §2.3`), run the §2.2 verification battery, execute one simulated §2.3 gap-reconciliation on seeded gap fixtures, measure RPO/RTO, and file the rehearsal record (findings fix runbooks/automation in the same cycle). Secret-re-issuance and config-re-apply are rehearsed on the same cadence (rotating one credential class per rehearsal).


---

<a id="src096-s008"></a>

## SRC096-S008 — 5. Failure scenarios → procedures

Original source lines 45–54. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Failure scenarios → procedures

| Scenario | Procedure |
|---|---|
| Primary DB instance failure | managed failover/standby (V4) → `operations/06` runbook → post-event integrity sweep |
| Data corruption detected (invariant sweep/P1 drift) | freeze affected scope via emergency controls → forensics on standby copy → repair via audited policies; PITR restore only if corruption is systemic and pre-dates usable state — then full §2 procedure |
| Region-level outage | region restore per §2 with full verification + gap reconciliation before traffic |
| Storage-class loss | replicated classes recover from replica; `export` regenerates; integrity sweep reconciles DB rows vs objects (`backend/09 §8`) |
| Backup-system failure (backups not completing) | page-class alert (§6); the platform is not "up" if it cannot recover — treated with outage severity |


---

<a id="src096-s009"></a>

## SRC096-S009 — 6. Monitoring

Original source lines 55–58. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Monitoring

Backup completion + WAL-archiving lag alerts (failure = page); backup restore-verification job (automated periodic restore-and-verify of the latest backup into an ephemeral instance where platform capabilities permit — V4 `VERIFY`; fallback is the quarterly manual rehearsal as the only verification, explicitly noted as weaker); rehearsal-overdue tracking; restore-capability access audit (any use of the break-glass restore permission pages security).


---

<a id="src096-s010"></a>

## SRC096-S010 — 7. Tests / acceptance criteria

Original source lines 59–62. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Tests / acceptance criteria

Pre-go-live rehearsal completed with recorded RPO/RTO (`implementation/06 §5`); restore-verification battery automated (replay equality, invariant sweep, schema check) and green on rehearsal; gap-reconciliation exercise with seeded AMBIGUOUS fixtures resolves forward correctly; §1 "not backed up" losses simulated in `qa/12` chaos (Redis/queue loss) confirming no financial dependency; restore-permission break-glass path audited end-to-end. Acceptance: V4 (PITR window, HA, cross-region, restore-verify automation) fully resolved in the register; RPO/RTO ODR item filed and owner-confirmed before launch.


---

<a id="src096-s011"></a>

## SRC096-S011 — 8. Dependencies

Original source lines 63–66. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies

`infrastructure/01 §3` (V4/V16), `infrastructure/02` (DR-rehearsal environment), `infrastructure/04` (DB infra), `backend/09` (storage classes), `operations/03` (reconciliation + never-silent-repair), `operations/06` (live outage runbook), `security/09` (restore permissions, secret re-issuance), `implementation/06–07`.


---

<a id="src096-s012"></a>

## SRC096-S012 — 9. Retained financial evidence added by release 2.0

Original source lines 67–71. Mapping: document-level fallback. Review queue: E16.05, E18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Retained financial evidence added by release 2.0

Published statement artifacts and their captures/notices are retained financial evidence, not regenerable disposable exports. Include their canonical bytes, historical day windows, publication pointers and checkpoints in backup and restore integrity verification; this amends §1's export-only exclusion for these classes. This release stores canonical bytes in PostgreSQL; any future immutable object offload must receive evidence-class replication and manifest verification before enablement.

After restore, reconcile posted transfer pairs (including corrections and recipient recovery), written-off obligations/cases, external-recovery evidence, statement revision chains and notice cursors before traffic/publication resumes. Never recreate a historical FINAL revision by querying today's mutable rows. When evidence is unavailable, mark publication unavailable and escalate; do not manufacture the old digest or interpret a missing invoice/receipt as zero.
