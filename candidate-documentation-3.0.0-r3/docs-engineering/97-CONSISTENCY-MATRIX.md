---
doc_id: 97
doc_version: 2.2.0
status: NORMATIVE
changed_on: 2026-09-09
change_ref: CHG-0009
supersedes: 2.1.0
---

# 97 — CONSISTENCY MATRIX
## Core-requirement traceability: Spec → frontend → backend → database constraint → API → security control → test → observability

**Classification:** NORMATIVE traceability artifact (master prompt §53 — mandatory). Each row traces one load-bearing requirement across every layer. Cell values are document§section pointers; `—` means the layer is legitimately not involved. This matrix is maintenance-critical: any PR that moves an owner listed here updates the row in the same PR (checklist item, `implementation/04`).
**Row selection:** the master prompt's nine mandatory examples, plus the requirements the audit (`99`) identified as most-cited across the library. This is the *core* matrix, not an exhaustive requirement database — exhaustive per-invariant mapping lives in the rows' cited test docs (`qa/05 §Spec-46 mirror`).

---

## 1. Reading the matrix

**FE** = frontend behavior · **BE** = backend owner · **DB** = table/constraint that enforces or records · **API** = contract surface · **SEC** = security control · **TEST** = the suite that proves it · **OBS** = the signal that watches it in production.

## 2. Financial invariants

| # | Requirement (Spec) | FE | BE | DB | API | SEC | TEST | OBS |
|---|---|---|---|---|---|---|---|---|
| M1 | AVAILABLE float never negative; all consumption validated under account lock (§12.3, §38.5, §46.2) | display-only projections, `frontend/08` | `backend/04 §6` closed check list | `agent_float_accounts` CHECK ≥0 + `ledger balance_after` CHECK (`database/03 §3–4`) | `INSUFFICIENT_AVAILABLE_FLOAT` (`api/09 §3.2`) | `security/05` race controls | `qa/05` property AVAILABLE≥0; `qa/06` 100-routes race | negative-drift P1 from reconciliation (`database/03 §9`) |
| M2 | Exactly one ledger finality effect per transaction (§46.1.6–8) | — | Flows Phase-C single append (`backend/04`) | `ux_ledger_finality` partial unique (`database/03 §4`) | idempotent replay returns same result (`api/08`) | `security/05` double-post attacks | `qa/05` duplicate-finality injection | finality-unique-violation counter ≈0 (`database/03 §9`) |
| M3 | PendingReversal: one per original, full amount, oldest-first inside credit posting, RISK_FROZEN (§38.4, §46.5) | staff screens `frontend/03` | Flow 23 (`backend/04`); lifecycle `domains/06` | `ux_pending_per_original`, no partial representable (`database/03 §6`) | — internal | dangerous-permission on creation (`security/03`) | `qa/05` ordering/stop-at-first-unfit; `qa/06` credit race | OUTSTANDING count+age gauges (`operations/10`) |
| M4 | Provider timeout = AMBIGUOUS, never FAILED (§30.2, §40.7) | pending-state UX only (`frontend/02/05`) | taxonomy stickiness (`backend/10 §4.2`); journal (`domains/19`) | `provider_operations.status` AMBIGUOUS (`database/02 §5.9`, `database/08 §4`) | `PROVIDER_AMBIGUOUS` never surfaced raw (`api/09 §3.5`) | AP-1 merge-blocker (`backend/10 §9`) | `qa/06` timeout recovery; `qa/08` per-adapter | AMBIGUOUS age Health gauge (§36) |
| M5 | External reference permanent dedup across all four usages (§12.8, §16.5, §30.9) | duplicate-ID player error copy (`frontend/05`) | registry insert lock-position 4 (`backend/04 §5`) | `ux_external_ref` (`database/03 §7`) | `EXTERNAL_REFERENCE_ALREADY_USED` (`api/09`) | fraud signal on reuse (`domains/15`) | `qa/05` reuse matrix | registry rejection counters (`database/03 §9`) |

## 3. Deposit rules

