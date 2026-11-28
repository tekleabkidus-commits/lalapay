---
doc_id: spec/agent_payment_platform_authoritative_v4_4_Final
doc_version: 1.0.0
status: SPEC
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# Multi-Tenant Betting Agent Payment Platform — Authoritative V4.4 Specification

**Document type:** Product Requirements + Functional Specification + Technical Architecture + Security + Operations + Decision Record  
**Status:** Frozen prose baseline for PostgreSQL schema design and Laravel module design  
**Version:** 4.4  
**Date:** 2026-08-19  
**Primary operating model:** Prepaid digital-float agent network for betting deposits and withdrawals  
**V1 player integration UI:** Tenant-specific iframe checkout  

**Locked implementation direction:** Laravel (latest stable major supported by Laravel Cloud; Laravel 13.x verified baseline on 2026-08-17) + Laravel Cloud + PostgreSQL financial core + Redis operational layer.


**V4 precedence rule:** This document is the single source of truth. Where a V4 rule below differs from an earlier V3 rule, the V4 rule controls. Superseded second-pass patches are integrated directly rather than remaining as parallel alternatives.

---

## 1. Executive Summary

This product is a **multi-tenant B2B agent-payment SaaS for betting companies**. It is not a sportsbook, casino, affiliate platform, support system, or general-purpose payment gateway. Its purpose is narrowly defined:

1. Route player **deposit** requests to eligible human agents.
2. Route player **withdrawal** requests to eligible human agents.
3. Maintain each agent's **prepaid digital float**.
4. Allow authorized staff to manually top up or deduct agent digital float.
5. Manage agent/sub-agent hierarchy, agent bank/mobile-money accounts, availability, ranking, notifications, reports, fraud monitoring, integrations, and audit history.
6. Integrate with betting providers/PAMs/payment orchestrators through a canonical API and provider-adapter architecture.
7. Expose the player payment experience through a **white-label iframe checkout** configured per tenant but technically managed only at SaaS level.

The platform deliberately does **not** include:

- bet placement;
- sportsbook/casino management;
- affiliate functionality;
- player-agent chat;
- player dispute UI;
- physical-cash balance tracking;
- automatic commission calculation;
- settlement workflows;
- manual withdrawal initiated by an agent;
- hard deletion of agents or financial records.

The financial model is **prepayment**. Agents first receive digital float. Normal player deposits reduce that float; confirmed withdrawals increase it.

---

# 2. Product Principles

## 2.1 Single-purpose product

The system should remain focused on payment operations. Features should be rejected if they turn the product into a sportsbook backoffice, CRM, support chat, or banking ledger beyond what is necessary to safely operate agent payments.

## 2.2 Financial truth is immutable

Money movements must never be represented by editable historical balance fields. Every financial change is a new ledger entry.

## 2.3 Provider independence

The internal agent system must never depend on one sportsbook/PAM API. All external wallet systems are normalized through a provider integration layer and adapters.

## 2.4 Tenant isolation

A tenant's users, agents, credentials, reports, payment methods, configuration, branding, webhook logs, and financial data must be isolated from every other tenant.

## 2.5 Real-time eligibility, scheduled performance

Whether an agent can receive a request is determined in real time. Performance ranking is recalculated on a configurable schedule, default every three days.

## 2.6 Existing transactions preserve history

Changes to agent payment accounts, hierarchy, payment methods, configuration, or branding affect new transactions as appropriate but must not rewrite historical transaction data.

---

# 3. Multi-Tenant Hierarchy

```text
SaaS Platform
│
├── SaaS Owner
├── SaaS Admins
│
├── Tenant A
│   ├── Tenant users / roles
│   ├── Agents
│   │   └── Sub-agents
│   ├── Payment methods
│   ├── Provider integration
│   ├── Branding
│   ├── Reports
│   └── Fraud / risk
│
├── Tenant B
└── Tenant N
```

## 3.1 SaaS Owner

The SaaS Owner has platform-wide authority and cannot be reduced below the required owner capabilities.

## 3.2 SaaS Admin

SaaS Admin is permission-driven. SaaS Admin permissions can be separately granted or removed.

## 3.3 Tenant

A tenant represents one betting company/brand/operator context. Each tenant has separate:

- branding;
- operating currency;
- timezone;
- payment methods;
- agents and sub-agents;
- agent balances;
- ranking settings;
- fraud thresholds;
- presence settings;
- Telegram bot configuration;
- provider/API configuration;
- reports;
- permissions and roles;
- iframe instance/configuration record.

## 3.4 Agent and sub-agent

Agents and sub-agents are operational payment actors. Each has an independent digital float unless a future product decision explicitly changes this.

Agents are **never deleted**.

Lifecycle states are defined normatively in §3.5.

Historical references remain permanent.

---

## 3.5 Authoritative Agent Lifecycle — V4

The authoritative agent lifecycle states are:

```text
PENDING
ACTIVE
SUSPENDED
BLOCKED
RISK_FROZEN
```

### PENDING

Created but not activated.

- no assignments;
- no transaction actions;
- no manual deposit;
- no routing eligibility.

### ACTIVE

Full operation subject to tenant permissions, presence, limits, float, payment methods, and routing rules.

### SUSPENDED

Administrative restriction.

- no new assignments;
- no new agent-initiated work;
- existing **safe** work may finish according to the status × transaction matrix below;
- suspension is not a fraud/risk state.

### BLOCKED

Security restriction.

- no new assignments;
- no agent-initiated transaction actions;
- in-flight work is handled by system/staff according to the matrix below.

### RISK_FROZEN

BLOCKED semantics plus recovery controls.

- automatically entered when a PendingReversal is created;
- may also be set manually by permissioned risk staff;
- no new assignments, exposures, holds, manual deposits, or agent payout claims;
- in-flight provider operations continue to safe terminal/recovery states;
- credits that post while RISK_FROZEN are evaluated against outstanding PendingReversals;
- exit requires:
  1. no outstanding PendingReversal; and
  2. explicit release by permissioned risk staff.

### Status transition permissions

Use separate permissions:

```text
agents.suspend
agents.block
agents.risk_freeze
agents.release_risk_freeze
```

`agents.block`, `agents.risk_freeze`, and `agents.release_risk_freeze` are dangerous permissions.

Fraud-originated workflows may produce only:

```text
BLOCKED
or
RISK_FROZEN
```

They must not offer SUSPENDED.

## 3.6 Agent Status × Transaction Disposition Matrix

**System override:** agent-status changes never interrupt already-started provider operations such as:

- PROVIDER_CREDIT_PENDING;
- PROVIDER_CONFIRM_PENDING;
- PROVIDER_RELEASE_PENDING;
- RECOVERY_PENDING.

Recovery machinery completes these regardless of agent status. Agent status gates agent actions and new assignment only.

| Transaction state | SUSPENDED | BLOCKED / RISK_FROZEN |
|---|---|---|
| Deposit AGENT_ASSIGNED / AWAITING_PAYMENT | Remains tied to original account snapshot; expires naturally; if player pays, agent may finish existing work | Early-expire through emergency-policy mechanism; exposure released; player starts new request. Deposit never redirects. Verified late money uses Manual Deposit recovery |
| Deposit PAYMENT_SUBMITTED | Agent may Confirm / Customize / PNF | Agent actions rejected; immediate escalation to `deposits.resolve_on_behalf`; Confirm-on-behalf requires dual control, PNF-on-behalf may use one authorized approver |
| Deposit PROVIDER_CREDIT_PENDING / recovery | System completes | System completes |
| Manual Deposit DRAFT / new submission | Rejected | Rejected |
| Manual Deposit provider flight | System completes | System completes |
| Withdrawal AGENT_ASSIGNED | Auto-redirect via protected system reason `AGENT_UNAVAILABLE_SYSTEM`, prior-assignee exclusion applies | Same; safe because payout has not begun |
| Withdrawal PROCESSING | Agent may finish existing work if suspension is administrative | **FROZEN_FOR_REVIEW**. No redirect, cancel, or agent action |
| Withdrawal PAYOUT_CLAIMED / PROVIDER_CONFIRM_PENDING | System completes; credit posts | System completes; credit posts; if RISK_FROZEN, credit participates in PendingReversal evaluation |
| Withdrawal CANCEL_PENDING / provider release flight | System completes | System completes |

A blocked agent must never cause a withdrawal in PROCESSING to be auto-redirected.


# 4. Tenant White-Label Customization

Every tenant must be independently customizable.

## 4.1 Branding

Tenant branding may include:

- Brand name
- Short name
- Primary logo
- Secondary logo
- Light-mode logo
- Dark-mode logo
- Favicon
- PWA/app icon
- Primary color
- Secondary color
- Accent color
- Background color
- Text color
- Login background
- Login title/subtitle
- Backoffice display name
- Agent portal display name
- Support Telegram link
- Support phone
- Support email
- Language(s)
- Currency
- Timezone
- Date/time format
- Number format
- Notification branding

Branding is tenant-specific and permission-controlled.

## 4.2 Currency

V1 should use **one operating currency per tenant**. Multi-currency conversion should not be performed inside V1.

All monetary columns should use fixed-precision decimal types. Never use binary floating-point for money.

---

# 5. Roles and Permissions

## 5.1 Permission philosophy

Every meaningful capability should be separately permissioned. A user should not receive broad access merely because they have a role named "Admin".

Effective permissions:

```text
Platform grant boundary
        ↓
Tenant role permissions
        ↓
User-specific allow/deny overrides
        ↓
Effective permission
```

## 5.2 Default role templates

Suggested SaaS-provided default permission groups:

- Tenant Owner
- Tenant Admin
- Finance Manager
- Agent Manager
- Risk/Fraud Manager
- Support
- Reporting User
- Read Only
- Agent
- Sub-Agent

Tenants may clone/customize permitted role templates.

## 5.3 User-specific overrides

A user's role is not the final authority. Specific capabilities may be granted or denied to that user where the platform boundary allows it.

The backoffice should display:

| Permission | Role | User Override | Effective |
|---|---|---|---|
| View deposits | Allow | — | Allow |
| Export deposits | Allow | Deny | Deny |
| View customized deposits | Deny | Allow | Allow |

## 5.4 Permission categories

Permissions should include separate actions such as:

### Deposits
- deposits.view
- deposits.resolve_on_behalf
- deposits.view_details
- deposits.view_player_details
- deposits.view_payment_proof
- deposits.view_pending
- deposits.view_confirmed
- deposits.view_expired
- deposits.view_payment_not_found
- deposits.export

### Customized deposits
- customized_deposits.view
- customized_deposits.view_details
- customized_deposits.export

### Manual deposits
- manual_deposits.view
- manual_deposits.create
- manual_deposits.export
- manual_deposits.view_related_transaction

### Withdrawals
- withdrawals.view
- withdrawals.view_details
- withdrawals.view_pending
- withdrawals.view_confirmed
- withdrawals.view_cancelled
- withdrawals.cancel
- withdrawals.reassign
- withdrawals.export
- withdrawal_reasons.view
- withdrawal_reasons.create
- withdrawal_reasons.edit
- withdrawal_reasons.activate_deactivate
- withdrawal_reasons.reorder
- withdrawal_reasons.configure_action
- withdrawal_reasons.configure_performance_impact

### Agents
- agents.view
- agents.create
- agents.edit
- agents.block
- agents.suspend
- agents.risk_freeze
- agents.release_risk_freeze
- agents.activate
- agents.view_balance
- agents.topup_balance
- agents.deduct_balance
- agents.view_ledger
- agents.view_performance
- agents.override_ranking
- agents.view_activity
- agents.reparent

### Agent payment accounts
- agent_payment_accounts.view
- agent_payment_accounts.add
- agent_payment_accounts.edit
- agent_payment_accounts.remove
- agent_payment_accounts.activate
- agent_payment_accounts.deactivate
- agent_payment_accounts.approve
- agent_payment_accounts.view_history

### Ranking
- ranking.view
- ranking.view_scores
- ranking.view_history
- ranking.configure_weights
- ranking.configure_schedule
- ranking.configure_timezone
- ranking.configure_confidence
- ranking.run_now
- ranking.override_agent
- ranking.remove_override
- ranking.restore_defaults
- ranking.simulate
- ranking.export

### Routing
- routing.view
- routing.configure_deposit
- routing.configure_withdrawal
- routing.configure_capacity
- routing.configure_timeouts
- routing.configure_reassignment
- routing.restore_defaults

### Fraud
Separate permission for every fraud page/report, plus:
- fraud.rules.view
- fraud.rules.edit
- fraud.thresholds.edit
- fraud.export
- fraud.flag_agent
- fraud.flag_transaction

### Reports
Every report gets separate view/export permissions.

### API / integrations
- integrations.view
- integrations.create
- integrations.edit
- integrations.disable
- integrations.credentials.view_metadata
- integrations.credentials.rotate
- integrations.credentials.revoke
- integrations.webhooks.view
- integrations.webhooks.edit
- integrations.logs.view
- integrations.test

### Telegram
- telegram.view_configuration
- telegram.edit_bot
- telegram.test_bot
- telegram.view_agent_connections
- telegram.disconnect_agent
- telegram.configure_notifications
- telegram.view_delivery_logs

### Tenant branding/settings
Separate view/edit permissions per category.

### Audit
Separate permissions for operational, financial, permission, configuration, ranking and API audit history.

---

## 5.5 Permission precedence and anti-escalation rules

Permission resolution is normative:

```text
Platform/SaaS grant boundary
        ↓ absolute ceiling
Tenant role permissions
        ↓
User-specific overrides
        ↓
Effective permission
```

Rules:

1. Platform/SaaS boundary is an absolute ceiling. A tenant can never grant a capability the SaaS layer has not made tenant-grantable.
2. User-specific override takes precedence over role permission.
3. Explicit user DENY takes precedence over ALLOW if conflicting override records somehow exist.
4. New permissions default to DENY until explicitly mapped.
5. No user may modify their own role assignment or permission overrides.
6. A role/permission administrator may not grant themselves role-management capability through the same action.
7. All permission changes are audited with before/after values.
8. SaaS-only capabilities such as iframe technical configuration are structurally unavailable to tenant roles.

## 5.6 Dangerous permissions

The following actions are treated as high-risk and require MFA re-authentication at time of use where supported, plus an always-on audit/security event:

- agent float top-up;
- agent float deduction;
- manual deposit creation;
- deposit resolution on behalf of an agent;
- post-payout withdrawal exception resolution;
- role/permission management;
- provider credential rotation/revocation;
- provider integration editing;
- SaaS iframe configuration;
- withdrawal cancellation/reassignment administration;
- ranking override;
- ranking-weight editing;
- emergency pause/disable controls;
- agent reparenting;
- unmasked sensitive account/player data viewing;
- fraud-rule/threshold editing;
- high-risk audit export.

- `agents.block`, `agents.risk_freeze`, `agents.release_risk_freeze`
- `withdrawal_reasons.configure_action`
- `withdrawal_reasons.configure_performance_impact`
- `ranking.run_now`

Dual approval is **mandatory** for Confirm-on-behalf deposit resolution, post-PAYOUT_CLAIMED withdrawal exception resolution, and all FROZEN_FOR_REVIEW exits. Maker-checker for further actions may be added later.

# 6. Protected Iframe Administration

Iframe configuration is **tenant-specific**, but it is **not editable by tenant users**.

## 6.1 Who may edit

- SaaS Owner: full access
- SaaS Admin: only if granted the necessary iframe permissions
- Tenant Owner: no technical editing
- Tenant Manager/Admin: no technical editing
- All other tenant users: no editing

SaaS Admin permissions should include:

- iframe.view
- iframe.create
- iframe.edit
- iframe.enable_disable
- iframe.manage_domains
- iframe.manage_security
- iframe.manage_events
- iframe.test
- iframe.view_logs

## 6.2 Iframe V1 only

V1 player checkout integration supports **iframe only**. Redirect/hosted-page mode is intentionally deferred.

## 6.3 Iframe security design

Do not depend on third-party browser cookies.

Recommended flow:

```text
Provider server
   ↓ server-to-server
Create short-lived checkout session
   ↓
Signed/opaque checkout session token
   ↓
Parent sportsbook embeds iframe
   ↓
Iframe loads tenant checkout session
```

Security requirements:

- short-lived one-time/limited-use checkout session token;
- tenant and provider binding;
- signed or opaque server-side session ID;
- strict CSP `frame-ancestors` allowlist;
- per-tenant allowed parent domains;
- HTTPS only;
- no tenant secrets in query strings;
- origin-validated `postMessage`;
- no wildcard `postMessage` target origin in production;
- replay protection;
- session expiration;
- sandbox and production separation;
- audit log for all iframe configuration changes.

Suggested parent events:

- checkout.ready
- checkout.resized
- deposit.awaiting_payment
- deposit.payment_submitted
- deposit.confirmed
- deposit.payment_not_found
- deposit.expired
- withdrawal.processing
- withdrawal.confirmed
- withdrawal.cancelled
- checkout.error

The parent must never be trusted to dictate financial success. Events are informational; provider/server-side confirmation remains authoritative.

---

# 7. Payment Methods

The SaaS platform maintains a master catalog of payment methods. A tenant selects and configures methods it supports.

Examples:

- Telebirr
- CBE / CBE Birr as applicable
- M-Pesa
- Awash
- Dashen
- other banks/mobile-money methods

Tenant configuration may include:

- method code;
- display name;
- icon/logo;
- deposit enabled;
- withdrawal enabled;
- minimum/maximum amount;
- player instructions;
- agent account field validation;
- maintenance state;
- sort order.

Stable internal codes must not depend on display names.

Adding a new underlying bank/payment method inside the platform should not require a new provider integration when the external provider integrates the platform as a single PSP/payment product and the external contract supports that model.

---

# 8. Agent Digital Float

## 8.1 Only one balance type

The platform tracks **Digital Float only**.

It does not track:

- physical cash;
- bank account cash;
- mobile-wallet cash;
- settlement balance;
- withdrawal liquidity balance.

## 8.2 Balance movement

Normal deposit:

```text
Agent Digital Float  - Deposit confirmed amount
Player betting wallet + Deposit confirmed amount
```

Confirmed withdrawal:

```text
Player held amount finalized/deducted
Agent Digital Float + Withdrawal amount
```

Manual deposit:

```text
Agent Digital Float - Manual deposit amount
Player betting wallet + Manual deposit amount
```

## 8.3 Prepayment model

Agents operate only on prepaid float. There is no settlement module.

## 8.4 Top-up / deduction

Tenant Admin or any tenant user with the appropriate permission may top up or deduct agent float.

The external bank slip is sent manually through Telegram/outside the platform. The authorized user verifies it and performs the float operation.

Every balance adjustment must record:

- agent;
- tenant;
- amount;
- direction;
- balance before;
- balance after;
- adjustment type;
- actor user ID;
- timestamp;
- timezone/display timezone;
- IP;
- device/session;
- optional external bank reference;
- required reason/note according to configuration.

Direct overwrite of balance is prohibited.

## 8.5 Negative balance

No operation on the §38.5 closed AVAILABLE-check list may reduce available float below zero, and ledger balance may never be negative (§46). V1 rejects insufficient-float operations; credit lines would require a future explicit product rule.

