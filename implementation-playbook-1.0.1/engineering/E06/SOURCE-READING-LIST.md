# E6 source list — Routed deposits, customization, recovery and staff resolution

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

- SRC139-S023: 3.6 Agent Status × Transaction Disposition Matrix — section-level; queue E4.02,E4.06,E6.06,E7.07,U4.02
- SRC139-S055: 8.2 Balance movement — section-level; queue E3.04,E6.04,E7.06,E8.02
- SRC139-S063: 9.4 Historical account snapshot — section-level; queue E4.04,E6.02,U4.04
- SRC139-S089: 12. Deposit Flow — section-level; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.08,E10.03,U6.01,U6.02,U6.04
- SRC139-S090: 12.1 Deposit initiation — section-level; queue E6.02,E9.03,U9.01
- SRC139-S091: 12.2 Agent eligibility — section-level; queue E10.03,E6.02
- SRC139-S093: 12.4 Routing exposure and assignment — section-level; queue E6.02,E10.05
- SRC139-S094: 12.5 Deposit payment-account snapshot — section-level; queue E6.01,E6.02,E9.03,U9.02
- SRC139-S095: 12.6 Request expiry — section-level; queue E6.03,E8.01,U9.04
- SRC139-S096: 12.7 Mandatory external transaction ID — section-level; queue E6.03,E2.07,U9.03
- SRC139-S097: 12.8 Unified external-reference registry — section-level; queue E3.02,E6.03,E13.01
- SRC139-S098: 12.9 Agent actionable request — section-level; queue E6.04,E6.05,E11.04,U6.01,U6.02,U6.03
- SRC139-S099: 12.10 Safe financial posting order — section-level; queue E6.04,E3.03,E3.04
- SRC139-S100: 12.11 Agent-action SLA after payment submission — section-level; queue E6.06,E11.04,E15.02,U6.04
- SRC139-S101: 12.12 Deposit no-agent behavior — section-level; queue E6.02,E10.05,U9.04
- SRC139-S102: 12.13 Resolve-on-Behalf — V4 Mandatory Control — section-level; queue E6.06,E2.05,U6.04
- SRC139-S103: Confirm / Customized Confirm on behalf — section-level; queue E6.06,E2.05,U6.04
- SRC139-S104: Payment Not Found on behalf — section-level; queue E6.06,E2.05,U6.04
- SRC139-S105: 13. Customized Deposits — section-level; queue E6.05,E13.01,E14.01,U6.03,U14.02
- SRC139-S106: 13.1 Financial treatment — section-level; queue E6.05,U6.03
- SRC139-S107: Downward customization — section-level; queue E6.05,U6.03
- SRC139-S108: Upward customization — section-level; queue E6.05,U6.03
- SRC139-S111: 14. Payment Not Found — section-level; queue E6.03,E6.04,E6.06,E13.01,E14.01,U6.02,U9.04
- SRC139-S150: 17.2 Deposit routing — section-level; queue E10.03,E10.05,E6.02
- SRC139-S151: Deposit reassignment rule — section-level; queue E10.03,E10.05,E6.02
- SRC139-S173: 20.1 Player-side request limits — section-level; queue E3.08,E6.02,E7.02
- SRC139-S199: 26.8 PSP Callback Acknowledgement Semantics — section-level; queue E5.04,E6.07,E17.03
- SRC139-S200: FINANCIAL_FINALITY — section-level; queue E5.04,E6.07,E17.03
- SRC139-S201: RECEIVED_ONLY — section-level; queue E5.04,E6.07,E17.03
- SRC139-S247: 33. Transaction State Models — section-level; queue E6.01,E7.01,E8.01,E8.02,E16.03
- SRC139-S248: 33.1 Deposit — section-level; queue E6.01
- SRC139-S251: 33.4 Compare-and-set transition rule — section-level; queue E6.01,E7.01,E8.02,E16.03
- SRC139-S298: Deposit — section-level; queue E6.01,E8.01
- SRC139-S303: 38.1 Snapshot-at-transaction-time rule — section-level; queue E1.03,E4.03,E4.04,E6.01,E7.01,E14.01
- SRC139-S312: 39.1 Agent float 500, deposit request 1,000 — section-level; queue E10.03,E6.02
- SRC139-S313: 39.2 Player requests 1,000 but pays 500 — section-level; queue E6.05,E14.01,U6.03
- SRC139-S315: 39.4 Player never pays — section-level; queue E6.03
- SRC139-S316: 39.5 Player pays at the exact expiry boundary — section-level; queue E6.03,E8.01,E16.03
- SRC139-S317: 39.6 Agent changes/deactivates bank account — section-level; queue E4.04,E6.02
- SRC139-S318: 39.7 Deposit agent goes offline — section-level; queue E6.03,E6.06,E10.02
- SRC139-S319: 39.8 Provider credit times out — section-level; queue E5.05,E6.04
- SRC139-S320: 39.9 Upward customized deposit exceeds available float — section-level; queue E6.05,U6.03
- SRC139-S334: 39.23 Agent blocked with paid deposit PAYMENT_SUBMITTED — section-level; queue E4.06,E6.06
- SRC139-S337: 39.26 PSP callback 2xx means receipt only — section-level; queue E5.04,E6.07,E17.03
- SRC139-S341: 40.1 Credit-before-debit value creation — section-level; queue E6.04,E3.04
- SRC139-S346: 40.6 Deposit reassignment — section-level; queue E6.02
- SRC139-S349: 40.9 Customized Deposit abuse — section-level; queue E6.05,E13.01,E14.01
- SRC139-S353: 40.13 Payment-account switching race — section-level; queue E4.05,E6.02,E16.03
- SRC139-S354: 40.14 External reference reuse — section-level; queue E3.02,E6.03,E7.06,E8.02
- SRC139-S363: 43. Definition of Done — Financial Transaction — section-level; queue E6.08,E7.10,E8.09,E16.03
- SRC139-S366: 46. Financial Invariants — section-level; queue E3.02,E3.03,E3.04,E3.06,E3.07,E6.08,E7.10,E8.09,E16.03
- SRC139-S367: 46.1 Ledger — section-level; queue E3.01,E3.02,E6.08,E7.10,E8.09
- SRC139-S370: 46.4 Financial finality — section-level; queue E6.08,E7.10,E8.09,E15.01
- SRC139-S371: 46.5 V4 Additional Financial / State Invariants — section-level; queue E3.06,E3.07,E4.06,E5.02,E6.08,E7.10,E16.03
- SRC139-S382: 49.3 Deposit routing is permanent — section-level; queue E6.02,U9.02
- SRC139-S387: 49.8 Deposit transaction ID — section-level; queue E6.03,U9.03
- SRC139-S411: 49.32 PSP Acknowledgement Semantics — section-level; queue E5.04,E6.07,E17.03

