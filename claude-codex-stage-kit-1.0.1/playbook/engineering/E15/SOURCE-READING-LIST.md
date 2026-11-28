# E15 source list — Reconciliation, health and operational control

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Global authority sources always apply. The section queue below includes the reviewed mappings for this stage and explicitly unreviewed document fallbacks; it is navigation, not complete semantic or implementation coverage. Full text remains in the guides.

## 00-README

[Full source guide](../../reference/source-guides/00-readme.md)

- SRC002-S001: Document preamble and metadata — document-level fallback; queue E0.01
- SRC002-S002: 00 — MASTER DOCUMENTATION INDEX — document-level fallback; queue E0.01
- SRC002-S003: Multi-Tenant Betting Agent Payment Platform — Engineering Documentation Library — document-level fallback; queue E0.01
- SRC002-S004: 1. Purpose — document-level fallback; queue E0.01
- SRC002-S005: 2. Directory structure — document-level fallback; queue E0.01
- SRC002-S006: 3. Normative ownership registry — document-level fallback; queue E0.01
- SRC002-S007: 4. Document classification — document-level fallback; queue E0.01
- SRC002-S008: 5. Reading paths per team — document-level fallback; queue E0.01
- SRC002-S009: 6. Terminology glossary — document-level fallback; queue E0.01
- SRC002-S010: 7. Entity & state-machine glossary — document-level fallback; queue E0.01
- SRC002-S011: 8. Financial terminology glossary — document-level fallback; queue E0.01
- SRC002-S012: 9. Generation tracker — document-level fallback; queue E0.01
- SRC002-S013: 10. Cross-reference map (core rules → consumers) — document-level fallback; queue E0.01
- SRC002-S014: 11. Conventions used across the library — document-level fallback; queue E0.01
- SRC002-S015: 12. Release 2.0 reading guide — document-level fallback; queue E0.01

## spec/ERRATA-V4.4

[Full source guide](../../reference/source-guides/spec-errata-v4-4.md)

- SRC136-S001: Document preamble and metadata — document-level fallback; queue E0.01
- SRC136-S002: ERRATA — Authoritative V4.4 Specification — document-level fallback; queue E0.01
- SRC136-S003: Recorded deviations of the engineering library from the frozen prose baseline (R-001) — document-level fallback; queue E0.01
- SRC136-S004: Release 2.0 amendments (CHG-0007) — document-level fallback; queue E0.01
- SRC136-S005: Release 2.1 clarification of amendment 14 (CHG-0008; spec-conformant) — document-level fallback; queue E0.01

## spec/agent_payment_platform_authoritative_v4_4_Final

[Full source guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md)

- SRC139-S100: 12.11 Agent-action SLA after payment submission — section-level; queue E6.06,E11.04,E15.02,U6.04
- SRC139-S174: 21. Emergency Controls — section-level; queue E15.03,U15.03,U15.04
- SRC139-S252: 34. Reconciliation — section-level; queue E15.01,E14.05,U15.02,U14.07
- SRC139-S253: 34.1 Agent ledger identity — section-level; queue E15.01,E14.05
- SRC139-S254: 34.2 Hold/exposure hygiene — section-level; queue E15.01
- SRC139-S255: 34.3 Provider-side reconciliation — section-level; queue E15.01,E5.05
- SRC139-S258: 36. System Health Center — section-level; queue E15.02,E15.05,U15.01,U15.05
- SRC139-S330: 39.19 Payment method disabled globally/tenant-wide — section-level; queue E1.04,E15.03
- SRC139-S347: 40.7 Provider timeout ambiguity — section-level; queue E5.02,E5.03,E5.05,E15.01
- SRC139-S356: 40.16 Recovery-state accumulation — section-level; queue E5.05,E15.01,E15.02,E15.04
- SRC139-S369: 46.3 Holds/exposures — section-level; queue E3.04,E15.01
- SRC139-S370: 46.4 Financial finality — section-level; queue E6.08,E7.10,E8.09,E15.01
- SRC139-S373: 48. Non-Functional Requirements — section-level; queue E16.04,E16.05,E1.06,E15.05,E18.01,U18.02
- SRC139-S375: 48.2 Retention — section-level; queue E18.01,E2.07,E15.05
- SRC139-S377: 48.4 Observability — section-level; queue E0.05,E15.02,E15.05