---

# 9. Agent Payment Accounts

## 9.1 Stored vs active

An agent may store multiple accounts under each payment method but only active accounts are eligible for new requests.

Default recommendation based on decisions:

- maximum stored accounts per payment method: **6**;
- maximum active accounts total: **3** by SaaS default, tenant configurable;
- maximum active accounts per payment method: **1** by default, tenant configurable if later required.

## 9.2 Agent capabilities

Subject to tenant configuration and permissions, an agent can:

- add an account;
- edit an account;
- soft-remove an account;
- activate an account;
- deactivate an account;
- switch active account at any time.

## 9.3 Approval mode

Payment account approval must be configurable:

```text
Tenant default:
AUTO_APPROVE
or
ADMIN_APPROVAL_REQUIRED
```

An individual **agent-level override** can supersede the tenant default.

If approval is required, the account remains Pending until an authorized user approves it.

## 9.4 Historical account snapshot

When a request is assigned, the transaction stores an immutable snapshot:

- payment method;
- account record/version ID;
- account holder;
- account number/phone;
- tenant;
- agent;
- assigned timestamp.

If an agent deactivates, edits, removes, or switches the account later:

- new requests use the new eligible account;
- existing requests continue using the exact account snapshot they were given.

## 9.5 Editing account identifiers

Changing a bank account number/phone should create a new account version rather than rewriting an account identifier already used historically.

## 9.6 Soft removal

Payment accounts may be removed from future use but historical records are never physically deleted.

---

# 10. Agent Telegram Notification Linking

Each tenant may have its own Telegram bot configuration.

## 10.1 Secure linking

Recommended flow:

1. Agent logs in to the agent portal.
2. Agent chooses **Connect Telegram**.
3. Backend generates a cryptographically random, one-time, short-lived linking token bound to tenant + agent.
4. Agent opens tenant bot deep link containing the token.
5. Telegram sends `/start <token>` plus Telegram identity to the bot backend.
6. Backend validates token.
7. Telegram numeric user/chat ID is bound to tenant + agent.
8. Token is consumed and cannot be reused.

Internally use Telegram numeric user/chat ID, not username, as identity.

## 10.2 Secondary Telegram accounts

Agents may be allowed to connect a secondary Telegram notification identity if the tenant enables it. Maximum connected identities should be configurable per tenant.

Each Telegram identity is independently disconnectable. Disconnecting stops future notifications immediately.

## 10.3 Personal notifications

Notifications must be sent only to the assigned agent's mapped Telegram account(s), never to a shared public group unless a future explicit feature is added.

Deposit notification occurs when the player has submitted the required transaction ID/proof and is actually waiting for agent action.

Withdrawal notification occurs when a withdrawal has been routed to the agent.

## 10.4 Telegram is not transaction authority

Telegram is only a notification channel. If Telegram fails:

- request remains in portal;
- transaction state is unchanged;
- delivery failure is logged;
- configured retries may occur.

---

# 11. Agent Presence, Activity, and Availability

## 11.1 Presence signals

The system should infer activity from multiple signals:

- authenticated session;
- WebSocket connection;
- periodic heartbeat;
- recent pointer/touch/keyboard/scroll interaction;
- page visibility;
- current request processing;
- last meaningful action;
- screen-active duration;
- manual availability state.

Do not monitor unrelated websites/apps.

## 11.2 Presence states

Recommended states:

- ACTIVE
- IDLE
- AWAY
- BUSY
- OFFLINE
- BLOCKED


### Presence/Lifecycle naming

If the presence model exposes a state named `BLOCKED`, that value is derived from lifecycle status ∈ {BLOCKED, RISK_FROZEN}. `SUSPENDED` and `PENDING` are excluded from routing by lifecycle eligibility (§17), not by presence sensing.

Implementations may instead rename the derived presence value to `LIFECYCLE_RESTRICTED` to avoid terminology collision.

## 11.3 SaaS default timing

SaaS supplies defaults, but every presence threshold is configurable per tenant.

Recommended starting defaults:

```text
ACTIVE window:
0–2 minutes since meaningful activity

IDLE after:
2 minutes

AWAY after:
5 minutes

OFFLINE after:
10 minutes

Heartbeat loss:
90 seconds

Mobile processing grace:
5 minutes
```

Routing eligibility is derived from presence state rather than from a separate "stop new requests" timer.

Normative rule:

```text
ACTIVE
→ may receive new requests if all other eligibility checks pass

BUSY with remaining configured capacity
→ may receive new requests only if tenant policy permits

IDLE
AWAY
OFFLINE
BLOCKED
→ no new requests
```

The tenant may customize thresholds and restore SaaS defaults.

Real-time presence is operational data. Redis may be used as the hot operational source for current presence, while durable activity aggregates and history are stored outside Redis. Redis is never a financial source of truth.

## 11.4 Browser/session loss

If heartbeat/WebSocket is lost, the system may mark the agent offline earlier than the inactivity threshold according to the tenant heartbeat timeout.

## 11.5 Mobile processing grace

An agent may leave the PWA temporarily to open a banking/mobile-money application. If a transaction is actively being processed, a tenant-configurable grace period prevents immediate offline classification.

## 11.6 Screen-time reporting

Reports should distinguish:

- logged-in duration;
- connected duration;
- active screen time;
- idle time;
- away time;
- processing time;
- availability percentage;
- current status;
- last activity.

Screen time should be treated as an operational signal, not unquestioned proof of work; synthetic activity can be gamed.

---

# 11A. Agent Portal Real-Time Updates and Manual Refresh

The agent portal/PWA updates automatically in real time during normal operation. Agents must not need to reload the webpage to see new assignments or status changes.

## 11A.1 Automatic realtime updates

The portal updates automatically when:

- a deposit reaches PAYMENT_SUBMITTED and requires agent action;
- a new withdrawal is assigned;
- a withdrawal is redirected to the agent;
- a transaction changes state;
- a transaction expires or is resolved;
- agent Digital Float changes;
- AVAILABLE float changes;
- workload/pending counters change;
- an agent payment account becomes active/inactive;
- the agent's lifecycle status changes;
- emergency controls affect the agent;
- staff resolves or changes an in-flight transaction.

## 11A.2 Multi-tab/device synchronization

Realtime updates synchronize across multiple tabs/devices belonging to the same agent.

## 11A.3 Realtime is never financial authority

Realtime delivery is never financial authority. PostgreSQL-backed server state remains authoritative (§29.4).

If the frontend misses a realtime event, server-side state-machine guards, `assignment_version`, idempotency, and CAS rules (§33.4) must still prevent duplicate or stale financial actions.

## 11A.4 Manual Refresh

The agent portal provides a visible **Manual Refresh** control that:

- is available even while realtime is connected;
- fetches the latest authoritative server-side state;
- does not reload the entire page;
- never repeats any financial action;
- safely refreshes: assigned deposits; assigned withdrawals; transaction statuses; Digital Float; AVAILABLE float; workload/pending counters; payment-account status; presence/availability; alerts/notifications;
- displays a short loading state such as `Refreshing...`;
- displays the last successful sync time, e.g. `Updated 12 seconds ago`;
- is appropriately rate-limited (§37.6).

## 11A.5 Realtime disconnection behavior

If the realtime connection is lost:

- show a visible, non-blocking status such as `Live connection lost — reconnecting...`;
- continue reconnect attempts;
- keep Manual Refresh available;
- on reconnection, perform an authoritative server re-sync before resuming realtime updates.

## 11A.6 Notification channels

For actionable assignments the platform supports:

- in-app realtime notification;
- tenant Telegram bot notification (§10);
- browser/PWA push notification where enabled and permitted;
- optional sound/vibration.

Telegram and push notifications remain notification-only and never provide financial authority (§10.4).

## 11A.7 Critical assignment notifications

- in-app notification cannot be disabled;
- tenant may configure Telegram, push, sound, and vibration preferences;
- delivery failures are logged/observable and never alter transaction state.

## 11A.8 Implementation architecture

The realtime requirement is implementation-independent. Conceptually:

```text
PostgreSQL financial/state commit
→ Transactional Outbox (§30.4)
→ Realtime event delivery
→ Agent portal/PWA updates affected records
```

The exact transport (WebSockets/SSE/appropriate realtime service) is selected during Laravel technical design based on current Laravel Cloud support.

Neither Redis nor the realtime transport is authoritative for financial state (§29.5, §29.12).

## 11A.9 Agent-Facing Definition of Done — Realtime and Refresh

- committed transaction changes generate the appropriate outbox/realtime event;
- affected UI records update automatically;
- Manual Refresh reconciles against authoritative server state;
- reconnect performs a full relevant state synchronization;
- stale tabs cannot create duplicate financial effects;
- duplicate realtime events are harmless/idempotent;
- notification failure does not affect financial transaction state;
- realtime/manual-refresh APIs respect tenant isolation and agent authorization.

# 12. Deposit Flow

## 12.1 Deposit initiation

The player opens the tenant's iframe checkout, selects **Deposit**, selects an enabled bank/mobile-money/payment method, and enters an amount.

The platform validates:

- tenant is active;
- checkout session is valid and unexpired;
- currency matches the tenant operating currency;
- amount is within tenant limits;
- payment method is enabled;
- provider integration credit path is operational;
- player identity/account is valid through the provider adapter where supported.

If the provider credit circuit is OPEN or the platform cannot safely complete player credits, **new deposit sessions for that integration are blocked**. Existing paid/submitted requests continue through recovery logic.

## 12.2 Agent eligibility

A deposit agent is eligible only if:

- agent status = ACTIVE (per §3.5 authoritative lifecycle);
- real-time presence is routing-eligible;
- selected payment method has an approved and Active payment account;
- agent/tenant transaction limits are not exceeded;
- concurrent-request capacity is available;
- agent routing-available digital float is at least the requested amount;
- tenant and individual-agent rules allow the request.

Ranking/performance is evaluated only after hard eligibility.

## 12.3 Digital-float availability model

Three values must remain separate:

```text
LEDGER BALANCE
Actual posted agent digital float.

ROUTING EXPOSURE
Float temporarily promised to deposit requests that have been assigned
and shown an agent payment account but are not yet financially confirmed.

HARD FLOAT HOLD
Float locked after an agent confirms receipt while the provider wallet
credit is still pending/ambiguous.
```

Formula:

```text
AVAILABLE FLOAT =
LEDGER BALANCE
- ACTIVE ROUTING EXPOSURE
- ACTIVE HARD FLOAT HOLDS
```

All float-consuming operations use AVAILABLE FLOAT, not merely the displayed ledger balance.

Example:

```text
Ledger Balance:         10,000
Routing Exposure:        2,000
Hard Holds:              1,000
Available Float:         7,000
```

## 12.4 Routing exposure and assignment

When the routing engine chooses an agent, the assignment and routing exposure for the requested amount are created atomically under the agent-float account lock.

This prevents two simultaneous deposit requests from consuming the same float.

## 12.5 Deposit payment-account snapshot

The system displays the selected agent payment account in the iframe and stores an immutable snapshot containing:

- agent ID;
- payment method;
- payment-account/version ID;
- account number/phone;
- account holder name;
- requested amount;
- assignment time.

**Deposit requests are never redirected or reassigned after an agent/payment account has been assigned and displayed.**

This rule is absolute for V1.

If the agent later:

- goes offline;
- becomes Busy;
- is blocked;
- deactivates/removes that bank account;
- changes ranking;
- changes hierarchy;

the existing deposit remains linked to the original agent and original account snapshot.

New requests use current settings/accounts.

## 12.6 Request expiry

Default unpaid deposit expiry is **20 minutes**, configurable per tenant.

The expiry duration is snapshotted when the request is created. Later tenant configuration changes do not change that existing timer.

If the player has not submitted the mandatory external transaction ID before expiry:

```text
AWAITING_PAYMENT
→ EXPIRED
```

Effects:

- routing exposure released;
- no agent float ledger movement;
- no agent performance penalty;
- player may start a new deposit request.

Payment submission and expiry use compare-and-set semantics on the same current state so only one can win.

If money is genuinely paid after the request has already expired, the correction mechanism is **Manual Deposit linked to the expired request** after support verification.

## 12.7 Mandatory external transaction ID

Every paid deposit requires a bank/mobile-money external transaction ID/reference.

The platform internal reference (for example `DP-...`) and external payment reference are different values.

A request cannot transition to `PAYMENT_SUBMITTED` without the external payment reference.

Optional proof/screenshot upload may be supported per tenant configuration. V1 default is transaction-ID-first; proof is supplementary and never the financial source of truth.

## 12.8 Unified external-reference registry

Normal deposits, customized deposits, manual deposits, and withdrawal payout references use one external-reference registry.

Typical uniqueness scope:

```text
Tenant
+ Payment Method / Provider Scope
+ External Transaction Reference
```

The adapter may widen the scope if a provider's reference semantics require it.

Reuse rules:

- active/successful prior use → reject;
- prior terminal-failed use may be reused only under explicitly allowed states/policy;
- every attempted reuse is fraud-analyzed;
- SaaS risk may have cross-tenant duplicate analytics for investigation only; it must not automatically cross-tenant block transactions.

## 12.9 Agent actionable request

After the player submits payment reference, the assigned agent receives the request in the portal and through the tenant Telegram bot.

The agent sees:

- tenant/brand;
- player reference and minimum required identity;
- requested amount;
- payment method;
- external transaction ID;
- optional proof;
- exact account snapshot the player was told to pay;
- timestamps.

Agent actions:

```text
CONFIRM EXACT AMOUNT

DIFFERENT AMOUNT RECEIVED

PAYMENT NOT FOUND
```

There is no player-agent chat and no in-product dispute flow.

## 12.10 Safe financial posting order

A frontend button click never directly creates a final financial posting.

When an agent confirms receipt:

1. Lock the agent float account.
2. Re-check available float.
3. Convert/adjust the request's routing exposure into a **hard float hold** for the confirmed amount.
4. Commit status `PROVIDER_CREDIT_PENDING`.
5. Execute the provider credit using a mandatory idempotency key.
6. On confirmed provider success, in one database transaction:
   - convert the hard hold into exactly one `DEPOSIT_DEBIT` ledger entry;
   - set the deposit to `CONFIRMED`;
   - store provider transaction/finality reference.
7. On a definitive provider failure:
   - release the hard hold;
   - move to `FAILED_PROVIDER`.
8. On timeout/ambiguous result:
   - keep the hard hold;
   - query transaction status and/or retry safely with the same idempotency key;
   - never assume timeout means failure.

A player must never be credited while the platform has no committed agent-float hold capable of becoming the matching debit.

## 12.11 Agent-action SLA after payment submission

After `PAYMENT_SUBMITTED`, the request no longer expires as an unpaid request.

A tenant-configurable agent-action SLA starts.

If the assigned agent does not act:

- Telegram re-notification;
- portal reminder;
- tenant staff alert;
- System Health alert/metric;
- no automatic deposit reassignment.

The tightly permissioned `deposits.resolve_on_behalf` capability allows authorized staff to resolve the transaction as Confirmed / Customized / Payment Not Found after evidence review, under the mandatory §12.13 controls: dual approval for Confirm/Customized Confirm on behalf, one authorized approver for Payment Not Found on behalf, with mandatory reason, evidence, and immutable audit.

## 12.12 Deposit no-agent behavior

If no eligible agent can be assigned at initial routing:

```text
CREATED
→ NO_AGENT_AVAILABLE
```

No agent account is shown, no routing exposure remains, no ledger effect occurs, and the iframe tells the player to retry later or use tenant support.


## 12.13 Resolve-on-Behalf — V4 Mandatory Control

`deposits.resolve_on_behalf` is a mandatory V1 capability for blocked/unavailable-agent recovery after player payment.

### Confirm / Customized Confirm on behalf

Requires:

- two distinct authorized approvers;
- MFA reauthentication for dangerous action;
- mandatory evidence attachment/reference;
- mandatory reason;
- per-transaction cap;
- daily per-actor/tenant caps;
- immutable audit;
- immediate notification to affected agent;
- distinct marker in agent ledger/portal;
- Fraud Center monitoring/alerts per staff actor and affected agent.

### Payment Not Found on behalf

Because this path creates no player credit and no agent debit, one appropriately permissioned staff approver may be sufficient.

It still requires:

- reason;
- evidence where available;
- immutable audit.


# 13. Customized Deposits

A customized deposit exists when:

```text
Requested Amount != Agent Confirmed Amount
```

Examples:

```text
Requested 1,000
Received     500
→ DOWNWARD

Requested 1,000
Received   1,500
→ UPWARD
```

There is no player dispute button and no player-agent chat. If a player disagrees, the player contacts the tenant's existing Telegram support using the transaction reference.

Customized handling is an **attribute of a confirmed deposit**, not a different terminal financial state.

Recommended immutable fields:

```text
customization_type = NONE | DOWNWARD | UPWARD
requested_amount
confirmed_amount
difference_amount
difference_percentage
```

## 13.1 Financial treatment

Only the amount confirmed as actually received may be credited.

### Downward customization

Example:

```text
Requested: 1,000
Confirmed:   500
```

The hard hold is created for 500. The unused routing-exposure delta is released.

Final effect:

```text
Player Wallet +500
Agent Ledger  -500
```

### Upward customization

Example:

```text
Requested: 1,000
Confirmed: 1,500
```

Before any provider call, the system must atomically verify that the agent can support the additional 500.

If available float is insufficient:

```text
CONFIRMATION BLOCKED
Provider call not made
Deposit remains actionable
```

No negative float is allowed.

## 13.2 Customized Deposit Report

Customized deposits must have a dedicated admin/reporting report.

Fields include:

- date/time;
- deposit internal reference;
- external transaction ID;
- player;
- agent;
- payment method;
- original requested amount;
- confirmed amount;
- difference;
- difference percentage;
- upward/downward classification;
- original payment-account snapshot;
- optional proof;
- ledger before/after;
- provider reference.

Customized deposits may also appear in the main Deposit Report with a visible `CUSTOMIZED` marker, but the dedicated report remains available.

## 13.3 Fraud monitoring

The Fraud Center must analyze:

- customized-deposit count/rate per agent;
- downward customization rate;
- upward customization rate;
- large absolute differences;
- large percentage differences;
- agent-player concentration;
- repeated same-player adjustments;
- unusual customization compared with tenant baseline.

A high rate is a risk signal, not automatic proof of fraud.

# 14. Payment Not Found

If the assigned agent cannot locate the player's stated payment:

```text
PAYMENT_SUBMITTED
→ PAYMENT_NOT_FOUND
```

Effects:

- player is not credited;
- agent ledger balance does not change;
- routing exposure is released;
- external reference usage/result remains auditable;
- player UI shows a simple "Payment not confirmed" message and the tenant Telegram support link;
- no dispute button appears.

Payment Not Found is separately reportable and fraud-analyzable.

It must not be confused with player abandonment: abandonment happens before payment submission and must never count against the agent.

A tenant may configure structured internal Payment Not Found reasons if operationally useful.

# 15. Manual Agent Deposit

## 15.1 Purpose

Manual Deposit allows an authorized agent to credit a betting player without a player-created deposit request.

