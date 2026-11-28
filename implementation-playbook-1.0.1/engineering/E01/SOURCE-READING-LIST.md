# E1 source list — Tenancy, historical settings and feature-gate infrastructure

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

- SRC139-S004: 2. Product Principles — section-level; queue E0.02,E1.01,E3.02,E5.01,E10.03,E12.03,E14.01
- SRC139-S008: 2.4 Tenant isolation — section-level; queue E1.01,E1.06
- SRC139-S010: 2.6 Existing transactions preserve history — section-level; queue E1.03,E4.03,E4.04,E14.01
- SRC139-S011: 3. Multi-Tenant Hierarchy — section-level; queue E1.02,E2.02,E2.03,E4.01,E4.02,E4.06,U4.01,U4.02
- SRC139-S014: 3.3 Tenant — section-level; queue E1.02,E1.03,E1.04,U1.01
- SRC139-S024: 4. Tenant White-Label Customization — section-level; queue E1.03,E1.04,E3.01,U1.02
- SRC139-S025: 4.1 Branding — section-level; queue E1.04,U1.02
- SRC139-S026: 4.2 Currency — section-level; queue E3.01,E1.03
- SRC139-S052: 7. Payment Methods — section-level; queue E1.04,E4.05,U5.01,U4.05
- SRC139-S114: 15.2 Tenant and agent control — section-level; queue E8.01,E1.05,E3.08
- SRC139-S172: 20. Transaction Limits — section-level; queue E3.08,E1.03,U1.03
- SRC139-S214: 29. Technology, Laravel, and Laravel Cloud Standards — section-level; queue E0.02,E0.03,E0.04,E0.05,E0.06,E1.01,E3.03,E5.06,U0.03
- SRC139-S223: 29.9 Laravel Octane / long-lived runtimes — section-level; queue E1.01,E16.02,E16.04
- SRC139-S227: 29.13 Explicit TenantContext Standard — section-level; queue E1.01,E1.06
- SRC139-S259: 37. Security Requirements — section-level; queue E0.03,E0.05,E1.01,E2.01,E2.02,E2.04,E2.06,E2.07,E3.03,E5.04,E9.02,E16.02
- SRC139-S261: 37.2 Authorization — section-level; queue E1.01,E2.02,E2.03
- SRC139-S269: 37.10 Time authority — section-level; queue E0.03,E1.03,E3.03,E14.02
- SRC139-S272: 37A.2 BOLA / IDOR / tenant isolation — section-level; queue E1.01,E1.06,E16.02
- SRC139-S276: 37A.6 XSS — section-level; queue E1.04,U0.02,U16.03
- SRC139-S291: 37A.21 Cross-Tenant Existence Response Uniformity — section-level; queue E1.01,E1.06,E0.05,E16.02
- SRC139-S293: Platform/Tenant — section-level; queue E1.02,E1.03,E1.04,E7.03
- SRC139-S295: Player — section-level; queue E1.02,E2.06,E5.01
- SRC139-S303: 38.1 Snapshot-at-transaction-time rule — section-level; queue E1.03,E4.03,E4.04,E6.01,E7.01,E14.01
- SRC139-S330: 39.19 Payment method disabled globally/tenant-wide — section-level; queue E1.04,E15.03
- SRC139-S339: 39.28 Foreign tenant ID vs nonexistent ID — section-level; queue E1.01,E1.06,E0.05
- SRC139-S373: 48. Non-Functional Requirements — section-level; queue E16.04,E16.05,E1.06,E15.05,E18.01,U18.02
- SRC139-S376: 48.3 Tenant offboarding — section-level; queue E1.06,E18.03,U18.02
- SRC139-S410: 49.31 Explicit TenantContext — section-level; queue E1.01,E1.06

## domains/01

[Full source guide](../../reference/source-guides/domains-01.md)

