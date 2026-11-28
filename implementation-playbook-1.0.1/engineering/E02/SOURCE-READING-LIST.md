# E2 source list — Identity, permissions, approvals and secure evidence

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

- SRC139-S011: 3. Multi-Tenant Hierarchy — section-level; queue E1.02,E2.02,E2.03,E4.01,E4.02,E4.06,U4.01,U4.02
- SRC139-S012: 3.1 SaaS Owner — section-level; queue E2.03,U2.05
- SRC139-S013: 3.2 SaaS Admin — section-level; queue E2.02,U2.05
- SRC139-S027: 5. Roles and Permissions — section-level; queue E2.02,E2.03,E2.04,E2.05,E2.06,U2.03,U2.04
- SRC139-S028: 5.1 Permission philosophy — section-level; queue E2.02
- SRC139-S029: 5.2 Default role templates — section-level; queue E2.03,U2.03
- SRC139-S030: 5.3 User-specific overrides — section-level; queue E2.02,E2.03,U2.03
- SRC139-S031: 5.4 Permission categories — section-level; queue E2.02,E2.06
- SRC139-S032: Deposits — section-level; queue E2.02,E2.06
- SRC139-S033: Customized deposits — section-level; queue E2.02,E2.06
- SRC139-S034: Manual deposits — section-level; queue E2.02,E2.06
- SRC139-S035: Withdrawals — section-level; queue E2.02,E2.06
- SRC139-S036: Agents — section-level; queue E2.02,E2.06
- SRC139-S037: Agent payment accounts — section-level; queue E2.02,E2.06
- SRC139-S038: Ranking — section-level; queue E2.02,E2.06
- SRC139-S039: Routing — section-level; queue E2.02,E2.06
- SRC139-S040: Fraud — section-level; queue E2.02,E2.06
- SRC139-S041: Reports — section-level; queue E2.02,E2.06
- SRC139-S042: API / integrations — section-level; queue E2.02,E2.06
- SRC139-S043: Telegram — section-level; queue E2.02,E2.06
- SRC139-S044: Tenant branding/settings — section-level; queue E2.02,E2.06
- SRC139-S045: Audit — section-level; queue E2.02,E2.06
- SRC139-S046: 5.5 Permission precedence and anti-escalation rules — section-level; queue E2.02,E2.03,U2.03
- SRC139-S047: 5.6 Dangerous permissions — section-level; queue E2.04,E2.05,E2.06,U2.04
- SRC139-S049: 6.1 Who may edit — section-level; queue E9.02,E2.02,U9.07
- SRC139-S096: 12.7 Mandatory external transaction ID — section-level; queue E6.03,E2.07,U9.03
- SRC139-S102: 12.13 Resolve-on-Behalf — V4 Mandatory Control — section-level; queue E6.06,E2.05,U6.04
- SRC139-S103: Confirm / Customized Confirm on behalf — section-level; queue E6.06,E2.05,U6.04
- SRC139-S104: Payment Not Found on behalf — section-level; queue E6.06,E2.05,U6.04
- SRC139-S130: 16.11 Cancellation reason permissions — section-level; queue E7.03,E2.02,U7.03
- SRC139-S257: 35. Audit Logging — section-level; queue E0.05,E2.06,U14.11
- SRC139-S259: 37. Security Requirements — section-level; queue E0.03,E0.05,E1.01,E2.01,E2.02,E2.04,E2.06,E2.07,E3.03,E5.04,E9.02,E16.02
- SRC139-S260: 37.1 Authentication — section-level; queue E2.01,E2.04,U2.01,U2.02
- SRC139-S261: 37.2 Authorization — section-level; queue E1.01,E2.02,E2.03
- SRC139-S262: 37.3 Secrets — section-level; queue E0.03,E2.06,E5.01
- SRC139-S264: 37.5 Proof storage — section-level; queue E2.07
- SRC139-S265: 37.6 Rate limiting — section-level; queue E2.01,E5.04,E9.02,E16.02
- SRC139-S266: 37.7 PII/account data minimization — section-level; queue E0.05,E2.06,E4.04
- SRC139-S277: 37A.7 CSRF / browser sessions — section-level; queue E2.01,U2.01,U16.03
- SRC139-S278: 37A.8 Authentication attacks — section-level; queue E2.01,E2.04,E16.02
- SRC139-S279: 37A.9 Permission escalation — section-level; queue E2.02,E2.03,E2.04,E16.02
- SRC139-S282: 37A.12 File/proof security — section-level; queue E2.07,E16.02,U16.03
- SRC139-S294: Authorization — section-level; queue E2.02,E2.03
- SRC139-S295: Player — section-level; queue E1.02,E2.06,E5.01
- SRC139-S310: 38.6 PII Snapshot Retention and Crypto-Erasure — section-level; queue E2.06,E4.04,E2.07,E18.01
- SRC139-S352: 40.12 Permission escalation — section-level; queue E2.02,E2.03,E2.04,E2.05
- SRC139-S375: 48.2 Retention — section-level; queue E18.01,E2.07,E15.05