Primary use cases:

- verified missing deposit;
- partial deposit correction;
- verified late payment after an expired deposit;
- other tenant-approved correction.

**Manual withdrawal by an agent does not exist.**

## 15.2 Tenant and agent control

Manual Deposit:

- can be enabled/disabled per tenant;
- requires explicit permission;
- may be allowed/denied for an individual agent;
- has configurable per-transaction/daily amount/count limits;
- may require an original related deposit reference for selected reason types.

## 15.3 Required fields

Agent enters:

- Player ID;
- Amount;
- Payment Method;
- External Transaction ID;
- Manual Deposit Reason;
- Optional/required related Deposit Reference depending on reason.

Provider adapter performs player lookup where supported and returns masked identity for confirmation.

## 15.4 Safe posting flow

Before provider credit:

1. verify tenant feature is enabled;
2. verify agent permission/override;
3. verify player;
4. verify limits;
5. verify shared external-reference registry;
6. lock agent float account;
7. verify AVAILABLE FLOAT;
8. create a hard float hold for the manual amount;
9. set `PROVIDER_CREDIT_PENDING`;
10. call provider with idempotency;
11. on provider success, atomically convert hold into exactly one `MANUAL_DEPOSIT_DEBIT` and set CONFIRMED;
12. on definitive provider failure, release the hold;
13. on ambiguity, retain hold and enter recovery logic.

Manual Deposit never bypasses the same financial safety requirements as a normal deposit.

## 15.5 Performance exclusion

Manual Deposits are financial correction transactions, **not main deposits**.

They must not affect:

- main deposit count;
- main deposit amount/volume;
- normal deposit confirmation speed;
- normal deposit success rate;
- Payment Not Found rate;
- customized-deposit rate;
- agent deposit ranking;
- routing score;
- normal deposit SLA statistics.

They do affect:

- digital float;
- immutable ledger;
- reconciliation;
- closing reports;
- Manual Deposit Report;
- Fraud Center.

The schema/reporting architecture should make this exclusion structural, not merely an optional filter.

## 15.6 Manual Deposit Report

Dedicated report fields:

- manual reference;
- tenant;
- agent;
- player;
- amount;
- method;
- external transaction ID;
- reason;
- related original deposit;
- provider reference;
- status;
- date/time;
- agent ledger before/after;
- actor/device/IP audit metadata where permitted.

Fraud analytics should identify excessive manual-deposit usage, repeated same-player corrections, expired-then-manual patterns, high-value corrections, and manual deposits lacking a related reference when one would normally be expected.

# 16. Withdrawal Flow

## 16.1 Provider wallet authority and hold

A player may request withdrawal only when the provider/PAM confirms sufficient available player balance.

At initiation:

```text
Player Available Balance
10,000

Withdrawal
3,000

Provider after hold:
Available 7,000
Held      3,000
```

The player-held amount is provider-side financial authority. The agent system does not independently invent or deduct player wallet balances.

Depending on adapter capability, the integration uses:

- `RESERVE_CONFIRM_RELEASE`, or
- `DEBIT_AND_REFUND`, or
- PSP callback equivalent.

## 16.2 Player payout destination

Every withdrawal must contain a payout destination for the chosen bank/mobile-money method.

The destination may be:

- supplied by the provider during checkout-session creation; or
- entered by the player in the iframe.

It must be validated per payment method and stored as an immutable transaction snapshot.

Snapshot examples:

```text
Payment Method: CBE
Account Number: 1000********89
Account Holder: Kidus Tekleab
```

Only the assigned agent and appropriately permissioned support/risk staff may see the full destination. Logs/reports use masking unless full access is explicitly permitted.

The old withdrawal request is never edited to replace a destination. If the destination is wrong and the request is cancelled, the player creates a **new withdrawal request**.

## 16.3 Name/account matching

The tenant may enforce a withdrawal account-holder matching rule.

Where deposit-source payer/account-holder name is available and the business requires withdrawal to match it, an agent may identify:

```text
ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT
```

This is a SaaS-protected reason with its action locked to CANCEL (§16.18).

Where automated name verification is available from a provider/payment API, the platform may validate automatically. Where it is not available, the agent verifies using the information available during payout.

The system must never pretend it has automatically verified a name when the external payment method does not provide such data.

## 16.4 Withdrawal routing

Withdrawal eligibility may include:

- tenant;
- agent status = ACTIVE (per §3.5 authoritative lifecycle);
- real-time presence;
- selected payment method available for withdrawals;
- agent and tenant withdrawal limits;
- concurrent request capacity;
- current workload;
- performance/ranking;
- per-method and per-agent maximum withdrawal.

The platform deliberately tracks only digital float and does not track the agent's physical/bank/mobile-money cash liquidity.

Therefore a withdrawal does **not** reserve/deduct agent float before payment. Successful withdrawal increases digital float.

## 16.5 Agent workflow

Assigned agent sees:

- player reference;
- amount;
- payment method;
- immutable payout destination snapshot;
- account holder name;
- withdrawal internal reference;
- applicable instructions.

Flow:

```text
AGENT_ASSIGNED
→ PROCESSING
→ agent sends money externally
→ enters mandatory payout transaction ID
→ PAYOUT_CLAIMED
→ provider finalization
→ CONFIRMED
```

The payout transaction ID is mandatory and uses the shared external-reference registry.

Optional payout proof may be enabled later/per tenant.

After provider finality:

```text
Agent Digital Float + Withdrawal Amount
Player provider-held amount permanently finalized
Status = CONFIRMED
```

Exactly one `WITHDRAWAL_CREDIT` ledger entry is posted.

## 16.6 PAYOUT_CLAIMED lock

`PAYOUT_CLAIMED` means the assigned agent declares that money has already been sent and supplies the payout transaction reference.

After PAYOUT_CLAIMED:

- normal cancellation is prohibited;
- normal reassignment is prohibited;
- a stale previously assigned agent cannot act;
- only provider finalization or a tightly controlled staff exception/recovery flow may resolve the transaction.

This prevents the player balance from being released after the agent has already sent money.

## 16.7 Tenant-configurable withdrawal cancellation/reassignment reasons

Withdrawal reasons are managed **per tenant**.

SaaS supplies default reason templates, but each tenant may:

- create a reason;
- edit its label;
- activate/deactivate it;
- reorder it;
- configure its category;
- configure whether it affects agent performance;
- choose the action executed when the agent selects it.

Each active reason has exactly one action:

```text
CANCEL
or
REDIRECT
```

The agent does **not** manually choose Cancel versus Redirect. The agent chooses the reason; the tenant-configured reason determines the outcome.

Recommended reason record:

```text
Code
Display Label
Category
Action = CANCEL | REDIRECT
Agent Performance Impact = NONE | NEGATIVE
Active
Sort Order
Optional Description
```

Once a reason has been used, historical transactions snapshot:

- reason code;
- reason label;
- configured action at time of use;
- category;
- performance-impact classification.

Changing the reason later affects only future uses.

Used reasons are never hard-deleted.

Reason `code` is immutable from creation and never reused (§16.17).

## 16.8 CANCEL-type reason behavior

Example default reasons:

```text
ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT
→ CANCEL
→ PLAYER_DETAILS
→ no agent performance penalty

INVALID_ACCOUNT_NUMBER
→ CANCEL
→ PLAYER_DETAILS
→ no agent performance penalty

ACCOUNT_NOT_FOUND
→ CANCEL
→ PLAYER_DETAILS
→ no agent performance penalty
```

When agent selects a CANCEL-type reason before PAYOUT_CLAIMED:

```text
Withdrawal
→ CANCEL_PENDING
→ Provider release/refund
→ CANCELLED
```

Effects:

- provider releases/restores the player's held amount;
- agent digital float does not change;
- request becomes terminal CANCELLED;
- reason snapshot is preserved;
- player creates a new withdrawal if they want to try again.

There is no automatic reuse/editing of the old withdrawal.

## 16.9 REDIRECT-type reason behavior

Example:

```text
AGENT_UNABLE_TO_PROCESS
→ REDIRECT
→ AGENT_CAUSED
→ negative performance impact (tenant-configurable)
```

When selected before PAYOUT_CLAIMED:

1. current assignment is revoked;
2. assignment version increments;
3. same provider hold remains active;
4. same immutable player payout destination remains;
5. same withdrawal internal reference remains;
6. routing engine finds a new eligible agent, excluding all prior assignees (§16.19);
7. new agent receives the request and Telegram notification.

A stale agent action from an older assignment version is rejected.

**Only withdrawal requests may be redirected. Deposits never redirect.**

## 16.10 Maximum withdrawal reassignments

`max_reassignments = N` means **N transfers after the initial assignment**.

SaaS default:

```text
max_reassignments = 2
```

Therefore:

```text
Initial Agent A
→ Redirect 1: Agent B
→ Redirect 2: Agent C
```

Maximum distinct assignees = 3.

This value is configurable from backoffice.

If a REDIRECT-type reason is selected but:

- maximum reassignments has been reached; or
- no eligible replacement agent exists;

the platform performs final cancellation using a system reason:

```text
ROUTING_EXHAUSTED
→ CANCEL
```

and releases/refunds the provider hold.

## 16.11 Cancellation reason permissions

Separate permissions should exist, for example:

```text
withdrawal_reasons.view
withdrawal_reasons.create
withdrawal_reasons.edit
withdrawal_reasons.activate_deactivate
withdrawal_reasons.reorder
withdrawal_reasons.configure_action
withdrawal_reasons.configure_performance_impact
```

Tenant role/user access follows the normal granular permission model.

SaaS maintains the protected system reasons defined in §16.18 (for example `ROUTING_EXHAUSTED`); tenants can view but not delete them, and their actions are locked.

## 16.12 Agent-performance effect of withdrawal reasons

A cancellation/reassignment reason must classify whether it should affect agent performance.

Examples:

```text
Wrong player bank account
→ PLAYER_CAUSED
→ no agent performance penalty

Account name mismatch with required deposit/account identity
→ PLAYER_CAUSED
→ no agent performance penalty

Agent unable to process
→ AGENT_CAUSED
→ may negatively affect agent performance

Agent timeout/no action
→ AGENT_CAUSED
→ negative

Bank/payment network outage
→ PROVIDER/EXTERNAL
→ no agent penalty unless tenant chooses otherwise
```

This prevents agents being punished for player mistakes.

## 16.13 Withdrawal routing exhaustion

If withdrawal routing is exhausted:

```text
CANCEL_PENDING
→ PROVIDER_RELEASE_PENDING
→ CANCELLED
```

The player-held amount must be restored/released before the withdrawal is considered fully cancelled.

Agent float remains unchanged.

## 16.14 Provider confirmation ambiguity after agent has paid

If the agent reached PAYOUT_CLAIMED but provider confirmation times out:

```text
PROVIDER_CONFIRM_PENDING
→ RECOVERY_PENDING
```

Do not automatically cancel and do not automatically credit the agent.

The system:

- keeps the transaction protected;
- retries/status-checks with idempotency;
- alerts operations;
- resolves after provider-side verification.

On verified provider success, post the withdrawal credit and CONFIRMED.

A post-payout exception must never silently release the player's provider hold.


## 16.15 FROZEN_FOR_REVIEW — Authoritative V4

`FROZEN_FOR_REVIEW` is a withdrawal state for money-in-flight ambiguity.

### Entry

```text
PROCESSING
+ assigned agent becomes BLOCKED or RISK_FROZEN
→ FROZEN_FOR_REVIEW
```

The transition is automatic, system-authored, and audited.

Permissioned staff may also manually freeze a single PROCESSING withdrawal.

### During freeze

- provider hold remains intact;
- no cancellation;
- no redirect;
- no expiry;
- no agent actions;
- former assignee actions fail assignment/status guards;
- player sees generic `Processing`, not investigation detail;
- Health Center tracks frozen count and age histogram;
- P2 alert on entry, escalating to P1 after tenant-configured age.

### Exits

There are exactly three exits, all staff-only and all requiring mandatory evidence, reason, immutable audit, and dual control.

#### VERIFIED PAID

Staff verifies the agent actually paid.

1. record payout reference on behalf of agent;
2. shared external-reference registry must accept it;
3. transition:
   `FROZEN_FOR_REVIEW → PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING`;
4. provider finalizes;
5. exactly one `WITHDRAWAL_CREDIT` posts.

If agent is RISK_FROZEN, the resulting credit triggers PendingReversal evaluation.

#### VERIFIED UNPAID → REDIRECT

Staff verifies money was not sent.

- dual control mandatory;
- system reason `AGENT_UNAVAILABLE_SYSTEM`;
- assignment version increments;
- all prior assignees excluded;
- new eligible agent receives request;
- new assignee performance timer begins at the new assignment timestamp.

#### VERIFIED UNPAID → CANCEL

Staff verifies money was not sent and chooses final cancellation.

- dual control mandatory;
- transition:
  `CANCEL_PENDING → PROVIDER_RELEASE_PENDING → CANCELLED`;
- player hold/refund must reach finality before terminal cancellation.

There is no fourth automatic exit. Inconclusive cases remain frozen and escalate.

### Performance

Frozen time is request-level operations time only.

Agent-attributed performance ends at freeze entry for the old assignee.

Any later assignee receives a fresh assignment-level timer.

## 16.16 PROCESSING Cancel/Redirect Safety Guard

A withdrawal in PROCESSING may still be cancelled/redirected by the assigned ACTIVE/SUSPENDED agent when a permitted tenant reason applies, but before performing the destructive transition the UI must show:

> Have you already sent money for this withdrawal? If yes, do not cancel or redirect. Enter the payout transaction reference instead.

Proceeding requires explicit confirmation that no payout was sent.

Snapshot:

```text
agent_confirmed_unpaid = true
```

This is evidence only; it does not eliminate fraud or double-payout risk.

## 16.17 Withdrawal Reason Versioning and Permanent Codes

Every tenant withdrawal reason has:

```text
id
tenant_id
code
display_label
category
action = CANCEL | REDIRECT
performance_impact
active
version
protected_by_saas
sort_order
```

Rules:

1. `UNIQUE (tenant_id, code)` is unconditional and permanent.
2. `code` is immutable from creation and never reused.
3. Disabled reasons are reactivated, not recreated.
4. Reactivation increments `version`.
5. Any change to action, performance impact, active state, or other behavior-affecting configuration increments `version`.
6. Agent UI submits:
   - reason_id;
   - reason_version.
7. Server validates the exact active version during transition.
8. Version mismatch returns:
   `409 REASON_CONFIGURATION_CHANGED`.
9. UI re-fetches/re-displays the reason and clearly shows resulting action.
10. Historical transaction snapshot stores:
    - code;
    - version;
    - display label;
    - category;
    - action;
    - performance impact;
    - agent_confirmed_unpaid where applicable.
11. Ranking uses the transaction snapshot, never current reason configuration.

## 16.18 SaaS-Protected Withdrawal Reasons

These system/safety reasons have protected actions:

```text
ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT
→ CANCEL

INVALID_ACCOUNT_NUMBER
→ CANCEL

ACCOUNT_NOT_FOUND
→ CANCEL

ROUTING_EXHAUSTED
→ CANCEL

AGENT_UNAVAILABLE_SYSTEM
→ REDIRECT
```

Tenant may customize allowed display text/translations/descriptions, but may not change the protected action.

Tenant-created reasons remain free to choose CANCEL or REDIRECT.

Changing action/performance impact on tenant-created reasons is a dangerous action requiring MFA reauthentication and immutable security audit.

## 16.19 Redirect Candidate Exclusion

Every withdrawal redirect excludes all prior assignees.

Assignees in a redirect chain must be pairwise distinct.

If no new eligible agent remains:

```text
ROUTING_EXHAUSTED
→ CANCEL
```

without bouncing the request back to a prior agent.

## 16.20 Redirect Handover Context

A new assignee may see:

- redirect count;
- high-level prior reason categories if tenant policy permits.

Full prior-reason detail is staff-only.

Receiving-agent visibility of prior reason categories remains a business/privacy configuration decision.

## 16.21 Cherry-Picking Detection Without Historical Reclassification

Historical reason classification is factual and immutable.

The platform must not rewrite a genuine external/player-caused reason to AGENT_CAUSED merely because an agent used it frequently.

Instead:

1. compare agent no-penalty redirect rate against tenant baseline;
2. compare redirect rate by amount decile;
3. correlate external-outage reasons against tenant-wide payment-method health;
4. open Fraud/Risk case on anomaly;
5. optionally reduce live routing weight while the case remains open;
6. optionally include **reviewed-and-confirmed cherry-picking cases** as a separate ranking input.

Historical reason snapshots remain unchanged.


# 17. Routing Engine

## 17.1 Two-stage model

```text
Stage 1 — Hard eligibility
Stage 2 — Performance-weighted selection
```

Performance never overrides hard eligibility.

## 17.2 Deposit routing

Deposit eligibility:

- agent status = ACTIVE (per §3.5 authoritative lifecycle);
- presence eligible;
- active approved account for selected method;
- limits/capacity valid;
- available float >= amount;
- tenant/agent rules permit.

Selection commitment is atomic:

1. choose candidate from routing candidates;
2. lock agent float account in PostgreSQL;
3. re-check available float/limits;
4. create assignment + routing exposure;
5. commit.

If validation fails because another concurrent transaction consumed capacity, try the next candidate.

### Deposit reassignment rule

**There is no deposit reassignment.**

Once an account snapshot is displayed, the request remains tied to it until Confirmed / Payment Not Found / Expired / Provider Failure resolution.

## 17.3 Withdrawal routing

Withdrawal eligibility:

- agent status = ACTIVE (per §3.5 authoritative lifecycle);
- real-time presence eligible;
- selected method enabled for withdrawal;
- agent/tenant transaction limits valid;
- amount within agent withdrawal max;
- concurrent capacity;
- performance/routing eligible.

Withdrawal may redirect only before PAYOUT_CLAIMED and never from FROZEN_FOR_REVIEW except through the dual-controlled VERIFIED-UNPAID staff exit (§16.15). Redirect otherwise occurs only through a REDIRECT-type reason or system routing rule.

## 17.4 Weighted routing

Do not always select rank #1.

Weighted selection should reward strong agents while preserving fairness, workload distribution, and probation traffic for newer agents.

Inputs may include:

- published performance score/rank;
- live workload penalty;
- presence/availability;
- confidence/probation factor;
- fairness factor;
- payment-method performance;
- limits/capacity.

## 17.5 Workload

Current actionable requests reduce live routing priority.

Agents at configured capacity are hard-ineligible.

## 17.6 Real-time presence vs scheduled ranking

These are separate concepts:

```text
Published Ranking
→ updated on configured schedule

Live Routing Weight
→ operationally refreshed as workload/availability changes

Real-Time Eligibility
→ evaluated on every assignment
```

An agent may remain published #1 while receiving no requests because they are Offline, Busy, Blocked, at capacity, out of deposit float, or lack the selected method.

## 17.7 Routing concurrency and assignment version

Every assignment has an `assignment_version`.

For withdrawals, each redirect increments the version.

Agent actions include the assignment version they received. If the request has since moved to another agent, the stale action is rejected.