## domains/07

[Full source guide](../../reference/source-guides/domains-07.md)

- SRC045-S001: Document preamble and metadata — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S002: DOMAINS 07 — DEPOSITS — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S003: Full engineering design of the player deposit lifecycle — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S004: 1. Purpose — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S005: 2. Scope / Non-goals — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S006: 3. Definitions — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S007: 4. State machine (normative) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S008: 5. Transition catalog — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S009: 5.1 `→ CREATED` — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S010: 5.2 `CREATED → AGENT_ASSIGNED (→ AWAITING_PAYMENT)` — Flow 1 — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S011: 5.3 `AWAITING_PAYMENT → EXPIRED` — expiry worker — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S012: 5.4 `AWAITING_PAYMENT → PAYMENT_SUBMITTED` — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S013: 5.5 `PAYMENT_SUBMITTED → PROVIDER_CREDIT_PENDING → …` — confirmation (Flows 2–4) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S014: 5.6 `PAYMENT_SUBMITTED → PAYMENT_NOT_FOUND` — Flow 6 — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S015: 6. PSP-callback-mode deposits (capability-gated variant) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S016: 7. Resolve-on-behalf (staff) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S017: 8. Cross-cutting rules — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S018: 9. Authorization — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S019: 10. Errors — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S020: 11. Concurrency & idempotency — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S021: 12. Audit & observability — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S022: 13. Edge cases (spec-anchored) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S023: 14. Failure modes — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S024: 15. Tests — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S025: 16. Acceptance criteria — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S026: 17. Open decisions — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S027: 18. Dependencies — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S028: 19. Implementation notes — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S029: Addendum (audit P1-004/DEC-006) — FAILED_PROVIDER reachability and disposition — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02

## domains/08

[Full source guide](../../reference/source-guides/domains-08.md)

