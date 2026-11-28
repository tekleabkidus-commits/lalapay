# Source guide — 01-overview

Baseline version: **1.5.0**. Classification: **EXPLANATORY**.

Unmodified source: [docs-engineering/01-PRODUCT-DOMAIN-OVERVIEW.md](../baseline-2.1.0/docs-engineering/01-PRODUCT-DOMAIN-OVERVIEW.md). SHA-256: `254fd7267250aabdbe1c1a58876cddc15f3c177896739cf90a94ebb2c5f3f91f`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.01](../../engineering/E00/E0.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC003-S001: Document preamble and metadata](#src003-s001)
- [SRC003-S002: 01 — PRODUCT DOMAIN OVERVIEW](#src003-s002)
- [SRC003-S003: What this platform is, who acts in it, and where the money moves](#src003-s003)
- [SRC003-S004: 1. Purpose](#src003-s004)
- [SRC003-S005: 2. What the product is](#src003-s005)
- [SRC003-S006: 3. Actors](#src003-s006)
- [SRC003-S007: 4. The money model in one page](#src003-s007)
- [SRC003-S008: 5. Transaction lifecycles (orientation only)](#src003-s008)
- [SRC003-S009: 6. The ten pillars](#src003-s009)
- [SRC003-S010: 7. Rules that must never be "improved"](#src003-s010)
- [SRC003-S011: 8. How to read this library](#src003-s011)
- [SRC003-S012: 9. Open decisions](#src003-s012)
- [SRC003-S013: 10. Dependencies / implementation notes](#src003-s013)
- [SRC003-S014: 11. Release 2.0 additions](#src003-s014)

<a id="src003-s001"></a>

## SRC003-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: 01-overview
doc_version: 1.5.0
status: EXPLANATORY
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.4.0
---


---

<a id="src003-s002"></a>

## SRC003-S002 — 01 — PRODUCT DOMAIN OVERVIEW

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# 01 — PRODUCT DOMAIN OVERVIEW

---

<a id="src003-s003"></a>

## SRC003-S003 — What this platform is, who acts in it, and where the money moves

Original source lines 11–18. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## What this platform is, who acts in it, and where the money moves

**Classification:** EXPLANATORY. Nothing here overrides the Authoritative V4.4 Specification or the normative documents; where this overview is silent or in tension, the owner documents in `00-README-DOCUMENTATION-INDEX.md §3` win.
**Source requirements:** Spec §1–§3, §8, §45, §49.
**Audience:** every engineer, before reading anything else.

---


---

<a id="src003-s004"></a>

## SRC003-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give a new engineer an accurate mental model of the product in one reading: the actors, the money model, the transaction lifecycles, the ten architectural pillars, and the rules that must never be "helpfully improved." This document deliberately repeats nothing normative in detail — it points at the owners.


---

<a id="src003-s005"></a>

## SRC003-S005 — 2. What the product is

Original source lines 23–28. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. What the product is

A **multi-tenant, white-label, prepaid betting-agent payment infrastructure SaaS**. Betting operators (tenants) connect human cash/mobile-money/bank agents to player **deposits** and **withdrawals** through a provider-independent integration layer, a tenant-branded **iframe checkout**, automatic **routing** to eligible agents, and an append-only **digital float ledger**.

It is *not* a sportsbook, casino backoffice, affiliate system, chat/support product, settlement engine, or general PSP. The exclusion list is normative in Spec §41; the most commonly re-invented exclusions are: player-agent chat, player dispute UI, settlement workflows, physical-cash balances, automatic commission, manual withdrawal by agent, deposit reassignment, hard deletion of agents or financial records.


---

<a id="src003-s006"></a>

## SRC003-S006 — 3. Actors

Original source lines 29–38. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Actors

| Actor | Description | Primary surface |
|---|---|---|
| **SaaS Owner / SaaS Admin** | Platform operators; only they touch iframe technical config, provider definitions, protected withdrawal reasons, cross-tenant analytics | SaaS Admin Portal (`frontend/04`) |
| **Tenant staff** | Betting-company users under granular permissions (Finance, Agent Manager, Risk, Support, …) | Tenant Backoffice (`frontend/03`) |
| **Agent / Sub-agent** | Human payment actor holding prepaid digital float; lifecycle `PENDING/ACTIVE/SUSPENDED/BLOCKED/RISK_FROZEN` (`domains/02`) | Agent Portal PWA (`frontend/02`) |
| **Player** | The betting customer; interacts only through the tenant iframe checkout; never authenticates to us directly | Iframe (`frontend/05`) |
| **Provider / PAM / PSP** | The betting wallet authority (e.g., Digitain ecosystem, Paydrom as PSP layer); reached only through adapters (`domains/19`) | Provider API (`api/02`) |


---

<a id="src003-s007"></a>

## SRC003-S007 — 4. The money model in one page

Original source lines 39–52. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. The money model in one page

*Source requirement: Spec §8, §12.3, §38.2–38.5. Normative owners: `domains/05`, `backend/04 §6`.*

- Agents prepay. The platform tracks **one balance only**: digital float, as an append-only ledger projection.
- **Deposit** (player → betting wallet): player pays the agent's bank/mobile account externally; on provider-confirmed credit, the agent's float is **debited** the confirmed amount.
- **Withdrawal** (betting wallet → player): provider holds player balance first; agent pays the player externally; on provider-confirmed finalization, agent float is **credited**.
- **AVAILABLE float** = ledger balance − active routing exposures − active hard holds. Every float-consuming operation validates AVAILABLE inside the account-locked transaction; AVAILABLE never goes negative (Spec §46.2).
- **Routing exposure** reserves float for an assigned-but-unpaid deposit (no ledger entry). **Hard hold** locks float between agent confirmation and provider finality (no ledger entry until converted).
- **PendingReversal** exists because reversals are full-amount and float may be insufficient: the obligation is recorded, the agent becomes RISK_FROZEN, and the reversal posts oldest-first inside future credit postings or an explicit staff evaluation (`domains/06`). An approved write-off can resolve an unrecoverable obligation without moving float (`domains/30`).
- Ledger entry types are a closed list of twelve (`00-README §7`); provider finality entries and staff/transfer operation entries use their separate permanent uniqueness rules (`database/03`).

Financial authority is PostgreSQL alone — never Redis, queues, WebSocket events, browser state, or Telegram (Spec §29.4; pattern owner `backend/04`).


---

<a id="src003-s008"></a>

## SRC003-S008 — 5. Transaction lifecycles (orientation only)

Original source lines 53–60. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Transaction lifecycles (orientation only)

State names and transitions are owned by `domains/07` (deposit), `domains/09` (manual deposit), `domains/10` (withdrawal); the canonical strings appear in `00-README §7`. Orientation summary:

- **Deposit:** created → routed once (never redirected) → player sees the snapshotted agent account → pays externally → submits mandatory external transaction ID → agent confirms exact/customized or Payment Not Found → provider credit → float debit + CONFIRMED. Unpaid requests expire (default 20 min) with zero performance penalty.
- **Withdrawal:** provider hold → routed → may redirect up to the configured maximum with pairwise-distinct assignees → agent pays player → **PAYOUT_CLAIMED** with payout reference (cancel/redirect prohibited from here) → provider confirm → float credit + CONFIRMED. Money-in-flight ambiguity (e.g., agent blocked while PROCESSING) enters **FROZEN_FOR_REVIEW** with exactly three dual-controlled staff exits.
- **Manual deposit:** staff-verified correction path, financially real, structurally excluded from every main-deposit KPI (separate table, separate report).


---

<a id="src003-s009"></a>

## SRC003-S009 — 6. The ten pillars

Original source lines 61–64. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. The ten pillars

Digital Float Ledger · Transaction State Machines · Provider Adapter Layer · Real-Time Agent Eligibility · Scheduled Performance Ranking · Tenant-Isolated Permissions & Configuration · Fraud & Risk Reporting · Immutable Audit & Reconciliation · Personal Telegram Notifications · SaaS-Controlled Secure Iframe (Spec §45). Each pillar maps to a `/domains` document.


---

<a id="src003-s010"></a>

## SRC003-S010 — 7. Rules that must never be "improved"

Original source lines 65–79. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Rules that must never be "improved"

These are the recurring temptations; each has a normative owner that explains *why*:

1. Deposits never redirect once the account is displayed (`domains/07`; Spec §12.5, §40.6).
2. Cancellation/redirect after PAYOUT_CLAIMED is impossible; disputed claims go through staff evidence workflows (`domains/10`; Spec §16.6, §40.4).
3. FROZEN_FOR_REVIEW has three exits, all dual-controlled — including verified-unpaid branches (`domains/10`; Spec §16.15).
4. Manual deposits never touch main-deposit KPIs or ranking (`domains/09`; Spec §15.5).
5. Telegram, Realtime, Redis, and the browser are never financial authority (`backend/04`; Spec §29.4, §10.4, §11A.3).
6. Fraud workflows can emit only BLOCKED/RISK_FROZEN, never SUSPENDED (`domains/02`; Spec §3.5).
7. Withdrawal reason codes are permanently unique per tenant; deactivated codes are reactivated, never recreated (`domains/11`; Spec §16.17).
8. Provider timeout ⇒ AMBIGUOUS, never FAILED (`domains/19`; Spec §30.2, §40.7).
9. Paydrom capabilities are unconfirmed until partner documentation exists (Spec §27.3); nothing is built on assumption.
10. Nothing financial is deleted; agents are never deleted (Spec §3.4, §35).


---

<a id="src003-s011"></a>

## SRC003-S011 — 8. How to read this library

Original source lines 80–83. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. How to read this library

Follow the per-team reading paths in `00-README §5`. Backend engineers must internalize `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` before touching money code — it is the single most load-bearing document in the library.


---

<a id="src003-s012"></a>

## SRC003-S012 — 9. Open decisions

Original source lines 84–87. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Open decisions

The intentionally undecided business items are consolidated in `98-OPEN-DECISION-REGISTER.md` (Spec §50/§50.1). Engineers must not resolve them silently; the schema and flows are designed to support any outcome.


---

<a id="src003-s013"></a>

## SRC003-S013 — 10. Dependencies / implementation notes

Original source lines 88–91. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Dependencies / implementation notes

None — explanatory only. Corrections to this overview follow corrections to the owner documents, never the reverse.


---

<a id="src003-s014"></a>

## SRC003-S014 — 11. Release 2.0 additions

Original source lines 92–95. Mapping: document-level fallback. Review queue: E0.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Release 2.0 additions

Daily limits bind to the documented consumption event and historical timezone (`domains/24`). Statements show Open, Closing or Final; Final revisions preserve their published content, and a correction creates a visible replacement (`domains/20`, `api/02` v2). Parent agents can transfer float to a direct child only when enabled and granted (`domains/31`); staff corrections use linked compensating pairs. The existing SaaS dashboard adds operational metrics and commercial availability states (`domains/20`); unknown pricing is shown as Not configured. These additions do not add cash-out settlement tracking.
