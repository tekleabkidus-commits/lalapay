---
doc_id: backend/10
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# BACKEND 10 — ERROR HANDLING
## Exception taxonomy, propagation rules, retry classification, surface boundaries, and the anti-patterns that are merge-blockers

**Classification:** NORMATIVE. Normative owner of the backend exception taxonomy and propagation/retry rules. The stable error-code catalog, envelope, and HTTP mappings are owned by `api/09` and only referenced here. Frontend handling of returned errors: `frontend/06`/`frontend/08`.
**Source requirements:** Spec §30.2 (AMBIGUOUS), §30.7 (external API errors), §29.12, §29.14 (boundary-only retries), §37A (safe error surfaces); master prompt §5 backend/10.
**Depends on:** `api/09`, `backend/04`, `backend/05`, `domains/19`, `implementation/03` (DS rules this doc grounds).

---

## 1. Purpose

Make error behavior a designed system: every exception type has a defined origin, propagation path, retry class, surface mapping, and observability effect — so failures are boring, and the two catastrophic error-handling mistakes in a financial platform (treating ambiguity as failure, and swallowing failures near money) are structurally prevented.

## 2. Scope / Non-goals

In scope: the exception taxonomy, propagation and wrapping rules, retry classification, per-surface boundary behavior (HTTP, jobs, schedulers, provider calls, realtime), logging/observability of errors, and prohibited patterns. Not in scope: error *codes*/envelope/HTTP statuses (`api/09`), user-facing copy (`frontend` docs), provider-specific error mapping tables (adapter docs per `domains/19`).

## 3. Exception taxonomy (normative)

One shallow hierarchy; every thrown exception in application code is (or wraps into) exactly one of these bases. Each base fixes: retryability default, surface mapping class, and log severity.

| Base | Meaning | Retry class (§5) | Maps to (`api/09` class) |
|---|---|---|---|
| `DomainRuleException` | A business rule refused the action (insufficient AVAILABLE, disposition matrix, reason handshake, limits) | NEVER | financial-guard / state codes (422/409 family) |
| `StateConflictException` | CAS/version lost: stale status, stale assignment_version, stale reason version, idempotency payload mismatch | NEVER (client refreshes) | 409 family (`INVALID_STATE_TRANSITION`, `STALE_ASSIGNMENT_VERSION`, …) |
| `AuthorizationException` | Permission/policy denial, missing MFA re-auth, missing dual approval | NEVER | 403 family (`MFA_REAUTH_REQUIRED`, `DUAL_APPROVAL_REQUIRED`) |
| `ResourceException` | Not found / tenant-invisible (uniform-404), gone, validation of shape | NEVER | 404/422 family |
| `TransientInfraException` | Deadlock, lock_timeout, serialization-adjacent, connection blip, queue store hiccup | BOUNDED at defined boundaries | 503-class if it escapes to a surface |
| `ProviderAmbiguousException` | Provider outcome unknown (timeout, lost response, COMPLETED_ONLY NOT_FOUND) | RECOVERY (never inline blind retry) | `PROVIDER_AMBIGUOUS` |
| `ProviderRejectedException` | Provider definitively refused (mapped 4xx per adapter table) | NEVER (business handling per flow) | provider-mapped codes |
| `ProviderUnavailableException` | Provider down/circuit open | DEFERRED (circuit/backoff) | `PROVIDER_UNAVAILABLE` |
| `IntegrityViolationException` | An invariant tripped its backstop (finality unique violation, negative-balance CHECK, forbidden mutation trigger) | NEVER — alarm class | 500-class, alert |
| `UnexpectedException` | Everything else (bug) | NEVER inline | 500-class |

Rules: adapters translate raw provider errors into exactly the three Provider bases using their per-adapter mapping table (`domains/19`); nothing above the adapter ever inspects raw provider payloads for control flow. `IntegrityViolationException` deserves emphasis: a unique-constraint violation on `ux_ledger_finality` is not an error to map politely — it is evidence a CAS guard regressed; it pages (§7).

## 4. Propagation rules

1. **Wrap at module boundaries, never blanket-catch.** A module may wrap lower-level exceptions into its own typed exceptions carrying context (ids, correlation) — it may not catch-and-continue. The only terminal catches live in the surface boundaries (§6).
2. **Ambiguity is sticky** (Spec §30.2): `ProviderAmbiguousException` may only be resolved into success/failure by evidence (status lookup, callback, finality record) — code that maps it to `ProviderRejectedException`/failure "to simplify" is the platform's most dangerous bug class and a named merge-blocker (AP-1, §9).
3. **Financial closures fail whole.** Inside a `backend/04` closure, any exception aborts the transaction; partial-progress catches inside closures are prohibited — recovery is by re-entry through idempotent phases, not by in-closure repair.
4. **Context accretes, messages stay safe:** wrapping adds tenant/resource/correlation context for logs; externally visible details remain the `api/09` safe-detail discipline (no internals, no SQL, no stack, no existence leaks — Spec §37A.21 uniformity included).

## 5. Retry classification

Exactly four classes; every throw site inherits its base's class or narrows it explicitly:

