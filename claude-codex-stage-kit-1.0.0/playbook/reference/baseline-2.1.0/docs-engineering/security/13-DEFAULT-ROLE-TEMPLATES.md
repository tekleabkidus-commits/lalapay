---
doc_id: security/13
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# SECURITY 13 — DEFAULT ROLE TEMPLATES
## The SaaS-provided role templates: permission matrix, separation-of-duties rules, and the activation gate

**Classification:** NORMATIVE. Normative owner of: the default template ↔ permission matrix (§4), separation-of-duties (SoD) rules (§5), the tenant activation gate for dual-controlled actions (§6), and the completion of the permission-string extension register (§7). The catalog itself (strings, dangerous flags, resolution model) stays owned by `security/03`; this document only assigns.
**Source requirements:** Spec §5.1–5.6 (templates, overrides, precedence, dangerous set, mandatory-dual set), §12.13, §16.15, §22.3, §37A; `99 §5` (canonical-string ruling); `database/07 §4` (roles/templates tables).
**Open decision:** the matrix is the **interim default in force** pending owner sign-off — `OPEN BUSINESS DECISION (DEC-016)`. Tenants may clone and customize any template within their grant boundary (Spec §5.2).

---

## 1. Purpose

Make the E2 seed writable without inventing: for each of the ten templates Spec §5.2 names, exactly which canonical permission strings it holds, which it must never hold, and which combinations are forbidden in one human.

## 2. Scope / Non-goals

In scope: tenant-realm templates (eight), agent-realm templates (two), SoD, activation gate, string-register completion. Not in scope: SaaS-realm roles (SaaS users are provisioned per person, not from templates — `security/03 §3` SaaS realm), the resolution algorithm (`security/03 §2`), boundary administration (`saas.grant_boundaries.manage`).

## 3. Templates (Spec §5.2)

| Code | Template | Intent |
|---|---|---|
| `OWN` | Tenant Owner | full tenant authority within the boundary; the only template holding every dangerous tenant permission |
| `ADM` | Tenant Admin | administers people, configuration, integrations; **never moves money** |
| `FIN` | Finance Manager | funds/de-funds float, corrections, commission, financial reports |
| `AGM` | Agent Manager | agent operations: onboarding, accounts, limits, routing/presence/ranking operations |
| `RSK` | Risk/Fraud Manager | fraud, lifecycle restriction, reversals/obligations, frozen and exception verdicts, reason policy |
| `SUP` | Support | investigation, support lookup, player-caused cancellations, PNF on behalf, freezes |
| `RPT` | Reporting User | reports and exports, masked views only |
| `RO` | Read Only | every non-sensitive `*.view`, nothing else |
| `AGT` | Agent | agent realm; portal capability is assignment/lifecycle-derived; optional `manual_deposits.create` |
| `SUB` | Sub-Agent | as Agent without `manual_deposits.create` by default (hierarchy gives no implicit permission; optional direct transfers require `domains/31` gates) |

Templates are cloned per tenant at onboarding (`roles.is_template`, `cloned_from_role_id` — `database/07 §4`); the clone is intersected with the tenant's grant boundary at clone time and again at every resolution (`security/03 §2`).

## 4. Matrix (normative interim default)

Strings are the canonical Spec §5.4 strings or the registered extensions (§7). `✓` = granted · `D` = granted and the action is dual-controlled (a second, distinct holder must approve) · `—` = not granted. Bold families are dangerous-class (MFA step-up, `security/03 §5`).

