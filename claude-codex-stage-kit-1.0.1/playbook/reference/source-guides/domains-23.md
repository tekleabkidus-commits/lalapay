# Source guide — domains/23

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/23-EMERGENCY-CONTROLS.md](../baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md). SHA-256: `b0eb41bad0bae9164fa63e915fcdfc1e8c9051959ccc765a25bb1dfdebc2711e`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E7.07](../../engineering/E07/E7.07/README.md), [E15.03](../../engineering/E15/E15.03/README.md), [E18.04](../../engineering/E18/E18.04/README.md), [U4.02](../../ui/U04/U4.02/README.md), [U7.04](../../ui/U07/U7.04/README.md), [U8.07](../../ui/U08/U8.07/README.md), [U10.02](../../ui/U10/U10.02/README.md), [U15.01](../../ui/U15/U15.01/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U15.03](../../ui/U15/U15.03/README.md), [U15.04](../../ui/U15/U15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC061-S001: Document preamble and metadata](#src061-s001)
- [SRC061-S002: DOMAINS 23 — EMERGENCY CONTROLS](#src061-s002)
- [SRC061-S003: Scoped pause switches: what they stop, what they must never touch, and their governance](#src061-s003)
- [SRC061-S004: 1. Purpose](#src061-s004)
- [SRC061-S005: 2. Scope model (normative)](#src061-s005)
- [SRC061-S006: 3. Semantics (normative — the entry-gating rule)](#src061-s006)
- [SRC061-S007: 3.1 Agent scope — "stop one agent" (normative)](#src061-s007)
- [SRC061-S008: 3.2 Threshold scope (normative)](#src061-s008)
- [SRC061-S009: 3.3 Rail scope (normative)](#src061-s009)
- [SRC061-S010: 3.4 Internal float transfers and corrections (CHG-0007)](#src061-s010)
- [SRC061-S011: 4. Governance](#src061-s011)
- [SRC061-S012: 5. Observability / Tests](#src061-s012)
- [SRC061-S013: 6. Open decisions](#src061-s013)
- [SRC061-S014: 7. Dependencies](#src061-s014)

<a id="src061-s001"></a>

## SRC061-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/23
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.2.0
---


---

<a id="src061-s002"></a>

## SRC061-S002 — DOMAINS 23 — EMERGENCY CONTROLS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 23 — EMERGENCY CONTROLS

---

<a id="src061-s003"></a>

## SRC061-S003 — Scoped pause switches: what they stop, what they must never touch, and their governance

Original source lines 11–17. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Scoped pause switches: what they stop, what they must never touch, and their governance

**Classification:** NORMATIVE. Normative owner of emergency-control semantics and scope model. UI: `frontend/03` (tenant) / `frontend/04` (platform). Enforcement points: session creation (`domains/18 §8`), routing entry (`domains/12` gates), feature gates (`domains/28`), agent-initiated entry points.
**Source requirements:** Spec §21 (all — incl. "stop one agent", "block requests above/below configured thresholds", "disable one bank/payment rail"), §26.6 (circuit interplay), §3.6 (dispositions belong to lifecycle, not controls); `domains/10 §8.2` frozen exemption; `security/03 §3` permissions; audit P0-005/INV-017; gap batch B8 (scope completion — `implementation/06 §3` already tested an agent scope this document did not define).

---


---

<a id="src061-s004"></a>

## SRC061-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give operators fast, bounded brakes for incidents (provider compromise, fraud waves, rail outages, one misbehaving agent, an amount-band under attack) whose blast radius is knowable in advance — stopping *entry* into flows while the in-flight world resolves safely under its normal machinery.


---

<a id="src061-s005"></a>

## SRC061-S005 — 2. Scope model (normative)

Original source lines 22–37. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope model (normative)

Dimensions, combinable within an activation; multiple concurrent activations compose as the **union** of blocks:

| Dimension | Values | Level |
|---|---|---|
| Direction | deposits · withdrawals · both | tenant, platform |
| Method | one or more tenant-enabled payment methods (`tenant_payment_methods`) | tenant |
| **Rail** | one `payment_methods_catalog` code across **all** tenants ("disable one bank/payment rail", Spec §21) | **platform only** (`saas.emergency.platform`) |
| Integration | one or more provider integrations | tenant (own), platform (provider-wide) |
| **Agent** | one agent ("stop one agent", Spec §21) | tenant |
| **Threshold** | temporary amount bounds: `block_above` and/or `block_below` (money strings, `backend/11`) applied to *new* requests in the activation's other dimensions | tenant, platform |
| Tenant-wide / platform-wide | all of the above for one tenant / for the platform | tenant / platform (dual-approved) |

Each activation: scope, reason (mandatory), activator, optional `auto_expires_at`, status. Activations are rows (`emergency_controls`, `database/02 §6` config group; append-only history), never a flag on the tenant.


---

<a id="src061-s006"></a>

## SRC061-S006 — 3. Semantics (normative — the entry-gating rule)

Original source lines 38–45. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Semantics (normative — the entry-gating rule)

An active control **blocks entry**: new checkout sessions in scope refused (`PROVIDER_UNAVAILABLE`/`SERVICE_UNAVAILABLE` class), new deposits/withdrawals uncreatable in scope, new routing suspended in scope; internal float-transfer entry follows §3.4. For payment routing, already-created requests park per their machines: deposits `CREATED` may go `NO_AGENT_AVAILABLE` under policy; withdrawals `PLAYER_BALANCE_HELD` wait per the routing window (`domains/10 §6.2`).

It **never mutates flight**: assigned/submitted/processing/claimed transactions continue their state machines; provider operations complete; recovery machinery runs; expiries run.

**Cancellation-type emergency policies** (where a tenant's configured incident policy includes mass-cancelling withdrawals) apply **only to `PLAYER_BALANCE_HELD` and `AGENT_ASSIGNED`**, through the normal cancel pipeline. **`PROCESSING` rows in scope are never cancelled — they transition to `FROZEN_FOR_REVIEW` with cause `EMERGENCY` (Flow 13)**, because PROCESSING is the money-in-flight window (`domains/10 §8.1`) and no system actor can supply the §16.16 unpaid attestation (audit P0-005/INV-017). Allowlist-excluded entirely: `FROZEN_FOR_REVIEW` (Spec §21 exemption, absolute — `domains/10 §8.2`), `PAYOUT_CLAIMED+`, `CANCEL_PENDING`/`PROVIDER_RELEASE_PENDING` (already resolving), `EXCEPTION_*`. Server-enforced regardless of caller or UI (`api/05 §7` test; emergency fuzz includes PROCESSING).


---

<a id="src061-s007"></a>

## SRC061-S007 — 3.1 Agent scope — "stop one agent" (normative)

Original source lines 46–54. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.1 Agent scope — "stop one agent" (normative)

An agent-scoped control is an **emergency exclusion, not a lifecycle change**:
- Routing: immediate ineligibility via the Stage-2 hard gate `emergency_stopped` (`domains/12 §3/§4` — present in both stages per the no-Stage-1-only rule); no new deposit or withdrawal assignments; redirects never select the agent.
- New agent-initiated entry: manual-deposit creation, funding requests and normal float-transfer draft/confirmation involving the stopped agent as sender or recipient are refused (`SERVICE_UNAVAILABLE` class with the scope-explaining banner copy); **in-flight agent actions remain permitted** — confirm/PNF on a submitted deposit, start-processing/claim on an already-assigned withdrawal — because stopping them would strand the counterparty's money (Spec §21 "does not silently destroy already-paid/in-progress transactions"). If the incident requires stopping in-flight actions, the operator uses the lifecycle (`agents.suspend`/`agents.block`), which engages the disposition matrix (`domains/02 §3`) — the two mechanisms are deliberately different tools.
- Presence: displayed as `LIFECYCLE_RESTRICTED`-class "stopped" state without touching lifecycle (`domains/13 §3` derived state gains the `emergency_stopped` input).
- Reversible instantly; auto-expiry; audited as an agent event (visible on the agent timeline); the agent sees the banner and their in-flight work.
- Tenant activation: `emergency.activate` with reason; an agent-scoped control open longer than the tenant threshold alarms ("forgotten brake").


---

<a id="src061-s008"></a>

## SRC061-S008 — 3.2 Threshold scope (normative)

Original source lines 55–58. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.2 Threshold scope (normative)

`block_above`/`block_below` are evaluated **only at request creation** (session create + deposit/withdrawal create; `api/02`, `api/06`) against the requested amount, after method min/max validation and before caps (`domains/24`). They never apply to confirmation amounts (an in-flight upward customization is governed by `domains/08 §6` limits, not by the control — flight is never mutated), never to funding requests or internal float transfers, and never re-evaluate existing requests. Violations return `SERVICE_UNAVAILABLE` class with a player-safe "temporarily unavailable for this amount" copy (no distinctive tamper response). Bounds are money strings at scale (`backend/11`).


---

<a id="src061-s009"></a>

## SRC061-S009 — 3.3 Rail scope (normative)

Original source lines 59–64. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.3 Rail scope (normative)

A rail control is platform-level on a `payment_methods_catalog` code: every tenant's method rows of that code are treated as in maintenance for **new** requests; tenant-level method controls remain tenant-level. Rail controls require the platform permission and are dual-approved like other widest-scope platform actions (§4).

Controls vs circuit breakers vs feature toggles: breakers are automatic per-integration health responses (`domains/19 §6.4`); feature toggles are configuration (`domains/28`); controls are human incident authority — all three gate entry through the same gate points, and Health displays which one blocked, distinctly.


---

<a id="src061-s010"></a>

## SRC061-S010 — 3.4 Internal float transfers and corrections (CHG-0007)

Original source lines 65–72. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.4 Internal float transfers and corrections (CHG-0007)

An active tenant-wide/platform-wide stop or agent stop matching either transfer party blocks new normal transfer drafts and POSTED execution, including confirmation of a draft prepared before activation. A draft/preview has moved no money and is not protected as an in-flight player payout. Recheck these controls with the other in-commit Flow 25 guards; refusal appends neither leg and retains an actionable case.

The same applicable financial-write stops gate staff corrective posting. An existing APPROVED correction remains visible for investigation, retry after the stop lifts, withdrawal or rejection; approval never overrides the stop. Already POSTED transfers remain immutable and are not automatically undone. Existing player payment/recovery behavior in §3 is unchanged.

Payment direction, method, rail, provider integration and payment threshold dimensions do not describe an internal same-currency transfer and cannot incidentally block it. Internal transfers have no external payment rail or provider call. UI must display the actual applicable tenant/platform or party stop and keep its policy limits (`domains/31`) distinct from payment thresholds. Test each party independently, draft-before-stop confirmation, correction retry and nonmatching payment scopes.


---

<a id="src061-s011"></a>

## SRC061-S011 — 4. Governance

Original source lines 73–76. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Governance

Tenant: `emergency.activate/deactivate` (dangerous, MFA, reason, type-to-confirm on wide scopes — `frontend/09 §6` severe tier). Platform: `saas.emergency.platform`; widest scopes (platform-wide, rail, provider-wide) dual-approved (`api/03 §2`). Every change: audit + `emergency_control.changed` outbox → staff realtime + Health banner + affected-agent portal banners (scope-explaining copy; agent-scoped controls notify the agent personally). Deactivation restores entry immediately (routing resumes; parked withdrawals re-enter candidate windows if still live; threshold bounds lift for new requests only).


---

<a id="src061-s012"></a>

## SRC061-S012 — 5. Observability / Tests

Original source lines 77–80. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Observability / Tests

Active-control gauges + age per scope kind (long-lived controls alarm — forgotten brakes; agent-scoped ones sooner), blocked-entry counters per scope (incl. threshold rejections by band and agent-scope refusals), activation/deactivation audit trail. Tests: scope-composition matrix (union semantics across all seven dimensions); entry-vs-flight boundary per family (activate mid-flight fixtures — flight completes, entry blocked; **agent-scope fixture: assigned agent still confirms a submitted deposit and still claims an assigned withdrawal**); the frozen/claimed/exception exemption tests (mass-cancel policy fixture must skip them — server-side, UI-independent); PROCESSING ⇒ freeze fuzz; threshold scope vs in-flight upward customization (customization unaffected); rail vs tenant-method precedence; expiry auto-deactivation; dual-approval on platform-wide and rail; banner/notification fan-out. Acceptance: no code path lets any emergency mechanism transition `FROZEN_FOR_REVIEW`, `PAYOUT_CLAIMED+`, or `EXCEPTION_*` (fuzz + static audit — `security/05 A6`); the `implementation/06 §3` scope list (tenant, method, direction, agent, platform) plus rail and threshold is fully exercised.


---

<a id="src061-s013"></a>

## SRC061-S013 — 6. Open decisions

Original source lines 81–84. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Open decisions

None business-level. Technical: whether agent-scoped controls also suppress the agent's Telegram notifications for *new* work (interim: yes — there is no new work) while keeping in-flight notifications (interim: yes).


---

<a id="src061-s014"></a>

## SRC061-S014 — 7. Dependencies

Original source lines 85–87. Mapping: document-level fallback. Review queue: E7.07, E15.03, E18.04, U4.02, U7.04, U8.07, U10.02, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`domains/02/10/12/13/18/19/24/28`, `backend/11`, `api/02/03/05/06`, `security/03/05`, `frontend/02/03/04/09`, `operations/01` (incident coupling), `infrastructure/08` (Health), `database/02 §6`.