| # | Requirement | FE | BE | DB | API | SEC | TEST | OBS |
|---|---|---|---|---|---|---|---|---|
| M6 | **Deposits never redirect once account displayed** (§12.5, §40.6) | no reassign affordance exists (`frontend/02/03`) | no redirect flow exists (`domains/07`) | `deposit_assignments.deposit_id` UNIQUE; no `revoked_at` column (`database/04 §4.1`) | no endpoint exists (`api/04/05`) | locked-decision spot-audit (`implementation/06 §3`) | `qa/04` invalid-transition matrix | — (structurally impossible) |
| M7 | Payment-account snapshot immutability; changes affect new requests only (§9.4–9.5, §12.5) | player sees snapshot (`frontend/05`) | snapshot in assignment commit (`backend/04` Flow 1) | append-only snapshots + version pinning (`database/04 §4.2`, `database/06 §7`) | — | trigger + grant protection (`database/03 §4.1` pattern) | account-switch race (`qa/06`) | snapshot-immutability sweep (`database/02 §10.2`) |
| M8 | Expiry boundary: exactly one winner, no penalty, exposure released (§12.6, §39.4–39.5) | expired UX + resume (`frontend/05`) | expiry worker + CAS (`domains/07`, `backend/06` CONTINUOUS class) | `ix_deposit_expiry` partial; CAS on status (`database/04 §6`) | `INVALID_STATE_TRANSITION` on late submit | — | expiry-vs-submit race (`qa/06`) | exposure hygiene sweep (§34.2) |
| M9 | Manual deposits structurally excluded from main KPIs (§15.5, §23.1) | separate report surfaces (`frontend/03`) | separate module (`domains/09`) | **separate table** (`database/02 §5.6`, `database/04 §5`) | separate endpoints (`api/04/05`) | allowance chain permissions (`security/03`) | structural-exclusion test (`qa` per `database/04 §12`) | manual-deposit fraud analytics (`domains/15`) |

## 4. Withdrawal rules

| # | Requirement | FE | BE | DB | API | SEC | TEST | OBS |
|---|---|---|---|---|---|---|---|---|
| M10 | **PAYOUT_CLAIMED: no cancel/redirect after claim** (§16.6, §40.4) | claim UX warns finality (`frontend/02`) | CAS excludes those transitions (`domains/10`) | payout-ref CHECK coupling (`database/02 §5.7`) | `INVALID_STATE_TRANSITION` | payout-reference registry (`security/05`) | `qa/04` invalid matrix; redirect-vs-claim race (`qa/06`) | claimed-age gauge |
| M11 | FROZEN_FOR_REVIEW: entry from PROCESSING+BLOCKED/RISK_FROZEN, three dual-controlled exits only (§16.15) | workbench with evidence capture (`frontend/03`) | freeze regime (`domains/10`); Flows 14–16 (`backend/04`) | `frozen_at` + partial index; `dual_approval_requests` distinct-approver CHECK (`database/02 §5.7/5.13`) | `DUAL_APPROVAL_REQUIRED` (`api/09`) | dual control + MFA (`security/03`) | every entry/exit in `qa/04`; approval replay (`qa` per `database/07 §13`) | frozen count+age (`operations/02/09`) |
| M12 | Assignment integrity: one unrevoked, pairwise-distinct assignees, version handshake (§16.19, §17.7, §46.5.5–6) | 409 auto-refresh UX (`frontend/06`) | CAS with assignment_version (`domains/10/12`) | `ux_one_unrevoked_assignment` + `ux_assignee_once` (`database/02 §5.8`) | `STALE_ASSIGNMENT_VERSION` (`api/09`) | stale-actor rejection (§39.15) | duplicate-claim + stale-version races (`qa/06`) | — |
| M13 | **Reason version handshake + permanent codes + snapshot-only ranking** (§16.17, §16.21, §47) | version-token reason picker (`frontend/02`) | handshake validation (`domains/11`) | `ux_withdrawal_reason_code` unconditional; `withdrawal_reason_snapshots` append-only (`database/02 §5.3`, `database/05 §6`) | `REASON_CONFIGURATION_CHANGED` 409 (`api/09`) | reason admin = dangerous permission (`security/03`) | 409 path + snapshot-only ranking tests (`database/05 §13`) | reason-change audit stream |
| M14 | Redirect exhaustion bounded; snapshotted max (§16.10, §16.13) | — | exhaustion policy (`domains/12`) | `redirect_count ≤ max_reassignments` CHECK (`database/02 §5.7`) | `ROUTING_EXHAUSTED` (`api/09 §3.5`) | — | exhaustion tests (`qa/04`) | exhausted-queue gauge |