| Family / strings | OWN | ADM | FIN | AGM | RSK | SUP | RPT | RO |
|---|---|---|---|---|---|---|---|---|
| Deposits — view family (`deposits.view`, `.view_details`, `.view_pending`, `.view_confirmed`, `.view_expired`, `.view_payment_not_found`) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Deposits — unmasked** (`deposits.view_player_details`, `deposits.view_payment_proof`) | ✓ | — | — | — | ✓ | ✓ | — | — |
| **Deposits — export** (`deposits.export`, `customized_deposits.export`, `manual_deposits.export`) | ✓ | — | ✓ | — | — | — | ✓ | — |
| **Confirm on behalf** (`deposits.resolve_on_behalf_confirm`) | D | — | D | — | D | — | — | — |
| **PNF on behalf** (`deposits.resolve_on_behalf_pnf`) | ✓ | — | — | — | ✓ | ✓ | — | — |
| Customized / manual deposits — view (`customized_deposits.view`, `.view_details`, `manual_deposits.view`, `.view_related_transaction`) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Withdrawals — view family (`withdrawals.view`, `.view_details`, `.view_pending`, `.view_confirmed`, `.view_cancelled`) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Withdrawals — unmasked destination** (`withdrawals.view_sensitive`) | ✓ | — | — | — | ✓ | ✓ | — | — |
| **Withdrawals — export** (`withdrawals.export`) | ✓ | — | ✓ | — | — | — | ✓ | — |
| **Cancel / reassign (pre-payout)** (`withdrawals.cancel`, `withdrawals.reassign`) | ✓ | — | — | ✓ | ✓ | ✓ | — | — |
| **Freeze** (`withdrawals.freeze`) | ✓ | — | — | — | ✓ | ✓ | — | — |
| **Frozen exits** (`withdrawals.resolve_frozen_paid`, `…_unpaid_redirect`, `…_unpaid_cancel`) | D | — | D | — | D | — | — | — |
| **Post-payout exception** (`withdrawals.resolve_post_payout_exception`) | D | — | D | — | D | — | — | — |
| Reasons — view (`withdrawal_reasons.view`) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Reasons — manage (`withdrawal_reasons.create`, `.edit`, `.activate_deactivate`, `.reorder`) | ✓ | ✓ | — | ✓ | — | — | — | — |
| **Reasons — policy** (`withdrawal_reasons.configure_action`, `.configure_performance_impact`) | ✓ | — | — | — | ✓ | — | — | — |
| Agents — view (`agents.view`, `agents.view_activity`, `agents.view_performance`) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Agents — operate (`agents.create`, `agents.edit`, `agents.activate`, `agents.suspend`) | ✓ | ✓ | — | ✓ | — | — | — | — |
| **Agents — restrict** (`agents.block`, `agents.risk_freeze`, `agents.release_risk_freeze`) | ✓ | — | — | — | ✓ | — | — | — |
| Agents — money views (`agents.view_balance`, `agents.view_ledger`) | ✓ | — | ✓ | ✓ | ✓ | ✓ (balance only) | ✓ | — |
| **Agents — fund** (`agents.topup_balance`, `agents.deduct_balance`) | ✓ | — | ✓ | — | — | — | — | — |
| **Agents — reparent / limits / ranking override** (`agents.reparent`, `agents.limits.override`, `agents.override_ranking`) | ✓ | — | — | ✓ | ✓ (limits only) | — | — | — |
| Payment accounts — view (`agent_payment_accounts.view`, `.view_history`) | ✓ | ✓ | — | ✓ | ✓ | ✓ | — | — |
| Payment accounts — manage (`agent_payment_accounts.add`, `.edit`, `.remove`, `.activate`, `.deactivate`) | ✓ | — | — | ✓ | — | — | — | — |
| **Payment accounts — approve** (`agent_payment_accounts.approve`) | ✓ | — | — | — | ✓ | — | — | — |
| **Ledger corrections** (`ledger.adjust`) | ✓ | — | ✓ | — | — | — | — | — |
| **Reversals / obligations** (`ledger.reverse`, `ledger.create_pending_reversal`) | ✓ | — | — | — | ✓ | — | — | — |
| **Ledger export** (`ledger.export`) | ✓ | — | ✓ | — | — | — | ✓ | — |
| Commission — view (`commission.view`) / **post** (`commission.post`) | ✓ / ✓ | — | ✓ / ✓ | ✓ / — | — | — | ✓ / — | — |
| Ranking — view (`ranking.view`, `.view_scores`, `.view_history`, `.simulate`) | ✓ | ✓ | — | ✓ | ✓ | — | ✓ | ✓ (view only) |
| **Ranking — configure** (`ranking.configure_weights`, `.configure_schedule`, `.configure_timezone`, `.configure_confidence`, `.restore_defaults`) | ✓ | ✓ | — | — | — | — | — | — |
| **Ranking — operate** (`ranking.run_now`, `ranking.override_agent`, `ranking.remove_override`) | ✓ | — | — | ✓ | — | — | — | — |
| Ranking — export (`ranking.export`) | ✓ | — | — | ✓ | — | — | ✓ | — |
| Routing / presence — view (`routing.view`, `presence.view`) | ✓ | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Routing — configure** (`routing.configure_deposit`, `.configure_withdrawal`, `.configure_capacity`, `.configure_timeouts`, `.configure_reassignment`, `.restore_defaults`) | ✓ | ✓ | — | ✓ | — | — | — | — |
| Presence — configure (`presence.configure`) | ✓ | ✓ | — | ✓ | — | — | — | — |
| Fraud — view (`fraud.rules.view` + generated per-page `fraud.<page>.view`) | ✓ | — | — | ✓ | ✓ | ✓ | ✓ | — |
| **Fraud — policy** (`fraud.rules.edit`, `fraud.thresholds.edit`) | ✓ | — | — | — | ✓ | — | — | — |
| Fraud — flags (`fraud.flag_agent`, `fraud.flag_transaction`) | ✓ | — | — | — | ✓ | ✓ (transaction only) | — | — |
| **Fraud — export** (`fraud.export`) | ✓ | — | — | — | ✓ | — | ✓ | — |
| Reports — view (generated `reports.<id>.view`) | ✓ | ✓ | ✓ (financial families) | ✓ (performance families) | ✓ (risk families) | ✓ (operations) | ✓ | ✓ |
| **Reports — export** (generated `reports.<id>.export`) | ✓ | — | ✓ (financial) | — | — | — | ✓ | — |
| Audit — categories (`audit.view_operational`, `.view_financial`, `.view_permission`, `.view_configuration`, `.view_ranking`, `.view_api`) | all | permission, configuration, api | financial | operational, configuration, ranking | operational, financial | operational | — | — |
| Support lookup (`support_lookup.view` / `support_lookup.view_sensitive`) | ✓ / ✓ | — | ✓ / — | ✓ / — | ✓ / ✓ | ✓ / ✓ | — | — |
| Integrations — view (`integrations.view`, `.logs.view`, `.test`, `.credentials.view_metadata`, `.webhooks.view`) | ✓ | ✓ | — | — | — | — | — | — |
| **Integrations — change** (`integrations.create`, `.edit`, `.disable`, `.credentials.rotate`, `.credentials.revoke`, `.webhooks.edit`) | ✓ | ✓ | — | — | — | — | — | — |
| Telegram — view (`telegram.view_configuration`, `.test_bot`, `.view_agent_connections`, `.view_delivery_logs`) | ✓ | ✓ | — | ✓ | — | ✓ | — | — |
| Telegram — change (`telegram.edit_bot`, `.configure_notifications`, `.disconnect_agent`) | ✓ | ✓ | — | ✓ (disconnect only) | — | ✓ (disconnect only) | — | — |
| Notifications (`notifications.configure`) | ✓ | ✓ | — | — | — | — | — | — |
| Settings — view (`settings.<category>.view`) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | — | ✓ |
| **Settings — edit** (`settings.branding.edit`, `settings.financial.edit`, `settings.routing.edit`, `settings.presence.edit`, `settings.limits.edit`) | all | branding, routing, presence | financial, limits | routing, presence, limits | — | — | — | — |
| **Org** (`roles.manage`, `users.manage`, `users.manage_overrides`) | ✓ | ✓ | — | — | — | — | — | — |
| **Emergency** (`emergency.activate`, `emergency.deactivate`) | ✓ | ✓ | — | — | ✓ | — | — | — |
| **Features** (`settings.features.edit` — dangerous for money-adjacent keys, `domains/28 §6`) | ✓ | ✓ | — | — | — | — | — | — |
| Float control — view / **export** (`reports.float_control.view` / `.export`, `domains/26 §7`) | ✓ / ✓ | — | ✓ / ✓ | — | ✓ / — | — | ✓ / ✓ | — |
| Funding requests — view / review (`funding_requests.view`, `funding_requests.review`, `domains/29`) | ✓ / ✓ | ✓ / — | ✓ / ✓ | ✓ / ✓ | ✓ / — | ✓ / ✓ | ✓ / — | ✓ / — |
| **Funding requests — approve** (`funding_requests.approve`; dual per D-50.9/DEC-022 — cash-outs always dual; implies the money-moving capability for that request only) | D | — | D | — | — | — | — | — |