- SRC039-S001: Document preamble and metadata — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S002: DOMAINS 01 — TENANCY — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S003: Tenant lifecycle, onboarding, settings/branding governance, suspension semantics, offboarding — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S004: 1. Purpose — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S005: 2. Lifecycle — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S006: 3. Onboarding pipeline (normative sequence) — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S007: 4. Settings model — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S008: 5. Branding — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S009: 6. Offboarding (checklist-gated, normative) — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S010: 7. Authorization / Errors / Concurrency — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S011: 8. Observability / Tests — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S012: 9. Dependencies — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01
- SRC039-S013: 10. New feature lifecycle and retention — document-level fallback; queue E1.02,E1.03,E1.04,E1.06,E2.03,U1.01,U1.02,U1.03,U1.04,U1.05,U2.03,U14.12,U18.01

## backend/07

[Full source guide](../../reference/source-guides/backend-07.md)

- SRC023-S001: Document preamble and metadata — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S002: BACKEND 07 — TENANT CONTEXT — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S003: Explicit tenant scoping everywhere: HTTP, jobs, schedulers, cache, storage, notifications, audit — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S004: 1. Purpose — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S005: 2. Scope / Non-goals — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S006: 3. The context object — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S007: 4. Enforcement (normative) — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S008: 5. Derivation per surface (normative table) — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S009: 6. Propagation into async modes — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S010: 7. Scoping of adjacent systems — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S011: 8. SaaSContext — the cross-tenant escape hatch (normative) — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S012: 9. Errors — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S013: 10. Concurrency — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S014: 11. Audit & observability — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S015: 12. Edge cases — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S016: 13. Failure modes — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S017: 14. Tests / acceptance criteria — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S018: 15. Dependencies / implementation notes — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S019: 16. Release 2.0 scope boundaries — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03

## security/04

[Full source guide](../../reference/source-guides/security-04.md)

- SRC126-S001: Document preamble and metadata — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S002: SECURITY 04 — MULTI-TENANT ISOLATION — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S003: Threat-driven verification of tenant boundaries across every subsystem — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S004: 1. Purpose — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S005: 2. Threat actors & goals — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S006: 3. Isolation surface inventory (threat → defense → test) — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S007: 4. The completeness rule (normative) — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S008: 5. Residual risks & compensating detection — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S009: 6. Tests / acceptance criteria — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S010: 7. Dependencies — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S011: 12. Release 2.0 isolation surfaces — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09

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
- SRC029-S019: 5.1 `tenants` — section-level; queue E1.02,E1.06
- SRC029-S033: 5.15 Feature toggles (`feature_catalog`, `platform_feature_boundaries`, `tenant_features`, `tenant_features_history`, `agent_feature_allowances`) — CHG-0005 — section-level; queue E1.05
- SRC029-S037: 5.19 Report admission, durable captures and statement revisions (owner domains/20) — section-level; queue E14.02,E14.03,E14.04,E14.05,E1.03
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
- SRC029-S050: Addendum (R-005) — typed tenant settings added by the audit corrections — section-level; queue E1.03,E7.10,E10.05

## domains/24

[Full source guide](../../reference/source-guides/domains-24.md)

- SRC062-S001: Document preamble and metadata — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S002: DOMAINS 24 — LIMITS, CAPS, AND TIME WINDOWS — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S003: One owner for every limit: resolution order, window boundaries, what counts and when, and how caps are serialized — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S004: 1. Purpose — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S005: 2. Scope / Non-goals — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S006: 3. Limit catalog and resolution (Spec §20) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S007: 4. Window boundary rule (normative — `DEC-017`, interim default in force) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S008: 4.1 The rule — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S009: 4.2 DST and timezone edits — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S010: 4.3 `cap_day` is snapshotted **on the consumption row** (schema addition; corrected by RV-004) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S011: 5. What counts, and when (normative consumption/release table) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S012: 5.1 Per-key decision and date basis (normative) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S013: 5.2 Confirmation examples and refused changes — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S014: 6. Serialization (normative) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S015: 7. Player-side caps (Spec §20.1) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S016: 8. Limit changes — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S017: 9. Errors — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S018: 10. Observability — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S019: 11. Edge cases — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S020: 12. Tests / acceptance criteria — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S021: 13. Open decisions — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S022: 14. Dependencies — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03