## 5. Platform rules

| # | Requirement | FE | BE | DB | API | SEC | TEST | OBS |
|---|---|---|---|---|---|---|---|---|
| M15 | **TenantContext: missing context throws; never silently unscoped** (§29.13) | — | `backend/07` (owner) incl. jobs (`backend/05 §5.2`) | composite tenant FKs (`database/02 §3.3`) | tenant from credential only (`api/01`) | `security/04`; uniform-404 (§37A.21) | `qa/07` full suite | `MISSING_TENANT_CONTEXT` alarm code (`api/09 §3.6`) |
| M16 | Agent lifecycle: 5 statuses; fraud surfaces emit only BLOCKED/RISK_FROZEN; disposition matrix (§3.5–3.6) | status-aware UX (`frontend/02/03`) | transition API structural restriction (`domains/02`, `database/06 §3`) | status CHECK list (`database/02 §5.2`) | lifecycle endpoints (`api/05`) | transition permission matrix (`security/03`) | disposition-matrix tests (`database/06 §15`) | agents-by-status gauges |
| M17 | **Manual Refresh: authoritative reconciliation, never re-issues commands, rate-limited** (§11A.4) | `frontend/02 §refresh` + `frontend/06` (owners) | reconciliation query endpoints (`api/04`) | — reads only | refresh endpoints idempotent-by-nature (`api/04`) | rate class (`security/06`) | `qa/10` refresh E2E | refresh-rate metrics |
| M18 | **Realtime is never financial authority: invalidate-and-refetch, versioned envelopes, tenant/agent channel auth** (§11A.3, §11A.8) | `frontend/06/08` (consumption owners) | outbox-only emission (`backend/05 §3`); envelope (`domains/17` owner) | `outbox_messages` written in-commit (`database/02 §5.14`) | channel auth (`api/03`) | foreign-channel rejection (`domains/17`) | duplicate/out-of-order/reconnect tests (`qa/10`), channel-auth tests | outbox lag headline metric (`backend/05 §10`) |
| M19 | Idempotency: expiring response cache ≠ permanent finality dedup (§30.1, §30.9) | — | `api/08` (owner); `backend/04` usage | `idempotency_records` vs `provider_intents` (`database/02 §5.11`) | key semantics on all financial mutations (`api/08`) | `IDEMPOTENCY_PAYLOAD_MISMATCH` rejection | survival matrix (rotation × expiry × retry) (`database/08 §14`) | idem-conflict counters (§36) |
| M20 | Iframe: checkout session is sole financial-context authority; SaaS-only technical config (§6, §28.1) | session-driven UI only (`frontend/05`) | session guards (`domains/18`) | `checkout_sessions` authority row; config tables SaaS-write-only (`database/02 §5.12`, `database/08 §8`) | `api/06` surface | `security/07` full regime; per-tenant frame-ancestors (`infrastructure/03 §3.3`) | forged-postMessage/param-tamper matrix (`qa/10`) | session failure rates (§36) |
| M21 | Audit + state events written in the mutating commit; append-only; no tenant deletion (§35) | timeline UX (`frontend/03` support lookup) | lock position 6 (`backend/04 §5`); in-commit rule (`database/09 §3`) | grants + `forbid_mutation` triggers (`database/03 §4.1`, `database/09`) | — | no delete path any layer (`database/09 §11`) | double-fault + append-only tests (`database/09 §15`) | audit-write-failure P1 |
| M22 | Provider capabilities declared from evidence only; restrictive-combination gating (§26.4–26.9, §27.3) | — | gating (`domains/19` owner) | capability columns + certification-role-only writes (`database/08 §3/§16`) | certification pipeline (`api/02`) | Paydrom fence (`98 D-50.10`) | RECEIVED_ONLY-no-status gating test (`database/08 §14`); `qa/08` | per-integration health (§36) |

## 5A. Release 1.5.0 rows (CHG-0005 — gap batch A/B, feature toggles, items 10/11)

