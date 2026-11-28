# LIBRARY ADDENDA — release 1.5.0 (CHG-0005)
## Exact insertions for the existing owner documents so the new documents integrate under the ownership rules

Apply each snippet to the named document; bump per `implementation/08 §4` (class in brackets). New documents in this batch: `security/13`, `domains/24`, `backend/11`, `infrastructure/12`, `implementation/08`, `CHANGELOG.md`, `domains/25`, `domains/26`, `domains/27`, `domains/28`; replaced: `domains/23` (1.2.0).

---

## 1. `00-README-DOCUMENTATION-INDEX.md` [MINOR]

**§2 tree:** add `security/13`, `domains/24–28`, `backend/11`, `infrastructure/12`, `implementation/08`, root `CHANGELOG.md`.

**§3 ownership registry — new rows:**

| Rule / concept | Normative owner | Spec anchor |
|---|---|---|
| Default role-template ↔ permission matrix, SoD rules, dual-holder activation gate, extension-register completion | `security/13-DEFAULT-ROLE-TEMPLATES.md` | Spec §5.2, §5.4–5.6 |
| Limit catalog semantics, window boundary (tenant-local day — DEC-017), consumption/release, cap serialization, player caps | `domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md` | Spec §20, §20.1 |
| Currency scale catalog, `Money` value object, rounding (HALF_UP once), wire exactness, adapter scale fidelity | `backend/11-MONEY-SCALE-AND-ROUNDING.md` | Spec §4.2, §30.10 |
| Launch/M12 scale envelopes and p99 budgets (DEC-013) | `infrastructure/12-SCALE-TARGETS.md` | Spec §48.5 |
| Document front-matter, bump rules, manifest, review quorum | `implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md` | — |
| Provider-initiated credit reversals and hold revocations (events, case model, dispositions) | `domains/25-…` | errata 6 |
| Tenant float control identity, closing statement, control projection | `domains/26-…` | Spec §23.2, §34.4 |
| Player-initiated withdrawal cancel (feature) | `domains/27-…` | errata 8 |
| Feature catalog, toggle resolution model, entry-gating semantics | `domains/28-TENANT-FEATURE-TOGGLES.md` | Spec §5.5 pattern, §15.1 |
| Emergency scopes incl. agent / threshold / rail | `domains/23` (1.2.0) | Spec §21 |

**§7 glossary additions:** withdrawal reason protected set gains `PLAYER_CANCELLED_SYSTEM` (CANCEL), `PROVIDER_HOLD_REVOKED_SYSTEM` (CANCEL); freeze causes: `AGENT_BLOCKED, AGENT_RISK_FROZEN, STAFF, EMERGENCY, HOLD_HORIZON, PROVIDER_HOLD_REVOKED`; deposit attribute `provider_reversal_status ∈ {NONE, REPORTED, RESOLVED_AGENT_RECREDITED, RESOLVED_NO_RECREDIT}`; feature keys per `domains/28 §3`. **§6 glossary:** *Feature toggle* — a tenant configuration choice within a SaaS boundary; entry-gating only; never mutates flight. *cap_day* — the tenant-local calendar date snapshotted on a request at its consumption moment.

**§9 tracker:** row `17 | gap batch A/B + toggle framework (this changelog 1.5.0) | ✅`. Document count: 122 + 11 engineering (incl. errata already counted) — recompute from the manifest.

**Header:** `Library release: 1.5.0`.

## 2. `97-CONSISTENCY-MATRIX.md` [MINOR] — new rows

