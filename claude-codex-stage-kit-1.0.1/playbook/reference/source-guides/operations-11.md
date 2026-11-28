# Source guide — operations/11

Baseline version: **1.0.0**. Classification: **OPERATIONAL**.

Unmodified source: [docs-engineering/operations/11-SECURITY-INCIDENT-RUNBOOK.md](../baseline-2.1.0/docs-engineering/operations/11-SECURITY-INCIDENT-RUNBOOK.md). SHA-256: `19c5e0add123a94957728c62081764f7d4f3b9552696bf467e6765f44661c973`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E15.04](../../engineering/E15/E15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC110-S001: Document preamble and metadata](#src110-s001)
- [SRC110-S002: OPERATIONS 11 — SECURITY INCIDENT RUNBOOK](#src110-s002)
- [SRC110-S003: Operational execution of the IR framework: containment levers, forensics, comms](#src110-s003)

<a id="src110-s001"></a>

## SRC110-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: operations/11
doc_version: 1.0.0
status: OPERATIONAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src110-s002"></a>

## SRC110-S002 — OPERATIONS 11 — SECURITY INCIDENT RUNBOOK

Original source lines 9–9. Mapping: document-level fallback. Review queue: E15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# OPERATIONS 11 — SECURITY INCIDENT RUNBOOK

---

<a id="src110-s003"></a>

## SRC110-S003 — Operational execution of the IR framework: containment levers, forensics, comms

Original source lines 10–41. Mapping: document-level fallback. Review queue: E15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Operational execution of the IR framework: containment levers, forensics, comms

**Classification:** Operational (binding). The hands-on companion to the `security/11` framework.
**Source:** `security/11` (all), `domains/23` (controls), `security/09` (revocation), `domains/21 §6` (forensics), `security/04` (isolation incidents).

---

**Entry:** an S-event pattern, fraud escalation, external report, or reconciliation M1/M2 with a security cause. Assign IC + SEV (`security/11 §1`) immediately.

**Containment lever menu (config-first, `security/11 §2` — prefer these over code deploys):**
- **Emergency controls** (`domains/23`) — entry-gate the affected scope; in-flight continues safely.
- **Credential revocation/rotation** (`security/09`) — hard-cut for compromise (skip dual-window).
- **Session/agent lifecycle** — revoke sessions, RISK_FROZEN/BLOCK an agent, suspend a tenant.
- **Feature flags / capability tightening** — disable a feature or downgrade a provider capability.
- **Throttle tightening** — abuse-wave relief.
Pick the *narrowest* lever that contains; document each activation.

**By incident class (→ detailed runbook):** compromised credential → RB-H; suspicious staff → RB-G; cross-tenant/isolation → RB-I; value-integrity with security cause → RB-A + this; provider-side compromise → `operations/05` + credential path; supply-chain → deploy freeze + `infrastructure/11` + dependency remediation.

**Forensics (the primary tool):** correlation-pull (`domains/21 §6`) reconstructs the incident's full cross-component story from immutable audit; ProviderOperation journal + inbox give external-interaction truth; SaaSContext execution log for cross-tenant access review; **preserve everything** — no incident-window data cleanup until the review closes; the append-only guarantees mean the evidence survives (and can't be tampered by the actor).

**Financial-incident discipline (absolute):** no manual ledger edits, ever; suspected value damage → contain (freeze affected accounts) + reconcile, correct forward with typed compensating entries after facts settle (`security/11 §3`); a live double-payout vector → emergency-control the scope while investigating, don't chase individual transactions.

**Communications (`security/11 §4`):** internal severity channel + stakeholder ladder; tenant notification per SEV/contract (SEV1 touching their data/money = prompt); regulatory/breach notification legal-owned (the audit trail + crypto-erasure records are the support evidence); players only through tenants; never leak incident detail into player-facing states (the generic states already hold).

**Recovery:** eradicate root cause → if data recovery involved, the `operations/06` / `infrastructure/09 §3` decision rules → reopen only after reconciliation clean → deactivate containment levers narrowest-last.

**Verification:** the incident's class of reconciliation suite clean; the exploited path has a new regression test (`security/10 §5` findings→tests — before the incident closes); containment levers fully deactivated; residual register updated if a new residual emerged.

**Escalation:** SEV drives the ladder; external engagement (forensics/legal/provider) per `security/11`; SEV1 blameless PIR mandatory.

**PIR:** blameless; timeline from correlation-pull; every finding → test + doc/runbook update; a genuinely novel actor/vector updates `security/02` and this menu.