## domains/28

[Full source guide](../../reference/source-guides/domains-28.md)

- SRC066-S001: Document preamble and metadata — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S002: DOMAINS 28 — TENANT FEATURE TOGGLES — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S003: The feature catalog, the boundary→default→tenant→allowance model, and entry-gating semantics — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S004: 1. Purpose — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S005: 2. Scope / Non-goals — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S006: 3. Feature catalog (closed list — `TEXT + CHECK`, never native ENUM) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S007: 4. Resolution model (normative — mirrors `security/03 §2`) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S008: 5. Gating semantics (normative) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S009: 6. Governance — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S010: 7. Schema (`database/02 §5.15`, EXPAND) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S011: 8. Errors / Observability — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S012: 9. Tests / acceptance criteria — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S013: 10. Open decisions — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S014: 11. Dependencies — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S015: 12. Transfer gating and debt-policy separation (CHG-0007) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03

## qa/07

[Full source guide](../../reference/source-guides/qa-07.md)

- SRC117-S001: Document preamble and metadata — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S002: QA 07 — TENANT ISOLATION TESTS — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S003: The 17-surface isolation suite, generated from the inventory — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S004: 1. Method — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S005: 2. Suite (per inventory row) — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S006: 3. Compensating-detection tests — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S007: 4. Acceptance criteria — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S008: 5. Dependencies — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S009: Addendum (CHG-0005) — release 1.5.0 rows — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S010: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S009: E1 — Tenancy & TenantContext — section-level; queue E1.01,E1.02,E1.03,E1.04,E1.05,E1.06
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

## backend/02

[Full source guide](../../reference/source-guides/backend-02.md)

- SRC018-S001: Document preamble and metadata — document-level fallback; queue E0.02,E1.01
- SRC018-S002: BACKEND 02 — LARAVEL MODULE STRUCTURE — document-level fallback; queue E0.02,E1.01
- SRC018-S003: Concrete project layout realizing the modular monolith — document-level fallback; queue E0.02,E1.01
- SRC018-S004: 1. Purpose — document-level fallback; queue E0.02,E1.01
- SRC018-S005: 2. Top-level layout — document-level fallback; queue E0.02,E1.01
- SRC018-S006: 3. Per-module skeleton (worked example: Withdrawals) — document-level fallback; queue E0.02,E1.01
- SRC018-S007: 4. Naming & conventions — document-level fallback; queue E0.02,E1.01
- SRC018-S008: 5. Service provider responsibilities — document-level fallback; queue E0.02,E1.01
- SRC018-S009: 6. Guard/middleware stacks per surface — document-level fallback; queue E0.02,E1.01
- SRC018-S010: 7. Tests / acceptance criteria — document-level fallback; queue E0.02,E1.01
- SRC018-S011: 8. Dependencies / implementation notes — document-level fallback; queue E0.02,E1.01
- SRC018-S012: 11. Release 2.0 module placement — document-level fallback; queue E0.02,E1.01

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

## backend/11

[Full source guide](../../reference/source-guides/backend-11.md)

- SRC027-S001: Document preamble and metadata — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S002: BACKEND 11 — MONEY: SCALE, ROUNDING, AND THE MONEY VALUE OBJECT — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S003: The one arithmetic contract for every amount in the platform — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S004: 1. Purpose — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S005: 2. Scope / Non-goals — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S006: 3. Currency scale — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S007: 3.1 Catalog (SaaS-owned) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S008: 3.2 Column scale vs currency scale — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S009: 4. `Money` value object (normative contract) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S010: 5. Rounding rules (normative) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S011: 6. Wire exactness (amends `api/01 §2` and the OpenAPI `Money` schema) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S012: 7. Adapter scale fidelity (amends `domains/19 §9` item 8) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S013: 8. Display — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S014: 9. Errors / Observability — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S015: 10. Tests / acceptance criteria — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S016: 11. Open decisions — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S017: 12. Dependencies — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03