## backend/08

[Full source guide](../../reference/source-guides/backend-08.md)

- SRC024-S001: Document preamble and metadata — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S002: BACKEND 08 — AUTHENTICATION & AUTHORIZATION — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S003: Identity mechanics per realm: guards, sessions, MFA, credentials, and the authz wiring — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S004: 1. Purpose — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S005: 2. Realms & guards — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S006: 3. Password & credential policy — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S007: 4. Sessions — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S008: 5. MFA — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S009: 6. Machine credentials (provider API) — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S010: 7. Authorization wiring — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S011: 8. Errors — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S012: 9. Observability — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S013: 10. Edge cases / failure modes — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S014: 11. Tests / acceptance criteria — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05
- SRC024-S015: 12. Dependencies / implementation notes — document-level fallback; queue E2.01,E2.04,E2.06,E4.01,E4.02,E4.06,U2.01,U2.02,U2.03,U2.04,U2.05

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

## database/07

[Full source guide](../../reference/source-guides/database-07.md)

- SRC034-S001: Document preamble and metadata — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S002: DATABASE 07 — AUTHORIZATION SCHEMA — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S003: Identity + IAM table group: users, permissions, roles, overrides, grant boundaries, dual approval, MFA re-auth, API credentials, sessions — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S004: 1. Purpose — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S005: 2. Scope / Non-goals — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S006: 3. Identity tables — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S007: 4. Permission structure tables — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S008: 4.1 Resolver support contract — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S009: 5. `dual_approval_requests` usage — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S010: 6. `mfa_reauth_events` — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S011: 7. `api_credentials` — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S012: 8. Query paths and indexes — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S013: 9. Authorization (about these tables themselves) — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S014: 10. Concurrency — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S015: 11. Audit & observability — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S016: 12. Edge cases / failure modes — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S017: 13. Tests / acceptance criteria — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S018: 14. Open decisions — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S019: 15. Dependencies / implementation notes — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S020: 16. New approval bindings (CHG-0007) — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S021: 17. Stable credential lineage for revisioned reconciliation — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S022: 17.1 Additional approval action types — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08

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
- SRC029-S031: 5.13 `dual_approval_requests` — section-level; queue E2.05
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

## qa/09

[Full source guide](../../reference/source-guides/qa-09.md)

- SRC119-S001: Document preamble and metadata — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S002: QA 09 — SECURITY TESTS — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S003: The automated security suite: authz matrices, injection/XSS/CSRF/replay, isolation, and leakage — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S004: 1. Scope — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S005: 2. Suite (by catalog class) — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S006: 3. Gating — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S007: 4. Acceptance criteria — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S008: 5. Dependencies — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S009: Addendum (CHG-0005) — release 1.5.0 obligations — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S010: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05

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

## infrastructure/07

