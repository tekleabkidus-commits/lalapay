<!-- TOMBSTONE: archived 2026-08-26 by CHG-0005 (library release 1.5.0). This is domains/23 doc_version 1.1.0, superseded by docs-engineering/domains/23-EMERGENCY-CONTROLS.md 1.2.0 (agent/threshold/rail scopes). Retained per implementation/08 §4; not part of the live tree, excluded from docs-lint and the manifest. -->

# DOMAINS 23 — EMERGENCY CONTROLS
## Scoped pause switches: what they stop, what they must never touch, and their governance

**Classification:** NORMATIVE. Normative owner of emergency-control semantics and scope model. UI: `frontend/03` (tenant) / `frontend/04` (platform). Enforcement points: session creation (`domains/18 §8`), routing entry, feature gates.
**Source requirements:** Spec §21 (all), §26.6 (circuit interplay); `domains/10 §8.2` frozen exemption; `security/03 §3` permissions.

---

## 1. Purpose

Give operators fast, bounded brakes for incidents (provider compromise, fraud waves, rail outages) whose blast radius is knowable in advance — stopping *entry* into flows while the in-flight world resolves safely under its normal machinery.

## 2. Scope model (normative)

Dimensions (combinable): direction (deposits/withdrawals/both) × method(s) × integration(s) × tenant scope (tenant-wide) — plus platform scope (SaaS: provider-wide across tenants, platform-wide). Each activation: scope, reason (mandatory), activator, optional auto-expiry, status. Multiple concurrent activations compose (union of blocks).

## 3. Semantics (normative — the entry-gating rule)

An active control **blocks entry**: new checkout sessions in scope refused (`PROVIDER_UNAVAILABLE`/`SERVICE_UNAVAILABLE` class), new deposits/withdrawals uncreatable in scope, new routing suspended in scope (already-created requests park per their machines: deposits CREATED may go NO_AGENT under policy; withdrawals PLAYER_BALANCE_HELD hold per `domains/10 §6.2` window).
It **never mutates flight**: assigned/submitted/processing/claimed transactions continue their state machines; provider operations complete; recovery machinery runs; expiries run.
**Cancellation-type emergency policies** (where a tenant's configured incident policy includes mass-cancelling withdrawals) apply **only to `PLAYER_BALANCE_HELD` and `AGENT_ASSIGNED`**, through the normal cancel pipeline. **`PROCESSING` rows in scope are never cancelled — they transition to `FROZEN_FOR_REVIEW` with cause `EMERGENCY` (Flow 13)**, because PROCESSING is the money-in-flight window (`domains/10 §8.1`) and no system actor can supply the §16.16 unpaid attestation (audit P0-005/INV-017). Allowlist-excluded entirely: FROZEN_FOR_REVIEW (Spec §21 exemption, absolute — `domains/10 §8.2`), PAYOUT_CLAIMED+, CANCEL_PENDING/RELEASE_PENDING (already resolving), EXCEPTION_*. Server-enforced regardless of caller or UI (`api/05 §7` test; emergency fuzz includes PROCESSING).
Controls vs circuit breakers: breakers are automatic per-integration health responses (`domains/19 §6.4`); controls are human authority — both gate entry through the same gate points, and Health displays both distinctly.

## 4. Governance

Tenant: `emergency.activate/deactivate` (dangerous, MFA, reason, type-to-confirm on wide scopes — `frontend/09 §6` severe tier). Platform: `saas.emergency.platform`, widest scopes dual-approved (`api/03 §2`). Every change: audit + `emergency_control.changed` outbox → staff realtime + Health banner + affected-agent portal banners (scope-explaining copy). Deactivation restores entry immediately (routing resumes; parked withdrawals re-enter candidate windows if still live).

## 5. Observability / Tests

Active-control gauges + age (long-lived controls alarm — forgotten brakes), blocked-entry counters per scope, activation/deactivation audit trail. Tests: scope-composition matrix (union semantics); entry-vs-flight boundary per family (activate mid-flight fixtures — flight completes, entry blocked); the frozen/claimed exemption tests (mass-cancel policy fixture must skip them — server-side, UI-independent); expiry auto-deactivation; dual-approval on platform-wide; banner/notification fan-out. Acceptance: no code path lets any emergency mechanism transition FROZEN_FOR_REVIEW or PAYOUT_CLAIMED+ (fuzz + static audit — the A6 attack row's emergency leg, `security/05`).

## 6. Dependencies

`domains/10/18/19`, `api/03/05`, `security/03/05`, `frontend/03/04/09`, `operations/01` (incident coupling), `infrastructure/08` (Health).