This prevents two agents from acting on the same withdrawal after reassignment.

# 18. Performance Ranking

## 18.1 Separate performance domains

Maintain at least:

```text
Deposit Performance Score / Rank
Withdrawal Performance Score / Rank
```

Overall ranking may exist as a report-only view later, but routing should use the relevant transaction type.

Payment-method-specific views may be introduced without changing the core model.

## 18.2 Published ranking schedule

SaaS default official ranking update frequency:

```text
Every 3 days
```

The tenant may configure:

- frequency;
- next update date;
- update time;
- timezone;
- scoring weights;
- confidence thresholds;
- probation rules.

The next schedule is deterministic from the configured tenant timezone.

## 18.3 Inheritance

Ranking configuration supports:

```text
INHERIT SaaS DEFAULT
or
CUSTOM
```

`RESTORE DEFAULT` removes tenant overrides and returns to inheritance.

## 18.4 Ranking score vs live routing weight

Keep three concepts separate:

```text
Published Performance Rank
Official scheduled #1/#2/#3 ordering.

Performance Score
Underlying normalized performance value.

Live Routing Weight
Operational multiplier using current workload/presence/capacity.
```

Changing live routing eligibility does not rewrite the published ranking.

## 18.5 Manual override

Authorized tenant users may temporarily override a specific agent's rank/score.

Override stores:

- automatic value;
- override value;
- effective value;
- actor;
- reason;
- timestamp;
- expiry.

Default expiry:

```text
Next scheduled ranking update
```

At that update, override clears automatically and the freshly calculated ranking becomes effective.

Concurrent overrides must use versioning/optimistic concurrency and immutable history.

## 18.6 Scoring inputs at scale

Recommended deposit metrics:

- median confirmation time;
- P90 confirmation time;
- successful confirmation rate;
- Payment Not Found rate (inverse);
- customized-deposit rate and downward rate (inverse);
- missed action/SLA rate (inverse);
- availability reliability;
- unique players served;
- recent performance.

Withdrawal metrics:

- median/P90 completion time;
- completion rate;
- agent-caused cancellation/reassignment rate;
- player-caused cancellation excluded from agent penalty;
- timeout/missed action rate;
- availability reliability;
- unique players served.

Player-abandoned deposits are excluded.

Manual Deposits are excluded.

## 18.7 Confidence/probation

A tiny sample must not outrank long-established performance merely due to perfect percentages.

Confidence is configurable from backoffice and may use:

- minimum completed transactions;
- minimum active days;
- Bayesian shrinkage/pseudo-count;
- probation routing limits.

New agents receive controlled traffic until confidence improves.

## 18.8 Anti-gaming

The platform should analyze:

- repeated same agent-player pairs;
- circular deposit→withdrawal loops;
- implausibly fast confirmations;
- synthetic presence;
- transaction velocity beyond plausible human throughput.

Per-player contribution to ranking may be capped within a period so colluding pairs cannot cheaply manufacture performance.

Confirmed manipulation may be excluded/weight-zeroed from ranking while remaining in financial reports.

## 18.9 Ranking simulation

Before saving new weights, the tenant may preview how those weights would affect the latest available ranking snapshot.

V1 simulation is a read-only recalculation against current aggregates; full historical traffic replay is not required.


## 18.10 `ranking.run_now` and Overrides

`ranking.run_now` is a dangerous permission.

Before execution, UI must display any manual overrides that the run will clear.

Execution requires explicit confirmation and is audited together with:

- ranking configuration/version used;
- actor;
- run time;
- list of cleared overrides.

Default remains: a ranking recomputation clears overrides whose expiry rule is "next ranking update".

A future tenant option may preserve unexpired overrides, but this is a business decision and must not be assumed.


# 19. Agent and Sub-Agent Hierarchy

## 19.1 Structure

```text
Tenant
├── Agent A
│   ├── Sub-Agent A1
│   └── Sub-Agent A2
└── Agent B
    └── Sub-Agent B1
```

## 19.2 Reparenting

Authorized users may:

- move a sub-agent to another agent;
- move a sub-agent directly under tenant/main level;
- reorganize hierarchy.

Historical transactions must preserve the parent relationship effective at transaction time.

## 19.3 Cycle prevention

The hierarchy engine must prevent cycles.

An agent may never become a descendant of itself.

---

# 20. Transaction Limits

Limits are configurable at multiple levels:

```text
Agent override
   ↓ if absent
Tenant setting
   ↓ if absent
SaaS default
```

Potential limits:

- minimum deposit;
- maximum deposit;
- minimum withdrawal;
- maximum withdrawal;
- daily deposit amount;
- daily withdrawal amount;
- daily transaction count;
- max concurrent requests;
- max manual deposit amount;
- daily manual deposit amount/count;
- payment-method-specific limits;
- reassignments;
- unpaid request capacity.

---

## 20.1 Player-side request limits

Tenant configuration should also support player-level abuse controls such as:

- maximum concurrent unpaid deposit requests;
- maximum unpaid deposit requests per hour/day;
- maximum concurrent withdrawal requests;
- velocity thresholds.

These controls are not agent-performance signals and must not punish agents for player abandonment.

# 21. Emergency Controls

Permissioned tenant users may immediately:

- pause all new deposits;
- pause all new withdrawals;
- disable one payment method;
- disable one bank/payment rail;
- stop one agent;
- block requests above/below configured thresholds;
- pause a specific provider integration capability where operationally supported.

Normative in-flight rule:

```text
Emergency pause affects new sessions and new assignments.
It does not silently destroy already-paid/in-progress transactions.
```

For deposits:

- `PAYMENT_SUBMITTED` and later remain resolvable;
- pre-payment requests may be expired early only through an explicit emergency policy, releasing routing exposure;
- deposit account snapshots never redirect.

For withdrawals:

- before payout, a request may be cancelled/released according to configured policy;
- **FROZEN_FOR_REVIEW withdrawals are exempt from emergency cancellation and resolve only through the three controlled exits in §16.15**;
- after PAYOUT_CLAIMED, ordinary cancellation is prohibited.

Disabling a payment method affects new requests. Existing transaction snapshots remain historically valid and must be allowed to reach a safe terminal state where money may already have moved.

# 22. Fraud & Risk Center

The product must contain a dedicated Fraud & Risk menu, not a single generic fraud page.

Recommended navigation:

```text
FRAUD & RISK
├── Overview
├── Agent Fraud Signals
├── Player Fraud Signals
├── Customized Deposit Analysis
├── Manual Deposit Analysis
├── Duplicate External Transaction IDs
├── Payment Not Found Analysis
├── Withdrawal Cancellation / Redirect Analysis
├── Withdrawal Payout Reference Analysis
├── Unusual Transaction Velocity
├── Unusual Amount Patterns
├── Payment Account Risk
├── Agent ↔ Player Concentration
├── Circular Deposit / Withdrawal Flows
├── Presence / Synthetic Activity Signals
├── API / Provider Anomalies
├── Flagged Agents
├── Flagged Players
├── Flagged Transactions
├── Fraud Rules & Thresholds
└── Fraud Reports
```

Fraud signals are evidence/risk indicators and do not automatically prove fraud unless a tenant rule explicitly defines an automated safety action.

## 22.1 Core agent fraud signals

Examples:

- unusually high customized-deposit rate;
- unusually high downward-adjustment rate;
- high Payment Not Found rate;
- repeated payout-reference reuse attempts;
- high agent-caused withdrawal cancellation/redirect rate;
- repeated manual deposits;
- same players repeatedly receiving manual corrections;
- frequent agent payment-account switching;
- implausibly fast confirmations;
- synthetic presence patterns;
- unusual transaction velocity;
- agent-player concentration;
- circular deposit/withdrawal behavior;
- stale/late actions after withdrawal reassignment.

## 22.2 Core player fraud/abuse signals

Examples:

- fake/invalid external transaction IDs;
- duplicate transaction-ID attempts;
- repeated unpaid deposit abandonment;
- repeated customized amounts;
- unusually high request velocity;
- repeated late-payment-after-expiry corrections;
- same agent concentration;
- concurrent withdrawal abuse patterns.

## 22.3 Staff/admin risk signals

Examples:

- unusual float top-up/deduction patterns;
- repeated manual ranking overrides;
- repeated permission grants of dangerous capabilities;
- deposit resolve-on-behalf usage;
- post-payout withdrawal exception usage;
- repeated provider credential changes;
- iframe security/domain changes.

## 22.4 Cross-tenant analytics

Tenant enforcement is isolated per tenant.

SaaS-level risk staff may have flag-only cross-tenant analytics for external transaction reference reuse or shared systemic provider anomalies.

Cross-tenant analytics must not expose another tenant's full private data to tenant users.

# 23. Reports

Reports should have individual view/export permissions.

Required report families include:

- Main Deposit Report
- Withdrawal Report
- Customized Deposit Report
- Manual Deposit Report
- Payment Not Found Report
- Agent Balance Report
- Agent Ledger Report
- Agent Performance Report
- Agent Ranking History
- Agent Activity/Presence Report
- Agent Payment Account History
- Agent/Sub-Agent Hierarchy Report
- Fraud reports by type
- API/Integration Health Report
- Daily/Weekly/Monthly Closing Report
- Audit Reports

## 23.1 Main Deposit Report rule

By default, Main Deposit Report and main deposit KPIs count only player-request deposits.

Manual deposits are excluded unless a user explicitly selects an "All sources" reporting view.

## 23.2 Closing report

Closing is **report-only**. There is no close-day action and no settlement action.

Example:

```text
Opening Float
- Normal Deposits
- Manual Deposits
+ Withdrawals
+ Admin Top-ups
- Admin Deductions
+ Manual Commission Credits / Authorized Adjustments
= Closing Float
```

---

# 24. Commission

Commission is not automatically calculated by V1.

Weekly/monthly commission is calculated manually/outside the automatic engine and credited through an authorized manual balance adjustment/commission-credit transaction.

Commission must not distort normal deposit/withdrawal performance metrics.

Commission credit should be clearly typed in the ledger so it is distinguishable from ordinary top-ups.

---

# 25. Support Lookup

Because player complaints/disagreements are handled through the tenant's existing Telegram support, staff need fast transaction lookup.

Search by:

- internal deposit reference;
- internal withdrawal reference;
- external transaction ID;
- player ID;
- player phone;
- agent ID/name;
- payment account;
- amount;
- payment method;
- date/time range;
- provider transaction reference.

Transaction detail should show full immutable event timeline according to user permissions.

---

# 26. Provider Integration Architecture

## 26.1 Goal

Providers integrate to a small, stable payment contract. They do not integrate to internal agent ranking, Telegram, fraud, hierarchy, or presence logic.

```text
Provider / PAM / Payment Orchestrator
                ↕
        Integration Gateway
                ↕
       Canonical Payment Model
                ↓
 Routing / Ledger / Fraud / Agents
```

## 26.2 Integration patterns

### Pattern A — Provider implements our standard contract

The provider/operator integrates to our public Payments API.

### Pattern B — Adapter integration

The provider already has a wallet/PAM API. We build an adapter on our side that translates our canonical operations into their existing API.

### Pattern C — PSP callback/orchestrator integration

A payment orchestrator initiates payment/withdrawal activity toward us and expects signed result callbacks/status from us.

This is the likely architectural shape for products such as Paydrom if their private documentation supports generic third-party PSP onboarding.

No provider-specific assumption is allowed in the core financial engine.

## 26.3 Canonical provider capabilities

Canonical operations may include:

```text
lookupPlayer()
getPlayerBalance()               [capability-gated]

creditPlayer()

holdWithdrawal()
confirmWithdrawal()
releaseWithdrawal()

refundWithdrawal()              [DEBIT_AND_REFUND mode]

getTransactionStatus()

onInboundPaymentRequest()       [PSP_CALLBACK mode]
reportPaymentResult()           [PSP_CALLBACK mode]
```

Every mutating provider operation requires an idempotency key and ProviderOperation journal record.

## 26.4 Capability matrix

Every adapter declares capabilities such as:

- player lookup;
- wallet credit;
- balance inquiry;
- withdrawal mode;
- cancellation/release/refund;
- provider-native idempotency;
- status lookup;
- signed/unsigned/no callbacks;
- integration direction;
- sandbox availability;
- authentication scheme;
- supported currencies;
- manual-deposit support.

If a provider lacks required safety capabilities, the affected product operation must be disabled rather than guessed.

Critical rule:

> If a provider lacks both reliable idempotency and transaction-status lookup for ambiguous financial operations, do not enable that financial path.

## 26.5 Withdrawal modes

### RESERVE_CONFIRM_RELEASE

Provider supports:

```text
Hold
Confirm/finalize
Release
```

Preferred.

### DEBIT_AND_REFUND

Provider immediately debits on withdrawal creation.

Cancellation means a provider refund/credit back to the player.

The adapter keeps the same platform state machine while mapping provider semantics correctly.

### PSP_CALLBACK

Provider/orchestrator creates the payment context and calls us.

Our system processes the agent flow and sends a signed idempotent result callback/status.

Callback acknowledgement and provider status reconciliation define finality.

## 26.6 Provider degradation policy

If credit capability circuit is OPEN:

- block new deposit sessions;
- existing submitted deposits continue recovery/retry.

If withdrawal hold/initiation path is unavailable:

- block new withdrawal sessions.

If only optional lookup is unavailable:

- behavior follows integration capability/tenant policy.

Never accept new real-money flows that the provider integration cannot safely finalize.


## 26.7 Status Lookup Visibility

Adapters with transaction status lookup declare:

```text
status_lookup_visibility =
    COMPLETED_ONLY
or
    ACCEPTED_AND_COMPLETED
```

Meaning:

- `ACCEPTED_AND_COMPLETED`: NOT_FOUND can prove the provider has no accepted operation for our reference, subject to certification.
- `COMPLETED_ONLY`: NOT_FOUND may merely mean "not completed yet" and does not prove non-execution.

If status visibility is COMPLETED_ONLY and provider idempotency is only emulated, an ambiguous prior attempt remains AMBIGUOUS on NOT_FOUND. Do not blindly resend as a new financial intent.

Certification must query status while an operation is still in flight.

## 26.8 PSP Callback Acknowledgement Semantics

PSP_CALLBACK adapters declare:

```text
callback_ack_semantics =
    FINANCIAL_FINALITY
or
    RECEIVED_ONLY
```

### FINANCIAL_FINALITY

The PSP contract states that its acknowledgement means the player-side financial effect is final.

The hard hold may convert to `DEPOSIT_DEBIT` when the acknowledgement is durably recorded, subject to all idempotency/finality constraints.

### RECEIVED_ONLY

The acknowledgement proves only callback delivery.

The hard hold remains active.

Finality requires:

- PSP status/finality endpoint; or
- later authenticated financial-finality callback.

If `RECEIVED_ONLY` is declared and no independent status/finality mechanism exists, PSP-mode deposits are disabled for that integration.

Certification scenarios include:

- acknowledgement, delayed success finality;
- acknowledgement, later failed finality;
- duplicate acknowledgement;
- lost response and safe replay.

## 26.9 DEBIT_AND_REFUND Safe Cancellation Requirement

For DEBIT_AND_REFUND withdrawals, cancellation/refund must be safely idempotent.

An enabled adapter must provide:

```text
native refund idempotency
or
reliable refund status lookup
```

If neither exists, safe cancellation is unavailable.

Default platform posture:

> disable withdrawals for that adapter unless SaaS/tenant formally risk-accepts a no-cancellation withdrawal product.

Provider reconciliation must verify exactly one successful refund per cancelled withdrawal.


# 27. Paydrom / PSP Integration Strategy

Paydrom integration remains **unconfirmed until private PSP/partner documentation is obtained**.

## 27.1 Desired V1 model

The desired customer experience is:

```text
Betting Website / Paydrom Cashier
            ↓
     Our embedded iframe
            ↓
Tenant white-label checkout
            ↓
Telebirr / CBE / M-Pesa / Banks
            ↓
Agent routing
```

Our system should ideally be onboarded as **one external payment provider/PSP**, while the underlying bank/mobile-money methods are controlled inside our platform.

That design would allow adding a new local bank inside our SaaS without changing the iframe integration. Whether Paydrom also needs method registration/configuration is a Paydrom-specific fact that must be confirmed.

## 27.2 Questions requiring Paydrom confirmation

Obtain Paydrom's private PSP/partner integration documentation and confirm:

1. Is there a generic external PSP connector/API?
2. Can our PSP expose multiple internal payment methods under one integration?
3. Does Paydrom need custom engineering or only configuration/certification?
4. Can our hosted checkout render in an iframe inside Paydrom/Digitain cashier?
5. What is the deposit initiation/finality/callback flow?
6. What is the withdrawal hold/confirm/cancel model?
7. Who is authoritative for amount/currency?
8. What player identifier is sent?
9. What idempotency/replay rules exist?
10. What webhook/callback signing exists?
11. Is sandbox available?
12. What certification tests are required?
13. What CSP/origin/WebView limitations exist?
14. Does adding a new bank under our PSP require Paydrom-side configuration?

## 27.3 Do not build assumptions

Until documentation confirms behavior:

- do not hardcode Paydrom endpoint assumptions;
- do not promise tenants that new banks require zero Paydrom work;
- do not build a Paydrom-specific iframe resize/session protocol;
- do not assume wallet/PAM hold semantics;
- do not assume callback signatures;
- do not assume method registration behavior.

Build the generic adapter/PSP callback framework first.

# 28. Iframe Checkout Flow

V1 supports **iframe only**. Redirect/hosted full-page integration is not part of V1.

Iframe configuration is tenant-specific but editable only by:

- SaaS Owner;
- SaaS Admins with explicit iframe permissions.

Tenant users cannot edit technical iframe configuration.

## 28.1 Checkout session creation

Provider/backend creates a short-lived server-to-server checkout session containing authoritative data such as:

- tenant/integration;
- player reference;
- direction: deposit/withdrawal;
- amount policy;
- currency;
- allowed payment methods;
- provider reference;
- return/display metadata where appropriate.

The player-facing iframe receives only an opaque session/bootstrap credential.

Never trust amount, tenant, player, or provider financial truth from arbitrary browser query parameters.

## 28.2 Deposit iframe

Deposit iframe may show:

- tenant logo/branding;
- amount;
- payment-method selector;
- assigned agent account;
- exact requested amount;
- external transaction ID field;
- optional proof upload;
- transaction status;
- tenant Telegram support link.

## 28.3 Withdrawal iframe

Withdrawal iframe may show:

- amount;
- payment-method selector;
- payout destination input if provider did not supply it;
- account-holder name;
- confirmation of destination;
- status/result.

The withdrawal destination is validated and snapshotted before routing.

## 28.4 Iframe security

Use:

- short-lived signed/opaque checkout session;
- one-time bootstrap token;
- strict CSP `frame-ancestors` using SaaS-configured tenant allowlist;
- no wildcard postMessage target;
- validate `event.origin`;
- versioned `postMessage` envelope;
- no state-mutating commands accepted from parent postMessage;
- strict `Referrer-Policy`;
- no financial/sensitive values in URL query strings;
- server-authoritative transaction state.