| # | Requirement | FE | BE | DB | API | SEC | TEST | OBS |
|---|---|---|---|---|---|---|---|---|
| M23 | Daily caps use tenant-local calendar day; decided under account lock; `cap_day` snapshotted (`domains/24 §4–6`) | resets-at copy (`frontend/02/05`) | Flows 1/4/5/8 guards | `cap_day` cols + R17–R19 | `LIMIT_EXCEEDED`/`CAP_EXCEEDED` window fields | — | boundary + race matrix | boundary-adjacent activity |
| M24 | One `Money` VO; HALF_UP once; exact-scale wire (`backend/11`) | no client arithmetic (`frontend/08`) | Kernel/Shared | `currencies`; NUMERIC scale gate | OpenAPI pattern | — | property + lint | scale rejections |
| M25 | Role templates + SoD + dual-holder activation gate (`security/13`) | template editor diff (`frontend/03`) | resolver | `roles.is_template` | — | `SOD_CONFLICT` S-event | seed↔matrix parity; gate tests | coverage alert |
| M26 | Feature OFF = entry-gated, flight continues, permissions inert (`domains/28 §5`) | render from effective-feature projection | single `FeatureGate` | `tenant_features` + history | `FEATURE_DISABLED` uniform | boundary SaaS-only | generated OFF/ON/dependency matrix | rejection spikes |
| M27 | Player cancel only at PLAYER_BALANCE_HELD/AGENT_ASSIGNED via Flow 10 (`domains/27 §3`) | `cancellable` field | CAS window | reason snapshot actor PLAYER | `POST …/withdrawals/cancel` | session lineage | R30–R34 | cancel rate |
| M28 | Provider reversal/revocation events never write the ledger automatically (`domains/25`) | case workbench | case + dual verdict | `provider_reversal_*` cols | inbox classes | INV-020 | zero-auto-write assertion | reversal rates |
| M29 | Emergency agent-stop is exclusion, not lifecycle; threshold at creation only; rail platform-only (`domains/23 §3.1–3.3`) | banners | `emergency_stopped` gate | `emergency_controls` rows | `SERVICE_UNAVAILABLE` class | dual on rail/platform | agent-scope in-flight fixture | forgotten-brake alarms |
| M30 | Tenant control identity = Σ balances; projection drift is P1 (`domains/26 §3/§6`) | float-control screen | projector | `rpt_tenant_float_control_daily` | export | `reports.float_control.*` | identity property | drift = 0 |

## 3. `98-OPEN-DECISION-REGISTER.md` [MINOR] — §9 new rows

| ID | Question | Interim default in force | Status |
|---|---|---|---|
| DEC-016 | Role-template matrix sign-off | `security/13 §4` matrix; SUP holds `withdrawals.cancel`; FIN+RSK share dual permissions | OPEN (interim applied) |
| DEC-017 | "Daily" window rule | tenant-local calendar day; hourly/velocity rolling (`domains/24 §4`) | OPEN (interim applied) |
| DEC-018 | Money rounding/wire policy | HALF_UP once; exact-scale wire (`backend/11`) | RESOLVED (technical) |
| DEC-019 | Player cancel: SaaS default + daily cap | ON; 3/day (`domains/27`) | OPEN (interim applied) |
| DEC-020 | Loss ownership for provider-initiated deposit reversals | tenant bears unless agent complicit (`domains/25 §4.4`); re-credit always dual | OPEN |
| DEC-021 | Feature-key SaaS defaults and boundary policy | `domains/28 §3` defaults; all keys enableable for pilot tenants | OPEN (interim applied) |
| DEC-010 | Tenant control totals | **RESOLVED (technical)** — projection per `domains/26`; no double-entry | RESOLVED |
| DEC-013 | Scale targets | interim envelopes in `infrastructure/12 §3–§4` | OPEN (interim applied) |

## 4. `spec/ERRATA-V4.4.md` [MINOR] — new entries

6. **Provider-initiated reversals/hold revocations (no spec text)** → `domains/25`: typed inbox events, deposit reversal case model (deposit stays CONFIRMED; re-credit only via dual-controlled Flow 21), withdrawal dispositions by state (revocation event = release-finality artifact; PROCESSING freezes; PAYOUT_CLAIMED+ ⇒ Flow 24). *Addition.*
7. **§20 "daily" limits** → tenant-local calendar day boundary, `cap_day` snapshot, consumption/release table (`domains/24`). *Addition; amends the library's `database/01 §10` "tenant timezone is rendering only" to "…except cap windows (`domains/24 §4`)".*
8. **§16 (no player-initiated cancel)** → `player_withdrawal_cancel` feature (`domains/27`), legal only at PLAYER_BALANCE_HELD/AGENT_ASSIGNED, protected reason `PLAYER_CANCELLED_SYSTEM`. *Addition.*
9. **§21 scopes** → agent / threshold / rail scopes realized (`domains/23 §3.1–3.3`); agent-stop is exclusion not lifecycle. *Spec-conformant completion.*
10. **§5.2 templates** → concrete matrix (`security/13`); `security/03` shorthand resolved to §5.4 strings plus a registered extension set. *Addition.*
11. **Feature toggles** → unified catalog/model (`domains/28`), retrofitting §15.1's enablement chain and D-50.6 without behavior change. *Addition.*

