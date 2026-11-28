---
doc_id: security/03
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.3.0
---

# SECURITY 03 — IAM / RBAC SECURITY
## Permission model, catalog, dangerous actions, dual control, MFA step-up, caches

**Classification:** NORMATIVE. Normative owner of: the permission resolution model, the permission catalog and dangerous-permission set, dual-control workflow rules, and MFA step-up policy. Authentication mechanics: `backend/08`. Tables: `database/02 §4.2, §5.13`. Policy wiring: `backend/03 §6`.
**Source requirements:** Spec §5 (all), §16.11, §16.18, §12.13, §16.15, §22.3, §37.1–37.2; V4 grant-boundary/deny-wins model.
**Catalog note:** permission strings below realize Spec §5.4's groups with normalized spelling already used across this library (`agents.topup_balance`, etc.); the Batch-16 consistency audit verifies every string verbatim against Spec §5.4 and reconciles any spelling drift — strings are constants in Kernel, so a rename is a one-site change.

---

## 1. Purpose

Make every action's authorization answerable by one deterministic question — "does the effective permission set contain X, and does the action class demand step-up or a second person?" — with no ambient authority, no tenant self-escalation beyond the SaaS-granted boundary, and full auditability of who could do what and why.

## 2. The model (normative)

```text
Layer 0  Platform grant boundary (SaaS-controlled ceiling per tenant):
         the set of permissions a tenant may grant AT ALL. Absent = ungrantable.
Layer 1  Tenant roles: named permission bundles within the boundary.
Layer 2  User role assignments (multiple roles union).
Layer 3  User overrides: explicit ALLOW or DENY per permission.
Resolution:  effective = ((union of role grants) ∪ ALLOW overrides) ∖ DENY overrides,
             then ∩ grant boundary.
DENY ALWAYS WINS over any grant. Boundary always wins over everything tenant-side.
Deny-by-default: anything not explicitly granted is denied.
```

Separate realms: SaaS permissions (SaaS users only; includes SaaSContext capabilities, `backend/07 §8`) never mix with tenant permissions; agents hold no staff permissions — agent capability is assignment/lifecycle-derived plus the explicit agent grants for manual deposits, funding requests and parent transfers (§7 and §14) below.

## 3. Permission catalog

Grouped; **bold = dangerous class** (§5). Tenant-side unless marked (SaaS). *Note (CHG-0005): group names below are documentation shorthand; the canonical seed strings, their assignment to the default templates, and the completed extension register are owned by `security/13 §4/§7` — the seed uses only those strings.*

- **Agents:** `agents.view`, `agents.create`, `agents.edit`, `agents.activate`, `agents.suspend`, **`agents.block`**, **`agents.risk_freeze`**, **`agents.release_risk_freeze`**, **`agents.topup_balance`**, **`agents.deduct_balance`**, `agents.limits.override`, `agents.reparent`
- **Agent payment accounts:** `agent_payment_accounts.view`, `agent_payment_accounts.add/.edit/.remove/.activate/.deactivate`, **`agent_payment_accounts.approve`**
- **Deposits:** `deposits.view`, `deposits.view_player_details`/`deposits.view_payment_proof` (unmasked refs/proofs), **`deposits.resolve_on_behalf_confirm`** (dual), **`deposits.resolve_on_behalf_pnf`**
- **Manual deposits:** `manual_deposits.view`; agent grant **`manual_deposits.create`**
- **Withdrawals:** `withdrawals.view`, `withdrawals.view_sensitive` (unmasked destination), **`withdrawals.cancel`**, **`withdrawals.reassign`**, **`withdrawals.freeze`**, **`withdrawals.resolve_frozen_paid`** (dual), **`withdrawals.resolve_frozen_unpaid_redirect`** (dual), **`withdrawals.resolve_frozen_unpaid_cancel`** (dual), **`withdrawals.resolve_post_payout_exception`** (dual — both Flow 24 exits, `backend/04 §29A`)
- **Reasons:** `withdrawal_reasons.view`, `withdrawal_reasons.create`, `withdrawal_reasons.edit`, `withdrawal_reasons.activate_deactivate`, `withdrawal_reasons.reorder`, **`withdrawal_reasons.configure_action`**, **`withdrawal_reasons.configure_performance_impact`**
- **Float/ledger:** `agents.view_balance`, `agents.view_ledger`, **`ledger.adjust`**, **`ledger.reverse`**, **`ledger.create_pending_reversal`**, `ledger.export`
- **Commission:** `commission.view`, **`commission.post`**
- **Routing/presence/ranking:** `routing.view`, **the `routing.configure_*` strings (`security/13 §7`)**, `presence.view`, `presence.configure`, `ranking.view`, `ranking.run_now`, **`ranking.override_agent` / `ranking.remove_override`**
- **Fraud:** `fraud.rules.view`, `fraud.rules.edit` / `fraud.thresholds.edit`, `fraud.flag_agent` / `fraud.flag_transaction`
- **Reports/audit/support:** `reports.<id>.view`, **`reports.<id>.export`**, `audit.view_<category>`, `support_lookup.view`, `support_lookup.view_sensitive`
- **Notifications/Telegram:** `notifications.configure`, `telegram.edit_bot` (+ the `telegram.*` set)
- **Org:** **`roles.manage`**, **`users.manage`**, **`users.manage_overrides`**
- **Emergency:** **`emergency.activate`**, **`emergency.deactivate`**
- **Features (CHG-0005):** **`settings.features.edit`** (dangerous for money-adjacent keys → MFA; `domains/28 §6`)
- **Funding requests (CHG-0005, `domains/29`):** `funding_requests.view`, `funding_requests.review`, **`funding_requests.approve`** (dangerous, MFA; approval implies the money-moving `agents.topup_balance`/`agents.deduct_balance` capability for that request only); agent-side `funding_requests.create` via the feature allowance
- **Float control (CHG-0005, `domains/26 §7`):** `reports.float_control.view`, **`reports.float_control.export`**
- **SaaS realm:** tenant lifecycle (`saas.tenants.*`), **`saas.iframe.configure`**, **`saas.providers.configure`**, **`saas.capabilities.configure`**, `saas.methods.catalog`, **`saas.protected_reasons.manage`**, **`saas.grant_boundaries.manage`**, **`saas.feature_boundaries.manage`** (CHG-0005, `domains/28 §6`), `saas.health.view`, cross-tenant capabilities (`cross_tenant.fraud_analytics`, `cross_tenant.health`, …), **`saas.emergency.platform`**, **`saas.impersonate`** (time-bounded, audited)

