# Source guide — implementation/03

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md](../baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md). SHA-256: `84c7f03dede5a61cc29b6e6d1f60bb7a09093fb63c4074924dfd302b2a890d83`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.01](../../engineering/E00/E0.01/README.md), [E0.02](../../engineering/E00/E0.02/README.md), [E0.03](../../engineering/E00/E0.03/README.md), [E0.06](../../engineering/E00/E0.06/README.md), [E2.05](../../engineering/E02/E2.05/README.md), [E3.01](../../engineering/E03/E3.01/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U0.02](../../ui/U00/U0.02/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U0.04](../../ui/U00/U0.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC082-S001: Document preamble and metadata](#src082-s001)
- [SRC082-S002: IMPLEMENTATION 03 — DEVELOPMENT STANDARDS](#src082-s002)
- [SRC082-S003: Binding Laravel/PHP and React/TypeScript coding rules for this platform](#src082-s003)
- [SRC082-S004: 1. Purpose](#src082-s004)
- [SRC082-S005: 2. Backend — Laravel/PHP rules (DS-B)](#src082-s005)
- [SRC082-S006: 3. Frontend — React/TypeScript rules (DS-F)](#src082-s006)
- [SRC082-S007: 4. Testing standards (both stacks)](#src082-s007)
- [SRC082-S008: 5. Code review & merge](#src082-s008)
- [SRC082-S009: 6. Error handling](#src082-s009)
- [SRC082-S010: 7. Observability standards](#src082-s010)
- [SRC082-S011: 8. Edge cases / failure modes](#src082-s011)
- [SRC082-S012: 9. Tests / acceptance criteria](#src082-s012)
- [SRC082-S013: 9.1 Repeatable documentation regressions](#src082-s013)
- [SRC082-S014: 10. Open decisions](#src082-s014)
- [SRC082-S015: 11. Dependencies / implementation notes](#src082-s015)
- [SRC082-S016: 12. Additional release-2.0 standards (CHG-0007)](#src082-s016)

<a id="src082-s001"></a>

## SRC082-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: implementation/03
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src082-s002"></a>

## SRC082-S002 — IMPLEMENTATION 03 — DEVELOPMENT STANDARDS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# IMPLEMENTATION 03 — DEVELOPMENT STANDARDS

---

<a id="src082-s003"></a>

## SRC082-S003 — Binding Laravel/PHP and React/TypeScript coding rules for this platform

Original source lines 11–18. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Binding Laravel/PHP and React/TypeScript coding rules for this platform

**Classification:** NORMATIVE. Violations block merge via the checklists in `implementation/04`.
**Source requirements:** Spec §29 (all), §30.10, §37A.4–37A.6; master prompt §46.
**Depends on:** `backend/02` (structure), `backend/04` (financial pattern — normative owner; restated here only as pointers), `backend/07` (TenantContext), `database/11` (migrations), `api/09` (errors), `frontend/08–09`.

---


---

<a id="src082-s004"></a>

## SRC082-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

One place developers check before writing code. Rules are numbered for citation in reviews ("violates DS-B7"). Where a rule's full semantics live elsewhere, this document states the rule and points to the owner — it never re-specifies.


---

<a id="src082-s005"></a>

## SRC082-S005 — 2. Backend — Laravel/PHP rules (DS-B)

Original source lines 23–70. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Backend — Laravel/PHP rules (DS-B)

**Structure & layering**

- **DS-B1.** Code lives in the module layout of `backend/02`; no business logic in `app/Http` beyond translation between HTTP and Application commands/queries.
- **DS-B2.** Controllers are thin: authenticate → authorize (Policy) → validate (Form Request) → dispatch command/query → map result to response envelope. No queries, no transactions, no provider calls in controllers.
- **DS-B3.** Every mutating endpoint has a dedicated Form Request with explicit `rules()` and explicit field allow-listing; `$request->all()` into models is prohibited; Eloquent `$guarded = []` is prohibited (Spec §37A.4).
- **DS-B4.** Every resource access passes a Policy; deny by default; object-level checks include tenant scope (owner: `security/03`, `backend/08`).
- **DS-B5.** Cross-module access only via the owning module's service API per `implementation/02 §3.7`.

**Financial code**

- **DS-B6.** All money mutation follows the canonical pattern of `backend/04 §4` exactly: pure-DB transaction closures; canonical lock order (`backend/04 §5`); CAS state guards; outbox as the only async trigger written inside the transaction. No exceptions, no "small" shortcuts.
- **DS-B7.** No provider/HTTP/Redis/queue-dispatch/notification calls inside a DB transaction closure (Spec §29.12). Provider calls occur between phases with a ProviderOperation journal row persisted first.
- **DS-B8.** No financial mutation in model observers, queued event listeners, or jobs deserializing Eloquent financial models. Jobs carry IDs + minimal DTOs and re-load under lock (master prompt §46).
- **DS-B9.** Money is a value object (amount decimal string + currency) end-to-end; raw floats for money never exist in any layer; DB columns per `database/02 §3.4`; wire format per Spec §30.10.
- **DS-B10.** Every financial mutation is idempotent per `api/08`; every one writes its audit event(s) and state event(s) in the same commit.
- **DS-B11.** AVAILABLE-float checks appear only via FloatLedger's API — never re-implemented locally (closed check list, Spec §38.5).

**Tenancy & context**

- **DS-B12.** TenantContext per `backend/07`: HTTP/job/scheduler entry points bind it explicitly; tenant-scoped queries without context must throw; SaaSContext usage requires the audited escape hatch + code-owner review.
- **DS-B13.** Tenant identity derives from authenticated credential only; request-supplied tenant identifiers are never trusted (Spec §37.2).

**Configuration, errors, logging**

- **DS-B14.** `env()` only inside `config/*.php`; runtime code reads `config()` (master prompt §46).
- **DS-B15.** All error responses use the `api/09` envelope and stable codes; new codes are added to the catalog in the same PR, never invented ad hoc.
- **DS-B16.** Structured JSON logs with `tenant_id`, `correlation_id`, actor fields; secrets/PII/authorization headers redacted at the logger boundary (Spec §32, §37.3); log calls never interpolate raw request bodies.
- **DS-B17.** Raw SQL only through parameterized builder/bindings; string-concatenated SQL is a merge-blocker (Spec §37A.5). Dynamic ORDER BY/column names go through allow-list maps.

**Queues, jobs, schedulers**

- **DS-B18.** Jobs are idempotent and safe under at-least-once delivery; uniqueness relies on DB constraints/idempotency records, never on queue "unique job" features as financial protection (queue uniqueness is not financial authority, master prompt §4).
- **DS-B19.** Scheduled jobs that touch financial state are singleton-guarded (DB-level advisory/lock pattern per `backend/06`… `backend/05` until 06 exists) and re-entrant.
- **DS-B20.** Outbox consumers dedupe on `event_id`; handlers tolerate duplicates and out-of-order delivery.

**Migrations & schema**

- **DS-B21.** All schema change follows `database/11` (EXPAND→TOLERATE→ENABLE→CONTRACT); migration lint rejects float money columns, native ENUM state machines, and destructive operations on financial tables.
- **DS-B22.** Business logic never lives in DB triggers; triggers are thin immutability guards only (`database/02 §14`).

**Dependencies & language**

- **DS-B23.** Package policy per Spec §29.11: mature/maintained only, minimized count, locked, scanned; nothing abandoned in financial/auth paths; a new package in a financial path requires security-reviewer sign-off.
- **DS-B24.** `declare(strict_types=1)` everywhere; typed properties/returns; PHPStan (or equivalent) at the agreed max practical level in CI; no suppressions on financial modules without justification comments.
- **DS-B25.** Time: always `TIMESTAMPTZ`/UTC via injected clock abstraction and database authority; tenant-local business days for caps and statements follow `domains/24` and `api/02 §8`, using persisted historical settings/window boundaries. Rendering uses the stored window, never current configuration to recalculate historical membership. Transaction-start `now()` alone is not evidence of commit visibility or statement completeness.


---

<a id="src082-s006"></a>

## SRC082-S006 — 3. Frontend — React/TypeScript rules (DS-F)

Original source lines 71–83. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Frontend — React/TypeScript rules (DS-F)

- **DS-F1.** TypeScript `strict` mode; no `any` in financial data paths; API types generated/derived from contracts in `/api` docs, not hand-drifted.
- **DS-F2.** State classification per `frontend/08`: server state via the query layer (cache+invalidation), never duplicated into mutable local stores; financial values are display-only projections — the frontend never computes financial truth (master prompt §4).
- **DS-F3.** Realtime handling per `frontend/06`: events trigger invalidation/refetch or versioned projection application; event payloads are never rendered as authoritative amounts/statuses without version checks.
- **DS-F4.** Every mutation carries the relevant version tokens (assignment_version, reason_version, resource_version); a 409 triggers automatic record refresh + user-visible explanation, never silent retry.
- **DS-F5.** Dangerous actions use the confirmation patterns of `frontend/02–03` (typed amounts, explicit direction wording); double-submit is prevented by disabled-in-flight + server idempotency (the disable is UX, the server is the guard).
- **DS-F6.** Security per `frontend/09`: no `dangerouslySetInnerHTML` (allow-listed sanitizer exceptions only), CSP-compatible code (no inline event handlers/eval), tokens per the session model (no secrets in localStorage), all user content escaped by default.
- **DS-F7.** Accessibility per `frontend/10` is part of DoD, not polish: keyboard paths, focus management, ARIA on custom controls, contrast tokens from the design system.
- **DS-F8.** Money renders through the shared money-formatting utility (currency-aware, decimal-string input); no `parseFloat` on money strings.
- **DS-F9.** Feature code respects permission gates from the shared permission hook/components; hiding a control is UX — the API remains the enforcement (never assume hidden = safe).
- **DS-F10.** i18n/timezone: timestamps arrive UTC and render in the configured display timezone via the shared utility; no client-local implicit conversions in reports.


---

<a id="src082-s007"></a>

## SRC082-S007 — 4. Testing standards (both stacks)

Original source lines 84–90. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Testing standards (both stacks)

- **DS-T1.** Test placement per `backend/02` (`tests/Unit|Feature|Integration|Concurrency|Security|Contract|Property`); suite content owned by `/qa` docs.
- **DS-T2.** A PR that changes a state machine updates `qa/04` matrix tests in the same PR; a PR that changes a financial flow updates/extends `qa/05–06` coverage in the same PR (roadmap principle E-invariants-ship-with-epic).
- **DS-T3.** Tests never sleep-and-hope for concurrency: use the barrier/latch harness from `qa/06`.
- **DS-T4.** Factories never generate cross-tenant object graphs accidentally: factory defaults derive all children from one tenant seed.


---

<a id="src082-s008"></a>

## SRC082-S008 — 5. Code review & merge

Original source lines 91–94. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Code review & merge

Review requirements, per-PR-type checklists, and blocking rules are owned by `implementation/04`. Standards here are the *content* those checklists verify.


---

<a id="src082-s009"></a>

## SRC082-S009 — 6. Error handling

Original source lines 95–98. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Error handling

Exception taxonomy and mapping to the error envelope are owned by `backend/10` and `api/09`. Standards: domain exceptions are typed and carry stable codes; catch-and-log-and-continue around financial operations is prohibited; AMBIGUOUS provider outcomes propagate as AMBIGUOUS, never mapped to failure (Spec §30.2).


---

<a id="src082-s010"></a>

## SRC082-S010 — 7. Observability standards

Original source lines 99–102. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Observability standards

Every new financial flow lands with: metrics per `infrastructure/08` naming, correlation-ID propagation across HTTP→job→provider-call→audit, and log events at state transitions. Dashboards/alerts wiring completes the epic (`implementation/01 §5`).


---

<a id="src082-s011"></a>

## SRC082-S011 — 8. Edge cases / failure modes

Original source lines 103–106. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Edge cases / failure modes

Mixed-version rollout tolerance: readers handle unknown status strings safely (Spec §29.15.3); event consumers tolerate older schema_versions per `domains/17`. Deployment-window rules per `infrastructure/11`.


---

<a id="src082-s012"></a>

## SRC082-S012 — 9. Tests / acceptance criteria

Original source lines 107–110. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Tests / acceptance criteria

CI encodes: PHPStan level, dependency lint (`implementation/02`), migration lint, secret scan, SAST, frontend type-check + lint + a11y smoke, the **docs-lint** suite (`implementation/08 §6`: front-matter, bump-on-hash-change, CHANGELOG entry, errata linkage, `97` rows, count = manifest, the `99 §2` mechanical checks incl. permission strings vs `security/13 §7` and feature keys vs `domains/28 §3`; `docs-engineering/archive/` is excluded from front-matter validation — tombstone header instead), and the **money lints** (`backend/11 §4`: no `float` in `Money`/`Rate`/`Percent` signatures; no `bc*` calls outside `Kernel/Shared/Money`; no feature check outside the single `FeatureGate`, `domains/28 §9`). A rule without a CI encoding is verified by the matching checklist item in `implementation/04`; every DS rule maps to one or the other (mapping row in `97-CONSISTENCY-MATRIX.md`).


---

<a id="src082-s013"></a>

## SRC082-S013 — 9.1 Repeatable documentation regressions

Original source lines 111–124. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 9.1 Repeatable documentation regressions

`scripts/verify_documentation.py` is a package companion, excluded from the live document count but covered by the package hash inventory (`implementation/08 §5`). Run it for each documentation release and whenever the OpenAPI, fixtures, manifest/version conventions or shared approval vocabulary changes. From the package root, use `python scripts/verify_documentation.py --baseline <previous-package-root> --json <report-path>`; `--root` can select another package explicitly, otherwise the script's enclosing package is used. Dependency requirements are recorded with the script. Diagnostic `--skip-hashes` or `--skip-package-inventory` runs cannot constitute a full package-integrity PASS. Any previous-package comparison names its baseline. Missing dependencies, unresolved schema references or failed checks return failure; a missing baseline is explicitly NOT_RUN for comparative checks. The recorded result lists the implemented checks and their actual outcomes without treating this focused tool as the full existing docs-lint suite or as runtime financial certification.

The following independent checks are required:

1. **Inventory and version history (RW-002/003).** Read only the root live manifest; compare its release, count, unique paths, metadata and hashes with the live tree and `00-README`. Check the separate package-wide inventory and exclusions. Apply `implementation/08 §4`'s body-versus-metadata comparison against the named baseline. Regression mutations cover historical-manifest substitution, misclassified archive/tool files, a missing companion hash and an unexplained metadata-only bump; retaining the historical archive and a recorded metadata exception are positive controls.
2. **Wire schema, before arithmetic (RW-004).** Parse `docs-external/integration/01-lalapay-openapi.yaml`, resolve its internal references and validate all three `integration/fixtures/*-final-v2.json` responses against the applicable statement schema. Fail on an invalid FINAL/null-totals example, malformed money/required fields, or forbidden canonical row fields. Also check their embedded OpenAPI examples against the corresponding fixture content where provided; valid JSON alone is insufficient.
3. **Rows to totals, before hashing (RW-004).** Independently derive `row_count` and every deposit/withdrawal count and amount from the fixture rows using exact decimal arithmetic and the direction/status/provider-finality rules in `api/02 §8.1`. Compare every derived value with the stored totals. Assert finality-window membership independently of creation date. The five-withdrawal fixture yields requested 10,000, confirmed/provider-finalized 8,000 and cancelled 2,000; customization preserves distinct requested/confirmed bases; a proven empty day yields actual zeros. A changed row with stale totals must fail even if someone recomputes its digest.
4. **Canonical digest (RW-004).** Reconstruct exactly the whole-artifact hash object defined in `api/02 §8.2`, preserving served row order, money strings and canonical field inclusion/exclusion; use conforming RFC8785 canonicalization and SHA-256. Compare the resulting `sha256:` value with the recorded digest. Negative controls corrupt a digest and mutate an included header/row field without updating it; a schema-permitted excluded transport-field change leaves the digest unchanged. Include RFC8785 conformance controls for Unicode key ordering and numeric serialization so arbitrary JSON key sorting cannot masquerade as the required algorithm. Failure in arithmetic cannot be hidden by a matching hash.
5. **Approval context (RW-005).** Extract the `dual_approval_requests` CHECK state set from `database/02 §5.13` and compare the explicit linked-approval rules in `database/07`, funding, write-off, transfer and reversal re-credit consumers. Its set is PENDING/APPROVED/REJECTED/EXPIRED/EXECUTED; terminal settlement of unexecuted authority uses REJECTED with the subject's typed audit reason, or EXPIRED for stale PENDING. A consumer that delegates to the shared mechanism is checked through that reference, not required to duplicate its state catalog. Mutation regressions insert CANCELLED into the approval-table CHECK or an active linked-approval transition and must fail. Positive controls preserve withdrawal CANCELLED, payment-account PENDING_APPROVAL and subject-case APPROVAL_PENDING. Historical audit quotations and explanatory statements rejecting an invalid approval state are not current transitions.

Run the negative/positive regressions from the package root with `python -B -m unittest discover -s scripts -p test_verify_documentation.py -v`. They use temporary copies or in-memory mutations; release fixtures and preserved historical files remain unchanged. A stored verification report records the actual script revision, package/baseline identity, scenario outcomes and limitations. The capture/admission model regressions required by `domains/20` and `qa/06/11` are likewise documentary/model checks until executed against the real PostgreSQL writer and capture implementation; the report must keep those evidence classes separate.


---

<a id="src082-s014"></a>

## SRC082-S014 — 10. Open decisions

Original source lines 125–128. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Open decisions

None business-level. Tooling selections (static-analysis level, dependency-lint tool, sanitizer library) are technical decisions to be recorded here once made in E0.


---

<a id="src082-s015"></a>

## SRC082-S015 — 11. Dependencies / implementation notes

Original source lines 129–132. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Dependencies / implementation notes

This document changes only by PR with engineering-lead approval; rule numbers are stable once assigned (deprecated rules are struck, never renumbered) so review citations stay valid.


---

<a id="src082-s016"></a>

## SRC082-S016 — 12. Additional release-2.0 standards (CHG-0007)

Original source lines 133–140. Mapping: document-level fallback. Review queue: E0.01, E0.02, E0.03, E0.06, E2.05, E3.01, U0.01, U0.02, U0.03, U0.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Additional release-2.0 standards (CHG-0007)

- **DS-B26.** Every financial writer, including workers/recovery/scheduler/admin paths, participates in `database/01` writer admission/drain and closing checkpoint contract, with verified configured timeout behavior. G is an operational target, not completeness proof. Statement/idle timeouts alone do not bound transaction age. No network waits inside transactions, prepared-transaction escape or timestamp backdating around admission. Closure cannot claim FINAL without proof.
- **DS-B27.** Multi-account transfer/correction acquires all accounts in canonical order, then posts both equal/opposite legs with one intent/reference. FloatLedger alone appends; recipient Flow23 is in the same commit. Generic reversal of one leg and partial correction are prohibited (`domains/31`).
- **DS-B28.** Write-off resolves only the full eligible obligation through `domains/30`; no ledger row, spendable float or automatic lifecycle release. Policy gates, independent approval and recovery exclusivity are financial correctness controls even though no ledger row is created.
- **DS-B29.** FINAL statement artifact contains full canonical rows/header/totals, digest and revision. Source row IDs alone are insufficient. Corrections publish immutable replacements/notices atomically; readers pin a revision and do not recalculate it from mutable finality fields.
- **DS-F11.** Render report/metric availability and date basis explicitly. Missing commercial config is null/NOT_CONFIGURED, not zero. Statement revisions cannot mix in a page/cache. Preview-based transfers require server tokens and reconfirmation after changed financial consequences.
- **DS-T5.** Test the prescribed cap, closing, write-off and two-account transfer races with deterministic barriers. Document whether each case is proposed, implemented, executed or passing; a scenario description and documentation digest do not count as runtime test evidence.