| # | Requirement | FE | BE | DB | API | SEC | TEST | OBS |
|---|---|---|---|---|---|---|---|---|
| M23 | Daily caps use the per-limit event basis and immutable historical windows; player/staff gates and account locks serialize their own consumers; `cap_day` snapshotted (`domains/24 §4–6`) | resets-at copy (`frontend/02/05`) | Flows 1/4/5/8 guards (`backend/04`) | `cap_day` on the consumption rows — `deposit_assignments`/`withdrawal_assignments`/`manual_deposits` + `delta_cap_day` (`database/02 §5.5–5.7`, RV-004) + R17–R19 (`database/10 §4`) | `LIMIT_EXCEEDED`/`CAP_EXCEEDED` window fields (`api/09 §3.2`) | — | boundary + race matrix (`qa/06` R18-generalized, R29) | boundary-adjacent activity (`domains/24 §10`) |
| M24 | One `Money` VO; HALF_UP once; exact-scale wire (`backend/11`) | no client arithmetic (`frontend/08`) | Kernel/Shared `Money` (`backend/11 §4`) | `currencies` catalog; NUMERIC scale gate (`database/02 §3.1/§3.4`) | OpenAPI `Money` pattern (`api/01 §2`) | — | property + lint (`qa/05`) | scale rejections (`backend/11 §9`) |
| M25 | Role templates + SoD + dual-holder activation gate (`security/13`) | template editor diff (`frontend/03`) | resolver (`security/03 §2`) | `roles.is_template` (`database/07 §4`) | — | `SOD_CONFLICT` S-event (`api/09 §3.3`) | seed↔matrix parity; gate tests (`qa/09`) | dual-holder coverage alert (`operations/03 §2`) |
| M26 | Feature OFF = entry-gated, flight continues, permissions inert (`domains/28 §5`) | render from effective-feature projection (`frontend/08`) | single `FeatureGate` (`domains/28 §4`) | `tenant_features` + history (`database/02 §5.15`) | `FEATURE_DISABLED` uniform (`api/09 §3.4`) | boundary SaaS-only (`security/03 §3`) | generated OFF/ON/dependency matrix (`qa/09`, `qa/07`) | rejection spikes (`domains/28 §8`) |
| M27 | Player cancel only at PLAYER_BALANCE_HELD/AGENT_ASSIGNED via Flow 10 (`domains/27 §3`) | `cancellable` field (`frontend/05`) | CAS window (`backend/04 §30.1` Flow 10 actor row) | reason snapshot actor PLAYER (`database/02 §6`) | `POST /checkout/v1/withdrawals/cancel` (`api/06 §3`) | session lineage (`security/06 §3`) | R30–R34 (`qa/06`) | cancel rate (`domains/27 §6`) |
| M28 | Provider reversal/revocation events never write the ledger automatically (`domains/25`) | case workbench (`frontend/03`) | case + dual verdict (`domains/25 §4.3`) | `provider_reversal_*` cols (`database/02 §5.5–5.6`) | inbox classes (`api/07 §2`) | INV-020 (`api/07` addendum) | zero-auto-write assertion (`qa/05`, `qa/08`) | reversal rates (`domains/15` S19–S20) |
| M29 | Emergency agent-stop is exclusion, not lifecycle; threshold at creation only; rail platform-only (`domains/23 §3.1–3.3`) | banners (`frontend/02/03`) | `emergency_stopped` gate (`domains/12 §3/§4`) | `emergency_controls` rows (`database/02 §6`) | `SERVICE_UNAVAILABLE` class (`api/09 §3.5`) | dual on rail/platform (`domains/23 §4`) | agent-scope in-flight fixture (`qa/04 §3`) | forgotten-brake alarms (`domains/23 §5`) |
| M30 | Tenant control identity = Σ balances; projection drift is P1 (`domains/26 §3/§6`) | float-control screen (`frontend/03`) | projector (`backend/05 §7`) | `rpt_tenant_float_control_daily` (`domains/26 §5`) | export (`domains/20 §5`) | `reports.float_control.*` (`security/13 §7`) | identity property (`qa/05`) | drift = 0 (`operations/03 §2`) |
| M31 | Funding requests are non-financial rows; approval executes Flow 17/18 verbatim in the marking commit; `FFR-` operation_reference Kind-2; requester never approves (`domains/29 §4–§5`) | wizard/queue (`frontend/02 §6A`, `frontend/03 §3`) | Flow 17/18 actor-path guards (`backend/04`) | `float_funding_requests` + `executed_ledger_entry_id` UNIQUE (`database/02 §5.16`) | `api/04 §3`, `api/05 §3` endpoints | `funding_requests.*` (`security/13 §4/§7`); SoD | R35–R39 (`qa/06`); `qa/05` exactly-one | queue SLA (`backend/05 §7`, `operations/03 §2`) |
| M32 | Reconciliation feed is finality-basis, credential-lineage-entitled, statement immutable after tenant-local day close (`api/02 §7–§8`) | — | admission/drain + frozen canonical capture + revision publication (`domains/20 §2.9`) | `finalized_at` index R21 (`database/10 §4`) | `GET /v2/transactions`, `GET /v2/statements/{day}`, `GET /v2/statement-notices` (`api/02 §7`) | rate profile `provider`, uniform 404 (`security/06 §3`) | oracle/digest/late-finality (`qa/07`, `qa/08`) | capture/Closing lag, immutable digest verification, revision notices (`api/02 §8`) |

