# Source guide — api/05

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/api/05-BACKOFFICE-API.md](../baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md). SHA-256: `d98c8b1a5abd838e28de1637f0c2164e4ab54d618104fca069489d729a511196`.

Primary planning allocation: [E2](../../engineering/E02/README.md). Consuming work packages: [E4.01](../../engineering/E04/E4.01/README.md), [E4.04](../../engineering/E04/E4.04/README.md), [E6.06](../../engineering/E06/E6.06/README.md), [E6.07](../../engineering/E06/E6.07/README.md), [E7.01](../../engineering/E07/E7.01/README.md), [E7.03](../../engineering/E07/E7.03/README.md), [E7.08](../../engineering/E07/E7.08/README.md), [E7.09](../../engineering/E07/E7.09/README.md), [E8.04](../../engineering/E08/E8.04/README.md), [E8.05](../../engineering/E08/E8.05/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E8.08](../../engineering/E08/E8.08/README.md), [E10.04](../../engineering/E10/E10.04/README.md), [E11.03](../../engineering/E11/E11.03/README.md), [E12.02](../../engineering/E12/E12.02/README.md), [E12.03](../../engineering/E12/E12.03/README.md), [E12.05](../../engineering/E12/E12.05/README.md), [E13.02](../../engineering/E13/E13.02/README.md), [E13.03](../../engineering/E13/E13.03/README.md), [E13.04](../../engineering/E13/E13.04/README.md), [E13.05](../../engineering/E13/E13.05/README.md), [E14.01](../../engineering/E14/E14.01/README.md), [E14.03](../../engineering/E14/E14.03/README.md), [E14.07](../../engineering/E14/E14.07/README.md), [E15.03](../../engineering/E15/E15.03/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U2.01](../../ui/U02/U2.01/README.md), [U2.02](../../ui/U02/U2.02/README.md), [U2.03](../../ui/U02/U2.03/README.md), [U2.04](../../ui/U02/U2.04/README.md), [U2.05](../../ui/U02/U2.05/README.md), [U3.01](../../ui/U03/U3.01/README.md), [U3.02](../../ui/U03/U3.02/README.md), [U3.03](../../ui/U03/U3.03/README.md), [U3.04](../../ui/U03/U3.04/README.md), [U3.05](../../ui/U03/U3.05/README.md), [U4.01](../../ui/U04/U4.01/README.md), [U4.02](../../ui/U04/U4.02/README.md), [U4.03](../../ui/U04/U4.03/README.md), [U4.04](../../ui/U04/U4.04/README.md), [U4.05](../../ui/U04/U4.05/README.md), [U6.01](../../ui/U06/U6.01/README.md), [U6.02](../../ui/U06/U6.02/README.md), [U6.03](../../ui/U06/U6.03/README.md), [U6.04](../../ui/U06/U6.04/README.md), [U6.05](../../ui/U06/U6.05/README.md), [U7.01](../../ui/U07/U7.01/README.md), [U7.02](../../ui/U07/U7.02/README.md), [U7.03](../../ui/U07/U7.03/README.md), [U7.04](../../ui/U07/U7.04/README.md), [U7.05](../../ui/U07/U7.05/README.md), [U7.06](../../ui/U07/U7.06/README.md), [U8.01](../../ui/U08/U8.01/README.md), [U8.02](../../ui/U08/U8.02/README.md), [U8.03](../../ui/U08/U8.03/README.md), [U8.04](../../ui/U08/U8.04/README.md), [U8.05](../../ui/U08/U8.05/README.md), [U8.06](../../ui/U08/U8.06/README.md), [U8.07](../../ui/U08/U8.07/README.md), [U10.01](../../ui/U10/U10.01/README.md), [U10.02](../../ui/U10/U10.02/README.md), [U10.03](../../ui/U10/U10.03/README.md), [U11.04](../../ui/U11/U11.04/README.md), [U12.01](../../ui/U12/U12.01/README.md), [U12.02](../../ui/U12/U12.02/README.md), [U12.03](../../ui/U12/U12.03/README.md), [U12.04](../../ui/U12/U12.04/README.md), [U13.01](../../ui/U13/U13.01/README.md), [U13.02](../../ui/U13/U13.02/README.md), [U13.03](../../ui/U13/U13.03/README.md), [U13.04](../../ui/U13/U13.04/README.md), [U13.05](../../ui/U13/U13.05/README.md), [U13.06](../../ui/U13/U13.06/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U14.06](../../ui/U14/U14.06/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U14.08](../../ui/U14/U14.08/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U14.13](../../ui/U14/U14.13/README.md), [U15.01](../../ui/U15/U15.01/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U15.03](../../ui/U15/U15.03/README.md), [U15.04](../../ui/U15/U15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md), [E2.05](../../engineering/E02/E2.05/README.md), [E3.07](../../engineering/E03/E3.07/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC011-S001: Document preamble and metadata](#src011-s001)
- [SRC011-S002: API 05 — BACKOFFICE API](#src011-s002)
- [SRC011-S003: The `backoffice` surface: tenant staff operations, configuration, and the dual-control endpoints](#src011-s003)
- [SRC011-S004: 1. Purpose](#src011-s004)
- [SRC011-S005: 2. Operational reads (compact)](#src011-s005)
- [SRC011-S006: 3. Mutation catalog (permission → command)](#src011-s006)
- [SRC011-S007: 4. Dual-control workflow shape (normative contract)](#src011-s007)
- [SRC011-S008: 5. Worked example — `POST /withdrawals/{ref}/frozen/resolve` (verdict PAID)](#src011-s008)
- [SRC011-S009: 6. Cross-cutting](#src011-s009)
- [SRC011-S010: 7. Tests / acceptance criteria](#src011-s010)
- [SRC011-S011: 8. Dependencies](#src011-s011)
- [SRC011-S012: 9. Debt resolution and transfer corrections (CHG-0007)](#src011-s012)
- [SRC011-S013: 9.1 Manual statement correction](#src011-s013)

<a id="src011-s001"></a>

## SRC011-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: api/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.4.0
---


---

<a id="src011-s002"></a>

## SRC011-S002 — API 05 — BACKOFFICE API

Original source lines 10–10. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# API 05 — BACKOFFICE API

---

<a id="src011-s003"></a>

## SRC011-S003 — The `backoffice` surface: tenant staff operations, configuration, and the dual-control endpoints

Original source lines 11–17. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The `backoffice` surface: tenant staff operations, configuration, and the dual-control endpoints

**Classification:** NORMATIVE endpoint catalog for the `backoffice` surface. Conventions `api/01`; permissions per row from `security/03 §3`; command bindings from `backend/03 §4–5`; UI consumer `frontend/03`.
**Source requirements:** Spec §5, §12.13, §16.15, §21–§25, §35–§36, §38.4, §47.

---


---

<a id="src011-s004"></a>

## SRC011-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Catalog the staff API: operational reads for every backoffice page, the dangerous/dual-controlled mutations with their exact workflow shapes, and configuration CRUD.


---

<a id="src011-s005"></a>

## SRC011-S005 — 2. Operational reads (compact)

Original source lines 22–25. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Operational reads (compact)

Dashboards/KPIs; deposits+manual+withdrawals lists/details (sensitive expansions permission-split: `…view_sensitive` variants return unmasked fields, each access audited); frozen queue (+ age escalation data); pending-reversal obligations; agents roster/detail (+ float drill-downs, sessions); accounts approval queue; reasons table; routing/presence/ranking config+runs; fraud signals/flags/cases; reports catalog+export-job status; support lookup (`GET /support/lookup?ref|player` → immutable timeline, Spec §25); audit browser; health center (Spec §36). All cursor-paginated, allowlist-filtered.


---

<a id="src011-s006"></a>

## SRC011-S006 — 3. Mutation catalog (permission → command)

Original source lines 26–47. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Mutation catalog (permission → command)

| Group | Endpoints → command (Flow) |
|---|---|
| Lifecycle | `POST /agents/{ref}/status` → ChangeAgentLifecycleStatus (matrix `domains/02 §2`; block/risk-freeze MFA) · `POST /agents/{ref}/release-risk-freeze` (zero-outstanding gate) |
| Ledger ops | `POST /agents/{ref}/float/topup|deduction|adjustment|reversal` → Flows 17/18/20/21 (MFA; optional dual per ODR §50.9 — when configured, returns pending-approval shape §4) |
| Obligations | `POST /pending-reversals` → Flow 22 (MFA; evidence mandatory) · `POST /pending-reversals/evaluate` → existing Flow23 against AVAILABLE (ledger.reverse + MFA; §9) |
| Deposits | `POST /deposits/{ref}/resolve-on-behalf` → Flows 2/3/4/6 variants (`type: CONFIRM_EXACT|CONFIRM_CUSTOM|PNF`; CONFIRM types dual, PNF single; evidence rules `domains/07 §7`) |
| Withdrawals | `POST /withdrawals/{ref}/cancel` (staff cancel, §16.16-equivalent guard) · `/freeze` → Flow 13 · `/frozen/resolve` → Flows 14/15/16 (`verdict: PAID|UNPAID_REDIRECT|UNPAID_CANCEL`; all dual; PAID carries payout_reference) · `/resolve-post-payout-exception` (runbook-bound) |
| Accounts | approve/decline; staff manage/versions (`domains/04`) |
| Reasons | CRUD per `domains/11 §4–5` (action/impact edits MFA; protected rows: writable schema excludes action) |
| Config | routing/presence/ranking policy puts (version-guarded); ranking `POST /ranking/run-now` · override put |
| Fraud | rule CRUD; flag workflow transitions |
| Org | roles/overrides/users CRUD (boundary-intersected; no-self rules) |
| Emergency | `POST /emergency/activate|deactivate` (scope body incl. `scope_kind` AGENT / THRESHOLD (`block_above`/`block_below` string money) — RAIL is platform-only (`api/03`); frozen-exemption server-side, Spec §21; `domains/23 §2`) |
| Exports | `POST /reports/{id}/export` → async job (audited) |
| Dual-control inbox | `GET /approvals?status` · `POST /approvals/{id}/approve|reject` (§4) |
| **Funding requests** (CHG-0005, `domains/29 §7`) | `GET /funding-requests?status&kind&agent` (`funding_requests.view`; finance queue order = `review_sla_at`) · `POST /funding-requests/{ref}/claim-review` (`funding_requests.review`; SUBMITTED → UNDER_REVIEW, CAS) · `POST /funding-requests/{ref}/reject` (`funding_requests.review`; reason mandatory) · `POST /funding-requests/{ref}/approve` (`funding_requests.approve`, MFA; body: `{decision_reason, evidence_refs?}`; executes **Flow 17** (top-up) / **Flow 18** (cash-out, actor-path guards) in the commit that marks EXECUTED — or, where D-50.9/DEC-022 requires dual control, returns the §4 pending-approval shape and the second approver's `POST /approvals/{id}/approve` executes it; the requesting agent is never an approver; reviewer ≠ approver on cash-outs) |
| **Feature toggles** (CHG-0005, `domains/28 §6`) | `GET /features` (effective projection: boundary, tenant, dependencies, config) · `PUT /features/{key}` (`settings.features.edit`; body `{enabled, config?, version}`; MFA for money-adjacent keys; `VALIDATION_FAILED` on unmet dependency; `STALE_RESOURCE_VERSION`) |
| **Float control** (CHG-0005, `domains/26 §7`) | `GET /reports/float-control?period` (`reports.float_control.view`) · export via the Exports row (`reports.float_control.export`) |
| **Provider reversal cases** (CHG-0005, `domains/25 §4.3`) | `POST /deposits/{ref}/provider-reversal/resolve` (`verdict: AGENT_RECREDITED` — dual always, `ledger.reverse` + MFA, executes Flow 21 re-credit path; `verdict: NO_RECREDIT` — `fraud.flag_agent`-class case outcome + lifecycle action per `domains/02`) |


---

<a id="src011-s007"></a>

## SRC011-S007 — 4. Dual-control workflow shape (normative contract)

Original source lines 48–51. Mapping: section-level. Review queue: E2.05, U2.04. Basis: The normative response shape returns a pending approval and executes only through a distinct authorized checker with exact payload binding.

## 4. Dual-control workflow shape (normative contract)

Initiating a dual-classed mutation returns `202 {approval: {id, action_type, resource_ref, payload_summary, payload_hash, status: PENDING, expires_at}}` — nothing executed. A different permission-holder calls `POST /approvals/{id}/approve` (MFA step-up): server validates approver ≠ initiator (CHECK), permission, hash; then **executes the bound command in the same transaction** that marks EXECUTED (`security/03 §6`) and returns the executed resource. Reject/expiry paths return the closed approval. Re-initiation after payload change ⇒ new approval (hash-keyed). `frontend/03 §4` renders exactly this shape.


---

<a id="src011-s008"></a>

## SRC011-S008 — 5. Worked example — `POST /withdrawals/{ref}/frozen/resolve` (verdict PAID)

Original source lines 52–55. Mapping: section-level. Review queue: E7.08, U7.05. Basis: The verified-paid frozen-resolution example specifies approval, duplicate payout-reference rejection and audited failure settlement.

## 5. Worked example — `POST /withdrawals/{ref}/frozen/resolve` (verdict PAID)

**Permission:** `withdrawals.resolve_frozen_paid` + MFA. **Request:** `{"verdict":"PAID","payout_reference":"TB-88120","evidence_refs":["file:…"],"reason":"bank statement line 14"}` → `202` approval (§4). **Approval execution:** Flow 14 (registry insert — duplicate reference ⇒ execution fails with `EXTERNAL_REFERENCE_ALREADY_USED`; no financial mutation commits. A separate guarded audit settlement marks the unexecuted approval REJECTED with failure reason; the case stays frozen and raises a fraud signal, `domains/10 §8.3`). The generic approval catalog has no FAILED state. **Audit:** initiator+approver+evidence immutable.


---

<a id="src011-s009"></a>

## SRC011-S009 — 6. Cross-cutting

Original source lines 56–59. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Cross-cutting

Sensitive-read auditing on every `view_sensitive` access; all staff mutations return fresh resources; report exports produce tenant-prefixed artifacts with download re-auth (`security/04 §3.5`); no SaaS-scope route exists here (exclusivity audit's other half, `api/03 §2`).


---

<a id="src011-s010"></a>

## SRC011-S010 — 7. Tests / acceptance criteria

Original source lines 60–65. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Tests / acceptance criteria

*Emergency endpoints: fuzz includes PROCESSING rows — server must freeze (Flow 13, cause EMERGENCY), never cancel (P0-005/INV-017); EXCEPTION_* excluded entirely.*

Permission matrix per row (generated); dual-shape contract incl. self-approve/hash-drift/expiry/failed-execution; frozen-resolve trio incl. duplicate-reference failure; on-behalf trio; emergency frozen-exemption server test; sensitive-access audit emission; exclusivity audit. Acceptance: OpenAPI parity; `frontend/03` builds with zero out-of-catalog calls.


---

<a id="src011-s011"></a>

## SRC011-S011 — 8. Dependencies

Original source lines 66–69. Mapping: document-level fallback. Review queue: E4.01, E4.04, E6.06, E6.07, E7.01, E7.03, E7.08, E7.09, E8.04, E8.05, E8.06, E8.08, E10.04, E11.03, E12.02, E12.03, E12.05, E13.02, E13.03, E13.04, E13.05, E14.01, E14.03, E14.07, E15.03, U1.04, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U11.04, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies

`api/01/08/09`, `backend/03 §4`, `security/03`, `domains/02/04–11/15/20-equivalents`, `frontend/03`.


---

<a id="src011-s012"></a>

## SRC011-S012 — 9. Debt resolution and transfer corrections (CHG-0007)

Original source lines 70–101. Mapping: section-level. Review queue: E3.07, E13.03, E13.04, E13.05, E8.08, U3.04, U13.04, U13.05, U13.06, U8.07. Basis: The endpoint catalog includes permanent obligation evaluation, debt policy and write-off, external-recovery dispute and full transfer-correction commands.

## 9. Debt resolution and transfer corrections (CHG-0007)

Paths below have prefix `/backoffice/v1`. Reads are tenant-scoped, cursor-paginated and permission-filtered; all mutations require Idempotency-Key, resource/policy versions, safe exact-scale money and MFA where catalogued.

`policy_id`, approval `id` and policy/approval route `{id}` values are opaque `public_ref` UUID tokens (`api/01`); never expose their internal BIGINT keys. Server resolves them within the authenticated tenant. Case references remain `DWO-…`, external-recovery references `DWR-…` and transfer references `FT-…`. Versions are separate numeric optimistic-concurrency tokens, not entity identifiers.

| Endpoint | Contract / command | Permission |
|---|---|---|
| `POST /pending-reversals/evaluate` | `{agent_ref,operation_reference,reason}` →200 permanent receipt for EvaluateOutstandingObligations; full FIFO recovery from existing AVAILABLE, no synthetic credit; fresh staff intent requires fresh operation_reference | ledger.reverse + MFA |
| `GET /debt-writeoffs[/{ref}]` | case, original obligation, immutable notes, approval/recovery links; masked evidence links authorized separately | debt_writeoffs.view |
| `POST /pending-reversals/{ref}/writeoff` | `{policy_id,reason,evidence_refs}` → 201 OPEN case; amount/currency/original derived from obligation, never client overwritten | debt_writeoffs.propose |
| `POST /debt-writeoffs/{ref}/submit` | seal exact policy+evidence+full obligation payload →202 existing §4 approval shape | debt_writeoffs.propose + debt_writeoffs.approve as first approver |
| `POST /debt-writeoffs/{ref}/withdraw` | permitted unexecuted case →WITHDRAWN; settle approval in same commit | own proposer or debt_writeoffs.approve |
| `POST /debt-writeoffs/{ref}/notes` | append note/evidence; post-seal notes never mutate approved payload | debt_writeoffs.propose |
| `GET/POST /debt-resolution-policies` · `POST /debt-resolution-policies/{id}/submit` | create immutable versioned proposal; independent checker via `/approvals/{id}/approve`; incomplete loss evidence cannot enable | debt_writeoffs.policy.manage, always dual on policy activation/retirement |
| `POST /debt-resolution-policies/{id}/retire` | proposal to retire exact version →202 approval; no history deletion | debt_writeoffs.policy.manage |
| `POST /debt-writeoffs/{ref}/recoveries` · `POST /debt-recoveries/{ref}/submit` | full external receipt evidence proposal then dual approval; only explicit approved recovery policy; no float ledger write | debt_writeoffs.record_recovery |
| `POST /debt-recoveries/{ref}/withdraw` | settle unrecorded proposal + approval | own proposer or debt_writeoffs.record_recovery |
| `POST /debt-recoveries/{ref}/disputes` | `{version,reason,evidence_refs}` →200 immutable dispute annotation; RecordDebtRecoveryDispute; receipt remains RECORDED, live verification becomes DISPUTED, no ledger/receipt-field changes | debt_writeoffs.record_recovery + fresh MFA |
| `GET /float/transfers[/{ref}]` | both signed entries, relation and policy snapshots, correction link, recovery effects | float_transfers.view |
| `POST /float/transfers/{ref}/correction` | full original amount; swapped original accounts derived server-side; evidence/reason →correction draft | float_transfers.correct |
| `POST /float/transfers/{ref}/submit` | correction only, seal →202 dual approval; checker executes Flow25 correction variant | float_transfers.correct |
| `POST /float/transfers/{ref}/withdraw` | unposted correction + linked approval settled atomically | float_transfers.correct |

Execution uses existing `/approvals/{id}/approve`; rejection uses `/approvals/{id}/reject` and atomically settles the subject per its owner. Retryable APPROVED subjects use `POST /debt-writeoffs/{ref}/execute`, `/debt-recoveries/{ref}/execute`, `/float/transfers/{ref}/execute` with the same dangerous execution permission, fresh MFA and existing exact approved hash; no new authorization can be inferred from an old response. Execution-time policy, roles and limits are rechecked. Stale/expired approval cannot execute.

The staff evaluation response contains `{operation_reference,agent_ref,outcome,posted_items,stopped_at_obligation_ref,available_before,available_after,currency,executed_at}`. `outcome` is POSTED or NO_OP; ordered posted_items contain only authorized public obligation/ledger references and decimal-string full amounts. Stopped reference is null if no unpaid obligation remains. Persistent `obligation_evaluation_runs` binds the actor/account/canonical payload; a cached or cache-expired retry returns the same receipt, including a prior NO_OP. An operation_reference reused for changed input is rejected using the standard idempotency mismatch error. No obligation selector or arbitrary amount is accepted, and this command does not unfreeze the agent.

Debt fields/lifecycles: `domains/30`; transfer fields/lifecycles: `domains/31`. Reuse errors `api/09`; missing/incomplete policy and partial requests return VALIDATION_FAILED, not a queued financial action. Exactly one full recovery receipt per write-off; separate externally sourced evidence never substitutes for a bank API success. No platform bank-payment automation or cash-out settlement screen is added.

Recovery-dispute annotation uses Idempotency-Key plus receipt/projection version CAS and its permanent audit fact; cache-expired retries cannot create a second outcome. It requires no new dual approval to flag evidence as disputed. Changing a RECORDED receipt, replacing it, or restoring verified status through a dispute-resolution endpoint is disabled pending an explicit policy decision. Review notes/evidence may be appended to the linked case without modifying receipt amount, reference, recipient or recorded status.


---

<a id="src011-s013"></a>

## SRC011-S013 — 9.1 Manual statement correction

Original source lines 102–106. Mapping: section-level. Review queue: E14.03, E8.06, U14.06, U8.07. Basis: This section includes both evidence-backed statement correction and the final transfer-policy activation and risk-exception endpoints.

### 9.1 Manual statement correction

`POST /backoffice/v1/statements/{publication_id}/corrections` accepts `{revision,source_type,source_ref,source_version,reason,evidence_refs}` with `reports.statements.correct`, MFA and Idempotency-Key; it returns the existing202 dual approval envelope. The independent checker authorizes recapture from corrected authoritative records, never arbitrary replacement rows. Automatic proven source corrections use the service path and durable source-version dedup instead. Operation state and resulting revision are read from the statement publication; a prior FINAL revision remains available while replacement is pending. Permissions, lineage/scope and revision are rechecked at execution.

Transfer policies: `GET/POST /backoffice/v1/float/transfer-policies`, `POST /float/transfer-policies/{id}/approve|retire`. These versioned config commands require `settings.features.edit`+MFA; a risk-frozen-recipient exception returns202 `TRANSFER_POLICY_APPROVE` and needs the risk-authorized distinct checker in `security/03 §14.1`. No policy edit rewrites already posted transfers; unposted intents must reconfirm the current policy and recipient impact.