**Agent realm.** `AGT`: no staff strings; capability = lifecycle × assignment (`security/03 §7`); optional explicit grants `manual_deposits.create` (dangerous; MFA floor per DEC-011 — the grant is refused unless MFA is enrolled) and `funding_requests.create` (via the feature allowance of `domains/28 §4` Layer 3 for keys `agent_topup_requests`/`agent_cashout_requests`; MFA floor as for manual deposits), plus `agent_float.transfer_to_child` only by explicit allowance under the default-OFF feature and approved policy (`domains/31`, §12). `SUB`: identical without the manual-deposit grant by default; `funding_requests.create` is grantable to sub-agents only where the tenant funds sub-agents directly (D-50.2: staff funding remains available; transfers are a separate optional domain/31 operation).

## 5. Separation of duties (normative)

1. **Fund vs restrict.** `agents.topup_balance`/`agents.deduct_balance`/`ledger.adjust` (FIN) and `agents.risk_freeze`/`ledger.reverse`/`ledger.create_pending_reversal` (RSK) are never combined in a template other than `OWN`. A user holding both through role stacking or overrides is a `SOD_CONFLICT` security event at resolution time (S-class, `api/09`) and is listed on the permission-audit report; the grant is not blocked (owners legitimately hold both) but it is visible.
2. **Administer vs move money.** `ADM` holds no money-moving string. `roles.manage` + any money-moving permission in one non-owner user is a `SOD_CONFLICT` event.
3. **Add vs approve.** `agent_payment_accounts.add/edit` (AGM) and `agent_payment_accounts.approve` (RSK) are split so the person entering an account is not the person approving it; the approval handler additionally rejects `approver = creator` for the same account version (app guard).
4. **Dual approval uses the permission's own template mapping.** Core confirm-on-behalf, frozen exits and post-payout exception permissions are granted to both `FIN` and `RSK`, supporting a finance/risk maker-checker pair. The §12 extensions have their own grants: debt policy approval defaults to OWN only, and the risk-recipient policy checker also needs `agents.risk_freeze`. The hard rule is two distinct eligible holders of the required permission(s), checked again at execution; role names alone do not authorize approval (`database/02 §5.13`).
5. **Owner does not self-approve.** `OWN` may initiate or approve a dual action, never both on one request (same CHECK).
6. **Exports are not viewing.** Export strings are never granted to `RO`; `RPT` exports masked data only (`domains/20 §2.6`).
7. **Request vs approve (funding requests, `domains/29`).** The requesting agent has no staff identity and can never review or approve (structural); a reviewer who claimed a cash-out request may not be its approver (app guard, same version); a user holding `funding_requests.approve` who is also the *parent* agent's manager override for that agent is a `SOD_CONFLICT` event (visible, not blocked). Second approver for dual cases: the `database/02 §5.13` distinct-approver CHECK.

