# Source guide — security/11

Baseline version: **1.0.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/11-INCIDENT-RESPONSE.md](../baseline-2.1.0/docs-engineering/security/11-INCIDENT-RESPONSE.md). SHA-256: `56479659cb6a140ea783e58ecfa92a39bc72c9115ebbb1613e636c58f39c2a5b`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E15.04](../../engineering/E15/E15.04/README.md), [E16.05](../../engineering/E16/E16.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC133-S001: Document preamble and metadata](#src133-s001)
- [SRC133-S002: SECURITY 11 — INCIDENT RESPONSE](#src133-s002)
- [SRC133-S003: Severity model, response phases, financial-incident specifics, and forensics](#src133-s003)
- [SRC133-S004: 1. Severity model](#src133-s004)
- [SRC133-S005: 2. Phases (normative)](#src133-s005)
- [SRC133-S006: 3. Financial-incident specifics (normative)](#src133-s006)
- [SRC133-S007: 4. Communications](#src133-s007)
- [SRC133-S008: 5. Forensics](#src133-s008)
- [SRC133-S009: 6. Preparedness](#src133-s009)
- [SRC133-S010: 7. Acceptance criteria](#src133-s010)
- [SRC133-S011: 8. Dependencies](#src133-s011)

<a id="src133-s001"></a>

## SRC133-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/11
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---


---

<a id="src133-s002"></a>

## SRC133-S002 — SECURITY 11 — INCIDENT RESPONSE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 11 — INCIDENT RESPONSE

---

<a id="src133-s003"></a>

## SRC133-S003 — Severity model, response phases, financial-incident specifics, and forensics

Original source lines 11–17. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Severity model, response phases, financial-incident specifics, and forensics

**Classification:** NORMATIVE for the IR framework; operational runbooks live in `/operations` (this document is the framework they plug into). Security-incident runbook: `operations/11`.
**Source requirements:** Spec §36 (health), §35 (audit forensics); `domains/21 §6`, `domains/23`, `infrastructure/09`.

---


---

<a id="src133-s004"></a>

## SRC133-S004 — 1. Severity model

Original source lines 18–29. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Severity model

```text
SEV1  active money-integrity threat or platform-down (live double-payout vector,
      drift≠0 spreading, credential compromise in use, tenant-isolation breach)
SEV2  contained threat / degraded (single compromised credential revoked, provider
      breach bounded, partial outage)
SEV3  potential/limited (suspicious pattern under investigation, near-miss)
```

Mapping to alerts: SEV1 ⊇ the P1 pages (`infrastructure/08 §4`); every P1 runbook names its SEV.


---

<a id="src133-s005"></a>

## SRC133-S005 — 2. Phases (normative)

Original source lines 30–33. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Phases (normative)

**Detect** (alerts/fraud cases/reports/external) → **Triage** (SEV assignment, IC assignment) → **Contain** (the fast levers: emergency controls `domains/23`, credential revocation `security/09`, session/agent lifecycle, feature flags — *config-tunable containment preferred over code deploys*, `infrastructure/11 §5`) → **Eradicate** → **Recover** (with the `infrastructure/09 §3` decision rules if data recovery is involved — reconciliation before reopen, provider-truth-wins, no manual ledger edits) → **Post-incident review** (blameless; every SEV1/2 produces one; findings → tests `security/10 §5` + doc/runbook updates).


---

<a id="src133-s006"></a>

## SRC133-S006 — 3. Financial-incident specifics (normative)

Original source lines 34–37. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Financial-incident specifics (normative)

The instinct to "fix the numbers" is the danger: **no manual ledger edits during any incident** (append-only holds hardest under pressure, `database/03 §4.1`); corrections are typed compensating entries with case linkage after the facts are established (`domains/05 §6`); suspected drift → freeze-writes-to-affected-accounts runbook (`operations/04`) + reconciliation, not reactive adjustment; a live double-payout vector → emergency-control the affected scope (entry-gating, in-flight continues safely) while investigating; PendingReversal is the sanctioned tool for established over-credits, not ad-hoc deduction.


---

<a id="src133-s007"></a>

## SRC133-S007 — 4. Communications

Original source lines 38–41. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Communications

Internal: IC + severity channel + stakeholder ladder per SEV. Tenant-facing: affected-tenant notification obligations per SEV/contract (SEV1 involving their data/money = prompt notification); regulatory/breach-notification per jurisdiction (legal-owned; the audit trail + crypto-erasure records support it — `security/08`). Player-facing: only through tenants (no direct player relationship); status honesty via the generic states already in the flows (no incident detail leaks to players).


---

<a id="src133-s008"></a>

## SRC133-S008 — 5. Forensics

Original source lines 42–45. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Forensics

Correlation-pull (`domains/21 §6`) is the primary tool — one incident's full cross-component story from immutable audit; provider-operation journal + inbox give the external-interaction truth; the append-only guarantees mean the record survives the incident. Evidence preservation: audit/backup retention holds; no cleanup of incident-window data until review closes.


---

<a id="src133-s009"></a>

## SRC133-S009 — 6. Preparedness

Original source lines 46–49. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Preparedness

Per-SEV1-class runbooks exist (`operations/04–11`); annual table-top (two `security/02` scenarios end-to-end, `security/02 §4`); IC rotation + contact ladder maintained; the containment levers are tested (emergency-control drills `domains/23 §5`, revocation SLO `backend/08 §11`).


---

<a id="src133-s010"></a>

## SRC133-S010 — 7. Acceptance criteria

Original source lines 50–53. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Acceptance criteria

Every P1 → SEV → runbook chain resolves; blameless-PIR process defined with findings-to-tests wiring; the no-manual-ledger-edit rule is a stated IC constraint in every financial runbook; table-tops scheduled and executed.


---

<a id="src133-s011"></a>

## SRC133-S011 — 8. Dependencies

Original source lines 54–56. Mapping: document-level fallback. Review queue: E15.04, E16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies

`operations/04–11`, `domains/05/21/23`, `database/03`, `infrastructure/08/09/11`, `security/08/09/10`, `backend/08`.
