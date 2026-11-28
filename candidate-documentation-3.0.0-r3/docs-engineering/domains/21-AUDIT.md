---
doc_id: domains/21
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# DOMAINS 21 — AUDIT
## The audit event model: what must be recorded, immutability, security events, retention, and access

**Classification:** NORMATIVE. Normative owner of audit obligations platform-wide and the audit/security-event distinction. Tables: `database/02 §5.14`. Emission mechanics: in-commit per `backend/04 §32`.
**Source requirements:** Spec §35 (all), §37A audit-adjacent rules, §48.2 (retention classes); `api/09` audit-class column.

---

## 1. Purpose

Guarantee that every question of the form "who did what, to what, when, from where, and on what grounds" is answerable years later — and that the record itself is beyond reach of everyone it describes.

## 2. Event model

`audit_events` (`database/02 §5.14`): actor (type+id incl. SYSTEM/PROVIDER), action, entity, before/after JSONB, reason, ip/device, correlation_id, tenant_id (NULL only for SaaS-scope), occurred_at. Companion streams: `transaction_state_events` (the per-transition financial timeline) and **security events** — a flagged subclass of audit events (S-class per `api/09`) that additionally route to security telemetry/alerting (`infrastructure/08`); one storage model, two consumption paths (interpretation fixed: security events are not a separate table — separation is routing, keeping the record unified and complete).

## 3. Mandatory-audit inventory (normative)

In-commit with their transactions: every financial flow's Phase A/C (`backend/04 §32`); every state transition (the events stream). Additionally always audited: lifecycle changes (agents, tenants); all staff ledger ops with before/after balances; resolve-on-behalf + frozen exits (evidence refs, both approvers); dual-approval lifecycle (create/approve/reject/execute); permission/role/override/boundary changes; dangerous-action MFA step-ups; config edits (settings, reasons w/ version deltas, routing/presence/ranking policies, capabilities, iframe origins); sensitive-data reveals (`view_sensitive` accesses); exports (parameters); session events (login/lockout/revocation); SaaSContext executions (capability+reason); impersonation start/end (both realms); emergency-control changes; Telegram link/unlink; account approvals; runbook internal-ops actions. Release 2.0 also requires debt policy and case/recovery/dispute transitions (both approvers and evidence/policy hashes), transfer intent/preview confirmation/correction and paired references, report-admission checkpoints/capture failures, statement publication/replacement notice chains, and SaaS operational/commercial metric reads with capability/scope/as-of metadata (`domains/20/30/31`, `api/03`). No ledger row is invented to represent an audited write-off or external recovery. Rule: any endpoint whose `api/09` class is A or S must emit — generated parity check (catalog class column ↔ emission tests).

## 4. Immutability & self-protection

Append-only (grants + trigger, `database/03 §4.1` pattern); **no tenant-side delete/purge capability exists** (Spec §35); retention-driven archival is a SaaS-governed, legally-classed process (§5) that moves, never edits; audit about audit: access to the audit browser is itself audited (read-audit on the browsing surface, sampled or full per config — full for SaaS-scope reads).

## 5. Retention & access

Retention per legal class (ODR §50.8 durations; classes: financial-audit ≥ statutory, security events per policy, operational events shorter) — partition-friendly (`database/02 §8`); access: `audit.view_<category>` tenant-scoped; SaaS platform audit separate; exports gated + audited; TERMINATED tenants' audit preserved under `domains/01 §6` freeze.

## 6. Correlation & forensics

Correlation_id spans the full chain (`backend/04 §32` list); the audit browser supports correlation-pull (all events of one correlation across streams) — the primary incident-forensics view (`operations/11` dependency); clock source is DB time (Spec §37.10).

## 7. Observability / Tests

Emission-rate metrics by action family (sudden silence on a family = instrumentation regression alarm); S-event routing latency. Tests: §3 inventory parity (generated per endpoint class); immutability grant tests; in-commit property (audit row absent ⇒ transaction absent — crash-injection reuse from `backend/04 §30.3` suites); correlation-pull completeness on a seeded end-to-end journey; read-audit emission; retention/archival drill (`infrastructure/09` coupling). Acceptance: zero A/S-classed endpoints without emission tests; forensics correlation-pull demo passes on the golden journeys.

## 8. Dependencies

`database/02 §5.14`, `backend/04 §32`, `api/09`, `security/03`, `operations/11`, `infrastructure/08/09`.