## operations/01

[Full source guide](../../reference/source-guides/operations-01.md)

- SRC100-S001: Document preamble and metadata — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S002: OPERATIONS 01 — OPERATIONS GUIDE — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S003: The operating rhythm: roles, on-call, standing procedures — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S004: 1. Roles & on-call — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S005: 2. Operating rhythm — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S006: 3. Standing procedures (the non-incident operator actions) — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S007: 4. Operator training hooks — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S008: 5. Acceptance criteria — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S009: 6. Release-2.0 operating responsibilities (CHG-0007) — document-level fallback; queue E1.06,E15.05,E18.04,E18.05

## operations/02

[Full source guide](../../reference/source-guides/operations-02.md)

- SRC101-S001: Document preamble and metadata — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S002: OPERATIONS 02 — HEALTH CENTER — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S003: The operational health product: panels, thresholds, escalation, and the two audiences — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S004: 1. Purpose — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S005: 2. Tenant Health Center panels (normative content) — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S006: 3. SaaS/platform Health Center — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S007: 4. Threshold governance — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S008: 5. Acceptance criteria — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S009: 6. Dependencies — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S010: Addendum (CHG-0005) — panels added by release 1.5.0 — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S011: 7. Release-2.0 panel and metric governance (CHG-0007) — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05

## operations/03

[Full source guide](../../reference/source-guides/operations-03.md)

- SRC102-S001: Document preamble and metadata — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S002: OPERATIONS 03 — RECONCILIATION — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S003: The verification suites: mismatch classes, severity, repair policy — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S004: 1. Principles (normative) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S005: 2. Suite inventory (cadence · checks · mismatch classes) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S006: 3. Mismatch taxonomy & severity — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S007: 4. Repair policy (normative) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S008: 5. Acceptance criteria — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S009: 6. Dependencies — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S010: Addendum (P2-015) — provider-side reconciliation, stated explicitly — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S011: Release-2.0 detector extensions (CHG-0007) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S012: 8. Capture contention, oversize and uncertain cancellation (CHG-0008; RW-001) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05

## operations/04

[Full source guide](../../reference/source-guides/operations-04.md)

