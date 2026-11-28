# Source guide — domains/31

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md](../baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md). SHA-256: `49df2e17d64a1c0737628b25e7021d288f10c67a30fd6dbf9f9ef2130dcb5eda`.

Primary planning allocation: [E8](../../engineering/E08/README.md). Consuming work packages: [E3.02](../../engineering/E03/E3.02/README.md), [E3.09](../../engineering/E03/E3.09/README.md), [E4.03](../../engineering/E04/E4.03/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E8.07](../../engineering/E08/E8.07/README.md), [E8.08](../../engineering/E08/E8.08/README.md), [E8.09](../../engineering/E08/E8.09/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [E14.01](../../engineering/E14/E14.01/README.md), [E14.05](../../engineering/E14/E14.05/README.md), [E16.03](../../engineering/E16/E16.03/README.md), [U4.03](../../ui/U04/U4.03/README.md), [U8.01](../../ui/U08/U8.01/README.md), [U8.02](../../ui/U08/U8.02/README.md), [U8.03](../../ui/U08/U8.03/README.md), [U8.04](../../ui/U08/U8.04/README.md), [U8.05](../../ui/U08/U8.05/README.md), [U8.06](../../ui/U08/U8.06/README.md), [U8.07](../../ui/U08/U8.07/README.md), [U11.05](../../ui/U11/U11.05/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U15.04](../../ui/U15/U15.04/README.md), [U18.03](../../ui/U18/U18.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC069-S001: Document preamble and metadata](#src069-s001)
- [SRC069-S002: DOMAINS 31 — PARENT-TO-SUB-AGENT FLOAT TRANSFERS](#src069-s002)
- [SRC069-S003: Atomic movement of existing float between two eligible accounts](#src069-s003)
- [SRC069-S004: 1. Purpose and ordinary example](#src069-s004)
- [SRC069-S005: 2. Enablement, permission, and eligibility](#src069-s005)
- [SRC069-S006: 3. Preview, confirmation, and limits](#src069-s006)
- [SRC069-S007: 4. Transfer record and lifecycle](#src069-s007)
- [SRC069-S008: 5. Posting and recipient obligations](#src069-s008)
- [SRC069-S009: 6. Mistakes and full staff correction](#src069-s009)
- [SRC069-S010: 7. Reports, audit, and operations](#src069-s010)
- [SRC069-S011: 8. Binding acceptance scenarios](#src069-s011)
- [SRC069-S012: 9. Dependencies and decisions](#src069-s012)

<a id="src069-s001"></a>

## SRC069-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/31
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
---


---

<a id="src069-s002"></a>

## SRC069-S002 — DOMAINS 31 — PARENT-TO-SUB-AGENT FLOAT TRANSFERS

Original source lines 9–9. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 31 — PARENT-TO-SUB-AGENT FLOAT TRANSFERS

---

<a id="src069-s003"></a>

## SRC069-S003 — Atomic movement of existing float between two eligible accounts

Original source lines 10–13. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Atomic movement of existing float between two eligible accounts

**Classification:** NORMATIVE. Owner of transfer eligibility, policy, consent, lifecycle, receipts and correction semantics. Posting/locks: `backend/04` Flow 25. Entry types: `domains/05`; physical schema: `database/02 §5.18` with ledger constraints in `database/03`; feature: `domains/28`; permissions: `security/03/13`. This deliberately replaces the V1 exclusion in D-50.2; recorded by DEC-026 and `spec/ERRATA-V4.4.md`.


---

<a id="src069-s004"></a>

## SRC069-S004 — 1. Purpose and ordinary example

Original source lines 14–19. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose and ordinary example

A parent agent has 30,000 birr and their direct sub-agent has 2,000 birr. Sending 5,000 birr produces a parent `TRANSFER_OUT` of −5,000 and child `TRANSFER_IN` of +5,000 in one commit. Balances become 25,000 and 7,000. Their combined balance remains 32,000. This is neither new tenant funding nor revenue, commission, bank payment, or provider-wallet activity.

Every agent retains an independent float account. The hierarchy link grants no standing access to another agent's funds and imposes no parent guarantee or debt liability.


---

<a id="src069-s005"></a>

## SRC069-S005 — 2. Enablement, permission, and eligibility

Original source lines 20–31. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Enablement, permission, and eligibility

The `parent_subagent_transfers` optional feature is OFF by default. The SaaS feature boundary, tenant setting, explicit per-agent allowance, `agent_float.transfer_to_child` agent permission, and configured versioned transfer policy must all permit a new transfer. The hierarchy alone grants none of these rights.

The tenant must explicitly configure positive decimal-string `min_amount`, `max_amount`, `daily_amount_cap`, and positive integer `daily_count_cap` in `float_transfer_policies` (currency = tenant currency; min ≤ max ≤ daily amount cap) before enablement. No monetary defaults are invented. Policies also contain `transfer_allow_risk_frozen_recipient=false`; enabling that exception requires `settings.features.edit` with MFA and mandatory dual `TRANSFER_POLICY_APPROVE` approval and must not imply release of restrictions. Policy changes are versioned and audited; effective configuration is re-read when confirming. The ordinary policy write requires `settings.features.edit` with MFA; it does not by itself approve the risk-recipient exception, which additionally requires the distinct second approver. Daily transfer limits are a dedicated transfer allowance, not player/assignment caps.

Normal direction is **currently linked parent → direct sub-agent**, same tenant, same currency, two distinct accounts. Parent must be `ACTIVE`, with no `OUTSTANDING` obligation or independent block/emergency stop. Recipient must be `ACTIVE`; `RISK_FROZEN` is eligible only with the explicitly approved risk-recipient policy. `PENDING`, `SUSPENDED`, and `BLOCKED` recipients are ineligible for this self-service path. Staff funding remains governed by its existing broader eligibility rules. Permissioned staff correction (§6) is a different actor path and cannot become arbitrary reverse/sibling funding.

Internal-transfer emergency applicability follows `domains/23`: active platform-wide or tenant-wide stops, or an AGENT stop matching either source or recipient, reject new normal draft creation, normal confirmation and staff correction execution. Corrections have no bypass; an already APPROVED correction remains visible and retryable/withdrawable/rejectable until the stop is lifted. Provider-payment DIRECTION, METHOD, RAIL, INTEGRATION and THRESHOLD scopes do not apply to an internal float transfer. Feature OFF's allowance for authorized correction does not override an applicable emergency stop.

Revalidate relationship, lifecycle, allowance, limits, policy and AVAILABLE at execution. Reparenting and transfers serialize through the same per-tenant hierarchy advisory gate before account locks. The transfer stores the hierarchy-history version that actually authorized it; later reparenting never rewrites that fact.


---

<a id="src069-s006"></a>

## SRC069-S006 — 3. Preview, confirmation, and limits

Original source lines 32–41. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Preview, confirmation, and limits

The parent portal presents recipient identity sufficient to disambiguate the intended child, amount/currency, parent AVAILABLE before/after and gross child credit. It requires explicit acknowledgement of a safe warning that the credit may repay the child's existing obligations and leave less spendable float. Exact child debt, recovery amounts and resulting child balances are visible only to the recipient and authorized staff; do not expose them through the parent's preview, history, notifications or errors. No underlying fraud evidence, player data or unrelated history is disclosed.

Preview is advisory and reserves nothing. Its signed opaque token binds account versions, obligation-set version/digest, relationship version, policy version, amount, actor, recipient and warning acknowledgement; persisted `preview_hash`, `preview_account_versions`, and `preview_obligation_versions` bind these privately on the server. Confirm rechecks those values under locks; changed recipient impact returns `STALE_RESOURCE_VERSION` and requires a fresh preview/acknowledgement, with no transfer and no private debt details in the error. Parent-facing text promises the gross transfer amount, never that the child will receive that entire amount as spendable float. A repeat confirmation uses the same transfer intent reference and a fresh request key after a rejected attempt.

The parent amount must fit both AVAILABLE and its transfer daily amount and count limits atomically. One count and the full amount are consumed. Transfer cap consumption occurs **at successful execution**, on the tenant-local day resolved using the effective settings history (`domains/24`), stored as `cap_day`, `cap_settings_history_id`, and `cap_window_from`/`cap_window_to` with admitted `confirmed_at` inside that window. Drafts, failed confirmations, corrections and retries consume no normal outbound allowance. A staff correction does not restore the parent's original transfer cap: this prevents transfer/correct cycling from recycling limits. Historical day assignments are immutable after a timezone change. Two transfers competing for headroom serialize on the source account.

Example of commitments: ledger balance 30,000, exposures 23,000, holds 3,000 means AVAILABLE 4,000. A 5,000 transfer is refused despite the displayed book balance.


---

<a id="src069-s007"></a>

## SRC069-S007 — 4. Transfer record and lifecycle

Original source lines 42–57. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Transfer record and lifecycle

Stable identity: `float_transfers.reference = FT-<ULID>`, permanent tenant-scoped `client_intent_reference` and canonical payload hash. The authenticated creating actor owns that intent; reuse by another actor is rejected without revealing its contents. Identity is independent of credentials, request-cache expiry, or retries.

Immutable intent fields: kind (`PARENT_TO_CHILD` or `CORRECTION`), tenant, source/destination agents and accounts, amount/currency, creating actor, reason/note, correction reference where applicable. Confirmation adds policy/hierarchy snapshots, cap day, event time, and the paired ledger IDs. Money and counterparty cannot be edited on an existing intent; withdraw it and create another.

| State | Meaning / transitions |
|---|---|
| `DRAFT` | No funds held or moved; normal confirm → POSTED; correction submit → APPROVAL_PENDING; may WITHDRAW or REJECT |
| `APPROVAL_PENDING` | Correction only; sealed maker approval; checker → APPROVED; may REJECT/WITHDRAW/SUPERSEDE |
| `APPROVED` | Correction only; retryable full execution → POSTED; may REJECT/WITHDRAW/SUPERSEDE |
| `POSTED` | Both entries and all resulting recovery entries committed; permanent |
| `REJECTED`, `WITHDRAWN`, `SUPERSEDED` | Terminal with reason; no transfer entries |

An ordinary confirmation guard rejection leaves DRAFT usable; insufficient correction AVAILABLE leaves APPROVED usable. It never creates a partial transfer or pending debit obligation. Feature OFF blocks a new normal DRAFT/confirmation; a DRAFT is not an in-flight money movement. Existing receipts remain accessible; staff correction of a posted transfer remains available under its own authorization after feature OFF. No provider recovery phase exists for this pure-DB flow.


---

<a id="src069-s008"></a>

## SRC069-S008 — 5. Posting and recipient obligations

Original source lines 58–67. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Posting and recipient obligations

Flow 25 acquires all accounts in ascending account-ID order before any ledger append, performs guards, debits the source and credits the destination using the shared ledger writer, then evaluates destination PendingReversals when risk-frozen. All entries and both account projections commit together with the transfer's POSTED state.

Permanent leg `operation_reference` values are `<FT-reference>-OUT` and `<FT-reference>-IN`; each is unique forever via `ux_ledger_operation_ref`. `transfer_id` links each leg to the shared FT reference displayed in agent statements; `transaction_reference`, `provider_operation_id` and `reversal_of` stay null. These types are not provider-finality types and do not widen the DP/WD/MD public feed. At POSTED there must be exactly one out and one in, signed opposites for the same amount/currency and exactly the declared accounts. The database coherence guard and reconciliation verify the pair; two individually valid ledger rows are insufficient.

**Risk-frozen recipient example, only under explicit opt-in:** parent 30,000; child 500, no commitments, oldest outstanding debt 4,000; transfer 5,000. Parent becomes 25,000. Child first receives +5,000 (balance 5,500), then Flow 23 posts −4,000 full reversal (balance/available 1,500). The receipt separately shows transferred 5,000 and recovered 4,000. The transfer pair nets zero; the separate legitimate recovery explains why combined float fell by 4,000. Child stays RISK_FROZEN until explicit authorized release.

A new/changed obligation between preview and confirmation causes refresh, not undisclosed recovery. Recovery and write-off races serialize on the recipient account. `WRITTEN_OFF` debt is never consumed. Credit notification reports committed net balances, not a misleading spendable gross amount.


---

<a id="src069-s009"></a>

## SRC069-S009 — 6. Mistakes and full staff correction

Original source lines 68–79. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Mistakes and full staff correction

A posted transfer is immutable. No delete, cancel-after-post, partial reversal, generic Flow 21/22 reversal of either leg, or automatic overdraft exists. A parent cannot retrieve money by acting as the child.

Authorized staff use `float_transfers.correct` (dangerous, mandatory maker/checker and MFA) to propose a **full countertransfer** against one original POSTED `PARENT_TO_CHILD` transfer. It is Flow 25's `CORRECTION` variant with source = original child, destination = original parent, same tenant/currency/amount, mandatory reason/evidence and `correction_of_transfer_id`. This direction exception requires the original relationship snapshot; it never authorizes arbitrary child→parent or sibling transfers. Current reparenting does not erase the right to investigate the historical transfer. Staff must still validate both accounts and applicable emergency/financial-write restrictions.

Two distinct holders approve the immutable correction payload through `dual_approval_requests`. At execution, lock the original and correction records in ascending ID at position 1, then both accounts ascending at position 2, recheck original POSTED and not already corrected, full amount, approval hash, source AVAILABLE, and zero source OUTSTANDING obligations. Lifecycle restrictions alone do not prevent an authorized correction against suspended/blocked accounts; outstanding debt or insufficient AVAILABLE does. The correction cannot bypass debt recovery or create a PendingReversal against an ineligible transfer leg. If blocked, leave APPROVED for retry, withdraw, or reject; show the exact reason to authorized staff.

The receiving original parent may now be RISK_FROZEN. Its incoming correction credit invokes Flow 23 and the approval preview must disclose the resulting recovery; changed account/obligation versions require fresh approval. Both entries use the correction's own FT reference and normal TRANSFER_OUT/IN types. Unique posted `correction_of_transfer_id` permits at most one full correction. Original remains POSTED; its `corrected_by_transfer_id` is a read projection of the linked posted correction, not a rewritten original record. No correction-of-correction is supported in this release; disputes remain review cases for a separately approved future policy, not generic financial adjustments disguised as transfer repair.

Example: 5,000 was sent to the wrong child. If that child still has 5,000 AVAILABLE and no outstanding debt, approved correction moves 5,000 back atomically. If only 2,000 is available, nothing moves; there is no partial clawback and no automatic debt. Staff investigate while both original and attempted correction remain visible.


---

<a id="src069-s010"></a>

## SRC069-S010 — 7. Reports, audit, and operations

Original source lines 80–87. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Reports, audit, and operations

Both agents receive a clear transfer receipt with shared reference, direction, counterparty label within allowed scope, gross amount and committed date/time. Each sees their own resulting balance; only the recipient and authorized staff see any separate recipient debt recovery. Each own-account statement includes only its leg plus that account's recovery entries. Staff `float_transfers.view` can see both legs, approvals, hierarchy/policy snapshots and correction linkage; agents cannot use transfer history to inspect the other's full balance/history.

Tenant control totals include TRANSFER_IN and TRANSFER_OUT separately, with equal tenant-wide gross amounts and zero net per atomic transfer; correction pairs also net zero. Exclude transfers from new funding, deposits/withdrawals, commission, transaction routing performance and SaaS revenue. Include the separate REVERSAL entries produced by Flow 23 normally. Off-platform funding reports may show transfer drill-down separately but must not count it as money received externally.

Events follow `domains/17 §12`: `float_transfer.case_changed` carries typed transition (`CREATE`, `SUBMIT`, `APPROVE`, `REJECT`, `WITHDRAW`, `SUPERSEDE`, `POST`), prior/current state, kind and version. `float_transfer.posted` contains kind and correction reference and accompanies both account `agent.float_changed` invalidations after commit; policy changes use `transfer_policy.changed`. A case lifecycle event does not imply money moved. Every action writes audit reason/actor/IP/correlation, relevant hashes and source/destination IDs. No bank details or risk evidence in notifications. Health metrics: count/amount by kind/outcome, denied eligibility/cap/availability, time awaiting correction, pair/projection drift (P1, stop affected financial writes and investigate; never repair by editing ledger).


---

<a id="src069-s011"></a>

## SRC069-S011 — 8. Binding acceptance scenarios

Original source lines 88–91. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Binding acceptance scenarios

`qa/03–06/09` must cover: 30,000/2,000 with 5,000 successful transfer; commitments reduce AVAILABLE; two normal transfers competing for last funds and daily headroom; first account ID ordering independent of transfer direction; correction vs normal transfer; reparent vs confirmation; lifecycle/feature/permission/policy revoked after preview; cross-tenant/currency/foreign intent rejection; duplicate after key expiry/credential rotation; crash between either append rolls back everything; mandatory pair integrity; opted-in risk-frozen recovery example; changed recovery preview rejection; write-off vs incoming transfer; parent cannot transfer while indebted; insufficient correction AVAILABLE; full correction exactly once; two correction approvals competing; no generic leg reversal or PendingReversal; feature OFF keeps posted history and authorized correction; transfer nets zero while a separate recovery is accurately reflected. These are specifications awaiting implementation and execution, not passed test results.


---

<a id="src069-s012"></a>

## SRC069-S012 — 9. Dependencies and decisions

Original source lines 92–94. Mapping: document-level fallback. Review queue: E3.02, E3.09, E4.03, E8.06, E8.07, E8.08, E8.09, E12.01, E14.01, E14.05, E16.03, U4.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.05, U14.04, U15.04, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Dependencies and decisions

`domains/02/03/05/06/24/26/28/30`, `backend/04` Flow 25, `database/03`, `api/04/05/08`, `security/03/13`, `frontend/02/03`, `operations/03`, `qa/04–06/09`. DEC-026 closes the technical direction and safe defaults; actual tenant monetary limits and approval of any risk-frozen-recipient exception remain explicit deployment decisions. No cross-tenant, FX, child-initiated outbound, sibling transfer, parent guarantee, automatic liability sharing, partial correction, or correction-of-correction is added.
