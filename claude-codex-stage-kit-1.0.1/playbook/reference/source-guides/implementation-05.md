# Source guide — implementation/05

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/implementation/05-DEFINITION-OF-DONE.md](../baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md). SHA-256: `3038ed40c68b090144c7a799402a6932e50f03c1d1bc45832fff5222008ab2be`.

Primary planning allocation: [E16](../../engineering/E16/README.md). Consuming work packages: [E0.06](../../engineering/E00/E0.06/README.md), [E6.08](../../engineering/E06/E6.08/README.md), [E8.09](../../engineering/E08/E8.09/README.md), [E9.06](../../engineering/E09/E9.06/README.md), [E10.06](../../engineering/E10/E10.06/README.md), [E11.07](../../engineering/E11/E11.07/README.md), [E12.06](../../engineering/E12/E12.06/README.md), [E16.01](../../engineering/E16/E16.01/README.md), [E16.06](../../engineering/E16/E16.06/README.md), [E18.02](../../engineering/E18/E18.02/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U0.02](../../ui/U00/U0.02/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U0.04](../../ui/U00/U0.04/README.md), [U16.05](../../ui/U16/U16.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC084-S001: Document preamble and metadata](#src084-s001)
- [SRC084-S002: IMPLEMENTATION 05 — DEFINITION OF DONE](#src084-s002)
- [SRC084-S003: Per-artifact-type completion bars; nothing ships on "works on my machine"](#src084-s003)
- [SRC084-S004: 1. Purpose](#src084-s004)
- [SRC084-S005: 2. Universal baseline (applies to every type below)](#src084-s005)
- [SRC084-S006: 3. Backend feature DoD](#src084-s006)
- [SRC084-S007: 4. Financial feature DoD (superset of §3)](#src084-s007)
- [SRC084-S008: 5. Database migration DoD](#src084-s008)
- [SRC084-S009: 6. API endpoint DoD](#src084-s009)
- [SRC084-S010: 7. Provider adapter DoD](#src084-s010)
- [SRC084-S011: 8. Queue job / worker DoD](#src084-s011)
- [SRC084-S012: 9. Realtime event DoD](#src084-s012)
- [SRC084-S013: 10. Report DoD](#src084-s013)
- [SRC084-S014: 11. Fraud rule DoD](#src084-s014)
- [SRC084-S015: 12. Security feature DoD](#src084-s015)
- [SRC084-S016: 13. Frontend feature DoD](#src084-s016)
- [SRC084-S017: 14. Acceptance criteria for this document](#src084-s017)
- [SRC084-S018: 15. Open decisions](#src084-s018)
- [SRC084-S019: 16. Dependencies / implementation notes](#src084-s019)
- [SRC084-S020: 17. Release-2.0 feature completion bars (CHG-0007)](#src084-s020)
- [SRC084-S021: 18. Review-follow-up evidence (CHG-0008)](#src084-s021)

<a id="src084-s001"></a>

## SRC084-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: implementation/05
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src084-s002"></a>

## SRC084-S002 — IMPLEMENTATION 05 — DEFINITION OF DONE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# IMPLEMENTATION 05 — DEFINITION OF DONE

---

<a id="src084-s003"></a>

## SRC084-S003 — Per-artifact-type completion bars; nothing ships on "works on my machine"

Original source lines 11–18. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Per-artifact-type completion bars; nothing ships on "works on my machine"

**Classification:** NORMATIVE. An artifact failing its DoD is not merged/enabled regardless of schedule pressure.
**Source requirements:** Spec §43 (financial transaction DoD — restated verbatim as the base), §44 (provider adapter DoD), §11A.9 (agent-facing realtime DoD), §46; master prompt §48.
**Depends on:** `implementation/03–04`, `/qa` suite docs, `infrastructure/08`.

---


---

<a id="src084-s004"></a>

## SRC084-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Define "done" per artifact type. The relevant code-review checklist (`implementation/04`) verifies *how it was built*; DoD verifies *that everything the artifact owes the platform exists*.


---

<a id="src084-s005"></a>

## SRC084-S005 — 2. Universal baseline (applies to every type below)

Original source lines 23–30. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Universal baseline (applies to every type below)

- Behavior matches its normative document(s); divergences were resolved by fixing code or by an approved doc change — never silently.
- CI green including type/lint/security scans; applicable review checklist(s) affirmed.
- Audit events, error codes, and permissions it introduces are registered in their owner catalogs.
- Observability wired: metrics named per `infrastructure/08`, correlation IDs propagate, alerts defined where the artifact creates a new failure mode.
- Documentation updated in the same change (owner doc + `97-CONSISTENCY-MATRIX.md` row where a core rule is touched).


---

<a id="src084-s006"></a>

## SRC084-S006 — 3. Backend feature DoD

Original source lines 31–37. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Backend feature DoD

- Module boundaries respected (`implementation/02`); commands/queries/services placed per `backend/02`.
- Form Requests + Policies for every surface; TenantContext coverage proven by a `qa/07`-style test for new queries.
- Unit tests for domain services/VOs; Feature/Integration tests for the vertical slice; failure paths tested, not just happy path.
- Errors mapped to `api/09`; logs structured + redacted.


---

<a id="src084-s007"></a>

## SRC084-S007 — 4. Financial feature DoD (superset of §3)

Original source lines 38–50. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Financial feature DoD (superset of §3)

The Spec §43 list is the floor — all twelve items demonstrably present:

deterministic state transitions · idempotent financial mutation · immutable ledger effect · immutable audit trail · provider reference · recovery from timeout · duplicate protection · permission enforcement · tenant isolation · correct reporting classification · fraud signal generation where applicable · concurrency/retry test coverage.

Additionally:
- Ledger movement implements/extends a numbered `backend/04` flow; obligation-only write-off/later-recovery implements the `domains/30` guarded transaction without inventing a ledger effect. Crash-point + recovery notes recorded in the PR.
- Every touched Spec §46 invariant has a passing automated test (property/constraint per `qa/05`).
- Concurrency coverage per `qa/06` for each new race surface, using the barrier harness.
- Reconciliation coverage: the sweeps in `operations/03` detect the new artifact's mismatch classes (add a seeded-mismatch test).
- Realtime/notification effects emitted via outbox with correct envelopes; manual-refresh reconciliation returns the new state correctly.


---

<a id="src084-s008"></a>

## SRC084-S008 — 5. Database migration DoD

Original source lines 51–57. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Database migration DoD

- `database/11` phase discipline verified in review (`implementation/04 §6`); lint-clean.
- Applied + rolled through on a production-like dataset in staging; runtime and lock behavior recorded.
- Grants correct (append-only protections in place for new protected tables); `database/02`/`03` updated where normative shape changed.
- Drift check: post-deploy schema snapshot matches committed `schema.sql`.


---

<a id="src084-s009"></a>

## SRC084-S009 — 6. API endpoint DoD

Original source lines 58–65. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. API endpoint DoD

- Documented in its `/api` owner doc (full template: auth, authorization, request/response, validation, idempotency, status codes, problem codes, rate class, examples, security notes).
- BOLA/foreign-tenant tests + permission tests exist; uniform-404 behavior verified (Spec §37A.21).
- Idempotency behavior tested (same key+payload replay, payload-mismatch rejection) for financial mutations.
- Contract visible to frontend consumers (types generated/updated); error UX defined for each returned code.
- Rate limit + pagination bounds enforced and tested.


---

<a id="src084-s010"></a>

## SRC084-S010 — 7. Provider adapter DoD

Original source lines 66–71. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Provider adapter DoD

The Spec §44 certification list passed in sandbox, in full — authentication; tenant credential isolation; player lookup; normal, customized, and (if supported) manual deposit; withdrawal hold-equivalent, confirmation, cancellation/release/refund-equivalent; status lookup; idempotent duplicate replay; timeout recovery; 4xx/5xx mapping; callback verification; reconciliation test; load/rate-limit test; audit/log redaction test.

Additionally: capability matrix row evidenced from documentation (never assumption — Spec §27.3); the three declared semantics (`withdrawal_mode`, `status_lookup_visibility`, `callback_ack_semantics`) consumed correctly by the orchestrator with tests for the restrictive combinations; `qa/08` contract suite green; certification evidence archived.


---

<a id="src084-s011"></a>

## SRC084-S011 — 8. Queue job / worker DoD

Original source lines 72–77. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Queue job / worker DoD

- Idempotent under duplicate delivery and worker restart mid-run (chaos test cited per `qa/12`).
- Retry/backoff/dead-letter defined; DEAD alerts; no silent drop.
- Payload discipline (IDs/DTOs, re-load under lock); tenant context bound; throughput/failure metrics emitted; queue placement per `backend/05` topology reviewed for financial-queue isolation.


---

<a id="src084-s012"></a>

## SRC084-S012 — 9. Realtime event DoD

Original source lines 78–83. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Realtime event DoD

- Envelope per `domains/17`; outbox-emitted inside the owning commit; schema_version managed.
- Channel authorization tests (foreign tenant/agent rejected); duplicate + out-of-order consumer tests; reconnect reconciliation includes the new resource.
- Spec §11A.9 agent-facing bar holds where the event feeds the portal: automatic update, manual refresh correctness, multi-device convergence, no financial authority in payloads.


---

<a id="src084-s013"></a>

## SRC084-S013 — 10. Report DoD

Original source lines 84–91. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Report DoD

- Sourced exclusively from immutable/authoritative data (snapshots, ledger, state events) — column-by-column source map written; no joins to mutable current config for historical rows (Spec §38.1).
- Classification rules honored and tested: manual-deposit exclusion (Spec §15.5, §23.1), amount-basis labeling, customized/PNF definitions.
- View/export permissions registered and tested; export bounded + audited.
- Reconciles: totals tie to ledger/closing identities on seeded fixtures (Spec §23.2, §34).
- Historical day membership uses persisted timezone/window from settings history, independent of later display/configuration changes; UTC source storage remains unchanged.


---

<a id="src084-s014"></a>

## SRC084-S014 — 11. Fraud rule DoD

Original source lines 92–98. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Fraud rule DoD

- Signal spec complete per `domains/15` template: name, purpose, sources, calculation, threshold, severity, target, configurability, action policy, alert route, report surface, false-positive considerations.
- Computed on seeded true-positive and true-negative fixtures with expected outcomes.
- Structural restriction respected: automatic consequences limited to alert/flag; lifecycle outcomes only via Agents' API and only BLOCKED/RISK_FROZEN (Spec §3.5).
- Tenant threshold configurability wired where declared; audit on config change; Health/alert integration live.


---

<a id="src084-s015"></a>

## SRC084-S015 — 12. Security feature DoD

Original source lines 99–105. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Security feature DoD

- Mapped to `security/02` threat(s) and its control documented in the owning `security/*` doc.
- `qa/09` tests for the control (positive + bypass-attempt negative); pentest-scope note added for `security/10` where the surface is new.
- No regression on: deny-by-default, resolver precedence, anti-self-escalation, uniform-404, redaction — the standing security regression set runs green.
- Secrets/PII handling per `security/08–09`; incident-response runbook touchpoints updated if the feature changes containment options.


---

<a id="src084-s016"></a>

## SRC084-S016 — 13. Frontend feature DoD

Original source lines 106–112. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Frontend feature DoD

- Matches its UX owner doc (`frontend/02–05`) including permission gates, empty/loading/error states, responsive behavior, and the realtime/refresh semantics of `frontend/06`.
- DS-F rules verified (`implementation/04 §4`); a11y checks pass (`frontend/10`); works in the supported browser/PWA matrix (`frontend/07`) for the affected surfaces.
- E2E coverage per `qa/10` for the primary path + the dangerous-action path; 409/stale-version UX tested.
- No financial truth computed client-side; version tokens flow through mutations.


---

<a id="src084-s017"></a>

## SRC084-S017 — 14. Acceptance criteria for this document

Original source lines 113–116. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Acceptance criteria for this document

Every artifact type an epic can produce (per `implementation/01`) has a DoD section here; every DoD line is objectively checkable (test, artifact, or linked evidence); Spec §43 and §44 appear without weakening.


---

<a id="src084-s018"></a>

## SRC084-S018 — 15. Open decisions

Original source lines 117–120. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Open decisions

None.


---

<a id="src084-s019"></a>

## SRC084-S019 — 16. Dependencies / implementation notes

Original source lines 121–127. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Dependencies / implementation notes

DoD is enforced at epic exit (roadmap §5) and re-verified by `implementation/06` before production. Where a DoD line and a checklist item overlap, the checklist verifies at PR time and DoD at feature-complete time — both must hold.


**CHG-0005 addition:** every epic's DoD record pins the **library release** and the `doc_version` of each normative document the epic implements (`implementation/08 §5`); a later MAJOR bump on a pinned document opens a conformance ticket (`implementation/01 §5`). The pinned-version field is part of the DoD template.


---

<a id="src084-s020"></a>

## SRC084-S020 — 17. Release-2.0 feature completion bars (CHG-0007)

Original source lines 128–141. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Release-2.0 feature completion bars (CHG-0007)

**Limits:** authoritative per-key consumption event/day; stored assignment and delta windows; deterministic midnight/reassignment/timezone tests; no partial effects on refused upward customization; server window metadata in UI/errors.

**Statements:** deployment writer admission/drain/checkpoint contract and configured timeout behavior verified on every writer path and recovery path; primary snapshot completeness proven before publication; OPEN/CLOSING/FINAL and fail-CLOSING alert; stored canonical row content/header/totals/digest; old revisions preserved and paginated consistently; durable replacement notices with idempotent consumer replacement; shared five-withdrawal and genuine empty-day fixtures. Later provider finality cannot alter a published revision. A fixed wait alone is not an accepted proof.

**Write-offs:** policy/permission/schema/lifecycle/API/report/runbook alignment; full-remaining amount only; two approvers; no ledger or automatic unblock; recovery/write-off race and retry evidence; later external recovery separately policy-gated, full amount and deduplicated. Policy not approved ⇒ implementation may be ready but execution stays disabled. Partial collection remains unimplemented/disabled until explicitly resolved.

**Transfers:** Flow25 conservation and two-account lock proof; all twelve entry-type consumers tolerate before writer enablement; hierarchy/tenant/currency/current-availability checks; recipient Flow23; server consequence preview; same-intent retry; full dual-approved correction with insufficient-availability safe failure; reconciliation and both-party receipts. Feature and mandatory transfer policy remain OFF/unconfigured until validation is evidenced.

**SaaS business dashboard:** extends existing pages; canonical metrics and distinct audited permissions; operational sources tested independently from commercial source configuration; correct true-zero/not-configured/stale/unavailable display; no new billing mutation or fabricated revenue. Commercial source integration/activation is a separate delivery dependency.

For all: require linked code/configuration, executed test output with environment/revision, reviewer and remaining gates. This documentation-only release does not satisfy implementation DoD, certify a provider or approve a commercial policy.


---

<a id="src084-s021"></a>

## SRC084-S021 — 18. Review-follow-up evidence (CHG-0008)

Original source lines 142–146. Mapping: document-level fallback. Review queue: E0.06, E6.08, E8.09, E9.06, E10.06, E11.07, E12.06, E16.01, E16.06, E18.02, U0.01, U0.02, U0.03, U0.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 18. Review-follow-up evidence (CHG-0008)

E0 integrates the repeatable documentation verifier and negative tests; each DoD pins the root manifest explicitly. Financial writer and reporting DoD additionally bind `domains/20 §2.9.4` complete-scope semantics, the required per-tier limits and measured `infrastructure/12 §11` policy, R54–R58, watchdog/uncertain-outcome recovery and the largest-scope load result. The first party completing a scoped capture cannot mark unrelated lineages/days complete via the tenant checkpoint.

Record proposed, implemented, executed and passing separately. A documentation verification PASS cannot satisfy these application tests or human release reviews.