Catalog rows live in `permissions` with realm + dangerous flag; UI renders from the table (no hardcoded lists).

## 4. Self-escalation protections (normative)

1. `roles.manage`/`users.manage` cannot grant a permission outside the tenant's boundary (resolution ∩ boundary makes it inert even if written; UI blocks it earlier).
2. A user cannot edit their own overrides or their own role assignments (`users.manage_overrides` excludes self; enforced in Policy + handler guard).
3. Boundary edits are SaaS-only (**`saas.grant_boundaries.manage`**) and audited with before/after.
4. Dual-control actions reject approver = initiator structurally (`database/02 §5.13` CHECK).
5. Role/override changes emit security-audit events; a change touching dangerous permissions is itself dangerous-classed (MFA step-up).

## 5. Dangerous-permission regime

Dangerous actions (bold above; realization of Spec §5.6) require **MFA step-up**: a fresh second-factor verification within a short window (default 5 min, config) bound to the session; the step-up event is recorded (`mfa_reauth_events`) and referenced by the action's audit row. Step-up UX replays the original intent with the same idempotency key (`api/09 MFA_REAUTH_REQUIRED`). Dangerous actions marked *(dual)* additionally require the maker/checker workflow (§6). Every dangerous execution emits a security event; per-actor dangerous-action rates feed staff-risk analytics (Spec §22.3).

## 6. Dual control (maker/checker)

Mechanism: `dual_approval_requests` (`database/02 §5.13`) — initiator creates PENDING with exact `payload_hash`; a *different* holder of the same permission approves; the executing transaction validates APPROVED + hash match and marks EXECUTED in-commit (one approval = one execution). Expiry on PENDING (config, default 24h). Mandatory-dual core: FROZEN_FOR_REVIEW exits (Flows 14–16), confirm-type resolve-on-behalf and post-payout exception verdicts. Release 2.0 extensions are fully catalogued in §14/§14.1 and `security/13 §12`: debt policy/write-off/external-recovery, transfer correction, manual statement replacement and conditional risk-recipient policy approval. Config-optional dual: large top-up/deduction/adjustment/reversal above the ODR §50.9 threshold; PendingReversal creation if the owner opts in (`domains/06 §9`). Both approvers' identities, evidence refs, and reason are immutable audit facts.

## 7. Agent-side authorization

Agents authenticate via `backend/08`; capability = (lifecycle status per disposition matrix) × (assignment binding) × (explicit grants: `manual_deposits.create`, `funding_requests.create`, `agent_float.transfer_to_child`). No role editor exists for agents; sub-agents inherit nothing implicitly (hierarchy is reporting structure, not permission structure — `domains/03`).

## 8. Permission caches & invalidation

Effective sets cached per user (tenant-prefixed Redis, TTL minutes) purely for latency; **cache is never authority** (H10, `backend/05 §8`): dangerous actions and dual-control validation resolve from PostgreSQL directly. Invalidation events on any role/override/boundary change (targeted purge + version bump); Policies read through one resolver so the bypass-for-dangerous rule is centralized.

## 9. Authorization testing matrix (binding)

