# Source guide — docs-external/tenant/09

Baseline version: **1.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/tenant/09-SALES-ONE-PAGER.md](../baseline-2.1.0/docs-external/tenant/09-SALES-ONE-PAGER.md). SHA-256: `4bf9f33b1f2fea65e5ea3dab1c946e065685500e2f0f755a0caaf301bb985b5c`.

Primary planning allocation: [E18](../../engineering/E18/README.md). Consuming work packages: [E18.05](../../engineering/E18/E18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC157-S001: Document preamble and metadata](#src157-s001)
- [SRC157-S002: Lala Pay — Sales One-Pager](#src157-s002)
- [SRC157-S003: Agent-powered deposits & withdrawals for betting operators in Ethiopia](#src157-s003)
- [SRC157-S004: The problem](#src157-s004)
- [SRC157-S005: The product](#src157-s005)
- [SRC157-S006: How it works](#src157-s006)
- [SRC157-S007: Why operators choose it](#src157-s007)
- [SRC157-S008: What it isn't](#src157-s008)
- [SRC157-S009: Numbers that matter to your finance team](#src157-s009)
- [SRC157-S010: Commercial](#src157-s010)
- [SRC157-S011: Next step](#src157-s011)

<a id="src157-s001"></a>

## SRC157-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/tenant/09
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src157-s002"></a>

## SRC157-S002 — Lala Pay — Sales One-Pager

Original source lines 9–9. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Sales One-Pager

---

<a id="src157-s003"></a>

## SRC157-S003 — Agent-powered deposits & withdrawals for betting operators in Ethiopia

Original source lines 10–13. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Agent-powered deposits & withdrawals for betting operators in Ethiopia

---


---

<a id="src157-s004"></a>

## SRC157-S004 — The problem

Original source lines 14–17. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### The problem

Ethiopian players fund their play through Telebirr, CBE, M-Pesa, and bank transfers — mostly through human agents they trust. Operators entering or scaling in Ethiopia face a choice: build agent-payment operations from scratch (recruitment, float management, verification, fraud control, reconciliation), or leave deposits to informal channels they can't see, control, or audit.


---

<a id="src157-s005"></a>

## SRC157-S005 — The product

Original source lines 18–21. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### The product

**Lala Pay is white-label agent-payment infrastructure.** We connect your players to a managed network of prepaid agents through an embedded checkout carrying your brand — with automatic routing, real-time verification workflows, fraud analytics, and a bank-grade audit trail. You integrate one payment product; every Ethiopian rail your players use sits underneath it.


---

<a id="src157-s006"></a>

## SRC157-S006 — How it works

Original source lines 22–34. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### How it works

```text
Player taps Deposit in your product
  → Lala Pay checkout (your brand) assigns the best available agent
  → Player pays the agent's Telebirr/CBE/M-Pesa/bank account
  → Agent verifies against the transaction ID → your wallet credits
Withdrawals run the same in reverse: balance held first,
agent pays the player, confirmation finalizes — never double-paid.
```

Agents operate on **prepaid digital float** — they've paid in before they can process a single birr, so operator exposure is structurally bounded.


---

<a id="src157-s007"></a>

## SRC157-S007 — Why operators choose it

Original source lines 35–44. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### Why operators choose it

- **Speed to market:** live agent coverage in weeks, not the year it takes to build.
- **Your brand everywhere:** checkout, notifications, and staff backoffice are fully white-label.
- **Verified money movement:** mandatory transaction IDs, duplicate-payment blocking, immutable ledgers, and reconciliation that ties out to the cent daily.
- **Fraud visibility built in:** a dedicated risk center covering the patterns that matter in agent networks — amount manipulation, cancellation abuse, ID reuse, collusion signals.
- **Performance-routed network:** better agents earn more traffic automatically; players get faster confirmations.
- **Control when you need it:** granular staff permissions, dual-control on sensitive money actions, one-click emergency pauses.
- **Integration-friendly:** clean REST API, embedded iframe checkout, signed webhooks, sandbox + certification — or via your existing platform's cashier where supported.


---

<a id="src157-s008"></a>

## SRC157-S008 — What it isn't

Original source lines 45–48. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### What it isn't

Not a sportsbook, not a wallet holding player funds, not a settlement house. Lala Pay is the operational and verification layer between your players and the agents who move their money — money flows directly between players, agents, and you.


---

<a id="src157-s009"></a>

## SRC157-S009 — Numbers that matter to your finance team

Original source lines 49–52. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### Numbers that matter to your finance team

Every transaction traceable end-to-end · daily closing that reproduces every agent balance from the ledger · manual corrections separated from performance stats · exportable, permission-controlled reports for every flow.


---

<a id="src157-s010"></a>

## SRC157-S010 — Commercial

Original source lines 53–56. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### Commercial

Pricing: **[per-transaction / platform-fee schedule — contact us]**. Pilot structure available for a first launch market.


---

<a id="src157-s011"></a>

## SRC157-S011 — Next step

Original source lines 57–60. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### Next step

A 30-minute walkthrough with a live demo environment.
**sales@lalapay.example · lalapay.example**
