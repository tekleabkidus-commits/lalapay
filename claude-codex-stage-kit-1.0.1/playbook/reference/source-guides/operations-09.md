# Source guide — operations/09

Baseline version: **1.5.0**. Classification: **OPERATIONAL**.

Unmodified source: [docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md](../baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md). SHA-256: `5d6b0420b8f453865fc3793f195a81f17979ff8d223413fa059e9137106db757`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E7.07](../../engineering/E07/E7.07/README.md), [E7.08](../../engineering/E07/E7.08/README.md), [E15.04](../../engineering/E15/E15.04/README.md), [U7.06](../../ui/U07/U7.06/README.md), [U15.05](../../ui/U15/U15.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC108-S001: Document preamble and metadata](#src108-s001)
- [SRC108-S002: OPERATIONS 09 — FROZEN WITHDRAWAL RUNBOOK](#src108-s002)
- [SRC108-S003: Handling FROZEN_FOR_REVIEW cases: evidence, the three exits, and the wrong-verdict guardrails](#src108-s003)
- [SRC108-S004: Addendum (R3-004) — live hold left after a failed re-confirm (Flow 24 Exit A)](#src108-s004)
- [SRC108-S005: Addendum (CHG-0005) — freeze cause `PROVIDER_HOLD_REVOKED`](#src108-s005)

<a id="src108-s001"></a>

## SRC108-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E7.07, E7.08, E15.04, U7.06, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: operations/09
doc_version: 1.5.0
status: OPERATIONAL
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.4.0
---


---

<a id="src108-s002"></a>

## SRC108-S002 — OPERATIONS 09 — FROZEN WITHDRAWAL RUNBOOK

Original source lines 10–10. Mapping: document-level fallback. Review queue: E7.07, E7.08, E15.04, U7.06, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# OPERATIONS 09 — FROZEN WITHDRAWAL RUNBOOK

---

<a id="src108-s003"></a>

## SRC108-S003 — Handling FROZEN_FOR_REVIEW cases: evidence, the three exits, and the wrong-verdict guardrails

Original source lines 11–44. Mapping: document-level fallback. Review queue: E7.07, E7.08, E15.04, U7.06, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Handling FROZEN_FOR_REVIEW cases: evidence, the three exits, and the wrong-verdict guardrails

**Classification:** Operational (binding on the staff who resolve frozen cases). The operational companion to `domains/10 §8`.
**Source:** `domains/10 §8` (all), `security/03 §6` (dual control), Spec §16.15, §49.24–49.25.

---

**When a case appears:** a PROCESSING withdrawal froze because its agent was blocked/risk-frozen mid-processing, or staff manually froze it. The player sees generic Processing; the provider hold is intact; nothing expires. **The question to answer with evidence: did the agent already send the money?**

**Alerts:** frozen-entry P2 → P1 at the configured age (`operations/02`). Aging is the pressure — but a wrong fast verdict is worse than a slow right one.

**Evidence standards (before any exit):** at least one of — agent's bank/mobile-money statement line matching the payout, player confirmation of receipt (with amount/timing), provider-side settlement evidence, corroborating transaction reference that survives the registry check. Attachments + written reasoning are mandatory and immutable. Inconclusive ⇒ **stay frozen and escalate** — there is no timeout-to-action.

**The three exits (each dual-controlled, MFA, `frontend/03 §4` / `api/05 §5`):**

1. **VERIFIED PAID** — evidence shows the agent paid. Enter the payout reference (staff-on-behalf). If the reference collides in the registry, the claim is suspect → do not proceed → fraud case. Outcome: completes to CONFIRMED, agent float credited at provider finality (if the agent is RISK_FROZEN, the credit feeds PendingReversal evaluation — expected).

2. **VERIFIED UNPAID → REDIRECT** — evidence shows no money sent, and reassignment is appropriate. Reassigns via the protected system reason; all prior assignees excluded; new agent's timer starts fresh. The *only* path from frozen into redirect.

3. **VERIFIED UNPAID → CANCEL** — evidence shows no money sent, and cancellation is the right resolution. Player funds released after proven provider release finality.

**Dual-control discipline:** initiator submits with evidence; a *different* holder of the exit permission reviews the exact payload (hash-matched) and approves — self-approval is structurally rejected, single-approver cannot execute. Both identities are permanent audit facts. The reviewer independently reads the evidence — approval is not a rubber stamp (the wrong-verdict blast is double-payment or unpaid-credit, `domains/10 §8.7`).

**Forbidden:** any fourth action; timeout-driven auto-resolution; single-actor resolution; proceeding on inconclusive evidence; emergency-cancelling a frozen case (allowlist-excluded — Spec §21); manual ledger edits.

**Wrong-verdict recovery:** a later-surfacing real payout reference colliding in the registry flags a wrong-UNPAID verdict and opens a fraud case identifying the approving staff (the retroactive detector). A wrong-PAID surfaces via provider-finality reconciliation vs claim; both route to `operations/04` RB-G + risk process (PendingReversal if over-credited).

**Verification:** case terminal via one of the three exits with complete evidence trail; withdrawal-conservation suite accounts for the outcome; no frozen case exceeds P1 age without active escalation.

**Escalation:** aged cases to tenant risk leadership; disputed-claim commercial posture is the open ODR (§50.1.2) — until decided, inconclusive stays frozen.

**PIR (per confirmed wrong verdict):** approver-pair pattern review; evidence-standard tightening; the case becomes a training scenario.



---

<a id="src108-s004"></a>

## SRC108-S004 — Addendum (R3-004) — live hold left after a failed re-confirm (Flow 24 Exit A)

Original source lines 45–49. Mapping: document-level fallback. Review queue: E7.07, E7.08, E15.04, U7.06, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (R3-004) — live hold left after a failed re-confirm (Flow 24 Exit A)

When Exit A posts the exception credit after a `LIVE_CONFIRM_REJECTED` re-confirm *definitively fails again*, the provider-side hold is deliberately left in place (releasing it would double-pay the player). Operator action: open a provider-side manual-finalization case with the partner's escalation contact (questionnaire §7.4); the withdrawal's hold remains tracked in the EXCEPTION-age gauge until the partner finalizes or the hold lapses; record the outcome on the case. Never release such a hold from our side.



---

<a id="src108-s005"></a>

## SRC108-S005 — Addendum (CHG-0005) — freeze cause `PROVIDER_HOLD_REVOKED`

Original source lines 50–52. Mapping: document-level fallback. Review queue: E7.07, E7.08, E15.04, U7.06, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (CHG-0005) — freeze cause `PROVIDER_HOLD_REVOKED`

A PROCESSING withdrawal frozen because the provider revoked the hold (`domains/25 §5`) is handled through the same three exits, with one certainty the evidence gathering must start from: **the provider hold no longer exists**. VERIFIED UNPAID → CANCEL needs no release call (the revocation event is the release-finality artifact; the conservation suite reads the event ref); VERIFIED UNPAID → REDIRECT is technically unchanged (`domains/10 §8.6` — three exits, no fourth) but **operationally wrong here**: there is no provider hold for a new agent to pay against, so the operator chooses CANCEL and the player creates a new request (Spec §16.2); VERIFIED PAID → the subsequent confirm fails definitively ⇒ Flow 24 with `hold_disposition = LAPSED_OR_NOT_FOUND` and the event as evidence (`backend/04 §29A`). Loss ownership for that Exit A credit: DEC-003 / DEC-020.