[Full source guide](../../reference/source-guides/infrastructure-07.md)

- SRC094-S001: Document preamble and metadata — document-level fallback; queue E2.07,U1.02
- SRC094-S002: INFRASTRUCTURE 07 — OBJECT STORAGE — document-level fallback; queue E2.07,U1.02
- SRC094-S003: Bucket architecture, access policy, lifecycle implementation, scanning integration, and delivery paths — document-level fallback; queue E2.07,U1.02
- SRC094-S004: 1. Bucket architecture (normative) — document-level fallback; queue E2.07,U1.02
- SRC094-S005: 2. Access policy (normative) — document-level fallback; queue E2.07,U1.02
- SRC094-S006: 3. Lifecycle implementation — document-level fallback; queue E2.07,U1.02
- SRC094-S007: 4. Scanning integration — document-level fallback; queue E2.07,U1.02
- SRC094-S008: 5. Delivery paths — document-level fallback; queue E2.07,U1.02
- SRC094-S009: 6. Capacity & monitoring — document-level fallback; queue E2.07,U1.02
- SRC094-S010: 7. Tests / acceptance criteria — document-level fallback; queue E2.07,U1.02
- SRC094-S011: 8. Dependencies — document-level fallback; queue E2.07,U1.02

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S010: E2 — Identity, IAM/RBAC, dual approval — section-level; queue E2.01,E2.02,E2.03,E2.04,E2.05,E2.06,E2.07
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

## api/05

[Full source guide](../../reference/source-guides/api-05.md)

- SRC011-S001: Document preamble and metadata — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S002: API 05 — BACKOFFICE API — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S003: The `backoffice` surface: tenant staff operations, configuration, and the dual-control endpoints — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S004: 1. Purpose — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S005: 2. Operational reads (compact) — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S006: 3. Mutation catalog (permission → command) — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S007: 4. Dual-control workflow shape (normative contract) — section-level; queue E2.05,U2.04
- SRC011-S009: 6. Cross-cutting — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S010: 7. Tests / acceptance criteria — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S011: 8. Dependencies — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S003: Normative money-mutation architecture for all modules — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S004: 1. Purpose — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S005: 2. Scope — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S006: 3. Non-goals — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S011: THE 25 FLOWS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S036: 30. Cross-cutting guard tables — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S037: 30.1 CAS predicates (complete set used above) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S039: 30.3 Crash-point matrix (generalized) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S040: 31. Authorization — section-level; queue E2.05,E2.06
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02

## database/05

[Full source guide](../../reference/source-guides/database-05.md)

- SRC032-S001: Document preamble and metadata — document-level fallback; queue E7.01
- SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA — document-level fallback; queue E7.01
- SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths — document-level fallback; queue E7.01
- SRC032-S004: 1. Purpose — document-level fallback; queue E7.01
- SRC032-S005: 2. Scope / Non-goals — document-level fallback; queue E7.01
- SRC032-S012: 7. Query paths and their indexes — document-level fallback; queue E7.01
- SRC032-S013: 8. Authorization — section-level; queue E7.04,E7.08,E2.05
- SRC032-S016: 11. Retention & partitioning — document-level fallback; queue E7.01
- SRC032-S020: 15. Dependencies / implementation notes — document-level fallback; queue E7.01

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

## security/01

[Full source guide](../../reference/source-guides/security-01.md)

- SRC123-S001: Document preamble and metadata — document-level fallback; queue E2.01,E16.02
- SRC123-S002: SECURITY 01 — SECURITY ARCHITECTURE — document-level fallback; queue E2.01,E16.02
- SRC123-S003: The defense-in-depth model, trust boundaries, and the control-ownership map — document-level fallback; queue E2.01,E16.02
- SRC123-S004: 1. Purpose — document-level fallback; queue E2.01,E16.02
- SRC123-S005: 2. Trust boundaries — document-level fallback; queue E2.01,E16.02
- SRC123-S006: 3. Layered model (per request/actor) — document-level fallback; queue E2.01,E16.02
- SRC123-S007: 4. Control-ownership map (normative) — document-level fallback; queue E2.01,E16.02
- SRC123-S008: 5. Residual-risk register (standing) — document-level fallback; queue E2.01,E16.02
- SRC123-S009: 6. Acceptance criteria — document-level fallback; queue E2.01,E16.02

