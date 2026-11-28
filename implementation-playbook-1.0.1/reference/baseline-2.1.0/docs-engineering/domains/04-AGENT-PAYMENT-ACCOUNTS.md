---
doc_id: domains/04
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# DOMAINS 04 — AGENT PAYMENT ACCOUNTS
## Stored real-world accounts: versioning, approval, ceilings, activation, and snapshot consumption

**Classification:** NORMATIVE. Normative owner of payment-account lifecycle and ceiling rules. Tables: `database/02 §5.4`. Snapshot consumption at routing: `domains/07 §5.2`. PII handling: `database/02 §3.10`.
**Source requirements:** Spec §9 (all), §12.5, §39.2–39.3.

---

## 1. Purpose

Manage the real bank/mobile-money accounts agents receive deposits on: stored safely, approved before use, versioned immutably, bounded in count, and consumed only via immutable snapshots.

## 2. Lifecycle

```text
PENDING_APPROVAL → ACTIVE ⇄ INACTIVE → REMOVED (soft; never deleted)
```

- **Create** (agent or staff-on-behalf): method + holder + identifier → PII-vaulted, masked display generated → PENDING_APPROVAL. Tenant config may allow trusted-agent auto-approval (default off).
- **Approve/decline** (`agent_payment_accounts.approve`, dangerous — account fraud vector): decision + reason recorded (`agent_payment_account_approvals`).
- **Activate/deactivate** (agent within ceilings; staff always): activation requires ACTIVE approval state and ceiling headroom.
- **Identifier/holder edits create a NEW version row** (append-only `agent_payment_account_versions`; Spec §9.5): the account entity persists; live deposits keep their snapshot of the *old* version (`domains/07 §5.2`); future routing uses the new current version. Editing never touches history.
- **Remove**: soft; blocked from future routing instantly; in-flight snapshots unaffected.

## 3. Ceilings (normative defaults; tenant-configurable per Spec §9.1)

≤ 6 stored accounts per method; ≤ 3 ACTIVE total per agent; ≤ 1 ACTIVE per method. Enforcement: default one-active-per-method is DB-enforced (`ux_one_active_per_method`, with the documented EXPAND drop path if a tenant configures >1 — `database/02 §5.4`); configurable totals are app-enforced under a per-agent lock with a drift-detector sweep (`database/02 §10.2`).

## 4. Routing coupling

Deposit eligibility requires an ACTIVE, approved account for the requested method (`domains/12 §4`); at assignment the flow copies the **current version** into `deposit_payment_account_snapshots` — from that commit the snapshot is the only thing the player ever sees (Spec §12.5; edits/deactivation/removal mid-transaction change nothing for that deposit, §39.2–39.3). Withdrawals do not consume agent accounts (payout goes to the *player's* destination).

## 5. Security & PII

Full identifiers only in the vault (encrypted + HMAC search token); masked forms everywhere by default; unmasked rendering gated (`deposits.view_player_details`/`deposits.view_payment_proof`-class permissions + assigned-agent's own accounts); all views of unmasked data audited. Duplicate-account detection across agents (same identifier token appearing under multiple agents) is a fraud signal (Spec §22.2 account-switching family) via token equality — never raw-value comparison.

## 6. Authorization / Errors / Concurrency

Agent self-service within ceilings; staff `agent_payment_accounts.add/.edit/.remove/.activate/.deactivate` and `.approve`. Errors: ceiling violations (`LIMIT_EXCEEDED` with which ceiling), approval-state violations, method-disabled. Concurrency: activation races serialize on the per-agent lock + partial unique; approve-vs-remove races CAS on status.

## 7. Observability / Tests

Metrics: pending-approval age (SLA'd), active-account coverage per method (routing-health input), version-churn per agent (fraud signal input). Tests: lifecycle matrix, ceiling matrix incl. config variants + DB/app enforcement split, version-immutability property, snapshot-independence scenario (edit mid-deposit; player view unchanged), duplicate-token signal fixture, unmasked-access audit assertions.

## 8. Open decisions

Ceiling defaults are Spec-stated but tenant-adjustable ranges are ODR-adjacent (§50.1 item 1 area) — mechanism complete regardless.

## 9. Dependencies / implementation notes

`database/02 §5.4`, `domains/07/12`, `database/02 §3.10` vault, `domains/15`. Implementation: `AccountCeilingGuard` single enforcement point; version creation and current-pointer swap in one transaction.