- SRC046-S001: Document preamble and metadata — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S002: DOMAINS 08 — CUSTOMIZED DEPOSITS — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S003: Confirming a different amount than requested: downward and upward semantics — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S004: 1. Purpose — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S005: 2. Scope / Non-goals — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S006: 3. Definitions — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S007: 4. Rules (normative) — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S008: 5. Player experience — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S009: 6. Limits & eligibility interactions — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S010: 7. Fraud surface (signal set owned here; computation in `domains/15`) — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S011: 8. Reporting & KPI treatment (normative) — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S012: 9. Authorization / Errors / Concurrency — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S013: 10. Audit & observability — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S014: 11. Edge cases — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S015: 12. Tests — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S016: 13. Acceptance criteria — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S017: 14. Open decisions — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S018: 15. Dependencies / implementation notes — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03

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

## domains/25

[Full source guide](../../reference/source-guides/domains-25.md)

- SRC063-S001: Document preamble and metadata — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S002: DOMAINS 25 — PROVIDER-INITIATED REVERSALS AND HOLD REVOCATIONS — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S003: When the provider undoes something we already treated as final: credited deposits reversed, withdrawal holds revoked — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S004: 1. Purpose — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S005: 2. Scope / Non-goals — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S006: 3. Capabilities and inbox event classes — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S007: 4. Deposits (routed and manual) — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S008: 4.1 The deposit stays terminal — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S009: 4.2 On event — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S010: 4.3 Resolution (staff, dual-controlled) — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S011: 4.4 Loss ownership — `OPEN BUSINESS DECISION (DEC-020)` — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S012: 4.5 Reporting and fraud — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S013: 5. Withdrawals — hold revoked by the provider — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S014: 6. Concurrency & idempotency — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S015: 7. Adversarial — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S016: 8. Tests / acceptance criteria — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S017: 9. Open decisions — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S018: 10. Dependencies — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S003: Normative money-mutation architecture for all modules — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S004: 1. Purpose — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S005: 2. Scope — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S006: 3. Non-goals — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S011: THE 25 FLOWS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S012: Flow 1 — Deposit routing (assignment + routing exposure) — section-level; queue E6.02,E10.03
- SRC020-S013: Flow 2 — Exact deposit confirm — section-level; queue E6.04,E6.06
- SRC020-S014: Flow 3 — Downward customized deposit — section-level; queue E6.05,E6.06
- SRC020-S015: Flow 4 — Upward customized deposit — section-level; queue E6.05,E6.06,E3.08
- SRC020-S017: Flow 6 — Payment Not Found — section-level; queue E6.04,E6.06
- SRC020-S032: Flow 21 — REVERSAL (immediate, balance-sufficient) — section-level; queue E3.06,E6.07,E8.02
- SRC020-S036: 30. Cross-cutting guard tables — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S037: 30.1 CAS predicates (complete set used above) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S039: 30.3 Crash-point matrix (generalized) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02

## database/04

[Full source guide](../../reference/source-guides/database-04.md)

- SRC031-S001: Document preamble and metadata — document-level fallback; queue E6.01,E6.05
- SRC031-S002: DATABASE 04 — DEPOSIT SCHEMA — document-level fallback; queue E6.01,E6.05
- SRC031-S003: Deposit table group: full column semantics, satellites, query paths, and worker scans — document-level fallback; queue E6.01,E6.05
- SRC031-S004: 1. Purpose — document-level fallback; queue E6.01,E6.05
- SRC031-S005: 2. Scope / Non-goals — document-level fallback; queue E6.01,E6.05
- SRC031-S006: 3. `deposit_requests` — column semantics and write timeline — document-level fallback; queue E6.01,E6.05
- SRC031-S007: 3.1 Status × satellite existence map — document-level fallback; queue E6.01,E6.05
- SRC031-S008: 4. Satellites — document-level fallback; queue E6.01,E6.05
- SRC031-S009: 4.1 `deposit_assignments` — document-level fallback; queue E6.01,E6.05
- SRC031-S010: 4.2 `deposit_payment_account_snapshots` — document-level fallback; queue E6.01,E6.05
- SRC031-S011: 4.3 `deposit_payment_submissions` — document-level fallback; queue E6.01,E6.05
- SRC031-S012: 4.4 `deposit_customization_metadata` — document-level fallback; queue E6.01,E6.05
- SRC031-S013: 5. `manual_deposits` — column semantics — document-level fallback; queue E6.01,E6.05
- SRC031-S014: 6. Query paths and their indexes — document-level fallback; queue E6.01,E6.05
- SRC031-S015: 7. Authorization — document-level fallback; queue E6.01,E6.05
- SRC031-S016: 8. Concurrency — document-level fallback; queue E6.01,E6.05
- SRC031-S017: 9. Audit & events — document-level fallback; queue E6.01,E6.05
- SRC031-S018: 10. Retention & partitioning — document-level fallback; queue E6.01,E6.05
- SRC031-S019: 11. Edge cases / failure modes — document-level fallback; queue E6.01,E6.05
- SRC031-S020: 12. Tests / acceptance criteria — document-level fallback; queue E6.01,E6.05
- SRC031-S021: 13. Open decisions — document-level fallback; queue E6.01,E6.05
- SRC031-S022: 14. Dependencies / implementation notes — document-level fallback; queue E6.01,E6.05
- SRC031-S023: Addendum (CHG-0005) — columns added by release 1.5.0 — document-level fallback; queue E6.01,E6.05
- SRC031-S024: Release 2.0 consumption and canonical reporting — document-level fallback; queue E6.01,E6.05

