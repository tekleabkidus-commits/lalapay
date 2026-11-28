---
doc_id: security/11
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---

# SECURITY 11 — INCIDENT RESPONSE
## Severity model, response phases, financial-incident specifics, and forensics

**Classification:** NORMATIVE for the IR framework; operational runbooks live in `/operations` (this document is the framework they plug into). Security-incident runbook: `operations/11`.
**Source requirements:** Spec §36 (health), §35 (audit forensics); `domains/21 §6`, `domains/23`, `infrastructure/09`.

---

## 1. Severity model

```text
SEV1  active money-integrity threat or platform-down (live double-payout vector,
      drift≠0 spreading, credential compromise in use, tenant-isolation breach)
SEV2  contained threat / degraded (single compromised credential revoked, provider
      breach bounded, partial outage)
SEV3  potential/limited (suspicious pattern under investigation, near-miss)
```

Mapping to alerts: SEV1 ⊇ the P1 pages (`infrastructure/08 §4`); every P1 runbook names its SEV.

## 2. Phases (normative)

**Detect** (alerts/fraud cases/reports/external) → **Triage** (SEV assignment, IC assignment) → **Contain** (the fast levers: emergency controls `domains/23`, credential revocation `security/09`, session/agent lifecycle, feature flags — *config-tunable containment preferred over code deploys*, `infrastructure/11 §5`) → **Eradicate** → **Recover** (with the `infrastructure/09 §3` decision rules if data recovery is involved — reconciliation before reopen, provider-truth-wins, no manual ledger edits) → **Post-incident review** (blameless; every SEV1/2 produces one; findings → tests `security/10 §5` + doc/runbook updates).

## 3. Financial-incident specifics (normative)

The instinct to "fix the numbers" is the danger: **no manual ledger edits during any incident** (append-only holds hardest under pressure, `database/03 §4.1`); corrections are typed compensating entries with case linkage after the facts are established (`domains/05 §6`); suspected drift → freeze-writes-to-affected-accounts runbook (`operations/04`) + reconciliation, not reactive adjustment; a live double-payout vector → emergency-control the affected scope (entry-gating, in-flight continues safely) while investigating; PendingReversal is the sanctioned tool for established over-credits, not ad-hoc deduction.

## 4. Communications

Internal: IC + severity channel + stakeholder ladder per SEV. Tenant-facing: affected-tenant notification obligations per SEV/contract (SEV1 involving their data/money = prompt notification); regulatory/breach-notification per jurisdiction (legal-owned; the audit trail + crypto-erasure records support it — `security/08`). Player-facing: only through tenants (no direct player relationship); status honesty via the generic states already in the flows (no incident detail leaks to players).

## 5. Forensics

Correlation-pull (`domains/21 §6`) is the primary tool — one incident's full cross-component story from immutable audit; provider-operation journal + inbox give the external-interaction truth; the append-only guarantees mean the record survives the incident. Evidence preservation: audit/backup retention holds; no cleanup of incident-window data until review closes.

## 6. Preparedness

Per-SEV1-class runbooks exist (`operations/04–11`); annual table-top (two `security/02` scenarios end-to-end, `security/02 §4`); IC rotation + contact ladder maintained; the containment levers are tested (emergency-control drills `domains/23 §5`, revocation SLO `backend/08 §11`).

## 7. Acceptance criteria

Every P1 → SEV → runbook chain resolves; blameless-PIR process defined with findings-to-tests wiring; the no-manual-ledger-edit rule is a stated IC constraint in every financial runbook; table-tops scheduled and executed.

## 8. Dependencies

`operations/04–11`, `domains/05/21/23`, `database/03`, `infrastructure/08/09/11`, `security/08/09/10`, `backend/08`.
