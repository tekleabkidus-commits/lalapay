---
doc_id: operations/05
doc_version: 1.0.0
status: OPERATIONAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# OPERATIONS 05 — PROVIDER OUTAGE RUNBOOK
## A betting provider / PSP is down, degraded, or answering ambiguously

**Classification:** Operational. Template per `operations/04`.
**Source:** `domains/19 §6`, Spec §26.6–26.7, §16.14, §39.8/§39.17; `qa/12` provider rows.

---

**Symptoms:** timeout/AMBIGUOUS rates climbing per integration; circuit transitions; callback silence; hold/credit latency; RECOVERY_PENDING accumulation. **Alerts:** circuit-open P2, contradiction P1, financial-recovery age, callback-lag.

**Impact:** new sessions may be blocked (circuit); in-flight deposits at PROVIDER_CREDIT_PENDING and withdrawals at HOLD_PENDING/PROVIDER_CONFIRM/RELEASE park safely; **no money is lost by design** — the exposure is dwell time and player experience.

**Immediate containment:**
1. Confirm circuit state per operation class — breakers should have opened (`domains/19 §6.4`); if flapping, pin OPEN via emergency control on the integration scope (`domains/23`) so entry stops cleanly.
2. Verify the parking states are accumulating *correctly* (holds intact, no FAILED misclassifications — spot-check ProviderOperation rows for timeout→AMBIGUOUS discipline).
3. Tenant comms: Health banner + player-facing states already honest (generic pending); no ad-hoc player messaging.

**Diagnostics:** scope (one op class vs all; one tenant's integration vs provider-wide across tenants — SaaS heatmap); provider status channels; our egress health (rule out our side via another integration's baseline); callback ingress (signature failures vs silence distinguishes their-outage from key-drift).

**Safe actions:** let recovery machinery run (status lookups on their recovery, honoring visibility class); batch status-lookups once provider recovers (rate-ceiling aware); half-open probes via lookups only; extend financial-recovery pool patience (tunable age thresholds) rather than forcing outcomes.

**Forbidden:** blind same-key resends where idempotency is NONE; marking anything FAILED on timeout evidence; cancelling PAYOUT_CLAIMED+ rows to "clear backlog" (structurally blocked anyway); releasing player holds without proven release finality; disabling signature verification to accept "probably real" callbacks.

**Recovery:** provider healthy → close half-open via successful lookups → resume circuits → recovery workers drain AMBIGUOUS backlog oldest-first → deactivate any pinned controls → monitor drain curve.

**Verification:** provider-coupling + both conservation suites clean (`operations/03`); RECOVERY_PENDING age curve to baseline; contradiction count zero; spot-audit a drained sample end-to-end.

**Escalation:** provider technical contact ladder; SEV2 (contained) → SEV1 if contradiction cases appear or the outage exposes a misdeclared capability (then also: capability tightening via `api/03 §2`, certification re-run `qa/08` before re-enablement).

**PIR:** dwell-time analysis; threshold/ladder tuning; any quirk → `qa/08` regression fixture.
