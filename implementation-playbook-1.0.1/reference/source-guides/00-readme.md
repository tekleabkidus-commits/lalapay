# Source guide — 00-README

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md). SHA-256: `bf5702bedc80050efea8d5389b91cc3f76fa4bda9b0650ec0b5d974281d6d364`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.01](../../engineering/E00/E0.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC002-S001: Document preamble and metadata](#src002-s001)
- [SRC002-S002: 00 — MASTER DOCUMENTATION INDEX](#src002-s002)
- [SRC002-S003: Multi-Tenant Betting Agent Payment Platform — Engineering Documentation Library](#src002-s003)
- [SRC002-S004: 1. Purpose](#src002-s004)
- [SRC002-S005: 2. Directory structure](#src002-s005)
- [SRC002-S006: 3. Normative ownership registry](#src002-s006)
- [SRC002-S007: 4. Document classification](#src002-s007)
- [SRC002-S008: 5. Reading paths per team](#src002-s008)
- [SRC002-S009: 6. Terminology glossary](#src002-s009)
- [SRC002-S010: 7. Entity & state-machine glossary](#src002-s010)
- [SRC002-S011: 8. Financial terminology glossary](#src002-s011)
- [SRC002-S012: 9. Generation tracker](#src002-s012)
- [SRC002-S013: 10. Cross-reference map (core rules → consumers)](#src002-s013)
- [SRC002-S014: 11. Conventions used across the library](#src002-s014)
- [SRC002-S015: 12. Release 2.0 reading guide](#src002-s015)

<a id="src002-s001"></a>

## SRC002-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: 00-README
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src002-s002"></a>

## SRC002-S002 — 00 — MASTER DOCUMENTATION INDEX

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# 00 — MASTER DOCUMENTATION INDEX

---

<a id="src002-s003"></a>

## SRC002-S003 — Multi-Tenant Betting Agent Payment Platform — Engineering Documentation Library

Original source lines 11–19. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Multi-Tenant Betting Agent Payment Platform — Engineering Documentation Library

**Library release: 2.1.0** (CHG-0008, 2026-09-06; independent-review follow-up, current review `99 §13`; canonical root `CHANGELOG.md` and `docs-manifest.json`).
**Source of truth:** `agent_payment_platform_authoritative_v4_4_Final.md` (Authoritative V4.4 Specification, frozen prose baseline, 2026-08-19), as amended by `spec/ERRATA-V4.4.md`.
**Documentation status:** Updated library delivered for implementation and owner review. See §9 for coverage and `99 §12` for verification limits and enablement gates. Historical audit verdicts are not evidence of application testing.
**Authority rule:** Where any engineering document here conflicts with the Authoritative V4.4 Specification, **the specification as amended by the errata wins** and the document must be corrected. Where two engineering documents conflict, the **normative owner** listed in §3 wins.

---


---

<a id="src002-s004"></a>

## SRC002-S004 — 1. Purpose

Original source lines 20–25. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

This library translates the Authoritative V4.4 product specification into implementation-grade engineering architecture so that the frontend, backend, database, security, DevOps/SRE, QA, payment-integration, and fraud/risk teams can begin work independently, without reinterpreting the product specification.

The library does not restate the specification. It tells each team **what** to build, **why** it works that way, **how** to build it safely, what data it owns, what APIs it exposes, what transactions/locks it uses, what permissions protect it, what happens on failure and under concurrency, what must be logged and monitored, what must be tested, and what makes each feature complete.


---

<a id="src002-s005"></a>

## SRC002-S005 — 2. Directory structure

Original source lines 26–63. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Directory structure

```text
/docs
  00-README-DOCUMENTATION-INDEX.md          ← this file (normative index)
  01-PRODUCT-DOMAIN-OVERVIEW.md             (explanatory)
  99-DOCUMENTATION-CONSISTENCY-AUDIT.md     (produced last)
  98-OPEN-DECISION-REGISTER.md              (normative for open decisions)
  97-CONSISTENCY-MATRIX.md                  (normative traceability matrix)
  /archive                                  superseded document versions (tombstoned) + batch records;
                                            not part of the live tree, excluded from docs-lint/manifest
  ../CHANGELOG.md                           library release log (implementation/08 §5)

  /frontend        01–10  Frontend architecture, per-app UX, realtime UI, PWA, state, security, a11y
  /backend         01–11  Modular monolith, module structure, financial patterns, queues/outbox,
                          schedulers, TenantContext, authn/z, storage, errors, money scale/rounding
  /database        01–11  PostgreSQL architecture, full schema, ledger schema, per-domain schemas,
                          indexing/partitioning, migration standards
  /security        01–13  Security architecture, threat model, IAM/RBAC, tenant isolation,
                          financial security, API/webhook, iframe/browser, PII, secrets,
                          testing/pentest, incident response, SDLC, default role templates
  /domains         01–31  One document per business module (Tenancy … Emergency Controls),
                          plus 24 limits/caps/time windows, 25 provider-initiated reversals,
                          26 tenant float control totals, 27 player withdrawal cancel,
                          28 tenant feature toggles, 29 agent funding requests,
                          30 agent debt write-off, 31 parent/sub-agent transfers
  /api             01–10  API architecture, provider/public, internal, agent, backoffice, iframe,
                          webhooks, idempotency, error catalog, versioning
  /infrastructure  01–12  Laravel Cloud, environments, network, PostgreSQL, Redis, workers,
                          storage, observability, backup/DR, scaling, deployment/rollback,
                          scale targets
  /qa              01–12  QA strategy, unit, integration, state machine, invariants, concurrency,
                          tenant isolation, provider contract, security, E2E, load, chaos
  /operations      01–11  Operations guide, Health Center, reconciliation, runbooks
  /implementation  01–08  Roadmap, dependency map, dev standards, review checklists, DoD,
                          pre-production and go-live checklists, document versioning
```


---

<a id="src002-s006"></a>

## SRC002-S006 — 3. Normative ownership registry

Original source lines 64–111. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Normative ownership registry

Per the anti-duplication rule (master prompt §51), each core rule has exactly **one normative owner**; every other document must cross-reference it and must not restate it in different words. Any document that needs the rule cites `→ [owner doc] §n`.

| Rule / concept | Normative owner | Spec anchor |
|---|---|---|
| Canonical financial transaction pattern (pure-DB closure, provider-outside-transaction, outbox-only async trigger) | `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` §4 | Spec §29.12 |
| Canonical financial lock order | `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` §5 | Spec §29.14 |
| The 25 financial flows (locks, guards, writes, crash points, recovery) | `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` §7–§29B | Spec §12.10, §15.4, §16, §33, §38.4–38.5 |
| AVAILABLE float formula + closed AVAILABLE-check list | `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` §6 | Spec §12.3, §38.5, §46.2 |
| Ledger entry-type catalog & semantics | `domains/05-DIGITAL-FLOAT-LEDGER.md` | Spec §38.2–38.3, §46.1 |
| PendingReversal lifecycle & evaluation trigger | `domains/06-PENDING-REVERSALS.md` | Spec §38.4, §46.5 |
| Deposit state machine (names, transitions, guards) | `domains/07-DEPOSITS.md` | Spec §33.1 |
| Manual Deposit state machine | `domains/09-MANUAL-DEPOSITS.md` | Spec §33.2 |
| Withdrawal state machine | `domains/10-WITHDRAWALS.md` | Spec §33.3 |
| FROZEN_FOR_REVIEW entry/exits/controls | `domains/10-WITHDRAWALS.md` §FROZEN (with dedicated companion `operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md` for ops) | Spec §16.15 |
| Withdrawal reason model (codes, versions, protected reasons, 409 handshake) | `domains/11-WITHDRAWAL-REASON-ENGINE.md` | Spec §16.7, §16.17–16.18, §47 |
| Agent lifecycle (5 statuses) + status × transaction disposition matrix | `domains/02-AGENTS.md` | Spec §3.5–3.6 |
| Permission catalog & dangerous-permission list | `security/03-IAM-RBAC-SECURITY.md` | Spec §5 |
| TenantContext standard | `backend/07-TENANT-CONTEXT.md` | Spec §29.13 |
| Idempotency standard (response cache vs permanent finality dedup) | `api/08-IDEMPOTENCY-STANDARD.md` | Spec §30.1, §30.9 |
| Error code catalog | `api/09-ERROR-CATALOG.md` | Spec §30.7 |
| Provider capability matrix (`withdrawal_mode`, `status_lookup_visibility`, `callback_ack_semantics`, …) | `domains/19-PROVIDER-INTEGRATIONS.md` | Spec §26 |
| Realtime event envelope & channel authorization | `domains/17-REALTIME-NOTIFICATIONS.md` | Spec §11A |
| Physical schema (tables, columns, constraints, DDL) | `database/02-FULL-DATABASE-SCHEMA.md` (per-domain schema docs 03–09 are its normative sub-owners for their tables) | Spec §38 |
| Migration standard (EXPAND→TOLERATE→ENABLE→CONTRACT, no native ENUM for state machines) | `database/11-MIGRATION-STANDARDS.md` | Spec §29.15 |
| Financial invariants (test targets) | `qa/05-FINANCIAL-INVARIANT-TESTS.md` mirrors Spec §46 verbatim as test IDs | Spec §46 |
| Monetary wire format (decimal strings + currency — wire *shape*; scale/exactness deferred to `backend/11 §6`) | `api/01-API-ARCHITECTURE.md` §Money | Spec §30.10 |
| Open business decisions | `98-OPEN-DECISION-REGISTER.md` | Spec §50, §50.1 |
| Default role-template ↔ permission matrix, SoD rules, dual-holder activation gate, extension-register completion | `security/13-DEFAULT-ROLE-TEMPLATES.md` | Spec §5.2, §5.4–5.6 |
| Limit catalog semantics, window boundary (tenant-local day — DEC-017), consumption/release, cap serialization, player caps | `domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md` | Spec §20, §20.1 |
| Currency scale catalog, `Money` value object, rounding (HALF_UP once), wire exactness, adapter scale fidelity | `backend/11-MONEY-SCALE-AND-ROUNDING.md` | Spec §4.2, §30.10 |
| Launch/M12 scale envelopes and p99 budgets (DEC-013) | `infrastructure/12-SCALE-TARGETS.md` | Spec §48.5 |
| Document front-matter, bump rules, manifest, review quorum | `implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md` | — |
| Provider-initiated credit reversals and hold revocations (events, case model, dispositions) | `domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md` | errata 6 |
| Tenant float control identity, closing statement, control projection | `domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md` | Spec §23.2, §34.4 |
| Player-initiated withdrawal cancel (feature) | `domains/27-PLAYER-WITHDRAWAL-CANCEL.md` | errata 8 |
| Feature catalog, toggle resolution model, entry-gating semantics | `domains/28-TENANT-FEATURE-TOGGLES.md` | Spec §5.5 pattern, §15.1 |
| Agent funding requests (top-up / cash-out workflow rows, approval → Flow 17/18, cash-out guards, proof integrity) | `domains/29-AGENT-FUNDING-REQUESTS.md` | errata 12 |
| Tenant reconciliation v2 (frozen feed snapshots, revisioned daily statements and notices) | `api/02-PROVIDER-PUBLIC-API.md` §7–§8 | errata 13/14 |
| Agent debt resolution, full write-off and later external recovery | `domains/30-AGENT-DEBT-WRITE-OFF.md` | errata 16; DEC-025 |
| Parent→direct-child transfer and correction policy | `domains/31-PARENT-SUBAGENT-TRANSFERS.md` | errata 17; DEC-026 |
| Statement admission, canonical capture, publication and correction lifecycle | `domains/20-REPORTING.md` §2.9 | errata 14; DEC-024 |
| SaaS operational/commercial metric definitions and availability | `domains/20-REPORTING.md` §8 | errata 18; DEC-027 |
| Emergency scopes incl. agent / threshold / rail | `domains/23-EMERGENCY-CONTROLS.md` (1.2.0) | Spec §21 |

**Rule for authors:** if you find yourself writing a lock order, a state name list, a permission string, a reason code, an error code, an event schema, or a provider capability into a document that is not its normative owner — stop and cross-reference instead.


---

<a id="src002-s007"></a>

## SRC002-S007 — 4. Document classification

Original source lines 112–119. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Document classification

**Normative** (binding on implementation): everything in `/backend`, `/database`, `/domains`, `/api`, `/security` 03–09 and 13, `qa/04–08`, `infrastructure/01–12`, `implementation/03–08`, plus `98-OPEN-DECISION-REGISTER.md` and `97-CONSISTENCY-MATRIX.md`.

**Explanatory** (context; not binding where silent): `01-PRODUCT-DOMAIN-OVERVIEW.md`, `frontend/02–05` UX narratives (the *rules* inside them — permission gates, refresh semantics, no-financial-authority — are normative and marked `NORMATIVE:` inline), `security/01–02`, `operations/01`, `implementation/01–02`.

**Operational** (binding on operators, not on code): all runbooks in `/operations 04–11`.


---

<a id="src002-s008"></a>

## SRC002-S008 — 5. Reading paths per team

Original source lines 120–144. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Reading paths per team

**Backend engineers (mandatory, in order):**
1. `01-PRODUCT-DOMAIN-OVERVIEW.md`
2. `backend/01-BACKEND-ARCHITECTURE.md`, `backend/02-LARAVEL-MODULE-STRUCTURE.md`
3. `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` ← required before touching any money code
4. `backend/07-TENANT-CONTEXT.md`, `backend/05-QUEUE-JOBS-AND-OUTBOX.md`
5. The `/domains` documents for their assigned modules
6. `api/08-IDEMPOTENCY-STANDARD.md`, `api/09-ERROR-CATALOG.md`
7. `implementation/03-DEVELOPMENT-STANDARDS.md`, `implementation/05-DEFINITION-OF-DONE.md`

**Frontend engineers:** `01` overview → `frontend/01` → their app document (`frontend/02–05`) → `frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md` → `frontend/08–09` → `api/03–06` → `api/09-ERROR-CATALOG.md`.

**Database engineers:** `backend/04` (transaction patterns govern schema needs) → `database/01–02` → per-domain schema docs → `database/10–11`.

**Security engineers:** `security/01–02` → `security/03-IAM-RBAC-SECURITY.md` → `security/04–09` → `security/10-SECURITY-TESTING-PENTEST.md` → `qa/09-SECURITY-TESTS.md`.

**DevOps/SRE:** `infrastructure/01–11` → `operations/01–02` → all runbooks → `qa/12-CHAOS-FAILURE-TESTS.md`.

**QA engineers:** `qa/01-QA-STRATEGY.md` → `qa/04–07` (state machine, invariants, concurrency, tenant isolation are the highest-value suites) → the `/domains` docs for whatever they test.

**Payment/integration engineers:** `domains/19-PROVIDER-INTEGRATIONS.md` → `api/02-PROVIDER-PUBLIC-API.md`, `api/07-WEBHOOKS-CALLBACKS.md`, `api/08` → `qa/08-PROVIDER-CONTRACT-TESTS.md` → Spec §27 (Paydrom: **nothing may be assumed**).

**Fraud/risk engineers:** `domains/15-FRAUD-RISK.md` → `domains/08`, `domains/09`, `domains/11` (customized/manual deposits and reason engine are the primary abuse surfaces) → `security/02-THREAT-MODEL.md`.


---

<a id="src002-s009"></a>

## SRC002-S009 — 6. Terminology glossary

Original source lines 145–174. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Terminology glossary

| Term | Meaning |
|---|---|
| **Tenant** | One betting company/brand/operator context; the isolation boundary for data, config, agents, money. |
| **Agent / Sub-agent** | Human payment actor holding prepaid digital float; sub-agents sit under a parent agent in a cycle-free hierarchy. |
| **Digital Float** | The only agent balance the platform tracks. Prepaid. Deposits debit it; confirmed withdrawals credit it. No physical-cash/liquidity balance exists. |
| **Ledger Balance** | Sum of the append-only float ledger for an agent float account (projection with monotonic sequence). |
| **Routing Exposure** | Float promised to an assigned-but-unconfirmed deposit. Not a ledger entry. |
| **Hard Float Hold** | Float locked after agent confirms receipt while the provider credit is pending/ambiguous. Not a ledger entry until converted. |
| **AVAILABLE Float** | `ledger_balance − active_routing_exposure − active_hard_holds`. All float-consuming operations validate against this, inside the account-locked transaction. May never go negative. |
| **PendingReversal** | A required future full-amount ledger reversal that cannot post now without violating no-negative-float. One per original ledger entry. Creation → agent RISK_FROZEN; resolution is POSTED recovery or an approved WRITTEN_OFF case, with history retained and no automatic unblock. |
| **Customized Deposit** | Confirmed deposit where confirmed ≠ requested (attribute of CONFIRMED, not a separate terminal state). DOWNWARD or UPWARD. |
| **Manual Deposit** | Agent-initiated credit to a player by Player ID, for verified corrections. Financially real; statistically excluded from all main-deposit KPIs/ranking. |
| **PAYOUT_CLAIMED** | Withdrawal state: agent declares external money already sent and supplies the payout reference. Ordinary cancel/redirect prohibited from here on. |
| **FROZEN_FOR_REVIEW** | Withdrawal state for money-in-flight ambiguity (PROCESSING + agent BLOCKED/RISK_FROZEN, or manual staff freeze). Exactly three dual-controlled staff exits. |
| **Assignment version** | Monotonic per-withdrawal counter; each redirect increments it. Agent actions carry the version; stale versions are rejected. |
| **Reason version** | Monotonic per-withdrawal-reason config version; agent submits `reason_id + reason_version`; mismatch → `409 REASON_CONFIGURATION_CHANGED`. |
| **Protected reason** | SaaS-owned withdrawal reason whose action is locked (e.g., `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT → CANCEL`, `AGENT_UNAVAILABLE_SYSTEM → REDIRECT`). |
| **External reference registry** | One tenant+scope-unique registry of external transaction references shared by normal/customized/manual deposits and withdrawal payouts. Permanent dedup. |
| **ProviderOperation** | Journal row persisted before every outbound financial provider call: intent, idempotency key, payload hash, status, attempts. Timeout ⇒ AMBIGUOUS, never FAILED. |
| **Outbox** | The only permitted asynchronous trigger written from inside a financial DB transaction. Workers publish events/callbacks from it. |
| **TenantContext** | Explicit request/job-scoped tenant scope. Missing context on a tenant-scoped query throws; never silently unscoped. |
| **Resolve-on-behalf** | Staff resolution of a paid deposit when the agent cannot/may not act. Confirm/Customized: dual control + MFA. PNF-on-behalf: one approver. |
| **Checkout session** | Short-lived server-to-server-created session that is the sole authority for iframe tenant/player/amount context. Browser parameters are never financial truth. |
| **Feature toggle** | A tenant configuration choice within a SaaS boundary (`domains/28`); entry-gating only; never mutates flight. |
| **cap_day** | The tenant-local calendar date snapshotted on each cap-consumption row (assignment / manual deposit / customization delta) at its consumption moment (`domains/24 §4.3`). |
| **Funding request** | A non-financial workflow row (`float_funding_requests`, `domains/29`) by which an agent asks for a top-up or cash-out; money moves only when finance approval executes Flow 17/18. |
| **Reconciliation feed** | The tenant-facing machine list/statement surface on the finality time basis (`api/02 §7–§8`); the reconciliation truth, whereas webhooks are notifications. |


---

<a id="src002-s010"></a>

## SRC002-S010 — 7. Entity & state-machine glossary

Original source lines 175–206. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Entity & state-machine glossary

**Major entities** (physical design in `/database`): Tenant, TenantWithdrawalReason, Agent, AgentFloatAccount, AgentFloatLedgerEntry, RoutingExposure, FloatHold, PendingReversal, ExternalTransactionRefRegistry, DepositRequest (+Assignment, +PaymentAccountSnapshot, +PaymentSubmission, +CustomizationMetadata), ManualDeposit, WithdrawalRequest (+AssignmentHistory, +PayoutDestinationSnapshot, +ReasonSnapshot), ProviderDefinition/TenantProviderIntegration/ProviderCapability/ProviderOperation/InboundProviderCallback, IdempotencyRecord, CheckoutSession, AuditEvent, TransactionStateEvent, FraudRule/Signal/Flag.

**State machines** (normative names — never invent variants):

```text
Agent lifecycle:  PENDING | ACTIVE | SUSPENDED | BLOCKED | RISK_FROZEN

Deposit:          CREATED → (NO_AGENT_AVAILABLE) → AGENT_ASSIGNED → AWAITING_PAYMENT
                  → (EXPIRED) → PAYMENT_SUBMITTED → (PAYMENT_NOT_FOUND)
                  → PROVIDER_CREDIT_PENDING → (RECOVERY_PENDING | FAILED_PROVIDER) → CONFIRMED

Manual deposit:   DRAFT → VALIDATED/HARD_HOLD_CREATED → PROVIDER_CREDIT_PENDING
                  → (RECOVERY_PENDING | FAILED_PROVIDER) → CONFIRMED

Withdrawal:       CREATED → HOLD_PENDING → (HOLD_FAILED) → PLAYER_BALANCE_HELD
                  → AGENT_ASSIGNED ⇄ REDIRECT → PROCESSING
                  → (FROZEN_FOR_REVIEW) → PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING
                  → (RECOVERY_PENDING) → CONFIRMED
                  cancel branch: CANCEL_PENDING → PROVIDER_RELEASE_PENDING → CANCELLED
                  exception branch (Flow 24): PAYOUT_CLAIMED+ → EXCEPTION_REVIEW →
                    CONFIRMED | EXCEPTION_RESOLVED_CREDIT_AGENT | EXCEPTION_RESOLVED_UNPAID

Presence:         ACTIVE | IDLE | AWAY | BUSY | OFFLINE | BLOCKED(=lifecycle-derived; may
                  be renamed LIFECYCLE_RESTRICTED)
```

**Ledger entry types (closed list):** `DEPOSIT_DEBIT, WITHDRAWAL_CREDIT, MANUAL_DEPOSIT_DEBIT, ADMIN_TOPUP, ADMIN_DEDUCTION, COMMISSION_CREDIT, ADJUSTMENT_CREDIT, ADJUSTMENT_DEBIT, REVERSAL, WITHDRAWAL_EXCEPTION_CREDIT, TRANSFER_OUT, TRANSFER_IN` (twelve; the exception credit is finality-class; transfer legs are Kind-2 operation entries, Flow 25).

**Withdrawal protected system reasons (1.5.0 additions, owner `domains/11 §7`):** `PLAYER_CANCELLED_SYSTEM` (CANCEL), `PROVIDER_HOLD_REVOKED_SYSTEM` (CANCEL). **Freeze causes (owner `domains/10 §8.1`):** `AGENT_BLOCKED, AGENT_RISK_FROZEN, STAFF, EMERGENCY, HOLD_HORIZON, PROVIDER_HOLD_REVOKED`. **Deposit attribute** `provider_reversal_status ∈ {NONE, REPORTED, RESOLVED_AGENT_RECREDITED, RESOLVED_NO_RECREDIT}` (`domains/25 §4.1`). **Feature keys:** per `domains/28 §3`. **Funding request status** (`domains/29`): `SUBMITTED | UNDER_REVIEW | APPROVED | REJECTED | EXECUTED | WITHDRAWN`.


---

<a id="src002-s011"></a>

## SRC002-S011 — 8. Financial terminology glossary

Original source lines 207–219. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Financial terminology glossary

| Term | Meaning |
|---|---|
| **Financial finality** | The point at which exactly one ledger entry posts and the transaction state becomes terminal-confirmed, coupled to a recorded provider finality reference. |
| **AMBIGUOUS** | Provider operation outcome unknown (timeout/lost response). Never mapped to FAILED. Hold retained; status lookup / same-key retry; RECOVERY_PENDING if persistent. |
| **CAS guard** | Compare-and-set transition: `UPDATE … WHERE id=? AND status=? [AND assignment_version=?]`; exactly one concurrent attempt wins. |
| **Permanent finality dedup** | Uniqueness that must never expire: ledger `(transaction_reference, entry_type)`, inbound provider event refs, external-reference registry, `(integration_id, provider_intent_reference)`. Distinct from the expiring idempotency response cache. |
| **FINANCIAL_FINALITY vs RECEIVED_ONLY** | Declared PSP callback-ack semantics: whether a 2xx acknowledgement is player-side financial finality or merely delivery receipt. RECEIVED_ONLY with no finality mechanism ⇒ PSP-mode deposits disabled. |
| **COMPLETED_ONLY vs ACCEPTED_AND_COMPLETED** | Declared status-lookup visibility: whether NOT_FOUND proves non-execution. COMPLETED_ONLY + emulated idempotency ⇒ NOT_FOUND stays AMBIGUOUS. |
| **Conservative release** | Exposure/hold release without the account lock, permitted only where provably incapable of producing an unsafe availability result. |
| **Reversal** | A new compensating ledger entry referencing the original; originals immutable; debit-direction reversals require full-amount balance sufficiency or become PendingReversal. |


---

<a id="src002-s012"></a>

## SRC002-S012 — 9. Generation tracker

Original source lines 220–255. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Generation tracker

Documents are produced in dependency order. Status: ✅ complete · 🔜 next batch · ⬜ pending.

| Batch | Documents | Status |
|---|---|---|
| 1 | `00-README-DOCUMENTATION-INDEX.md`; `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` | ✅ |
| 2 | `database/02-FULL-DATABASE-SCHEMA.md` + `database/03-FINANCIAL-LEDGER-SCHEMA.md` (DDL, constraints §12 of master prompt); `database/11-MIGRATION-STANDARDS.md` | ✅ |
| 3 | `domains/10-WITHDRAWALS.md`; `domains/11-WITHDRAWAL-REASON-ENGINE.md`; `domains/06-PENDING-REVERSALS.md` | ✅ |
| 4 | `domains/07-DEPOSITS.md`; `domains/08-CUSTOMIZED-DEPOSITS.md`; `domains/09-MANUAL-DEPOSITS.md`; `domains/05-DIGITAL-FLOAT-LEDGER.md` | ✅ |
| 5 | `backend/01–03`, `backend/05-QUEUE-JOBS-AND-OUTBOX.md`, `backend/07-TENANT-CONTEXT.md` | ✅ |
| 6 | `domains/19-PROVIDER-INTEGRATIONS.md`; `api/08-IDEMPOTENCY-STANDARD.md`; `api/09-ERROR-CATALOG.md`; `api/07-WEBHOOKS-CALLBACKS.md` | ✅ |
| 7 | `security/03-IAM-RBAC-SECURITY.md`; `security/04-MULTI-TENANT-ISOLATION.md`; `security/05-FINANCIAL-SECURITY.md`; `backend/08-AUTHENTICATION-AUTHORIZATION.md` | ✅ |
| 8 | `domains/12-ROUTING.md`; `domains/13-PRESENCE.md`; `domains/14-RANKING.md`; `domains/02-AGENTS.md`; `domains/03`, `domains/04` | ✅ |
| 9 | `domains/17-REALTIME-NOTIFICATIONS.md`; `domains/16-TELEGRAM.md`; `frontend/01`, `frontend/06`, `frontend/08` | ✅ |
| 10a | `frontend/02-AGENT-PORTAL-UX.md`; `frontend/03`; `frontend/04`; `frontend/05-IFRAME-CHECKOUT-UX.md`; `domains/18-IFRAME.md` | ✅ |
| 10b | `frontend/07-PWA-MOBILE-BEHAVIOR.md`; `frontend/09-FRONTEND-SECURITY.md`; `frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md` | ✅ |
| 11a | `/api` 01–06, 10 (architecture, provider, internal, agent, backoffice, iframe, versioning) | ✅ |
| 11b | `domains/01-TENANCY.md`; `domains/15-FRAUD-RISK.md`; `domains/20-REPORTING.md`; `domains/21-AUDIT.md`; `domains/22-SUPPORT-LOOKUP.md`; `domains/23-EMERGENCY-CONTROLS.md` | ✅ |
| 12a | `/infrastructure` 01–11 | ✅ |
| 12b | `security/01-SECURITY-ARCHITECTURE.md`; `security/02-THREAT-MODEL.md`; `security/06–12` | ✅ |
| 13a | `/qa` 01–06 (strategy, unit, integration, state machine, invariants, concurrency) | ✅ |
| 13b | `/qa` 07–12 (tenant isolation, provider contract, security, E2E, load, chaos) | ✅ |
| 14 | `/operations` 01–11 | ✅ |
| 15 | `/implementation` 01–07; `01-PRODUCT-DOMAIN-OVERVIEW.md` | ✅ |
| 15b | Tracker correction batch (Batch 12a had been marked ✅ with five files absent — see audit finding M-1): `infrastructure/02-ENVIRONMENTS.md`, `infrastructure/03-NETWORK-AND-EDGE.md`, `infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md`, `infrastructure/07-OBJECT-STORAGE.md`, `infrastructure/09-BACKUP-DR.md` | ✅ |
| 15c | Previously unscheduled but required documents: `backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md`, `backend/09-FILE-STORAGE.md`, `backend/10-ERROR-HANDLING.md`; `database/01-POSTGRESQL-ARCHITECTURE.md`, `database/04-DEPOSIT-SCHEMA.md`, `database/05-WITHDRAWAL-SCHEMA.md`, `database/06-AGENT-SCHEMA.md`, `database/07-AUTHORIZATION-SCHEMA.md`, `database/08-PROVIDER-INTEGRATION-SCHEMA.md`, `database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md`, `database/10-INDEXING-PARTITIONING-PERFORMANCE.md` | ✅ |
| 16 | `97-CONSISTENCY-MATRIX.md`; `98-OPEN-DECISION-REGISTER.md`; final audit → `99-DOCUMENTATION-CONSISTENCY-AUDIT.md` (**VERDICT: PASS**, all findings closed) | ✅ |
| 19 | Release 2.1.0: bounded complete captures and availability qualification; canonical manifest and version hygiene; repeatable verifier in `scripts/`; current review `99 §13` | Authored; actual documentation checks in VERIFICATION-RESULTS.json; runtime gates pending |
| 18 | Release 2.0.0: `domains/30–31`; updated owners and consumers in root CHANGELOG; three v2 statement JSON fixtures in `docs-external/integration/fixtures/`; review `99 §12` | ✅ authored and documentation-checked; runtime gates pending |
| 17 | Gap batch A/B + feature-toggle framework (release 1.5.0, CHG-0005): `security/13`, `domains/24–28`, `backend/11`, `infrastructure/12`, `implementation/08`, `domains/23` 1.2.0, root `CHANGELOG.md`; items 10/11 authored in the same release — `domains/29`, `api/02 §7–§8`; owner insertions per `archive/LIBRARY-ADDENDA-1.5.0.md`; `99 §10` | ✅ |

**Library inventory: 160 live files** (= root `docs-manifest.json` count): 138 engineering, 18 external documents, 3 external JSON contract fixtures and root CHANGELOG. Archive files are historical and excluded. New domains30/31 are integrated into the owners, permissions, schema, APIs, UI, runbooks and QA obligations. The frozen specification and prior audit reports are retained; current amendments live in the errata. Release 2.1.0 keeps the same 160 live-file inventory; `scripts/` and root packaging companions are excluded from that live count but covered by package hashes. It is a documentation deliverable, not a deployed application or a substitute for the human review and production evidence in `implementation/06–08`.

Current business decisions and their precise status are in `98-OPEN-DECISION-REGISTER.md`; debt loss allocation, partial recovery and commercial pricing/billing remain explicitly undecided or policy-dependent. No historical decision count is a current readiness claim.


---

<a id="src002-s013"></a>

## SRC002-S013 — 10. Cross-reference map (core rules → consumers)

Original source lines 256–290. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Cross-reference map (core rules → consumers)

```text
FINANCIAL-TRANSACTION-PATTERNS §4–6 (pattern, lock order, AVAILABLE)
  ← consumed by: domains/05,06,07,08,09,10; database/02,03; qa/05,06;
    implementation/04 (financial PR checklist); security/05

Deposit state machine (domains/07)
  ← frontend/02,05; api/04,06; qa/04; domains/12 (routing); operations/03

Withdrawal state machine + FROZEN_FOR_REVIEW (domains/10)
  ← frontend/02,03; api/04,05; qa/04,06; operations/09; security/05; domains/11,12

Reason engine (domains/11)
  ← domains/10,14; frontend/02,03; api/04,05,09; qa/04; security/03 (dangerous perms)

Agent lifecycle + disposition matrix (domains/02)
  ← domains/07,09,10,12,13; frontend/02,03; security/03; operations/09,10

TenantContext (backend/07)
  ← every backend/domain doc; infrastructure/06; qa/07; security/04

Idempotency standard (api/08)
  ← backend/04,05; domains/19; api/02–07; qa/06,08

Error catalog (api/09)
  ← all /api docs; frontend/01–05; qa suites

Provider capabilities (domains/19)
  ← backend/04 flows 12,16,23; api/02,07; qa/08; operations/05

Realtime envelope (domains/17)
  ← frontend/06,08; backend/05; infrastructure/05; qa/10
```


---

<a id="src002-s014"></a>

## SRC002-S014 — 11. Conventions used across the library

Original source lines 291–303. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Conventions used across the library

- Section template per document: Purpose, Scope, Non-goals, Definitions, Architecture, Data model, Interfaces/APIs, State changes, Authorization, Security, Error handling, Concurrency, Idempotency, Audit, Observability, Edge cases, Failure modes, Tests, Acceptance criteria, Open decisions, Dependencies, Implementation notes. Sections are present even when short.
- `NORMATIVE:` prefix marks binding sentences inside otherwise explanatory documents.
- `Source requirement: Spec §x.y` traceability tags on important financial/business constraints.
- `OPEN BUSINESS DECISION` / `ODR §50.x` marks intentionally undecided items; IDs are spec-anchored (`D-50.n` / `D-50.1.n` / `D-L*`) and resolve in `98-OPEN-DECISION-REGISTER.md` (convention per audit finding M-2).
- `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION:` marks cloud capabilities that must be re-verified at implementation time.
- Money is always decimal strings with explicit currency in every contract (Spec §30.10); no numeric JSON money anywhere in examples.
- State/status values in code blocks are the exact stored strings.
- Every document opens with the `implementation/08 §3` front-matter block (`doc_id`, `doc_version`, `status`, `changed_on`, `change_ref`); bumps and the library release follow `implementation/08 §4–§5`.
- Feature keys in prose are cited as `toggle: \`domains/28 §3\` key <key>`; the catalog is the only place a key is defined.



---

<a id="src002-s015"></a>

## SRC002-S015 — 12. Release 2.0 reading guide

Original source lines 304–308. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Release 2.0 reading guide

For the six selected changes read `domains/24` (cap basis), `domains/20 §2.9` and `api/02 §7–8` (statements and totals), `domains/30` (debt write-off), `domains/31` (transfers), and `domains/20 §8` plus `frontend/04` (SaaS metrics). Plain examples are repeated in the relevant agent/backoffice guides. The three JSON fixtures are exact public v2 response examples, with metadata and hashes in the manifest. Existing cash-out reports remain; no new settlement-tracking feature is introduced.

New entity glossary: DebtResolutionPolicy, DebtWriteOffCase, DebtWriteOffRecovery, FloatTransferPolicy, FloatTransfer, ObligationEvaluationRun, CapConsumption, StatementDayWindow, ReportCapture, StatementPublication, StatementArtifact and StatementRevisionNotice. Their lifecycle strings belong to `domains/30/31/20` and physical constraints to `database/02`; consumers must import those contracts rather than inventing another state list.
