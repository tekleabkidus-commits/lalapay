# Source guide — CHANGELOG

Baseline version: **2.1.0**. Classification: **AUDIT**.

Unmodified source: [CHANGELOG.md](../baseline-2.1.0/CHANGELOG.md). SHA-256: `5779f626c2f64acb56ca6621c0d3b84544c47a69b3274043120a3bb2ee6ee7f0`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.01](../../engineering/E00/E0.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC001-S001: Document preamble and metadata](#src001-s001)
- [SRC001-S002: CHANGELOG — Lala Pay Engineering Documentation Library](#src001-s002)
- [SRC001-S003: 2.1.0 — 2026-09-06 — CHG-0008 — Independent-review follow-up](#src001-s003)
- [SRC001-S004: RW-003 historical annotation](#src001-s004)
- [SRC001-S005: Classification consistency found by the new verifier](#src001-s005)
- [SRC001-S006: Changed live files](#src001-s006)
- [SRC001-S007: Historical CHG-0000 baseline](#src001-s007)
- [SRC001-S008: 2.0.0 — 2026-09-06 — CHG-0007 — Integrated six-item update](#src001-s008)
- [SRC001-S009: 1.5.1 — 2026-09-05 — CHG-0006 — Correction release (external contract review RV-001…RV-006)](#src001-s009)
- [SRC001-S010: 1.5.0 — 2026-08-26 — CHG-0005 — Gap batch A/B + feature-toggle framework](#src001-s010)
- [SRC001-S011: 1.4.0 — 2026-08-26 — CHG-0004 — Converged (recheck-3 tail)](#src001-s011)
- [SRC001-S012: 1.3.0 — 2026-08-26 — CHG-0003 — R2 closed](#src001-s012)
- [SRC001-S013: 1.2.0 — 2026-08-26 — CHG-0002 — Recheck closed](#src001-s013)
- [SRC001-S014: 1.1.0 — 2026-08-26 — CHG-0001 — P0 fixed](#src001-s014)
- [SRC001-S015: 1.0.0 — 2026-08-26 — Original library](#src001-s015)

<a id="src001-s001"></a>

## SRC001-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: CHANGELOG
doc_version: 2.1.0
status: AUDIT
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src001-s002"></a>

## SRC001-S002 — CHANGELOG — Lala Pay Engineering Documentation Library

Original source lines 10–15. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# CHANGELOG — Lala Pay Engineering Documentation Library

Format per `implementation/08`. Each release lists changed documents with the bump class; `CHG-nnnn` is the `change_ref` carried in front-matter. Dates are UTC.

---


---

<a id="src001-s003"></a>

## SRC001-S003 — 2.1.0 — 2026-09-06 — CHG-0008 — Independent-review follow-up

Original source lines 16–21. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2.1.0 — 2026-09-06 — CHG-0008 — Independent-review follow-up

Add complete scoped capture bounds, historical correction and horizon/coverage rules, proposed admission/cancellation targets and mandatory measured per-tier ceilings; propagate to database/backend/API, operating procedures, load/concurrency scenarios and release gates. Add repeatable schema/totals/RFC8785/manifest/approval checks and negative regressions. Clarify the canonical root inventory; preserve historical archives.

The MINOR library bump reflects additive normative implementation/verification constraints. No wire-schema or financial-state-machine change is introduced: reconciliation v2 and checkout/callbacks v1 remain, and all 25 money flows and 12 ledger types are retained. Timing defaults are proposals, not benchmarks. All touched financial/security-adjacent text is spec-conformant; the existing closure amendment 14 receives a clarification in ERRATA, not a new frozen-spec rewrite.


---

<a id="src001-s004"></a>

## SRC001-S004 — RW-003 historical annotation

Original source lines 22–32. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### RW-003 historical annotation

Four CHG-0007 metadata-only changes are independently confirmed: reconstructing each prior header with the unchanged current body reproduces its exact archived 1.5.1 SHA-256 (4/4). The header changes include version, status EXPLANATORY→NORMATIVE, date, change_ref and supersedes; the bodies already described their normative roles. Original author rationale: unknown. Retain the delivered history and record this correction; no functional body change is claimed. The full 1.5.1 tree was not available and its broader diff was not rerun. VERIFICATION-RESULTS.json records the exact reconstruction evidence. Future unexplained metadata-only changes fail comparative lint.

| Historical document | Recorded CHG-0007 change | Classification clarification |
|---|---|---|
| infrastructure/01 | 1.0.0 → 2.0.0 | Confirmed metadata-only (archived hash matched); original rationale unknown; unchanged in this release |
| infrastructure/02 | 1.0.0 → 2.0.0 | Confirmed metadata-only (archived hash matched); original rationale unknown; unchanged in this release |
| infrastructure/05 | 1.1.0 → 2.0.0 | Confirmed metadata-only (archived hash matched); original rationale unknown; unchanged in this release |
| infrastructure/06 | 1.0.0 → 2.0.0 | Confirmed metadata-only (archived hash matched); original rationale unknown; unchanged in this release |


---

<a id="src001-s005"></a>

## SRC001-S005 — Classification consistency found by the new verifier

Original source lines 33–78. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### Classification consistency found by the new verifier

The verifier identified 23 older front-matter/body classification mismatches. Two already substantively edited documents (operations/03 and qa/11) have their labels aligned within their existing MINOR change. The other 21 receive explicit PATCH metadata corrections below; no body authority or behavior is newly introduced.

frontend/01 1.0.0 → 1.0.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/02 1.2.0 → 1.2.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/03 1.2.0 → 1.2.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/04 1.2.0 → 1.2.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/05 1.1.0 → 1.1.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/06 1.1.0 → 1.1.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/07 1.0.0 → 1.0.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/08 1.2.0 → 1.2.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/09 1.0.0 → 1.0.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

frontend/10 1.1.0 → 1.1.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

operations/02 1.2.0 → 1.2.1: metadata-only; rationale: align front-matter status OPERATIONAL → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

qa/01 1.0.0 → 1.0.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

qa/02 1.1.0 → 1.1.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

qa/03 1.1.0 → 1.1.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

qa/09 1.2.0 → 1.2.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

qa/10 1.2.0 → 1.2.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

qa/12 1.1.0 → 1.1.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

security/02 1.0.0 → 1.0.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

security/10 1.0.0 → 1.0.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

security/11 1.0.0 → 1.0.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.

security/12 1.1.0 → 1.1.1: metadata-only; rationale: align front-matter status EXPLANATORY → NORMATIVE with this document's already explicit body classification. Body text and existing requirements are unchanged.


---

<a id="src001-s006"></a>

## SRC001-S006 — Changed live files

Original source lines 79–137. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### Changed live files

| Document | Version | Class |
|---|---|---|
| `CHANGELOG.md` | 2.0.0 → 2.1.0 | MINOR (release record) |
| `docs-engineering/00-README-DOCUMENTATION-INDEX.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/97-CONSISTENCY-MATRIX.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/98-OPEN-DECISION-REGISTER.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md` | 1.7.0 → 1.8.0 | MINOR |
| `docs-engineering/api/02-PROVIDER-PUBLIC-API.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/database/02-FULL-DATABASE-SCHEMA.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/database/11-MIGRATION-STANDARDS.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/domains/20-REPORTING.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md` | 1.0.0 → 1.0.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/02-AGENT-PORTAL-UX.md` | 1.2.0 → 1.2.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md` | 1.2.0 → 1.2.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/04-SAAS-ADMIN-UX.md` | 1.2.0 → 1.2.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md` | 1.1.0 → 1.1.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md` | 1.1.0 → 1.1.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md` | 1.0.0 → 1.0.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md` | 1.2.0 → 1.2.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/09-FRONTEND-SECURITY.md` | 1.0.0 → 1.0.1 | PATCH (metadata correction) |
| `docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md` | 1.1.0 → 1.1.1 | PATCH (metadata correction) |
| `docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/implementation/05-DEFINITION-OF-DONE.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/infrastructure/08-OBSERVABILITY.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/infrastructure/10-SCALING-CAPACITY.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/infrastructure/12-SCALE-TARGETS.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/operations/02-HEALTH-CENTER.md` | 1.2.0 → 1.2.1 | PATCH (metadata correction) |
| `docs-engineering/operations/03-RECONCILIATION.md` | 1.5.0 → 1.6.0 | MINOR |
| `docs-engineering/qa/01-QA-STRATEGY.md` | 1.0.0 → 1.0.1 | PATCH (metadata correction) |
| `docs-engineering/qa/02-UNIT-TESTS.md` | 1.1.0 → 1.1.1 | PATCH (metadata correction) |
| `docs-engineering/qa/03-INTEGRATION-TESTS.md` | 1.1.0 → 1.1.1 | PATCH (metadata correction) |
| `docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-engineering/qa/09-SECURITY-TESTS.md` | 1.2.0 → 1.2.1 | PATCH (metadata correction) |
| `docs-engineering/qa/10-FRONTEND-E2E-TESTS.md` | 1.2.0 → 1.2.1 | PATCH (metadata correction) |
| `docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md` | 1.1.0 → 1.1.1 | PATCH (metadata correction) |
| `docs-engineering/security/02-THREAT-MODEL.md` | 1.0.0 → 1.0.1 | PATCH (metadata correction) |
| `docs-engineering/security/10-SECURITY-TESTING-PENTEST.md` | 1.0.0 → 1.0.1 | PATCH (metadata correction) |
| `docs-engineering/security/11-INCIDENT-RESPONSE.md` | 1.0.0 → 1.0.1 | PATCH (metadata correction) |
| `docs-engineering/security/12-SECURE-SDLC.md` | 1.1.0 → 1.1.1 | PATCH (metadata correction) |
| `docs-engineering/spec/ERRATA-V4.4.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-external/integration/01-lalapay-openapi.yaml` | 2.0.0 → 2.1.0 | MINOR |
| `docs-external/integration/02-INTEGRATION-GUIDE.md` | 2.0.0 → 2.1.0 | MINOR |
| `docs-external/integration/03-CERTIFICATION-GUIDE.md` | 2.0.0 → 2.1.0 | MINOR |

**Changed live files: 48.** No new live document or fixture; root inventory remains 160. Added package companions: scripts/verify_documentation.py, scripts/test_verify_documentation.py, scripts/requirements-docs.txt and scripts/README.md. Packaging companions START-HERE, RELEASE-REVIEW and VERIFICATION-RESULTS are current release records. Exact fixtures, frozen spec and archive bytes remain unchanged.

The focused verifier's actual results and omissions are in VERIFICATION-RESULTS.json. Its coverage is narrower than the complete historical docs-lint program. Human architecture/security/business reviews and all application/runtime/provider/deployment evidence remain pending.

---


---

<a id="src001-s007"></a>

## SRC001-S007 — Historical CHG-0000 baseline

Original source lines 138–143. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### Historical CHG-0000 baseline

`CHG-0000` identifies the original 1.0.0 documentation baseline (2026-08-26), including front-matter values written as `CHG-0000 (original library 1.0.0)`. These references are retained on unchanged files. This is a traceability note for pre-existing metadata, not a new claim that the entire original release was tested.

---


---

<a id="src001-s008"></a>

## SRC001-S008 — 2.0.0 — 2026-09-06 — CHG-0007 — Integrated six-item update

Original source lines 144–276. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2.0.0 — 2026-09-06 — CHG-0007 — Integrated six-item update

Correct cap consumption dates and immutable historical windows; replace elapsed-time closure with admitted writer/closer capture; publish immutable statement revisions with one v2 totals contract and durable notices; add policy-controlled debt write-off/full external recovery evidence; add optional direct parent/sub-agent transfers and full corrections through Flow25; extend the existing SaaS dashboard with operational and commercial availability contracts. Two new domain documents and three public JSON fixtures are integrated. Cash-out settlement tracking is not added.

Library MAJOR reflects changed cap/report guard and public reconciliation semantics. Existing v1 checkout/status/callbacks remain; reconciliation v2 migration is explicit. Financial/security schema, permission, UI, runbook and QA consumers are updated together; errata14–21 and DEC025–027 record the scope and unresolved activation inputs. Changed normative/external contracts receive conservative MAJOR bumps; explanatory/operational/audit additions receive MINOR bumps. Frozen spec/historical audit files and archives remain unchanged. Schema/fixture documentation checks and actual validation limits are in audit99 §12 and the packaging verification companion; no application tests or deployment are claimed.

**Changed live files: 120.** Review quorum and production activation evidence remain implementation gates, not invented signatures. New document versions start at 1.0.0. JSON fixture metadata lives in the manifest because payloads must remain exact schema examples (`implementation/08`).

| Document | Version | Class |
|---|---|---|
| `CHANGELOG.md` | 1.5.1 → 2.0.0 | MAJOR (release record) |
| `docs-engineering/00-README-DOCUMENTATION-INDEX.md` | 1.4.1 → 2.0.0 | MAJOR |
| `docs-engineering/01-PRODUCT-DOMAIN-OVERVIEW.md` | 1.4.0 → 1.5.0 | MINOR |
| `docs-engineering/97-CONSISTENCY-MATRIX.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/98-OPEN-DECISION-REGISTER.md` | 1.5.0 → 2.0.0 | MAJOR |
| `docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md` | 1.6.0 → 1.7.0 | MINOR |
| `docs-engineering/api/01-API-ARCHITECTURE.md` | 1.0.1 → 2.0.0 | MAJOR |
| `docs-engineering/api/02-PROVIDER-PUBLIC-API.md` | 1.2.0 → 2.0.0 | MAJOR |
| `docs-engineering/api/03-INTERNAL-API.md` | 1.0.1 → 2.0.0 | MAJOR |
| `docs-engineering/api/04-AGENT-PORTAL-API.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/api/05-BACKOFFICE-API.md` | 1.4.0 → 2.0.0 | MAJOR |
| `docs-engineering/api/07-WEBHOOKS-CALLBACKS.md` | 1.5.0 → 2.0.0 | MAJOR |
| `docs-engineering/api/08-IDEMPOTENCY-STANDARD.md` | 1.3.0 → 2.0.0 | MAJOR |
| `docs-engineering/api/10-API-VERSIONING.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/backend/01-BACKEND-ARCHITECTURE.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/backend/02-LARAVEL-MODULE-STRUCTURE.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` | 1.4.1 → 2.0.0 | MAJOR |
| `docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md` | 1.3.1 → 2.0.0 | MAJOR |
| `docs-engineering/backend/07-TENANT-CONTEXT.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/backend/09-FILE-STORAGE.md` | 1.2.0 → 2.0.0 | MAJOR |
| `docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/database/02-FULL-DATABASE-SCHEMA.md` | 1.5.0 → 2.0.0 | MAJOR |
| `docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md` | 1.4.0 → 2.0.0 | MAJOR |
| `docs-engineering/database/04-DEPOSIT-SCHEMA.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/database/05-WITHDRAWAL-SCHEMA.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/database/06-AGENT-SCHEMA.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/database/07-AUTHORIZATION-SCHEMA.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md` | 1.5.0 → 2.0.0 | MAJOR |
| `docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/database/11-MIGRATION-STANDARDS.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/domains/01-TENANCY.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/02-AGENTS.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/03-AGENT-HIERARCHY.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md` | 1.2.1 → 2.0.0 | MAJOR |
| `docs-engineering/domains/06-PENDING-REVERSALS.md` | 1.2.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/07-DEPOSITS.md` | 1.2.1 → 2.0.0 | MAJOR |
| `docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/10-WITHDRAWALS.md` | 1.4.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md` | 1.3.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/12-ROUTING.md` | 1.3.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/14-RANKING.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/15-FRAUD-RISK.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md` | 1.5.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/20-REPORTING.md` | 1.4.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/21-AUDIT.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/22-SUPPORT-LOOKUP.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/23-EMERGENCY-CONTROLS.md` | 1.2.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md` | 1.2.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md` | 1.0.2 → 2.0.0 | MAJOR |
| `docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md` | new → 1.0.0 | MINOR (new document) |
| `docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md` | new → 1.0.0 | MINOR (new document) |
| `docs-engineering/frontend/02-AGENT-PORTAL-UX.md` | 1.1.1 → 1.2.0 | MINOR |
| `docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/frontend/04-SAAS-ADMIN-UX.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/implementation/02-MODULE-DEPENDENCY-MAP.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/implementation/05-DEFINITION-OF-DONE.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/01-LARAVEL-CLOUD-ARCHITECTURE.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/02-ENVIRONMENTS.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/03-NETWORK-AND-EDGE.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/04-POSTGRESQL-INFRASTRUCTURE.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/07-OBJECT-STORAGE.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/08-OBSERVABILITY.md` | 1.0.1 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/09-BACKUP-DR.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/10-SCALING-CAPACITY.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/infrastructure/12-SCALE-TARGETS.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/operations/01-OPERATIONS-GUIDE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/operations/02-HEALTH-CENTER.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/operations/03-RECONCILIATION.md` | 1.4.1 → 1.5.0 | MINOR |
| `docs-engineering/operations/04-RUNBOOKS.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/operations/06-DATABASE-OUTAGE-RUNBOOK.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/operations/08-QUEUE-BACKLOG-RUNBOOK.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/02-UNIT-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/03-INTEGRATION-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/04-STATE-MACHINE-TESTS.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md` | 1.1.1 → 2.0.0 | MAJOR |
| `docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/qa/09-SECURITY-TESTS.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/qa/10-FRONTEND-E2E-TESTS.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md` | 1.1.0 → 1.2.0 | MINOR |
| `docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/security/03-IAM-RBAC-SECURITY.md` | 1.3.0 → 2.0.0 | MAJOR |
| `docs-engineering/security/04-MULTI-TENANT-ISOLATION.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-engineering/security/05-FINANCIAL-SECURITY.md` | 1.3.0 → 2.0.0 | MAJOR |
| `docs-engineering/security/06-API-WEBHOOK-SECURITY.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/security/12-SECURE-SDLC.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-engineering/spec/ERRATA-V4.4.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-external/00-EXTERNAL-DOCS-INDEX.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-external/agent/10-AGENT-HANDBOOK.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-external/business/96-BUSINESS-READINESS.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-external/integration/01-lalapay-openapi.yaml` | 1.5.0 → 2.0.0 | MAJOR |
| `docs-external/integration/02-INTEGRATION-GUIDE.md` | 1.3.1 → 2.0.0 | MAJOR |
| `docs-external/integration/03-CERTIFICATION-GUIDE.md` | 1.1.0 → 2.0.0 | MAJOR |
| `docs-external/integration/12-SANDBOX-GUIDE.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-external/integration/13-IFRAME-EMBEDDING-REFERENCE.md` | 1.2.0 → 2.0.0 | MAJOR |
| `docs-external/integration/14-API-VERSIONING-POLICY.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-external/integration/fixtures/customization-exception-final-v2.json` | new → 1.0.0 | MINOR (new fixture) |
| `docs-external/integration/fixtures/five-withdrawals-final-v2.json` | new → 1.0.0 | MINOR (new fixture) |
| `docs-external/integration/fixtures/zero-activity-final-v2.json` | new → 1.0.0 | MINOR (new fixture) |
| `docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md` | 1.0.0 → 2.0.0 | MAJOR |
| `docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md` | 1.1.0 → 2.0.0 | MAJOR |

---


---

<a id="src001-s009"></a>

## SRC001-S009 — 1.5.1 — 2026-09-05 — CHG-0006 — Correction release (external contract review RV-001…RV-006)

Original source lines 277–282. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1.5.1 — 2026-09-05 — CHG-0006 — Correction release (external contract review RV-001…RV-006)

Six confirmed defects in the 1.5.0 additions corrected; full record and per-finding table in `99 §11`. **Changed:** `domains/20` 1.3.0→1.4.0 (§2.9 visibility horizon G + day-closure protocol — RV-001) · `api/02` 1.1.0→1.2.0 (horizon-capped window, persisted statement artifact, settled `totals` schema — RV-001/006) · `domains/24` 1.1.0→1.2.0 (`cap_day` relocated to consumption rows; `delta_cap_day` — RV-004) · `domains/29` 1.0.0→1.1.0 (digest-before-seal; APPROVED exits with atomic approval settlement; enforceable proof blocklist — RV-002/003/005) · `backend/09` 1.1.0→1.2.0 (digest at upload-persist; byte-stable proof objects — RV-002) · `database/02` 1.4.0→1.5.0 (cap_day moves to `deposit_assignments`/`withdrawal_assignments`; `delta_cap_day`; `funding_proof_blocklist`) · `98` 1.4.0→1.5.0 (DEC-023 amended; DEC-024) · `99` 1.5.0→1.6.0 (§11) · qa/08 1.0.0→1.1.0 (statement fixture) · PATCH: `backend/04` 1.4.1, `backend/05` 1.3.1, `database/01` 1.1.1, `database/04` 1.1.1, `database/05` 1.1.1, `database/07` 1.1.1, `database/10` 1.1.1, `database/11` 1.1.1, `frontend/02` 1.1.1, `qa/04` 1.1.1, `qa/05` 1.1.1, `qa/06` 1.1.1, `operations/03` 1.4.1, `97` 1.1.1, `00-README` 1.4.1 · external: OpenAPI 1.4.0→1.5.0 (in-file 1.2.0), `integration/02` 1.3.1. Manifest regenerated at release 1.5.1.

---


---

<a id="src001-s010"></a>

## SRC001-S010 — 1.5.0 — 2026-08-26 — CHG-0005 — Gap batch A/B + feature-toggle framework

Original source lines 283–378. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1.5.0 — 2026-08-26 — CHG-0005 — Gap batch A/B + feature-toggle framework

**Added (MINOR):** `security/13-DEFAULT-ROLE-TEMPLATES` · `domains/24-LIMITS-CAPS-AND-TIME-WINDOWS` (DEC-017 day boundary; `cap_day` column) · `backend/11-MONEY-SCALE-AND-ROUNDING` (`currencies` catalog, `Money` VO, HALF_UP) · `infrastructure/12-SCALE-TARGETS` (DEC-013 interim envelopes) · `implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL` + this file · `domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS` (DEC-020) · `domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING` (DEC-010 resolved technically) · `domains/27-PLAYER-WITHDRAWAL-CANCEL` (feature `player_withdrawal_cancel`) · `domains/28-TENANT-FEATURE-TOGGLES` (feature catalog and gating model).
**Changed (MINOR):** `domains/23-EMERGENCY-CONTROLS` 1.1.0 → 1.2.0 (agent, threshold, rail scopes per Spec §21).
**Integration edits required by this batch (listed in `LIBRARY-ADDENDA-1.5.0.md`, each MINOR/PATCH):** `00-README` (tree, §3 owners, §7 glossary, §9 tracker, count), `97` rows, `98` DEC-016…DEC-021, `99 §10`, `spec/ERRATA-V4.4.md` entries 6–9, `database/02` (§5.15 feature tables; `cap_day`, `provider_reversal_*` columns; `currencies`), `database/06 §5`, `database/10 §4` R17–R20, `database/11` note on `database/01 §10` amendment, `backend/04` Flow 8 cap-lock note, `domains/10 §5/§6/§8` (player cancel; `PROVIDER_HOLD_REVOKED` cause), `domains/11 §7` (`PLAYER_CANCELLED_SYSTEM`, `PROVIDER_HOLD_REVOKED_SYSTEM`), `domains/12` (`emergency_stopped` gate; cap lock note), `domains/19 §5` (reversal/revocation capabilities), `domains/20` (control-total family), `api/01 §2` (defers scale to `backend/11`), `api/06` (cancel endpoint), `api/07` (reversal/revocation inbox classes; `cancel_origin`), `api/09` (`SOD_CONFLICT`), OpenAPI (`Money` pattern, `cancel_origin`), `security/03` (register pointer), `operations/03` (rows), `docs-external/02/13` regenerated.
**Items 10 and 11 — authored in this release (integration session, same CHG-0005):** `domains/29-AGENT-FUNDING-REQUESTS` 1.0.0 (features `agent_topup_requests`/`agent_cashout_requests`; `float_funding_requests` in `database/02 §5.16`; Flow 17/18 actor paths; DEC-022; errata 12) · `api/02-PROVIDER-PUBLIC-API` §7–§12 (feature `tenant_reconciliation_feed`; `GET /v1/transactions`, `GET /v1/statements/{day}`; DEC-023; errata 13). The package's earlier "not in this release" reservation is superseded.

**Reconciled edit list (actual owners edited by the integration, path · old→new · class).** Differences from the expected list above: additionally edited — `domains/02` (disposition matrix rows), `domains/03/04/14/21` and `frontend/03`, `api/03` (shorthand → canonical permission strings, PATCH), `api/04`/`api/05`/`api/08` (funding-request, feature, float-control endpoints; Kind-2 note), `frontend/02/05/08`, `implementation/01/03/05`, `qa/04–07/09–11` (obligations written into the qa files), `operations/04` (RB-L/RB-M), `database/01/03/07/11`, `domains/13/16`, `docs-external/00/03/04/08/10` and the OpenAPI; accepted documents edited for cause: `domains/24` 1.1.0 (CONFLICT-001), `security/13` 1.1.0 (CONFLICT-005), `domains/28` 1.0.1 (CONFLICT-004). `docs-external/13` unchanged. `99` 1.5.0 carries the batch record (§10).

| Document | Version | Class |
|---|---|---|
| `docs-engineering/00-README-DOCUMENTATION-INDEX.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/97-CONSISTENCY-MATRIX.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/98-OPEN-DECISION-REGISTER.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/api/01-API-ARCHITECTURE.md` | 1.0.0 → 1.0.1 | PATCH |
| `docs-engineering/api/02-PROVIDER-PUBLIC-API.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/api/03-INTERNAL-API.md` | 1.0.0 → 1.0.1 | PATCH |
| `docs-engineering/api/04-AGENT-PORTAL-API.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/api/05-BACKOFFICE-API.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/api/06-IFRAME-API.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/api/07-WEBHOOKS-CALLBACKS.md` | 1.4.0 → 1.5.0 | MINOR |
| `docs-engineering/api/08-IDEMPOTENCY-STANDARD.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/api/09-ERROR-CATALOG.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/backend/09-FILE-STORAGE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/database/02-FULL-DATABASE-SCHEMA.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/database/06-AGENT-SCHEMA.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/database/07-AUTHORIZATION-SCHEMA.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md` | 1.4.0 → 1.5.0 | MINOR |
| `docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/database/11-MIGRATION-STANDARDS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/domains/02-AGENTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/domains/03-AGENT-HIERARCHY.md` | — → 1.0.0 | PATCH |
| `docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md` | — → 1.0.0 | PATCH |
| `docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md` | 1.2.0 → 1.2.1 | PATCH |
| `docs-engineering/domains/07-DEPOSITS.md` | 1.2.0 → 1.2.1 | PATCH |
| `docs-engineering/domains/09-MANUAL-DEPOSITS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/domains/10-WITHDRAWALS.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/domains/12-ROUTING.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/domains/13-PRESENCE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/domains/14-RANKING.md` | — → 1.0.0 | PATCH |
| `docs-engineering/domains/15-FRAUD-RISK.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/domains/16-TELEGRAM.md` | 1.0.0 → 1.0.1 | PATCH |
| `docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md` | 1.4.0 → 1.5.0 | MINOR |
| `docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md` | 1.4.0 → 1.5.0 | MINOR |
| `docs-engineering/domains/20-REPORTING.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/domains/21-AUDIT.md` | — → 1.0.0 | PATCH |
| `docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md` | 1.0.0 → 1.0.1 | PATCH |
| `docs-engineering/frontend/02-AGENT-PORTAL-UX.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/implementation/05-DEFINITION-OF-DONE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/operations/03-RECONCILIATION.md` | 1.3.0 → 1.4.0 | MINOR |
| `docs-engineering/operations/04-RUNBOOKS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md` | 1.4.0 → 1.5.0 | MINOR |
| `docs-engineering/qa/04-STATE-MACHINE-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/09-SECURITY-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/10-FRONTEND-E2E-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/security/03-IAM-RBAC-SECURITY.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/security/05-FINANCIAL-SECURITY.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-engineering/security/06-API-WEBHOOK-SECURITY.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/spec/ERRATA-V4.4.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-external/00-EXTERNAL-DOCS-INDEX.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-external/agent/10-AGENT-HANDBOOK.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-external/integration/01-lalapay-openapi.yaml` | 1.3.0 → 1.4.0 | MINOR |
| `docs-external/integration/02-INTEGRATION-GUIDE.md` | 1.2.0 → 1.3.0 | MINOR |
| `docs-external/integration/03-CERTIFICATION-GUIDE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md` | 1.0.0 → 1.1.0 | MINOR |
| `docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md` | 1.4.0 → 1.5.0 | MINOR |
| `docs-engineering/database/04-DEPOSIT-SCHEMA.md` | 1.0.0 → 1.1.0 | MINOR (sub-owner mirror of §5.5/§5.6 columns) |
| `docs-engineering/database/05-WITHDRAWAL-SCHEMA.md` | 1.0.0 → 1.1.0 | MINOR (sub-owner mirror; revoke-cause / actor_type values) |
| `docs-engineering/backend/02-LARAVEL-MODULE-STRUCTURE.md` | 1.0.0 → 1.1.0 | MINOR (module inventory) |
| `docs-engineering/implementation/02-MODULE-DEPENDENCY-MAP.md` | 1.0.0 → 1.1.0 | MINOR (layer placement + architecture-test rules) |
| `docs-engineering/frontend/04-SAAS-ADMIN-UX.md` | 1.0.0 → 1.1.0 | MINOR (feature boundaries, rail/threshold scopes) |
| `docs-engineering/operations/02-HEALTH-CENTER.md` | 1.0.0 → 1.1.0 | MINOR (panels) |
| `docs-engineering/infrastructure/08-OBSERVABILITY.md` | 1.0.0 → 1.0.1 | PATCH (metric index) |
| `CHANGELOG.md` | — → 1.5.0 | (this file) |

**Post-verification corrections (folded into 1.5.0 before publication — `99 §10`):** R4-001 DDL relocation (`database/02` §3.1/§5.15 gain the `currencies` and feature-toggle DDL + `tenants.operating_currency` FK; `backend/11` 1.0.0 → 1.0.1 and `domains/28` 1.0.1 → 1.0.2 cite, PATCH); R4-002 proof-digest predicate + `rejection_resubmittable` (`database/02 §5.16`, `domains/29 §4/§6`, `frontend/02 §6A`, `qa/05`); R4-003 gate recorded in `99 §10`. Documents first published in 1.5.0 keep their listed version (content pre-publication).

**Manifest:** `docs-engineering/archive/docs-manifest.json` — 155 documents (136 engineering incl. `spec/`, 18 external, root CHANGELOG), library release 1.5.0.


---

<a id="src001-s011"></a>

## SRC001-S011 — 1.4.0 — 2026-08-26 — CHG-0004 — Converged (recheck-3 tail)

Original source lines 379–382. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1.4.0 — 2026-08-26 — CHG-0004 — Converged (recheck-3 tail)

**Changed:** `domains/19` (`transaction_list` capability) · `database/08` (column) · `api/07` (`provider_finality` envelope field, `withdrawal.exception_resolved`) · `domains/17` (event registry additions) · `operations/09` (live-hold-after-failed-re-confirm runbook line) · `01-overview`, `99 §2/§9` (ten entry types; convergence record). Vendored `spec/LALAPAY-AUDIT-RECHECK-3.md`.


---

<a id="src001-s012"></a>

## SRC001-S012 — 1.3.0 — 2026-08-26 — CHG-0003 — R2 closed

Original source lines 383–386. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1.3.0 — 2026-08-26 — CHG-0003 — R2 closed

**Changed (MAJOR on financial owners):** `database/03` (`ck_ledger_sign` + `ck_finality_refs` extended for `WITHDRAWAL_EXCEPTION_CREDIT`) · `backend/04 §29A` (Exit B stays `EXCEPTION_REVIEW`; `EXCEPTION_REVIEW → CONFIRMED`; credit-type exclusivity; §30.1 row) · `domains/10 §5/§12` (legal set; stale ADJUSTMENT_CREDIT sentence removed) · `api/09` (provider-facing `provider_finality`, DEC-014 refined) · `operations/03` (detection-only rewrite, R2-005) · `database/02` (`UNIQUE (reference)` on all three request tables; `hold_disposition` comment) · `00-README §7` (exception branch; ten types) · `api/05 §7` · OpenAPI (`provider_finality`, `withdrawal.exception_resolved`) · `98`, `99 §8`.


---

<a id="src001-s013"></a>

## SRC001-S013 — 1.2.0 — 2026-08-26 — CHG-0002 — Recheck closed

Original source lines 387–390. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1.2.0 — 2026-08-26 — CHG-0002 — Recheck closed

**Added:** `spec/ERRATA-V4.4.md` (R-001). **Changed (MAJOR):** `backend/04` (§29A Flow 24 with hold-disposition branching P1-011; stale-IN_FLIGHT owner statement; Flow 17 Kind-2; §30.2 rows) · `database/03` (`WITHDRAWAL_EXCEPTION_CREDIT`; `ux_ledger_operation_ref` without entry_type; §12 registry outcome table MR-017) · `database/02` (`hold_disposition`; payout-ref CHECK; typed tenant settings R-005/DEC-005/P1-007) · `domains/07` (FAILED_PROVIDER reachability/disposition, DEC-006) · `domains/10` (§5 note; §12 defers to `backend/04`) · `domains/11` (`HOLD_HORIZON_SYSTEM`) · `domains/12` (hold-horizon gate) · `domains/20` (time basis) · `api/07` (callback content guard INV-020) · `api/08` (staff Kind-2) · `api/09` (EXCEPTION projection DEC-014) · `backend/05` (four scheduler rows incl. disposition sweep) · `operations/03` (P2-015) · `security/03` (dual marking) · `security/05` (A6 note) · `domains/05/06` (wording) · `00-README §3/§9` (24 flows; errata) · `docs-external/02/13` (postMessage contract regenerated from `domains/18 §7`) · `98` (DEC-014/015), `99 §7`.


---

<a id="src001-s014"></a>

## SRC001-S014 — 1.1.0 — 2026-08-26 — CHG-0001 — P0 fixed

Original source lines 391–394. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1.1.0 — 2026-08-26 — CHG-0001 — P0 fixed

**Added:** `spec/agent_payment_platform_authoritative_v4_4_Final.md` (BLOCKER-001), `spec/LALAPAY-DOCUMENTATION-AUDIT-REPORT.md`. **Changed (MAJOR):** `backend/04` (Flows 21/23 AVAILABLE guard — P0-001) · `database/03` (tenant-scoped `ux_ledger_finality`; `operation_reference` + `ux_ledger_operation_ref` — P0-002/003) · `database/02` (ULID reference rule; `idempotency_records` scope redesign; `hold_expires_at`; EXCEPTION statuses; recovery index incl. IN_FLIGHT — P0-002/003/004, P1-001) · `database/08` (capability columns — P1-006) · `domains/19` (`hold_lifetime_seconds`, `hold_renewal_supported`) · `domains/10 §12` (hold horizon; Flow 24 draft) · `domains/23` (PROCESSING ⇒ freeze — P0-005) · `domains/05/06` (AVAILABLE basis) · `infrastructure/05` (queue-loss claim corrected) · `00-README §9`, `98 §7–§8` (DEC-001…013, D-L3…D-L12), `99 §6`.


---

<a id="src001-s015"></a>

## SRC001-S015 — 1.0.0 — 2026-08-26 — Original library

Original source lines 395–397. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1.0.0 — 2026-08-26 — Original library

122 engineering + 18 external documents; `99` verdict PASS (consistency). Audited the same day: 6 P0-class findings (BLOCKER-001, P0-001…P0-005), 10 P1, 12 P2, 5 P3 — see `spec/LALAPAY-DOCUMENTATION-AUDIT-REPORT.md`.
