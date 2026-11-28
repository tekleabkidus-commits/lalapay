---
doc_id: implementation/05
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---

# IMPLEMENTATION 05 — DEFINITION OF DONE
## Per-artifact-type completion bars; nothing ships on "works on my machine"

**Classification:** NORMATIVE. An artifact failing its DoD is not merged/enabled regardless of schedule pressure.
**Source requirements:** Spec §43 (financial transaction DoD — restated verbatim as the base), §44 (provider adapter DoD), §11A.9 (agent-facing realtime DoD), §46; master prompt §48.
**Depends on:** `implementation/03–04`, `/qa` suite docs, `infrastructure/08`.

---

## 1. Purpose

Define "done" per artifact type. The relevant code-review checklist (`implementation/04`) verifies *how it was built*; DoD verifies *that everything the artifact owes the platform exists*.

## 2. Universal baseline (applies to every type below)

- Behavior matches its normative document(s); divergences were resolved by fixing code or by an approved doc change — never silently.
- CI green including type/lint/security scans; applicable review checklist(s) affirmed.
- Audit events, error codes, and permissions it introduces are registered in their owner catalogs.
- Observability wired: metrics named per `infrastructure/08`, correlation IDs propagate, alerts defined where the artifact creates a new failure mode.
- Documentation updated in the same change (owner doc + `97-CONSISTENCY-MATRIX.md` row where a core rule is touched).

## 3. Backend feature DoD

- Module boundaries respected (`implementation/02`); commands/queries/services placed per `backend/02`.
- Form Requests + Policies for every surface; TenantContext coverage proven by a `qa/07`-style test for new queries.
- Unit tests for domain services/VOs; Feature/Integration tests for the vertical slice; failure paths tested, not just happy path.
- Errors mapped to `api/09`; logs structured + redacted.

## 4. Financial feature DoD (superset of §3)

The Spec §43 list is the floor — all twelve items demonstrably present:

deterministic state transitions · idempotent financial mutation · immutable ledger effect · immutable audit trail · provider reference · recovery from timeout · duplicate protection · permission enforcement · tenant isolation · correct reporting classification · fraud signal generation where applicable · concurrency/retry test coverage.

Additionally:
- Ledger movement implements/extends a numbered `backend/04` flow; obligation-only write-off/later-recovery implements the `domains/30` guarded transaction without inventing a ledger effect. Crash-point + recovery notes recorded in the PR.
- Every touched Spec §46 invariant has a passing automated test (property/constraint per `qa/05`).
- Concurrency coverage per `qa/06` for each new race surface, using the barrier harness.
- Reconciliation coverage: the sweeps in `operations/03` detect the new artifact's mismatch classes (add a seeded-mismatch test).
- Realtime/notification effects emitted via outbox with correct envelopes; manual-refresh reconciliation returns the new state correctly.

## 5. Database migration DoD

- `database/11` phase discipline verified in review (`implementation/04 §6`); lint-clean.
- Applied + rolled through on a production-like dataset in staging; runtime and lock behavior recorded.
- Grants correct (append-only protections in place for new protected tables); `database/02`/`03` updated where normative shape changed.
- Drift check: post-deploy schema snapshot matches committed `schema.sql`.

## 6. API endpoint DoD

- Documented in its `/api` owner doc (full template: auth, authorization, request/response, validation, idempotency, status codes, problem codes, rate class, examples, security notes).
- BOLA/foreign-tenant tests + permission tests exist; uniform-404 behavior verified (Spec §37A.21).
- Idempotency behavior tested (same key+payload replay, payload-mismatch rejection) for financial mutations.
- Contract visible to frontend consumers (types generated/updated); error UX defined for each returned code.
- Rate limit + pagination bounds enforced and tested.

## 7. Provider adapter DoD

The Spec §44 certification list passed in sandbox, in full — authentication; tenant credential isolation; player lookup; normal, customized, and (if supported) manual deposit; withdrawal hold-equivalent, confirmation, cancellation/release/refund-equivalent; status lookup; idempotent duplicate replay; timeout recovery; 4xx/5xx mapping; callback verification; reconciliation test; load/rate-limit test; audit/log redaction test.

Additionally: capability matrix row evidenced from documentation (never assumption — Spec §27.3); the three declared semantics (`withdrawal_mode`, `status_lookup_visibility`, `callback_ack_semantics`) consumed correctly by the orchestrator with tests for the restrictive combinations; `qa/08` contract suite green; certification evidence archived.

## 8. Queue job / worker DoD

- Idempotent under duplicate delivery and worker restart mid-run (chaos test cited per `qa/12`).
- Retry/backoff/dead-letter defined; DEAD alerts; no silent drop.
- Payload discipline (IDs/DTOs, re-load under lock); tenant context bound; throughput/failure metrics emitted; queue placement per `backend/05` topology reviewed for financial-queue isolation.

## 9. Realtime event DoD

- Envelope per `domains/17`; outbox-emitted inside the owning commit; schema_version managed.
- Channel authorization tests (foreign tenant/agent rejected); duplicate + out-of-order consumer tests; reconnect reconciliation includes the new resource.
- Spec §11A.9 agent-facing bar holds where the event feeds the portal: automatic update, manual refresh correctness, multi-device convergence, no financial authority in payloads.

## 10. Report DoD

