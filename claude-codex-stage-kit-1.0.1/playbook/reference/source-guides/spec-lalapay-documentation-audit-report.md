# Source guide — spec/LALAPAY-DOCUMENTATION-AUDIT-REPORT

Baseline version: **1.0.0**. Classification: **AUDIT**.

Unmodified source: [docs-engineering/spec/LALAPAY-DOCUMENTATION-AUDIT-REPORT.md](../baseline-2.1.0/docs-engineering/spec/LALAPAY-DOCUMENTATION-AUDIT-REPORT.md). SHA-256: `61c422b4796fdf68154dee4f6dd624c8e1e198eea587da707150702099736cdf`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.01](../../engineering/E00/E0.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC138-S001: Document preamble and metadata](#src138-s001)
- [SRC138-S002: LALA PAY — FULL PAYMENT-PLATFORM DOCUMENTATION AUDIT](#src138-s002)
- [SRC138-S003: A. EXECUTIVE SUMMARY](#src138-s003)
- [SRC138-S004: B. DOCUMENTATION INVENTORY](#src138-s004)
- [SRC138-S005: B.1 Engineering library — `docs-engineering/` (116)](#src138-s005)
- [SRC138-S006: B.2 External library — `docs-external/` (24)](#src138-s006)
- [SRC138-S007: B.3 Documents referenced but ABSENT from the corpus](#src138-s007)
- [SRC138-S008: C. DOCUMENT AUTHORITY / VERSION MAP](#src138-s008)
- [SRC138-S009: D. RECONSTRUCTED SYSTEM ARCHITECTURE](#src138-s009)
- [SRC138-S010: E. DOMAIN MODEL](#src138-s010)
- [SRC138-S011: F. FINANCIAL ARCHITECTURE](#src138-s011)
- [SRC138-S012: F.1 The money model as documented](#src138-s012)
- [SRC138-S013: F.2 Where money (or money-like value) changes — completeness check](#src138-s013)
- [SRC138-S014: F.3 Ledger audit against the master-prompt checklist](#src138-s014)
- [SRC138-S015: G. FINANCIAL INVARIANTS](#src138-s015)
- [SRC138-S016: H. DEPOSIT STATE MACHINE](#src138-s016)
- [SRC138-S017: H.1 Transition catalog (reconstructed)](#src138-s017)
- [SRC138-S018: H.2 Scenario answers (master prompt §8 list)](#src138-s018)
- [SRC138-S019: I. WITHDRAWAL STATE MACHINE](#src138-s019)
- [SRC138-S020: I.1 Transition catalog (reconstructed)](#src138-s020)
- [SRC138-S021: I.2 The seven prohibited outcomes — verification](#src138-s021)
- [SRC138-S022: I.3 Gaps specific to withdrawals](#src138-s022)
- [SRC138-S023: J. AGENT ROUTING ARCHITECTURE](#src138-s023)
- [SRC138-S024: K. PROVIDER INTEGRATION ARCHITECTURE](#src138-s024)
- [SRC138-S025: L. DATABASE ARCHITECTURE REVIEW](#src138-s025)
- [SRC138-S026: L.1 Constraint findings](#src138-s026)
- [SRC138-S027: M. CONCURRENCY / RACE CONDITION REVIEW](#src138-s027)
- [SRC138-S028: N. IDEMPOTENCY MATRIX](#src138-s028)
- [SRC138-S029: O. MULTI-TENANT SECURITY REVIEW](#src138-s029)
- [SRC138-S030: P. AUTHENTICATION / AUTHORIZATION REVIEW](#src138-s030)
- [SRC138-S031: Q. API + IFRAME SECURITY REVIEW](#src138-s031)
- [SRC138-S032: R. FRAUD / ABUSE REVIEW](#src138-s032)
- [SRC138-S033: S. INFRASTRUCTURE / QUEUE / REDIS REVIEW](#src138-s033)
- [SRC138-S034: T. FAILURE-RECOVERY REVIEW](#src138-s034)
- [SRC138-S035: U. RECONCILIATION ARCHITECTURE](#src138-s035)
- [SRC138-S036: V. REPORTING ARCHITECTURE](#src138-s036)
- [SRC138-S037: W. PERFORMANCE / SCALABILITY REVIEW](#src138-s037)
- [SRC138-S038: X. TESTING STRATEGY](#src138-s038)
- [SRC138-S039: Y. ADVERSARIAL SCENARIO MATRIX](#src138-s039)
- [SRC138-S040: Z. CONTRADICTION MATRIX](#src138-s040)
- [SRC138-S041: P0 CRITICAL BLOCKERS](#src138-s041)
- [SRC138-S042: BLOCKER-001 — Authoritative specification absent (process P0)](#src138-s042)
- [SRC138-S043: P0-001 — Reversal guard uses ledger balance, not AVAILABLE (DOCUMENTED BUT UNSAFE)](#src138-s043)
- [SRC138-S044: P0-002 — Ledger finality uniqueness not tenant-scoped; reference generation undefined](#src138-s044)
- [SRC138-S045: P0-003 — Staff/batch ledger operations lack permanent dedup; idempotency scope unrepresentable](#src138-s045)
- [SRC138-S046: P0-004 — Provider hold lifetime unmodeled; no post-payout definitive-failure path](#src138-s046)
- [SRC138-S047: P0-005 — Emergency mass-cancellation can cancel PROCESSING withdrawals (DOCUMENTED BUT UNSAFE)](#src138-s047)
- [SRC138-S048: P1 HIGH-PRIORITY ISSUES](#src138-s048)
- [SRC138-S049: P2 IMPROVEMENTS](#src138-s049)
- [SRC138-S050: P3 (documentation cleanup)](#src138-s050)
- [SRC138-S051: MISSING REQUIREMENTS](#src138-s051)
- [SRC138-S052: DECISIONS REQUIRED](#src138-s052)
- [SRC138-S053: DOCUMENTED BUT UNSAFE REQUIREMENTS](#src138-s053)
- [SRC138-S054: RECOMMENDED ARCHITECTURE CHANGES (all within Laravel + PostgreSQL + Redis)](#src138-s054)
- [SRC138-S055: RECOMMENDED DOCUMENTATION CHANGES](#src138-s055)
- [SRC138-S056: RECOMMENDED IMPLEMENTATION ORDER](#src138-s056)
- [SRC138-S057: PRE-IMPLEMENTATION CHECKLIST (coding may begin when every item is checked)](#src138-s057)
- [SRC138-S058: VERIFICATION OF THIS ANALYSIS (master prompt §54)](#src138-s058)

<a id="src138-s001"></a>

## SRC138-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: spec/LALAPAY-DOCUMENTATION-AUDIT-REPORT
doc_version: 1.0.0
status: AUDIT
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src138-s002"></a>

## SRC138-S002 — LALA PAY — FULL PAYMENT-PLATFORM DOCUMENTATION AUDIT

Original source lines 9–18. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# LALA PAY — FULL PAYMENT-PLATFORM DOCUMENTATION AUDIT

**Scope:** `lalapay-ALL-DOCUMENTS-140.zip` (140 files, 1,030,532 bytes) and `lalapay-external-docs-v2.zip` (25 entries, byte-identical to `lalapay-complete/docs-external/`).
**Audit date:** 2026-08-26. **Code written:** none. **Migrations written:** none.
**Method:** every file was read (full read for all normative/financial documents; targeted read + keyword sweeps for UX/runbook/marketing documents), then cross-referenced by grep for state names, constraint names, permission strings, ODR IDs, event names, and flow numbers.

All finding IDs in this report are stable (`P0-nnn`, `P1-nnn`, `P2-nnn`, `P3-nnn`, `DEC-nnn`, `BLOCKER-nnn`, `INV-nnn`, `RACE-nnn`, `DB-nnn`, `SEC-nnn`, `DOC-nnn`) and can be referenced directly ("fix P0-001 through P0-005").

---


---

<a id="src138-s003"></a>

## SRC138-S003 — A. EXECUTIVE SUMMARY

Original source lines 19–41. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## A. EXECUTIVE SUMMARY

**Verdict: `READY WITH BLOCKERS`** — for foundation/tenancy/IAM/provider-abstraction work. **`NOT READY`** for ledger, deposit, withdrawal, and production work until the P0 items below are resolved.

This is an unusually strong documentation library. The financial core is designed the right way around: PostgreSQL is the only financial authority; every money mutation is a three-phase pattern (pure-DB intent commit → provider call outside any transaction → pure-DB CAS-guarded finality commit); a canonical lock order exists; AVAILABLE float is validated under the account row lock; exactly-once finality is backstopped by a partial unique index; provider timeouts are AMBIGUOUS-never-FAILED; the outbox is the only asynchronous trigger inside a financial transaction; deposits are structurally never reassigned; withdrawals have a PAYOUT_CLAIMED structural lock and a dual-controlled FROZEN_FOR_REVIEW regime; the external-reference registry is unified and permanent; audit and ledger are append-only by grant revocation *and* trigger. The library's own consistency audit (`99`) is real work, not theatre — its mechanical checks hold.

However, the library has five defects that can each produce **money that cannot be reconciled without a design change**, plus one process blocker:

| ID | One-line summary | Class |
|---|---|---|
| **BLOCKER-001** | The declared source of truth — `agent_payment_platform_authoritative_v4_4_Final.md` — is **not in the corpus**. 785 `Spec §…` citations and the library's own precedence rule ("the specification wins") are unverifiable. | Process / authority |
| **P0-001** | Debit-direction REVERSAL posting (Flows 21/23) is gated on `ledger_balance`, while `backend/04 §6` (the normative owner) requires the **AVAILABLE** check. With active holds in flight (explicitly sanctioned for RISK_FROZEN agents), a reversal can drain the balance under a hold; the subsequent `DEPOSIT_DEBIT` — posted **after the provider has already credited the player** — fails the `balance_after >= 0` CHECK forever. Player credited, agent never debited, deposit permanently stuck. | Financial / irrecoverable |
| **P0-002** | `ux_ledger_finality UNIQUE (transaction_reference, entry_type)` is **global**, while `deposit_requests.reference` is `UNIQUE (tenant_id, reference)` and the reference-generation rule is undefined. A cross-tenant reference collision blocks finality after the player was credited. Also a cross-tenant existence oracle. | Financial / tenant isolation |
| **P0-003** | Staff and batch ledger operations (`ADMIN_TOPUP`, `ADMIN_DEDUCTION`, `COMMISSION_CREDIT`, `ADJUSTMENT_*`, direct `REVERSAL`) have **no permanent (Kind-2) dedup** — only the expiring Kind-1 response cache, which `api/08 §2` itself says "may NEVER be the thing preventing a second financial effect". Worse, `idempotency_records` cannot even represent the documented `(user, operation_type, key)` scope: its UNIQUE uses two nullable columns, so for staff/agent surfaces the claim-first serialization does not bind. Double top-up = created money. | Financial / duplicate credit |
| **P0-004** | Provider-side **hold lifetime is unmodeled** (the partner questionnaire asks about it; no capability column, no state, no timer consumes the answer), and there is **no terminal path for a post-payout definitive provider failure** (`withdrawals.resolve_post_payout_exception` exists as a permission with no flow/state). A hold that lapses provider-side while the withdrawal sits AGENT_ASSIGNED/PROCESSING yields a player with cash **and** balance, or a withdrawal stuck forever between PAYOUT_CLAIMED and CONFIRMED. | Financial / double payout |
| **P0-005** | `domains/23 §3` lets emergency **mass-cancellation hit PROCESSING withdrawals** (only FROZEN, PAYOUT_CLAIMED+, CANCEL/RELEASE_PENDING are allow-list excluded). PROCESSING is exactly the window where the agent may already have paid out but not yet entered the reference — the reason FROZEN_FOR_REVIEW exists. A system actor bypasses the §16.16 unpaid attestation. **DOCUMENTED BUT UNSAFE** — release-after-payout. | Financial / double payout |

None of these require new infrastructure, microservices, or a different stack. All are fixable inside the existing Laravel + PostgreSQL + Redis design with small, local changes (an index definition, a guard basis, one column, one state, one allow-list entry, one reference-generation rule). But they must be fixed **in the documents first**, because the library is the contract every team builds from.

Beyond the P0s: 10 P1 issues (stale IN_FLIGHT recovery, lost fan-out on queue loss, withdrawal inactivity, FAILED_PROVIDER deposit disposition, callback content validation, capability-column drift, vague routing retry window, agent-MFA contradiction, unregistered library-introduced decisions), 12 P2 improvements, 5 P3 cleanups, 19 pre-existing open business decisions (all with interim defaults), and 13 new decisions this audit surfaces.

---


---

<a id="src138-s004"></a>

## SRC138-S004 — B. DOCUMENTATION INVENTORY

Original source lines 42–45. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## B. DOCUMENTATION INVENTORY

**Corpus shape** (both archives): one root `lalapay-complete/` with `docs-engineering/` (116 files, 921,820 bytes) and `docs-external/` (24 files, 108,712 bytes). The "v2" external archive is identical to the embedded copy (diff -rq: no differences). No README at repository root; no ADR directory; no changelog file; no diagrams (all diagrams are ASCII inside `.md`); one OpenAPI file; no test plans beyond `/qa`; no code.


---

<a id="src138-s005"></a>

## SRC138-S005 — B.1 Engineering library — `docs-engineering/` (116)

Original source lines 46–61. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### B.1 Engineering library — `docs-engineering/` (116)

| Folder | Files | Notes |
|---|---|---|
| root | `00-README-DOCUMENTATION-INDEX.md` (normative index + ownership registry + glossary), `01-PRODUCT-DOMAIN-OVERVIEW.md` (explanatory), `97-CONSISTENCY-MATRIX.md` (normative traceability), `98-OPEN-DECISION-REGISTER.md` (normative for open decisions), `99-DOCUMENTATION-CONSISTENCY-AUDIT.md` (prior audit, verdict PASS) |
| `backend/` (10) | 01 architecture · 02 module structure · 03 domain services/commands · **04 FINANCIAL-TRANSACTION-PATTERNS (the load-bearing document: pattern, lock order, AVAILABLE, 23 flows)** · 05 queues/outbox · 06 schedulers · 07 TenantContext · 08 authn/authz · 09 file storage · 10 error handling |
| `database/` (11) | 01 PostgreSQL architecture · **02 FULL SCHEMA (DDL)** · **03 FINANCIAL LEDGER SCHEMA (DDL)** · 04 deposit · 05 withdrawal · 06 agent · 07 authorization · 08 provider/iframe · 09 audit/fraud/reporting · 10 indexing/partitioning · 11 migration standards |
| `domains/` (23) | 01 tenancy · 02 agents · 03 hierarchy · 04 payment accounts · **05 float ledger** · **06 pending reversals** · **07 deposits** · 08 customized · 09 manual deposits · **10 withdrawals** · 11 reason engine · 12 routing · 13 presence · 14 ranking · 15 fraud · 16 telegram · 17 realtime · 18 iframe · **19 provider integrations** · 20 reporting · 21 audit · 22 support lookup · 23 emergency controls |
| `api/` (10) | 01 conventions · 02 provider public · 03 internal · 04 agent portal · 05 backoffice · 06 iframe · **07 webhooks/callbacks** · **08 idempotency** · 09 error catalog · 10 versioning |
| `security/` (12) | 01 architecture · 02 threat model · **03 IAM/RBAC** · 04 tenant isolation · **05 financial security** · 06 API/webhook · 07 iframe/browser · 08 PII · 09 secrets · 10 pentest · 11 incident response · 12 SDLC |
| `frontend/` (10) | 01 architecture · 02 agent portal · 03 backoffice · 04 SaaS admin · 05 iframe checkout · 06 realtime UI · 07 PWA · 08 state · 09 frontend security · 10 a11y |
| `infrastructure/` (11) | 01 Laravel Cloud · 02 environments · 03 network/edge · 04 PostgreSQL infra · 05 Redis · 06 workers/queues · 07 object storage · 08 observability · 09 backup/DR · 10 scaling · 11 deploy/rollback |
| `qa/` (12) | 01 strategy · 02 unit · 03 integration · 04 state machine · **05 financial invariants** · **06 concurrency/race** · 07 tenant isolation · 08 provider contract · 09 security · 10 E2E · 11 load · 12 chaos |
| `operations/` (11) | 01 guide · 02 health center · **03 reconciliation** · 04 runbook template · 05 provider outage · 06 DB outage · 07 Redis outage · 08 queue backlog · 09 frozen withdrawal · 10 pending reversal · 11 security incident |
| `implementation/` (7) | 01 roadmap (E0–E18) · 02 module dependency map · 03 dev standards · 04 code-review checklist · 05 DoD · 06 pre-production checklist · 07 go-live checklist |


---

<a id="src138-s006"></a>

## SRC138-S006 — B.2 External library — `docs-external/` (24)

Original source lines 62–65. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### B.2 External library — `docs-external/` (24)

`00-EXTERNAL-DOCS-INDEX.md`; `integration/` (01 OpenAPI 3.2 YAML, 02 integration guide, 03 certification guide, 04 provider capability questionnaire, 12 sandbox guide, 13 iframe embedding reference, 14 API versioning policy); `partners/` (05 Paydrom brief, 06 Paydrom question letter); `tenant/` (07 onboarding, 08 backoffice user guide, 09 sales one-pager, 15 product deck outline, 16 SLA & incident comms); `agent/10-AGENT-HANDBOOK.md`; `web/11-WEBSITE-COPY.md`; `business/96-BUSINESS-READINESS.md`.


---

<a id="src138-s007"></a>

## SRC138-S007 — B.3 Documents referenced but ABSENT from the corpus

Original source lines 66–76. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### B.3 Documents referenced but ABSENT from the corpus

| Referenced as | Referenced by | Status |
|---|---|---|
| `agent_payment_platform_authoritative_v4_4_Final.md` ("Authoritative V4.4 Specification, frozen prose baseline, 2026-08-19") | `00-README` header; 785 `Spec §` citations across the library; `98` IDs are keyed to its §50/§50.1 | **MISSING → BLOCKER-001** |
| "the master prompt" (§5, §8, §11–§13, §28, §33–§35, §37, §40, §43, §45, §51, §53–§55) | `00-README §3`, `97`, `99`, many docs | Missing (the generation prompt that produced the library — not the audit prompt supplied to me) |
| "Batch-16 session record" (evidence commands/outputs of the prior audit) | `99` header | Missing |
| `schema.sql` snapshots, `CODEOWNERS`, CI lint configs | `database/11 §8`, `backend/07 §8` | Not yet existing (expected — no code yet) |

---


---

<a id="src138-s008"></a>

## SRC138-S008 — C. DOCUMENT AUTHORITY / VERSION MAP

Original source lines 77–101. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## C. DOCUMENT AUTHORITY / VERSION MAP

**Declared precedence (from `00-README` header and §3–§4):**
1. Authoritative V4.4 Specification (absent) wins over everything.
2. Where two engineering documents conflict, the **normative owner** in `00-README §3` wins.
3. Classification: Normative = `/backend`, `/database`, `/domains`, `/api`, `security/03–09`, `qa/04–08`, `infrastructure/11`, `implementation/03–07`, `97`, `98`. Explanatory = `01-overview`, `frontend/02–05` narratives (inline `NORMATIVE:` sentences bind), `security/01–02`, `operations/01`, `implementation/01–02`. Operational = runbooks `operations/04–11`.
4. `98` (spec-anchor ID convention `D-50.n`) supersedes the `ODR-nn` convention once declared in `00-README §11` (recorded as finding M-2 in `99`).

**Versioning facts:** no document carries a version number or a date except the index (which dates the *spec* to 2026-08-19); file mtimes are all 2026-08-26 07:39–08:05. There is no changelog. The library describes itself as "COMPLETE, 122 documents" (`00-README §9`, `99 §3`) — the corpus actually contains 116 engineering documents + 24 external documents = 140; the external set is **not classified by the index at all** (DOC-002).

| Tier | Documents | Notes |
|---|---|---|
| **AUTHORITATIVE (declared, absent)** | V4.4 Specification | Cannot be applied → all "Spec wins" resolutions below are flagged as provisional |
| **NORMATIVE (owner documents)** | `backend/04`, `database/02`, `database/03`, `domains/05–12, 19`, `api/07–09`, `security/03`, `backend/07`, `98`, `97` | Highest binding weight inside the corpus |
| **NORMATIVE (consumers)** | remaining `/backend`, `/database`, `/domains`, `/api`, `security/04–09`, `qa/04–08`, `infrastructure/11`, `implementation/03–07` | Must cite, not restate, owners |
| **SUPPORTING / EXPLANATORY** | `01-overview`, `frontend/*`, `security/01–02`, `operations/01`, `implementation/01–02`, `qa/01–03, 09–12`, `infrastructure/01–10` | Binding only where marked `NORMATIVE:` |
| **OPERATIONAL** | `operations/04–11` | Bind operators |
| **EXTERNAL / UNCLASSIFIED** | all of `docs-external/` | Partner-facing contracts; `02-INTEGRATION-GUIDE` declares the OpenAPI "authoritative for shapes" — but no rule ranks external vs engineering documents (DOC-002) |
| **SUPERSEDED** | the `ODR-nn` ID convention in early `00-README §11` wording | by `98 §header` |
| **CONFLICTING** | see §Z (Contradiction Matrix) — 14 rows | |

**Recommended authority rule (to add to `00-README §3`):** engineering normative owners win over external documents for behavior; external OpenAPI wins for *wire shape* of the provider surface only after being regenerated from the internal `api/02` source (per `api/01 §9` toolchain rule); the external iframe/postMessage reference must be regenerated from `domains/18 §7` (currently contradicts it — P2-001).

---


---

<a id="src138-s009"></a>

## SRC138-S009 — D. RECONSTRUCTED SYSTEM ARCHITECTURE

Original source lines 102–170. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## D. RECONSTRUCTED SYSTEM ARCHITECTURE

**What it is:** a multi-tenant, white-label, *prepaid* betting-agent payment SaaS (`01-overview §2`). The platform never holds or transmits funds (`business/96 B-1`): players pay agents' real bank/mobile-money accounts directly; agents pre-fund "digital float" with the tenant off-platform; the platform tracks float as an append-only ledger and drives the betting provider's wallet (credit on deposit; hold/confirm/release on withdrawal) through adapters.

**Actors:** SaaS Owner/Admin (platform config, provider definitions, protected reasons, cross-tenant analytics, impersonation) · Tenant staff (granular permissions; finance, risk, support, agent-manager roles are templates) · Agent / Sub-agent (lifecycle `PENDING|ACTIVE|SUSPENDED|BLOCKED|RISK_FROZEN`; float account; payment accounts; Telegram) · Player (only via the tenant's iframe checkout session; never authenticates to the platform) · Provider/PAM/PSP (the wallet authority; reached only through `ProviderAdapter`).

**Runtime topology (reconstructed from `backend/01–07`, `infrastructure/01–11`):**

```text
Tenant site (cashier page)                    Tenant/provider backend
   │ embeds iframe URL (token)                    │ server-to-server, HMAC-signed
   ▼                                              ▼
┌──────────── Laravel modular monolith (Laravel Cloud) ────────────┐
│ Surfaces: iframe · agent PWA · tenant backoffice · SaaS admin ·  │
│           provider API (sessions/status/callback ingress) ·      │
│           internal ops                                           │
│ Kernel: TenantContext (throw-on-missing) · money VO · errors     │
│ Modules (28): Tenancy Identity Authorization Agents Hierarchy    │
│   PaymentAccounts FloatLedger Deposits Customized Manual         │
│   Withdrawals Reasons Routing Presence Ranking Fraud Reporting   │
│   Audit Notifications Telegram Realtime Iframe ProviderIntegr.   │
│   Idempotency Reconciliation SupportLookup SystemHealth Emergency│
│ Financial machinery: FinancialTransaction::intent()/::finality() │
└───────┬───────────────────────────┬─────────────────────┬────────┘
        │ SELECT…FOR UPDATE, CAS,   │ outbox rows only    │ Phase B (outside tx)
        ▼ unique constraints        ▼                     ▼
  PostgreSQL (sole financial   Redis: presence truth,   Provider adapters →
  authority; READ COMMITTED    queue transport, cache,  betting wallet API
  + explicit locks; app_rw /   broadcast, rate limits,  (credit/hold/confirm/
  app_migrate / app_ro roles)  sessions — flush-safe    release/refund/status)
        ▲                                                  │
        │ inbox (UNIQUE integration+event_ref)            │ callbacks (HMAC raw body,
        └──────────────────────────────────────────────────┘ ±300 s window)
  Workers: financial-recovery · financial · fanout · notifications ·
  telegram · webhooks · reports-exports · maintenance (per-pool isolation)
  Scheduler: 1-min expiry/recovery/SLA scans; advisory-lock singletons
  Reconciliation: read-only role; 12 suites; never silent repair
```

**Dependency map (actual, from `implementation/02` layers + `backend/04` flows):**

```text
Tenant (settings snapshotted into transactions)
  ↓
Checkout session (server-created; sole iframe authority)  ──▶ provider_intents (permanent)
  ↓
DepositRequest / WithdrawalRequest (state machines, CAS on status[+assignment_version])
  ↓                                      ↓
Routing (Stage-1 Redis advisory → Stage-2 re-verify under lock)
  ↓                                      ↓
Agent (lifecycle gate) + AgentPaymentAccount snapshot     Agent (no float math for withdrawals)
  ↓
AgentFloatAccount row lock (position 2) ─▶ RoutingExposure / FloatHold (position 3)
  ↓
ExternalTransactionRefRegistry INSERT (position 4; permanent dedup)
  ↓
ProviderOperation intent (PENDING, persisted key) ─▶ Phase B adapter call ─▶ SUCCESS | DEFINITIVE_FAILURE | AMBIGUOUS
  ↓
Phase C: FloatLedgerEntry append (position 5; ux_ledger_finality) + PendingReversal evaluation (RISK_FROZEN)
  ↓
Outbox / TransactionStateEvent / AuditEvent (position 6) ─▶ realtime · Telegram · webhooks · freeze fan-out
  ↓
Reconciliation suites (15 m / nightly) · Health Center · Fraud signals · Reports (snapshot-only)
```

**Key architectural decisions (all sound, all confirmed consistent across owners):** modular monolith, no microservices/CQRS/event sourcing (`backend/01 §2`); READ COMMITTED + explicit row locks, not SERIALIZABLE (`database/01 §5`); TEXT+CHECK statuses, never native ENUM (`database/02 §3.5`); NUMERIC(18,2) money, decimal strings on the wire (`api/01 §2`); tenant isolation by row + composite `(tenant_id, id)` FKs + TenantContext throw-on-missing + uniform 404 (`backend/07 §4.3`); Redis flush-tolerant by inventory (`infrastructure/05 §2`); outbox-only async trigger (`backend/05 §3`); dual control via payload-hash-bound approvals executed in the same commit (`database/07 §5`).

---


---

<a id="src138-s010"></a>

## SRC138-S010 — E. DOMAIN MODEL

Original source lines 171–200. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## E. DOMAIN MODEL

Major entities and the relationships that carry financial meaning (physical owners: `database/02`, `database/03`):

| Entity | Key relationships / constraints that matter |
|---|---|
| `tenants` | isolation root; `operating_currency` (one per tenant, V1) |
| `agents` | `(tenant_id,id)` anchor; status CHECK 5 values; never deleted |
| `agent_float_accounts` | 1 per (tenant, agent, currency); `ledger_balance ≥ 0` CHECK; `last_sequence`; **the serialization point** |
| `agent_float_ledger_entries` | append-only; 9 entry types; `ck_ledger_sign`; `ux_ledger_sequence (account, seq)`; `ux_ledger_finality (transaction_reference, entry_type)` partial; `ck_finality_refs` (finality ⇒ txn ref + provider_operation_id); `ux_one_reversal_per_original` |
| `routing_exposures` | 1 per deposit; ACTIVE/RELEASED/CONVERTED_TO_HOLD/PARTIALLY_CONVERTED |
| `float_holds` | 1 per (source_type, source_id); CONVERTED ⇔ `converted_ledger_entry_id` (unique) |
| `pending_reversals` | 1 per original entry; OUTSTANDING/POSTED; no partial amount representable |
| `external_transaction_refs` | `UNIQUE (tenant_id, scope_key, ref_norm)`; usage ∈ {DEPOSIT_SUBMISSION, MANUAL_DEPOSIT, WITHDRAWAL_PAYOUT}; outcome ACTIVE/SUCCESSFUL/TERMINAL_FAILED; never deleted |
| `deposit_requests` + `deposit_assignments` (UNIQUE deposit_id, no revoked_at) + `deposit_payment_account_snapshots` + `deposit_payment_submissions` + `deposit_customization_metadata` | never-redirect is structural; snapshot pins `account_version_id` |
| `manual_deposits` | separate table = structural KPI exclusion; FK to registry row |
| `withdrawal_requests` + `withdrawal_assignments` (`ux_one_unrevoked_assignment`, `ux_assignee_once`, `ux_assignment_version`) + `withdrawal_payout_destination_snapshots` + `withdrawal_reason_snapshots` (`(withdrawal_id, assignment_version)` UNIQUE) | `CHECK redirect_count ≤ max_reassignments`; `ck_withdrawal_payout_requires_ref` |
| `tenant_withdrawal_reasons` | `ux_withdrawal_reason_code (tenant_id, code)` unconditional; code immutable; protected action trigger-locked |
| `provider_operations` | `UNIQUE (integration_id, idempotency_key, operation_type)`; status PENDING/IN_FLIGHT/SUCCESS/FAILED/AMBIGUOUS |
| `inbound_provider_callbacks` | `ux_inbox_event (integration_id, provider_event_ref)` |
| `idempotency_records` (expiring) / `provider_intents` (permanent) | see P0-003 for the scope defect |
| `checkout_sessions` | token hashed; ACTIVE/CONSUMED/EXPIRED/REVOKED; sole iframe authority |
| `dual_approval_requests` | `approved_by <> initiated_by` CHECK; one PENDING per (resource, action); EXECUTED in executing commit |
| `audit_events`, `transaction_state_events`, `outbox_messages` | append-only; in-commit |
| IAM: `saas_users`, `tenant_users` (separate realms), `permissions`, `roles`, `user_permission_overrides` (deny wins), `platform_grant_boundaries` | |

**Reference/ID model:** numeric PKs never exposed; public refs `DP-…`, `WD-…`, `MD-…`, tenant/agent `public_ref`; **the generation rule and uniqueness scope of DP/WD/MD references is not specified anywhere** (DEC-001, P0-002).

---


---

<a id="src138-s011"></a>

## SRC138-S011 — F. FINANCIAL ARCHITECTURE

Original source lines 201–202. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## F. FINANCIAL ARCHITECTURE


---

<a id="src138-s012"></a>

## SRC138-S012 — F.1 The money model as documented

Original source lines 203–210. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### F.1 The money model as documented

- **One balance only — digital float** (`domains/05 §3–4`, `01-overview §4`): prepaid by the agent to the tenant off-platform. No player wallet on the platform (the provider is the wallet authority), no tenant balance, no platform custody, no settlement engine, no physical-cash tracking (locked decisions).
- **Four numbers per agent** (`domains/05 §3`): `ledger_balance` (Σ entries, projection with monotonic sequence), `routing_exposure` (Σ ACTIVE exposures — not ledger), `hard_hold` (Σ ACTIVE holds — not ledger), `available_float = ledger − exposure − hold` — the **only** number any float-consuming operation validates against, inside the account-locked transaction (`backend/04 §6`).
- **Deposit** = float **debit** at provider-confirmed credit (`DEPOSIT_DEBIT`, `MANUAL_DEPOSIT_DEBIT`). **Withdrawal** = float **credit** at provider-confirmed finalization (`WITHDRAWAL_CREDIT`). Withdrawals never reserve or check float (`domains/10 §9.4` — locked decision; liquidity managed operationally).
- **Staff/system entries:** `ADMIN_TOPUP`, `ADMIN_DEDUCTION`, `COMMISSION_CREDIT`, `ADJUSTMENT_CREDIT/DEBIT`, `REVERSAL` (full amount, one per original, never partial, never reversible). Debit-direction reversal that cannot post in full becomes a `PendingReversal` obligation + agent `RISK_FROZEN`; obligations auto-post oldest-first inside future credit postings, stop at first unfit (`domains/06 §6`).
- **Every money mutation is one of 23 flows** (`backend/04 §7–§29`) built from the A/B/C pattern.


---

<a id="src138-s013"></a>

## SRC138-S013 — F.2 Where money (or money-like value) changes — completeness check

Original source lines 211–227. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### F.2 Where money (or money-like value) changes — completeness check

| Value | Where it moves | Accounting rule defined? |
|---|---|---|
| Player wallet balance (provider-side) | creditPlayer (Flows 2–5), holdWithdrawal (7), confirmWithdrawal (12/14), release/refund (10/16) | Yes — always coupled to a ProviderOperation journal row and to a hold/ledger effect; provider is authority |
| Agent ledger balance | Flows 2–5, 12, 14, 17–23 | Yes — `ledgerAppend()` only, under account lock, typed entries |
| Routing exposure | Flow 1 create; Flows 2–4 convert; Flow 3 partial release; Flow 6 release; expiry worker release | Yes; conservative-release proof rule (`backend/04 §5`) |
| Hard hold | Flows 2–5 create; Phase C convert/release | Yes; `ck_converted_has_entry` |
| Pending withdrawals | never touch float until Flow 12 SUCCESS | Yes (locked) |
| Fees / platform revenue | **not modeled at all** — pricing is `business/96 B-5` NOT STARTED | Out of scope for V1 ledger (acceptable; note DEC-010) |
| Commission | `COMMISSION_CREDIT` to agent float, staff/batch actor; calculation outside | Destination = agent float (D-50.3 working interpretation) |
| Tenant ↔ agent off-platform cash (top-up/deduction evidence) | `ADMIN_TOPUP` / `ADMIN_DEDUCTION` with optional bank reference | Rule exists; **dedup does not** (P0-003) |
| Refunds to players | none on-platform (provider-side release/refund only) | Yes |
| Failed / expired / cancelled / PNF transactions | EXPIRED, PNF, HOLD_FAILED, CANCELLED: zero ledger delta; FAILED_PROVIDER: hold released, zero ledger delta | Defined — but **FAILED_PROVIDER leaves the player's cash with the agent with no disposition** (P1-004) |
| Post-payout withdrawal that the provider definitively refuses to finalize | **undefined** (P0-004) | No |
| Write-off of unsatisfiable PendingReversal | undefined by design (D-50.1.1 OPEN) | No — decision pending |


---

<a id="src138-s014"></a>

## SRC138-S014 — F.3 Ledger audit against the master-prompt checklist

Original source lines 228–247. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### F.3 Ledger audit against the master-prompt checklist

| Property | Verdict | Evidence |
|---|---|---|
| Immutable ledger entries | ✅ | `REVOKE UPDATE, DELETE … FROM app_rw` + `tg_ledger_append_only` (`database/03 §4.1`); migration lint forbids destructive DDL on the table (`database/11 §4.3`) |
| Balanced postings / double-entry | ⚠️ **Single-entry by design.** Each entry moves one account; the counter-leg is external (provider wallet / off-platform cash). This is defensible for a non-custodial prepaid model, but there is no tenant-level control account, so "Σ agent balances = tenant's liability to agents" is not a first-class identity (P2-004, DEC-010) |
| Append-only history | ✅ | as above; `balance_after` chain replay-verified (`qa/05 §2`) |
| No destructive edits | ✅ | reversals are new entries; reversals are not reversible (`domains/05 §6.8`) |
| Deterministic balances | ✅ | `last_sequence` under lock; replay equality reconciled every 15 min (`operations/03 §2`) |
| Unique transaction references | ⚠️ | `ux_ledger_finality` is global while references are tenant-unique and generation is unspecified (P0-002) |
| Transaction grouping | ✅ | `transaction_reference` + `provider_operation_id` + `correlation_id` |
| Auditability | ✅ | actor/reason/correlation on every row + paired `audit_events` with before/after balances |
| Reversals instead of edits | ✅ | `ux_one_reversal_per_original` + `ux_pending_per_original` |
| Reconciliation support | ✅ | 12 suites, read-only role, never silent repair |
| Tenant isolation | ⚠️ | composite FKs everywhere **except** the finality index (P0-002) |

**Required ledger accounts (master prompt §6 list) — disposition:** agent available float (derived, not an account — correct), agent held float (`float_holds`, not ledger — correct by spec), tenant liability / player liability / provider clearing / deposit- and withdrawal-clearing / suspense / reconciliation-difference accounts — **none exist and none are required for correctness in the non-custodial model**, but a *tenant agent-float liability control total* and a *reconciliation-difference register* (mismatch records already exist in `operations/03 §3`) are recommended as projections (P2-004). Fees/commissions: commission is an agent-float entry; fees are unmodeled (business decision B-5).

---


---

<a id="src138-s015"></a>

## SRC138-S015 — G. FINANCIAL INVARIANTS

Original source lines 248–276. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## G. FINANCIAL INVARIANTS

Extracted from `qa/05 §2` (mirrors Spec §46), `backend/04 §6`, `database/03`, `domains/05–11`; plus invariants this audit adds (INV-013 onward). Enforcement columns: DB = constraint/index/trigger; APP = guard under lock/CAS; TEST = `qa/05`/`qa/06`; DET = reconciliation detection.

| ID | Description | Modules | DB | APP | TEST | Failure consequence |
|---|---|---|---|---|---|---|
| INV-001 | `AVAILABLE ≥ 0` at all times; every debit-direction float consumer validates under the account lock | FloatLedger, Deposits, Manual, Routing | `ledger_balance ≥ 0`, `balance_after ≥ 0` (partial) | closed check list `backend/04 §6` | `qa/05` property; R1–R4 | over-reservation → provider credit without covering float (**P0-001 shows a gap: reversals bypass this**) |
| INV-002 | `ledger_balance ≥ 0` | FloatLedger | CHECK | ledgerAppend | property | negative book balance |
| INV-003 | Exactly one finality ledger entry per (transaction, finality type) | Deposits, Manual, Withdrawals | `ux_ledger_finality` | CAS Phase C | duplicate-finality injection | double debit/credit (**index must become tenant-scoped or refs global — P0-002**) |
| INV-004 | Per-account ledger sequence gapless & monotonic; `balance_after(n)=balance_after(n−1)+amount(n)` | FloatLedger | `ux_ledger_sequence` | seq under lock | property + replay | corrupted statements |
| INV-005 | Ledger append-only; originals byte-identical after reversal | FloatLedger | grants + trigger | — | row-hash snapshots | history rewrite |
| INV-006 | Every exposure/hold ends RELEASED or CONVERTED; CONVERTED ⇔ exactly one entry; no terminal transaction with ACTIVE exposure/hold | Deposits, Manual | `ck_converted_has_entry`, `ux_hold_entry` | Phase C | property + hygiene sweep 5 m | phantom reserved float |
| INV-007 | No player credit without a committed hold that becomes its debit; PNF/EXPIRED/HOLD_FAILED/CANCELLED move zero ledger value; credit = hold = \|debit\| incl. customizations | Deposits, Manual | `ck_finality_refs` | hold-before-Phase-B ordering | property | value creation |
| INV-008 | Provider timeout/lost response ⇒ AMBIGUOUS, never FAILED; AMBIGUOUS resolves only by evidence | ProviderIntegrations | status CHECK | taxonomy stickiness AP-1 | timeout injection | false failure → hold release after real credit |
| INV-009 | Every finality entry references a SUCCESS ProviderOperation; every SUCCESS financial op has its state+ledger effect | all | FK `provider_operation_id` | Phase C | property + provider-coupling suite | orphaned provider effects |
| INV-010 | Withdrawal: at most one unrevoked assignment; pairwise-distinct assignees; `redirect_count ≤ max_reassignments`; every reason snapshot ⇔ executed transition | Withdrawals | 3 uniques + CHECK | version guard | R6, R7, matrix | double payout |
| INV-011 | No cancel/redirect after PAYOUT_CLAIMED except dual-controlled staff paths; FROZEN leaves only via three commands | Withdrawals, Emergency | `ck_withdrawal_payout_requires_ref` | CAS exclusion | matrix, fuzz | release-after-payout (**P0-005 violates via emergency path**) |
| INV-012 | One reversal path per original (direct XOR obligation); no partial amounts; POSTED obligations are an age-ordered prefix; credit posts before obligation consumption; RISK_FROZEN ⇒ no new exposures/holds/assignments/manual/claims | FloatLedger, Agents | 2 uniques | Flow 21–23 | R11–R13 | obligation gaming |
| INV-013 **(new)** | A REVERSAL debit may never reduce `ledger_balance` below Σ(active exposures + holds) — i.e., reversals obey INV-001, not merely INV-002 | FloatLedger | none possible (cross-table) | **must** use AVAILABLE (fix P0-001) | add to `qa/05`: post hold → reversal → convert hold must succeed | stuck post-credit deposit |
| INV-014 **(new)** | Every staff/batch ledger entry carries a permanent, unique operation reference; a replayed staff command can never append a second entry | FloatLedger | new `UNIQUE (tenant_id, entry_type, operation_reference)` (fix P0-003) | claim-first | R16 + cache-expiry injection | created money |
| INV-015 **(new)** | A finality ledger entry's uniqueness is tenant-scoped (or references are globally unique) | FloatLedger | fix P0-002 | ref generator | constraint test | cross-tenant finality block |
| INV-016 **(new)** | Every provider-side hold has a known lifetime; no withdrawal may be routed or remain PROCESSING past the provider hold horizon without renewal or freeze | Withdrawals, ProviderIntegrations | `hold_expires_at` column (fix P0-004) | scheduler | state-machine tests | double payout |
| INV-017 **(new)** | No system actor may cancel a withdrawal in PROCESSING; system-authored destructive transitions from PROCESSING are freezes only | Withdrawals, Emergency | — | allow-list (fix P0-005) | emergency fuzz | release-after-payout |
| INV-018 **(new)** | Every `provider_operations` row in IN_FLIGHT older than its class timeout is treated as AMBIGUOUS by the recovery scan | ProviderIntegrations | partial index widened (fix P1-001) | recovery worker | crash-mid-B test | stranded operation |
| INV-019 **(new)** | For every agent in BLOCKED/RISK_FROZEN, no withdrawal remains PROCESSING beyond the fan-out SLO — detected and executed by a DB-driven sweep, not only by outbox fan-out | Withdrawals, Agents | — | sweep (fix P1-002) | queue-loss chaos | stranded in-flight money |
| INV-020 **(new)** | Inbound callback financial content (amount, currency, our reference, player) equals the intent it finalizes; mismatch is a contradiction case, never applied | ProviderIntegrations | — | Phase C guard (fix P1-005) | tamper matrix | provider-driven mis-crediting |

---


---

<a id="src138-s016"></a>

## SRC138-S016 — H. DEPOSIT STATE MACHINE

Original source lines 277–282. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## H. DEPOSIT STATE MACHINE

**Canonical states** (`domains/07 §4`, `database/02 §5.5`): `CREATED → NO_AGENT_AVAILABLE | AGENT_ASSIGNED → AWAITING_PAYMENT → EXPIRED | PAYMENT_SUBMITTED → PAYMENT_NOT_FOUND | PROVIDER_CREDIT_PENDING → RECOVERY_PENDING | FAILED_PROVIDER | CONFIRMED`. Customization is an attribute of CONFIRMED. Names are consistent in every document (verified by grep; `99 §2` confirms).

**Reassignment answer (explicit):** never — before account presentation (there is no assignment yet; routing simply picks), after presentation, after payment submitted, after transaction-ID submitted. `deposit_assignments.deposit_id` UNIQUE with no `revoked_at` column makes it unrepresentable (`database/04 §4.1`). Failure handling is expiry / PNF / new request / manual deposit — never rerouting. **Verdict: correct and structurally enforced.**


---

<a id="src138-s017"></a>

## SRC138-S017 — H.1 Transition catalog (reconstructed)

Original source lines 283–298. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### H.1 Transition catalog (reconstructed)

| FROM | EVENT | TO | ACTOR | PRECONDITIONS | DB LOCKS (order) | FINANCIAL / LEDGER | EXTERNAL | IDEMPOTENCY | AUDIT | FAILURE |
|---|---|---|---|---|---|---|---|---|---|---|
| — | create | CREATED | player via session | session ACTIVE, direction DEPOSIT, amount ⊆ policy, method enabled, player caps | session CAS ACTIVE→CONSUMED | none | none | session consume CAS + iframe key | state event | validation errors; session consumed on first create |
| CREATED | route (Flow 1) | AGENT_ASSIGNED→AWAITING_PAYMENT | system | full eligibility re-verified under lock incl. AVAILABLE ≥ amount | deposit row (1) → account (2) → exposure insert (3) | exposure ACTIVE (not ledger) | none | request CAS | state event, outbox `deposit.assigned` | candidates exhausted ⇒ CAS→NO_AGENT_AVAILABLE |
| CREATED | no candidate | NO_AGENT_AVAILABLE | system | all candidates failed | deposit row | none | none | CAS | outbox | terminal; player retries |
| AWAITING_PAYMENT | expiry ≥ `expiry_at` (DB time) | EXPIRED | scheduler (1 min, SKIP LOCKED) | status = AWAITING_PAYMENT | deposit row (CAS); exposure release w/o account lock (conservative) | exposure RELEASED | none | CAS | state event | late submit ⇒ `INVALID_STATE_TRANSITION`; late real payment ⇒ manual-deposit recovery |
| AWAITING_PAYMENT | submit reference (+proof) | PAYMENT_SUBMITTED | player | ref syntax; registry INSERT `DEPOSIT_SUBMISSION` unique | deposit row (1) → registry insert (4) | none | none | iframe key + CAS + registry | state event, outbox | duplicate ref ⇒ `EXTERNAL_REFERENCE_ALREADY_USED`, stays AWAITING (player may correct until expiry) |
| PAYMENT_SUBMITTED | confirm exact/down/up (Flows 2–4) | PROVIDER_CREDIT_PENDING | assignee agent (ACTIVE or SUSPENDED per matrix) or staff on-behalf (dual + MFA) | status CAS; actor = assignee; upward delta ≤ AVAILABLE | deposit (1) → account (2) → exposure (3) → hold insert (3) → ProviderOperation intent | exposure→hold (C); downward delta released | none in Phase A | agent key + CAS | state event, outbox | upward insufficient ⇒ `INSUFFICIENT_AVAILABLE_FLOAT`, deposit remains actionable, **no ProviderOperation created** |
| PROVIDER_CREDIT_PENDING | Phase B creditPlayer SUCCESS → Phase C | CONFIRMED | request thread / callback / recovery worker (whichever first) | status ∈ {PROVIDER_CREDIT_PENDING, RECOVERY_PENDING} | deposit (1) → account (2) → hold (3) → ledger append (5) | hold CONVERTED; exactly one `DEPOSIT_DEBIT` of C | provider credited C | CAS + `ux_ledger_finality` + inbox dedup | state event, audit, outbox | late duplicate ⇒ no-op |
| PROVIDER_CREDIT_PENDING | DEFINITIVE_FAILURE | FAILED_PROVIDER | same executors | same | same | hold RELEASED; zero ledger | provider refused | same | same | **terminal; player's cash remains with agent — no disposition (P1-004)** |
| PROVIDER_CREDIT_PENDING | AMBIGUOUS | RECOVERY_PENDING | same | same | same | hold stays ACTIVE | unknown | same | same | recovery ladder `backend/04 §4.1`; staff runbook if persistent |
| RECOVERY_PENDING | evidence | CONFIRMED / FAILED_PROVIDER | recovery worker / callback / staff-verified | same | same | as above | status lookup / same-key retry | same | same | contradiction ⇒ P1 freeze in AMBIGUOUS |
| PAYMENT_SUBMITTED | PNF (Flow 6) | PAYMENT_NOT_FOUND | assignee or staff PNF-on-behalf (single approver) | status CAS | deposit (1) → exposure (3) | exposure RELEASED; zero ledger; registry outcome TERMINAL_FAILED | none | CAS | state event, audit (reason/evidence) | terminal |


---

<a id="src138-s018"></a>

## SRC138-S018 — H.2 Scenario answers (master prompt §8 list)

Original source lines 299–317. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### H.2 Scenario answers (master prompt §8 list)

| Scenario | Documented safe behavior? |
|---|---|
| Provider credit / timeout / rejection / retry / callback | ✅ Flows 2–4 + §4.1 ladder + `api/07`; PSP-callback-mode variant gated by `callback_ack_semantics` |
| Expiration vs submission race | ✅ both CAS on AWAITING_PAYMENT, DB-time predicate; submitted deposits never expire |
| Cancellation | ✅ none exists for deposits (player abandons; expiry) — correct for cash model |
| Manual intervention | ✅ resolve-on-behalf (confirm: dual + MFA; PNF: single) `domains/07 §7` |
| Duplicate payment (same ref twice) | ✅ registry |
| Late payment after expiry | ✅ manual deposit linked to dead deposit, supersede policy for same ref (`domains/09 §7`) |
| Late callback | ✅ inbox + CAS no-op |
| Request already expired / completed | ✅ `INVALID_STATE_TRANSITION`; expired never mutates money |
| Agent disconnects after display | ✅ deposit remains valid; presence affects only future routing (`§13 39.4`) |
| **Agent disconnects after PAYMENT_SUBMITTED and never returns** | ⚠️ exposure locked indefinitely; SLA alerts only; staff on-behalf is the only exit — no tenant-configurable auto-escalation rule (P2-010) |
| **Provider definitively rejects after agent confirmed receipt** | ❌ FAILED_PROVIDER terminal with no disposition of the player's cash (P1-004, DEC-006) |
| Late provider **credit** arriving after FAILED_PROVIDER (provider "definitive failure" later contradicted by a success callback) | ⚠️ `domains/19 §6.1` says stronger finality artifact wins and contradictions freeze + P1 — but FAILED_PROVIDER is *terminal* and the hold is already RELEASED, so a late SUCCESS cannot post a debit without a new hold. Needs a rule: FAILED_PROVIDER must not be reachable while any finality-grade success evidence could still arrive (i.e., only after a *definitive* provider code + status-lookup confirmation), or must be re-openable via a typed staff path (part of DEC-006) |

---


---

<a id="src138-s019"></a>

## SRC138-S019 — I. WITHDRAWAL STATE MACHINE

Original source lines 318–321. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## I. WITHDRAWAL STATE MACHINE

**Canonical states** (`domains/10 §5`, `database/02 §5.7`): `CREATED → HOLD_PENDING → HOLD_FAILED | PLAYER_BALANCE_HELD → AGENT_ASSIGNED ⇄ (REDIRECT) → PROCESSING → FROZEN_FOR_REVIEW | PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING → RECOVERY_PENDING | CONFIRMED`; cancel branch `CANCEL_PENDING → PROVIDER_RELEASE_PENDING → CANCELLED`. REDIRECT is a transition, not a state. Consistent library-wide.


---

<a id="src138-s020"></a>

## SRC138-S020 — I.1 Transition catalog (reconstructed)

Original source lines 322–338. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### I.1 Transition catalog (reconstructed)

| FROM | EVENT | TO | ACTOR | GUARDS | LOCKS | FINANCIAL | EXTERNAL | RESULT ON AMBIGUITY |
|---|---|---|---|---|---|---|---|---|
| — | create + snapshot destination (Flow 7 A) | CREATED→HOLD_PENDING | player via session | limits, destination validated & confirmed | withdrawal row; ProviderOperation intent | none (no agent rows) | — | — |
| HOLD_PENDING | holdWithdrawal (B/C) | PLAYER_BALANCE_HELD / HOLD_FAILED | system | CAS HOLD_PENDING | withdrawal row | none | provider hold or debit (mode) | stay HOLD_PENDING recovery; **never route on unproven hold** |
| PLAYER_BALANCE_HELD | assign (Flow 8) | AGENT_ASSIGNED (v=1) | system routing | ACTIVE lifecycle, presence, method, capacity, limits, rank; **no float** | withdrawal row only | none | — | no candidate ⇒ "retry-policy window" then ROUTING_EXHAUSTED cancel (**window undefined — P1-007**) |
| AGENT_ASSIGNED | start processing | PROCESSING | assignee | version match | withdrawal row | none | — | — |
| AGENT_ASSIGNED / PROCESSING | REDIRECT reason (Flow 9) | AGENT_ASSIGNED (v+1) | assignee (REDIRECT-type reason) · system `AGENT_UNAVAILABLE_SYSTEM` (lifecycle change while AGENT_ASSIGNED) · staff Flow 15 | version + reason-version handshake; from PROCESSING: `agent_confirmed_unpaid` required; prior assignees excluded | withdrawal row; assignment revoke+insert same commit | none; provider hold untouched | — | exhaustion ⇒ Flow 10 cancel (`ROUTING_EXHAUSTED`) |
| AGENT_ASSIGNED / PROCESSING | CANCEL reason (Flow 10) | CANCEL_PENDING→PROVIDER_RELEASE_PENDING→CANCELLED | assignee (CANCEL-type incl. protected) · staff `withdrawals.cancel` · system exhaustion · staff Flow 16 · **emergency policy (P0-005)** | as redirect; unpaid attestation from PROCESSING | withdrawal row; ProviderOperation release/refund | none; player hold restored before terminal | release or refund | stay PROVIDER_RELEASE_PENDING; never CANCELLED without proven finality |
| PROCESSING | claim payout (Flow 11) | PAYOUT_CLAIMED | assignee | version match; payout ref registry insert (`WITHDRAWAL_PAYOUT`) | withdrawal (1) → registry (4) → ProviderOperation intent | none yet | — | duplicate ref ⇒ rejection + fraud signal |
| PAYOUT_CLAIMED | confirmWithdrawal (Flow 12) | PROVIDER_CONFIRM_PENDING→CONFIRMED | system / callback / recovery | CAS ∈ {PAYOUT_CLAIMED, PROVIDER_CONFIRM_PENDING, RECOVERY_PENDING} | withdrawal (1) → account (2) → ledger (5) | exactly one `WITHDRAWAL_CREDIT`; PendingReversal evaluation if RISK_FROZEN | provider finalizes hold | RECOVERY_PENDING: never auto-cancel/credit/release; **definitive failure after claim: no branch exists (P0-004)** |
| PROCESSING | agent → BLOCKED/RISK_FROZEN (fan-out) or staff freeze (Flow 13) | FROZEN_FOR_REVIEW | system / staff `withdrawals.freeze` | CAS PROCESSING only | withdrawal row | none; hold intact | — | — |
| FROZEN_FOR_REVIEW | VERIFIED PAID (Flow 14) | PAYOUT_CLAIMED→… | staff, dual, MFA, evidence | approval APPROVED + hash; registry accepts staff-entered ref | as Flow 11 | as Flow 12 | as Flow 12 | duplicate ref ⇒ stays frozen, fraud case |
| FROZEN_FOR_REVIEW | VERIFIED UNPAID → REDIRECT (Flow 15) | AGENT_ASSIGNED (v+1) | staff, dual | protected reason locked REDIRECT | as Flow 9 | none | — | exhaustion ⇒ Exit 3 |
| FROZEN_FOR_REVIEW | VERIFIED UNPAID → CANCEL (Flow 16) | CANCEL_PENDING→… | staff, dual | evidence | as Flow 10 | none | release/refund | as Flow 10 |


---

<a id="src138-s021"></a>

## SRC138-S021 — I.2 The seven prohibited outcomes — verification

Original source lines 339–350. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### I.2 The seven prohibited outcomes — verification

| Must never happen | Mechanism | Verdict |
|---|---|---|
| Double payout (two agents pay one player) | one-unrevoked-assignment + assignee-once uniques; version guard; PAYOUT_CLAIMED CAS exclusion; §16.16 attestation; FROZEN for unprovable cases; dual exits | ✅ structurally, **except**: (a) emergency mass-cancel of PROCESSING (P0-005); (b) provider hold lapsing while PROCESSING (P0-004); (c) wrong staff UNPAID verdict — acknowledged residual with registry-collision detection (`domains/10 §8.7`) |
| Double provider deduction | one `confirmWithdrawal` intent with persisted key; `UNIQUE (integration, key, op)`; adapter idempotency capability gate | ✅ |
| Lost hold | HOLD_PENDING never routes on AMBIGUOUS; reconciliation "exactly one hold per non-terminal" | ✅ on our side; **provider-side hold lifetime unmodeled** (P0-004) |
| Negative agent float | withdrawals never touch float until credit | ✅ |
| Duplicate completion | `ux_ledger_finality` + CAS | ✅ (subject to P0-002 scoping) |
| Payment without proof | payout reference mandatory + registry; proof upload optional per tenant | ✅ (reference is "proof"; a fake reference is the accepted residual with post-hoc reversal path — A4) |
| Completion without provider confirmation | CONFIRMED only in Phase C on SUCCESS with `provider_finality_ref` | ✅ |


---

<a id="src138-s022"></a>

## SRC138-S022 — I.3 Gaps specific to withdrawals

Original source lines 351–359. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### I.3 Gaps specific to withdrawals

1. **No inactivity handling** for an ACTIVE agent who stops responding at AGENT_ASSIGNED or PROCESSING: no timer, no system redirect on presence loss (presence "affects only future routing"), no staff transition despite the `withdrawals.reassign` dangerous permission in `security/03 §3` and `domains/10 §10` (P1-003). Player funds are held with no bounded resolution.
2. **Redirect from PROCESSING relies on agent attestation** — documented as evidence-not-proof; accepted.
3. **Emergency cancellation of PROCESSING** — P0-005.
4. **`DEFINITIVE_FAILURE_VERIFIED` branch of Flow 12** — commented "only via provider-side verification + staff runbook"; no state, no flow, no permission mapping to a transition (P0-004).

---


---

<a id="src138-s023"></a>

## SRC138-S023 — J. AGENT ROUTING ARCHITECTURE

Original source lines 360–380. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## J. AGENT ROUTING ARCHITECTURE

**Model (`domains/12 §2`):** Stage 1 (advisory, outside any transaction; Redis presence + ranking weight + counters) produces an ordered candidate list; Stage 2 re-verifies the **full** eligibility set under the flow's locks and commits. No eligibility rule may exist only in Stage 1. This is the correct shape.

**Deposit hard gates (Stage 2):** ACTIVE lifecycle; presence-eligible (fail-closed on no signal); ACTIVE approved account for method; concurrent-assignment capacity; per-transaction and daily limits; `AVAILABLE ≥ amount` under account lock. **Withdrawal gates:** ACTIVE only (SUSPENDED never — named regression test); presence; method capability; capacity; per-agent withdrawal maxima (the liquidity lever); rank/probation; exclusion of all prior assignees. No float condition.

| Scenario (master prompt §20) | Documented behavior | Verdict |
|---|---|---|
| No agent available | deposit: `NO_AGENT_AVAILABLE` terminal + Health alert, no queueing (locked); withdrawal: retry window then `ROUTING_EXHAUSTED` cancel | ✅ / ⚠️ window undefined (P1-007) |
| All agents lack float | same as above via AVAILABLE gate; gate-elimination histogram explains "why" | ✅ |
| All agent accounts disabled | account gate eliminates; NO_AGENT | ✅ |
| Agent becomes offline after assignment | deposit unaffected (snapshot); withdrawal **unaffected forever** | ⚠️ P1-003 |
| Agent reaches capacity | capacity gate; counters "via their own rows/atomic ops" (`backend/04` Flow 8) — mechanism unspecified (Redis counter? row?) — must be DB row under lock or SKIP-LOCKED counter row to be a *hard* gate (P2-013) | ⚠️ |
| Routing engine crashes | before commit: nothing persisted, job retries; after commit: assignment + expiry timer guarantee release | ✅ |
| Assignment succeeds but notification fails | outbox written in commit; notification retry isolated; state unaffected; agent sees it on refresh/`/sync/state` | ✅ (subject to P1-002 for lost fan-out) |
| Selection fairness / weights | tenant-config weighted blend; deterministic tie-break | ✅ |

**Assignment locks:** deposit = deposit row → account row (Flow 1); withdrawal = withdrawal row only (Flow 8). Candidate-vs-candidate races resolve at Stage 2; loser advances. Duplicate routing job no-ops on CAS.

---


---

<a id="src138-s024"></a>

## SRC138-S024 — K. PROVIDER INTEGRATION ARCHITECTURE

Original source lines 381–404. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## K. PROVIDER INTEGRATION ARCHITECTURE

**Separation (master prompt §14):** Domain (flows in `backend/04`) → Application (`FinancialTransaction::intent/finality`, `ProviderExecutor`) → Adapter (`ProviderAdapter` interface, pure client, no DB, no retries) → HTTP client → Callback handler (`api/07` inbound controller + inbox) → Provider mapping (normalization to SUCCESS/DEFINITIVE_FAILURE/AMBIGUOUS). **Verdict: correctly separated.** `implementation/02 §3.3` forbids provider HTTP inside financial closures at lint level.

**Capability matrix (`domains/19 §5`):** `withdrawal_mode` (RESERVE_CONFIRM_RELEASE | DEBIT_AND_REFUND | PSP_CALLBACK), `status_lookup` + `status_lookup_visibility` (COMPLETED_ONLY | ACCEPTED_AND_COMPLETED), `native_idempotency` (NATIVE | EMULATED | NONE), `callback_ack_semantics` (FINANCIAL_FINALITY | RECEIVED_ONLY), `refund_idempotency`/`refund_status_lookup`, `player_lookup`, `get_balance`, currency list. Declared from certification evidence only; absence = feature disabled (fail-closed). Paydrom: nothing assumed; stub fails closed (`D-50.10`, epic E17 fenced).

| Provider behavior (master prompt §14) | Handling | Verdict |
|---|---|---|
| Times out / 5xx without semantics / malformed JSON / connection drops after success | AMBIGUOUS; journal row persisted before call; ladder: status lookup (visibility-gated) → same-key retry (capability-gated) → circuit → RECOVERY_PENDING + runbook | ✅ |
| Processes request twice | our key is persisted and reused; provider-side idempotency certified or retries forbidden | ✅ |
| Duplicate callback | inbox unique on `(integration, provider_event_ref)`; ack without reprocessing | ✅ |
| Out-of-order callback | each event maps to a CAS transition; earlier-state events no-op as SUPERSEDED | ✅ |
| Unexpected transaction ID | inbox-recorded, alert, never guessed onto a transaction | ✅ |
| Invalid signature | 401, security event, **no inbox row** | ✅ |
| Unavailable | circuit breaker per integration+op class; OPEN blocks new sessions only; half-open probes via lookups | ✅ |
| **Callback amount/currency/player disagree with our intent** | not specified (P1-005) | ❌ |
| **Provider hold expires provider-side** | not modeled (P0-004) | ❌ |
| **`native_idempotency = NONE` and `status_lookup = false`** | every AMBIGUOUS operation is unrecoverable by automation; should be a certification-time gate (deposits/withdrawals disabled unless at least one recovery mechanism exists) — currently only a runbook consequence (P2-011) | ⚠️ |
| Capability column set | `domains/19` (tri-state idempotency, refund_* flags) ≠ `database/08 §3` (boolean `native_idempotency`, no refund columns; extra `supports_manual_deposit`, `supports_webhooks`) — the DEBIT_AND_REFUND cancellation gate cannot be computed from the schema as written (P1-006) | ❌ |

**Callback security (`api/07 §2`):** HMAC-SHA256 over raw body (constant-time), ±300 s timestamp window, inbox uniqueness as nonce, dual-secret rotation overlap, raw-body capture before parsing, unparseable bodies quarantined redacted, tenant derived from credential and payload tenant claims cross-checked. IP allow-listing is neither required nor forbidden (recommend optional per-integration allow-list as hardening — P3). Processing is asynchronous (inbox row id + tenant_id payload) except for FINANCIAL_FINALITY providers needing synchronous ack. Dead-letter: bounded retries → DEAD + alert; `processed_at IS NULL` sweep recovers RECEIVED_ONLY crash-after-ack. **Verdict: strong, with P1-005 as the one substantive gap.**

---


---

<a id="src138-s025"></a>

## SRC138-S025 — L. DATABASE ARCHITECTURE REVIEW

Original source lines 405–408. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## L. DATABASE ARCHITECTURE REVIEW

**Conventions (`database/02 §3`):** identity BIGINT PKs; opaque public refs; `tenant_id` first in composite indexes; composite `(tenant_id, id)` FKs on every financial parent/child; `NUMERIC(18,2)` money with `currency CHAR(3)` on every money row; TEXT+CHECK statuses; TIMESTAMPTZ with DB-time authority; immutability tiers by grant + trigger; soft-delete only; PII split into vault tables with HMAC search tokens and crypto-erasure key refs; partitioning prepared-not-enabled. **All correct choices.**


---

<a id="src138-s026"></a>

## SRC138-S026 — L.1 Constraint findings

Original source lines 409–432. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### L.1 Constraint findings

| ID | Table / constraint | Finding | Severity |
|---|---|---|---|
| DB-001 | `ux_ledger_finality (transaction_reference, entry_type)` | Not tenant-scoped; references are tenant-unique; generation rule undefined | **P0-002** |
| DB-002 | `idempotency_records` `UNIQUE (integration_id, api_credential_id, operation_type, idempotency_key)` | Both scope columns nullable → for agent/staff/iframe callers the unique does not bind (PostgreSQL treats NULLs as distinct unless `NULLS NOT DISTINCT`, PG15+); table has no `tenant_id`, `actor_realm`, `actor_id`, or `session_id` column — the `api/08 §3` scopes `(session…)`, `(agent credential…)`, `(user…)` are unrepresentable | **P0-003** |
| DB-003 | ledger has no permanent operation reference for non-finality types | `ADMIN_TOPUP` etc. carry no unique key → duplicate appends possible after Kind-1 expiry | **P0-003** |
| DB-004 | `withdrawal_requests` | no `hold_expires_at` / `hold_renewed_at`; no state for post-payout definitive failure | **P0-004** |
| DB-005 | `ix_provop_recovery … WHERE status IN ('PENDING','AMBIGUOUS')` | excludes IN_FLIGHT → stale IN_FLIGHT rows invisible to recovery | P1-001 |
| DB-006 | `provider_capabilities` columns | drift vs `domains/19 §5` (see P1-006) | P1 |
| DB-007 | `checkout_sessions` | lacks `UNIQUE (tenant_id, id)`; `deposit_requests.checkout_session_id` is a plain FK; `player_ref_id` has no FK — session→deposit tenant consistency is app-only | P2-005 |
| DB-008 | `agent_float_ledger_entries.tenant_id` | present, but `ux_ledger_finality` ignores it (same as DB-001); also `transaction_state_events` index `(resource_type, resource_id, id)` lacks tenant lead (acceptable: lookups are by id within scope) | P3 |
| DB-009 | Partition keys vs invariant uniques | `database/10 §6` correctly notes ledger/registry/inbox/intents cannot be partitioned without weakening uniqueness → stay unpartitioned. Correct. | — |
| DB-010 | `dual_approval_requests` | no `expires_at` column though "expiry job moves stale PENDING→EXPIRED" (`database/07 §5`) and `api/05 §4` returns `expires_at` | P3 |
| DB-011 | Index naming convention `ix_<table>_<cols>__<predicate>` (`database/02 §3.9`) | not followed by the DDL itself (`ix_deposit_expiry`, `ix_hold_active`) | P3 |

**Transaction safety:** READ COMMITTED + `FOR UPDATE` in canonical order + CAS predicates + unique arbitration is a sound, well-argued model (`database/01 §5`). Timeout classes (`financial` lock_timeout ≈2–5 s, statement ≈10 s, idle-in-tx ≈10 s) are appropriate; pooler must be session/transaction mode with `SET LOCAL` (correct). `log_lock_waits` aligned to lock_timeout — good.

**Money types:** `NUMERIC(18,2)` everywhere; lint rejects float columns; PHP decimal value objects; decimal strings on the wire. ✅ (Note: 2-decimal scale is hard-coded in the OpenAPI regex — P2-006.)

**Immutable ledger enforcement:** grant revocation + `forbid_mutation` trigger + migration lint (`database/11 §4.3`) + `down()` raises on financial migrations. ✅

---


---

<a id="src138-s027"></a>

## SRC138-S027 — M. CONCURRENCY / RACE CONDITION REVIEW

Original source lines 433–459. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## M. CONCURRENCY / RACE CONDITION REVIEW

| ID | Race | Boundary / locks / constraint | Verdict |
|---|---|---|---|
| RACE-001 | Same deposit routed by two workers | request CAS `CREATED`; `deposit_assignments.deposit_id` UNIQUE; `ux_exposure_per_deposit` | ✅ |
| RACE-002 | 100 routings vs one agent's float | account `FOR UPDATE` position 2; AVAILABLE computed after lock (READ COMMITTED requirement stated explicitly) | ✅ |
| RACE-003 | Expiry worker vs player submission | both CAS on AWAITING_PAYMENT; DB `now()` predicate; SKIP LOCKED | ✅ |
| RACE-004 | Agent confirm ×2 / stale tab / staff on-behalf vs agent | CAS PAYMENT_SUBMITTED + assignee guard; first commit wins | ✅ |
| RACE-005 | Provider success + lost response + retry + callback | persisted key; AMBIGUOUS; Phase C single-writer via CAS + `ux_ledger_finality`; inbox dedup | ✅ |
| RACE-006 | Redirect vs payout claim; freeze vs claim | version + CAS; whichever commits first; winning claim proceeds under system-override | ✅ |
| RACE-007 | Admin deduction vs deposit confirm; manual deposit vs exposure | same account lock | ✅ |
| RACE-008 | PendingReversal creation vs withdrawal credit; two credits racing one obligation | account lock; obligation rows `FOR UPDATE`; oldest-first prefix | ✅ |
| RACE-009 | Direct REVERSAL vs obligation creation (same original) | two uniques + app cross-check "no REVERSAL while OUTSTANDING" — the cross-table check is app-only; a concurrent Flow 21 and Flow 22 on the same original: Flow 21 inserts ledger REVERSAL (unique on `reversal_of`), Flow 22 inserts PendingReversal (unique on `original_ledger_entry_id`) — **both can succeed concurrently** because the uniqueness is per table; both run under the account lock so they are serialized, and the second must re-check under lock. Documented as "app guard"; acceptable **only if** the guard re-reads both tables after acquiring the account lock (state this explicitly — P2-014) | ⚠️ |
| RACE-010 | Two schedulers / deploy overlap | advisory lock per task + cache mutex + per-row SKIP LOCKED + CAS | ✅ |
| RACE-011 | Queue duplicate delivery; `retry_after` < runtime | idempotent handlers; timeout pairing inequality CI-checked (`infrastructure/06 §2`); Kind-2 backstops | ✅ |
| RACE-012 | Concurrent same-idempotency-key staff requests | claim-first on `ux_idem` — **does not bind for staff/agent/iframe** (nullable scope columns) | **P0-003** |
| RACE-013 | Crash between Phase B success and Phase C | journal AMBIGUOUS/IN_FLIGHT; status lookup or callback completes C | ✅ for AMBIGUOUS; ❌ for **IN_FLIGHT** rows (process killed after `IN_FLIGHT` write, before outcome write): not in the recovery index; no stale-detector (P1-001) |
| RACE-014 | Reversal (Flow 21/23) vs in-flight hold conversion | serialized on account lock — but the reversal guard is `ledger_balance`, so the hold's later conversion fails the CHECK | **P0-001** |
| RACE-015 | Flow 12 reads `agent.status` for RISK_FROZEN | account lock serializes with Flow 22 (which locks account before agent); read must occur **after** the account lock and from the row (`domains/06 §19` says "locked agent row"; `backend/04` Flow 12 lists no agent lock) — document Agent-row position in the canonical lock order (P2-009) | ⚠️ |
| RACE-016 | Payment-account activation vs routing snapshot | per-agent module lock + snapshot inside assignment commit | ✅ |
| RACE-017 | Capacity counters (Flow 8 "own rows/atomic ops") | mechanism unspecified; if Redis, not a hard gate | P2-013 |
| RACE-018 | Emergency mass-cancel vs agent claim on PROCESSING | CAS decides — but if cancel wins after the agent paid externally, hold is released after payout | **P0-005** |

Redis is never authoritative (`infrastructure/05 §2` closed inventory; idempotency claims explicitly PostgreSQL-only). ✅

---


---

<a id="src138-s028"></a>

## SRC138-S028 — N. IDEMPOTENCY MATRIX

Original source lines 460–480. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## N. IDEMPOTENCY MATRIX

| Operation | Key source | Storage | Scope | Lifetime | Duplicate behavior | Response | DB guarantee (Kind-2) | Verdict |
|---|---|---|---|---|---|---|---|---|
| Create checkout session | `Idempotency-Key` header (provider backend) | `idempotency_records` + `provider_intents` | (credential, op, key); intent per integration | Kind-1 TTL; intents permanent | replay / 422 mismatch / 409 in-flight | stored 201 | `ux_provider_intent` | ✅ |
| Create deposit / withdrawal (iframe) | client UUID per intent | `idempotency_records` | (session, op, key) — **unrepresentable in DDL** | Kind-1 | session CAS ACTIVE→CONSUMED is the true guard | replay | session consume CAS | ⚠️ (DDL fix needed) |
| Submit payment reference | iframe key | as above | session | Kind-1 | CAS AWAITING + registry | replay | registry unique | ✅ |
| Agent confirm / PNF | agent key | as above | (agent, op, key) — unrepresentable | Kind-1 | CAS PAYMENT_SUBMITTED | replay | `ux_ledger_finality` | ✅ (DDL fix) |
| Provider creditPlayer / hold / confirm / release / refund | persisted `provider_operations.idempotency_key` | journal | (integration, key, op) | permanent | same-key retry gated by capability | — | `UNIQUE (integration_id, idempotency_key, operation_type)` | ✅ |
| Withdrawal claim | agent key | as above | agent | Kind-1 | CAS PROCESSING + registry insert | replay | registry unique | ✅ |
| Callbacks | `provider_event_ref` | inbox | integration | permanent | ack, no reprocess | 2xx per semantics | `ux_inbox_event` | ✅ |
| Outbound webhooks | `event_id` | `webhook_deliveries` | endpoint | retention | consumer dedup (their obligation) | — | `UNIQUE (endpoint_id, event_id, attempt_no)` | ✅ |
| Manual deposit submit | agent key | as above | agent | Kind-1 | DRAFT CAS + registry + finality | replay | registry + `ux_ledger_finality` | ✅ |
| **ADMIN_TOPUP / DEDUCTION / ADJUSTMENT / COMMISSION_CREDIT / direct REVERSAL** | staff key | `idempotency_records` only | (user, op, key) — unrepresentable | **Kind-1 only** | replay while cached; **re-executes after expiry or on unique non-binding** | replay | **none** (reversal has `ux_one_reversal_per_original`, the others nothing; commission "period uniqueness at application layer") | **❌ P0-003** |
| PendingReversal creation | staff key | — | — | — | `ux_pending_per_original` | — | unique | ✅ |
| Dual-approval execution | approval row | `dual_approval_requests` | resource+action | until decided | EXECUTED in same commit; `FOR UPDATE` | — | status CAS | ✅ |
| Reconciliation corrections | n/a — reconciliation has no write path | — | — | — | — | — | read-only role | ✅ |
| System workers (expiry, recovery, fan-out) | none needed | — | — | — | CAS + Kind-2 | — | as above | ✅ |

---


---

<a id="src138-s029"></a>

## SRC138-S029 — O. MULTI-TENANT SECURITY REVIEW

Original source lines 481–501. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## O. MULTI-TENANT SECURITY REVIEW

**Four defense layers (`backend/07 §4.3`):** (1) surface-specific derivation before any controller (agent/backoffice from authenticated principal; SaaS unbound by default; iframe from session row; provider from credential; internal explicit); (2) `BelongsToTenant` global scope that **throws** when context is unbound (no silent unscoped, no empty fallback) and validates `tenant_id` on writes; (3) composite `(tenant_id, id)` FKs making cross-tenant references unrepresentable; (4) uniform 404 (no cross-tenant existence oracle). Propagation: job middleware binds from mandatory `tenant_id` payload (rebinding without clear throws — catches worker bleed); schedulers chunk tenants; CLI requires `--tenant`; exports under tenant-prefixed keys; cache keys `t:{id}:` lint-enforced; realtime channels embed tenant with auth callback; SaaSContext escape hatch is capability-gated, audited, read-only by default, CODEOWNERS-gated. `security/04 §3` enumerates 17 surfaces with tests generated from the table.

| Master-prompt check | Verdict |
|---|---|
| Tenant A viewing/editing Tenant B | ✅ blocked at layers 1–4 |
| Tenant A referencing Tenant B IDs | ✅ composite FKs (financial tables); plain FKs allowed only on "low-risk config tables" — `checkout_sessions`/`player_refs` are not low-risk (P2-005) |
| Tenant A receiving Tenant B callbacks | ✅ tenant from credential; payload claims cross-checked ⇒ S-event |
| Tenant A's agent assigned to Tenant B | ✅ agents are tenant rows; assignment FKs composite |
| Provider credentials / callbacks / notifications / configuration / ranking / fraud rules / logs | ✅ all tenant-keyed; fraud rules `tenant_id NULL` = SaaS templates (read via SaaSContext only) |
| Ledger entries / transaction IDs | ⚠️ **`ux_ledger_finality` is the one cross-tenant-shared uniqueness** (P0-002). `external_transaction_refs` is correctly tenant-scoped; cross-tenant duplicates are flag-only analytics (documented, defensible: an agent double-confirming one receipt at two tenants loses float twice — no gain) |
| Queue jobs / CLI / scheduled jobs | ✅ |
| Query scope / authorization / service layer / route binding | ✅ (route model binding resolves within scope only) |
| Multi-tenant staff users | not supported in V1 (one user ↔ one tenant); SaaS impersonation is the audited alternative — good |
| Row-Level Security | deliberately not relied on in V1 (`database/01 §9`) — acceptable; recommend as defense-in-depth once the isolation matrix is green (SEC-004) |

**SEC-001 (P0-002 corollary):** a tenant could learn that another tenant has a transaction with a given reference by observing a finality failure — only if references are guessable; resolved by the same fix.

---


---

<a id="src138-s030"></a>

## SRC138-S030 — P. AUTHENTICATION / AUTHORIZATION REVIEW

Original source lines 502–525. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## P. AUTHENTICATION / AUTHORIZATION REVIEW

**Model (`security/03 §2`):** SaaS grant boundary (ceiling) → tenant roles (union) → user role assignments → user overrides (ALLOW/DENY, deny wins) → ∩ boundary; deny-by-default. Separate realms/tables for SaaS users, tenant users, agents (agents hold no staff permissions; capability = lifecycle × assignment × explicit `manual_deposits.create`). Sub-agents inherit nothing (`domains/03 §2`).

**Roles named in the docs:** SaaS Owner/Admin; tenant role *templates* (Finance, Agent Manager, Risk, Support, …) cloned per tenant; agent; sub-agent. Read-only roles are constructible from `*.view` permissions. No wildcard permissions exist (catalog is explicit strings; `platform_grant_boundaries` presence = grantable).

| Check (master prompt §17–§18) | Verdict / evidence |
|---|---|
| Privilege escalation / self-role modification | ✅ users cannot edit own roles/overrides; boundary edits SaaS-only; approver ≠ initiator CHECK; escalation attempts are S-events |
| Permission inheritance mistakes | ✅ role-level deny does not exist (monotone); template cloning is provenance not inheritance |
| Cross-tenant role assignment | ✅ realms + tenant_id on roles; SaaS impersonation time-bounded/audited |
| Mass assignment | ✅ `$guarded=['*']` + DTOs (`security/06 §2`) |
| Unauthorized exports | ✅ `reports.export` dangerous; audited; unmasked exports don't exist |
| Financial action authorization | ✅ explicit dangerous strings: `agents.topup_balance`, `agents.deduct_balance`, `ledger.adjust`, `ledger.reverse`, `ledger.create_pending_reversal`, `commission.post`, `deposits.resolve_on_behalf_confirm` (dual), `withdrawals.cancel/reassign/freeze/resolve_frozen_*` (dual), `agent_accounts.approve`, `withdrawal_reasons.configure_action`, `emergency.*`, `saas.*` |
| MFA step-up on dangerous actions | ✅ 5-min window, recorded in `mfa_reauth_events`, replayed with same idempotency key — **but agent MFA is tenant-optional (D-50.7) while agent-side dangerous actions (manual deposits) require step-up** (P1-008) |
| Dual control | ✅ mandatory on frozen exits and confirm-on-behalf; optional threshold-gated on top-up/deduction/adjustment/reversal (D-50.9 interim: all deductions dual, top-ups single) |
| Admin action audit fields | ✅ reason, before/after, actor, IP, device, correlation, linked transaction, evidence refs — all in `audit_events` |
| `withdrawals.reassign` | ❌ dangerous permission with **no defined transition** (P1-003) — either delete it or define "staff reassign from AGENT_ASSIGNED only; from PROCESSING ⇒ freeze" |
| Sessions | ✅ server-side cookies, rotation, revocation SLO on lifecycle change, JWTs rejected for user realms |

**Recommendation on maker-checker (master prompt §18):** keep D-50.9's asymmetric interim (all deductions dual) and **make every `ADMIN_TOPUP` above a tenant-currency threshold dual as well** — top-ups create spendable float; a compromised finance user can mint float for an accomplice agent who then "deposits" it into a player account (A10). The docs already provide the mechanism.

---


---

<a id="src138-s031"></a>

## SRC138-S031 — Q. API + IFRAME SECURITY REVIEW

Original source lines 526–535. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Q. API + IFRAME SECURITY REVIEW

**API (`security/06`, `api/01–09`, `backend/08`):** provider surface HMAC-SHA256 over method+path+timestamp+body-hash with ±300 s window and dual-secret rotation; per-credential rate ceilings and anomaly alerts; iframe bearer session token (hashed at rest, header not cookie, `Referrer-Policy: no-referrer`); staff/agent session cookies with XSRF pairing; uniform 404 and uniform auth errors; strict Content-Type; request size caps; cursor pagination with allow-listed filters; secrets never in logs (redaction at write; unredacted row = incident); SSRF egress allow-list + private-range denial + pinned DNS; supply-chain controls. **Verdict: comprehensive.** Residual notes: CORS policy for the iframe API origin is implied by Origin validation but not stated as a header policy (P3); optional callback IP allow-list (P3).

**Iframe (`domains/18`, `security/07`, `frontend/09`):** session row is sole financial authority; URL/query/Origin/postMessage/hidden fields/localStorage never authoritative; contradictions rejected and counted without distinctive responses; one-session-one-transaction (CAS); per-tenant `frame-ancestors` + Origin validation as hardening; `frame-src 'none'`; postMessage outbound-only with exact `targetOrigin`; token appears once in `embed_url`; short TTL; resume from server state. Residual acceptances (fake sibling checkout; fully compromised parent acting within that session's policy) are recorded and bounded. **Verdict: correct model.**

Findings: **P2-001** external `13-IFRAME-EMBEDDING-REFERENCE` publishes a different event vocabulary (`checkout.resized`, `deposit.*`, `withdrawal.*`, `checkout.error`) and includes `confirmed_amount` in `deposit.confirmed` data, while `domains/18 §7` (owner) specifies `checkout.ready/resize/state/close` and "no PII/amounts beyond the coarse status enum". Amounts in postMessage invite the very parent-page anti-pattern §4 of the external doc warns against. **P2-003** session TTL is "short; direction-tuned defaults" while the deposit window default is 20 min and confirmation may take longer — status-view is lost when the session expires before the deposit is terminal; define session TTL ≥ deposit window + agent SLA, or decouple status-view lifetime from session TTL.

---


---

<a id="src138-s032"></a>

## SRC138-S032 — R. FRAUD / ABUSE REVIEW

Original source lines 536–557. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## R. FRAUD / ABUSE REVIEW

`security/05` (17 attack rows A1–A17, each with ≥2 independent layers and binding tests) and `security/02` (actor catalog) are thorough. Assessment by actor:

| Actor / abuse | Controls | Residual / gap |
|---|---|---|
| Player: duplicate/fake TX IDs, flooding, replay, expiry exploitation | unified registry; player caps (§20.1); iframe throttles; CAS; expiry with zero penalty; PNF path | Fake ID costs the agent a PNF action only; fine |
| Agent: fake deposit confirmation | agent's own float is debited — self-harming unless colluding with the player, in which case it is float→balance conversion the tenant was prepaid for | none |
| Agent: withdrawal marked paid without paying | registry-unique payout ref; float credited only at provider finality; player dispute → staff → `WITHDRAWAL_CREDIT` reversal / PendingReversal + RISK_FROZEN; per-agent false-claim analytics | **This is the primary tenant-loss vector** (player loses balance; agent gains float). Controls are post-hoc. Recommend tenant-configurable *payout proof mandatory above threshold* (mechanism exists as "optional proof per tenant config") and a *claim-to-finality delay* for low-confidence agents (D-50.1.2 area) |
| Agent: reused payout TX ID | registry rejection + fraud signal | ✅ |
| Agent: deliberate delays / cherry-picking | SLA breach alerts; snapshot-only classification; decile analysis; case workflow | ✅ (no auto-penalty — correct) |
| Agent: account switching | version rows; snapshot immunity; duplicate-token signal | ✅ |
| Agent: synthetic presence | entropy/correlation signals; damping only | ✅ |
| Agent: float manipulation via customization (upward parking) | AVAILABLE re-check; signals | ✅ |
| Admin: manual/hidden adjustments, unauthorized reversals, audit deletion | dangerous + MFA + reason/evidence; dual on deductions; append-only audit no tenant delete; staff-rate analytics; **top-ups single-approver by interim default** | see P recommendation; **duplicate top-up via replay is a bug, not a permission problem — P0-003** |
| Admin: wrong VERIFIED verdicts colluding with agent | dual + evidence + registry collision detector + per-staff rates | accepted residual |
| API: replay, signature bypass, spoofed callback, enumeration, tenant-ID manipulation, forgery | see Q | ✅ |
| Provider (compromised) | signature + window + inbox + intents + capability gates + anomaly + rotation runbook | **callback content not validated against intent (P1-005)** |
| Bot: request flooding | two-tier throttles + edge coarse limits + session caps | ✅ |

---


---

<a id="src138-s033"></a>

## SRC138-S033 — S. INFRASTRUCTURE / QUEUE / REDIS REVIEW

Original source lines 558–571. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## S. INFRASTRUCTURE / QUEUE / REDIS REVIEW

**Redis classification (`infrastructure/05 §2` closed inventory):** presence truth (TTL keys) · queue transport · broadcast · permission cache (epoch-versioned) · rate-limit counters · routing Stage-1 scratch · session store. Idempotency claims explicitly **not** in Redis. Eviction must be noeviction/volatile-ttl. Every use has a documented flush story. **No dangerous authoritative use found.** ✅

**Queues (`backend/05`, `infrastructure/06`):** six pools with per-class isolation (financial-recovery never starved); at-least-once assumed; payloads scalar IDs + tenant_id + schema_version; idempotent handlers re-check CAS; jittered exponential backoff; bounded retries → DEAD + alert; `job timeout < worker timeout < retry_after` inequality CI-checked; Laravel hazard register H1–H10 (dispatch-before-commit, deadlock-retry, queued listeners, serialized models, unscoped workers, observers, lockForUpdate outside tx, default retries, retry_after, cache-as-truth) with mitigations. **Verdict: excellent — with one structural hole:**

**P1-002 — lost fan-out on queue loss.** `infrastructure/05 §2` claims "jobs re-enqueue from outbox" on Redis loss, but `backend/05 §3` marks an outbox row `PUBLISHED` when the consumer job is *dispatched to the queue*, not when it is processed. A Redis flush (or any queue loss) after publish loses the job with no re-publication. For most consumers (notifications, realtime) this is UI staleness — but the **freeze fan-out** (`agent.status_changed(BLOCKED|RISK_FROZEN)` → `FreezeProcessingWithdrawalsForAgent`, Flow 13) and **session revocation** are correctness consequences. Session revocation is covered by the Policy-layer lifecycle re-check ("defense pair"); freeze fan-out has no compensating DB sweep — a BLOCKED agent's PROCESSING withdrawals would remain PROCESSING. Fix: (a) a 1-min DB-driven "disposition completeness" sweep (agents in BLOCKED/RISK_FROZEN × withdrawals PROCESSING ⇒ Flow 13; agents non-ACTIVE × withdrawals AGENT_ASSIGNED ⇒ system redirect) — this also implements the "stragglers alert" of `domains/02 §6` as a *repair*; (b) correct the `infrastructure/05` claim; (c) consider marking outbox PUBLISHED only after the consumer commits for the correctness-class event types.

**Schedulers (`backend/06`):** advisory-lock singletons, tenant chunking, DUE-ONCE/CONTINUOUS/WINDOWED catch-up classes, heartbeats. ✅ The deposit-expiry, provider-recovery, and SLA scans are 1-minute CONTINUOUS. Add: stale-IN_FLIGHT detector (P1-001), disposition-completeness sweep (P1-002), hold-expiry horizon scan (P0-004), withdrawal inactivity scan (P1-003).

**Laravel Cloud:** 18 `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` items (scheduler primitive, daemon supervision, pooler mode, PITR window, Reverb, autoscaling triggers, extensions, egress) — correctly tracked as pre-production checklist rows. "Verified baseline Laravel 13.x" (`backend/01 §2`) must be re-verified at implementation time (P3-003).

---


---

<a id="src138-s034"></a>

## SRC138-S034 — T. FAILURE-RECOVERY REVIEW

Original source lines 572–594. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## T. FAILURE-RECOVERY REVIEW

| Scenario | Documented behavior | Verdict |
|---|---|---|
| Web/PHP process crash before Phase A commit | nothing persisted; client retry | ✅ |
| Crash after A before B | `ProviderOperation PENDING`, no attempt; recovery scan fires B with the stored key | ✅ |
| Crash during B (after IN_FLIGHT write, before outcome write) | **not covered** — row stays IN_FLIGHT; not in recovery index; hold stays ACTIVE; aged-hold P1 fires at threshold; humans must intervene | ❌ P1-001 |
| Crash after B success before C | status lookup / callback completes C; ledger unique absorbs races | ✅ |
| Deadlock / lock timeout in C | pure-DB retry at closure boundary | ✅ |
| Database restart / failover mid-closure | transaction aborts; boundary retry safe | ✅ |
| Redis restart / flush | presence fail-closed; sessions re-login; caches recompute; **queue loss loses dispatched fan-out** | ⚠️ P1-002 |
| Queue crash / worker killed mid-job | retry after `retry_after`; CAS no-op if done | ✅ |
| Laravel Cloud redeploy | graceful stop ≥ longest financial job; one-release tolerance; advisory locks | ✅ |
| Provider timeout / outage | AMBIGUOUS; circuit; RECOVERY_PENDING; runbook `operations/05` | ✅ |
| Telegram outage | isolated queue; delivery logs; never financial | ✅ |
| Network partition (app ↔ provider) | AMBIGUOUS; same as outage | ✅ |
| Partial DB transaction | impossible by pure-DB closures; satellites in same commit | ✅ |
| Scheduler duplication | advisory locks + CAS | ✅ |
| Callback delayed for hours | inbox; CAS no-op if resolved; contradiction with staff resolution ⇒ P1 case | ✅ |
| Backup restore | never a money-repair tool; fresh-instance verification; forward gap reconciliation from provider evidence; RPO ≤5 min / RTO ≤4 h interim (D-L1) | ✅ |

---


---

<a id="src138-s035"></a>

## SRC138-S035 — U. RECONCILIATION ARCHITECTURE

Original source lines 595–609. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## U. RECONCILIATION ARCHITECTURE

`operations/03`: 12 suites (ledger integrity 15 m/nightly; hold/exposure hygiene 5 m; state-transition legality; provider coupling both directions; withdrawal conservation; deposit conservation; obligations; registry/idempotency; currency coherence; config/coverage; read-model drift; cross-tenant risk sweep), independent recomputation from raw rows, mismatch taxonomy M1–M5 with severities, **no write path** (read-only DB role), typed audited repairs only, alert-on-absence.

| Detection question (master prompt §33) | Suite |
|---|---|
| Provider SUCCESS, local PENDING | provider coupling (SUCCESS op without effect) + AMBIGUOUS dwell |
| Provider FAILED, local SUCCESS | provider coupling (effect without SUCCESS op) + contradiction cases (`domains/19 §6.1`) |
| Agent PAID, provider UNKNOWN | claimed-age gauge; RECOVERY_PENDING age (M4); no auto-release |
| Ledger balance ≠ calculated | ledger integrity replay (M1, P1, freeze-writes runbook) |

**Gaps:** (1) no suite detects **stale IN_FLIGHT** journal rows (add to provider coupling — P1-001); (2) no suite detects **BLOCKED/RISK_FROZEN agents with PROCESSING/AGENT_ASSIGNED withdrawals** (P1-002); (3) no suite detects **provider-hold horizon breaches** (P0-004); (4) provider-side balance/statement reconciliation ("Spec §34.3") is referenced but its mechanism (which provider endpoint, cadence, tolerance) is not specified — vague (VAG-006).

---


---

<a id="src138-s036"></a>

## SRC138-S036 — V. REPORTING ARCHITECTURE

Original source lines 610–615. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## V. REPORTING ARCHITECTURE

`domains/20 §2`: amount-basis labeling (R vs C); structural manual-deposit exclusion; snapshot-only reads (reasons, accounts, hierarchy, ranking config_version); obligations never netted; staff-resolution dimensions; masked-only exports with re-auth; decimal-string fidelity through CSV/XLSX; tenant scoping; projections are disposable read models with staleness labels and drift checks. **Verdict: correct**, with **P2-002**: the master prompt's "creation time vs settlement time" concern is not addressed — reports must declare a **time basis** (`created_at` vs `confirmed_at`/finality time vs `provider finality`) exactly as they declare amount basis; otherwise a daily "deposits" report can double-count across day boundaries or omit late-confirmed deposits. Add "time-basis labeling" to `domains/20 §2` and to the `qa` basis-label scan.

---


---

<a id="src138-s037"></a>

## SRC138-S037 — W. PERFORMANCE / SCALABILITY REVIEW

Original source lines 616–625. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## W. PERFORMANCE / SCALABILITY REVIEW

**Hot spot by design:** `agent_float_accounts` row lock. Mitigations are correctly ordered (shorten critical section → optional denormalized totals → admission shaping via per-agent capacity → timeout tuning) and the prohibited list is right (no lock splitting, no Redis balance math, no UNLOGGED financial tables, no optimistic-only balances). Partial indexes on every worker scan; keyset pagination; SKIP LOCKED publishers; partitioning prepared with explicit thresholds; invariant uniques stay unpartitioned; replicas for reports only; `pg_stat_statements` + plan-regression EXPLAIN tests.

**At the master prompt's scale points:** 10K–1M players are irrelevant to the DB (players are `player_refs` rows; sessions are short-lived and purged). 100–10K agents × concurrent routing: contention is per-agent, so aggregate throughput scales with agent count; the per-request `Flow 1` candidate loop is the routing latency driver — bounded by candidate list length (recommend a cap, e.g., top-N candidates per attempt round). Hundreds of req/s: the iframe poll (`GET /checkout/v1/transaction`) is the highest-volume read — it must be indexed by session/transaction and cache-free but cheap; `/sync/state` likewise. Ledger growth is linear in confirmed transactions; yearly partition prepared. Outbox purge cadence keeps the pending set small.

**Gap (P2-008):** the library defers all numbers to "Spec §48.5 scale points" / "agreed launch scale point" — no concrete target (TPS, agents, tenants, p99) exists in the corpus; `qa/11` cannot be written against it. Define launch and 12-month targets.

---


---

<a id="src138-s038"></a>

## SRC138-S038 — X. TESTING STRATEGY

Original source lines 626–643. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## X. TESTING STRATEGY

The library's `qa/01–12` already defines the matrix the master prompt asks for. Summary of what must exist, plus additions from this audit:

| Class | Required (library) | Additions (this audit) |
|---|---|---|
| Unit | domain rules, value objects, gates (`qa/02`) | reference-generator uniqueness properties (DEC-001) |
| Integration | DB + services, constraint-violation tests for every DDL constraint (`database/02 §12`), satellite-existence maps | `idempotency_records` scope tests per surface (P0-003); `hold_expires_at` handling (P0-004) |
| Financial invariants | property-based over legal operation sequences; independent recomputation (`qa/05`) | INV-013…INV-020 properties |
| Concurrency | 24 named races, barrier-synchronized, no retries, K iterations (`qa/06`) | R25 reversal vs in-flight hold conversion; R26 staff top-up double-submit with unique-non-binding scope; R27 emergency-cancel vs claim on PROCESSING; R28 stale IN_FLIGHT recovery |
| Provider contract | three-outcome normalization, idempotency reality, visibility proof, callback semantics, refund path, reference fidelity, currency round-trip (`qa/08`) | callback content-vs-intent mismatch (P1-005); hold-lifetime declaration test |
| Security | authz matrix generated from catalog; isolation 17 surfaces; tamper matrices; pentest with custom race harnesses (`qa/07`, `qa/09`, `security/10`) | emergency-path fuzz must include PROCESSING (P0-005) |
| E2E | golden journeys, redirect chain, freeze exits, iframe browser matrix (`qa/10`) | post-payout definitive failure journey (P0-004) |
| Failure injection | kill points at every §30.3 window; Redis flush; queue loss; rolling deploy (`qa/12`) | queue loss **after** outbox PUBLISHED with freeze fan-out pending (P1-002) |
| Reconciliation | seeded-mismatch drills per M-class; drift-zero soak | seeded stale IN_FLIGHT; seeded blocked-agent-with-PROCESSING |

---


---

<a id="src138-s039"></a>

## SRC138-S039 — Y. ADVERSARIAL SCENARIO MATRIX

Original source lines 644–670. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Y. ADVERSARIAL SCENARIO MATRIX

| Scenario (master prompt §39) | Safe behavior defined? | Where / gap |
|---|---|---|
| Two agents confirm the same deposit | ✅ only the assignee can; CAS PAYMENT_SUBMITTED; one hold, one debit | `backend/04` Flow 2; `qa/06` R2 |
| Same callback arrives 10× | ✅ inbox unique; one processing | `api/07 §4/§6`; R8 |
| Same provider transaction ID submitted by two players | ✅ registry `(tenant, scope, ref)` → second rejected + fraud signal | `database/03 §7`; R19 |
| Agent loses connectivity after payout | ✅ PAYOUT_CLAIMED persists; finalization is system-driven; if before claim → PROCESSING with no timeout (**P1-003**) | `domains/10 §6.6` |
| Provider credits deposit but HTTP response is lost | ✅ AMBIGUOUS → status lookup / callback → Phase C; unique absorbs | `backend/04 §4.1`; R9 — **except IN_FLIGHT crash (P1-001)** |
| User retries request repeatedly | ✅ idempotency claim-first + CAS — **staff ledger ops: not safe (P0-003)** | `api/08 §4` |
| Request expires while agent confirms | ✅ expiry is AWAITING_PAYMENT-only; confirm requires PAYMENT_SUBMITTED; submission-vs-expiry CAS pair | `domains/07 §5.3`; R5 |
| Admin reverses while reconciliation runs | ✅ reconciliation is read-only; reversal serialized on account lock | `operations/03 §4` |
| Redis loses all data | ✅ documented degradation table — **except dispatched-but-unprocessed fan-out (P1-002)** | `infrastructure/05 §2` |
| Two schedulers execute simultaneously | ✅ advisory locks + per-row CAS | `backend/06 §4` |
| Two tenant admins reference the same numeric resource ID | ✅ numeric PKs never exposed; uniform 404; composite FKs — **ledger finality index is the exception (P0-002)** | `security/04 §3.17` |
| Agent account changes after player receives details | ✅ snapshot pins `account_version_id`; edits create versions | `database/04 §4.2`; R17-adjacent |
| Manual deposit submitted twice | ✅ key + DRAFT CAS + registry + finality unique | `domains/09 §12` |
| Withdrawal payout proof reused | ✅ registry rejection + fraud signal | Flow 11 |
| Queue job crashes after external API success but before local commit | ✅ journal + status lookup / callback; CAS no-op on retry | `backend/04 §30.3` |
| **(added)** Reversal posted while a deposit hold is in flight | ❌ **P0-001** | — |
| **(added)** Same DP reference generated in two tenants | ❌ **P0-002** | — |
| **(added)** Provider hold expires provider-side while withdrawal PROCESSING; agent pays; confirm fails definitively | ❌ **P0-004** | — |
| **(added)** Emergency mass-cancel fires while agent has paid but not claimed | ❌ **P0-005** | — |
| **(added)** Success callback arrives after FAILED_PROVIDER terminal (hold already released) | ⚠️ contradiction handling exists but no re-open path | P1-004 / DEC-006 |

---


---

<a id="src138-s040"></a>

## SRC138-S040 — Z. CONTRADICTION MATRIX

Original source lines 671–691. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Z. CONTRADICTION MATRIX

| ID | Topic | Document A | Document B | Conflict | Sev | Recommended resolution |
|---|---|---|---|---|---|---|
| CON-001 | Reversal balance guard | `backend/04 §6` item 6: debit-direction REVERSAL (Flows 21, 23) MUST run the **AVAILABLE** check | `backend/04` Flow 21 `guard(ledger_balance ≥ amount)`, Flow 23 `if (ledger_balance < amount) break`; `domains/05 §6.8` "full-amount **balance**"; `domains/06 §5` "full-amount balance guard" | Owner section vs its own flows and two consumer docs | **P0** | AVAILABLE everywhere (INV-013); amend Spec §38.4 wording; for RISK_FROZEN agents AVAILABLE = ledger − in-flight holds, so obligations simply post after holds convert |
| CON-002 | Idempotency scope | `api/08 §3`: staff/agent/iframe scopes `(user\|agent\|session, op, key)`; `§4` claim-first serialization "on the unique constraint" | `database/02 §5.11`: `ux_idem (integration_id NULL, api_credential_id NULL, op, key)` — no user/agent/session columns; NULLs don't collide | Documented scope is unrepresentable; serialization claim false for those surfaces | **P0** | Add `scope_realm TEXT NOT NULL`, `scope_id TEXT NOT NULL`, `tenant_id`; `UNIQUE (scope_realm, scope_id, operation_type, idempotency_key)` (or `NULLS NOT DISTINCT`) |
| CON-003 | Kind-2 for staff ops | `api/08 §2`: "Every financial endpoint therefore has both layers" (Kind-1 + Kind-2) | `backend/04` Flow 17: "there is no natural CAS, so the key is mandatory"; `domains/05 §6.4–6.7`: "API idempotency key mandatory (no natural CAS)"; commission "(agent, period) uniqueness at the application layer" | Top-up/deduction/adjustment/commission have no Kind-2 | **P0** | `operation_reference` column + permanent unique on ledger for non-finality types (INV-014) |
| CON-004 | Emergency cancellation scope | `domains/10 §7`: any destructive transition from PROCESSING requires the unpaid attestation; `§8.1`: PROCESSING is the money-in-flight window | `domains/23 §3`: mass-cancel allow-list excludes only FROZEN, PAYOUT_CLAIMED+, CANCEL/RELEASE_PENDING — PROCESSING cancellable by system | System actor bypasses the attestation the domain requires | **P0** | Emergency policy: cancel only AGENT_ASSIGNED; PROCESSING ⇒ freeze (Flow 13 with emergency cause) |
| CON-005 | Reference uniqueness scope | `database/02 §5.5/5.6/5.7`: `UNIQUE (tenant_id, reference)` | `database/03 §4`: `ux_ledger_finality (transaction_reference, entry_type)` global; `provider_operations.transaction_ref` unscoped | Same reference legal in two tenants at the request table, illegal at the ledger | **P0** | DEC-001: global ULID-based refs + `UNIQUE (reference)` **or** tenant-scoped finality index |
| CON-006 | Capability columns | `domains/19 §5`: `native_idempotency ∈ {NATIVE, EMULATED, NONE}`, `refund_idempotency`, `refund_status_lookup` | `database/08 §3`: boolean `native_idempotency`; no refund columns; extra `supports_manual_deposit`, `supports_webhooks` | Gating rules reference columns that don't exist / have wrong type | P1 | Make `database/08` match the owner (`domains/19`) exactly; add a docs-lint parity check |
| CON-007 | Redis-loss claim | `infrastructure/05 §2`: queue loss ⇒ "jobs re-enqueue from outbox" | `backend/05 §3`: row → PUBLISHED on dispatch; purge after retention | Outbox does not re-publish dispatched jobs | P1 | Correct the claim; add disposition sweep (P1-002) |
| CON-008 | Agent MFA | `98 D-50.7`: agent MFA tenant-optional | `security/03 §5`: dangerous actions (incl. `manual_deposits.create`) require MFA step-up; `backend/08 §5`: "default on for agents holding manual_deposits.create" (still tenant-config) | A tenant may disable MFA for an agent who must step-up | P1 | Rule: `manual_deposits.create` grant requires MFA enrolled regardless of tenant default (D-50.7 refinement) |
| CON-009 | Staff reassign | `security/03 §3`, `domains/10 §10`: `withdrawals.reassign` dangerous permission | `domains/10 §6.4`: staff redirect only via VERIFIED-UNPAID exit; no staff transition from AGENT_ASSIGNED/PROCESSING | Permission without transition | P1 | Define or delete (P1-003) |
| CON-010 | postMessage protocol | `domains/18 §7` (owner): `checkout.ready/resize/state/close`; no amounts | `docs-external/integration/13 §3`, `02 §4.3`: `checkout.resized`, `deposit.*`, `withdrawal.*`, `checkout.error`; `confirmed_amount` in data | External contract contradicts owner; amounts leak to parent | P2 | Regenerate external doc from `domains/18`; drop amounts |
| CON-011 | Money scale | `api/01 §2`: "scale per currency" | OpenAPI `Money.amount` pattern `^\d+\.\d{2}$` | Fixed 2-dp on the public contract | P2 | Pattern per currency scale or `^\d+(\.\d{1,4})?$` + server validation |
| CON-012 | Library completeness | `00-README §9`, `99 §3`: "122 documents" | corpus: 116 engineering + 24 external | Count mismatch; external set unclassified | P3 | Fix counts; classify external docs (DOC-002) |
| CON-013 | ODR citations | `domains/07 §5.2` cites "ODR/Spec §50.6 on retry UX"; `§7` cites "§50.1.4 area" for on-behalf caps | `98`: D-50.6 = proof-upload default; D-50.1.4 = ranking run_now; on-behalf caps = D-50.1.3 | Wrong anchors (the `99` mechanical check only verified that a row exists) | P3 | Correct citations; extend docs-lint to check the *topic*, not just existence |
| CON-014 | "Never reassigned" wording | `domains/07 §8.1`: never once the account is displayed | `docs-external/integration/02 §4`: "once a player has submitted payment … never reassigned" | External statement weaker (implies pre-submission reassignment might exist) | P3 | Align external wording |

---


---

<a id="src138-s041"></a>

## SRC138-S041 — P0 CRITICAL BLOCKERS

Original source lines 692–693. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## P0 CRITICAL BLOCKERS


---

<a id="src138-s042"></a>

## SRC138-S042 — BLOCKER-001 — Authoritative specification absent (process P0)

Original source lines 694–700. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### BLOCKER-001 — Authoritative specification absent (process P0)

**Source:** `00-README-DOCUMENTATION-INDEX.md` header ("Source of truth: `agent_payment_platform_authoritative_v4_4_Final.md`… Where any engineering document conflicts with the Authoritative V4.4 Specification, the specification wins").
**Problem:** the file is not in either archive; 785 `Spec §` citations, the entire `98` ID scheme, `qa/05`'s "mirrors Spec §46 verbatim", and every "locked decision" are unverifiable. CON-001 in particular may originate in Spec §38.4 wording.
**Risk:** implementers resolve conflicts by guessing; audit traceability (master prompt §52) is impossible; the library's own precedence rule is inoperable.
**Resolution:** add the V4.4 spec to the repository (`/docs/spec/`), record its hash/date, and re-run the `99` mechanical checks against it. Until then, treat **`backend/04`, `database/03`, `domains/05–12`, `domains/19`, `api/07–08`** as the effective authority tier.


---

<a id="src138-s043"></a>

## SRC138-S043 — P0-001 — Reversal guard uses ledger balance, not AVAILABLE (DOCUMENTED BUT UNSAFE)

Original source lines 701–708. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### P0-001 — Reversal guard uses ledger balance, not AVAILABLE (DOCUMENTED BUT UNSAFE)

**Source:** `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` Flow 21 ("`guard(ledger_balance($acct) >= $reversalAmount); // full amount, §6 item 6`"), Flow 23 ("`if (ledger_balance($acct) < $o->amount) break;`"); `domains/05 §6.8`; `domains/06 §5–6`.
**Conflicts with:** `backend/04 §6` closed list item 6 ("Debit-direction REVERSAL posting (Flows 21, 23)" must validate AVAILABLE); `qa/05 §2` "AVAILABLE ≥ 0 always"; `domains/06 §5` itself sanctions in-flight holds converting while RISK_FROZEN.
**Problem:** worked example — ledger 100, ACTIVE hold 80 (agent confirmed; provider credit in flight), obligation 100 created. Flow 23 (or Flow 21): `ledger_balance 100 ≥ 100` ⇒ posts `REVERSAL −100` ⇒ ledger 0. Provider credits the player 80. Phase C `ledgerAppend(DEPOSIT_DEBIT −80)` ⇒ `balance_after = −80` ⇒ `CHECK (balance_after >= 0)` and `CHECK (ledger_balance >= 0)` abort the commit — on every retry, forever. Deposit stuck in PROVIDER_CREDIT_PENDING with an ACTIVE hold; player credited; agent never debited; hygiene sweep raises P1 with no legal repair (no negative balance, no partial reversal, no edit).
**Risk:** irrecoverable inconsistency; value created on the player side; obligation ordering also breaks (a posted reversal now blocks a sanctioned in-flight debit).
**Recommendation:** all debit-direction reversal posting uses **AVAILABLE** (INV-013). For RISK_FROZEN accounts no new exposures/holds are created, so AVAILABLE converges to ledger balance as holds convert — obligations post slightly later, never unsafely. Update Flows 21/23, `domains/05 §6.8`, `domains/06 §5–6`, the §6 worked example, `qa/05`, and (if the Spec says "balance") file a Spec correction. Add R25 to `qa/06`.


---

<a id="src138-s044"></a>

## SRC138-S044 — P0-002 — Ledger finality uniqueness not tenant-scoped; reference generation undefined

Original source lines 709–714. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### P0-002 — Ledger finality uniqueness not tenant-scoped; reference generation undefined

**Source:** `database/03 §4` (`CREATE UNIQUE INDEX ux_ledger_finality ON agent_float_ledger_entries (transaction_reference, entry_type) WHERE …`); `database/02 §3.1` (references are "opaque strings `DP-…`" — format/generator unspecified); `database/02 §5.5–5.7` (`UNIQUE (tenant_id, reference)`).
**Problem:** the schema permits `DP-000123` in tenant A and tenant B; the ledger forbids two `DEPOSIT_DEBIT` rows with that reference. If generation is per-tenant-sequential or short-random, tenant B's Phase C fails after the provider credited the player — the same stuck-post-credit class as P0-001. It is also a cross-tenant existence oracle and the only shared-uniqueness structure in an otherwise tenant-consistent schema.
**Recommendation (DEC-001):** generate references as `DP-` + 26-char ULID (or 128-bit random base32), declare **global** uniqueness (`UNIQUE (reference)` on request tables, keep `(tenant_id, reference)` for lookups) **and** scope the finality index `(tenant_id, transaction_reference, entry_type)` for defense in depth. Apply the same to `provider_operations.transaction_ref` and `provider_intents` scoping documentation. Record in `database/02 §3.1` and `api/01 §3`.


---

<a id="src138-s045"></a>

## SRC138-S045 — P0-003 — Staff/batch ledger operations lack permanent dedup; idempotency scope unrepresentable

Original source lines 715–721. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### P0-003 — Staff/batch ledger operations lack permanent dedup; idempotency scope unrepresentable

**Source:** `backend/04` Flow 17 ("no natural CAS, so the key is mandatory"), Flows 18–20; `domains/05 §6.4–6.7` ("API idempotency key mandatory"), `§6.6` commission "(agent, commission_period) uniqueness at the application layer"; `database/02 §5.11` (`ux_idem` with nullable `integration_id`, `api_credential_id`; no actor/session/tenant column); `api/08 §2` ("Expiry may NEVER be the thing preventing a second financial effect… Every financial endpoint therefore has both layers"), `§3` (scopes per surface), `§4` (claim-first serialization on the unique).
**Problem:** (a) for staff, agent, and iframe callers the `ux_idem` unique does not bind (NULL scope columns) — two concurrent same-key top-ups both pass claim-first and both append `ADMIN_TOPUP`; (b) even with a correct scope, Kind-1 records expire and nothing permanent prevents a re-submitted top-up/adjustment/commission batch from posting again. The library's own invariant (§46.5.9) is violated for the one entry family that *creates* spendable float.
**Risk:** duplicate credit = created money; duplicate deduction/adjustment = agent harm + ledger disputes; duplicate commission batch after cache expiry.
**Recommendation:** (1) redesign `idempotency_records` with `tenant_id`, `scope_realm ∈ {PROVIDER, IFRAME, AGENT, TENANT_USER, SAAS_USER, SYSTEM}`, `scope_id` (credential id / session id / actor id), `UNIQUE (scope_realm, scope_id, operation_type, idempotency_key)`; (2) add `operation_reference TEXT` to `agent_float_ledger_entries` (client-supplied UUID for staff ops; `(agent, period)` for commission batches) with `CREATE UNIQUE INDEX ux_ledger_operation_ref ON … (tenant_id, entry_type, operation_reference) WHERE operation_reference IS NOT NULL` — permanent Kind-2 (INV-014); (3) list these in `backend/04 §30.2` and `api/08 §2`; (4) add R26 and a cache-expiry-injection test for every staff op.


---

<a id="src138-s046"></a>

## SRC138-S046 — P0-004 — Provider hold lifetime unmodeled; no post-payout definitive-failure path

Original source lines 722–727. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### P0-004 — Provider hold lifetime unmodeled; no post-payout definitive-failure path

**Source:** `domains/19 §5` capability matrix (no hold-TTL capability); `database/02 §5.7` (no `hold_expires_at`); `docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md §4.3` ("How long may a hold live? What happens to an expired hold on your side?" — asked, but the answer has nowhere to land); `backend/04` Flow 12 (`DEFINITIVE_FAILURE_VERIFIED: only via provider-side verification + staff runbook; there is no automatic failure branch after payout claim`); `security/03 §3` (`withdrawals.resolve_post_payout_exception` — a permission with no flow, no state, no transition in `domains/10 §5`); `operations/05` (resolution "after provider verification" with no target state).
**Problem:** a withdrawal may sit AGENT_ASSIGNED/PROCESSING indefinitely (P1-003). If the provider's hold has a lifetime (most do), the hold lapses and the player's balance is spendable again; the agent then pays out and claims; `confirmWithdrawal` returns a **definitive** failure (hold not found / expired). The state machine has no legal move: CONFIRMED requires provider finality; cancel/redirect are prohibited after PAYOUT_CLAIMED; RECOVERY_PENDING is "never release, never auto-credit". Result: player has cash **and** balance (double payout), agent is out of pocket with no credit, withdrawal stuck forever. If instead the hold lapses before payout and the agent honestly redirects, the *next* agent pays into a lapsed hold — same outcome.
**Recommendation:** (1) capability `hold_lifetime_seconds` (nullable = unlimited, declared from certification evidence) + `hold_renewal_supported`; (2) `withdrawal_requests.hold_expires_at` snapshotted at PLAYER_BALANCE_HELD; (3) routing gate: do not assign (or redirect to) an agent when `hold_expires_at − now() < tenant_min_hold_headroom`; scheduler: withdrawals approaching the horizon are **frozen** (if PROCESSING) or **system-cancelled with release** (if AGENT_ASSIGNED / PLAYER_BALANCE_HELD) while the hold is still provably live; (4) a typed terminal state for post-payout definitive failure, e.g. `PAYOUT_CLAIMED → EXCEPTION_REVIEW → (dual) EXCEPTION_RESOLVED_CREDIT_AGENT | EXCEPTION_RESOLVED_UNPAID`, where the agent-credit resolution posts a typed entry (`ADJUSTMENT_CREDIT` with case linkage, or a new `EXCEPTION_CREDIT` type — decision) and player recourse is a risk-process fact; (5) DEC-003 for who bears the loss. Add INV-016 and the E2E journey.


---

<a id="src138-s047"></a>

## SRC138-S047 — P0-005 — Emergency mass-cancellation can cancel PROCESSING withdrawals (DOCUMENTED BUT UNSAFE)

Original source lines 728–736. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### P0-005 — Emergency mass-cancellation can cancel PROCESSING withdrawals (DOCUMENTED BUT UNSAFE)

**Source:** `domains/23-EMERGENCY-CONTROLS.md §3` ("Cancellation-type emergency policies… execute through the normal cancel pipeline… allowlist-excluded from: FROZEN_FOR_REVIEW…, PAYOUT_CLAIMED+, CANCEL_PENDING/RELEASE_PENDING").
**Conflicts with:** `domains/10 §7` (any destructive transition from PROCESSING requires the agent's unpaid attestation), `§8.1` ("the agent may already have sent external money before entering the reference"), `security/05 A6` (release-after-payout).
**Problem:** PROCESSING is not excluded; the system actor cannot attest "unpaid"; Flow 10's `requireUnpaidConfirmation()` applies to agents only. During an incident, mass-cancelling PROCESSING withdrawals releases holds for players some agents have already paid — exactly the double-payout the freeze state exists to prevent, now at fleet scale.
**Recommendation:** emergency cancellation applies to `PLAYER_BALANCE_HELD` and `AGENT_ASSIGNED` only; `PROCESSING` rows in scope transition to `FROZEN_FOR_REVIEW` with cause `EMERGENCY` (Flow 13). Update `domains/23 §3`, the A6 attack row, `qa` emergency fuzz, and `api/05 §7`. Add INV-017.

---


---

<a id="src138-s048"></a>

## SRC138-S048 — P1 HIGH-PRIORITY ISSUES

Original source lines 737–753. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## P1 HIGH-PRIORITY ISSUES

| ID | Finding | Source | Recommendation |
|---|---|---|---|
| **P1-001** | Stale `IN_FLIGHT` provider operations are never recovered: `ix_provop_recovery` covers PENDING/AMBIGUOUS only; `database/08 §4` says "a crash after an unanswered call leaves IN_FLIGHT→AMBIGUOUS" but nothing performs that transition after a process kill | `database/02 §5.9`, `database/08 §4`, `backend/04 §4.1` | Recovery scan treats `IN_FLIGHT AND last_attempt_at < now() − class_timeout − margin` as AMBIGUOUS (CAS `IN_FLIGHT→AMBIGUOUS`); widen the partial index; add R28 and INV-018 |
| **P1-002** | Outbox PUBLISHED-on-dispatch + Redis queue loss ⇒ lost fan-out; freeze fan-out (Flow 13) and system redirects have no DB-driven compensating sweep; `infrastructure/05 §2` claim is wrong | `backend/05 §3/§6`, `infrastructure/05 §2`, `domains/02 §6` | 1-min "disposition completeness" sweep (repairing, not just alerting); correct the infra doc; consider consumer-ack before PUBLISHED for correctness-class events; INV-019 |
| **P1-003** | No inactivity/SLA handling for withdrawals at AGENT_ASSIGNED/PROCESSING with an ACTIVE-but-absent agent; `withdrawals.reassign` has no transition | `domains/10 §5–6, §10`, `domains/12 §4`, `domains/13 §2` | DEC-005: tenant-configured `withdrawal_accept_sla` (AGENT_ASSIGNED → system redirect `AGENT_UNAVAILABLE_SYSTEM`) and `withdrawal_processing_sla` (PROCESSING → escalate → staff freeze); staff `withdrawals.reassign` = redirect from AGENT_ASSIGNED only |
| **P1-004** | `FAILED_PROVIDER` deposits: player's cash sits with the agent; no disposition; registry outcome of the submission reference on FAILED_PROVIDER unspecified; a late success callback cannot be applied (hold released) | `domains/07 §4–5.5`, `backend/04` Flow 2 Phase C, `domains/19 §6.1` | DEC-006: define FAILED_PROVIDER as reachable only after definitive code + status-lookup confirmation; player recourse = manual deposit with supersede (default) or agent refund; registry ref → TERMINAL_FAILED; alert + support case on every occurrence |
| **P1-005** | Inbound callback financial content is not validated against the intent (amount, currency, our reference, player); `api/07` validates transport only | `api/07 §2–3`, `domains/19 §6` | Phase-C-via-callback guard: mismatch ⇒ contradiction case (AMBIGUOUS + P1), never applied; INV-020; tamper matrix row |
| **P1-006** | Capability column drift (`native_idempotency` tri-state vs boolean; `refund_*` columns missing) → DEBIT_AND_REFUND cancellation gate uncomputable | CON-006 | Align `database/08 §3` to `domains/19 §5`; parity lint |
| **P1-007** | Withdrawal no-candidate "retry-policy window" undefined (duration, cadence, notification); `ROUTING_EXHAUSTED` timing therefore undefined; interacts with hold lifetime | `domains/10 §6.2`, `domains/12 §7` | Define `withdrawal_routing_retry_seconds` / `max_retry_window_seconds` tenant settings snapshotted at creation; player-facing copy for the parked state |
| **P1-008** | Agent MFA optional vs mandatory step-up for agent dangerous actions | CON-008 | Grant `manual_deposits.create` only to MFA-enrolled agents; refine D-50.7 |
| **P1-009** | ≥10 library-introduced decisions ("interpretation fixed here", "ODR if contested") are not in `98` despite `98 §5` ("No new open decision may be introduced anywhere without a row here") — including financially material ones: SUSPENDED agents retain completion rights (`domains/02 §3`); same-reference supersede default allow-with-signal (`domains/09 §7`); below-minimum downward confirmation permitted (`domains/08 §6`); typo-vs-integrity correction routing (`domains/05 §6.4/§16`); mandatory related-deposit linkage default (`domains/09 §18`); iframe status-view lifetime (`domains/18 §2`); no iframe broadcast channel (`domains/17 §4`); extended grace never grants new routing (`domains/13 §5`); label edits bump reason version (`domains/11 §4.4`); security events not a separate table (`domains/21 §2`) | `98 §5` vs the cited sections | File as `D-L3…D-L12` with owners and interim defaults |
| **P1-010** | Provider-side reconciliation ("Spec §34.3") mechanism unspecified: which endpoint (statement/list), cadence, tolerance, who resolves | `operations/03 §2` withdrawal conservation row, `domains/19 §4` | Specify as a capability (`transaction_list`/`statement`) + suite; otherwise declare the platform reconciles only against our own journal + callbacks |

---


---

<a id="src138-s049"></a>

## SRC138-S049 — P2 IMPROVEMENTS

Original source lines 754–772. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## P2 IMPROVEMENTS

| ID | Finding | Recommendation |
|---|---|---|
| P2-001 | postMessage vocabulary conflict + amounts in postMessage (CON-010) | Regenerate external reference from `domains/18 §7`; no amounts |
| P2-002 | Reports lack **time-basis** labeling (created vs finality) | Add to `domains/20 §2` + basis-label scan |
| P2-003 | Checkout session TTL vs deposit window/status-view lifetime | Session TTL ≥ expiry window + agent SLA, or decouple status-view lifetime |
| P2-004 | Single-entry ledger with no tenant control totals | Add a per-tenant projection `tenant_agent_float_liability = Σ ledger_balance` reconciled against top-up/deduction evidence in the closing report (DEC-010); do **not** add full double-entry in V1 |
| P2-005 | `checkout_sessions`/`player_refs` plain FKs | Add `UNIQUE (tenant_id, id)` anchors and composite FKs from `deposit_requests`/`withdrawal_requests` |
| P2-006 | OpenAPI money regex fixed to 2 dp (CON-011) | Per-currency scale |
| P2-007 | Outbound webhook catalog lacks `deposit.failed` / `withdrawal.hold_failed` although the status projection exposes `FAILED` | Add events |
| P2-008 | No concrete scale/load targets anywhere | Define launch + 12-month targets (agents, tenants, TPS, p99) for `qa/11` |
| P2-009 | Agent row lock position absent from canonical lock order; Flow 12 reads `agent.status` without stating lock/ordering | Add "Agent row (after account, only when lifecycle participates)" to `backend/04 §5`; align `domains/06 §19` |
| P2-010 | PAYMENT_SUBMITTED never expires; only staff on-behalf clears; no tenant-configurable escalation-to-resolution rule | Tenant setting `submitted_unresolved_escalation_seconds` → mandatory staff case (not auto-PNF) |
| P2-011 | `native_idempotency=NONE` + no status lookup ⇒ every AMBIGUOUS op is unrecoverable by automation | Certification gate: at least one recovery mechanism required to enable financial operations |
| P2-012 | External integration guide wording weaker than never-redirect rule (CON-014) | Align |
| P2-013 | Capacity counters mechanism (Flow 8 "own rows/atomic ops") unspecified — if Redis, not a hard gate | Specify DB counter row under lock or count-under-lock query |
| P2-014 | Cross-table "no REVERSAL while OUTSTANDING" is app-only; state explicitly that Flow 21 re-reads `pending_reversals` after the account lock | Document + test (RACE-009) |


---

<a id="src138-s050"></a>

## SRC138-S050 — P3 (documentation cleanup)

Original source lines 773–778. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## P3 (documentation cleanup)

P3-001 ODR mis-citations in `domains/07` (CON-013) · P3-002 document count 122 vs 140 and unclassified external set (CON-012, DOC-002) · P3-003 "Laravel 13.x" verify at implementation · P3-004 index naming convention not followed in DDL (DB-011) · P3-005 `dual_approval_requests` lacks `expires_at` though runbook/API use it (DB-010) · P3-006 optional per-integration callback IP allow-list · P3-007 CORS header policy for iframe API not stated · P3-008 `99 §1` should note that mechanical ODR checks verified existence, not topic correctness.

---


---

<a id="src138-s051"></a>

## SRC138-S051 — MISSING REQUIREMENTS

Original source lines 779–803. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## MISSING REQUIREMENTS

| ID | Missing requirement | Why needed | Risk | Recommended rule |
|---|---|---|---|---|
| MR-001 | Reference generation & uniqueness scope for DP/WD/MD refs | finality index, oracles, support lookup | P0-002 | global ULID; global unique |
| MR-002 | Permanent dedup for staff/batch ledger ops | replay after cache expiry | P0-003 | `operation_reference` unique |
| MR-003 | Provider hold lifetime capability + horizon handling | double payout | P0-004 | `hold_lifetime_seconds`, `hold_expires_at`, horizon scan |
| MR-004 | Post-payout definitive-failure state/flow | stuck money | P0-004 | typed exception state + dual resolution |
| MR-005 | Emergency policy exclusion of PROCESSING | release-after-payout | P0-005 | freeze instead of cancel |
| MR-006 | Stale IN_FLIGHT detection | stranded ops | P1-001 | timeout-based CAS to AMBIGUOUS |
| MR-007 | Disposition-completeness sweep (lifecycle × in-flight) | lost fan-out | P1-002 | 1-min repairing sweep |
| MR-008 | Withdrawal accept/processing SLAs and staff reassign semantics | held player funds | P1-003 | tenant settings + transitions |
| MR-009 | FAILED_PROVIDER disposition and reachability | player cash with agent | P1-004 | definitive-only + recourse path |
| MR-010 | Callback content validation vs intent | provider-driven mis-credit | P1-005 | Phase-C guard |
| MR-011 | Withdrawal routing retry window values | parked holds | P1-007 | snapshotted tenant settings |
| MR-012 | Provider-side reconciliation mechanism | blind spots | P1-010 | capability + suite |
| MR-013 | Report time-basis labeling | day-boundary errors | P2-002 | label + scan |
| MR-014 | Scale/load targets | untestable NFRs | P2-008 | numbers |
| MR-015 | Idempotency scope columns per surface | claim-first false | P0-003 | DDL change |
| MR-016 | Explicit rule for the `Agent` row in the lock order | deadlock/ordering ambiguity | P2-009 | amend `backend/04 §5` |
| MR-017 | Registry outcome transitions: which flow sets ACTIVE→SUCCESSFUL/TERMINAL_FAILED for each usage (deposit submission on CONFIRMED/PNF/FAILED_PROVIDER/EXPIRED-after-submit is impossible; payout ref on CONFIRMED/exception) | supersede policy depends on it | P2 | write the outcome table into `database/03 §7` |
| MR-018 | Tenant-currency scale validation rule per currency (e.g., ETB 2 dp) and rounding policy for percentage-based limits/commission | mis-scaled money | P2 | one table in `api/01 §2` |

---


---

<a id="src138-s052"></a>

## SRC138-S052 — DECISIONS REQUIRED

Original source lines 804–827. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## DECISIONS REQUIRED

Pre-existing (all OPEN with interim defaults, `98`): D-50.1 … D-50.11, D-50.1.1 … D-50.1.6, D-L1, D-L2 — 19 items. The two that most affect money are **D-50.1.1** (PendingReversal loss ownership — the only place money is simply gone) and **D-50.9** (dual-control threshold; interim: top-ups single-approver — see §P recommendation).

New decisions from this audit:

| ID | Question | Why it matters | Options | Recommended | Financial/security impact |
|---|---|---|---|---|---|
| DEC-001 | How are public references generated and scoped? | P0-002 | (a) global ULID; (b) tenant-prefixed + tenant-scoped finality index; (c) both | (c) | eliminates cross-tenant finality block and oracle |
| DEC-002 | Reversal guard basis | P0-001 | AVAILABLE vs ledger balance | AVAILABLE (Spec §38.4 amendment) | prevents stuck post-credit deposits |
| DEC-003 | Post-payout definitive provider failure: who bears the loss and what terminal state? | P0-004 | tenant credits agent (typed entry) / agent bears / case-by-case dual | typed exception state; loss ownership commercial (ties to D-50.1.1) | double-payout containment |
| DEC-004 | Hold-horizon policy: minimum headroom to route; freeze vs cancel at horizon; renewal | P0-004 | — | freeze PROCESSING, cancel-with-release earlier states; headroom ≥ tenant agent-processing SLA | prevents lapsed-hold payouts |
| DEC-005 | Withdrawal accept/processing SLAs and staff reassign | P1-003 | auto-redirect from AGENT_ASSIGNED after N min; PROCESSING escalation to staff freeze | as stated | bounded hold dwell |
| DEC-006 | FAILED_PROVIDER deposit disposition | P1-004 | manual deposit w/ supersede (default) / agent refund / staff re-open | manual deposit + case + registry TERMINAL_FAILED; FAILED_PROVIDER only after definitive evidence | player recourse defined |
| DEC-007 | Emergency scope for PROCESSING | P0-005 | freeze vs cancel | freeze | no release-after-payout |
| DEC-008 | Kind-2 mechanism for staff ops | P0-003 | ledger `operation_reference` unique vs permanent idempotency rows | ledger column (stronger, in the row it protects) | no duplicate credits |
| DEC-009 | Top-up dual-control threshold direction | D-50.9 refinement | keep single-approver top-ups vs threshold dual | dual above per-tenant threshold | created-float abuse |
| DEC-010 | Tenant liability control totals / closing identity | P2-004 | projection vs double-entry | projection in V1 | reconciliation with tenant books |
| DEC-011 | Minimum MFA for agents with financial grants | P1-008 | tenant-optional vs mandatory-for-grant | mandatory for `manual_deposits.create` | account-takeover payout fraud |
| DEC-012 | Callback amount/currency mismatch policy | P1-005 | contradiction freeze vs reject | freeze + P1 | provider-driven mis-crediting |
| DEC-013 | Launch and 12-month scale targets | P2-008 | numbers | owner supplies | NFR testability |

---


---

<a id="src138-s053"></a>

## SRC138-S053 — DOCUMENTED BUT UNSAFE REQUIREMENTS

Original source lines 828–840. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## DOCUMENTED BUT UNSAFE REQUIREMENTS

1. **Reversal balance guard (`backend/04` Flow 21/23, `domains/05 §6.8`, `domains/06 §5`)** — unsafe with in-flight holds; use AVAILABLE (P0-001).
2. **Emergency mass-cancellation of PROCESSING withdrawals (`domains/23 §3`)** — release-after-payout; freeze instead (P0-005).
3. **"Kind-1 only" idempotency for `ADMIN_TOPUP` and peers (`backend/04` Flow 17; `domains/05 §6.4–6.7`)** — contradicts the library's own §46.5.9 invariant; add Kind-2 (P0-003).
4. **"No automatic failure branch after payout claim" with no manual branch either (`backend/04` Flow 12)** — unsafe as a *terminal absence*; define the exception state (P0-004).
5. **"Jobs re-enqueue from outbox" on queue loss (`infrastructure/05 §2`)** — false as designed; the freeze fan-out needs a sweep (P1-002).
6. **`FAILED_PROVIDER` as a plain terminal with hold released (`domains/07 §4`)** — unsafe if the provider's "definitive" answer is later contradicted; make reachability evidence-gated (P1-004).

Everything else marked "locked decision" in the library (never-redirect deposits, PAYOUT_CLAIMED lock, three dual exits, no liquidity balance, no player dispute UI, fraud-may-only-BLOCK/RISK_FREEZE, AMBIGUOUS-never-FAILED, Telegram/Redis/realtime never authority) is **safe and should be kept exactly as written**.

---


---

<a id="src138-s054"></a>

## SRC138-S054 — RECOMMENDED ARCHITECTURE CHANGES (all within Laravel + PostgreSQL + Redis)

Original source lines 841–857. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## RECOMMENDED ARCHITECTURE CHANGES (all within Laravel + PostgreSQL + Redis)

1. Reversal posting validates AVAILABLE (Flows 21/23) — INV-013.
2. Global ULID references + tenant-scoped finality index — INV-015.
3. `idempotency_records` scope redesign + ledger `operation_reference` permanent unique — INV-014.
4. Hold-lifetime capability, `hold_expires_at`, horizon scheduler, post-payout exception state with dual resolution — INV-016.
5. Emergency policy: PROCESSING ⇒ freeze, never cancel — INV-017.
6. Recovery scan covers stale IN_FLIGHT — INV-018.
7. Disposition-completeness sweep (lifecycle × in-flight), repairing — INV-019.
8. Callback content guard against intent — INV-020.
9. Withdrawal accept/processing SLAs with system redirect / staff freeze; define or delete `withdrawals.reassign`.
10. `database/08` capability columns aligned to `domains/19`; certification gate requiring ≥1 recovery mechanism.
11. Tenant liability control-total projection in the closing report (no double-entry rewrite).
12. Cap Flow 1 candidate iterations per routing round; specify capacity counters as DB rows.

**Not recommended (would be over-engineering):** RLS in V1 (keep as later defense-in-depth), SERIALIZABLE isolation, per-tenant databases, event sourcing, a separate settlement ledger, message brokers.


---

<a id="src138-s055"></a>

## SRC138-S055 — RECOMMENDED DOCUMENTATION CHANGES

Original source lines 858–871. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## RECOMMENDED DOCUMENTATION CHANGES

1. Add the V4.4 Specification to the repository; record hash and date; classify `docs-external/` in `00-README §4`; fix the 122→140 count.
2. `backend/04`: fix Flows 21/23; add Agent-row lock position; add Flow 24 "post-payout exception"; add the staff-op Kind-2 row to §30.2; add hold-horizon and disposition sweeps to §7.
3. `database/03`: tenant-scope `ux_ledger_finality`; add `operation_reference` + unique; write the registry outcome-transition table (MR-017).
4. `database/02`: `idempotency_records` redesign; `hold_expires_at`; new withdrawal statuses; `checkout_sessions` tenant anchor; `dual_approval_requests.expires_at`; fix `provider_capabilities` columns (with `database/08`).
5. `domains/10`, `domains/23`, `security/05 A5/A6`, `api/05 §7`: emergency freeze rule; inactivity SLAs; exception state.
6. `domains/07`, `domains/19`, `operations/05`: FAILED_PROVIDER reachability + disposition; callback content validation; stale IN_FLIGHT.
7. `api/08 §2–4`: scope columns; state that staff ops have Kind-2; correct the serialization claim.
8. `infrastructure/05 §2`: correct the queue-loss claim; `backend/05 §3`: consumer-ack option for correctness-class events.
9. `98`: add D-L3…D-L12 (P1-009) and DEC-001…DEC-013; `99`: add an addendum recording this audit's findings; extend docs-lint to check ODR topic, capability-column parity, and external↔internal protocol parity.
10. `docs-external/13`: regenerate postMessage contract from `domains/18 §7`; `02 §4`: align never-redirect wording; OpenAPI money pattern.
11. `domains/20`: time-basis labeling. `qa/05–06`: INV-013…020, R25–R28.


---

<a id="src138-s056"></a>

## SRC138-S056 — RECOMMENDED IMPLEMENTATION ORDER

Original source lines 872–898. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## RECOMMENDED IMPLEMENTATION ORDER

The library's E0–E18 sequence (`implementation/01`) is correct and matches the module dependency graph. Overlay of blocker resolution:

```text
E0  Foundation & CI (lint: float money, native ENUM, destructive DDL)      ← may start now
E1  Tenancy + TenantContext                                                ← may start now
E2  Identity / IAM / dual approval                                         ← may start now
E5  Provider abstraction + FakeProvider + journal + inbox + idempotency    ← may start now, BUT the
    idempotency_records DDL and capability columns must use the corrected  design (P0-003, P1-006)
─── GATE: BLOCKER-001 resolved; P0-001, P0-002, P0-003 fixed in docs ────────────────────────────
E3  Digital Float Ledger core (Flows 17–23 with AVAILABLE guard, operation_reference, tenant-scoped finality)
E4  Agents / hierarchy / payment accounts
E6  Deposits (+ FAILED_PROVIDER rule P1-004, stale IN_FLIGHT P1-001, callback guard P1-005)
E8  Manual Deposits
─── GATE: P0-004, P0-005, P1-002, P1-003 fixed in docs ──────────────────────────────────────────
E7  Withdrawals (+ hold horizon, exception state, SLAs, emergency freeze rule, disposition sweep)
E9  Iframe checkout (postMessage contract regenerated)
E10 Routing & Presence · E11 Realtime/Notifications/Telegram · E12 Ranking · E13 Fraud
E14 Reporting (+ time basis) · E15 Reconciliation (+ new suites) / Health / Emergency
E16 Hardening · E17 Real adapters (Paydrom-gated, D-50.10) · E18 Go-live
```

Rationale for each dependency edge: ledger before anything that spends float (E3 → E6/E7/E8); provider journal + idempotency before any Phase-B caller (E5 → E6/E7); agents before routing (lifecycle gate); deposits before withdrawals (pattern reuse, registry); iframe after sessions/intents (E5) and deposits (E6); reconciliation last because it needs all mismatch sources — but its *read-only role and suite skeleton* should exist from E3 so invariants are watched from the first ledger row.

---


---

<a id="src138-s057"></a>

## SRC138-S057 — PRE-IMPLEMENTATION CHECKLIST (coding may begin when every item is checked)

Original source lines 899–918. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## PRE-IMPLEMENTATION CHECKLIST (coding may begin when every item is checked)

- [ ] BLOCKER-001: V4.4 Specification added to the repo; `99` mechanical checks re-run against it.
- [ ] P0-001: Flows 21/23 + `domains/05 §6.8` + `domains/06 §5–6` amended to AVAILABLE; INV-013 added to `qa/05`; R25 added to `qa/06`.
- [ ] P0-002: DEC-001 decided; reference generator specified; `ux_ledger_finality` tenant-scoped; INV-015.
- [ ] P0-003: `idempotency_records` DDL redesigned; ledger `operation_reference` + unique; `api/08 §2–4`, `backend/04 §30.2` updated; R26 + cache-expiry tests listed.
- [ ] P0-004: hold-lifetime capability + `hold_expires_at` + horizon scheduler + exception state + DEC-003/DEC-004 recorded (interim default acceptable) — required **before E7**, not before E3.
- [ ] P0-005: `domains/23 §3` allow-list corrected (PROCESSING ⇒ freeze); INV-017 — required **before E7**.
- [ ] P1-001, P1-002, P1-005: recovery/sweep/guard rules written into `backend/04–05`, `operations/03` — required before E6.
- [ ] P1-003, P1-007: withdrawal SLAs and retry window defined as snapshotted tenant settings — required before E7.
- [ ] P1-004 / DEC-006: FAILED_PROVIDER reachability + disposition — before E6.
- [ ] P1-006: `database/08` capability columns aligned — before E5 DDL.
- [ ] P1-008 / DEC-011: agent MFA rule — before E4.
- [ ] P1-009: D-L3…D-L12 filed in `98`.
- [ ] P2-001: external postMessage contract regenerated — before E9.
- [ ] P2-008 / DEC-013: scale targets — before E16.
- [ ] `00-README` classifies external docs; document count corrected; `99` addendum recorded.

---


---

<a id="src138-s058"></a>

## SRC138-S058 — VERIFICATION OF THIS ANALYSIS (master prompt §54)

Original source lines 919–970. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## VERIFICATION OF THIS ANALYSIS (master prompt §54)

1. Major documents re-read: `backend/04` (twice), `database/02–03`, `domains/05–10`, `domains/19`, `api/07–08`, `domains/23`. 2. Later corrections checked: `99 §5` addendum (permission tri-parity) and `98` ID convention supersession accounted for; no later correction touches any P0. 3. Every P0 re-verified against the quoted source text (Flow 21/23 code; `ux_ledger_finality` DDL; `ux_idem` DDL + `api/08 §2–4`; `domains/19 §5` + questionnaire §4.3 + Flow 12 comment + `security/03` permission list; `domains/23 §3` allow-list). 4. Cross-recommendation check: AVAILABLE-based reversal delays obligation posting but never violates oldest-first (posting still happens inside credit closures); tenant-scoped finality index does not weaken exactly-once within a tenant; ledger `operation_reference` does not conflict with `ck_finality_refs`; emergency freeze path reuses Flow 13 and the three exits — no fourth exit is created. 5. All money movement enumerated in §F.2; two undefined movements identified (post-payout failure; FAILED_PROVIDER cash). 6. External calls: all journaled with persisted keys; stale IN_FLIGHT is the one retry-safety gap. 7. Financial mutations: all under account lock except the documented conservative releases; reversal guard basis is the one concurrency-safety gap. 8. Tenant-scoped resources: all isolated except the finality index. 9. Privileged operations: all audited (in-commit), MFA-stepped; top-up dual-control is a policy recommendation. 10. Asynchronous jobs: all idempotent by CAS/Kind-2 — except staff ledger ops (Kind-1 only).

---

```text
IMPLEMENTATION READINESS

Status:
READY WITH BLOCKERS

P0 blockers remaining:
6   (BLOCKER-001 process; P0-001 … P0-005 financial)

P1 issues:
10  (P1-001 … P1-010)

Unresolved business decisions:
32  (19 pre-existing in 98-OPEN-DECISION-REGISTER, all with interim defaults; 13 new: DEC-001 … DEC-013)

Documentation contradictions:
14  (CON-001 … CON-014; 5 are P0-class, 4 P1, 2 P2, 3 P3)

Safe to begin foundation development:
YES  — E0 Foundation/CI lint, E1 Tenancy/TenantContext, E2 Identity/IAM/dual-approval, and E5 provider
       abstraction/journal/inbox are unaffected by the P0s, provided E5's idempotency_records DDL and
       provider_capabilities columns are built to the corrected designs (P0-003, P1-006) rather than
       the current database/02 §5.11 and database/08 §3 text.

Safe to begin ledger development:
NO   — P0-001 (reversal guard basis), P0-002 (finality index scope / reference generation) and P0-003
       (permanent dedup for staff ops, idempotency scope) all change the ledger table, the posting
       guards, and the idempotency machinery that E3 builds. Building E3 as documented would ship a
       ledger that can wedge after a provider credit and can double-post top-ups. BLOCKER-001 must
       also be resolved because the ledger invariants cite Spec §46 verbatim.

Safe to begin deposit development:
NO   — depends on the ledger fixes above, plus P1-001 (stale IN_FLIGHT recovery), P1-004 (FAILED_PROVIDER
       reachability/disposition) and P1-005 (callback content guard), which shape Phase C and the
       recovery worker.

Safe to begin withdrawal development:
NO   — P0-004 (hold lifetime + post-payout exception state) and P0-005 (emergency freeze rule) change the
       state machine itself; P1-002 (disposition sweep), P1-003 (inactivity SLAs / staff reassign) and
       P1-007 (routing retry window) change the transition catalog.

Safe to begin production deployment:
NO   — all of the above, plus the 18 "VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION" items, the business
       gates in business/96 (regulatory opinion B-1, AML program B-2, agreements B-4 carrying D-50.1.1/1.2
       loss ownership), and the pre-production checklist in implementation/06.
```