## 5. `database/02` [MINOR] + sub-owners

- **§3.1:** `currencies` catalog referenced by `tenants.operating_currency` (`backend/11 §3.1`).
- **§5.5 / §5.6 / §5.7:** `cap_day DATE NOT NULL` (EXPAND with app-computed default; `domains/24 §4.3`); `provider_reversal_status TEXT NOT NULL DEFAULT 'NONE' CHECK (...)`, `provider_reversal_event_ref TEXT`, `provider_reversal_case_id BIGINT`, `provider_reversal_reported_at TIMESTAMPTZ` on `deposit_requests` and `manual_deposits` (`domains/25 §4.1`).
- **§5.15 (new):** feature tables per `domains/28 §7`. **§6 tenant_settings:** `player_withdrawal_cancels_per_day INTEGER` (default 3). **§6 config group:** `emergency_controls` rows gain `scope_kind CHECK ('DIRECTION','METHOD','RAIL','INTEGRATION','AGENT','THRESHOLD','TENANT','PLATFORM')`, `agent_id`, `block_above`/`block_below NUMERIC(18,2)`.
- **§10.1:** add rows for `ux_idem` (already), `tenant_features` PK, `feature_catalog` CHECK; **§10.2:** cap serialization on account lock (`domains/24 §6`), player advisory lock.
- `database/10 §4`: R17 `deposit_assignments (tenant_id, agent_id, cap_day)`, R18 `withdrawal_assignments (tenant_id, agent_id, cap_day)` (via parent join column), R19 `manual_deposits (tenant_id, agent_id, cap_day)`, R20 `tenant_features (tenant_id) WHERE enabled`.
- `database/11 §4.3` additive-only list: `tenant_features_history`.
- `database/01 §10`: amend "tenant timezone is a rendering concern only" → "…only, **except** cap windows, which are decided in tenant-local calendar days (`domains/24 §4`)".

## 6. Flow and domain owners

- `backend/04` [MINOR]: Flow 8 note — "no float math; the account lock is held for cap serialization when agent-level caps are configured (`domains/24 §6`)"; Flow 4 — daily-amount headroom re-check for the upward delta (`LIMIT_EXCEEDED`, no provider call); Flows 17/18 — `operation_reference` mandatory (already); Flow 21 — `RESOLVED_AGENT_RECREDITED` path is dual regardless of D-50.9 (`domains/25 §4.3`); §30.1 — Flow 10 player actor predicate; confirmation that `domains/25/27` add **no new flow**.
- `domains/10` [MINOR]: §5 note — player cancel transition (`PLAYER_BALANCE_HELD|AGENT_ASSIGNED → CANCEL_PENDING`, actor PLAYER, feature-gated); §6.5 actor list gains "player (feature `player_withdrawal_cancel`, `domains/27`)"; §8.1 freeze causes registry (`AGENT_BLOCKED, AGENT_RISK_FROZEN, STAFF, EMERGENCY, HOLD_HORIZON, PROVIDER_HOLD_REVOKED`); §12 pointer to `domains/25 §5`.
- `domains/11 §7` [MINOR]: `PLAYER_CANCELLED_SYSTEM` (CANCEL, PLAYER_DETAILS, NONE, player-via-feature only) and `PROVIDER_HOLD_REVOKED_SYSTEM` (CANCEL, SYSTEM, NONE, system only).
- `domains/12` [MINOR]: `emergency_stopped` hard gate (both directions); cap checks cite `domains/24 §6` (account lock held in Flow 8 when caps configured).
- `domains/19 §5` [MINOR]: `emits_credit_reversal_events`, `emits_hold_revocation_events`, `reversal_reference_model`; §9 item 8 per `backend/11 §7`. `database/08 §3` mirrors.
- `domains/17 §3` [MINOR]: events `tenant.feature_changed`, `deposit.provider_reversal_reported`, `withdrawal.cancelled` gains `cancel_origin`.
- `domains/09 §3` [PATCH]: "the allowance chain is Layer 3 of `domains/28 §4`; behavior unchanged".
- `domains/07 §5.4`, `api/07 §7`, `domains/16`, `domains/10 §6.6` [PATCH]: "toggle: `domains/28 §3` key …".
- `domains/15` [MINOR]: signal families — player cancel velocity, reversal rates/concentration, boundary-adjacent cap activity, proof reuse (for `domains/29` later).
- `domains/20` [MINOR]: report families "Provider reversals", "Float control"; `domains/24` window basis for daily reports.
- `domains/13 §3` [PATCH]: derived state input `emergency_stopped`.

