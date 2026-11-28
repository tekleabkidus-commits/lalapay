# Source guide — domains/03

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/03-AGENT-HIERARCHY.md](../baseline-2.1.0/docs-engineering/domains/03-AGENT-HIERARCHY.md). SHA-256: `420bddb0a87dc1e9c0acdb90f8197b503e9d8d833bee49e626f25f2bf8097d31`.

Primary planning allocation: [E4](../../engineering/E04/README.md). Consuming work packages: [E4.03](../../engineering/E04/E4.03/README.md), [U4.01](../../ui/U04/U4.01/README.md), [U4.02](../../ui/U04/U4.02/README.md), [U4.03](../../ui/U04/U4.03/README.md), [U4.04](../../ui/U04/U4.04/README.md), [U4.05](../../ui/U04/U4.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC041-S001: Document preamble and metadata](#src041-s001)
- [SRC041-S002: DOMAINS 03 — AGENT HIERARCHY](#src041-s002)
- [SRC041-S003: Parent/sub-agent structure: reporting lineage without permission or money inheritance](#src041-s003)
- [SRC041-S004: 1. Purpose](#src041-s004)
- [SRC041-S005: 2. Semantics (normative)](#src041-s005)
- [SRC041-S006: 3. Structure rules](#src041-s006)
- [SRC041-S007: 4. Historical fidelity (normative)](#src041-s007)
- [SRC041-S008: 5. Authorization / Errors](#src041-s008)
- [SRC041-S009: 6. Concurrency](#src041-s009)
- [SRC041-S010: 7. Observability / Tests](#src041-s010)
- [SRC041-S011: 8. Open decisions](#src041-s011)
- [SRC041-S012: 9. Dependencies / implementation notes](#src041-s012)

<a id="src041-s001"></a>

## SRC041-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/03
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src041-s002"></a>

## SRC041-S002 — DOMAINS 03 — AGENT HIERARCHY

Original source lines 10–10. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 03 — AGENT HIERARCHY

---

<a id="src041-s003"></a>

## SRC041-S003 — Parent/sub-agent structure: reporting lineage without permission or money inheritance

Original source lines 11–17. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Parent/sub-agent structure: reporting lineage without permission or money inheritance

**Classification:** NORMATIVE. Normative owner of hierarchy semantics: what the parent link means, what it never means, cycle prevention, and historical fidelity. Tables: `database/02 §6` (`agent_hierarchy_current/history`).
**Source requirements:** Spec §19, §38.1 (historical snapshots), §3.4.

---


---

<a id="src041-s004"></a>

## SRC041-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Model organizational structure among agents (main agents with sub-agents) for reporting, oversight, and commission attribution — while keeping permission inheritance, shared balances and routing independent. An explicit permissioned parent-to-direct-child transfer uses the current link as an eligibility check (`domains/31`); the link alone does not grant it.


---

<a id="src041-s005"></a>

## SRC041-S005 — 2. Semantics (normative)

Original source lines 22–25. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Semantics (normative)

The parent link **means**: reporting rollups (a parent's dashboards may aggregate their subtree), tenant organizational views, optional commission attribution inputs (tenant policy). When explicitly enabled, it also identifies eligible direct children for `domains/31` Flow 25; each transfer is a separately authorized movement between independent balances. It **never means**: permission inheritance (`security/03 §7`), float sharing or guarantees (each agent has their own account; no parent liability in-platform), routing preference or coupling (eligibility is individual), action-on-behalf rights (a parent cannot act as a sub-agent), or visibility into a sub-agent's sensitive data beyond tenant-configured report scopes.


---

<a id="src041-s006"></a>

## SRC041-S006 — 3. Structure rules

Original source lines 26–29. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Structure rules

Single parent (tree, not DAG); parent nullable (top-level); parent must be same-tenant, non-sub-agent unless tenant enables multi-level (config; depth cap configurable, default 2 levels); **cycle prevention**: reparenting validates ancestor chain under the same per-tenant hierarchy advisory lock used by Flow 25, acquired after the tenant report-admission gate and before resource/account rows (`backend/04 §5`) (recursive check; app-enforced per `database/02 §10.2`, plus a periodic cycle-detection sweep as compensating detection). Reparenting requires `agents.reparent`, reason, audit; the *current* table updates and a *history* row closes/opens effective ranges.


---

<a id="src041-s007"></a>

## SRC041-S007 — 4. Historical fidelity (normative)

Original source lines 30–33. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Historical fidelity (normative)

Transactions snapshot `effective_parent_agent_id` on their assignment rows at binding time (`database/02 §6`); every historical report, commission calculation, and rollup **reads snapshots, never current hierarchy** — reparenting never rewrites who "owned" past volume (Spec §38.1). Point-in-time org views resolve via the history table.


---

<a id="src041-s008"></a>

## SRC041-S008 — 5. Authorization / Errors

Original source lines 34–37. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Authorization / Errors

`agents.reparent` (tenant staff); violations: cycle attempt (`VALIDATION_FAILED` with cycle detail), depth cap, cross-tenant parent (unrepresentable via composite FK + validation), sub-agent-as-parent when disallowed.


---

<a id="src041-s009"></a>

## SRC041-S009 — 6. Concurrency

Original source lines 38–41. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Concurrency

Two reparent operations, or reparent and transfer confirmation, racing ⇒ shared hierarchy advisory-lock serialization per tenant; transfer records snapshot the relationship that wins at execution, and a stale preview is rejected. No reparent writer may hold an agent/account lock before requesting that advisory gate; snapshot writes are inside the binding transactions of the flows (no separate race).


---

<a id="src041-s010"></a>

## SRC041-S010 — 7. Observability / Tests

Original source lines 42–45. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Observability / Tests

Metrics: subtree sizes, reparent frequency; sweep findings (must be zero). Tests: cycle matrix (self, direct, deep), depth caps, history-range integrity (no overlaps/gaps per agent), snapshot-vs-current divergence report correctness after reparenting, rollup correctness on fixtures.


---

<a id="src041-s011"></a>

## SRC041-S011 — 8. Open decisions

Original source lines 46–49. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Open decisions

Commission attribution use of hierarchy (tenant policy scaffolding exists; SaaS default behavior rolls into the commission policy area — no independent ODR).


---

<a id="src041-s012"></a>

## SRC041-S012 — 9. Dependencies / implementation notes

Original source lines 50–52. Mapping: document-level fallback. Review queue: E4.03, U4.01, U4.02, U4.03, U4.04, U4.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Dependencies / implementation notes

Consumed by `domains/31` (current direct-child transfer eligibility and immutable transfer relationship snapshot), `domains/14` (optional rollups), `domains/20` (reports), Flow binding writes in `domains/07/10`. Implementation: `HierarchyService::reparent()` is the only writer; resolver helpers expose `subtreeOf()`, `effectiveParentAt(time)`.