## security/09

[Full source guide](../../reference/source-guides/security-09.md)

- SRC131-S001: Document preamble and metadata — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S002: SECURITY 09 — SECRETS & KEY MANAGEMENT — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S003: The C4 tier: secret inventory, KMS model, rotation, and access — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S004: 1. The refs-only axiom (normative) — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S005: 2. Secret inventory (normative registry) — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S006: 3. Access model — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S007: 4. Rotation discipline — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S008: 5. Tests / acceptance criteria — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S009: 6. Dependencies — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03

## backend/03

[Full source guide](../../reference/source-guides/backend-03.md)

- SRC019-S001: Document preamble and metadata — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S002: BACKEND 03 — DOMAIN SERVICES AND COMMANDS — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S003: Use-case patterns: commands, queries, handlers, validation, policies, DTOs, events — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S004: 1. Purpose — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S005: 2. The mutation pipeline (normative) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S006: 3. Validation split (who checks what) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S007: 4. Financial command inventory (complete; command → flow binding) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S008: 5. Non-financial command families (representative) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S009: 6. Policies — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S010: 7. Domain events (outbox `event_type` registry excerpt) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S011: 8. Error handling — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S012: 9. Concurrency & idempotency hooks — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S013: 10. Audit & observability — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S014: 11. Tests / acceptance criteria — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S015: 12. Dependencies / implementation notes — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S016: 13. Release 2.0 command bindings — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01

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

## frontend/08

[Full source guide](../../reference/source-guides/frontend-08.md)

- SRC077-S001: Document preamble and metadata — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S002: FRONTEND 08 — FRONTEND STATE MANAGEMENT — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S003: State taxonomy, server-state discipline, version plumbing, and the idempotency-key lifecycle — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S004: 1. Purpose — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S005: 2. State taxonomy (normative) — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S006: 3. Server-state cache rules — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S007: 4. Version plumbing (normative) — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S008: 5. Idempotency-key lifecycle (normative) — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S009: 6. Mutation UX states — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S010: 7. Persistence & hygiene — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S011: 8. Tests / acceptance criteria — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S012: 9. Dependencies / implementation notes — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S013: 10. Immutable artifact and financial-preview caches (CHG-0007) — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05

## api/08

[Full source guide](../../reference/source-guides/api-08.md)

- SRC014-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S002: API 08 — IDEMPOTENCY STANDARD — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S003: The two kinds of idempotency and where each is mandatory — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S004: 1. Purpose — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S005: 2. The two kinds (normative — never conflate) — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S006: 3. Key requirements per surface/endpoint family — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S007: 4. Semantics (normative behavior table) — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S008: 5. Interaction with CAS guards — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S009: 6. Provider-side (outbound) key policy — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S010: 7. Credential rotation semantics — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S011: 8. Retention & purge — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S012: 9. Errors — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S013: 10. Observability — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S014: 11. Tests / acceptance criteria — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S015: 12. Dependencies / implementation notes — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S016: 12.1 Transfer, write-off and later-recovery contracts (CHG-0007) — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S017: Addendum (audit P0-003/R-003) — staff/batch Kind-2 — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04

## implementation/03

[Full source guide](../../reference/source-guides/implementation-03.md)

