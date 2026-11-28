# Source guide — domains/11

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md](../baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md). SHA-256: `99fa3bf780d468c1a890da068cc6d87ba4b2d8acae3d593debe74d1eb76b9911`.

Primary planning allocation: [E7](../../engineering/E07/README.md). Consuming work packages: [E1.02](../../engineering/E01/E1.02/README.md), [E7.03](../../engineering/E07/E7.03/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [E12.06](../../engineering/E12/E12.06/README.md), [U7.01](../../ui/U07/U7.01/README.md), [U7.02](../../ui/U07/U7.02/README.md), [U7.03](../../ui/U07/U7.03/README.md), [U7.04](../../ui/U07/U7.04/README.md), [U7.05](../../ui/U07/U7.05/README.md), [U7.06](../../ui/U07/U7.06/README.md), [U12.01](../../ui/U12/U12.01/README.md), [U12.02](../../ui/U12/U12.02/README.md), [U12.03](../../ui/U12/U12.03/README.md), [U12.04](../../ui/U12/U12.04/README.md), [U13.01](../../ui/U13/U13.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC049-S001: Document preamble and metadata](#src049-s001)
- [SRC049-S002: DOMAINS 11 — WITHDRAWAL REASON ENGINE](#src049-s002)
- [SRC049-S003: Tenant-configurable cancellation/redirect reasons: model, versioning, protection, handshake, analytics](#src049-s003)
- [SRC049-S004: 1. Purpose](#src049-s004)
- [SRC049-S005: 2. Scope / Non-goals](#src049-s005)
- [SRC049-S006: 3. Definitions](#src049-s006)
- [SRC049-S007: 4. Lifecycle rules (normative)](#src049-s007)
- [SRC049-S008: 5. Provisioning](#src049-s008)
- [SRC049-S009: 6. The submission handshake (normative)](#src049-s009)
- [SRC049-S010: 7. SaaS-protected reasons (normative set)](#src049-s010)
- [SRC049-S011: 8. Snapshots and consumption](#src049-s011)
- [SRC049-S012: 9. Cherry-picking detection without historical reclassification](#src049-s012)
- [SRC049-S013: 10. Authorization](#src049-s013)
- [SRC049-S014: 11. Errors](#src049-s014)
- [SRC049-S015: 12. Concurrency & idempotency](#src049-s015)
- [SRC049-S016: 13. Audit & observability](#src049-s016)
- [SRC049-S017: 14. Edge cases](#src049-s017)
- [SRC049-S018: 15. Failure modes](#src049-s018)
- [SRC049-S019: 16. Tests](#src049-s019)
- [SRC049-S020: 17. Acceptance criteria](#src049-s020)
- [SRC049-S021: 18. Open decisions](#src049-s021)
- [SRC049-S022: 19. Dependencies](#src049-s022)
- [SRC049-S023: 20. Implementation notes](#src049-s023)
- [SRC049-S024: Addendum (R-005) — protected system reason `HOLD_HORIZON_SYSTEM`](#src049-s024)
- [SRC049-S025: Addendum (CHG-0005) — protected system reasons `PLAYER_CANCELLED_SYSTEM` and `PROVIDER_HOLD_REVOKED_SYSTEM`](#src049-s025)

<a id="src049-s001"></a>

## SRC049-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/11
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.3.0
---


---

<a id="src049-s002"></a>

## SRC049-S002 — DOMAINS 11 — WITHDRAWAL REASON ENGINE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 11 — WITHDRAWAL REASON ENGINE

---

<a id="src049-s003"></a>

## SRC049-S003 — Tenant-configurable cancellation/redirect reasons: model, versioning, protection, handshake, analytics

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Tenant-configurable cancellation/redirect reasons: model, versioning, protection, handshake, analytics

**Classification:** NORMATIVE. Normative owner of the withdrawal-reason configuration model, the version handshake, the SaaS-protected reason set, snapshot semantics, and cherry-picking detection policy. Table DDL: `database/02 §5.3` + `withdrawal_reason_snapshots` (§6 there). Consumption during transitions: `domains/10 §6.4–6.5` via `backend/04` Flows 9–10.
**Source requirements:** Spec §16.3, §16.7–16.12, §16.17–16.21, §47, §49.5–49.7, §49.26–49.27, §49.29.

---


---

<a id="src049-s004"></a>

## SRC049-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make withdrawal outcomes **policy-driven, not agent-chosen** (Spec §49.5): the agent selects a reason; tenant configuration determines whether that reason cancels or redirects, and whether it affects performance — while keeping historical classification immutable and safety-critical reasons outside tenant control.


---

<a id="src049-s005"></a>

## SRC049-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: reason records, lifecycle, versioning, permissions, the agent-submission handshake, protected reasons, snapshots, ranking consumption, abuse detection. Not in scope: the transitions themselves (`domains/10`), backoffice UI layout (`frontend/03` implements Spec §47's page), ranking formulas (`domains/14`).


---

<a id="src049-s006"></a>

## SRC049-S006 — 3. Definitions

Original source lines 26–32. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Definitions

- **Reason**: a `tenant_withdrawal_reasons` row: `code, display_label, category, action ∈ {CANCEL, REDIRECT}, performance_impact ∈ {NONE, NEGATIVE}, active, version, protected_by_saas, sort_order`.
- **Category**: reporting/attribution class — recommended vocabulary `PLAYER_DETAILS, AGENT, EXTERNAL, SYSTEM` (extensible per tenant; category never overrides `performance_impact` for scoring).
- **Snapshot**: the immutable `withdrawal_reason_snapshots` row written at use time.
- **Protected reason**: `protected_by_saas = true`; SaaS-provisioned; action locked.


---

<a id="src049-s007"></a>

## SRC049-S007 — 4. Lifecycle rules (normative)

Original source lines 33–43. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Lifecycle rules (normative)

*Source requirement: Spec §16.17.*

1. `UNIQUE (tenant_id, code)` is unconditional and permanent (DB: `ux_withdrawal_reason_code`).
2. `code` is immutable from creation and **never reused** — trigger-assisted (`database/02 §5.3`); a "deleted then recreated" code is impossible: disabled reasons are **reactivated**, not recreated.
3. Reactivation increments `version`.
4. Any change to `action`, `performance_impact`, `active`, or other behavior-affecting configuration increments `version`. Label/description/sort edits: label changes are behavior-visible to agents ⇒ increment version; pure `sort_order` changes do not (they cannot change an outcome). This is the one interpretation this document fixes beyond the spec text; it is conservative in the safe direction.
5. Used reasons are never hard-deleted (soft `active=false` only).
6. Every version change is a dangerous-action audit event; changing `action`/`performance_impact` on tenant-created reasons requires MFA re-auth (Spec §16.18 last rule; permission `withdrawal_reasons.configure_action` / `…configure_performance_impact` are dangerous permissions, Spec §5.6).


---

<a id="src049-s008"></a>

## SRC049-S008 — 5. Provisioning

Original source lines 44–47. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Provisioning

On tenant creation, SaaS seeds: the five protected reasons (§7) plus editable default templates (Spec §16.7, §47's example table — `AGENT_UNABLE_TO_PROCESS → REDIRECT/AGENT/NEGATIVE`, method-unavailable and network-outage templates). Tenants may then create/edit/reorder/activate per their permission set (`withdrawal_reasons.view/create/edit/activate_deactivate/reorder/configure_action/configure_performance_impact` — Spec §16.11).


---

<a id="src049-s009"></a>

## SRC049-S009 — 6. The submission handshake (normative)

Original source lines 48–67. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. The submission handshake (normative)

*Source requirement: Spec §16.17.6–9, §39.24.*

```text
1. Agent UI fetches active reasons: {id, code, version, label, category, action,
   performance_impact, requires_unpaid_confirmation?}   ← action shown to agent
2. Agent selects reason; UI displays the resulting action ("This will CANCEL / 
   REDIRECT the withdrawal") before submission.
3. Submission carries: reason_id + reason_version (+ assignment_version, + 
   agent_confirmed_unpaid when from PROCESSING).
4. Server, inside the transition transaction (Flows 9/10), loads the reason and
   validates: active = true AND version = submitted version.
5. Mismatch ⇒ 409 REASON_CONFIGURATION_CHANGED. No transition occurs.
6. UI on 409: re-fetches reasons, re-displays the (possibly changed) action,
   requires explicit re-confirmation. Never auto-resubmits.
```

The handshake closes the mid-action reconfiguration race: an agent can never trigger an action they weren't shown. Validation is *inside* the transition's DB transaction so a config change committing between fetch and submit is always caught.


---

<a id="src049-s010"></a>

## SRC049-S010 — 7. SaaS-protected reasons (normative set)

Original source lines 68–81. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. SaaS-protected reasons (normative set)

*Source requirement: Spec §16.18, §16.3, §49.6, §49.27, V4.4 corrections §53.4–6.*

| Code | Action (locked) | Default category | Default impact |
|---|---|---|---|
| `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT` | CANCEL | PLAYER_DETAILS | NONE |
| `INVALID_ACCOUNT_NUMBER` | CANCEL | PLAYER_DETAILS | NONE |
| `ACCOUNT_NOT_FOUND` | CANCEL | PLAYER_DETAILS | NONE |
| `ROUTING_EXHAUSTED` (system-selected only) | CANCEL | SYSTEM | NONE |
| `AGENT_UNAVAILABLE_SYSTEM` (system/staff-exit only) | REDIRECT | SYSTEM | NONE |

Rules: tenants may customize display text/translations/descriptions but never the action (trigger-assisted lock + app policy; UI renders action read-only — Spec §47.11); tenants can view but not delete/deactivate them; the two system reasons are not agent-selectable (server rejects agent submissions carrying them). Rationale: a withdrawal already identified as destination-unsafe must not be re-routable to another agent through tenant misconfiguration (Spec §49.27); `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT` is locked to CANCEL — V4.4 explicitly corrected earlier wording that implied configurability (Spec §53.4).


---

<a id="src049-s011"></a>

## SRC049-S011 — 8. Snapshots and consumption

Original source lines 82–87. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Snapshots and consumption

At every cancel/redirect transition the executing flow writes `withdrawal_reason_snapshots (withdrawal_id, assignment_version, code, version, display_label, category, action, performance_impact, agent_confirmed_unpaid?)` — append-only, keyed to the assignment version that used it (invariant Spec §46.5.7: the snapshot is the exact configuration that *authorized the executed transition*).

Consumers read **only** snapshots: ranking (Spec §16.17.11), reports, fraud analytics, support lookup. Nothing ever joins historical transactions to current reason config (Spec §38.1). Changing a reason later affects only future uses (Spec §16.7).


---

<a id="src049-s012"></a>

## SRC049-S012 — 9. Cherry-picking detection without historical reclassification

Original source lines 88–102. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Cherry-picking detection without historical reclassification

*Source requirement: Spec §16.21, §49.29. Normative policy.*

The platform must **never** rewrite a genuine player/external-caused snapshot to AGENT_CAUSED because an agent uses it frequently. Instead, the Fraud Center (`domains/15` implements; policy owned here):

1. Compare each agent's no-penalty redirect/cancel rate against tenant baseline.
2. Compare redirect rate by amount decile (dropping large withdrawals selectively is the signature).
3. Correlate external-outage reason usage against tenant-wide payment-method health for the same window (claimed outages during healthy rails are anomalies).
4. Anomaly ⇒ open a Fraud/Risk case (human review).
5. While the case is open, live routing weight may optionally be reduced (operational, reversible, never touches history).
6. **Reviewed-and-confirmed** cases may feed ranking as a separate explicit input (`domains/14`), distinct from reason-derived metrics.

Historical snapshots remain byte-identical throughout.


---

<a id="src049-s013"></a>

## SRC049-S013 — 10. Authorization

Original source lines 103–106. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Authorization

Reason management permissions per §5 above; all are tenant-scoped; `configure_action` and `configure_performance_impact` are dangerous (MFA + security audit event). Agents need no reason-management permission to *use* reasons — selection eligibility is assignment-based (`domains/10 §10`).


---

<a id="src049-s014"></a>

## SRC049-S014 — 11. Errors

Original source lines 107–110. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Errors

`REASON_CONFIGURATION_CHANGED` (409, retry-after-refresh, never auto-retry); `INVALID_STATE_TRANSITION` (reason submitted in a state that admits no reason action); protected-reason violation attempts (`FORBIDDEN`-class + security event); validation errors for create/edit (duplicate code ⇒ conflict referencing permanence rule).


---

<a id="src049-s015"></a>

## SRC049-S015 — 12. Concurrency & idempotency

Original source lines 111–114. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Concurrency & idempotency

Config edits use optimistic versioning (the same `version` column the handshake validates); two staff edits race ⇒ second gets a stale-version conflict and re-fetches. Reason use is arbitrated by the transition CAS (`domains/10 §12`) — the reason table itself is read-validated, not locked, inside transitions (its version check is the consistency mechanism; a torn read is impossible because validation and transition share one DB transaction).


---

<a id="src049-s016"></a>

## SRC049-S016 — 13. Audit & observability

Original source lines 115–118. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Audit & observability

Every create/edit/activate/deactivate/reorder: audit with before/after + version delta; action/impact changes additionally emit security events. Metrics: 409 handshake rate (elevated rates indicate config churn during operations), reason usage distribution per tenant/agent, protected-reason usage rates, cherry-picking case counts.


---

<a id="src049-s017"></a>

## SRC049-S017 — 14. Edge cases

Original source lines 119–126. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Edge cases

- Reason deactivated between fetch and submit ⇒ 409 (active is part of validation).
- Tenant creates a reason colliding with a protected code ⇒ conflict (codes are tenant-scoped but protected codes are pre-seeded, so the unique constraint rejects).
- Agent submits a system-only code ⇒ rejected + security signal.
- Snapshot label vs current label divergence in UI: historical surfaces always render snapshot label with an optional "current label" annotation for staff.
- Version integer growth is unbounded by design; no wraparound handling needed at INTEGER scale for config-change cadence (upgrade to BIGINT via EXPAND if ever approached).


---

<a id="src049-s018"></a>

## SRC049-S018 — 15. Failure modes

Original source lines 127–130. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Failure modes

Reason table unavailable ⇒ transitions fail closed (no default action is ever assumed). Seed migration partially applied ⇒ tenant onboarding checklist verifies the protected set exists before activation (`operations/01`).


---

<a id="src049-s019"></a>

## SRC049-S019 — 16. Tests

Original source lines 131–134. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Tests

`qa/03`: lifecycle rules 1–6 each with violating fixtures; protected-set seeding; protected-action edit rejection (API + direct trigger test). `qa/04`: handshake matrix — {version match, version stale, deactivated, protected-system code, wrong action for state} × {AGENT_ASSIGNED, PROCESSING, PAYOUT_CLAIMED, FROZEN_FOR_REVIEW}. `qa/06`: config edit racing agent submission (exactly one of: transition under old version, or 409). Snapshot immutability property. Cherry-picking analytics fixtures (decile skew, outage mismatch) producing cases without any snapshot mutation.


---

<a id="src049-s020"></a>

## SRC049-S020 — 17. Acceptance criteria

Original source lines 135–138. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Acceptance criteria

All Spec §16.17 rules 1–11 demonstrably enforced; §7 set present and locked on every tenant; ranking/report/fraud read-paths proven snapshot-only (static query audit + tests); 409 path implemented end-to-end including UI re-confirmation (`frontend/02` acceptance).


---

<a id="src049-s021"></a>

## SRC049-S021 — 18. Open decisions

Original source lines 139–142. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 18. Open decisions

None owned here. (Handover visibility of prior reason categories is `domains/10` ODR §50.1.5.)


---

<a id="src049-s022"></a>

## SRC049-S022 — 19. Dependencies

Original source lines 143–146. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 19. Dependencies

`database/02 §5.3`; `domains/10` Flows 9–10 binding; `domains/14` (confirmed-case ranking input); `domains/15` (signal computation); `security/03` (dangerous permissions); `frontend/02–03` (agent handshake UI, backoffice page per Spec §47).


---

<a id="src049-s023"></a>

## SRC049-S023 — 20. Implementation notes

Original source lines 147–151. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 20. Implementation notes

Expose one internal `ReasonResolver::validateForTransition(reasonId, version, context)` used by Flows 9/10 — the only code path that authorizes a reason-driven transition. Seeder + protected-set verifier ship in the Withdrawals epic. The backoffice table mirrors Spec §47's columns exactly; protected rows render with a lock indicator and read-only action.



---

<a id="src049-s024"></a>

## SRC049-S024 — Addendum (R-005) — protected system reason `HOLD_HORIZON_SYSTEM`

Original source lines 152–156. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (R-005) — protected system reason `HOLD_HORIZON_SYSTEM`

SaaS-protected, action-locked **CANCEL**, system-actor-only, zero performance impact: used by the hold-horizon scheduler for PLAYER_BALANCE_HELD/AGENT_ASSIGNED cancellations while the provider hold is provably live (`domains/10 §12A`; `backend/04 §29A` context). Joins `ROUTING_EXHAUSTED` as the second system CANCEL reason. Seeded with the Spec §16.18 protected set.



---

<a id="src049-s025"></a>

## SRC049-S025 — Addendum (CHG-0005) — protected system reasons `PLAYER_CANCELLED_SYSTEM` and `PROVIDER_HOLD_REVOKED_SYSTEM`

Original source lines 157–166. Mapping: document-level fallback. Review queue: E1.02, E7.03, E12.01, E12.06, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U12.01, U12.02, U12.03, U12.04, U13.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (CHG-0005) — protected system reasons `PLAYER_CANCELLED_SYSTEM` and `PROVIDER_HOLD_REVOKED_SYSTEM`

Two further SaaS-protected reasons join the §7 set (seeded with it; every §7 rule applies — action locked, undeletable, tenants may only relabel/translate):

| Code | Action (locked) | Default category | Default impact | Selectable by |
|---|---|---|---|---|
| `PLAYER_CANCELLED_SYSTEM` | CANCEL | PLAYER_DETAILS | NONE | **player only**, exclusively through feature `player_withdrawal_cancel` (`domains/27 §4`; Flow 10 player actor path) — server rejects agent/staff submissions carrying it |
| `PROVIDER_HOLD_REVOKED_SYSTEM` | CANCEL | SYSTEM | NONE | **system only** — the hold-revocation disposition for `PLAYER_BALANCE_HELD`/`AGENT_ASSIGNED` (`domains/25 §5`) |

With `ROUTING_EXHAUSTED` and `HOLD_HORIZON_SYSTEM` these are the four system CANCEL reasons; snapshots carry `actor_type ∈ {AGENT, STAFF, SYSTEM, PLAYER}` (`PLAYER` added by this release — `database/02 §6` reason-snapshot summary). Neither is ever a performance input (`domains/14 §3`).
