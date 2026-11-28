# Source guide — backend/02

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/backend/02-LARAVEL-MODULE-STRUCTURE.md](../baseline-2.1.0/docs-engineering/backend/02-LARAVEL-MODULE-STRUCTURE.md). SHA-256: `de44e99b1edb71ea9aea5cd381bcf78b5ef950f5d11a0cfa5d245f722be5b781`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.02](../../engineering/E00/E0.02/README.md), [E1.01](../../engineering/E01/E1.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC018-S001: Document preamble and metadata](#src018-s001)
- [SRC018-S002: BACKEND 02 — LARAVEL MODULE STRUCTURE](#src018-s002)
- [SRC018-S003: Concrete project layout realizing the modular monolith](#src018-s003)
- [SRC018-S004: 1. Purpose](#src018-s004)
- [SRC018-S005: 2. Top-level layout](#src018-s005)
- [SRC018-S006: 3. Per-module skeleton (worked example: Withdrawals)](#src018-s006)
- [SRC018-S007: 4. Naming & conventions](#src018-s007)
- [SRC018-S008: 5. Service provider responsibilities](#src018-s008)
- [SRC018-S009: 6. Guard/middleware stacks per surface](#src018-s009)
- [SRC018-S010: 7. Tests / acceptance criteria](#src018-s010)
- [SRC018-S011: 8. Dependencies / implementation notes](#src018-s011)
- [SRC018-S012: 11. Release 2.0 module placement](#src018-s012)

<a id="src018-s001"></a>

## SRC018-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: backend/02
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---


---

<a id="src018-s002"></a>

## SRC018-S002 — BACKEND 02 — LARAVEL MODULE STRUCTURE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# BACKEND 02 — LARAVEL MODULE STRUCTURE

---

<a id="src018-s003"></a>

## SRC018-S003 — Concrete project layout realizing the modular monolith

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Concrete project layout realizing the modular monolith

**Classification:** NORMATIVE for structure and naming; individual choices are justified inline (master prompt §9: explain every choice; deviate only with recorded rationale).
**Source requirements:** Spec §29.1, §29.12–29.15; `backend/01` module inventory.

---


---

<a id="src018-s004"></a>

## SRC018-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Fix the directory/package structure, routing surfaces, and naming so 30 modules land in predictable places and architecture tests can enforce boundaries mechanically.


---

<a id="src018-s005"></a>

## SRC018-S005 — 2. Top-level layout

Original source lines 22–65. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Top-level layout

```text
app/
  Kernel/                      # shared kernel (frozen-by-review, backend/01 §5.4)
    Money/                     # Money VO, Currency, decimal math
    Tenancy/                   # TenantContext, SaaSContext (backend/07)
    Correlation/               # CorrelationId, middleware, log processor
    Errors/                    # DomainException hierarchy ↔ api/09 catalog
    Events/                    # OutboxEventEnvelope, publishing contracts
    Financial/                 # FinancialTransaction machinery (backend/04 §36)
  Modules/
    <ModuleName>/              # one folder per backend/01 §4 module
      Http/                    #   Controllers/, Requests/, Resources/, Routes/
      Application/             #   Commands/, Queries/, Handlers/, DTOs/
      Domain/                  #   Models(pure)/, ValueObjects/, Events/, Rules/
      Infrastructure/          #   Eloquent/, Repositories/, Adapters/, Jobs/
      Providers/               #   <Module>ServiceProvider.php
  Support/                     # cross-cutting non-domain helpers (thin)

bootstrap/  config/  database/{migrations,factories,seeders}/  public/
resources/  storage/

routes/
  agent.php        # Agent Portal API        (auth:agent guard)
  backoffice.php   # Tenant Backoffice API   (auth:tenant_user)
  saas.php         # SaaS Admin API          (auth:saas_user)
  iframe.php       # Checkout-session API    (session-token guard)
  provider.php     # Public provider/PSP API (credential/signature guards)
  internal.php     # health, ops endpoints   (network-restricted)

tests/
  Unit/  Feature/  Integration/  Concurrency/  Property/
  Security/  Contract/  Architecture/
```

Choices explained:

- **`app/Modules/<Name>` over separate Composer packages:** packages add versioning ceremony without isolation benefits at V1 team size; architecture tests give the same boundary enforcement. Revisit only alongside any extraction rationale (`backend/01 §2`).
- **Module-local `Http/Routes/` files** registered by each ServiceProvider onto the six route surfaces: keeps endpoint ownership with modules while the six top-level files fix guard/middleware stacks in one place each.
- **Six route surfaces** (not one `api.php`): each has a distinct auth model, throttle profile, and tenant-derivation rule (`backend/07 §5`); mixing them is how BOLA/guard mistakes happen. Surface↔guard binding is an architecture test.
- **`Kernel/Financial`** hosts the one transaction machinery so Flows are configurations, not copies (`backend/04 §36`).
- **tests/Architecture** holds the deptrac-style rules from `backend/01 §5` + forbidden-pattern scans (`implementation/03`).


---

<a id="src018-s006"></a>

## SRC018-S006 — 3. Per-module skeleton (worked example: Withdrawals)

Original source lines 66–94. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Per-module skeleton (worked example: Withdrawals)

```text
app/Modules/Withdrawals/
  Http/
    Routes/agent.php             # POST /withdrawals/{ref}/claim-payout …
    Routes/backoffice.php        # freeze, exits, views
    Controllers/…                # thin: FormRequest → Command → Resource
    Requests/ClaimPayoutRequest.php   # validation + version fields presence
    Resources/WithdrawalResource.php  # status+assignment_version+resource_version
  Application/
    Commands/ClaimPayout.php     # DTO: withdrawalRef, payoutRef, assignmentVersion
    Handlers/ClaimPayoutHandler.php   # binds Flow 11 via Kernel\Financial
    Queries/AgentAssignedWithdrawals.php
    DTOs/…
  Domain/
    WithdrawalStatus.php         # enum-like VO mirroring database/02 §5.7 strings
    TransitionTable.php          # declarative §5 diagram (domains/10 §20)
    Events/WithdrawalPayoutClaimed.php
    Rules/UnpaidConfirmationRule.php
  Infrastructure/
    Eloquent/WithdrawalRequest.php    # $guarded=['*'], casts, no observers-with-writes
    Repositories/WithdrawalRepository.php
    Jobs/FreezeProcessingWithdrawalsForAgent.php   # outbox-fanout consumer
  Providers/WithdrawalsServiceProvider.php
```

Every module follows this shape; empty layers keep a `.gitkeep` + note rather than being omitted (predictability > minimalism).


---

<a id="src018-s007"></a>

## SRC018-S007 — 4. Naming & conventions

Original source lines 95–102. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Naming & conventions

- Commands imperative (`ClaimPayout`), Handlers `<Command>Handler`, Queries interrogative (`AgentAssignedWithdrawals`), Jobs verb-phrase (`PublishOutboxBatch`), Events past-tense (`WithdrawalPayoutClaimed`), outbox `event_type` strings dot-cased (`withdrawal.payout_claimed` — the §11A/frontend contract; single constant map shared with Realtime).
- Eloquent models live in Infrastructure and never leak past Application boundaries into Resources for financial payloads — Resources consume DTOs (prevents accidental attribute exposure; mass-assignment posture `$guarded=['*']` + explicit DTO mapping, Spec §37A.7).
- Status strings: one constants class per state machine mirroring the DB CHECK lists exactly; no inline literals (grep-able, TOLERATE-phase friendly).
- Config: module config files `config/modules/<name>.php`; `env()` only in config files (Spec/standards; lint-enforced).
- Migrations named per `database/11 §8` phase convention regardless of owning module (single global migrations dir — Laravel-native, ordering matters more than module locality).


---

<a id="src018-s008"></a>

## SRC018-S008 — 5. Service provider responsibilities

Original source lines 103–106. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Service provider responsibilities

Each module provider: binds interfaces→implementations, registers routes onto surfaces, registers policies, registers scheduled tasks (tagged with module + tenant-iteration strategy per `backend/05 §7`), registers outbox consumers. Providers contain no logic beyond wiring.


---

<a id="src018-s009"></a>

## SRC018-S009 — 6. Guard/middleware stacks per surface

Original source lines 107–119. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Guard/middleware stacks per surface

| Surface | Guard | Key middleware (order) |
|---|---|---|
| agent | `auth:agent` | correlation → tenant-from-agent (`backend/07`) → MFA-step-up gate → throttle:agent |
| backoffice | `auth:tenant_user` | correlation → tenant-from-user → permission gate → MFA-step-up → throttle:staff |
| saas | `auth:saas_user` | correlation → SaaS scope (no TenantContext by default) → permission gate → MFA |
| iframe | session token | correlation → tenant-from-session → session-state guard → throttle:iframe(strict) |
| provider | credential+signature | correlation → tenant-from-credential → timestamp/replay window → inbox dedup → throttle:provider |
| internal | network policy | correlation → ops auth |

Throttle profiles + rate limits: `security/06`; tenant-derivation rules: `backend/07 §5`.


---

<a id="src018-s010"></a>

## SRC018-S010 — 7. Tests / acceptance criteria

Original source lines 120–123. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Tests / acceptance criteria

Architecture suite asserts: module folder shape, surface↔guard bindings, no cross-module Eloquent imports, no `DB::` raw usage outside sanctioned repositories, no route registered outside module Routes files. Acceptance: a new module scaffold command (`artisan make:module`) generates this exact shape; drift fails CI.


---

<a id="src018-s011"></a>

## SRC018-S011 — 8. Dependencies / implementation notes

Original source lines 124–130. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies / implementation notes

Realizes `backend/01`; consumed by every feature epic. The scaffold command + architecture suite ship in Foundation. Frontend repo structure is separate (`frontend/01`); this document is backend-only.


**CHG-0005 additions to the module inventory:** `app/Modules/FeatureToggles` (the single `FeatureGate` resolver + catalog/boundary/tenant/allowance repositories, `domains/28`), `app/Modules/FundingRequests` (workflow rows + review/approval commands that *invoke* the FloatLedger Flow 17/18 closures — the module itself has no ledger write path, `domains/29 §12`), `app/Modules/ReconciliationFeed` (read-only finality-basis queries + statement generator, `api/02 §7–§8`), `app/Modules/FloatControl` (projector + closing statement, `domains/26`), `app/Modules/ProviderReversals` (inbox event processors + case model, `domains/25`); `Kernel/Shared/Money` is the only home of the `Money`/`Rate`/`Percent` value objects (`backend/11 §4`). Limits/caps (`domains/24`) live in `app/Modules/Limits` (resolution + window arithmetic invoked from the consuming closures, never a lock owner of its own).


---

<a id="src018-s012"></a>

## SRC018-S012 — 11. Release 2.0 module placement

Original source lines 131–133. Mapping: document-level fallback. Review queue: E0.02, E1.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Release 2.0 module placement

Add `AgentDebtWriteOffs` and `FloatTransfers` as feature orchestration modules using the same Http/Application/Domain/Infrastructure layout. Dependency edges are owned by `implementation/02`; all ledger append capability remains in FloatLedger. Reporting owns captures/artifact publication as evidence; it never modifies source money. The shared Kernel/Financial admission wrapper covers every report-affecting writer before domain locks. No new service boundary, database, or event-driven two-leg posting is introduced.
