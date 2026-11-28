# Source guide — domains/04

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md](../baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md). SHA-256: `d1e565192360fac314db486157e7ce0508086331f9a0575c98fbe705cb891b2c`.

Primary planning allocation: [E4](../../engineering/E04/README.md). Consuming work packages: [E4.04](../../engineering/E04/E4.04/README.md), [E4.05](../../engineering/E04/E4.05/README.md), [E10.03](../../engineering/E10/E10.03/README.md), [U4.01](../../ui/U04/U4.01/README.md), [U4.02](../../ui/U04/U4.02/README.md), [U4.03](../../ui/U04/U4.03/README.md), [U4.04](../../ui/U04/U4.04/README.md), [U4.05](../../ui/U04/U4.05/README.md), [U5.01](../../ui/U05/U5.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC042-S001: Document preamble and metadata](#src042-s001)
- [SRC042-S002: DOMAINS 04 — AGENT PAYMENT ACCOUNTS](#src042-s002)
- [SRC042-S003: Stored real-world accounts: versioning, approval, ceilings, activation, and snapshot consumption](#src042-s003)
- [SRC042-S004: 1. Purpose](#src042-s004)
- [SRC042-S005: 2. Lifecycle](#src042-s005)
- [SRC042-S006: 3. Ceilings (normative defaults; tenant-configurable per Spec §9.1)](#src042-s006)
- [SRC042-S007: 4. Routing coupling](#src042-s007)
- [SRC042-S008: 5. Security & PII](#src042-s008)
- [SRC042-S009: 6. Authorization / Errors / Concurrency](#src042-s009)
- [SRC042-S010: 7. Observability / Tests](#src042-s010)
- [SRC042-S011: 8. Open decisions](#src042-s011)
- [SRC042-S012: 9. Dependencies / implementation notes](#src042-s012)

<a id="src042-s001"></a>

## SRC042-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/04
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src042-s002"></a>

## SRC042-S002 — DOMAINS 04 — AGENT PAYMENT ACCOUNTS

Original source lines 9–9. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 04 — AGENT PAYMENT ACCOUNTS

---

<a id="src042-s003"></a>

## SRC042-S003 — Stored real-world accounts: versioning, approval, ceilings, activation, and snapshot consumption

Original source lines 10–16. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Stored real-world accounts: versioning, approval, ceilings, activation, and snapshot consumption

**Classification:** NORMATIVE. Normative owner of payment-account lifecycle and ceiling rules. Tables: `database/02 §5.4`. Snapshot consumption at routing: `domains/07 §5.2`. PII handling: `database/02 §3.10`.
**Source requirements:** Spec §9 (all), §12.5, §39.2–39.3.

---


---

<a id="src042-s004"></a>

## SRC042-S004 — 1. Purpose

Original source lines 17–20. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Manage the real bank/mobile-money accounts agents receive deposits on: stored safely, approved before use, versioned immutably, bounded in count, and consumed only via immutable snapshots.


---

<a id="src042-s005"></a>

## SRC042-S005 — 2. Lifecycle

Original source lines 21–32. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Lifecycle

```text
PENDING_APPROVAL → ACTIVE ⇄ INACTIVE → REMOVED (soft; never deleted)
```

- **Create** (agent or staff-on-behalf): method + holder + identifier → PII-vaulted, masked display generated → PENDING_APPROVAL. Tenant config may allow trusted-agent auto-approval (default off).
- **Approve/decline** (`agent_payment_accounts.approve`, dangerous — account fraud vector): decision + reason recorded (`agent_payment_account_approvals`).
- **Activate/deactivate** (agent within ceilings; staff always): activation requires ACTIVE approval state and ceiling headroom.
- **Identifier/holder edits create a NEW version row** (append-only `agent_payment_account_versions`; Spec §9.5): the account entity persists; live deposits keep their snapshot of the *old* version (`domains/07 §5.2`); future routing uses the new current version. Editing never touches history.
- **Remove**: soft; blocked from future routing instantly; in-flight snapshots unaffected.


---

<a id="src042-s006"></a>

## SRC042-S006 — 3. Ceilings (normative defaults; tenant-configurable per Spec §9.1)

Original source lines 33–36. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Ceilings (normative defaults; tenant-configurable per Spec §9.1)

≤ 6 stored accounts per method; ≤ 3 ACTIVE total per agent; ≤ 1 ACTIVE per method. Enforcement: default one-active-per-method is DB-enforced (`ux_one_active_per_method`, with the documented EXPAND drop path if a tenant configures >1 — `database/02 §5.4`); configurable totals are app-enforced under a per-agent lock with a drift-detector sweep (`database/02 §10.2`).


---

<a id="src042-s007"></a>

## SRC042-S007 — 4. Routing coupling

Original source lines 37–40. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Routing coupling

Deposit eligibility requires an ACTIVE, approved account for the requested method (`domains/12 §4`); at assignment the flow copies the **current version** into `deposit_payment_account_snapshots` — from that commit the snapshot is the only thing the player ever sees (Spec §12.5; edits/deactivation/removal mid-transaction change nothing for that deposit, §39.2–39.3). Withdrawals do not consume agent accounts (payout goes to the *player's* destination).


---

<a id="src042-s008"></a>

## SRC042-S008 — 5. Security & PII

Original source lines 41–44. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Security & PII

Full identifiers only in the vault (encrypted + HMAC search token); masked forms everywhere by default; unmasked rendering gated (`deposits.view_player_details`/`deposits.view_payment_proof`-class permissions + assigned-agent's own accounts); all views of unmasked data audited. Duplicate-account detection across agents (same identifier token appearing under multiple agents) is a fraud signal (Spec §22.2 account-switching family) via token equality — never raw-value comparison.


---

<a id="src042-s009"></a>

## SRC042-S009 — 6. Authorization / Errors / Concurrency

Original source lines 45–48. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Authorization / Errors / Concurrency

Agent self-service within ceilings; staff `agent_payment_accounts.add/.edit/.remove/.activate/.deactivate` and `.approve`. Errors: ceiling violations (`LIMIT_EXCEEDED` with which ceiling), approval-state violations, method-disabled. Concurrency: activation races serialize on the per-agent lock + partial unique; approve-vs-remove races CAS on status.


---

<a id="src042-s010"></a>

## SRC042-S010 — 7. Observability / Tests

Original source lines 49–52. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Observability / Tests

Metrics: pending-approval age (SLA'd), active-account coverage per method (routing-health input), version-churn per agent (fraud signal input). Tests: lifecycle matrix, ceiling matrix incl. config variants + DB/app enforcement split, version-immutability property, snapshot-independence scenario (edit mid-deposit; player view unchanged), duplicate-token signal fixture, unmasked-access audit assertions.


---

<a id="src042-s011"></a>

## SRC042-S011 — 8. Open decisions

Original source lines 53–56. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Open decisions

Ceiling defaults are Spec-stated but tenant-adjustable ranges are ODR-adjacent (§50.1 item 1 area) — mechanism complete regardless.


---

<a id="src042-s012"></a>

## SRC042-S012 — 9. Dependencies / implementation notes

Original source lines 57–59. Mapping: document-level fallback. Review queue: E4.04, E4.05, E10.03, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Dependencies / implementation notes

`database/02 §5.4`, `domains/07/12`, `database/02 §3.10` vault, `domains/15`. Implementation: `AccountCeilingGuard` single enforcement point; version creation and current-pointer swap in one transaction.