## 6. Maintenance rules

1. A row's cells must always point at the layer *owner*, not a doc that merely mentions the rule (ownership registry: `00-README §3`).
2. New load-bearing requirements (anything a `qa/05`-class invariant or locked decision protects) get a row when their epic lands.
3. The Batch-16 audit (`99`) verifies every cell pointer resolves; subsequent verification runs with each release's docs-lint.

## 7. Release 2.0 traceability (CHG-0007)

| # | Requirement | FE | BE | DB | API | SEC | TEST | OBS |
|---|---|---|---|---|---|---|---|---|
| M33 | Each cap records its consumption event/day/history, including rejected cross-day increases | frontend/02/05 | domains/24; backend/04 | database/02 §5.20; database/04/05/10 | api/09 | security/05 A26 | qa/05/06 | operations/03; domains/24 |
| M34 | Proven closure; immutable serialized content; Open/Closing/Final; revision replacements and durable notices | frontend/03; external integration/02 | domains/20 §2.9; backend/05 | database/01/02/09 | api/02 v2 | security/05 A23/A26 | qa/08 fixtures; qa/06 | operations/02/03/04 |
| M35 | Identical totals vocabulary, five-withdrawal and zero-day fixtures | frontend/03 | domains/20/26 | report_capture_rows; statement_artifacts | api/02; external OpenAPI | lineage scope security/06 | qa/08; three JSON fixtures | digest/totals mismatch |
| M36 | Dual approved full debt write-off resolves an obligation without float movement; no auto-unblock | frontend/03 | domains/30; domains/06 | database/02 §5.17; database/03 | api/05/08 | security/03/13; A24 | qa/04/05/06/09 | operations/10; domains/30 |
| M37 | Full later external recovery needs evidence/policy; no duplicate or invented float | frontend/03 | domains/30 | debt_write_off_recoveries | api/05/08 | security/03/13 | qa/05/06/09 | receipt disputes operations/10 |
| M38 | Optional direct-parent transfer commits equal pair, recipient recovery and reference atomically | frontend/02/03 | domains/31; backend/04 Flow25 | database/02 §5.18; database/03 | api/04/05/08 | security/03/13; A25 | qa/04/05/06/07 | operations/03/04 |
| M39 | Full correction uses swapped original accounts, current AVAILABLE, no generic reversal of legs | frontend/03 | domains/31; Flow25 correction | unique posted correction/pair | api/05/08 | float_transfers.correct | qa/05/06 | correction concentration |
| M40 | Operational SaaS metrics and commercial availability, no unconfigured-as-zero or revenue from float | frontend/04; external business/96 | domains/20 §8 | existing sources; separate commercial dependency | api/03 | SaaS capabilities security/03/13 | qa/02/07/10 | operations/02 |
| M41 | Recovery after hold release can be explicitly evaluated; replay returns old receipt only | frontend/03 | domains/06; backend/04 Flow23 | obligation_evaluation_runs; FIFO obligations | api/05/08 | ledger.reverse + MFA | qa/05/06 | operations/10 |

## 8. Independent-review follow-up traceability (CHG-0008)