- Sourced exclusively from immutable/authoritative data (snapshots, ledger, state events) — column-by-column source map written; no joins to mutable current config for historical rows (Spec §38.1).
- Classification rules honored and tested: manual-deposit exclusion (Spec §15.5, §23.1), amount-basis labeling, customized/PNF definitions.
- View/export permissions registered and tested; export bounded + audited.
- Reconciles: totals tie to ledger/closing identities on seeded fixtures (Spec §23.2, §34).
- Historical day membership uses persisted timezone/window from settings history, independent of later display/configuration changes; UTC source storage remains unchanged.

## 11. Fraud rule DoD

- Signal spec complete per `domains/15` template: name, purpose, sources, calculation, threshold, severity, target, configurability, action policy, alert route, report surface, false-positive considerations.
- Computed on seeded true-positive and true-negative fixtures with expected outcomes.
- Structural restriction respected: automatic consequences limited to alert/flag; lifecycle outcomes only via Agents' API and only BLOCKED/RISK_FROZEN (Spec §3.5).
- Tenant threshold configurability wired where declared; audit on config change; Health/alert integration live.

## 12. Security feature DoD

- Mapped to `security/02` threat(s) and its control documented in the owning `security/*` doc.
- `qa/09` tests for the control (positive + bypass-attempt negative); pentest-scope note added for `security/10` where the surface is new.
- No regression on: deny-by-default, resolver precedence, anti-self-escalation, uniform-404, redaction — the standing security regression set runs green.
- Secrets/PII handling per `security/08–09`; incident-response runbook touchpoints updated if the feature changes containment options.

## 13. Frontend feature DoD

- Matches its UX owner doc (`frontend/02–05`) including permission gates, empty/loading/error states, responsive behavior, and the realtime/refresh semantics of `frontend/06`.
- DS-F rules verified (`implementation/04 §4`); a11y checks pass (`frontend/10`); works in the supported browser/PWA matrix (`frontend/07`) for the affected surfaces.
- E2E coverage per `qa/10` for the primary path + the dangerous-action path; 409/stale-version UX tested.
- No financial truth computed client-side; version tokens flow through mutations.

## 14. Acceptance criteria for this document

Every artifact type an epic can produce (per `implementation/01`) has a DoD section here; every DoD line is objectively checkable (test, artifact, or linked evidence); Spec §43 and §44 appear without weakening.

## 15. Open decisions

None.

## 16. Dependencies / implementation notes

DoD is enforced at epic exit (roadmap §5) and re-verified by `implementation/06` before production. Where a DoD line and a checklist item overlap, the checklist verifies at PR time and DoD at feature-complete time — both must hold.


**CHG-0005 addition:** every epic's DoD record pins the **library release** and the `doc_version` of each normative document the epic implements (`implementation/08 §5`); a later MAJOR bump on a pinned document opens a conformance ticket (`implementation/01 §5`). The pinned-version field is part of the DoD template.

## 17. Release-2.0 feature completion bars (CHG-0007)

**Limits:** authoritative per-key consumption event/day; stored assignment and delta windows; deterministic midnight/reassignment/timezone tests; no partial effects on refused upward customization; server window metadata in UI/errors.

**Statements:** deployment writer admission/drain/checkpoint contract and configured timeout behavior verified on every writer path and recovery path; primary snapshot completeness proven before publication; OPEN/CLOSING/FINAL and fail-CLOSING alert; stored canonical row content/header/totals/digest; old revisions preserved and paginated consistently; durable replacement notices with idempotent consumer replacement; shared five-withdrawal and genuine empty-day fixtures. Later provider finality cannot alter a published revision. A fixed wait alone is not an accepted proof.

**Write-offs:** policy/permission/schema/lifecycle/API/report/runbook alignment; full-remaining amount only; two approvers; no ledger or automatic unblock; recovery/write-off race and retry evidence; later external recovery separately policy-gated, full amount and deduplicated. Policy not approved ⇒ implementation may be ready but execution stays disabled. Partial collection remains unimplemented/disabled until explicitly resolved.

**Transfers:** Flow25 conservation and two-account lock proof; all twelve entry-type consumers tolerate before writer enablement; hierarchy/tenant/currency/current-availability checks; recipient Flow23; server consequence preview; same-intent retry; full dual-approved correction with insufficient-availability safe failure; reconciliation and both-party receipts. Feature and mandatory transfer policy remain OFF/unconfigured until validation is evidenced.

**SaaS business dashboard:** extends existing pages; canonical metrics and distinct audited permissions; operational sources tested independently from commercial source configuration; correct true-zero/not-configured/stale/unavailable display; no new billing mutation or fabricated revenue. Commercial source integration/activation is a separate delivery dependency.

For all: require linked code/configuration, executed test output with environment/revision, reviewer and remaining gates. This documentation-only release does not satisfy implementation DoD, certify a provider or approve a commercial policy.

## 18. Review-follow-up evidence (CHG-0008)

E0 integrates the repeatable documentation verifier and negative tests; each DoD pins the root manifest explicitly. Financial writer and reporting DoD additionally bind `domains/20 §2.9.4` complete-scope semantics, the required per-tier limits and measured `infrastructure/12 §11` policy, R54–R58, watchdog/uncertain-outcome recovery and the largest-scope load result. The first party completing a scoped capture cannot mark unrelated lineages/days complete via the tenant checkpoint.

Record proposed, implemented, executed and passing separately. A documentation verification PASS cannot satisfy these application tests or human release reviews.