For every endpoint: (a) permission present ⇒ allow; (b) absent ⇒ 403 `FORBIDDEN`; (c) DENY override beats role grant; (d) boundary excision beats tenant grant; (e) dangerous ⇒ step-up demanded/expired paths; (f) dual ⇒ single-approver, self-approver, hash-drift, expired-request rejections; (g) self-escalation attempts per §4. Generated from the catalog table so new permissions can't ship untested (`qa/09` harness).

## 10. Observability

Security events: grants/denies on dangerous ops, step-up failures, dual rejections, boundary edits, self-escalation attempts (S-class per `api/09`). Metrics: dangerous-action rates per actor, resolver latency, cache hit rate, invalidation lag.

## 11. Edge cases / failure modes

Boundary tightened while sessions live ⇒ next resolution excises (cache invalidated on boundary edit); in-flight dual PENDING for a now-excised permission ⇒ execution-time validation fails closed. Resolver/Redis outage ⇒ resolve from PostgreSQL (slower, correct); never fail-open. Deleted role with live assignments ⇒ soft-deactivate only (config-soft-delete rule, `database/02 §3.8`).

## 12. Tests / acceptance criteria

§9 matrix green; catalog table ↔ Kernel constants ↔ spec §5.4 tri-parity (Batch-16 audit item); dual-control property: EXECUTED count ≤ APPROVED count per request id (exactly-once execution). Acceptance: no route lacks a Policy binding (architecture test), no dangerous route lacks the step-up middleware (route-metadata scan).

## 13. Dependencies / implementation notes

`backend/03 §6`, `backend/08`, `database/02 §4.2/§5.13`, `qa/09`. Resolver + catalog seed ship in Foundation (before any protected feature).

## 14. Canonical 2.0 permission extensions (CHG-0007)

| Permission | Realm | Dangerous / approval | Scope |
|---|---|---|---|
| `debt_writeoffs.view` | tenant staff | read, masked | tenant cases/policy metadata/recovery evidence subject to file permission |
| `debt_writeoffs.propose` | tenant staff | MFA | create/evidence/submit or withdraw own proposal; submit also requires approval permission when acting as first approver |
| `debt_writeoffs.approve` | tenant staff | MFA + mandatory distinct second approver | write-off execution; no balance or lifecycle permission implied |
| `debt_writeoffs.policy.manage` | tenant staff | MFA + mandatory distinct second approver | versioned policy approval/retirement; cannot establish another entity's contractual liability without its recorded approval evidence |
| `debt_writeoffs.record_recovery` | tenant staff | MFA + mandatory distinct second approver | evidence-backed full external receipt after write-off under approved recovery policy; no float effect |
| `agent_float.transfer_to_child` | agent | MFA + explicit allowance; normal execution single actor | eligible direct child only, feature/policy guards; no staff impersonation of agent initiation |
| `float_transfers.view` | tenant staff | read, masked | tenant transfer history; no mutation implied |
| `float_transfers.correct` | tenant staff | MFA + mandatory distinct second approver | full linked corrective transfer only (`domains/31`); no arbitrary reverse transfer |
| `saas.business_metrics.view` | SaaS | audited read | operational business dashboard; also requires `cross_tenant.health` |
| `saas.commercial_metrics.view` | SaaS | audited read | commercial dashboard; also requires `cross_tenant.business_metrics` |
| `cross_tenant.business_metrics` | SaaS capability | audited read | scoped aggregated commercial measures from approved source; no tenant ledger mutation |

Template grants are owned by `security/13`. Existing dangerous and dual controls remain required; feature activation never supplies a missing permission. Case rejection is permitted to its proposer (own) or approval holder under the owner state machine; policy revocation cannot alter historical approval evidence. Agents may read their own transfer-party statements even if allowance is revoked. New feature activation requires policy completeness, appropriate coverage and MFA; unrelated tenants are not blocked at onboarding for a disabled optional feature.

Commercial third-party loss assignment is not an administrative shortcut: a tenant policy naming LalaPay/OTHER is non-executable until authority from that party is represented in immutable policy evidence. SaaS read capabilities and tenant-role grants never substitute for this evidence.

### 14.1 Statement correction and transfer-policy approval

`reports.statements.correct` is a tenant-staff dangerous permission, mandatory independent dual approval with evidence, limited to requesting a versioned replacement of a known statement from corrected authoritative source records. It cannot edit arbitrary canonical rows or move money. Automatic provider-finality corrections are service-authored from proven source changes and emit auditable notices.

Transfer policy versions use `settings.features.edit` with MFA. Enabling `transfer_allow_risk_frozen_recipient` additionally requires mandatory distinct approval action `TRANSFER_POLICY_APPROVE`; the checker must also hold `agents.risk_freeze` (risk authority), so an ADM cannot independently authorize the risk exception. Execution still requires the domain's source/recipient/preview guards. Normal policy editing does not grant the agent allowance.