## 7. API and security owners

- `api/01 §2` [PATCH]: scale/exactness deferred to `backend/11 §6`. OpenAPI `Money.amount` pattern → `^\d{1,16}(\.\d{1,4})?$` + per-currency exactness note.
- `api/06 §3` [MINOR]: `POST /checkout/v1/withdrawals/cancel`; projection field `cancellable`. `api/07 §2` [MINOR]: inbox classes `player_credit.reversed`, `withdrawal_hold.revoked`; §7 envelope `cancel_origin`. OpenAPI: `withdrawal.cancelled` payload `cancel_origin` enum; `InboundCallback.event_type` examples.
- `api/09` [MINOR]: `SOD_CONFLICT` (S, informational — `security/13 §5`); `LIMIT_EXCEEDED`/`CAP_EXCEEDED` payload fields `limit_key, bound, window_kind, window_ends_at` (`domains/24 §9`).
- `security/03` [PATCH]: §3 header note — "assignment to templates and the canonical-string register: `security/13`"; register `settings.features.edit` (dangerous for money-adjacent keys), `saas.feature_boundaries.manage`, `reports.float_control.view|export`.
- `security/05` [MINOR]: attack rows A18 (player cancel storms/races), A19 (forged provider reversal), A20 (agent-stop bypass), A21 (cap boundary gaming), each with the two-layer stacks from the owner documents' Adversarial sections.
- `security/06 §3` [PATCH]: iframe cancel endpoint under the iframe profile with its own per-session ceiling (5/hour).

## 8. QA, operations, external

- `qa/04` [MINOR]: player-cancel window matrix; revocation state table; emergency agent/threshold/rail fixtures. `qa/05`: `domains/26` identity property; `backend/11` properties. `qa/06`: R29 (player caps), R30–R34 (`domains/27`), R7/R13-pattern rows for `domains/25`. `qa/07`: feature-boundary excision isolation; feed-oracle tests reserved for item 11. `qa/09`: template parity; SoD detection; `FEATURE_DISABLED` uniformity. `qa/10`: player-cancel E2E incl. loser-of-race copy; toggle-mid-flight journeys. `qa/11`: parameterized from `infrastructure/12`.
- `operations/03 §2` [MINOR]: rows — tenant control totals (nightly, M1 on drift), feature coverage (boundary ⊇ enabled; effective-vs-enabled divergence), dual-holder coverage (`security/13 §6`), cap-window anomalies (M5). `operations/04` template: reversal-case handling steps; `operations/09`: `PROVIDER_HOLD_REVOKED` freeze cause.
- `docs-external` (regenerate from owners, same batch): `02-INTEGRATION-GUIDE` §5 (player cancel visible as `cancel_origin: PLAYER`; reversal/revocation event contract if the provider emits them), `04-QUESTIONNAIRE` (reversal/revocation emission questions — §5.x), `13-IFRAME-EMBEDDING-REFERENCE` (no change — `checkout.state` covers `cancelled`), `08-BACKOFFICE-USER-GUIDE` (feature toggles screen, float control screen, emergency scopes), `10-AGENT-HANDBOOK` (what an agent sees when stopped; player cancels are not penalties).

## 9. `99` [MINOR] — §10 addendum skeleton

Batch record; mechanical checks re-run (state strings unchanged; reasons +2; causes +2; entry types 10; error codes +1 `SOD_CONFLICT`; permission strings vs `security/13 §7`; feature keys vs `domains/28 §3`; ODR labels vs `98 §9`); anti-duplication grep (no restated lock order/state lists in the new documents — each cites); count and manifest.
