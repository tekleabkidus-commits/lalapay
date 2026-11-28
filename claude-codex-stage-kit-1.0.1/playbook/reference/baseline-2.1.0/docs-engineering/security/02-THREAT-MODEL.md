---
doc_id: security/02
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---

# SECURITY 02 — THREAT MODEL
## Actors × assets × controls: the platform's adversary catalog

**Classification:** NORMATIVE threat inventory (master prompt §33 actor list). Controls referenced by owner; attack-level financial detail: `security/05` (this document is the actor view; that one is the attack view — same territory, two indexes).
**Source requirements:** Spec §37A, §22, §40; master prompt §33.

---

## 1. Assets

A: agent float/ledger integrity · B: player funds (provider holds) · C: PII (players/agents/destinations) · D: credentials/secrets · E: tenant isolation · F: audit integrity · G: platform availability · H: configuration integrity (reasons/capabilities/boundaries).

## 2. Actor catalog (goal → primary paths → control stack)

**External attacker** — goals D,G,C: credential stuffing/session theft (`backend/08 §3–4`), API abuse (`security/06`), volumetric (`infrastructure/03 §4`), supply-chain entry (see below). No financial path without an identity — the boundary holds at authn.

**Malicious player** — A,B: fake references (registry, `database/03 §7`), amount/session tampering (`domains/18 §3`), duplicate submissions (idempotency+CAS), PNF disputes (staff-mediated posture). Attack rows A3, A15.

**Malicious agent** — A: false payout claims (A4), customization/manual abuse (S3–S6), synthetic presence (S13), account sharing (S12), cherry-picking (S10). Control stack: guards+registry+analytics+lifecycle direction.

**Compromised agent** — A,C: same paths at higher speed; mitigations: session revocation latency SLO (`backend/08 §4`), MFA on manual-deposit grants, velocity signals, RISK_FROZEN machinery.

**Malicious tenant staff** — A,H,C: ledger-op abuse (A10), on-behalf/frozen-verdict abuse (A11, S14, S17), config sabotage (reason actions — protected set caps blast), self-escalation (A12). Stack: dangerous/dual/MFA + boundary + analytics + append-only audit (F protects itself, `domains/21 §4`).

**Compromised tenant admin** — worst tenant-scope case: boundary caps what a tenant admin can ever grant (E,A blast bounded to that tenant); SaaS-held controls (protected reasons, capabilities, iframe origins) stay out of reach; detection: S15–S16, anomaly alerts, dual requirements on the worst actions.

**Malicious SaaS admin** — E,A,H platform-wide: WebAuthn-required realm, dual on widest platform actions, SaaSContext audit-everything (`backend/07 §8`), CODEOWNERS on cross-tenant code, impersonation banners+trails, quarterly SaaS-actor usage review. Residual acknowledged (`security/01 §5`).

**Compromised provider credential** — B,A: forged sessions/callbacks bounded by signature+window+inbox (`api/07`), intent uniqueness, capability gates, per-credential anomaly alerts + rotation runbook (`operations/11` hooks).

**Malicious provider callback** — B: A7 row verbatim (`security/05`).

**Supply-chain compromise** — everything: lockfiles+scans+no-CDN (`frontend/09 §8`), dependency gates (`security/12`), artifact provenance in CI, postinstall disabled; runtime egress limited to declared provider endpoints (SSRF posture, `security/06`).

**Insider (engineering/ops)** — A,F,D: production access controls (`security/09` §access), append-only grants (even `app_rw` can't touch ledger history), migration lint blocking financial-table mutations, internal-ops actions audited (`api/03 §3`), change review quorums.

**Infrastructure compromise** — platform-level: KMS separation (D survives app-host compromise for stored secrets), TLS everywhere, backup integrity + restore verification (`infrastructure/09 §3`), the DR decision rules preventing chaos-window ledger edits.

## 3. Cross-cutting observations (normative emphases)

1. The most probable damaging actor is **authorized staff misusing legitimate permissions** — hence the analytics density on S14–S17 and dual control on the unrecoverable actions.
2. Asset F (audit) is the meta-asset: every actor benefits from destroying it; its self-protection (`domains/21 §4`) is therefore constraint-grade, not policy-grade.
3. Asset E failures are bidirectional: the 17-surface inventory (`security/04`) is the completeness instrument.

## 4. Maintenance & acceptance

Reviewed per pentest cycle (`security/10`) and on any new actor class (new integration types, new staff roles); every actor row's control stack must resolve to owned controls (`security/01 §4` map) — dangling references are matrix defects. Acceptance: table-top exercise per year walks two actor scenarios end-to-end against runbooks.