Where possible, place bootstrap tokens in URL fragments so they are not sent in ordinary Referer/server URL logs.

Do not depend on third-party cookies as the sole session mechanism. Browser/WebView storage restrictions must be tested.

## 28.5 Resume behavior

Refreshing the iframe returns the current server-side state.

A player who already received an agent payment account must not silently receive a different deposit account after refresh.

A transaction at `PAYMENT_SUBMITTED` or later continues server-side even if the iframe session expires or the parent page reloads.

## 28.6 postMessage events

Possible outbound UI events:

```text
checkout.ready
checkout.resized
deposit.payment_submitted
deposit.confirmed
deposit.payment_not_found
deposit.expired
withdrawal.processing
withdrawal.confirmed
withdrawal.cancelled
checkout.error
```

Events are for parent UI synchronization only. They do not replace provider financial callbacks.

# 29. Technology, Laravel, and Laravel Cloud Standards

## 29.1 Locked technology direction

The V1/V2 implementation technology direction is:

```text
Application Framework:
Latest stable Laravel major release officially supported by Laravel Cloud
at the time of production deployment.

Verified baseline as of 2026-08-17:
Laravel 13.x.

Runtime:
Latest production-stable PHP release supported by both the selected
Laravel release and Laravel Cloud after staging/certification.

Hosting / Application Platform:
Laravel Cloud.

Architecture:
Modular Monolith.

Financial Database:
PostgreSQL.

Real-Time Operational Store:
Redis / Laravel Cloud managed Redis-compatible cache where selected.

Background Processing:
Laravel queues / Laravel Cloud managed queues or isolated worker compute.

Frontend:
React + TypeScript where appropriate.

Agent Experience:
Responsive PWA.

Player Payment Experience:
Tenant-branded iframe only in V1.

Persistent Files / Proofs:
Private S3-compatible / Laravel Object Storage.

Observability:
Structured logging + metrics + distributed tracing / OpenTelemetry-compatible tooling.

Financial Source of Truth:
PostgreSQL only.
```

Do not write a future Laravel major number such as Laravel 17/18 into the requirement before that release exists and is officially supported. The system instead follows a controlled "latest stable supported" upgrade policy.

Framework upgrades are never automatic production events. Every major/minor framework/runtime upgrade must pass:

- staging deployment;
- database migration tests;
- tenant-isolation tests;
- financial invariant/property tests;
- authorization matrix tests;
- concurrency tests;
- provider adapter certification tests;
- iframe/browser tests;
- security scans;
- rollback verification.

## 29.2 Why Laravel is acceptable for this financial platform

Laravel provides appropriate building blocks for:

- routing/middleware;
- authentication;
- authorization through Gates/Policies;
- validation/Form Requests;
- CSRF protections for browser sessions;
- encryption/hashing primitives;
- rate limiting;
- queues/background jobs;
- database transactions;
- pessimistic row locking through `lockForUpdate()`;
- HTTP clients;
- testing.

However:

> Laravel is a framework, not a financial-integrity guarantee.

Financial correctness must be created by the application architecture and PostgreSQL constraints.

No developer may assume that Eloquent, a queue, Redis lock, frontend validation, or middleware alone makes a money operation safe.

## 29.3 Mandatory modular-monolith structure

Do not implement the product as large controllers containing business logic.

Recommended conceptual structure:

```text
app/
├── Domain/
│   ├── Tenancy/
│   ├── Authorization/
│   ├── Agents/
│   ├── Players/
│   ├── PaymentAccounts/
│   ├── Deposits/
│   ├── ManualDeposits/
│   ├── Withdrawals/
│   ├── FloatLedger/
│   ├── Routing/
│   ├── Presence/
│   ├── Ranking/
│   ├── Fraud/
│   ├── Integrations/
│   ├── Iframe/
│   ├── Telegram/
│   ├── Reporting/
│   └── Audit/
│
├── Application/
│   ├── Commands/
│   ├── Queries/
│   ├── Services/
│   └── DTOs/
│
├── Infrastructure/
│   ├── Persistence/
│   ├── Providers/
│   ├── Queues/
│   ├── Cache/
│   ├── Storage/
│   └── Observability/
│
└── Http/
    ├── Controllers/
    ├── Middleware/
    ├── Requests/
    └── Resources/
```

Controllers should:

1. authenticate/request-validate;
2. authorize;
3. call an application command/service;
4. serialize the result.

Controllers must not directly implement multi-step financial posting logic.

## 29.4 PostgreSQL remains authoritative

The following must live in PostgreSQL and must not depend solely on Redis/Cloud queue state:

- agent digital float;
- immutable ledger;
- routing exposure;
- hard float holds;
- deposit state;
- manual-deposit state;
- withdrawal state;
- assignment version;
- external transaction reference registry;
- idempotency records;
- ProviderOperation journal;
- audit/state-transition events;
- configuration snapshots that affect financial history.

Financial mutations use:

```text
DB transaction
+
row-level locking where required
+
current-state / assignment-version guards
+
unique constraints
+
append-only ledger
+
idempotency
```

Laravel's `lockForUpdate()` may be used inside `DB::transaction()` for the agent float-account critical section.

## 29.5 Redis role

Redis is permitted for:

- live agent presence;
- routing candidate cache;
- cache;
- rate limiting;
- sessions where appropriate;
- temporary non-financial operational state;
- coordination for non-financial workloads.

Redis is **not** the sole authority for:

- balances;
- ledger;
- provider finality;
- hard holds;
- routing exposure;
- transaction final state.

If Redis/presence is unavailable, new routing should fail closed when current agent presence cannot be confidently established. Existing assigned/financial transactions continue from PostgreSQL.

## 29.6 Laravel queues / Laravel Cloud queues

Queues may process:

- Telegram notifications;
- outbound webhook/callback retry;
- provider status reconciliation;
- ranking jobs;
- fraud analysis;
- report generation;
- presence aggregation;
- expiry workers;
- reconciliation;
- non-blocking audit/event fan-out.

Critical rule:

> A queue must not be the only place where the authoritative financial state transition is recorded.

For a financial action:

```text
Synchronous DB transaction
→ authoritative state / hold / ledger / outbox intent committed
→ queue handles downstream asynchronous work
```

Queue jobs must be idempotent because at-least-once or duplicate execution is always treated as possible.

## 29.7 Laravel Cloud deployment architecture

Recommended production topology:

```text
Internet
   │
Edge / WAF / DDoS controls
   │
Laravel Cloud Application Compute
   │
   ├── Laravel HTTP/API/Iframe application replicas
   │
   ├── Isolated background / managed queue workers
   │
   ├── Serverless / Managed PostgreSQL
   │
   ├── Redis-compatible cache/presence resource
   │
   └── Private object storage
```

Production must have separate environments:

```text
Development
Staging
Production
```

Each environment has separate:

- database;
- cache/Redis;
- secrets;
- provider credentials;
- Telegram credentials;
- iframe allowed origins;
- callback/webhook credentials;
- object-storage namespace/bucket where possible.

Production credentials are never copied into development.

## 29.8 Laravel Cloud scaling

Application HTTP compute may scale horizontally.

Worker/background workloads should be isolated from user-facing HTTP traffic when volume becomes meaningful.

Scaling never replaces financial serialization. If 100 Laravel replicas process requests simultaneously, PostgreSQL row locks/constraints/state guards still enforce correctness.

## 29.9 Laravel Octane / long-lived runtimes

Laravel Octane / FrankenPHP may be introduced only after benchmarks show a need.

If enabled:

- no tenant/request context may live in mutable global/static/singleton state across requests;
- tenant isolation must be specifically tested under reused workers;
- request-scoped services must reset cleanly;
- memory-leak/worker-recycle policy must be tested;
- full authorization/tenant-isolation suite must run under the Octane runtime.

Performance optimization must never create cross-tenant context leakage.

## 29.10 API standards

Primary external synchronous API:

- REST/JSON over HTTPS;
- OpenAPI for HTTP contract;
- AsyncAPI where useful for event contracts;
- OAuth 2.0 M2M / API key-HMAC / mTLS depending on adapter capability;
- scoped credentials;
- signed callbacks/webhooks;
- `application/problem+json` style errors;
- mandatory idempotency for financial mutations;
- versioned endpoints such as `/v1`.

Provider-specific security can be stronger but never weaker than the certified integration minimum.

## 29.11 Dependency/package policy

Third-party Laravel/PHP packages are supply-chain dependencies.

Rules:

- use mature, maintained packages only;
- minimize package count;
- pin/lock dependencies through Composer lockfile;
- automated dependency vulnerability scanning;
- no abandoned package in financial/auth path;
- review transitive dependencies;
- no package may bypass tenant/authorization/ledger invariants;
- security updates are staged and tested promptly.


## 29.12 Pure-DB Financial Transaction Rule

Financial `DB::transaction()` closures are pure database critical sections.

Inside such a closure, permitted work is limited to:

- authoritative transaction rows;
- routing exposure;
- hard float hold;
- agent float account;
- immutable ledger;
- external-reference registry;
- ProviderOperation intent/result rows where part of the same DB finality commit;
- state transition events;
- outbox;
- audit.

Prohibited inside financial DB transactions:

- provider HTTP calls;
- Telegram sends;
- webhooks/callback sends;
- email;
- ordinary `dispatch()`;
- queued listener side effects;
- external cache dependence;
- arbitrary external I/O.

The outbox row is the only permitted asynchronous trigger from a financial commit.

Non-financial queued work dispatched from a DB transaction must use after-commit semantics.

`DB::transaction()` deadlock retry is permitted only for pure-DB closures. Provider/network calls must never exist inside a closure that Laravel might retry.

Raw `lockForUpdate()` outside an open DB transaction is prohibited.

## 29.13 Explicit TenantContext Standard

Tenant isolation must not depend on `auth()` being present deep in the domain layer.

Use an explicit request/job-scoped `TenantContext`.

Sources:

```text
HTTP backoffice/agent request
→ authenticated user tenant

Provider API
→ API credential tenant

Iframe
→ checkout-session tenant

Queue job
→ scalar tenant_id in payload

Scheduled per-tenant work
→ explicit TenantContext::runAs(...)
```

Rules:

1. tenant-scoped query with missing TenantContext throws;
2. missing context must never silently mean "unscoped";
3. jobs carry scalar IDs + tenant_id, not serialized Eloquent financial models;
4. mandatory job middleware sets/clears TenantContext;
5. cross-tenant SaaS analytics use an explicit allowlisted/audited SaaS context escape hatch;
6. cache/Redis keys are tenant-prefixed;
7. exports/storage paths are tenant-prefixed;
8. notifications/webhooks re-verify tenant ownership at execution time;
9. Octane/long-lived runtime must reset TenantContext after every request/job.

## 29.14 Canonical Financial Lock Order

When an operation touches multiple financial rows, acquire locks in this order:

```text
1. Transaction row
2. AgentFloatAccount row
3. RoutingExposure / FloatHold rows for this transaction
4. ExternalTransactionRefRegistry insertion via unique constraint
5. FloatLedgerEntry append
6. Outbox / TransactionStateEvent / Audit inserts
```

Never acquire AgentFloatAccount first and then a transaction row.

Pure exposure/hold release may use conservative release semantics without taking the account lock where implementation proves it cannot create an unsafe availability result.

Future multi-account transfer, if introduced, locks float accounts in ascending primary-key order.

Recommended financial DB connection protections include bounded:

- lock_timeout;
- statement_timeout;
- idle_in_transaction_session_timeout.

Residual deadlocks are retried only at pure-DB transaction boundaries with stable idempotency/provider-operation identities.

## 29.15 Deployment / Migration Safety

All production deployments follow:

```text
EXPAND
→ TOLERATE
→ ENABLE
→ CONTRACT
```

Rules:

1. financial/state-machine statuses use TEXT/VARCHAR + CHECK or lookup FK, not PostgreSQL native ENUM;
2. expand first: add nullable/additive schema and widen accepted values;
3. old/read paths tolerate future/unknown statuses by rendering safely and offering no action;
4. enable new writers only after fleet rollout;
5. destructive contract steps lag by at least one fully deployed release;
6. financial/ledger tables are additive-only and migration-lint protected;
7. large-table indexes use concurrent creation where supported and appropriate;
8. queue payloads are versioned scalar data and must remain compatible across rolling overlap;
9. unknown-status tolerance tests are mandatory;
10. application rollback must remain schema-compatible;
11. exact Laravel Cloud rollout/migration/worker-restart semantics must be re-verified against current official Laravel Cloud documentation before production runbook signoff.

The V4 values `FROZEN_FOR_REVIEW`, `PENDING`, `RISK_FROZEN`, reason `version`, `PendingReversal`, `callback_ack_semantics`, and `agent_confirmed_unpaid` are introduced under this standard.


# 30. API Reliability

## 30.1 Idempotency

Every API call that can create financial effect requires an idempotency key.

Rule:

```text
Same idempotency key + same payload
→ return the stored result
→ zero additional financial effect

Same idempotency key + different payload
→ reject with IDEMPOTENCY_PAYLOAD_MISMATCH
→ zero financial effect
```

Idempotency records have an explicit retention period appropriate to provider replay windows.

## 30.2 Provider operation journal

Before every outbound financial provider call, persist a ProviderOperation intent containing:

- tenant;
- integration;
- transaction reference;
- operation type;
- idempotency key;
- payload hash;
- status;
- attempt count;
- timestamps.

Provider timeout means `AMBIGUOUS`, not automatically `FAILED`.

## 30.3 Pending/recovery states

Provider-pending states remain durable.

Recovery preference:

1. status lookup by external/provider reference;
2. safe retry with same idempotency key;
3. circuit-break/alert;
4. RECOVERY_PENDING and staff runbook if ambiguity persists.

## 30.4 Transactional outbox/inbox

State/ledger changes and event-intent creation commit in one database transaction.

Workers publish callbacks/events from the outbox.

Inbound provider callbacks use an inbox/replay-shield record.

## 30.5 Circuit breaker

Repeated provider failures can open a circuit.

Circuit state affects new-session acceptance according to the degradation matrix, while safe recovery of already-paid transactions continues.

## 30.6 Webhook/callback delivery

Outbound webhooks/callbacks are:

- signed;
- timestamped;
- idempotent;
- at-least-once;
- retryable with exponential backoff;
- visible in delivery logs;
- dead-lettered after retry budget exhaustion.

Inbound callbacks verify:

- signature/authentication;
- provider/integration identity;
- timestamp/replay window;
- unique provider event reference;
- payload integrity.

Unsigned provider callbacks, if supported at all, must not independently establish financial finality unless corroborated by provider status lookup.

## 30.7 External API errors

Use consistent machine-readable errors, preferably `application/problem+json`, with:

- stable code;
- detail safe for external clients;
- correlation ID;
- no secret/internal stack leakage.

## 30.8 Versioning

Public API uses major versioning such as `/v1`.

Breaking changes require a new major version and migration/deprecation policy.

Webhook payloads carry schema version.


## 30.9 Permanent Finality Dedup vs Expiring Response Cache

Two different mechanisms exist.

### Expiring response/idempotency convenience

Used to return the same API response efficiently.

Example uniqueness:

```text
UNIQUE (
  integration_id,
  api_credential_id,
  operation_type,
  idempotency_key
)
```

These records may have a defined retention period.

### Permanent financial dedup/finality protection

These must not expire merely because response cache expires:

- ledger `(transaction_reference, entry_type)` uniqueness;
- inbound provider event references;
- shared external transaction reference registry;
- provider operation identity/finality references;
- session/provider-intent uniqueness;
- withdrawal payout-reference uniqueness as implemented through registry.

When the caller provides a stable provider intent reference:

```text
UNIQUE (
  integration_id,
  provider_intent_reference
)
```

This uniqueness survives API credential rotation.

Response-cache miss after credential rotation may occur by design; provider-intent uniqueness still prevents a second live financial/session intent.

## 30.10 Monetary Wire Format

All money amounts in:

- REST APIs;
- webhooks;
- PSP callbacks;
- iframe `postMessage`;
- queue payload contracts;

are represented as decimal strings with explicit currency.

Example:

```json
{
  "amount": "1000.00",
  "currency": "ETB"
}
```

Do not use binary floating-point JSON numbers as authoritative money fields.

Contract rules:

- validate currency scale;
- PostgreSQL uses fixed precision;
- PHP treats financial amounts as decimal-safe strings/value objects;
- frontend uses decimal-safe arithmetic;
- `parseFloat()` or equivalent must not perform financial calculations;
- OpenAPI/AsyncAPI schemas type monetary amount as string;
- contract tests fail any numeric-typed financial amount field.


# 31. API / Developer Portal

The external integration documentation should be generated from machine-readable specifications and include:

- Quick Start
- Authentication
- Environments
- Checkout Session API
- Player identity/mapping
- Deposit lifecycle
- Withdrawal lifecycle
- Manual deposit capability if provider-facing
- Webhooks
- Transaction states
- Idempotency
- Error format
- Signatures
- Security requirements
- Sandbox
- Certification
- Versioning
- Changelog
- Status/health guidance

## 31.1 Integration onboarding wizard

Suggested flow:

1. Select provider/adapter or custom API
2. Select environment
3. Configure authentication
4. Configure provider endpoints/capabilities
5. Configure player mapping
6. Configure currency
7. Configure payment model
8. Configure webhooks/callbacks
9. Test connectivity
10. Run certification
11. Enable production

## 31.2 Sandbox scenarios

Include automated tests for:

- player found/not found;
- normal deposit;
- customized deposit;
- manual deposit;
- duplicate external transaction ID;
- idempotent duplicate request;
- successful withdrawal;
- withdrawal cancellation;
- provider timeout;
- provider 5xx;
- duplicate webhook;
- signature failure;
- transaction status recovery.

---

# 32. Provider/Integration Backoffice

Per tenant/provider integration pages should include:

- Overview
- Environment
- Capabilities
- Credentials metadata
- Endpoints/configuration
- Currency
- Mappings
- Webhooks
- API logs
- Webhook logs
- Health
- Certification
- Security
- Versions
- Audit history

Sensitive secrets should never be repeatedly displayed after creation.

Logs must redact authorization headers, secrets, tokens, and sensitive account details according to permissions.

---

# 33. Transaction State Models

These state machines are normative. Terminal financial states are immutable except through typed compensating/reversal flows.

## 33.1 Deposit

```text
CREATED
  ├─→ NO_AGENT_AVAILABLE

CREATED
→ AGENT_ASSIGNED
→ AWAITING_PAYMENT
  ├─→ EXPIRED
→ PAYMENT_SUBMITTED
  ├─→ PAYMENT_NOT_FOUND
→ PROVIDER_CREDIT_PENDING
  ├─→ RECOVERY_PENDING
  ├─→ FAILED_PROVIDER
→ CONFIRMED
```

`customization_type = NONE | DOWNWARD | UPWARD` is an attribute of CONFIRMED, not a separate terminal state.

`AGENT_REVIEWING` is not a financial state. "Agent opened request" is recorded as an analytics/audit event.

Deposit assignments never redirect after account display.

## 33.2 Manual Deposit