## api/04

[Full source guide](../../reference/source-guides/api-04.md)

- SRC010-S001: Document preamble and metadata — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S002: API 04 — AGENT PORTAL API — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S003: The `agent` surface: everything the portal calls — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S004: 1. Purpose — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S005: 2. Reads — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S006: 3. Mutations (command bindings; all carry mandatory idempotency keys where flagged in `api/08 §3`) — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S008: 5. Cross-cutting — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S009: 6. Tests / acceptance criteria — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S010: 7. Dependencies — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04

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

## api/06

[Full source guide](../../reference/source-guides/api-06.md)

- SRC012-S001: Document preamble and metadata — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S002: API 06 — IFRAME API — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S003: The session-token surface: everything the checkout iframe calls — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S004: 1. Purpose — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S005: 2. Authentication — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S006: 3. Endpoint catalog — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S007: 4. Projection rules (restated binding) — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S008: 5. Errors — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S009: 6. Tests / acceptance criteria — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S010: 7. Dependencies — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03

## qa/04

[Full source guide](../../reference/source-guides/qa-04.md)

- SRC114-S001: Document preamble and metadata — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S002: QA 04 — STATE MACHINE TESTS — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S003: Exhaustive transition coverage: every legal path proven, every illegal path rejected — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S004: 1. Method (normative) — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S005: 2. Per-machine additions — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S006: 3. Cross-machine coupling tests — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S007: 4. Acceptance criteria — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S008: 5. Dependencies — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S009: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01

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

## qa/06

[Full source guide](../../reference/source-guides/qa-06.md)

- SRC116-S001: Document preamble and metadata — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S002: QA 06 — CONCURRENCY / RACE TESTS — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S003: The named-race inventory, the harness, and crash-window recovery proof — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S004: 1. Harness design — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S005: 2. Named-race inventory (complete — every race the library names) — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S006: 3. Crash-window recovery testing — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S007: 4. Standards & gating — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S008: 5. Acceptance criteria — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S009: 6. Dependencies — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S010: 7. New release races (CHG-0007) — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S011: 8. Capture-scope and availability regression cases (CHG-0008; RW-001) — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03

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
- SRC029-S023: 5.5 `deposit_requests` — section-level; queue E6.01,E6.07
- SRC029-S038: 5.20 Durable player and on-behalf cap consumption (owner domains/24) — section-level; queue E3.08,E6.02,E6.06,E7.01,E7.05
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

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S014: E6 — Deposits — section-level; queue E6.01,E6.02,E6.03,E6.04,E6.05,E6.06,E6.07,E6.08
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

## database/03

[Full source guide](../../reference/source-guides/database-03.md)

- SRC030-S001: Document preamble and metadata — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S002: DATABASE 03 — FINANCIAL LEDGER SCHEMA — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S003: Physical design of the money core: float accounts, ledger, exposures, holds, PendingReversals, external-reference registry — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S004: 1. Purpose — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S005: 2. Scope / Non-goals — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S006: 3. `agent_float_accounts` — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S007: 4. `agent_float_ledger_entries` — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S008: 4.1 Immutability enforcement — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S009: 5. `routing_exposures` and `float_holds` — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S010: 6. `pending_reversals` — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S011: 7. `external_transaction_refs` (unified registry) — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S012: 8. Concurrency posture summary — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S013: 9. Observability — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S014: 10. Tests / acceptance criteria — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S015: 11. Open decisions — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S016: 12. Dependencies / implementation notes — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S017: 12A. External-reference registry outcome transitions (MR-017) — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S018: Addendum (CHG-0005) — `operation_reference` consumers added by release 1.5.0 — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S019: 12B. Transfer and debt integrity extensions (CHG-0007) — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05