## security/13

[Full source guide](../../reference/source-guides/security-13.md)

- SRC135-S001: Document preamble and metadata — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S002: SECURITY 13 — DEFAULT ROLE TEMPLATES — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S003: The SaaS-provided role templates: permission matrix, separation-of-duties rules, and the activation gate — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S004: 1. Purpose — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S005: 2. Scope / Non-goals — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S006: 3. Templates (Spec §5.2) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S007: 4. Matrix (normative interim default) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S008: 5. Separation of duties (normative) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S009: 6. Tenant activation gate (normative) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S010: 7. Extension register completion (normative — supersedes the prose shorthand) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S011: 8. Authorization / Errors / Audit — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S012: 9. Tests / acceptance criteria — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S013: 10. Open decisions — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S014: 11. Dependencies — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S015: 12. Extension template matrix (CHG-0007; canonical meanings → security/03 §14) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S016: 12.1 Statement replacement role mapping — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04

## domains/11

[Full source guide](../../reference/source-guides/domains-11.md)

- SRC049-S001: Document preamble and metadata — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S002: DOMAINS 11 — WITHDRAWAL REASON ENGINE — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S003: Tenant-configurable cancellation/redirect reasons: model, versioning, protection, handshake, analytics — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S004: 1. Purpose — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S005: 2. Scope / Non-goals — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S006: 3. Definitions — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S007: 4. Lifecycle rules (normative) — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S008: 5. Provisioning — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S009: 6. The submission handshake (normative) — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S010: 7. SaaS-protected reasons (normative set) — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S011: 8. Snapshots and consumption — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S012: 9. Cherry-picking detection without historical reclassification — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S013: 10. Authorization — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S014: 11. Errors — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S015: 12. Concurrency & idempotency — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S016: 13. Audit & observability — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S017: 14. Edge cases — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S018: 15. Failure modes — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S019: 16. Tests — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S020: 17. Acceptance criteria — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S021: 18. Open decisions — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S022: 19. Dependencies — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S023: 20. Implementation notes — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S024: Addendum (R-005) — protected system reason `HOLD_HORIZON_SYSTEM` — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S025: Addendum (CHG-0005) — protected system reasons `PLAYER_CANCELLED_SYSTEM` and `PROVIDER_HOLD_REVOKED_SYSTEM` — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01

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

## database/01

[Full source guide](../../reference/source-guides/database-01.md)

- SRC028-S001: Document preamble and metadata — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S002: DATABASE 01 — POSTGRESQL ARCHITECTURE — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S003: The database platform posture: roles, isolation, timeouts, extensions, connections, and why PostgreSQL is the only financial authority — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S004: 1. Purpose — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S005: 2. Scope / Non-goals — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S006: 3. PostgreSQL as sole financial authority — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S007: 4. Database roles — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S008: 5. Transaction isolation — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S009: 6. Timeout classes — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S010: 7. Extensions — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S011: 8. Connections and pooling — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S012: 9. Logical layout — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S013: 10. Time authority and closure admission — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S014: 11. Concurrency — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S015: 12. Security — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S016: 13. Observability — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S017: 14. Edge cases / failure modes — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S018: 15. Tests / acceptance criteria — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S019: 16. Open decisions — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S020: 17. Dependencies / implementation notes — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03

## backend/09

[Full source guide](../../reference/source-guides/backend-09.md)