```text
DRAFT
→ VALIDATED / HARD_HOLD_CREATED
→ PROVIDER_CREDIT_PENDING
  ├─→ RECOVERY_PENDING
  ├─→ FAILED_PROVIDER
→ CONFIRMED
```

Manual Deposit is stored separately from main DepositRequest operational KPIs.

## 33.3 Withdrawal

```text
CREATED
→ HOLD_PENDING
  ├─→ HOLD_FAILED
→ PLAYER_BALANCE_HELD
→ AGENT_ASSIGNED
  ├─→ REDIRECT (new assignment version, if configured reason/action permits)
→ PROCESSING
  ├─→ REDIRECT                [guarded per §16.16]
  ├─→ CANCEL_PENDING          [guarded per §16.16; only before PAYOUT_CLAIMED]
  ├─→ FROZEN_FOR_REVIEW       [BLOCKED/RISK_FROZEN or staff risk freeze]
FROZEN_FOR_REVIEW
  ├─→ PAYOUT_CLAIMED          [VERIFIED PAID; dual-controlled staff exit]
  ├─→ REDIRECT                [VERIFIED UNPAID; dual-controlled staff exit]
  ├─→ CANCEL_PENDING          [VERIFIED UNPAID; dual-controlled staff exit]
→ PAYOUT_CLAIMED
→ PROVIDER_CONFIRM_PENDING
  ├─→ RECOVERY_PENDING
→ CONFIRMED
```

Final cancellation:

```text
CANCEL_PENDING
→ PROVIDER_RELEASE_PENDING
→ CANCELLED
```

Withdrawal REDIRECT is not a terminal state; it revokes the old assignment and creates a new assignment version while the provider hold remains.

After `PAYOUT_CLAIMED`, normal cancellation and reassignment are prohibited.

## 33.4 Compare-and-set transition rule

State transitions use server-side compare-and-set/current-state guards.

Duplicate clicks, delayed Telegram opens, retries, and stale assignment actions must become harmless no-ops/rejections.

Example:

```text
UPDATE withdrawal
SET ...
WHERE id = ?
AND status = 'PROCESSING'
AND assignment_version = ?
```

Exactly one valid transition wins.

# 34. Reconciliation

There is **no settlement workflow**. Reconciliation is a control/reporting function.

## 34.1 Agent ledger identity

For any period:

```text
Opening Digital Float
+ Confirmed Withdrawals
- Confirmed Normal Deposits
- Confirmed Manual Deposits
+ Admin Top-ups
- Admin Deductions
+ Commission Credits
+ Adjustment Credits
- Adjustment Debits
+/- Reversals
= Closing Digital Float
```

The agent float projection must equal full ledger replay.

## 34.2 Hold/exposure hygiene

The system continuously verifies:

- no terminal transaction retains an ACTIVE routing exposure;
- no terminal transaction retains an ACTIVE hard hold;
- every converted hold maps to exactly one matching ledger entry;
- aged holds/exposures trigger alerts.

## 34.3 Provider-side reconciliation

For provider operations:

- SUCCESS credit operation must correspond to a confirmed deposit/manual deposit debit;
- SUCCESS withdrawal finalization must correspond to one withdrawal credit;
- cancelled withdrawal must have provider release/refund success in adapters requiring it;
- ambiguous operations older than recovery SLA are escalated.

Provider statement ingestion may be added where providers expose statements/files.

## 34.4 Closing report

Closing is report-only.

No click/action "settles" or closes the agent.

Closing periods use the tenant timezone effective when generated. The report snapshots the timezone used so historical reports do not silently change if tenant timezone later changes.

# 35. Audit Logging

Immutable audit events are required for:

- financial adjustments;
- deposit/withdrawal actions;
- manual deposits;
- customized deposits;
- agent status/blocking;
- payment-account changes;
- agent hierarchy changes;
- permission/role changes;
- ranking configuration;
- manual ranking overrides;
- presence settings;
- routing settings;
- fraud settings;
- tenant branding/settings;
- provider/API configuration;
- credential rotation/revocation metadata;
- iframe configuration;
- emergency controls.

Audit data should capture:

- actor;
- tenant;
- action;
- entity;
- before value;
- after value;
- date/time UTC;
- displayed timezone;
- IP;
- device/session;
- reason when required;
- correlation/request ID.

No tenant user can delete audit history.

---

# 36. System Health Center

SaaS operators need platform-wide observability:

- transactions per minute;
- deposit/withdrawal queue depth;
- pending duration distributions;
- provider API latency;
- provider success/error rate;
- webhook delivery health;
- Telegram delivery health;
- browser/PWA push delivery health;
- WebSocket/presence infrastructure health;
- Redis/database/event-stream health;
- abnormal retries;
- idempotency conflicts;
- tenant integration status;
- iframe session failures;
- fraud alert volume;
- unusually long provider-pending financial operations.

---

# 37. Security Requirements

## 37.1 Authentication

Backoffice:

- MFA required for SaaS Owner/Admin;
- MFA required/recommended for high-risk tenant roles;
- strong session management;
- session/device visibility and revocation;
- re-authentication for dangerous actions.

Agent authentication:

- secure password/session policy;
- device/session revocation;
- optional tenant-configurable agent MFA;
- Telegram is notification-only and never replaces agent authentication.

## 37.2 Authorization

- server-side permission enforcement;
- deny by default;
- tenant context derived from authenticated identity/credential;
- object-level authorization for every resource;
- function-level authorization for every action;
- permission anti-self-escalation rules from §5;
- SaaS-only iframe capabilities unavailable to tenant users.

## 37.3 Secrets

- KMS/secret manager encryption;
- no secrets in application logs;
- separate sandbox/production credentials;
- credential scoping;
- rotation/revocation;
- dual-secret overlap during safe rotation;
- secret shown only when operationally necessary.

## 37.4 Financial concurrency

All float mutations are serialized through the agent float account row or equivalent database lock.

Financial transactions use fixed-precision decimal arithmetic only.

The database, not Redis/client state, is authoritative for:

- ledger balance;
- hard holds;
- routing exposure;
- transaction financial state.

## 37.5 Proof storage

If proof upload is enabled:

- private object storage;
- signed short-lived read URLs;
- malware scanning where appropriate;
- file type/size limits;
- permission-controlled viewing;
- retention policy;
- no predictable public URL.

## 37.6 Rate limiting

Apply limits by:

- tenant;
- API credential;
- player/session;
- IP/device where appropriate;
- agent;
- endpoint risk class.

## 37.7 PII/account data minimization

Agents see only what is necessary to process their assigned request.

Sensitive values requiring masking/redaction include:

- player phone/account;
- withdrawal payout destination;
- agent bank/mobile-money account in broad reports;
- full player identity;
- provider credentials/tokens.

Logs/traces must use centralized redaction, not developer-by-developer discipline.

## 37.8 Iframe/browser security

- strict CSP/frame-ancestors;
- origin-validated postMessage;
- no state-mutating parent messages;
- short-lived one-time bootstrap;
- no financial truth in URL query parameters;
- server authoritative state;
- third-party-cookie-independent design;
- XSS-safe tenant branding (no raw tenant HTML).

## 37.9 Provider/callback security

Support provider-specific:

- OAuth2 M2M;
- API key/HMAC;
- mTLS;
- IP allowlisting;
- signed callbacks.

Replay prevention uses event reference + timestamp/nonces where appropriate.

## 37.10 Time authority

All expiry, SLA, ranking, hold, and state-machine timers use server/DB time.

Client timestamps are advisory metadata only.

# 37A. Application Security and Penetration-Testing Program

Security must be designed against attack classes rather than attempting to identify one specific hacking tool.

An attacker may use Burp Suite, OWASP ZAP, Nmap, sqlmap, ffuf, Nuclei, Metasploit, a browser console, curl, Postman, custom Python, custom PHP, or completely private tooling. Blocking a tool's User-Agent is not a meaningful security control.

The platform must remain safe even when the attacker knows all public endpoint paths and can freely modify every client-controlled request field.

## 37A.1 Highest-risk attack classes for this platform

Priority order:

1. financial race conditions / duplicate financial effect;
2. broken tenant/object-level authorization (BOLA/IDOR);
3. permission escalation;
4. false withdrawal payout claims;
5. provider/webhook forgery and replay;
6. agent/admin account takeover;
7. manual-deposit abuse;
8. external transaction reference reuse;
9. SQL injection;
10. stored/reflected XSS;
11. SSRF through configurable callback/provider URLs;
12. CSRF/session abuse;
13. credential stuffing/brute force;
14. API fuzzing/mass assignment;
15. insecure direct access to files/proofs;
16. dependency/supply-chain vulnerabilities;
17. exposed infrastructure/services;
18. DDoS/resource exhaustion.

## 37A.2 BOLA / IDOR / tenant isolation

Never trust `tenant_id` supplied by a browser/client as authority.

Server derives tenant context from authenticated identity/API credential.

For every object:

```text
Authenticate
→ derive tenant
→ load resource in tenant scope
→ authorize action through Policy/Gate/effective permission
→ execute
```

Guessing another tenant's UUID/ID/reference must yield no data or action.

Tenant isolation testing must cover APIs, reports, exports, object storage, queues, Telegram payloads, callbacks, audit pages, search, and background jobs.

## 37A.3 Client parameter manipulation

All browser/API input is untrusted.

Attackers may modify:

- amount;
- player ID;
- agent ID;
- tenant ID;
- account ID;
- method;
- status;
- role/permission flags;
- routing/ranking values;
- withdrawal reason/action;
- assignment version;
- provider result.

Financial truth is loaded server-side from the authoritative CheckoutSession/Transaction/Configuration snapshot.

No hidden field or disabled UI field is trusted merely because the frontend prevents editing.

## 37A.4 Mass-assignment safety

Do not map arbitrary request payloads directly into financial/domain models.

Use:

- explicit Form Requests;
- explicit DTOs/commands;
- allowlisted writable fields;
- separate input models for privileged actions.

Fields such as `tenant_id`, `status`, `ledger_balance`, `role`, `permission`, `provider_finality`, `assignment_version`, and `reason_action` are never ordinary client-writable fields.

## 37A.5 SQL injection

Use Eloquent/Query Builder/parameterized SQL.

Raw SQL is permitted only where necessary and must use bound parameters.

String-concatenated SQL using untrusted input is prohibited.

The database application role follows least privilege.

Authorized staging security tests must include automated SQL-injection testing of externally reachable parameters.

## 37A.6 XSS

Protect tenant-controlled and user-controlled text such as:

- branding;
- reason labels/descriptions;
- agent names;
- support messages;
- payment instructions;
- provider display labels.

Rules:

- escape output by default;
- no arbitrary tenant-supplied executable HTML/JavaScript;
- sanitize any deliberately supported rich text;
- Content Security Policy;
- avoid inline script;
- security-review third-party frontend components.

## 37A.7 CSRF / browser sessions

Browser-authenticated state-changing requests use Laravel/browser CSRF protections.

Session policy:

- HttpOnly;
- Secure;
- appropriate SameSite;
- session ID rotation after login/privilege changes;
- logout/session revocation;
- device/session view;
- MFA for high-risk roles;
- re-authentication for dangerous actions.

Provider server-to-server APIs do not rely on CSRF; they use API authentication/signatures.

## 37A.8 Authentication attacks

Controls:

- rate limit by account + IP/device/risk context;
- progressive throttling;
- MFA;
- secure reset flow;
- password hashing using current secure Laravel-supported algorithms;
- suspicious-login alerts where appropriate;
- avoid easy attacker-triggered permanent lockout of all agents.

## 37A.9 Permission escalation

Frontend permission flags never grant authority.

Effective permission is evaluated server-side.

No self-role/self-permission modification.

Dangerous actions require re-authentication and immutable audit events.

Permission API endpoints receive the same tenant boundary/object authorization as financial endpoints.

## 37A.10 Provider callback/webhook attacks

Every inbound financial callback must be authenticated.

Preferred controls:

- mTLS and/or cryptographic signature;
- timestamp;
- replay window;
- unique provider event ID;
- body digest;
- integration credential scope;
- source allowlist where operationally useful;
- inbox/replay registry.

A forged callback must have zero financial effect.

A repeated valid callback must also have zero duplicate financial effect.

## 37A.11 SSRF

Tenant/provider-configurable URLs create SSRF risk.

Outbound HTTP policy:

- validate scheme;
- HTTPS by default;
- block loopback/link-local/private/internal metadata IP ranges unless explicitly required through an approved connector;
- DNS-rebinding-aware validation;
- controlled egress/proxy where feasible;
- timeout/size limits;
- no arbitrary redirect-following into internal networks.

## 37A.12 File/proof security

Proof uploads are untrusted files.

Controls:

- content/type verification;
- size limits;
- malware scan where supported;
- random object names;
- private storage only;
- signed short-lived downloads;
- authorization on every file fetch;
- prevent SVG/HTML active-content execution where not required;
- strip sensitive metadata when practical.

## 37A.13 Infrastructure exposure

Production scanning should verify that only required public services are exposed.

Database/Redis must not be broadly internet-accessible.

Administrative/debug endpoints must be authenticated/restricted.

Never expose:

- debug mode;
- stack traces with secrets;
- environment variables;
- Telescope/Horizon/debug dashboards without strong access controls;
- database admin interfaces publicly by default.

## 37A.14 DDoS / resource exhaustion

Use multiple controls:

```text
Edge/WAF/DDoS controls
→ Laravel Cloud ingress/compute
→ endpoint-specific rate limiting
→ tenant/credential/session/IP limits
→ downstream provider rate budgets
→ queue/backpressure controls
```

Expensive endpoints such as report exports, fraud searches, provider-status polling, proof uploads, and login attempts receive stricter budgets.

## 37A.15 Financial concurrency attacks

Security testing must deliberately send simultaneous requests attempting:

- over-reserve float;
- double-confirm deposit;
- duplicate manual deposit;
- duplicate payout finalization;
- confirm after redirect;
- cancel after payout claim;
- race expiry/payment submission;
- reuse transaction IDs;
- duplicate provider callback.

Expected result is always one valid financial outcome.

## 37A.16 Security tools used defensively

Authorized development/staging testing may use tools such as:

```text
Burp Suite
→ manual web/API interception and authorization testing

OWASP ZAP
→ automated DAST scanning

Nmap
→ verify public service/port exposure

sqlmap
→ authorized SQL-injection verification

ffuf
→ endpoint/parameter/content discovery testing

Nuclei
→ known vulnerability / misconfiguration scanning

Metasploit
→ controlled validation of known infrastructure vulnerabilities when appropriate
```

Tool use must be confined to environments/assets the organization is authorized to test.

The goal is to prove that vulnerabilities are absent or controlled, not to "block the tool".

## 37A.17 Secure development pipeline

Recommended release pipeline:

```text
Developer commit
→ code review
→ unit/domain tests
→ financial invariant/property tests
→ tenant-isolation/authorization tests
→ SAST
→ dependency scan
→ secret scan
→ container/runtime scan where applicable
→ migrations on production-shaped test data
→ staging deployment
→ DAST / API security tests
→ concurrency/failure tests
→ provider certification tests
→ approval
→ production deployment
→ continuous monitoring
```

High/critical findings block production unless formally risk-accepted by authorized security leadership.

## 37A.18 Production penetration testing

Before launch and after material security/financial architecture changes:

- independent application penetration test;
- API authorization/tenant-isolation test;
- iframe/browser security test;
- provider callback/replay test;
- financial race/concurrency test;
- cloud/configuration review.

Critical/high findings affecting financial integrity, authentication, authorization, tenant isolation, secret exposure, or remote code execution are release blockers.

## 37A.19 Bug bounty / vulnerability disclosure

After the platform reaches production maturity, consider a coordinated vulnerability disclosure program and later a scoped bug bounty.

Do not launch a public bounty before incident response, triage ownership, severity definitions, and safe-harbor/process documentation exist.

## 37A.20 Security evidence

For each production release retain:

- test results;
- dependency/security scan results;
- migration result;
- financial invariant test result;
- authorization matrix result;
- penetration-test remediation status;
- deployment commit/version;
- approval/audit record.


## 37A.21 Cross-Tenant Existence Response Uniformity

For a tenant-scoped resource:

```text
resource does not exist
and
resource exists only in another tenant
```

must return the same public status code and response body.

Recommended behavior:

```text
404
```

Do not deliberately expose foreign-resource existence through different status codes, messages, headers, or error payloads.

Avoid material timing differences where practical by using the same tenant-scoped lookup path.

No cryptographic timing-equality guarantee is required.


# 38. Data Model — Core Entities

The following is conceptual; exact physical schema may differ.

Every tenant-scoped entity carries `tenant_id` and tenant-leading indexes where practical.

### Platform/Tenant

- SaaSUser
- Tenant
- TenantBranding
- TenantSettings
- TenantSettingsHistory
- TenantCurrency
- TenantPaymentMethod
- TenantPresencePolicy
- TenantRoutingPolicy
- TenantRankingPolicy
- TenantWithdrawalReason
  - permanent unique `(tenant_id, code)`
  - immutable code
  - version
  - action
  - performance impact
  - protected_by_saas

### Authorization

- Permission
- Role
- RolePermission
- UserRole
- UserPermissionOverride

### Player

- PlayerRef
  - tenant
  - provider integration
  - provider player ID
  - masked display fields
  - first seen

### Agent

- Agent
  - status: PENDING | ACTIVE | SUSPENDED | BLOCKED | RISK_FROZEN
- AgentHierarchyCurrent
- AgentHierarchyHistory
- AgentLimitOverride
- AgentPresenceSession/Aggregate
- AgentTelegramConnection
- AgentPaymentAccount
- AgentPaymentAccountVersion
- AgentPaymentAccountApproval
- AgentRankingSnapshot
- AgentRankingOverride

Agents are never hard-deleted.

### Finance

- AgentFloatAccount
  - current balance projection
  - currency
  - monotonic sequence/version
- AgentFloatLedgerEntry
- PendingReversal
- RoutingExposure
- FloatHold
- ExternalTransactionRefRegistry

### Deposit

- DepositRequest
- DepositAssignment
- DepositPaymentAccountSnapshot
- DepositPaymentSubmission
- DepositCustomizationMetadata
- ManualDeposit

### Withdrawal

- WithdrawalRequest
  - includes FROZEN_FOR_REVIEW state
  - agent_confirmed_unpaid snapshot where applicable
- WithdrawalAssignmentHistory
- WithdrawalPayoutDestinationSnapshot
- TenantWithdrawalReason
  - permanent unique `(tenant_id, code)`
  - immutable code
  - version
  - action
  - performance impact
  - protected_by_saas
- WithdrawalReasonSnapshot

### Provider Integration

- ProviderDefinition
- ProviderAdapterVersion
- TenantProviderIntegration
- ProviderCredentialMetadata
- ProviderCapability
  - status_lookup_visibility
  - callback_ack_semantics
- ProviderOperation
- InboundProviderCallback
- WebhookEndpoint
- WebhookDelivery
- ApiLog
- IdempotencyRecord

### Iframe

- TenantIframeConfiguration
- IframeAllowedOrigin
- CheckoutSession
- CheckoutEvent

### Risk/Audit

- FraudRule
- FraudSignal
- FraudFlag
- AuditEvent
- TransactionStateEvent

