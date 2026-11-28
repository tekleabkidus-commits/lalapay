---
doc_id: security/09
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# SECURITY 09 — SECRETS & KEY MANAGEMENT
## The C4 tier: secret inventory, KMS model, rotation, and access

**Classification:** NORMATIVE. Owns all C4 handling (`security/08 §1`). Platform store specifics: V7 register (`infrastructure/01 §3` — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION`).
**Source requirements:** Spec §37.3; `database/02 §6` (refs-only rule), `api/07 §9` (dual-secret), `domains/16 §3/§7`.

---

## 1. The refs-only axiom (normative)

No secret material in PostgreSQL, code, config files, logs, or client bundles — ever. Databases and configs hold **references** into the secret store/KMS; the application resolves at use time through one `SecretResolver` (single audited access path; direct store SDK calls elsewhere are lint-banned). DB-dump scans and repo secret-scans enforce continuously (`security/12`).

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

## 3. Access model

Per-environment stores (no cross-environment read — `infrastructure/02 §1` binding); application roles read only their namespace; humans access via break-glass procedure only (dual-person, time-boxed, fully audited — no routine human secret reads); CI receives scoped short-lived injection for the scans/deploys that need it; the `SecretResolver` logs access metadata (never values) into the audit stream.

## 4. Rotation discipline

Every §2 row has a runbook (`operations/11` credential-compromise + routine variants); rotations are drilled: the per-release-train config re-provision drill (`infrastructure/09 §4`) includes one rotation exercise on a rotating schedule through the inventory; compromise-triggered rotation follows the incident path with revocation-latency measurement.

## 5. Tests / acceptance criteria

Resolver single-path lint; namespace-policy tests (wrong-namespace reads fail); DB-dump/repo/log scans (zero findings gate); dual-window overlap suites (callback + webhook — reusing `api/07 §9` tests); vault key rewrap + erasure drills (`security/08 §5`); break-glass audit-emission test. Acceptance: V7 dispositioned; inventory↔store-namespace parity check; every row's rotation drilled at least annually.

## 6. Dependencies

`infrastructure/01/02/09`, `api/07/08`, `security/08/12`, `domains/16/19`, `operations/11`.