- SRC025-S001: Document preamble and metadata — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S002: BACKEND 09 — FILE STORAGE — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S003: Private object storage: proof uploads, branding assets, exports — key layout, upload/read flows, scanning, signed access, retention, crypto-erasure interplay — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S004: 1. Purpose — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S005: 2. Scope / Non-goals — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S006: 3. File classes — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S007: 4. Key layout (normative) — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S008: 5. Upload flow — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S009: 6. Read flow — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S010: 7. Retention, lifecycle, and erasure — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S011: 8. Hygiene & failure modes — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S012: 9. Authorization summary — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S013: 10. Observability — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S014: 11. Tests / acceptance criteria — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S015: 12. Open decisions — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S016: 13. Dependencies / implementation notes — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S017: 14. Retained artifacts and evidence bindings — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03

## security/08

[Full source guide](../../reference/source-guides/security-08.md)

- SRC130-S001: Document preamble and metadata — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S002: SECURITY 08 — FILE AND PII SECURITY — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S003: Data classification, the PII vault, crypto-erasure, and file-handling security — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S004: 1. Classification scheme (normative) — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S005: 2. C3 handling rules (normative) — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S006: 3. Retention interplay — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S007: 4. Exposure-minimization review (standing rule) — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S008: 5. Tests / acceptance criteria — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S009: 6. Dependencies — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03

## frontend/04

[Full source guide](../../reference/source-guides/frontend-04.md)

- SRC073-S001: Document preamble and metadata — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S002: FRONTEND 04 — SAAS ADMIN UX — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S003: The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S004: 1. Purpose — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S005: 2. Page catalog — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S008: 5. Dependencies — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05

## frontend/09

[Full source guide](../../reference/source-guides/frontend-09.md)

- SRC078-S001: Document preamble and metadata — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S002: FRONTEND 09 — FRONTEND SECURITY — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S003: Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S004: 1. Purpose — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S005: 2. XSS & output handling (normative) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S006: 3. CSP per app (normative split) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S007: 4. Tokens, sessions, CSRF — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S008: 5. Clickjacking & UI redressing — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S009: 6. Dangerous-action confirmation pattern (normative) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S010: 7. Data-at-rest & leakage hygiene — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S011: 8. Supply chain (frontend-specific) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S012: 9. Tests / acceptance criteria — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S013: 10. Dependencies — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05

## security/03

[Full source guide](../../reference/source-guides/security-03.md)

- SRC125-S001: Document preamble and metadata — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S002: SECURITY 03 — IAM / RBAC SECURITY — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S003: Permission model, catalog, dangerous actions, dual control, MFA step-up, caches — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S004: 1. Purpose — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S005: 2. The model (normative) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S006: 3. Permission catalog — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S007: 4. Self-escalation protections (normative) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S008: 5. Dangerous-permission regime — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S009: 6. Dual control (maker/checker) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S010: 7. Agent-side authorization — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S011: 8. Permission caches & invalidation — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S012: 9. Authorization testing matrix (binding) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S013: 10. Observability — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S014: 11. Edge cases / failure modes — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S015: 12. Tests / acceptance criteria — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S016: 13. Dependencies / implementation notes — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S017: 14. Canonical 2.0 permission extensions (CHG-0007) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S018: 14.1 Statement correction and transfer-policy approval — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11

## api/09

[Full source guide](../../reference/source-guides/api-09.md)

- SRC015-S001: Document preamble and metadata — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S002: API 09 — ERROR CATALOG — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S003: Stable problem codes: status, meaning, retryability, UX, audit — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S004: 1. Envelope (normative) — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S005: 2. Uniform-404 rule — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S006: 3. Catalog — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S007: 3.1 State & concurrency — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S008: 3.2 Financial guards — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S009: 3.3 AuthN/AuthZ — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S010: 3.4 Resources & validation — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S011: 3.5 Routing & availability — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S012: 3.6 Internal (alarm-class; bodies still safe) — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S013: 4. Mapping rules — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S014: 5. Tests / acceptance criteria — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S015: 6. Dependencies / implementation notes — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S016: Addendum (DEC-014) — public projection of EXCEPTION states — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02

