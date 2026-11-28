# Source guide — security/09

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md](../baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md). SHA-256: `cfdc47ffca1d828732283db5a1c4c5b01ca9467d606d3dea537ac62c8d934f33`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.03](../../engineering/E00/E0.03/README.md), [E2.01](../../engineering/E02/E2.01/README.md), [E2.04](../../engineering/E02/E2.04/README.md), [E2.07](../../engineering/E02/E2.07/README.md), [E4.04](../../engineering/E04/E4.04/README.md), [E5.01](../../engineering/E05/E5.01/README.md), [E5.04](../../engineering/E05/E5.04/README.md), [E11.05](../../engineering/E11/E11.05/README.md), [E16.02](../../engineering/E16/E16.02/README.md), [E17.04](../../engineering/E17/E17.04/README.md), [U5.01](../../ui/U05/U5.01/README.md), [U5.02](../../ui/U05/U5.02/README.md), [U5.03](../../ui/U05/U5.03/README.md), [U5.04](../../ui/U05/U5.04/README.md), [U11.04](../../ui/U11/U11.04/README.md), [U16.03](../../ui/U16/U16.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC131-S001: Document preamble and metadata](#src131-s001)
- [SRC131-S002: SECURITY 09 — SECRETS & KEY MANAGEMENT](#src131-s002)
- [SRC131-S003: The C4 tier: secret inventory, KMS model, rotation, and access](#src131-s003)
- [SRC131-S004: 1. The refs-only axiom (normative)](#src131-s004)
- [SRC131-S005: 2. Secret inventory (normative registry)](#src131-s005)
- [SRC131-S006: 3. Access model](#src131-s006)
- [SRC131-S007: 4. Rotation discipline](#src131-s007)
- [SRC131-S008: 5. Tests / acceptance criteria](#src131-s008)
- [SRC131-S009: 6. Dependencies](#src131-s009)

<a id="src131-s001"></a>

## SRC131-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/09
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src131-s002"></a>

## SRC131-S002 — SECURITY 09 — SECRETS & KEY MANAGEMENT

Original source lines 9–9. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 09 — SECRETS & KEY MANAGEMENT

---

<a id="src131-s003"></a>

## SRC131-S003 — The C4 tier: secret inventory, KMS model, rotation, and access

Original source lines 10–16. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The C4 tier: secret inventory, KMS model, rotation, and access

**Classification:** NORMATIVE. Owns all C4 handling (`security/08 §1`). Platform store specifics: V7 register (`infrastructure/01 §3` — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION`).
**Source requirements:** Spec §37.3; `database/02 §6` (refs-only rule), `api/07 §9` (dual-secret), `domains/16 §3/§7`.

---


---

<a id="src131-s004"></a>

## SRC131-S004 — 1. The refs-only axiom (normative)

Original source lines 17–20. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. The refs-only axiom (normative)

No secret material in PostgreSQL, code, config files, logs, or client bundles — ever. Databases and configs hold **references** into the secret store/KMS; the application resolves at use time through one `SecretResolver` (single audited access path; direct store SDK calls elsewhere are lint-banned). DB-dump scans and repo secret-scans enforce continuously (`security/12`).


---

<a id="src131-s005"></a>

## SRC131-S005 — 2. Secret inventory (normative registry)

Original source lines 21–35. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Secret inventory (normative registry)

| Secret | Consumer | Rotation cadence / mechanism |
|---|---|---|
| Provider API credentials (per integration) | adapters | per contract / on-event; dual-window where provider supports; cache-miss-by-design note (`api/08 §7`) |
| Callback signing secrets (inbound) | `api/07 §2` | dual-secret overlap native (`api/07 §9`) |
| Outbound webhook secrets (per endpoint) | `api/07 §7` | dual-window; tenant-coordinated |
| Telegram bot tokens (per tenant) | `domains/16` | on-event; token-version client invalidation (`domains/16 §9`) |
| PII vault data keys (per tenant/class) | `security/08 §2` | key hierarchy: KMS master wraps data keys; rotation = rewrap; erasure = destroy (crypto-erasure lever) |
| App keys (session/encryption) | framework | platform-standard rotation with session-impact runbook |
| Internal ops tokens (V8 fallback) | `infrastructure/03 §5` | short-lived by construction |
| Observability/export credentials | V10 path | provider-standard |

Registry rule: a secret class not in this table cannot be provisioned (the store's namespace policy mirrors the table).


---

<a id="src131-s006"></a>

## SRC131-S006 — 3. Access model

Original source lines 36–39. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Access model

Per-environment stores (no cross-environment read — `infrastructure/02 §1` binding); application roles read only their namespace; humans access via break-glass procedure only (dual-person, time-boxed, fully audited — no routine human secret reads); CI receives scoped short-lived injection for the scans/deploys that need it; the `SecretResolver` logs access metadata (never values) into the audit stream.


---

<a id="src131-s007"></a>

## SRC131-S007 — 4. Rotation discipline

Original source lines 40–43. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Rotation discipline

Every §2 row has a runbook (`operations/11` credential-compromise + routine variants); rotations are drilled: the per-release-train config re-provision drill (`infrastructure/09 §4`) includes one rotation exercise on a rotating schedule through the inventory; compromise-triggered rotation follows the incident path with revocation-latency measurement.


---

<a id="src131-s008"></a>

## SRC131-S008 — 5. Tests / acceptance criteria

Original source lines 44–47. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Tests / acceptance criteria

Resolver single-path lint; namespace-policy tests (wrong-namespace reads fail); DB-dump/repo/log scans (zero findings gate); dual-window overlap suites (callback + webhook — reusing `api/07 §9` tests); vault key rewrap + erasure drills (`security/08 §5`); break-glass audit-emission test. Acceptance: V7 dispositioned; inventory↔store-namespace parity check; every row's rotation drilled at least annually.


---

<a id="src131-s009"></a>

## SRC131-S009 — 6. Dependencies

Original source lines 48–50. Mapping: document-level fallback. Review queue: E0.03, E2.01, E2.04, E2.07, E4.04, E5.01, E5.04, E11.05, E16.02, E17.04, U5.01, U5.02, U5.03, U5.04, U11.04, U16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dependencies

`infrastructure/01/02/09`, `api/07/08`, `security/08/12`, `domains/16/19`, `operations/11`.