## 6. Tenant activation gate (normative)

A tenant cannot leave `PENDING` onboarding (`domains/01 §5`) until, for **each core** mandatory-dual permission (confirm-on-behalf, frozen exits and post-payout exception), at least **two distinct ACTIVE, MFA-enrolled users** hold it, and at least one ACTIVE user holds `emergency.activate`. The gate is re-verified nightly (config/coverage suite, `operations/03 §2`) — a tenant that drops below two holders for a required core action gets a P2 "dual-control coverage" alert, because frozen and exception cases would become unresolvable. Optional release 2.0 actions use the §12 activation gate before their feature/policy is enabled, with ongoing coverage alerts for enabled actions and unresolved cases; a disabled optional feature does not block unrelated onboarding.

## 7. Extension register completion (normative — supersedes the prose shorthand)

`99 §5` ruled that Spec §5.4 strings are canonical and that prose shorthand maps 1→n. The seed uses **only** the strings below. Shorthand still present in library prose (`agent_accounts.*`, `fraud.configure_rules`, `fraud.manage_flags`, `ranking.override`, `routing.configure`, `telegram.configure`, `agents.hierarchy.manage`, `float.view`, `ledger.view`, `deposits.view_sensitive`) is **documentation shorthand only** and resolves as:

| Shorthand | Canonical / registered |
|---|---|
| `agent_accounts.view/manage/approve` | `agent_payment_accounts.view/.view_history` · `.add/.edit/.remove/.activate/.deactivate` · `.approve` |
| `fraud.configure_rules` / `fraud.manage_flags` / `fraud.view` | `fraud.rules.edit` + `fraud.thresholds.edit` / `fraud.flag_agent` + `fraud.flag_transaction` / `fraud.rules.view` + per-page views |
| `ranking.override` | `ranking.override_agent` + `ranking.remove_override` |
| `routing.configure` | the six `routing.configure_*` strings |
| `telegram.configure` | the seven `telegram.*` strings |
| `agents.hierarchy.manage` | `agents.reparent` |
| `float.view` / `ledger.view` | `agents.view_balance` / `agents.view_ledger` |
| `deposits.view_sensitive` | `deposits.view_player_details` + `deposits.view_payment_proof` |

