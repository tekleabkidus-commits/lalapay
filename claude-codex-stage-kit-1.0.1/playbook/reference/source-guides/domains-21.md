# Source guide — domains/21

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/21-AUDIT.md](../baseline-2.1.0/docs-engineering/domains/21-AUDIT.md). SHA-256: `d49556eb04e0ca98407f89dae98683eae3335928f1900c3e19bc662830371ddc`.

Primary planning allocation: [E2](../../engineering/E02/README.md). Consuming work packages: [E0.05](../../engineering/E00/E0.05/README.md), [E2.06](../../engineering/E02/E2.06/README.md), [E13.02](../../engineering/E13/E13.02/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC059-S001: Document preamble and metadata](#src059-s001)
- [SRC059-S002: DOMAINS 21 — AUDIT](#src059-s002)
- [SRC059-S003: The audit event model: what must be recorded, immutability, security events, retention, and access](#src059-s003)
- [SRC059-S004: 1. Purpose](#src059-s004)
- [SRC059-S005: 2. Event model](#src059-s005)
- [SRC059-S006: 3. Mandatory-audit inventory (normative)](#src059-s006)
- [SRC059-S007: 4. Immutability & self-protection](#src059-s007)
- [SRC059-S008: 5. Retention & access](#src059-s008)
- [SRC059-S009: 6. Correlation & forensics](#src059-s009)
- [SRC059-S010: 7. Observability / Tests](#src059-s010)
- [SRC059-S011: 8. Dependencies](#src059-s011)

<a id="src059-s001"></a>

## SRC059-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/21
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src059-s002"></a>

## SRC059-S002 — DOMAINS 21 — AUDIT

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 21 — AUDIT

---

<a id="src059-s003"></a>

## SRC059-S003 — The audit event model: what must be recorded, immutability, security events, retention, and access

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The audit event model: what must be recorded, immutability, security events, retention, and access

**Classification:** NORMATIVE. Normative owner of audit obligations platform-wide and the audit/security-event distinction. Tables: `database/02 §5.14`. Emission mechanics: in-commit per `backend/04 §32`.
**Source requirements:** Spec §35 (all), §37A audit-adjacent rules, §48.2 (retention classes); `api/09` audit-class column.

---


---

<a id="src059-s004"></a>

## SRC059-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Guarantee that every question of the form "who did what, to what, when, from where, and on what grounds" is answerable years later — and that the record itself is beyond reach of everyone it describes.


---

<a id="src059-s005"></a>

## SRC059-S005 — 2. Event model

Original source lines 22–25. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Event model

`audit_events` (`database/02 §5.14`): actor (type+id incl. SYSTEM/PROVIDER), action, entity, before/after JSONB, reason, ip/device, correlation_id, tenant_id (NULL only for SaaS-scope), occurred_at. Companion streams: `transaction_state_events` (the per-transition financial timeline) and **security events** — a flagged subclass of audit events (S-class per `api/09`) that additionally route to security telemetry/alerting (`infrastructure/08`); one storage model, two consumption paths (interpretation fixed: security events are not a separate table — separation is routing, keeping the record unified and complete).


---

<a id="src059-s006"></a>

## SRC059-S006 — 3. Mandatory-audit inventory (normative)

Original source lines 26–29. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Mandatory-audit inventory (normative)

In-commit with their transactions: every financial flow's Phase A/C (`backend/04 §32`); every state transition (the events stream). Additionally always audited: lifecycle changes (agents, tenants); all staff ledger ops with before/after balances; resolve-on-behalf + frozen exits (evidence refs, both approvers); dual-approval lifecycle (create/approve/reject/execute); permission/role/override/boundary changes; dangerous-action MFA step-ups; config edits (settings, reasons w/ version deltas, routing/presence/ranking policies, capabilities, iframe origins); sensitive-data reveals (`view_sensitive` accesses); exports (parameters); session events (login/lockout/revocation); SaaSContext executions (capability+reason); impersonation start/end (both realms); emergency-control changes; Telegram link/unlink; account approvals; runbook internal-ops actions. Release 2.0 also requires debt policy and case/recovery/dispute transitions (both approvers and evidence/policy hashes), transfer intent/preview confirmation/correction and paired references, report-admission checkpoints/capture failures, statement publication/replacement notice chains, and SaaS operational/commercial metric reads with capability/scope/as-of metadata (`domains/20/30/31`, `api/03`). No ledger row is invented to represent an audited write-off or external recovery. Rule: any endpoint whose `api/09` class is A or S must emit — generated parity check (catalog class column ↔ emission tests).


---

<a id="src059-s007"></a>

## SRC059-S007 — 4. Immutability & self-protection

Original source lines 30–33. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Immutability & self-protection

Append-only (grants + trigger, `database/03 §4.1` pattern); **no tenant-side delete/purge capability exists** (Spec §35); retention-driven archival is a SaaS-governed, legally-classed process (§5) that moves, never edits; audit about audit: access to the audit browser is itself audited (read-audit on the browsing surface, sampled or full per config — full for SaaS-scope reads).


---

<a id="src059-s008"></a>

## SRC059-S008 — 5. Retention & access

Original source lines 34–37. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Retention & access

Retention per legal class (ODR §50.8 durations; classes: financial-audit ≥ statutory, security events per policy, operational events shorter) — partition-friendly (`database/02 §8`); access: `audit.view_<category>` tenant-scoped; SaaS platform audit separate; exports gated + audited; TERMINATED tenants' audit preserved under `domains/01 §6` freeze.


---

<a id="src059-s009"></a>

## SRC059-S009 — 6. Correlation & forensics

Original source lines 38–41. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Correlation & forensics

Correlation_id spans the full chain (`backend/04 §32` list); the audit browser supports correlation-pull (all events of one correlation across streams) — the primary incident-forensics view (`operations/11` dependency); clock source is DB time (Spec §37.10).


---

<a id="src059-s010"></a>

## SRC059-S010 — 7. Observability / Tests

Original source lines 42–45. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Observability / Tests

Emission-rate metrics by action family (sudden silence on a family = instrumentation regression alarm); S-event routing latency. Tests: §3 inventory parity (generated per endpoint class); immutability grant tests; in-commit property (audit row absent ⇒ transaction absent — crash-injection reuse from `backend/04 §30.3` suites); correlation-pull completeness on a seeded end-to-end journey; read-audit emission; retention/archival drill (`infrastructure/09` coupling). Acceptance: zero A/S-classed endpoints without emission tests; forensics correlation-pull demo passes on the golden journeys.


---

<a id="src059-s011"></a>

## SRC059-S011 — 8. Dependencies

Original source lines 46–48. Mapping: document-level fallback. Review queue: E0.05, E2.06, E13.02, U14.10, U14.11. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies

`database/02 §5.14`, `backend/04 §32`, `api/09`, `security/03`, `operations/11`, `infrastructure/08/09`.
