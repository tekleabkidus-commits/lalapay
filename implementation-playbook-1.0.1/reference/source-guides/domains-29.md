# Source guide — domains/29

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md](../baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md). SHA-256: `b78f75a31a71fbf6ba5dfb73b06b1d7ac10fb0ed4efcb05aed9cd9ac5ca03674`.

Primary planning allocation: [E8](../../engineering/E08/README.md). Consuming work packages: [E2.07](../../engineering/E02/E2.07/README.md), [E8.03](../../engineering/E08/E8.03/README.md), [E8.04](../../engineering/E08/E8.04/README.md), [E8.05](../../engineering/E08/E8.05/README.md), [E8.09](../../engineering/E08/E8.09/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [E14.01](../../engineering/E14/E14.01/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U8.01](../../ui/U08/U8.01/README.md), [U8.02](../../ui/U08/U8.02/README.md), [U8.03](../../ui/U08/U8.03/README.md), [U8.04](../../ui/U08/U8.04/README.md), [U8.05](../../ui/U08/U8.05/README.md), [U8.06](../../ui/U08/U8.06/README.md), [U8.07](../../ui/U08/U8.07/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U18.03](../../ui/U18/U18.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC067-S001: Document preamble and metadata](#src067-s001)
- [SRC067-S002: DOMAINS 29 — AGENT FUNDING REQUESTS](#src067-s002)
- [SRC067-S003: Features `agent_topup_requests` and `agent_cashout_requests`: letting an agent ask for float in-platform, while the money still moves only by finance's hand](#src067-s003)
- [SRC067-S004: 1. Purpose](#src067-s004)
- [SRC067-S005: 2. Scope / Non-goals](#src067-s005)
- [SRC067-S006: 3. The request (normative)](#src067-s006)
- [SRC067-S007: 4. Lifecycle (normative)](#src067-s007)
- [SRC067-S008: 5. Approval executes the ledger flow (normative — the one money rule)](#src067-s008)
- [SRC067-S009: 6. Proof integrity (normative)](#src067-s009)
- [SRC067-S010: 7. Surfaces](#src067-s010)
- [SRC067-S011: 8. Reporting](#src067-s011)
- [SRC067-S012: 9. Toggle semantics (`domains/28 §5`)](#src067-s012)
- [SRC067-S013: 10. Authorization / Errors / Audit](#src067-s013)
- [SRC067-S014: 11. Adversarial](#src067-s014)
- [SRC067-S015: 12. Tests / acceptance criteria](#src067-s015)
- [SRC067-S016: 13. Open decisions](#src067-s016)
- [SRC067-S017: 14. Dependencies](#src067-s017)
- [SRC067-S018: 15. Approval-state compatibility and optional proof (CHG-0007)](#src067-s018)

<a id="src067-s001"></a>

## SRC067-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/29
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---


---

<a id="src067-s002"></a>

## SRC067-S002 — DOMAINS 29 — AGENT FUNDING REQUESTS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 29 — AGENT FUNDING REQUESTS

---

<a id="src067-s003"></a>

## SRC067-S003 — Features `agent_topup_requests` and `agent_cashout_requests`: letting an agent ask for float in-platform, while the money still moves only by finance's hand

Original source lines 11–17. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Features `agent_topup_requests` and `agent_cashout_requests`: letting an agent ask for float in-platform, while the money still moves only by finance's hand

**Classification:** NORMATIVE. Normative owner of: the funding-request workflow (§3–§4), the approval→execution coupling and its guards (§5), proof integrity (§6), surfaces and authorization (§7, §9), reporting dimensions (§8), and the request-side abuse controls. Money mechanics: **`backend/04` Flows 17 and 18, verbatim reuse — no new flow** (the funding-request actor path is recorded there). Schema: `database/02 §5.16` (`float_funding_requests`), index `database/10 §4` R22. Toggles: `domains/28 §3` keys `agent_topup_requests`, `agent_cashout_requests`. Permissions: `security/13 §4/§7` (`funding_requests.view|review|approve|create`). Files: `backend/09` (`proof` class).
**Source requirements:** Spec §8.3 (prepayment model), §8.4 (top-up/deduction record set; "direct overwrite prohibited"), §8.5, §15.1 (allowance-chain pattern), §22.3 (staff-risk signals), §46.2 (AVAILABLE never negative), §50.2/§50.9 (D-50.2 staff funding remains available; optional direct transfers are owned by domains/31; D-50.9 dual thresholds); `spec/ERRATA-V4.4.md` entry 12 (addition — §8.4 describes staff-keyed operations only, with the bank slip sent outside the platform); audit INV-014 (`operation_reference` Kind-2).

---


---

<a id="src067-s004"></a>

## SRC067-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Spec §8.4 makes the agent's bank slip travel over Telegram and the finance user's memory. Nothing links the slip to the ledger entry it justified, nothing measures how long an agent waited for float, and a cash-out ("please pay me back part of my prepaid float") has no structured path at all. This document gives both directions a request that carries the evidence, is reviewed in a queue with an SLA, and — on approval — executes the *existing* top-up or deduction flow in the same commit that closes the request. The agent asks; finance moves the money; the ledger sees exactly what it saw before.


---

<a id="src067-s005"></a>

## SRC067-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: request lifecycle, review/approval, execution coupling, cash-out preconditions, proof integrity, surfaces, toggles, authorization, reporting, fraud, tests. Not in scope: the ledger semantics of `ADMIN_TOPUP`/`ADMIN_DEDUCTION` (`domains/05 §6.4–6.5`), the dual-control mechanism (`database/02 §5.13`, `database/07 §5`), parent→sub-agent transfers (D-50.2; separate optional flow in `domains/31`; a sub-agent's funding request still uses tenant staff funding), off-platform settlement of the tenant↔agent money (the tenant's bank; `domains/26` reconciles it), commission.


---

<a id="src067-s006"></a>

## SRC067-S006 — 3. The request (normative)

Original source lines 26–34. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. The request (normative)

A **funding request** is a non-financial workflow row (`float_funding_requests`) with `kind ∈ {TOPUP, CASHOUT}`, an `amount` at currency scale (`backend/11`), the agent's stated off-platform reference (`agent_bank_ref` — the transfer/slip id the agent says they used or want paid to), an optional-by-config proof object, and an immutable `payload_hash` **sealed at submission** over `(kind, amount, currency, agent_bank_ref, proof_digest)`. Sealing is only possible because the digest already exists: the upload step persists the proof and returns its content digest synchronously (`backend/09 §5` digest rule, RV-002 — proof objects are byte-stable after persist; the scan never rewrites them), so submission carries the authoritative digest even while the scan is still pending. A request can never be submitted with a proof still uploading; scan state gates **review**, not submission, and `QUARANTINED` auto-rejects (`rejection_resubmittable = false`, §6). Rules:

1. **One open request per agent per kind** (`ux_ffr_one_open_per_agent_kind`, statuses SUBMITTED/UNDER_REVIEW/APPROVED) — an agent who wants a different amount withdraws the open request and submits a new one; requests are never edited (the hash makes an edit unrepresentable — §6).
2. **Entry conditions:** feature effective for the tenant *and* the agent (`domains/28 §4` Layer 3 allowance `funding_requests.create`); agent lifecycle per the `domains/02 §3` matrix (ACTIVE; SUSPENDED may submit **cash-out only** — offboarding, DEC-022); no agent-scoped emergency stop (`domains/23 §3.1`); amount within the per-key `tenant_features.config` bounds (`min_amount`/`max_amount`, string money) where the tenant set them; for cash-outs the *advisory* check `AVAILABLE ≥ amount` renders in the wizard but is not a submission guard (the binding check is at execution, §5).
3. **`review_sla_at`** is snapshotted at submission from `tenant_settings.funding_request_review_sla_seconds` (DEC-022 interim 4 h; Spec §2.6 — later setting changes affect new requests only).
4. A request never reserves, holds, or blocks float: AVAILABLE, exposures, holds, and routing are untouched by its existence (it is not in the `backend/04 §6` closed list and must never be added to it).


---

<a id="src067-s007"></a>

## SRC067-S007 — 4. Lifecycle (normative)

Original source lines 35–60. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Lifecycle (normative)

```text
SUBMITTED ──→ UNDER_REVIEW ──→ APPROVED ──→ EXECUTED        [terminal]
    │              │              │  │
    │              │              │  ├──→ REJECTED           [terminal]  (RV-003)
    │              │              │  ├──→ WITHDRAWN          [terminal]  (agent; RV-003)
    │              │              │  └──→ UNDER_REVIEW       (dual-approval expiry; system — RV-003)
    │              │              (APPROVED = dual pending only; single-approver
    │              │               approvals go UNDER_REVIEW → EXECUTED in one commit)
    │              └──→ REJECTED                             [terminal]
    └──→ WITHDRAWN (agent, from SUBMITTED or UNDER_REVIEW)  [terminal]
```

| Transition | Actor · permission | CAS predicate | Effects |
|---|---|---|---|
| `→ SUBMITTED` | agent · allowance `funding_requests.create` (MFA step-up, same floor as manual deposits — DEC-011) | insert; unique-open index | proof row bound; `payload_hash`, `review_sla_at` set; outbox `funding_request.submitted` (finance queue realtime) |
| `SUBMITTED → UNDER_REVIEW` | staff · `funding_requests.review` | `status='SUBMITTED'` | `reviewer_id` set; the reviewer may not approve a **cash-out** they claimed (SoD rule 7, `security/13 §5`) |
| `SUBMITTED\|UNDER_REVIEW\|APPROVED → WITHDRAWN` | agent (own) | `status IN ('SUBMITTED','UNDER_REVIEW','APPROVED')` | from `APPROVED` the same commit CAS-cancels the linked `dual_approval_requests` row (`PENDING → REJECTED` with settlement reason `REQUEST_WITHDRAWN`) so a late second approval finds nothing to execute (RV-003); proof retained; reviewer notified |
| `SUBMITTED\|UNDER_REVIEW\|APPROVED → REJECTED` | staff · `funding_requests.review` | `status IN ('SUBMITTED','UNDER_REVIEW','APPROVED')` | `decision_reason` mandatory; `rejection_resubmittable` set (R4-002; `false` ⇒ blocklist row, §6); from `APPROVED` the same commit CAS-cancels the linked dual-approval row (RV-003 — an agent gone BLOCKED, an unpayable amount, or a stale request is rejectable, never stuck); agent notified; proof retained as evidence |
| `SUBMITTED\|UNDER_REVIEW → APPROVED` (dual required) | staff · `funding_requests.approve` (MFA) | same ∧ (no proof permitted by configuration OR supplied proof `AVAILABLE`) | creates the `dual_approval_requests` row (`action_type = FUNDING_REQUEST_APPROVE`, `payload_hash` = the request's hash); the *second* distinct approver's approval executes §5 |
| `APPROVED → UNDER_REVIEW` | system (scheduler, `backend/05 §7` dual-expiry scan) | `status='APPROVED'` ∧ linked approval row expired | approval row marked EXPIRED; request returns to the queue with the expiry recorded; `review_sla_at` untouched (RV-003) |
| `UNDER_REVIEW\|APPROVED → EXECUTED` | staff · `funding_requests.approve` (MFA) — **never the requesting agent** | `status IN ('UNDER_REVIEW','APPROVED')` ∧ `payload_hash` match ∧ (dual ⇒ linked approval row `FOR UPDATE` in status APPROVED — a REJECTED/EXPIRED row can never execute) | **the Flow 17 / Flow 18 closure** (§5): ledger entry + `executed_ledger_entry_id` + `executed_at` in the same commit; outbox `funding_request.executed` + `agent.float_changed` |

Any pair not drawn is illegal (`INVALID_STATE_TRANSITION`, zero side effects); `EXECUTED` is reachable **only** through the flow closure — there is no "mark executed" command. Every exit from `APPROVED` (execute, reject, withdraw, expiry-return) races on the request-row CAS **and** atomically settles the linked `dual_approval_requests` row in the same commit, so exactly one outcome wins and a late second approval always finds a non-PENDING approval row (RV-003; `qa/06` R43). Review-SLA breach never transitions anything (`backend/05 §7` scan alerts only). An execution failure (guard rejection) leaves the request in its pre-execution status — now rejectable from `APPROVED` too.


---

<a id="src067-s008"></a>

## SRC067-S008 — 5. Approval executes the ledger flow (normative — the one money rule)

Original source lines 61–70. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Approval executes the ledger flow (normative — the one money rule)

Approval and execution are **one commit**, on the `backend/04` pattern that dual approvals already use (`database/07 §5`): inside Flow 17 (TOPUP) or Flow 18 (CASHOUT) the closure locks the agent float account (position 2), re-reads the request `FOR UPDATE`, CAS-guards its status, verifies `payload_hash` against the amounts it is about to post, appends the ledger row with `operation_reference = 'FFR-' + reference` (`ux_ledger_operation_ref` — a replayed approval, even after the idempotency cache expires, appends nothing), sets the request `EXECUTED` with `executed_ledger_entry_id` (UNIQUE) and `executed_at`, writes audit/state/outbox rows, and commits. Spec §8.4's record set (before/after balance, actor, IP, device, bank reference, reason) is written by the flow exactly as for a staff-keyed operation; `agent_bank_ref` becomes the entry's bank reference and `evidence_refs` carries the proof key.

**Thresholds (D-50.9, unchanged; DEC-022 restates the interim):** a top-up request is single-approver (with full audit) below any configured top-up threshold and dual above it; a cash-out is an `ADMIN_DEDUCTION` and is dual at the interim threshold 0 (every cash-out dual). **The requesting agent never counts as an approver** — structurally, since agents hold no staff identity (`security/03 §7`), and by the distinct-approver CHECK for the dual pair.

**Cash-out preconditions — Flow 18 actor-path guards** (evaluated under the account lock, in order; recorded in `backend/04` Flow 18): (1) agent lifecycle ∉ {`BLOCKED`, `RISK_FROZEN`}; (2) zero `OUTSTANDING` PendingReversals (`domains/06`); (3) with tenant setting `funding_full_cashout_only` ON: zero ACTIVE exposures and holds and `amount = ledger_balance` (the agent leaves with everything or nothing — an offboarding posture); (4) the existing `AVAILABLE ≥ amount` guard (`backend/04 §6` item 4). Failure ⇒ the approval fails (`INSUFFICIENT_AVAILABLE_FLOAT` / `INVALID_STATE_TRANSITION` with the guard named), the request stays `UNDER_REVIEW`/`APPROVED` for finance to retry or reject — never queued, never partially posted. A cash-out is money the tenant then pays the agent **outside** the platform (Spec §8.4 symmetry); the ledger records the deduction, `domains/26` ties it to the tenant's bank records via the bank reference.

**Top-up on a RISK_FROZEN agent:** the request path is refused (`domains/02 §3`), but finance may still top up by the staff-keyed Flow 17 (credits feed Flow 23) — the request is a convenience, not the only door.


---

<a id="src067-s009"></a>

## SRC067-S009 — 6. Proof integrity (normative)

Original source lines 71–78. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Proof integrity (normative)

- Proofs go through the `backend/09` Files pipeline (`proof` class, `entity_type = funding_request`); a request with a proof is reviewable only when that proof is `AVAILABLE` (scan passed); a permitted proofless request skips this file-state guard; a `QUARANTINED` proof rejects the request automatically with a security signal.
- **Digest dedup:** the upload-persist step records the object's authoritative content digest; scanning verifies the same byte-stable object; `ux_ffr_proof_digest (tenant_id, proof_digest)` over rows in `SUBMITTED/UNDER_REVIEW/APPROVED/EXECUTED` makes it structurally impossible for one proof to back more than one live or executed request; a rejected insert is signal S22 (`domains/15`) and the agent sees "this proof was already used". A proof becomes reusable only once every prior request carrying it is `WITHDRAWN` or `REJECTED` **with `rejection_resubmittable = true`** (R4-002 — a timing rejection such as "transfer not yet visible, resubmit tomorrow" must not burn a legitimate slip). `rejection_resubmittable = false` is **enforced, not advisory** (RV-005): the rejecting commit inserts the digest into `funding_proof_blocklist (tenant_id, proof_digest)` (`database/02 §5.16`), and every submission takes `pg_advisory_xact_lock(hashtext(tenant_id||':proofdigest:'||digest))` — as does the blocklisting rejection — then checks the blocklist inside the transaction, so a blocked digest is rejected at submission (`VALIDATION_FAILED`, `fields.proof = 'PROOF_BLOCKED'`, tenant-wide, any agent) with no race against a concurrent rejection (`qa/06` R44); a resubmission (same digest, any agent) is rendered to the reviewer with the digest-match flag listing every prior request and its outcome, and cross-agent reuse of a rejected proof is S22 with elevated severity. Digest equality against deposit proof objects is signal S23 (flag-only).
- **No OCR-as-truth:** the amount on the proof is never parsed automatically; the reviewer compares by eye and the approver attests by MFA. Any future assistive extraction is advisory rendering only.
- **Immutable payload:** `payload_hash` binds kind, amount, currency, bank reference, and proof digest at submission; the approve command re-computes and compares before posting; a mismatch (a tampered row, a swapped proof key) fails the approval (`DUAL_APPROVAL_INVALID`-class) and raises an S-event. Changing anything = withdraw + new request.
- Cadence/amount-pattern signals (request frequency, round-number clustering, top-up adjacent to upward customizations — the S5 join, per-staff approval concentration on one agent) are S22 (`domains/15`): flag-only; lifecycle consequences via cases.


---

<a id="src067-s010"></a>

## SRC067-S010 — 7. Surfaces

Original source lines 79–85. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Surfaces

- **Agent portal** (`frontend/02 §6A`): request wizard (kind → amount/bank ref/proof → review → MFA → submit), status timeline, withdraw while open; float changes are rendered only from `agent.float_changed` after EXECUTED. **Agent API:** `api/04 §3` (`POST /agent/v1/funding-requests`, `/{ref}/withdraw`, `GET`).
- **Backoffice** (`frontend/03 §3` "Funding Requests queue"): queue ordered by `review_sla_at`, claim-for-review, evidence viewer, approve/reject with reason, dual inbox integration. **Backoffice API:** `api/05 §3`.
- **Notifications:** outbox `funding_request.*` events (`domains/17 §3`) → agent channel (status changes) and staff finance queue realtime; review-SLA breach alert tier (`backend/05 §7`); Telegram per the agent's preferences (`domains/16`).
- **Health:** queue depth and oldest-open age per tenant (`operations/02` gauge family).


---

<a id="src067-s011"></a>

## SRC067-S011 — 8. Reporting

Original source lines 86–89. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Reporting

The Funding family (`domains/20 §3`) gains request-level dimensions: request → entry linkage (every EXECUTED request to its `FFR-` entry), review SLA attainment, rejection reasons, proof coverage (requests with/without proof, with/without `agent_bank_ref`), time-to-execute. KPI exclusion is unchanged: funding is never a performance input (`domains/14 §3`), and the tenant control statement (`domains/26 §4`) counts the resulting `ADMIN_TOPUP`/`ADMIN_DEDUCTION` entries exactly as staff-keyed ones — the bank-reference coverage gauge there *improves* because requests carry the reference by construction.


---

<a id="src067-s012"></a>

## SRC067-S012 — 9. Toggle semantics (`domains/28 §5`)

Original source lines 90–93. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Toggle semantics (`domains/28 §5`)

Both keys: boundary enableable, SaaS default **OFF** (money-adjacent), agent allowance required (`funding_requests.create`), dependencies: Files pipeline (`agent_topup_requests`); `agent_cashout_requests` additionally depends on `agent_topup_requests` being enableable in the boundary (it reuses the framework tables) — enabling cash-out with top-up excised ⇒ `VALIDATION_FAILED` naming the dependency. **OFF ⇒ no new requests** from agents (`FEATURE_DISABLED`, uniform); the wizard disappears from the portal. **What continues when OFF:** SUBMITTED/UNDER_REVIEW/APPROVED requests remain reviewable and *approvable* — finance may still execute or reject them. *Justification:* the control on money movement is the money-moving permission plus MFA/dual control, not the feature; the feature only gates **agent entry** (`domains/28 §5.1`), and turning it OFF must never strand a request whose proof and approval work are already done (the same principle that lets a frozen-review case resolve during an emergency). Evaluation is live at each action (`domains/28 §5.2`); nothing is snapshotted except `review_sla_at`. Emergency agent-stop (`domains/23 §3.1`) refuses new requests independently of the toggle.


---

<a id="src067-s013"></a>

## SRC067-S013 — 10. Authorization / Errors / Audit

Original source lines 94–97. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Authorization / Errors / Audit

Permissions per `security/13 §4`: `funding_requests.view` (FIN, AGM, SUP, RSK, RPT, RO, OWN, ADM), `funding_requests.review` (FIN, AGM, SUP, OWN), `funding_requests.approve` (FIN, OWN — dangerous, MFA, dual per §5; implies the money-moving capability for that request only, without granting `agents.topup_balance`/`agents.deduct_balance` generally), agent allowance `funding_requests.create`. SoD: `security/13 §5` rule 7. Errors: `FEATURE_DISABLED`, `VALIDATION_FAILED`, `INVALID_STATE_TRANSITION`, `INSUFFICIENT_AVAILABLE_FLOAT`, `DUAL_APPROVAL_REQUIRED`/`DUAL_APPROVAL_INVALID`, `MFA_REAUTH_REQUIRED`, `SERVICE_UNAVAILABLE` (emergency stop) — all existing codes (`api/09`). Audit: every transition writes an audit row in-commit (actor, before/after status, reason, proof key, IP/device); the execution audit is the Flow 17/18 audit row itself, linked by `executed_ledger_entry_id`.


---

<a id="src067-s014"></a>

## SRC067-S014 — 11. Adversarial

Original source lines 98–116. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Adversarial

| Attack | Layers (each independent) |
|---|---|
| Two approvers approve concurrently | (1) request row `FOR UPDATE` + CAS `status`; (2) `executed_ledger_entry_id UNIQUE`; (3) `ux_ledger_operation_ref` on `'FFR-'‖reference` — R35 |
| Second approval lands after reject/withdraw/expiry of an APPROVED request | (1) the exit commit CAS-settled the approval row (REJECTED/EXPIRED) — execution requires it `FOR UPDATE` in APPROVED; (2) request-row CAS no longer in an executable status; (3) audit pairs the settle and the refused approval — R43 (RV-003) |
| Proof digest unbound at submission (slow scan / re-encode) | (1) digest computed synchronously at persist over byte-stable bytes — submission without it is impossible (`backend/09 §5`, RV-002); (2) `payload_hash` re-verified at approval against the same stored digest; (3) scan gates review, and QUARANTINED auto-rejects with blocklist |
| Approval replayed after the idempotency cache expired | (1) `ux_ledger_operation_ref` (permanent Kind-2); (2) CAS finds `EXECUTED`; (3) `dual_approval_requests` row already EXECUTED — R36 |
| Proof reused across agents / requests | (1) `ux_ffr_proof_digest` (tenant-scoped structural over live/executed rows — one proof, one executed request, ever); (2) `funding_proof_blocklist` + advisory-lock check rejects non-resubmittable digests at submission (RV-005, R44); (3) S22/S23 signals + the reviewer's digest-match flag listing every prior request and outcome — R39 |
| Amount edited after proof upload | (1) requests are immutable — no edit command exists; (2) `payload_hash` re-verified at approval; (3) the ledger amount comes from the row the approver saw (same commit) |
| Cash-out racing a deposit confirmation on the same float | (1) account lock serializes (Flow 18 under `backend/04 §5`); (2) `AVAILABLE ≥ amount` guard; (3) `agent_float_accounts` CHECK ≥ 0 + reconciliation AVAILABLE recomputation — R37 |
| Cash-out for a RISK_FROZEN / BLOCKED agent | (1) `domains/02 §3` matrix at submission; (2) Flow 18 lifecycle + zero-OUTSTANDING guard under the lock at execution; (3) invariant §46.5.3 tests + obligation suite — R38 |
| Finance user approves their own agent's request (collusion) | (1) requester has no staff identity — cannot be `decided_by`; (2) reviewer ≠ approver for cash-outs (app guard) + distinct-approver CHECK for dual; (3) `SOD_CONFLICT` event (`security/13 §5` rule 7) + S22 approval-concentration signal |
| Forged / doctored proof | (1) malware scan before review; (2) no OCR-as-truth — human comparison + MFA attestation; (3) `domains/26` bank-reference tie surfaces unreconciled top-ups |
| Request spam to flood the finance queue | (1) one open request per kind; (2) allowance revocable per agent; (3) S22 cadence signal; feature OFF stops entry |
| Toggle flipped OFF mid-review to "hide" a request | (1) entry-gating only — existing rows remain visible/approvable (§9); (2) audit trail of the toggle change; (3) queue metrics unaffected by the toggle |

Every attack: ≥ 2 independent layers (`security/05 §3`); catalog row A22 (`security/05 §2`).


---

<a id="src067-s015"></a>

## SRC067-S015 — 12. Tests / acceptance criteria

Original source lines 117–120. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Tests / acceptance criteria

`qa/04`: lifecycle pair coverage; `EXECUTED` only via the flow closure. `qa/05`: exactly one ledger entry per EXECUTED request and zero for every other status; entry amount/type match; `FFR-` reference; replay appends nothing; cash-out never posts against insufficient AVAILABLE or OUTSTANDING obligations. `qa/06`: R35–R39. `qa/09`: authz matrix incl. SoD and MFA; allowance OFF ⇒ `FEATURE_DISABLED`. `qa/10`: agent wizard + finance queue journeys. Toggle matrix per `domains/28 §9` (OFF ⇒ no submission; existing review continues). Acceptance: no code path writes a ledger row from this module except through the Flow 17/18 closures (architecture test, `implementation/02` dependency lint); `database/02 §5.16` constraints each have a violation test.


---

<a id="src067-s016"></a>

## SRC067-S016 — 13. Open decisions

Original source lines 121–124. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Open decisions

`OPEN BUSINESS DECISION (DEC-022)` — review SLA (interim 4 h), dual thresholds (interim: D-50.9 unchanged — cash-outs always dual), SUSPENDED cash-out eligibility (interim: allowed), `funding_full_cashout_only` default (interim: OFF). Related: D-50.2 (`domains/31` adds optional direct transfers; funding requests still go to tenant staff), D-50.9 (thresholds), D-50.8 (proof retention class).


---

<a id="src067-s017"></a>

## SRC067-S017 — 14. Dependencies

Original source lines 125–128. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Dependencies

`backend/04` Flows 17/18/23 (+ §30.1/§30.2 rows), `backend/05 §7`, `backend/09`, `database/02 §5.13/§5.16/§6`, `database/03 §4`, `database/07 §5`, `database/10 §4` R22, `domains/02/05/06/14/15/16/17/20/23/24/26/28`, `api/04/05/08/09`, `security/03/05/13`, `frontend/02/03/08`, `qa/04/05/06/09/10`, `operations/03/04`, `spec/ERRATA-V4.4.md` entry 12.


---

<a id="src067-s018"></a>

## SRC067-S018 — 15. Approval-state compatibility and optional proof (CHG-0007)

Original source lines 129–133. Mapping: document-level fallback. Review queue: E2.07, E8.03, E8.04, E8.05, E8.09, E12.01, E14.01, U1.05, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U14.03, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Approval-state compatibility and optional proof (CHG-0007)

The linked approval uses the actual `database/02 §5.13` state set. Withdrawal/rejection settles PENDING (or an unexecuted APPROVED approval) to REJECTED with a typed audit reason; expiry settles PENDING to EXPIRED. The funding request keeps its own WITHDRAWN/REJECTED outcomes. There is no `PENDING_APPROVAL` or `CANCELLED` approval-table value. All endpoints and workers take the same ordered request/account/approval locks specified by `backend/04 §5`, with proof advisory lock before rows if a rejection blocklists a digest. Quarantine rejects and blocklists under that same protocol.

No-proof submission is permitted only by the applicable proof configuration; sealed payload contains a canonical null digest and approval does not require a nonexistent AVAILABLE file. Supplied proofs always use the authoritative tenant-owned file-row digest, never a client-asserted digest. Evidence/reason requirements on financial approval remain unchanged. Existing manual cash-out process remains unchanged; no bank-payment settlement workflow is introduced.