## 38.1 Snapshot-at-transaction-time rule

Historical reports must not join to current mutable configuration when doing so would rewrite history.

Snapshot at transaction time:

- agent payment account;
- player payout destination;
- effective parent agent;
- withdrawal reason code/label/action/category/performance impact;
- payment method label;
- expiry duration;
- tenant timezone for generated closing report;
- relevant integration/provider references.

## 38.2 Agent float ledger

Recommended ledger fields:

- tenant;
- float account;
- sequence;
- entry type;
- signed amount;
- balance_after;
- currency;
- correlation/journal ID;
- transaction reference;
- provider operation reference;
- reversal_of;
- actor;
- reason;
- UTC timestamp.

Application role must not UPDATE/DELETE ledger rows.

## 38.3 Closed ledger entry types

V1 ledger entry types:

```text
DEPOSIT_DEBIT
WITHDRAWAL_CREDIT
MANUAL_DEPOSIT_DEBIT
ADMIN_TOPUP
ADMIN_DEDUCTION
COMMISSION_CREDIT
ADJUSTMENT_CREDIT
ADJUSTMENT_DEBIT
REVERSAL
```

Reversals are new compensating entries referencing the original entry. Originals remain immutable.


## 38.4 PendingReversal

`PendingReversal` represents a required future ledger reversal that cannot currently be posted without violating the no-negative-float invariant.

Fields:

```text
id
tenant_id
agent_float_account_id
original_ledger_entry_id   UNIQUE
amount
reason
evidence_refs
created_by
created_at
status = OUTSTANDING | POSTED
posted_reversal_entry_id
```

Rules:

1. one PendingReversal per original ledger entry;
2. creation sets agent to `RISK_FROZEN`;
3. creation raises a P1 risk alert;
4. no partial reversal posting;
5. the final `REVERSAL` is posted exactly once, in full;
6. posting is permitted only when current ledger balance is sufficient;
7. multiple obligations are evaluated oldest-first;
8. while outstanding, no new assignments/exposures/holds/manual deposits/payout claims for that agent;
9. in-flight provider operations still complete normally;
10. reconciliation reports outstanding obligations separately because they are not ledger entries until posted.

### Evaluation trigger

Inside the same agent-float-account locked transaction as every **credit posting** to a RISK_FROZEN agent:

1. post the credit that is independently due;
2. evaluate outstanding PendingReversals oldest-first;
3. while ledger balance is sufficient, post one full REVERSAL per obligation;
4. mark that PendingReversal POSTED;
5. stop when the next obligation cannot be fully posted.

A background sweeper may alert on aged obligations but must not race this serialized posting logic.

### Starvation

In-flight deposit hard holds still convert to required debits even for RISK_FROZEN agents because the player may already have been credited.

Therefore PendingReversal obligations may remain outstanding for a long time.

Aging alerts and tenant recourse/loss-ownership policy are required.

## 38.5 Closed List of AVAILABLE-Float Checks

The following operations must validate against:

```text
AVAILABLE =
ledger_balance
- active_routing_exposure
- active_hard_holds
```

inside the account-locked transaction:

1. deposit routing exposure creation;
2. deposit hard-hold creation or upward adjustment;
3. Manual Deposit hard-hold creation;
4. ADMIN_DEDUCTION;
5. debit-direction ADJUSTMENT;
6. debit-direction REVERSAL posting;
7. future outbound parent→sub-agent/internal transfer leg if ever introduced.

Adding any new float-debit operation requires explicitly adding it to this closed list.



## 38.6 PII Snapshot Retention and Crypto-Erasure

Financial/audit rows may remain immutable while sensitive payout/player data may have shorter legal retention.

Therefore sensitive snapshot data should be stored in dedicated side tables with:

- masked rendering fields;
- keyed HMAC/search token where exact-match lookup is operationally required;
- encrypted full value;
- per-tenant or per-record-class encryption key strategy capable of crypto-erasure;
- strict permissioned decryption path.

Deleting/erasing the encryption key may satisfy a permitted privacy erasure requirement without mutating the immutable financial/audit row.

Where external transaction references themselves are sensitive, durable registry may retain keyed HMAC/tokenized form rather than raw plaintext, provided collision/normalization semantics remain safe.


# 39. Important Edge Cases

## 39.1 Agent float 500, deposit request 1,000

Agent is not eligible. No ranking penalty.

## 39.2 Player requests 1,000 but pays 500

Agent uses Different Amount Received and confirms 500.

Hard hold = 500, player credit = 500, ledger debit = 500, unused exposure released.

Customized Deposit Report records the difference.

## 39.3 Player requests 1,000 but agent says 500 dishonestly

No player dispute UI exists.

The event remains auditable and fraud-analyzed. Player contacts tenant Telegram support. Support may verify and, where justified, use a controlled Manual Deposit correction or staff resolution process.

## 39.4 Player never pays

After tenant expiry (default 20 minutes), request EXPIRED; routing exposure released; no agent performance effect.

## 39.5 Player pays at the exact expiry boundary

Payment submission and expiry race through compare-and-set. Exactly one wins.

If request is already expired but real money is verified later, use Manual Deposit linked to the expired request.

## 39.6 Agent changes/deactivates bank account

Existing deposit request continues using its immutable old account snapshot. New deposits use current Active account.

## 39.7 Deposit agent goes offline

Deposit does not redirect.

Before payment: request remains tied to the original account until expiry.

After payment submission: reminders/escalation; no reassignment.

## 39.8 Provider credit times out

Hard hold remains. Status lookup/retry with same idempotency key. Never blindly double-credit.

## 39.9 Upward customized deposit exceeds available float

Block confirmation before provider call. State remains actionable.

## 39.10 Manual deposit competes with pending deposit exposure

Manual Deposit checks AVAILABLE FLOAT including routing exposure and hard holds. It cannot consume float already promised to other requests.

## 39.11 Wrong withdrawal bank/account number

Agent selects a tenant-configured reason such as INVALID_ACCOUNT_NUMBER.

If reason action = CANCEL:

- provider hold released/refunded;
- withdrawal terminal CANCELLED;
- agent float unchanged;
- player creates a new withdrawal.

## 39.12 Withdrawal account-name mismatch with required deposit/account identity

Agent selects `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT`, a SaaS-protected reason whose action is locked to CANCEL (§16.18).

The whole withdrawal is cancelled/released. Tenant configuration cannot change this reason to REDIRECT. The SaaS default performance impact is no agent penalty.

## 39.13 Agent cannot process withdrawal

If tenant reason `AGENT_UNABLE_TO_PROCESS` is configured REDIRECT, system revokes assignment and routes same held withdrawal to another eligible agent, subject to max reassignments.

## 39.14 Withdrawal redirect exhaustion

After configured redirects are exhausted/no replacement exists:

```text
ROUTING_EXHAUSTED
→ final CANCEL
→ provider hold released/refunded
```

## 39.15 Old withdrawal agent acts after redirect

Stale assignment version rejected.

## 39.16 Agent already paid then attempts cancel

After PAYOUT_CLAIMED ordinary cancellation and redirection are prohibited.

## 39.17 Provider confirm times out after payout

RECOVERY_PENDING. Do not release player hold and do not credit agent until provider finality is verified.

## 39.18 Agent/sub-agent reparented mid-transaction

Future hierarchy changes; transaction snapshot preserves old parent/effective hierarchy.

## 39.19 Payment method disabled globally/tenant-wide

New requests blocked. Existing potentially paid/in-progress requests remain safely resolvable.

## 39.20 Redis/presence outage

Financial truth unaffected.

Existing assignments remain.

New routing should fail closed if current presence cannot be safely established, unless a specifically approved fallback policy exists.


## 39.21 Agent blocked while withdrawal is PROCESSING

Do not redirect automatically.

```text
PROCESSING
→ FROZEN_FOR_REVIEW
```

Provider hold stays intact until dual-controlled staff verification resolves paid vs unpaid.

## 39.22 Agent blocked while withdrawal is only AGENT_ASSIGNED

Safe to redirect through protected reason `AGENT_UNAVAILABLE_SYSTEM` because payout has not begun.

Prior assignees remain excluded.

## 39.23 Agent blocked with paid deposit PAYMENT_SUBMITTED

Deposit never redirects.

Agent actions rejected.

Immediate resolve-on-behalf escalation.

## 39.24 Reason configuration changes while agent acts

Agent submits reason version.

Version mismatch:

```text
409 REASON_CONFIGURATION_CHANGED
```

No cancel/redirect occurs until refreshed/reconfirmed.

## 39.25 Pending reversal larger than current balance

Do not post negative ledger and do not partially reverse.

Create/retain PendingReversal and RISK_FROZEN.

Future credits trigger oldest-first evaluation.

## 39.26 PSP callback 2xx means receipt only

If adapter declares `RECEIVED_ONLY`, do not convert hard hold on 2xx.

Wait for authenticated financial finality.

## 39.27 Credential rotated and provider retries same intent

Response-cache key may miss because api_credential_id changed.

Permanent `(integration_id, provider_intent_reference)` uniqueness returns/prevents duplicate intent/session.

## 39.28 Foreign tenant ID vs nonexistent ID

Both return the same 404 body; no deliberate existence oracle.


# 40. Critical Design Risks and Required Controls

## 40.1 Credit-before-debit value creation

Risk: player provider wallet credited before agent float is safely reserved.

Control: routing exposure → hard float hold → provider credit → ledger debit + CONFIRMED.

## 40.2 False withdrawal confirmation

Risk: agent claims payout never sent and gains float.

Control: mandatory payout external transaction ID, shared duplicate registry, PAYOUT_CLAIMED lock, fraud analysis, player support evidence trail.

## 40.3 Wrong withdrawal destination

Risk: payout to wrong account.

Control: validated immutable destination snapshot, account/name mismatch cancellation reasons, no editing old withdrawal, new request required.

## 40.4 Cancellation after payout

Risk: player hold released after agent already paid.

Control: no CANCEL/REDIRECT after PAYOUT_CLAIMED; controlled exception path only.

## 40.5 Withdrawal liquidity intentionally unknown

Risk: agent does not actually have enough bank/mobile-money balance.

Control: withdrawal limits, method availability, cancellation/redirect performance, ranking, Busy/Offline, fraud signals. The platform intentionally does not add a second physical-liquidity balance.

## 40.6 Deposit reassignment

Risk: player pays an old account after system redirects.

Control: deposits never redirect after account assignment/display.

## 40.7 Provider timeout ambiguity

Control: idempotency, provider operation journal, status lookup, pending/recovery states, reconciliation.

## 40.8 Manual Deposit abuse

Control: tenant toggle, separate permission, limits, mandatory external transaction ID/reason, sufficient available float, hard hold, audit, dedicated report, fraud analytics, performance exclusion.

## 40.9 Customized Deposit abuse

Control: immutable requested vs confirmed values, report, agent statistics, fraud thresholds, support lookup.

## 40.10 Ranking gaming

Control: unique-player weighting/caps, circular-flow analytics, sample confidence, speed plausibility floor, activity weight bounded.

## 40.11 Presence gaming

Control: multi-signal presence, synthetic-pattern detection, screen time is not financial truth.

## 40.12 Permission escalation

Control: platform boundary, no self-modification, dangerous-permission MFA, audit alerts, dual control for selected high-risk exceptions.

## 40.13 Payment-account switching race

Control: atomic Active-account change, transaction snapshot, routing selection lock/version.

## 40.14 External reference reuse

Control: unified external reference registry across deposits/manual/withdrawal payouts.

## 40.15 Cross-origin iframe/browser restrictions

Control: CSP, origin validation, one-time bootstrap, third-party-cookie-independent session design, browser/WebView certification matrix.

## 40.16 Recovery-state accumulation

Control: Health Center dwell-time alerts, aged hold alarms, provider reconciliation, staff runbooks.

# 41. Items Explicitly Not in V1

Unless later approved:

- sportsbook/casino functions;
- player-agent messaging/chat;
- player dispute buttons/forms;
- settlement workflows;
- physical cash/liquidity balances;
- automatic commission calculation;
- manual withdrawal by agent;
- deposit reassignment/redirection after an agent/payment account is assigned;
- redirect checkout mode;
- hard deletion of agents;
- hard deletion of financial transactions;
- cross-tenant agent data sharing by default;
- automatic provider assumptions not confirmed by provider documentation.

---

# 42. Recommended Delivery Modules

A practical implementation sequence:

## Phase 1 — Financial core
- Tenant isolation
- Permissions
- Agents/sub-agents
- Digital float ledger
- Payment methods/accounts
- Normal deposit
- Withdrawal
- Manual deposit
- Audit

## Phase 2 — Routing/operations
- Presence engine
- Routing engine
- Ranking engine
- Telegram linking/notifications
- Request timers/reassignment
- Emergency controls

## Phase 3 — Integration
- Canonical provider API
- Adapter framework
- Sandbox
- Idempotency/recovery
- Webhooks
- Iframe checkout sessions
- Integration backoffice

## Phase 4 — Intelligence/reporting
- Full reports
- Fraud Center
- Ranking simulation
- Health Center
- Advanced reconciliation

This phasing does not change the final requirements; it reduces financial and operational risk during implementation.

---

# 43. Definition of Done — Financial Transaction

A deposit/withdrawal implementation is not complete until it has:

- deterministic state transitions;
- idempotent financial mutation;
- immutable ledger effect;
- immutable audit trail;
- provider reference;
- recovery from timeout;
- duplicate protection;
- permission enforcement;
- tenant isolation;
- correct reporting classification;
- fraud signal generation where applicable;
- test coverage for concurrency and retries.

---

# 44. Definition of Done — Provider Adapter

A provider adapter is production-ready only after it passes:

- authentication test;
- tenant credential isolation;
- player lookup;
- normal deposit;
- customized deposit;
- manual deposit if supported;
- withdrawal creation/hold equivalent;
- withdrawal confirmation;
- withdrawal cancellation/release/refund equivalent;
- transaction status lookup;
- idempotent duplicate replay;
- timeout recovery;
- provider 4xx/5xx mapping;
- webhook/callback verification if used;
- reconciliation test;
- load and rate-limit test;
- audit/log redaction test.

---

# 45. Final Product Definition

The product is a **multi-tenant, white-label, prepaid betting agent payment infrastructure platform** that enables betting operators to connect human cash/mobile-money/bank agents to player deposits and withdrawals through a provider-independent integration layer.

Its essential boundaries are:

```text
Provider/PAM/Paydrom
        ↕
Secure Provider Integration
        ↕
Tenant-Specific Iframe Checkout
        ↕
Routing + Presence + Ranking
        ↕
Agent / Sub-Agent
        ↕
Agent Bank/Mobile-Money Account
        ↕
Player
```

The system's authoritative internal pillars are:

1. **Digital Float Ledger**
2. **Transaction State Machine**
3. **Provider Adapter Layer**
4. **Real-Time Agent Eligibility**
5. **Scheduled Performance Ranking**
6. **Tenant-Isolated Permissions and Configuration**
7. **Fraud & Risk Reporting**
8. **Immutable Audit and Reconciliation**
9. **Personal Telegram Notifications**
10. **SaaS-Controlled Secure Iframe Integration**

# 46. Financial Invariants

These invariants must be implemented as code/database constraints where possible and covered by automated invariant/property tests.

## 46.1 Ledger

1. Ledger is append-only.
2. No application UPDATE/DELETE on ledger entries.
3. Fixed-precision decimal only.
4. Every agent float account has a monotonic sequence.
5. `balance_after(n) = balance_after(n-1) + amount(n)`.
6. One confirmed normal deposit produces exactly one `DEPOSIT_DEBIT`.
7. One confirmed manual deposit produces exactly one `MANUAL_DEPOSIT_DEBIT`.
8. One confirmed withdrawal produces exactly one `WITHDRAWAL_CREDIT`.
9. Reversal is a new entry, never an edit.

## 46.2 Availability

```text
available =
ledger_balance
- active_routing_exposure
- active_hard_holds
```

Rules:

- available may never become negative;
- negative ledger balance prohibited;
- pending withdrawals do not increase available float;
- all float-consuming checks run inside the same database transaction that creates the exposure/hold/ledger entry.

## 46.3 Holds/exposures

Every routing exposure/hard hold must end as:

```text
RELEASED
or
CONVERTED
```

Orphaned aged holds/exposures create a P1 operations alert.

## 46.4 Financial finality

Deposit CONFIRMED requires:

- provider credit finality reference;
- exactly one matching ledger debit;
- no active hold/exposure.

Withdrawal CONFIRMED requires:

- payout external reference;
- provider finalization reference;
- exactly one matching ledger credit.

`EXPIRED`, `PAYMENT_NOT_FOUND`, `NO_AGENT_AVAILABLE`, and a normally cancelled withdrawal do not post agent financial ledger movements.


## 46.5 V4 Additional Financial / State Invariants

1. **Debit-direction reversal safety:** a negative REVERSAL posts only when ledger balance can support the full reversal under the account lock. Otherwise one PendingReversal is created.
2. **No partial PendingReversal posting:** one obligation becomes one full REVERSAL entry.
3. **Risk-frozen conservation:** while any PendingReversal is OUTSTANDING, no new assignments, routing exposures, hard holds, manual deposits, or PAYOUT_CLAIMED transitions are created for the agent. Already-started provider operations still complete.
4. **Agent-status action matrix:** agent-initiated transaction actions are allowed exactly according to §3.6, not by a generic ACTIVE-only rule.
5. **One active withdrawal assignment:** at most one unrevoked assignment per withdrawal.
6. **Distinct redirect assignees:** withdrawal assignees are pairwise distinct; assignment count ≤ max_reassignments + 1.
7. **Reason snapshot/action coupling:** every cancel/redirect transition stores the exact reason code/version/action/performance-impact snapshot that authorized the executed transition.
8. **Provider-operation/ledger coupling:** no final SUCCESS financial provider operation without exactly one corresponding ledger finality entry where that operation requires a ledger entry; no ledger finality entry without recorded provider/PSP finality.
9. **Permanent dedup backstop:** expiration of an API response-cache/idempotency convenience record can never permit a second financial effect.
10. **Currency coherence:** tenant, float account, ledger entry, transaction, and provider operation currency must agree.
11. **Hold/state coupling:** active routing exposure and hard hold states must correspond to the allowed transaction states defined by the state machines.
12. **Money wire safety:** authoritative money is never represented as binary floating point across external/internal message contracts.
13. **FROZEN_FOR_REVIEW safety:** no redirect/cancel from this state except through the dual-controlled VERIFIED UNPAID exits; no payout finalization from this state except through VERIFIED PAID → PAYOUT_CLAIMED.


# 47. Withdrawal Reason Configuration — Detailed Backoffice Requirement

Each tenant receives a configurable **Withdrawal Reasons** page.

Example:

| Reason | Category | Action | Agent Performance | Status |
|---|---|---|---|---|
| Account name mismatch with deposit identity | Player details | CANCEL | No impact | Active |
| Invalid account number | Player details | CANCEL | No impact | Active |
| Account not found | Player details | CANCEL | No impact | Active |
| Agent unable to process | Agent | REDIRECT | Negative | Active |
| Agent payment method temporarily unavailable | Agent/External | REDIRECT | Tenant choice | Active |
| Bank/mobile-money network outage | External | REDIRECT or CANCEL | No impact | Active |