## 98

[Full source guide](../../reference/source-guides/98.md)

- SRC005-S001: Document preamble and metadata — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S002: 98 — OPEN DECISION REGISTER — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S003: Every intentionally undecided business item, its owner-facing framing, interim default, and blast radius — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S004: 1. How to use this register — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S005: 2. Spec §50 items — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S006: D-50.1 — Maximum total active payment accounts default — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S007: D-50.2 — Parent → direct sub-agent float transfer — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S008: D-50.3 — Commission destination — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S009: D-50.4 — Withdrawal payout destination default source — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S010: D-50.5 — Payment-account approval SaaS default — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S011: D-50.6 — Deposit proof upload default — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S012: D-50.7 — Agent MFA — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S013: D-50.8 — Retention durations per legal/data class — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S014: D-50.9 — Dual-control threshold for large top-up/deduction — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S015: D-50.10 — Paydrom generic PSP connector behavior — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S016: D-50.11 — Account-name matching evidence source — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S017: 3. Spec §50.1 items (V4 remaining) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S018: D-50.1.1 — PendingReversal recourse and loss ownership — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S019: D-50.1.2 — Blocked-agent PAYOUT_CLAIMED commercial default — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S020: D-50.1.3 — Resolve-on-behalf caps — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S021: D-50.1.4 — `ranking.run_now` vs overrides — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S022: D-50.1.5 — Redirect handover visibility — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S023: D-50.1.6 — DEBIT_AND_REFUND without cancellation: exception governance — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S024: 4. Library-introduced items (not in Spec §50) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S025: D-L1 — RPO/RTO commitments — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S026: D-L2 — Hypercare parameters — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S027: 5. Cross-reference obligations — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S028: 6. Status summary — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S029: 7. Audit-added decisions (external adversarial audit, 2026-08-26 — DEC-001…DEC-013) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S030: 8. Library-introduced interpretations promoted to register rows (audit P1-009 — D-L3…D-L12) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S031: 9. Release 1.5.0 additions (CHG-0005 — gap batch A/B, feature toggles, items 10/11) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S032: 10. Release 2.0 decisions (CHG-0007) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S033: 11. DEC-024 implementation clarification (CHG-0008; RW-001) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05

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

## domains/06

[Full source guide](../../reference/source-guides/domains-06.md)

- SRC044-S001: Document preamble and metadata — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S002: DOMAINS 06 — PENDING REVERSALS — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S003: Deferred full-amount reversal obligations under the no-negative-float invariant — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S004: 1. Purpose — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S005: 2. Scope / Non-goals — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S006: 3. Definitions — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S007: 4. Why this design (decision record) — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S008: 5. Creation — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S009: 6. Evaluation (auto-posting) — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S010: 7. Starvation, aging, recourse — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S011: 8. Staff surfaces — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S012: 9. Authorization — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S013: 10. Errors — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S014: 11. Concurrency & idempotency — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S015: 12. Audit & observability — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S016: 13. Edge cases — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S017: 14. Failure modes — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S018: 15. Tests — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S019: 16. Acceptance criteria — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S020: 17. Open decisions — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S021: 18. Dependencies — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S022: 19. Implementation notes — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02

## domains/30

[Full source guide](../../reference/source-guides/domains-30.md)

- SRC068-S001: Document preamble and metadata — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S002: DOMAINS 30 — AGENT DEBT WRITE-OFF — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S003: Resolve an unrecoverable obligation without changing float or erasing history — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S004: 1. Purpose and example — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S005: 2. Enablement and unresolved commercial policy — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S006: 3. Case model and lifecycle — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S007: 4. Permissions and approvals — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S008: 5. Atomic execution and recovery race — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S009: 6. Restrictions and reporting — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S010: 7. Money arrives after write-off — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S011: 8. API, audit, errors, and acceptance — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