**Registered extensions beyond Spec §5.4** (add to `99 §5`'s register in the same PR that seeds them): `settings.features.edit`, `saas.feature_boundaries.manage` (`domains/28 §6`), `reports.float_control.view`, `reports.float_control.export` (`domains/26 §7` — generated per-report pattern instance), `funding_requests.view`, `funding_requests.review`, `funding_requests.approve`, `funding_requests.create` (`domains/29` — the last is an agent-realm allowance grant), `withdrawals.view_sensitive`, `withdrawals.freeze`, `withdrawals.resolve_frozen_paid`, `withdrawals.resolve_frozen_unpaid_redirect`, `withdrawals.resolve_frozen_unpaid_cancel`, `withdrawals.resolve_post_payout_exception`, `deposits.resolve_on_behalf_confirm`, `deposits.resolve_on_behalf_pnf`, `agents.limits.override`, `ledger.adjust`, `ledger.reverse`, `ledger.create_pending_reversal`, `ledger.export`, `commission.view`, `commission.post`, `presence.view`, `presence.configure`, `notifications.configure`, `emergency.activate`, `emergency.deactivate`, `roles.manage`, `users.manage`, `users.manage_overrides`, `support_lookup.view`, `support_lookup.view_sensitive`, `settings.<category>.view|edit` (categories: branding, financial, routing, presence, limits, notifications), `reports.<id>.view|export` (generated from the report catalog), `audit.view_<category>` (operational, financial, permission, configuration, ranking, api), `fraud.<page>.view` (generated), the `iframe.*`, `saas.*`, `cross_tenant.*` SaaS-realm sets.

## 8. Authorization / Errors / Audit

Template cloning and any edit to a cloned role: `roles.manage` (dangerous, MFA), audited with before/after and diff against the template; `SOD_CONFLICT` (S-class, informational — never blocks) added to `api/09 §3.3`; activation-gate failure surfaces as `VALIDATION_FAILED` with the missing-holder list on the onboarding checklist.

## 9. Tests / acceptance criteria

Seed ↔ matrix parity (generated from this table; the `qa/09` authz harness already generates per-endpoint tests from the catalog — this adds per-template positive/negative fixtures); SoD rule 1–3 detection tests; activation-gate tests (one holder ⇒ blocked; two ⇒ passes; MFA-unenrolled holder does not count); shorthand-absence lint on the seed file. Acceptance: every string in §4 exists in the `permissions` table with the correct `dangerous` flag; no string outside Spec §5.4 ∪ §7 register is seeded.

## 10. Open decisions

`DEC-016` — owner sign-off on the matrix (interim default in force). Two judgment calls flagged for the owner: `SUP` holding `withdrawals.cancel` (player-caused pre-payout cancellations are a support task; remove if the tenant wants cancellation finance-only) and `RSK`+`FIN` both holding the dual permissions (needed for two-function maker/checker; a tenant may instead designate two Risk users).

## 11. Dependencies

`security/03` (catalog, resolution), `database/07 §4` (tables), `domains/01 §5` (onboarding gate), `operations/03` (coverage suite), `99 §5` (register), `api/09` (`SOD_CONFLICT`).

## 12. Extension template matrix (CHG-0007; canonical meanings → security/03 §14)

| Permission | OWN | ADM | FIN | AGM | RSK | SUP | RPT | RO |
|---|---|---|---|---|---|---|---|---|
| `debt_writeoffs.view` | ✓ | — | ✓ | — | ✓ | — | ✓ | — |
| `debt_writeoffs.propose` | ✓ | — | ✓ | — | ✓ | — | — | — |
| `debt_writeoffs.approve` | D | — | D | — | D | — | — | — |
| `debt_writeoffs.policy.manage` | D | — | — | — | — | — | — | — |
| `debt_writeoffs.record_recovery` | D | — | D | — | D | — | — | — |
| `float_transfers.view` | ✓ | — | ✓ | ✓ | ✓ | — | ✓ | — |
| `float_transfers.correct` | D | — | D | — | D | — | — | — |

These strings extend §7. Default grant assignments remain template proposals under DEC-016; disabled policies/features confer no execution capability. `agent_float.transfer_to_child` is a registered agent-realm allowance, default absent in both AGT/SUB, explicitly grantable only to eligible parents with enrolled MFA and enabled feature. It is never a tenant staff role grant. A SUB may have direct children only if the separately permitted hierarchy supports it; the permission never creates such a relationship.

SaaS-only registered extensions are `saas.business_metrics.view`, `saas.commercial_metrics.view`, `cross_tenant.business_metrics`. Provision per person; do not seed into tenant templates. Operational metrics also require the existing `cross_tenant.health` capability.

Optional activation checks apply before enabling debt policy/recovery/correction: at least two distinct ACTIVE MFA-enrolled holders for its mandatory-dual action. With the default policy template, two OWN holders (or explicitly boundary-authorized customized roles) are needed for policy approval. A single owner may not self-approve. Existing required onboarding coverage remains unchanged for core actions. Creator/proposer and checker must be distinct on every executed debt/recovery/correction action; role stacking cannot bypass that check.

### 12.1 Statement replacement role mapping

Register `reports.statements.correct`: OWN D, FIN D, RSK D; ADM/AGM/SUP/RPT/RO absent. Requires two distinct eligible holders for manual replacement requests; read/export roles never grant correction. Transfer-policy risk exception checker additionally needs `agents.risk_freeze`; OWN or RSK with an explicit boundary-authorized `settings.features.edit` grant may fulfill it. No automatic role stacking or promotion is performed.