- SRC082-S001: Document preamble and metadata — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S002: IMPLEMENTATION 03 — DEVELOPMENT STANDARDS — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S003: Binding Laravel/PHP and React/TypeScript coding rules for this platform — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S004: 1. Purpose — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S005: 2. Backend — Laravel/PHP rules (DS-B) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S006: 3. Frontend — React/TypeScript rules (DS-F) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S007: 4. Testing standards (both stacks) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S008: 5. Code review & merge — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S009: 6. Error handling — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S010: 7. Observability standards — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S011: 8. Edge cases / failure modes — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S012: 9. Tests / acceptance criteria — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S013: 9.1 Repeatable documentation regressions — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S014: 10. Open decisions — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S015: 11. Dependencies / implementation notes — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S016: 12. Additional release-2.0 standards (CHG-0007) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04

## domains/21

[Full source guide](../../reference/source-guides/domains-21.md)

- SRC059-S001: Document preamble and metadata — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S002: DOMAINS 21 — AUDIT — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S003: The audit event model: what must be recorded, immutability, security events, retention, and access — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S004: 1. Purpose — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S005: 2. Event model — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S006: 3. Mandatory-audit inventory (normative) — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S007: 4. Immutability & self-protection — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S008: 5. Retention & access — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S009: 6. Correlation & forensics — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S010: 7. Observability / Tests — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S011: 8. Dependencies — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11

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

## frontend/01

[Full source guide](../../reference/source-guides/frontend-01.md)

- SRC070-S001: Document preamble and metadata — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S002: FRONTEND 01 — FRONTEND ARCHITECTURE — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S003: Application boundaries, bundle strategy, shared packages, and cross-cutting frontend rules — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S004: 1. Purpose — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S005: 2. Applications & boundary decision (normative) — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S006: 3. Deployment boundaries — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S007: 4. Cross-cutting rules (normative for all four apps) — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S008: 5. Component architecture baseline (per app; detail in each UX doc) — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S009: 6. Testing strategy (frontend-wide) — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S010: 7. Acceptance criteria — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S011: 8. Dependencies / implementation notes — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05

## infrastructure/02

[Full source guide](../../reference/source-guides/infrastructure-02.md)

- SRC089-S001: Document preamble and metadata — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S002: INFRASTRUCTURE 02 — ENVIRONMENTS — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S003: The environment set, separation guarantees, promotion path, and configuration discipline — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S004: 1. Environment inventory (normative) — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S005: 2. Separation guarantees (normative) — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S006: 3. Configuration discipline — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S007: 4. Promotion path — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S008: 5. Tests / acceptance criteria — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S009: 6. Dependencies — document-level fallback; queue E0.03,E2.07,E17.04,U0.03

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

## domains/29

[Full source guide](../../reference/source-guides/domains-29.md)

- SRC067-S001: Document preamble and metadata — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S002: DOMAINS 29 — AGENT FUNDING REQUESTS — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S003: Features `agent_topup_requests` and `agent_cashout_requests`: letting an agent ask for float in-platform, while the money still moves only by finance's hand — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S004: 1. Purpose — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S005: 2. Scope / Non-goals — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S006: 3. The request (normative) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S007: 4. Lifecycle (normative) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S008: 5. Approval executes the ledger flow (normative — the one money rule) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S009: 6. Proof integrity (normative) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S010: 7. Surfaces — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S011: 8. Reporting — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S012: 9. Toggle semantics (`domains/28 §5`) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S013: 10. Authorization / Errors / Audit — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S014: 11. Adversarial — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S015: 12. Tests / acceptance criteria — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S016: 13. Open decisions — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S017: 14. Dependencies — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S018: 15. Approval-state compatibility and optional proof (CHG-0007) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03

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

## qa/12

[Full source guide](../../reference/source-guides/qa-12.md)

- SRC122-S001: Document preamble and metadata — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S002: QA 12 — CHAOS / FAILURE TESTS — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S003: Dependency-loss and crash injection with defined safe outcomes — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S004: 1. Method — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S005: 2. Failure inventory → expected safe outcome (master prompt §42) — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S006: 3. DR-scale scenario — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S007: 4. Standards & gating — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S008: 5. Acceptance criteria — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S009: 6. Dependencies — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S010: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