Admin capabilities:

```text
[Add Reason]
[Edit]
[Activate / Deactivate]
[Reorder]
[Choose Action: CANCEL / REDIRECT]
[Choose Performance Impact]
```

Rules:

1. Agent selects the reason only.
2. The reason configuration controls action.
3. CANCEL releases/refunds provider hold and terminates the withdrawal.
4. REDIRECT keeps provider hold and payout destination unchanged, increments assignment version, and routes to a new eligible agent.
5. REDIRECT is allowed only before PAYOUT_CLAIMED and never from FROZEN_FOR_REVIEW except through the dual-controlled VERIFIED-UNPAID staff exit (§16.15).
6. If redirect limit is exhausted/no replacement exists, system uses `ROUTING_EXHAUSTED` and cancels.
7. Historical transaction snapshots preserve the exact reason/action configuration used at that time.
8. Used reasons are soft-deactivated, never hard-deleted.
9. SaaS provides the protected system reasons defined in §16.18; their actions are locked and tenants cannot delete them.
10. Reason changes apply only to future selections.

11. Protected reasons (§16.18) display their action read-only.
12. All reason edits/reactivations follow the versioning and submission-handshake rules in §16.17.

# 48. Non-Functional Requirements

## 48.1 Reliability / disaster recovery

Before production, define and test:

- RTO;
- RPO;
- backup frequency;
- encrypted backup storage;
- restore drills;
- multi-AZ/HA requirements;
- database failover;
- event/outbox recovery.

Financial transactions fail closed when PostgreSQL is unavailable.

## 48.2 Retention

Define per-data-class retention for:

- financial ledger;
- audit events;
- external transaction registry;
- provider operation journal;
- API/webhook logs;
- proof files;
- checkout sessions;
- presence raw events/aggregates;
- ranking snapshots;
- fraud signals.

Financial/audit retention must satisfy applicable legal/regulatory requirements.

## 48.3 Tenant offboarding

Tenant termination/offboarding requires:

- export of permitted financial/audit data;
- credential revocation;
- iframe disablement;
- webhook disablement;
- agent access disablement;
- secret crypto-shredding where applicable;
- preservation/archival of legally required financial/audit records;
- no accidental deletion of shared SaaS/provider definitions.

## 48.4 Observability

Monitor:

- provider latency/error rates;
- pending-state dwell times;
- aged holds/exposures;
- no-agent routing rates;
- Redis presence health;
- Telegram delivery;
- webhook/callback backlog;
- outbox lag;
- reconciliation mismatches;
- permission/security events;
- iframe session errors.

## 48.5 Performance and scale

Design for large tenants without requiring microservices for the financial core.

Recommended:

- PostgreSQL financial core;
- Redis for real-time presence/cache;
- event stream for asynchronous events;
- stateless API/iframe web tiers;
- read replicas for reports;
- warehouse/columnar analytics as scale requires.

# 49. Decisions and Rationale — Consolidated

This section records key business decisions so engineering does not accidentally "improve" them into a different product.

## 49.1 Only digital float

**Decision:** show/manage one Agent Digital Float balance only.

**Why:** simplify prepaid operation and avoid inaccurate self-reported cash-liquidity ledgers.

## 49.2 No settlement workflow

**Decision:** agents prepay. There is no settlement button/process.

**Why:** agent works from prepaid float; closing is a report, not a settlement action.

## 49.3 Deposit routing is permanent

**Decision:** deposit never redirects to a different agent/payment account after assignment/display.

**Why:** the player may already be sending real money to that exact account.

## 49.4 Withdrawal can redirect

**Decision:** only withdrawals may redirect to other agents before PAYOUT_CLAIMED.

**Why:** player has not paid the agent; provider funds remain held and the payout destination remains the same.

## 49.5 Cancellation reason controls behavior

**Decision:** tenant configures each withdrawal reason as CANCEL or REDIRECT.

**Why:** behavior should be policy-driven, not agent choice.

## 49.6 Account-name mismatch

**Decision:** the account-name mismatch reason is SaaS-protected with its action locked to CANCEL (§16.18); default performance impact is no agent penalty.

**Why:** sending money to a mismatched destination is unsafe and is normally not the agent's fault; the safety action must not be removable by tenant misconfiguration.

## 49.7 Maximum reassignments

**Decision:** default `max_reassignments = 2`, configurable.

**Why:** avoid endless bouncing while allowing another agent to process valid withdrawals.

## 49.8 Deposit transaction ID

**Decision:** every paid deposit requires external transaction ID.

**Why:** traceability, duplicate prevention, support and fraud evidence.

## 49.9 Withdrawal payout transaction ID

**Decision:** payout transaction ID is mandatory before PAYOUT_CLAIMED.

**Why:** confirming a withdrawal creates agent float and permanently finalizes player funds; stronger evidence is necessary.

## 49.10 No player dispute UI

**Decision:** no dispute button/chat inside payment product.

**Why:** tenant already handles payment complaints through Telegram support; product stays focused.

## 49.11 Manual Deposit

**Decision:** authorized agents may manually deposit by Player ID if tenant enables it.

**Why:** correct missing/partial/late deposits without rewriting historical financial transactions.

Manual Deposit is never counted as main deposit/performance.

## 49.12 Customized Deposit Report

**Decision:** customized deposits are a dedicated report for admins/permissioned staff.

**Why:** monitor amount changes and agent manipulation without adding player dispute workflow.

## 49.13 Ranking

**Decision:** default official ranking update every 3 days; date/time/timezone configurable per tenant; individual override expires at next ranking update.

**Why:** stable performance distribution with controlled administrator intervention.

## 49.14 Presence

**Decision:** system presence/screen activity helps determine whether agent is actually available; thresholds configurable per tenant.

**Why:** "Online" button alone is unreliable.

## 49.15 Telegram

**Decision:** tenant bot links each agent's Telegram numeric identity to their internal Agent ID; notifications are personal to assigned agent.

**Why:** immediate actionable notifications without making Telegram transaction authority.

## 49.16 Payment accounts

**Decision:** agent can store multiple accounts per bank/method, activate/deactivate/switch, and existing requests retain old snapshots.

**Why:** operational flexibility without rewriting transaction history.

## 49.17 Agent lifecycle

**Decision:** agents are never deleted; lifecycle restriction is represented through the authoritative status model in §3.5.

**Why:** financial and audit history must retain identity.

## 49.18 Iframe

**Decision:** V1 iframe only; configuration per tenant, editable only by SaaS Owner/SaaS Admin with permission.

**Why:** simplify provider integration and keep sensitive origin/security config under SaaS control.

## 49.19 Provider independence

**Decision:** canonical provider interface + reusable adapters/PSP callback mode.

**Why:** adding provider #20 should not rewrite routing, agents, ledger, fraud or reports.

## 49.20 Laravel + Laravel Cloud

**Decision:** Build/deploy on the latest stable Laravel major officially supported by Laravel Cloud, using Laravel Cloud as the V1 hosting/application platform.

**Current verified baseline (2026-08-17):** Laravel 13.x.

**Why:** Laravel provides mature web/application primitives while Laravel Cloud provides Laravel-focused compute, managed PostgreSQL options, caches and queue execution. Financial safety remains the application's responsibility.

## 49.21 PostgreSQL financial authority

**Decision:** PostgreSQL is the financial source of truth even while using Laravel Cloud and Redis/cache/queues.

**Why:** balances, holds, ledger, idempotency and transaction finality require transactional database enforcement and must survive cache/queue failure.

## 49.22 Security testing is mandatory

**Decision:** security testing is a release requirement, including authorization/tenant-isolation tests, concurrency attacks, dependency scanning, SAST/DAST, and authorized penetration testing.

**Why:** this platform moves player and agent value. Framework defaults are necessary but insufficient.


## 49.23 V4 Agent Status Semantics

**Decision:** distinguish SUSPENDED, BLOCKED, and RISK_FROZEN.

**Why:** administrative suspension may safely allow completion of existing work, while fraud/security states must revoke agent authority and shift in-flight ambiguity to controlled staff resolution.

## 49.24 PROCESSING Withdrawal Block Rule

**Decision:** a BLOCKED/RISK_FROZEN agent's PROCESSING withdrawal is never auto-redirected.

**Why:** the agent may already have sent external money before entering the payout reference; redirect could double-pay the player.

## 49.25 FROZEN_FOR_REVIEW

**Decision:** introduce a first-class withdrawal state for uncertain payout status.

**Why:** when the platform cannot prove paid vs unpaid, neither redirect nor cancel is safe without human evidence review.

## 49.26 Permanent Withdrawal Reason Codes

**Decision:** `(tenant_id, code)` is permanently unique; codes never reused. Disabled reasons are reactivated.

**Why:** historical reason identity must remain stable.

## 49.27 Protected Safety Reasons

**Decision:** destination-safety/system reasons have SaaS-locked actions.

**Why:** a withdrawal already identified as unsafe should not be handed to another agent through tenant misconfiguration.

## 49.28 PendingReversal

**Decision:** insufficient-balance reversal becomes a PendingReversal obligation and RISK_FROZEN state; no partial reversal.

**Why:** preserve the no-negative-float invariant without losing the recovery obligation.

## 49.29 Historical Fraud Classification

**Decision:** do not rewrite no-penalty/external/player-caused reasons into AGENT_CAUSED merely because usage is high.

**Why:** fraud controls may reduce live routing or score reviewed cases, but historical facts remain immutable.

## 49.30 Laravel Financial Side-Effect Boundary

**Decision:** financial DB transactions are pure database closures; outbox is the async bridge.

**Why:** prevents Laravel deadlock retry/rollback from duplicating provider/network side effects.

## 49.31 Explicit TenantContext

**Decision:** tenant-scoped domain/background work requires explicit TenantContext and fails closed if absent.

**Why:** queue/scheduled execution has no browser `auth()` context and must never become accidentally unscoped.

## 49.32 PSP Acknowledgement Semantics

**Decision:** adapters declare whether callback acknowledgement means `FINANCIAL_FINALITY` or `RECEIVED_ONLY`.

**Why:** HTTP receipt acknowledgement is not universally equivalent to player-wallet finality.


# 50. Open Business Decisions / Validation Items

These remain intentionally open and must be recorded when resolved:

1. **Maximum total active payment accounts default:** earlier discussion used 2 or 3; stored-per-method default is up to 6 and active-per-method default is normally 1.
2. **Parent → sub-agent float transfer:** V1 staff-only funding or typed parent-to-child transfer?
3. **Commission destination:** current working interpretation is manual `COMMISSION_CREDIT` to agent float; reconfirm.
4. **Withdrawal payout destination default source:** provider-supplied or player-entered in iframe; adapters may support both.
5. **Payment-account approval SaaS default:** AUTO APPROVE or ADMIN APPROVAL; tenant and individual-agent override remain required.
6. **Deposit proof upload default:** transaction ID only versus optional proof enabled by default.
7. **Agent MFA:** required or tenant-optional.
8. **Retention durations** per legal/data class.
9. **Dual-control threshold** for large admin top-up/deduction.
10. **Paydrom generic PSP connector behavior:** documentation/sandbox/certification still required.
11. **Account-name matching data source:** where an external payment rail does not expose payer/account-holder name, define exactly what evidence the agent uses to classify `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT`.


## 50.1 V4 Remaining Business Decisions

In addition to existing open items, these require owner/business policy:

1. **PendingReversal recourse:** if an agent remains RISK_FROZEN and never restores enough balance to satisfy the obligation, what contractual collection/write-off process applies and who bears the loss?
2. **Blocked-agent PAYOUT_CLAIMED default posture:** evidence-first staff resolution exists technically; define commercial default for disputed claims.
3. **Resolve-on-behalf limits:** maximum single amount and daily aggregate caps for staff-confirmed deposits.
4. **`ranking.run_now` vs overrides:** confirm whether manual overrides always clear on run-now (current default) or may be preserved until original expiry.
5. **Redirect handover visibility:** whether receiving agents may see prior high-level reason categories.
6. **No-cancellation DEBIT_AND_REFUND risk acceptance:** platform default is withdrawals disabled; define whether SaaS can ever approve an exception and under what governance.


# 51. Laravel / Laravel Cloud Verification Notes

These facts were verified against official Laravel/Laravel Cloud documentation on 2026-08-17 and should be re-verified during implementation because cloud/framework capabilities evolve.

- Laravel 13 documentation is the current stable major documentation used for this specification baseline.
- Laravel's Query Builder provides `lockForUpdate()` and recommends pessimistic locks be wrapped in a transaction.
- Laravel provides Gates and Policies for server-side authorization.
- Laravel includes CSRF protection for browser routes.
- Laravel provides application rate-limiting primitives.
- Laravel Cloud provides horizontally scalable application/worker compute.
- Laravel Cloud provides managed/autoscaling PostgreSQL options.
- Laravel Cloud supports Redis-compatible cache resources usable for cache, queues/sessions and direct Redis API use.
- Laravel Cloud provides managed queue options and isolated worker/background processing.

Re-check exact supported Laravel/PHP versions, Cloud queue constraints, database capabilities, regions, backup/HA behavior, and pricing immediately before production architecture is finalized.

# 52. Laravel-Specific Definition of Done

A feature touching money is not complete unless:

1. Financial operation is implemented through an application/domain service, not controller-only logic.
2. PostgreSQL transaction boundaries are explicit.
3. Required `lockForUpdate()`/row locks are used at the correct critical section.
4. Unique database constraints enforce exactly-once financial facts where possible.
5. Idempotency behavior is tested.
6. Duplicate queue delivery is safe.
7. Tenant/object authorization is tested.
8. Mass-assignment/parameter tampering is tested.
9. State transition uses current-state/assignment-version guard.
10. Ledger/hold/exposure invariants pass.
11. Failure between DB commit and provider/network call is recoverable.
12. Provider timeout produces safe ambiguity/recovery behavior.
13. Audit events are emitted.
14. Sensitive values are redacted from Laravel logs/exceptions.
15. Staging security/concurrency tests pass.

# 53. V4.4 Portal Realtime Addendum and Consistency Corrections

V4.4 adds the Agent Portal Real-Time Updates and Manual Refresh requirement and applies final consistency corrections. No locked business or financial rule changed.

1. Added §11A: automatic realtime portal updates, multi-tab/device synchronization, the realtime-is-never-financial-authority rule, the Manual Refresh control, disconnection/re-sync behavior, notification channels, critical-notification rules, the outbox-driven implementation architecture, and the agent-facing realtime/refresh Definition of Done.
2. §12.11 now defers to the mandatory §12.13 Resolve-on-Behalf controls instead of stale "may allow / may require dual approval" wording.
3. §16.7 no longer states that a reason code can be edited before use; codes are immutable from creation per §16.17.
4. §39.12 corrected: `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT` is a SaaS-protected CANCEL reason; tenant configuration cannot change it to REDIRECT.
5. §47 rule 9 is now definitive: SaaS provides the protected reasons defined in §16.18.
6. §49.6 records account-name mismatch as a SaaS-protected action locked to CANCEL, not merely a default.
7. The regression scan additionally aligned §16.3 and §16.11 with the §16.18 protected-reason model and added browser/PWA push delivery health to the §36 observability inventory.

A regression scan across realtime-vs-PostgreSQL authority, manual-refresh-vs-financial-mutation, Telegram notification authority, withdrawal-reason-code immutability, protected CANCEL reasons, and resolve-on-behalf dual control found no remaining contradictions.

V4.4 is the frozen prose baseline for PostgreSQL schema design and Laravel module design.

# 54. V4.3 Correction

V4.3 makes exactly one change relative to circulated V4.2 files: §8.5 now states the generalized no-negative-float rule, referencing the §38.5 closed AVAILABLE-check list and §46, as recorded in item 3 of the V4.2 corrections (§55). Circulated V4.2 files claimed this edit but did not contain it; V4.3 is the version in which the change log and the document body fully agree.

No other section changed.

# 55. V4.2 Final Conformance Corrections

V4.2 makes no substantive product, financial, security, or architecture changes.

It resolves the final verified merge defects from the V4.1 audit:

1. Removed the stale pre-V4 agent lifecycle list from §3.4 and pointed lifecycle vocabulary to §3.5.
2. Updated §49.17 to use the authoritative lifecycle model rather than stale `inactive` terminology.
3. Corrected §8.5 so every operation on the §38.5 closed AVAILABLE-check list is covered by the no-negative-float rule.
4. Added `deposits.resolve_on_behalf` to the §5.4 Deposits permission catalog.
5. Corrected the duplicated-word typo in the §16.4 agent-status eligibility line.

With these corrections, the prose specification is considered schema-ready. Further validation should focus on PostgreSQL DDL, constraints, transaction/locking implementation, and property/concurrency tests rather than another prose-only architecture pass.

# 56. V4.1 Conformance Audit Resolution

V4.1 applies the final conformance-audit polish without changing substantive product or financial design.

Resolved consistency items:

1. Routing eligibility now uses one authoritative rule: `agent status = ACTIVE`.
2. Redirect wording explicitly excludes FROZEN_FOR_REVIEW except via dual-controlled VERIFIED-UNPAID exit.
3. Stale pre-V4 lifecycle wording removed/repointed to the authoritative lifecycle.
4. Dangerous-permission list normalized and mandatory dual-control wording aligned with V4.
5. Permission catalog includes risk-freeze lifecycle actions and `deposits.resolve_on_behalf`.
6. Withdrawal state diagram shows PROCESSING redirect/cancel and all FROZEN_FOR_REVIEW exits.
7. Emergency controls explicitly exempt FROZEN_FOR_REVIEW from mass cancellation.
8. Redirect routing cross-references prior-assignee exclusion.
9. Float safety wording points to the §38.5 closed AVAILABLE-check list.
10. Presence-vs-lifecycle BLOCKED terminology is clarified.
11. Withdrawal-reason backoffice section reflects protected actions and version handshake.

No open design question was introduced by this patch set.

# 57. V4 Merge History

V4 incorporates:

- V3 authoritative product/architecture specification;
- first architecture review financial-integrity corrections;
- second-pass adversarial review;
- V4 Merge Amendment resolving conflicts in second-pass patches.

Key supersessions:

- blocked-agent PROCESSING withdrawals no longer auto-redirect; they enter FROZEN_FOR_REVIEW;
- agent lifecycle is now PENDING / ACTIVE / SUSPENDED / BLOCKED / RISK_FROZEN;
- withdrawal reason code uniqueness is unconditional and permanent;
- provider callback acknowledgement semantics explicitly separate receipt from financial finality;
- no-penalty redirect abuse is monitored/reviewed without falsifying historical reason classification;
- PendingReversal uses one full future reversal obligation, not partial ledger rewrites;
- session/API idempotency separates credential-scoped response cache from permanent provider-intent uniqueness;
- cross-tenant/not-found response uniformity uses identical code/body without promising cryptographic timing equality.

This V4 file is intended to be the single authoritative source for PostgreSQL schema design and Laravel modular-monolith design.