- **NEVER:** deterministic outcomes. Retrying a `DomainRuleException` is a bug (and a fraud-adjacent one for financial guards).
- **BOUNDED (boundary-only):** `TransientInfraException` retries only at the pure-DB closure boundary with stable idempotency/ProviderOperation identities (Spec §29.14), small attempt counts, jittered backoff. Mid-closure retries and retry loops around provider calls are prohibited.
- **RECOVERY:** `ProviderAmbiguousException` transitions the owning aggregate into its pending/recovery state (PROVIDER_*_PENDING → RECOVERY_PENDING); resolution belongs to the recovery worker path (`backend/04` phase design), never the original request thread.
- **DEFERRED:** `ProviderUnavailableException` defers per circuit policy (`domains/19 §circuit`); user-facing surfaces return the retryable `PROVIDER_UNAVAILABLE` semantics from `api/09`.

Queue-job retries (`backend/05 §5`) compose with this: a job rethrowing NEVER-class exceptions marks itself failed-terminal (DEAD path) rather than burning retry attempts on a deterministic outcome.

## 6. Surface boundaries

Each execution surface has exactly one terminal handler:

1. **HTTP:** the exception handler maps taxonomy → `api/09` envelope (single mapping table, owned here as code, verified against the catalog by test); unexpected/integrity classes return the generic 500 body and log/alert with correlation id. Validation exceptions from Form Requests are `ResourceException`-class shaped into the 422 envelope.
2. **Queue jobs:** job middleware catches, classifies (retry vs terminal per §5), emits failure metrics, and preserves the correlation id from the payload; terminal failures follow DEAD policy with alerting (`backend/05`).
3. **Schedulers/batch:** per-item isolation — one item's exception logs + counts and the batch continues (bulkhead, `backend/06 §5`), except IntegrityViolation which stops the task and pages.
4. **Provider call sites:** the adapter boundary produces only the three Provider bases; the journal row records the outcome class (`AMBIGUOUS` status for the ambiguous base — the taxonomy and `provider_operations.status` stay in lockstep by construction).
5. **Realtime/notifications:** delivery failures are logged deliveries (`database/09 §8`), never exceptions propagating into financial paths — enforced already by the outbox decoupling; the boundary here simply must not "helpfully" bridge that gap.

## 7. Observability of errors

Every taxonomy base has a metric family (`errors.{base}{module,code}`); alert tiers: `IntegrityViolationException` ⇒ page immediately (P1); AMBIGUOUS creation rate and age ⇒ Health Center gauges with thresholds (Spec §36's "unusually long provider-pending"); DomainRule spikes ⇒ product/fraud signal (e.g., sudden `INSUFFICIENT_AVAILABLE_FLOAT` waves), not engineering pages. Logs carry: base, code, correlation id, tenant, module, and safe context — never raw payloads past the redaction boundary (Spec §32). Error responses and their internal causes join on correlation id (Spec §48.4).

## 8. Edge cases / failure modes

Double-fault (error while handling an error, e.g., audit insert fails inside the closure): the closure aborts whole (in-commit audit rule, `database/09 §3`) and surfaces as TransientInfra/Unexpected per cause — the mutation never survives its lost audit. Exception during Phase-C recording after provider success: the journal row + idempotent re-entry recover it (`backend/04` crash tables); the taxonomy's job is only to not misclassify it as rejection. Serialization of exceptions into job payloads: prohibited — jobs carry outcome data, not throwables.

## 9. Prohibited patterns (merge-blockers)

- **AP-1:** mapping AMBIGUOUS to failure (or success) without evidence.
- **AP-2:** catch-log-continue around any financial mutation or provider call.
- **AP-3:** retry loops around provider calls inside request/closure code.
- **AP-4:** blanket `catch (\Throwable)` outside the §6 surface handlers.
- **AP-5:** branching on provider raw error strings above the adapter.
- **AP-6:** inventing error codes at throw sites (codes live in `api/09`; taxonomy carries them by reference).
- **AP-7:** exceptions as control flow for expected domain outcomes that the flow's return type should model (guards may throw; queries return).

These are checked by the Financial/API PR checklists (`implementation/04`) and, where mechanically greppable (AP-4, AP-6), by static analysis (`implementation/03` DS enforcement).

## 10. Tests / acceptance criteria

Mapping-table test: every taxonomy base × representative code renders the exact `api/09` envelope (kept in lockstep with the catalog by a shared fixture); stickiness test: AMBIGUOUS provider stub can only resolve through evidence paths (attempted direct mapping fails the harness); boundary-retry test: injected deadlock retries once at closure boundary with same idempotency identity, then succeeds with single financial effect; double-fault test (failing audit aborts mutation); bulkhead test for batch surfaces; AP-grep lints green. Acceptance: `api/09 §5`'s test obligations and this document's obligations reference the same fixtures — one source of truth for code↔status↔retryability.

## 11. Open decisions

None business-level. Technical: exact bounded-retry attempt counts/backoff per queue class (tuned E16, recorded in `backend/05`).

## 12. Dependencies / implementation notes

The taxonomy ships in Kernel/Support (`implementation/02` Layer 0) in E0 so every module builds on it from the first commit. The HTTP mapping table is one file adjacent to the exception handler; `api/09` additions require the corresponding taxonomy/mapping change in the same PR (checklist item, `implementation/04 §3`).