| Finding / rule | Owner | Consumers | Required verification |
|---|---|---|---|
| RW-001 complete scoped capture, coverage distinct from horizon, historical corrections and exact boundaries | domains/20 §2.9.4; database/01; database/02; backend/04 | api/02; external integration/01–03; operations/03 §8 | R54–R58; qa/11 §6; implementation/05–06 |
| RW-001 bounded admission/cancellation and measured tier limits | infrastructure/12 §11 | infrastructure/08 §9; infrastructure/10 §7.1; domains/20 | simultaneous writer/load/hold measurements and watchdog/uncertain-outcome tests; no runtime evidence in this package |
| RW-002 canonical current inventory | implementation/08 §5 | root START-HERE/manifest; database/11; implementation/03 | verifier explicitly chooses root, excludes archive and checks live count/hash coverage |
| RW-003 honest metadata-only history | implementation/08 §4 | CHANGELOG CHG-0008 historical annotation | 2.0.0 prior-package body/version comparison; four 1.5.1 files separately reconstructed and matched to archived hashes; full original 1.5.1 tree comparison NOT_RUN |
| RW-004 repeatable schema/rows/totals/canonical digest | implementation/03 §9; implementation/08 §6 | scripts/verify_documentation.py; scripts/test_verify_documentation.py | positive fixture runs and independent negative regression cases |
| RW-005 canonical linked approval vocabulary | database/02 §5.13; database/07 | funding, write-off, transfer and reversal re-credit; implementation/03 | contextual naming check and future runtime approval settlement tests |


## 9. Candidate credential and fixture TLS custody (CHG-0009)

| Rule / spec disposition | Current owner | Consumers | Required verification / current state |
|---|---|---|---|
| M42 PostgreSQL credential inventory, exact role/run namespaces and narrow verifier custody; spec-conformant §29.7/§37.3 | security/09 §§1–2,7–9 | database/01 §§4/12; E0.03/04; E0.05/06 inherit dependency; no FE/API payload | FX01–05,07–12; source/contract static review only, actual runtime BLOCKED; SUP-G004-A/B/C OPEN |
| M43 Local/CI server and separate fixture issuer private keys, audited private leases, verified TLS before credential connections | security/09 §§2,8–12 | database/01 §12; E0.03/04; E0.05/06; no hosted or client-key class | FX01–06,09–12; exact SAN/CA/expiry and interruption/cleanup, actual runtime BLOCKED |
| M44 MAJOR source adoption/qualified authority precedes bounded qualification, which precedes distinct hosted acceptance | implementation/08 §§4/7/11; security/09 §12 | source release review; E0 handoffs; future fixture runner | Two distinct qualified architecture/security reviewers with exact artifact IDs, DB owner involvement; agent review labelled; all phases OPEN |

These rows extend technical custody only. No business decision or existing payment/approval state, permission, feature key, error code, ledger type or wire schema moved. Candidate status is NOT ADOPTED; historical matrix rows remain historical/current to their unchanged owners. Root SECTION-MAP-REVIEW.json records actual cited headings and source hashes, rather than inferring contents from numbering.


Candidate r2 M42/M43 clarification: security/09 §9 and FX02 own per-request kernel sender/framing and separate descriptor/response custody. The static contract models transferred-sender denial; actual socket/capability/ancillary evidence remains BLOCKED, not agent-proven runtime.


| Additional r2 rule | Owner | Consumers | Verification / disposition |
|---|---|---|---|
| M45 Explicit local/CI root encryption-key registry and encrypted-store contract; no volatile exemption from Spec37.3 | security/09 §§2/8/9.1/9.2 | Broker internal store.crypto; E0.03/04, inherited E0.05/06; no external/hosted root namespace | FX13 plus FX01–05/09–12; static model only, actual GCM/nonce/root/audit/custody BLOCKED; SUP-010, qualified conformance PENDING |


Candidate r3 CHG-0009 clarification: security/09 §9.3 repairs S1B-SRC-014-F01 with repeat resolution on one persistent broker channel and disjoint native lease launch profiles. The earlier single-use socket design was incompatible with provisioning/reconnect and remains preserved in candidate r2. This is an unreleased candidate correction; actual qualification and source adoption remain pending.