- SRC103-S001: Document preamble and metadata — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S002: OPERATIONS 04 — RUNBOOKS — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S003: Index, shared template, and the general runbooks — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S004: RB-A — Ledger drift / value-integrity mismatch (M1) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S005: RB-B — Deposit credit ambiguity (persistent AMBIGUOUS / RECOVERY_PENDING) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S006: RB-C — High RECOVERY_PENDING count (either direction) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S007: RB-D — Webhook delivery failure (outbound) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S008: RB-E — Realtime outage — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S009: RB-F — Telegram failure — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S010: RB-G — Suspicious staff activity (S14–S17 signals / anomaly alerts) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S011: RB-H — Compromised API credential — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S012: RB-I — Cross-tenant security alert (TenantMismatch / isolation probe hits) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S013: RB-J — Bad deployment — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S014: RB-K — Database high latency (non-outage) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S015: RB-L — Provider-initiated reversal / hold revocation case (CHG-0005) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S016: RB-M — Funding-request queue breach or execution mismatch (CHG-0005) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S017: RB-N — Statement remains Closing or needs correction (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S018: RB-O — Float transfer uncertainty, mismatch or correction (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S019: RB-P — Business dashboard data missing or stale (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04

## domains/23

[Full source guide](../../reference/source-guides/domains-23.md)

- SRC061-S001: Document preamble and metadata — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S002: DOMAINS 23 — EMERGENCY CONTROLS — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S003: Scoped pause switches: what they stop, what they must never touch, and their governance — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S004: 1. Purpose — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S005: 2. Scope model (normative) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S006: 3. Semantics (normative — the entry-gating rule) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S007: 3.1 Agent scope — "stop one agent" (normative) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S008: 3.2 Threshold scope (normative) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S009: 3.3 Rail scope (normative) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S010: 3.4 Internal float transfers and corrections (CHG-0007) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S011: 4. Governance — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S012: 5. Observability / Tests — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S013: 6. Open decisions — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S014: 7. Dependencies — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05

## infrastructure/08

[Full source guide](../../reference/source-guides/infrastructure-08.md)

- SRC095-S001: Document preamble and metadata — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S002: INFRASTRUCTURE 08 — OBSERVABILITY — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S003: Logs, metrics, traces, security events: correlation, the metric catalog, alert philosophy, dashboards — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S004: 1. Signals model — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S005: 2. Correlation (normative) — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S006: 3. Metric catalog (index — definitions in owners) — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S007: 4. Alert philosophy (normative) — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S008: 5. Dashboards — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S009: 6. Tests / acceptance criteria — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S010: 7. Dependencies — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S011: 8. Release 2.0 metric index — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S012: 9. Admission and capture alerts (CHG-0008; RW-001) — document-level fallback; queue E0.05,E0.06,E15.02,E15.05

## api/03

[Full source guide](../../reference/source-guides/api-03.md)

- SRC009-S001: Document preamble and metadata — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S002: API 03 — INTERNAL API — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S003: The SaaS-admin surface and the ops/internal surface — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S004: 1. Purpose — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S005: 2. SaaS surface catalog (`/saas/v1/…`, auth:saas_user + permission per row) — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S006: 3. Internal surface catalog (`/internal/…`, network-restricted + ops auth) — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S007: 4. Errors / rate limits — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S008: 5. Tests / acceptance criteria — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S009: 6. Dependencies — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S010: 7. SaaS business metrics (CHG-0007) — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03

## database/05

[Full source guide](../../reference/source-guides/database-05.md)

- SRC032-S001: Document preamble and metadata — document-level fallback; queue E7.01
- SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA — document-level fallback; queue E7.01
- SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths — document-level fallback; queue E7.01
- SRC032-S004: 1. Purpose — document-level fallback; queue E7.01
- SRC032-S005: 2. Scope / Non-goals — document-level fallback; queue E7.01
- SRC032-S007: 3.1 Status × satellite/side-effect map (reconciliation contract) — section-level; queue E7.01,E7.06,E7.07,E15.01
- SRC032-S012: 7. Query paths and their indexes — document-level fallback; queue E7.01
- SRC032-S016: 11. Retention & partitioning — document-level fallback; queue E7.01
- SRC032-S020: 15. Dependencies / implementation notes — document-level fallback; queue E7.01

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S023: E15 — Reconciliation, Health Center, Emergency Controls — section-level; queue E15.01,E15.02,E15.03,E15.04,E15.05
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S003: Normative money-mutation architecture for all modules — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S004: 1. Purpose — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S005: 2. Scope — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S006: 3. Non-goals — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S011: THE 25 FLOWS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S021: Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED) — section-level; queue E7.05,E7.10,E15.03
- SRC020-S036: 30. Cross-cutting guard tables — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S037: 30.1 CAS predicates (complete set used above) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S039: 30.3 Crash-point matrix (generalized) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S041: 32. Audit & observability — section-level; queue E0.05,E15.02
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02

## database/02

[Full source guide](../../reference/source-guides/database-02.md)

- SRC029-S001: Document preamble and metadata — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S002: DATABASE 02 — FULL DATABASE SCHEMA — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S003: Physical PostgreSQL design for all platform entities — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S004: 1. Purpose — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S005: 2. Scope / Non-goals — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S006: 3. Global conventions — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S007: 4. Entity inventory by domain — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S008: 4.1 Platform / Tenant — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S009: 4.2 Authorization / Identity — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S010: 4.3 Player — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S011: 4.4 Agent — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S012: 4.5 Finance (full detail in `database/03`) — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S013: 4.6 Deposit — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S014: 4.7 Withdrawal — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S015: 4.8 Provider integration — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S016: 4.9 Iframe / checkout — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S017: 4.10 Risk / audit / events — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S018: 5. Full DDL — key tables — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S039: 6. Column-spec summaries for ● tables — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S040: 7. Index strategy summary — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S041: 8. Retention & partitioning register — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S043: 10. Constraint catalog (master prompt §12) — where each rule is enforced — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S044: 10.1 DB-enforced (constraint/unique/check/trigger) — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S045: 10.2 Application-enforced (SQL alone impractical) — with compensating detection — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S046: 11. Edge cases / failure modes — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S047: 12. Tests / acceptance criteria — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S048: 13. Open decisions — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S049: 14. Dependencies / implementation notes — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01

## qa/05

[Full source guide](../../reference/source-guides/qa-05.md)

- SRC115-S001: Document preamble and metadata — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S002: QA 05 — FINANCIAL INVARIANT TESTS — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S003: Property-based proof of the Spec §46 invariant set — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S004: 1. Method — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S005: 2. Invariant battery (Spec §46 → executable property) — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S006: 3. Standards — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S007: 4. Acceptance criteria — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S008: 5. Dependencies — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S009: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03

## domains/26

[Full source guide](../../reference/source-guides/domains-26.md)

- SRC064-S001: Document preamble and metadata — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S002: DOMAINS 26 — TENANT FLOAT CONTROL TOTALS AND CLOSING — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S003: The identity that ties every agent ledger to the tenant's own books — as a projection, not a second ledger — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S004: 1. Purpose — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S005: 2. Scope / Non-goals — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S006: 3. The control identity (normative) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S007: 4. Closing statement (Spec §34.4, §23.2) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S008: 5. Projection (read model — `domains/20 §4` discipline) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S009: 6. Reconciliation (`operations/03 §2` — new row "Tenant control totals", nightly + on demand) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S010: 7. Surfaces — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S011: 8. Errors / Observability — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S012: 9. Edge cases — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S013: 10. Tests / acceptance criteria — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S014: 11. Open decisions — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S015: 12. Dependencies — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S016: 13. Bounded daily capture and period assembly (CHG-0008; RW-001) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13

## domains/20

[Full source guide](../../reference/source-guides/domains-20.md)

- SRC058-S001: Document preamble and metadata — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S002: DOMAINS 20 — REPORTING — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S003: Report catalog structure, basis labeling, source separation, projections, and exports — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S004: 1. Purpose — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S005: 2. Integrity rules (normative — every report obeys all) — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S006: 2.9 Time basis, admission barrier, and publication (CHG-0007) — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S007: 2.9.1 Writer contract and proven visibility — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S008: 2.9.2 Historical day windows and state — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S009: 2.9.3 Immutable contents and corrections — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S010: 2.9.4 Bounded complete capture and admission policy (CHG-0008; RW-001) — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S011: 3. Catalog structure — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S012: 4. Projections / read models — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S013: 5. Export pipeline — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S014: 6. Errors / Observability / Tests — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S015: 7. Dependencies — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S016: 8. SaaS business performance catalog (CHG-0007) — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S017: 9. New financial report dimensions — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S018: 8.1 Production population and source completeness — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02

## domains/19

[Full source guide](../../reference/source-guides/domains-19.md)

- SRC057-S001: Document preamble and metadata — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S002: DOMAINS 19 — PROVIDER INTEGRATIONS — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S003: The provider abstraction: adapter contract, capability matrix, operation journal, ambiguity handling, certification — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S004: 1. Purpose — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S005: 2. Scope / Non-goals — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S006: 3. Adapter contract (normative interface) — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S007: 4. ProviderOperation journal lifecycle — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S008: 5. Capability matrix (normative gating) — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S009: 6. Ambiguity recovery & conflict policy (normative) — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S010: 7. Environments & configuration — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S011: 8. Observability — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S012: 9. Adapter certification (normative checklist) — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S013: 10. Errors — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S014: 11. Tests / acceptance criteria — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S015: 12. Open decisions — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S016: 13. Dependencies / implementation notes — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03

## backend/05

[Full source guide](../../reference/source-guides/backend-05.md)

- SRC021-S001: Document preamble and metadata — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S002: BACKEND 05 — QUEUE JOBS AND OUTBOX — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S003: Asynchronous execution: the outbox pipeline, queue topology, job standards, and the Laravel hazard register — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S004: 1. Purpose — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S005: 2. Scope / Non-goals — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S006: 3. The outbox pipeline (normative) — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S007: 4. Queue topology — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S008: 5. Job coding standards (normative) — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S009: 6. Consumer dedup & fan-out examples — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S010: 7. Scheduler inventory (consolidated) — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S011: 8. Laravel hazard register (normative mitigations) — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S012: 9. Failure modes — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S013: 10. Observability — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S014: 11. Tests / acceptance criteria — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S015: 12. Open decisions — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S016: 13. Dependencies / implementation notes — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S017: Addendum (audit corrections) — new scheduled-task inventory rows — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S018: 14. Release 2.0 worker contracts — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02

## domains/02

[Full source guide](../../reference/source-guides/domains-02.md)

- SRC040-S001: Document preamble and metadata — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S002: DOMAINS 02 — AGENTS — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S003: Agent lifecycle, transition governance, and the status × transaction disposition matrix — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S004: 1. Purpose — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S005: 2. Lifecycle (normative) — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S006: 3. Status × transaction disposition matrix (normative) — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S007: 4. Onboarding & identity — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S008: 5. Authorization / Errors / Concurrency — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S009: 6. Audit & observability — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S010: 7. Edge cases — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S011: 8. Tests / acceptance criteria — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S012: 9. Dependencies / implementation notes — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02

## domains/10

[Full source guide](../../reference/source-guides/domains-10.md)

- SRC048-S001: Document preamble and metadata — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S002: DOMAINS 10 — WITHDRAWALS — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S003: Full engineering design of the withdrawal lifecycle, including FROZEN_FOR_REVIEW — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S004: 1. Purpose — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S005: 2. Scope / Non-goals — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S006: 3. Definitions — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S007: 4. Architecture — the three money truths — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S008: 5. State machine (normative) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S009: 6. Transition catalog — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S010: 6.1 `CREATED → HOLD_PENDING → PLAYER_BALANCE_HELD | HOLD_FAILED` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S011: 6.2 `PLAYER_BALANCE_HELD → AGENT_ASSIGNED` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S012: 6.3 `AGENT_ASSIGNED → PROCESSING` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S013: 6.4 Redirect from `AGENT_ASSIGNED` / `PROCESSING` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S014: 6.5 Cancel from `AGENT_ASSIGNED` / `PROCESSING` (CANCEL-type reason) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S015: 6.6 `PROCESSING → PAYOUT_CLAIMED` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S016: 6.7 `PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING → CONFIRMED | RECOVERY_PENDING` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S017: 6.8 Freeze and staff exits — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S018: 7. The §16.16 unpaid-confirmation guard (PROCESSING cancel/redirect) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S019: 8. FROZEN_FOR_REVIEW — normative regime — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S020: 8.1 Entry — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S021: 8.2 During freeze (all normative) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S022: 8.3 Exit 1 — VERIFIED PAID — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S023: 8.4 Exit 2 — VERIFIED UNPAID → REDIRECT — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S024: 8.5 Exit 3 — VERIFIED UNPAID → CANCEL — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S025: 8.6 No fourth exit — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S026: 8.7 Wrong-verdict risk — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S027: 9. Cross-cutting rules — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S028: 9.1 Payout destination immutability — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S029: 9.2 Name/account matching — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S030: 9.3 Double-payout prevention (defense stack) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S031: 9.4 Float relationship — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S032: 9.5 Performance attribution anchors — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S033: 10. Authorization — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S034: 11. Errors (catalog refs → `api/09`) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S035: 12. Concurrency & idempotency — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S036: 13. Audit & observability — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S037: 14. Edge cases (spec-anchored) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S038: 15. Failure modes — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S039: 16. Tests (binding) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S040: 17. Acceptance criteria — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S041: 18. Open decisions — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S042: 19. Dependencies — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S043: 20. Implementation notes — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S044: 12A. Hold horizon & post-payout exception (external audit P0-004 — accepted corrections) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02

## backend/06

[Full source guide](../../reference/source-guides/backend-06.md)

- SRC022-S001: Document preamble and metadata — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S002: BACKEND 06 — SCHEDULERS AND BACKGROUND PROCESSES — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S003: Execution architecture for scheduled and long-running background work: runtime, singleton guarantees, tenant iteration, timezone-aware schedules, catch-up semantics, heartbeats — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S004: 1. Purpose — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S005: 2. Scope / Non-goals — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S006: 3. Runtime model — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S007: 4. Singleton and overlap guarantees — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S008: 5. Tenant iteration pattern — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S009: 6. Timezone-aware schedules — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S010: 7. Missed-run and catch-up semantics — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S011: 8. Heartbeats and watchdogs — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S012: 9. Per-task design template (normative) — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S013: 10. Interaction rules with financial state — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S014: 11. Tests / acceptance criteria — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S015: 12. Open decisions — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S016: 13. Dependencies / implementation notes — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03

## security/05

[Full source guide](../../reference/source-guides/security-05.md)

- SRC127-S001: Document preamble and metadata — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S002: SECURITY 05 — FINANCIAL SECURITY — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S003: Attack catalog → controls → required tests for every money-threatening scenario — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S004: 1. Purpose — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S005: 2. Attack catalog — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S006: A1 — Double deposit credit — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S007: A2 — Over-reserved / phantom float — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S008: A3 — Duplicate manual deposit / same-money-twice — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S009: A4 — Fake withdrawal payout claim — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S010: A5 — Duplicate withdrawal payout (two agents pay one player) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S011: A6 — Release-after-payout (player refunded though paid) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S012: A7 — Callback forgery / replay — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S013: A8 — Provider timeout exploitation — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S014: A9 — Queue/duplication artifacts — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S015: A10 — Staff abuse: balance manipulation — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S016: A11 — Staff abuse: resolve-on-behalf & frozen exits — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S017: A12 — Permission escalation to financial capability — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S018: A13 — Ledger tampering / history rewrite — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S019: A14 — PendingReversal gaming — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S020: A15 — Iframe/client-side money manipulation — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S021: A16 — Cross-tenant financial access — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S022: A17 — Reconciliation blind spots — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S023: A18 — Player cancel storms / cancel-vs-payout races (CHG-0005) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S024: A19 — Forged / replayed provider reversal or hold revocation (CHG-0005) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S025: A20 — Emergency agent-stop bypass (CHG-0005) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S026: A21 — Cap boundary gaming (CHG-0005) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S027: A22 — Funding-request abuse (CHG-0005, `domains/29`) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S028: A23 — Reconciliation feed as an oracle (CHG-0007, `api/02 §7–§8`) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S029: 3. Control-depth principle (normative) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S030: 4. Fraud-analytics coupling — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S031: 5. Tests / acceptance criteria — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S032: 6. Dependencies — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S033: Release 2.0 adversarial extensions — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03

## api/05

[Full source guide](../../reference/source-guides/api-05.md)

- SRC011-S001: Document preamble and metadata — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S002: API 05 — BACKOFFICE API — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S003: The `backoffice` surface: tenant staff operations, configuration, and the dual-control endpoints — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S004: 1. Purpose — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S005: 2. Operational reads (compact) — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S006: 3. Mutation catalog (permission → command) — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S009: 6. Cross-cutting — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S010: 7. Tests / acceptance criteria — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S011: 8. Dependencies — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05

## operations/05

[Full source guide](../../reference/source-guides/operations-05.md)

- SRC104-S001: Document preamble and metadata — document-level fallback; queue E5.05,E7.09,E15.04,U15.05
- SRC104-S002: OPERATIONS 05 — PROVIDER OUTAGE RUNBOOK — document-level fallback; queue E5.05,E7.09,E15.04,U15.05
- SRC104-S003: A betting provider / PSP is down, degraded, or answering ambiguously — document-level fallback; queue E5.05,E7.09,E15.04,U15.05

## operations/06

[Full source guide](../../reference/source-guides/operations-06.md)

- SRC105-S001: Document preamble and metadata — document-level fallback; queue E15.04,E16.05,U15.05
- SRC105-S002: OPERATIONS 06 — DATABASE OUTAGE RUNBOOK — document-level fallback; queue E15.04,E16.05,U15.05
- SRC105-S003: PostgreSQL (the financial authority) is unavailable or degraded toward it — document-level fallback; queue E15.04,E16.05,U15.05
- SRC105-S004: Statement and new financial-flow recovery (CHG-0007) — document-level fallback; queue E15.04,E16.05,U15.05

## operations/07

[Full source guide](../../reference/source-guides/operations-07.md)

- SRC106-S001: Document preamble and metadata — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05
- SRC106-S002: OPERATIONS 07 — REDIS OUTAGE RUNBOOK — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05
- SRC106-S003: The operational layer is down: verify the designed degradation, then let it heal — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05

## operations/08

[Full source guide](../../reference/source-guides/operations-08.md)

- SRC107-S001: Document preamble and metadata — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S002: OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S003: Workers, the outbox publisher, and DEAD letters — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S004: Statement publisher and new-case recovery (CHG-0007) — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05

## operations/09

[Full source guide](../../reference/source-guides/operations-09.md)

- SRC108-S001: Document preamble and metadata — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S002: OPERATIONS 09 — FROZEN WITHDRAWAL RUNBOOK — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S003: Handling FROZEN_FOR_REVIEW cases: evidence, the three exits, and the wrong-verdict guardrails — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S004: Addendum (R3-004) — live hold left after a failed re-confirm (Flow 24 Exit A) — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S005: Addendum (CHG-0005) — freeze cause `PROVIDER_HOLD_REVOKED` — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05

## operations/10

[Full source guide](../../reference/source-guides/operations-10.md)

- SRC109-S001: Document preamble and metadata — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S002: OPERATIONS 10 — PENDING REVERSAL RUNBOOK — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S003: Creating, monitoring, and releasing PendingReversal obligations — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S004: Debt write-off and later recovery procedure (CHG-0007) — document-level fallback; queue E3.07,E15.04,U15.05

## operations/11

[Full source guide](../../reference/source-guides/operations-11.md)

- SRC110-S001: Document preamble and metadata — document-level fallback; queue E15.04,U15.05
- SRC110-S002: OPERATIONS 11 — SECURITY INCIDENT RUNBOOK — document-level fallback; queue E15.04,U15.05
- SRC110-S003: Operational execution of the IR framework: containment levers, forensics, comms — document-level fallback; queue E15.04,U15.05

## security/11

[Full source guide](../../reference/source-guides/security-11.md)

- SRC133-S001: Document preamble and metadata — document-level fallback; queue E15.04,E16.05
- SRC133-S002: SECURITY 11 — INCIDENT RESPONSE — document-level fallback; queue E15.04,E16.05
- SRC133-S003: Severity model, response phases, financial-incident specifics, and forensics — document-level fallback; queue E15.04,E16.05
- SRC133-S004: 1. Severity model — document-level fallback; queue E15.04,E16.05
- SRC133-S005: 2. Phases (normative) — document-level fallback; queue E15.04,E16.05
- SRC133-S006: 3. Financial-incident specifics (normative) — document-level fallback; queue E15.04,E16.05
- SRC133-S007: 4. Communications — document-level fallback; queue E15.04,E16.05
- SRC133-S008: 5. Forensics — document-level fallback; queue E15.04,E16.05
- SRC133-S009: 6. Preparedness — document-level fallback; queue E15.04,E16.05
- SRC133-S010: 7. Acceptance criteria — document-level fallback; queue E15.04,E16.05
- SRC133-S011: 8. Dependencies — document-level fallback; queue E15.04,E16.05

## docs-external/tenant/16

[Full source guide](../../reference/source-guides/docs-external-tenant-16.md)

- SRC159-S001: Document preamble and metadata — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S002: Lala Pay — SLA Schedule & Incident Communications — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S003: The service-level commitments template and the exact words we use when things break — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S004: Part A — SLA Schedule (MSA attachment template) — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S005: A1. Service availability — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S006: A2. Support response & resolution targets — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S007: A3. Transaction-processing service levels — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S008: A4. Maintenance — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S009: A5. Incident communication commitments — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S010: Part B — Status page copy — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S011: Part C — Incident notification templates — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S012: Part D — Internal mapping (not distributed) — document-level fallback; queue E15.05,E18.01,E18.05,U18.04

## implementation/06

[Full source guide](../../reference/source-guides/implementation-06.md)

- SRC085-S001: Document preamble and metadata — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S002: IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S003: The gate between feature-complete and go-live preparation — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S004: 1. Purpose — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S005: 2. Financial integrity **[all BLOCKER]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S006: 3. State machines & business rules — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S007: 4. Security **[items 1–5 BLOCKER]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S008: 5. Infrastructure & operations — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S009: 6. Performance & capacity — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S010: 7. Data & configuration readiness — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S011: 8. Provider & integration readiness — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S012: 9. Documentation & decision hygiene — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S013: 10. Exit — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S014: 11. Open decisions — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S015: 12. Dependencies / implementation notes — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S016: 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S017: Capture and documentation follow-up gates (CHG-0008) — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
