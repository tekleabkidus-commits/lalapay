# Source guide — domains/02

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/02-AGENTS.md](../baseline-2.1.0/docs-engineering/domains/02-AGENTS.md). SHA-256: `06ca7c76abeb69ee840f87dd0c6e64b4e082067e925f856baa3e9a785cab62f1`.

Primary planning allocation: [E4](../../engineering/E04/README.md). Consuming work packages: [E3.06](../../engineering/E03/E3.06/README.md), [E4.01](../../engineering/E04/E4.01/README.md), [E4.02](../../engineering/E04/E4.02/README.md), [E4.06](../../engineering/E04/E4.06/README.md), [E7.07](../../engineering/E07/E7.07/README.md), [E10.03](../../engineering/E10/E10.03/README.md), [E13.02](../../engineering/E13/E13.02/README.md), [E15.03](../../engineering/E15/E15.03/README.md), [U4.01](../../ui/U04/U4.01/README.md), [U4.02](../../ui/U04/U4.02/README.md), [U4.03](../../ui/U04/U4.03/README.md), [U4.04](../../ui/U04/U4.04/README.md), [U4.05](../../ui/U04/U4.05/README.md), [U13.02](../../ui/U13/U13.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC040-S001: Document preamble and metadata](#src040-s001)
- [SRC040-S002: DOMAINS 02 — AGENTS](#src040-s002)
- [SRC040-S003: Agent lifecycle, transition governance, and the status × transaction disposition matrix](#src040-s003)
- [SRC040-S004: 1. Purpose](#src040-s004)
- [SRC040-S005: 2. Lifecycle (normative)](#src040-s005)
- [SRC040-S006: 3. Status × transaction disposition matrix (normative)](#src040-s006)
- [SRC040-S007: 4. Onboarding & identity](#src040-s007)
- [SRC040-S008: 5. Authorization / Errors / Concurrency](#src040-s008)
- [SRC040-S009: 6. Audit & observability](#src040-s009)
- [SRC040-S010: 7. Edge cases](#src040-s010)
- [SRC040-S011: 8. Tests / acceptance criteria](#src040-s011)
- [SRC040-S012: 9. Dependencies / implementation notes](#src040-s012)

<a id="src040-s001"></a>

## SRC040-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/02
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---


---

<a id="src040-s002"></a>

## SRC040-S002 — DOMAINS 02 — AGENTS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 02 — AGENTS

---

<a id="src040-s003"></a>

## SRC040-S003 — Agent lifecycle, transition governance, and the status × transaction disposition matrix

Original source lines 11–17. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Agent lifecycle, transition governance, and the status × transaction disposition matrix

**Classification:** NORMATIVE. Normative owner of: the five-status lifecycle, transition permission rules, and the status × transaction disposition matrix that every flow's lifecycle guard consumes. Session coupling: `backend/08 §4`. RISK_FROZEN obligations: `domains/06`. Freeze fan-out: `domains/10 §8`. Table: `database/02 §5.2`.
**Source requirements:** Spec §3 (all), §39.18–39.23, §46.5.3–4; V4 lifecycle addition; V4.2 §17.3 correction lineage.

---


---

<a id="src040-s004"></a>

## SRC040-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make agent status a single, precisely consumed truth: who may change it, what each status permits per transaction family, and what happens to in-flight work at every change — so no flow ever improvises a lifecycle rule.


---

<a id="src040-s005"></a>

## SRC040-S005 — 2. Lifecycle (normative)

Original source lines 22–46. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Lifecycle (normative)

```text
PENDING      created, not yet activated. No routing, no portal actions beyond
             onboarding/profile; funding (top-up) PERMITTED (domains/05 §12).
ACTIVE       full participation per grants.
SUSPENDED    temporary operational pause (staff-chosen or policy).
BLOCKED      severe/terminal restriction (misconduct, offboarding).
RISK_FROZEN  financial-integrity freeze; entered ONLY via PendingReversal
             creation (Flow 22) or explicit risk action; exit ONLY via
             agents.release_risk_freeze with zero outstanding obligations.
```

Transition permission matrix:

| From → To | Permission | Notes |
|---|---|---|
| PENDING → ACTIVE | `agents.activate` | onboarding checklist gate (account, credentials, Telegram optional) |
| ACTIVE ⇄ SUSPENDED | `agents.suspend` / `agents.activate` | reversible; reason mandatory |
| any → BLOCKED | **`agents.block`** | dangerous; reason+evidence; effectively one-way (unblock is a SaaS-escalated exception procedure, audited) |
| any → RISK_FROZEN | **`agents.risk_freeze`** or system (Flow 22) | reason+evidence |
| RISK_FROZEN → prior | **`agents.release_risk_freeze`** | zero-outstanding validated in-transaction (`domains/06 §6.4`) |

**Fraud-workflow restriction (normative):** automated fraud workflows may set only BLOCKED or RISK_FROZEN — never activate/unsuspend (privilege direction is one-way for automation; Spec §3.5). Write-off (`domains/30`) never automatically changes lifecycle; zero OUTSTANDING after full recovery or approved write-off only satisfies the financial precondition for a separately authorized release, with unrelated restrictions preserved. Every transition: CAS on current status, audit with reason, `agent.status_changed` outbox (drives session revocation, freeze fan-out, notifications).


---

<a id="src040-s006"></a>

## SRC040-S006 — 3. Status × transaction disposition matrix (normative)

Original source lines 47–72. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Status × transaction disposition matrix (normative)

The single table every lifecycle guard implements. "In-flight" = work already bound to the agent at the moment of change. **System override rule:** started provider operations always run to completion regardless of status (Spec §3.6) — status gates *actor actions* and *new bindings*, never provider finality.

| Capability | PENDING | ACTIVE | SUSPENDED | BLOCKED | RISK_FROZEN |
|---|---|---|---|---|---|
| New deposit routing | ✗ | ✓ | ✗ | ✗ | ✗ |
| New withdrawal assignment | ✗ | ✓ | ✗ | ✗ | ✗ |
| Act on AWAITING_PAYMENT deposit (none exists pre-ACTIVE) | — | ✓ | ✓ (existing window runs; expiry normal) | window runs; expiry normal; no agent actions | as BLOCKED |
| Confirm/PNF a PAYMENT_SUBMITTED deposit | — | ✓ | ✓ (may complete already-submitted work) | ✗ → staff resolve-on-behalf required (`domains/07 §7`) | ✗ → resolve-on-behalf; resulting DEBIT posts normally (hold conversion sanctioned, `domains/06 §5`) |
| Withdrawal AGENT_ASSIGNED (not yet PROCESSING) | — | ✓ act | ✓ act (with §16.16 guard on destructive) | system redirect via `AGENT_UNAVAILABLE_SYSTEM` (Flow 9) | system redirect |
| Withdrawal PROCESSING | — | ✓ act | ✓ act (incl. claim) | → FROZEN_FOR_REVIEW (Flow 13) | → FROZEN_FOR_REVIEW |
| Withdrawal PAYOUT_CLAIMED+ | — | system completes | system completes | system completes | system completes; credit enters obligation evaluation (Flow 23) |
| Create manual deposit | ✗ | ✓ (with grant) | ✗ | ✗ | ✗ |
| Submit funding request (`domains/29`, CHG-0005) | ✗ | ✓ (with allowance) | **cash-out only** (offboarding, DEC-022) | ✗ | ✗ |
| Have a funding request executed by finance | ✗ | ✓ | ✓ (cash-out; top-up per finance discretion) | ✗ (top-up = staff ledger op still allowed above; request path refused) | ✗ (Flow 18 guard; top-up request path refused) |
| Receive float top-up / staff ledger ops | ✓ | ✓ | ✓ | ✓ (collection/correction) | ✓ (credits feed Flow 23) |
| Send normal parent-to-child float transfer (`domains/31`) | ✗ | ✓ explicit feature/permission/allowance + zero outstanding debt | ✗ | ✗ | ✗ |
| Receive normal parent-to-child transfer | ✗ | ✓ | ✗ | ✗ | only with approved transfer policy opt-in; credit feeds Flow 23 |
| Staff full transfer correction (`domains/31 §6`) | account correction rules | account correction rules | account correction rules | account correction rules | source must have zero outstanding debt; incoming credit feeds Flow 23 |
| Portal login | onboarding-only surface | ✓ | ✓ (read + permitted completions) | ✗ (sessions revoked) | ✗ (sessions revoked) |
| Presence eligibility | ✗ | per `domains/13` | forced ineligible | forced ineligible | forced ineligible |
| New exposures/holds against float | ✗ | ✓ | ✗ | ✗ | ✗ (invariant §46.5.3) |

Interpretation fixed here (flagged): SUSPENDED retains **completion rights on already-submitted work** (deposits at PAYMENT_SUBMITTED; withdrawals already assigned/processing) because the counterparty's money is in motion and the agent is the only honest completer — while receiving nothing new. BLOCKED/RISK_FROZEN lose all actor rights; their in-flight work moves via the system/staff paths above so nothing strands (Spec §3.6's "blocked agents with unresolved transactions must have explicit dispositions").


---

<a id="src040-s007"></a>

## SRC040-S007 — 4. Onboarding & identity

Original source lines 73–76. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Onboarding & identity

Creation (`agents.create`) → PENDING with profile, credentials issuance (`backend/08`), optional Telegram link (`domains/16`), payment-account setup+approval (`domains/04`), optional pre-funding → activation gate verifies minimum viability (≥1 ACTIVE approved account for at least one enabled method is required for deposit-routing eligibility but not for activation itself — activation ≠ routability; routability is `domains/12` eligibility). Sub-agent flag + parent set via `domains/03`.


---

<a id="src040-s008"></a>

## SRC040-S008 — 5. Authorization / Errors / Concurrency

Original source lines 77–80. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Authorization / Errors / Concurrency

Transitions per §2 matrix; all status writes CAS-guarded (concurrent staff actions: one wins, second gets `INVALID_STATE_TRANSITION`); flows read the agent row **under their own locks** where the status participates in financial guards (routing, manual deposits, Flow 23's RISK_FROZEN read) — never from cache (H10). When a lifecycle/release operation needs both account and agent locks, it takes account(s) in ascending order before agent rows, consistent with `backend/04 §5`; it may not take an agent lock and then wait for its account. This protects Flow 25 against lifecycle-lock inversions. Errors: catalog codes + release-precondition failure (`domains/06 §10`).


---

<a id="src040-s009"></a>

## SRC040-S009 — 6. Audit & observability

Original source lines 81–84. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Audit & observability

Every transition: audit (actor, reason, evidence), status-population metrics per tenant, time-in-status, blocked/frozen counts with age, disposition-fanout completion latency (status change → freezes/redirects/revocations done — SLO'd; stragglers alert).


---

<a id="src040-s010"></a>

## SRC040-S010 — 7. Edge cases

Original source lines 85–88. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Edge cases

Status change racing an agent action ⇒ CAS decides; a submitted action that won proceeds under the override rule; the losing side is a 409. Double freeze sources (staff risk_freeze + Flow 22) ⇒ CAS idempotent, single status. Block during FROZEN_FOR_REVIEW review of their withdrawal ⇒ no effect (already frozen; exits unaffected). Reactivation after SUSPENDED ⇒ presence must re-establish; no automatic routing resumption without presence.


---

<a id="src040-s011"></a>

## SRC040-S011 — 8. Tests / acceptance criteria

Original source lines 89–92. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Tests / acceptance criteria

`qa/04`: full matrix — every cell of §3 exercised (capability × status), every transition-permission row, fraud-restriction direction. `qa/06`: status-change vs action races per family. Acceptance: every flow's lifecycle guard provably reads this matrix's implementation (single `AgentCapabilityGate`; architecture-tested no inline status checks), disposition fan-out completeness proven by scenario (block an agent with one of each in-flight type; assert all dispositions).


---

<a id="src040-s012"></a>

## SRC040-S012 — 9. Dependencies / implementation notes

Original source lines 93–95. Mapping: document-level fallback. Review queue: E3.06, E4.01, E4.02, E4.06, E7.07, E10.03, E13.02, E15.03, U4.01, U4.02, U4.03, U4.04, U4.05, U13.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Dependencies / implementation notes

`domains/06`, `domains/30/31`, `domains/07 §7`, `domains/10 §8`, `domains/12–13`, `backend/05 §6`, `backend/08 §4`. `AgentCapabilityGate` ships with the Agents module; the §3 table is its unit-test fixture literally.