## domains/12

[Full source guide](../../reference/source-guides/domains-12.md)

- SRC050-S001: Document preamble and metadata — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S002: DOMAINS 12 — ROUTING — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S003: Candidate eligibility and weighted selection for deposits and withdrawals — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S004: 1. Purpose — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S005: 2. Architecture (normative separation) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S006: 3. Deposit eligibility (hard gates; all must hold at Stage 2) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S007: 4. Withdrawal eligibility (hard gates) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S008: 5. Weighted selection (policy layer) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S009: 6. Race handling (normative) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S010: 7. Exhaustion & no-candidate outcomes — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S011: 8. Authorization / Errors — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S012: 9. Observability — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S013: 10. Edge cases — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S014: 11. Tests / acceptance criteria — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S015: 12. Dependencies / implementation notes — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03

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

## qa/08

[Full source guide](../../reference/source-guides/qa-08.md)

- SRC118-S001: Document preamble and metadata — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S002: QA 08 — PROVIDER CONTRACT TESTS — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S003: The adapter certification suite: proving declared capabilities against real sandbox behavior — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S004: 1. Method — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S005: 2. Certification battery (`domains/19 §9` executable) — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S006: 3. Conflict & recovery scenarios — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S007: 4. Paydrom rule (normative) — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S008: 5. Acceptance criteria — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S009: 6. Dependencies — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S010: 7. Reconciliation v2 contract fixtures (CHG-0007) — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S011: 8. Closure, mutation and consumer scenarios — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S012: 9. Required evidence and acceptance — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03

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

## api/07

[Full source guide](../../reference/source-guides/api-07.md)

- SRC013-S001: Document preamble and metadata — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S002: API 07 — WEBHOOKS & CALLBACKS — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S003: Inbound provider/PSP callbacks and outbound tenant webhooks: security, dedup, ack semantics, delivery — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S004: 1. Purpose — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S005: 2. Inbound callbacks — pipeline (normative) — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S006: 3. Ordering & out-of-order events — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S007: 4. Idempotent effect chain — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S008: 5. Ack semantics policy (normative) — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S009: 6. Duplicate/replay handling summary — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S010: 7. Outbound tenant webhooks — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S011: 8. Errors & observability — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S012: 9. Tests / acceptance criteria — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S013: 10. Dependencies / implementation notes — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S014: Addendum (audit P1-005/INV-020/DEC-012) — callback content validation — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S015: 12. Versioned statement notices (CHG-0007) — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02

## qa/10

[Full source guide](../../reference/source-guides/qa-10.md)

- SRC120-S001: Document preamble and metadata — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S002: QA 10 — FRONTEND E2E TESTS — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S003: Golden journeys across the full stack: player → agent → provider, with realtime and resume — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S004: 1. Method — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S005: 2. Golden journeys (the release-gating set) — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S006: 3. Accessibility E2E (keyboard-only) — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S007: 4. Standards — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S008: 5. Acceptance criteria — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S009: 6. Dependencies — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S010: Addendum (CHG-0005) — release 1.5.0 journeys — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S011: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05

## implementation/05

[Full source guide](../../reference/source-guides/implementation-05.md)

- SRC084-S001: Document preamble and metadata — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S002: IMPLEMENTATION 05 — DEFINITION OF DONE — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S003: Per-artifact-type completion bars; nothing ships on "works on my machine" — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S004: 1. Purpose — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S005: 2. Universal baseline (applies to every type below) — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S006: 3. Backend feature DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S007: 4. Financial feature DoD (superset of §3) — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S008: 5. Database migration DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S009: 6. API endpoint DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S010: 7. Provider adapter DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S011: 8. Queue job / worker DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S012: 9. Realtime event DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S013: 10. Report DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S014: 11. Fraud rule DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S015: 12. Security feature DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S016: 13. Frontend feature DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S017: 14. Acceptance criteria for this document — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S018: 15. Open decisions — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S019: 16. Dependencies / implementation notes — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S020: 17. Release-2.0 feature completion bars (CHG-0007) — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S021: 18. Review-follow-up evidence (CHG-0008) — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05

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
