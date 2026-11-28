---
doc_id: domains/12
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.3.0
---

# DOMAINS 12 — ROUTING
## Candidate eligibility and weighted selection for deposits and withdrawals

**Classification:** NORMATIVE. Normative owner of: the eligibility rule sets (hard gates), the selection model (weights and fairness), and race-handling policy. Commit mechanics: `backend/04` Flows 1 & 8. Presence input: `domains/13`. Rank input: `domains/14`. Lifecycle input: `domains/02 §3`.
**Source requirements:** Spec §17 (all incl. §17.3 corrected eligibility), §12.2–12.4, §12.12, §16.4, §16.10, §39.4, §39.19–39.20.

---

## 1. Purpose

Choose the right agent fast, fairly, and safely: eligibility is a **hard boolean gate re-verified under lock**; selection among eligible candidates is a **weighted policy** that can evolve without touching correctness.

## 2. Architecture (normative separation)

```text
Stage 1  CANDIDATE COMPUTATION (outside any transaction; Redis/read models)
         eligibility prefilter + weighted ordering → ranked candidate list
Stage 2  COMMIT ATTEMPT (per candidate, inside the flow's transaction)
         re-verify FULL eligibility under lock → write binding → done
         (loser ⇒ next candidate)
```

Stage-1 data (presence, rank, counters) is advisory and may be stale; Stage 2 is truth (Spec §17.2; Flow 1/8 guards). No eligibility rule may exist only in Stage 1.

## 3. Deposit eligibility (hard gates; all must hold at Stage 2)

1. Agent lifecycle **ACTIVE** (`domains/02 §3`).
2. Presence-eligible per tenant policy (`domains/13 §6`; fail-closed on presence-system outage — no presence signal ⇒ ineligible, Spec §39.20).
3. ACTIVE approved payment account for the requested method (`domains/04 §4`).
4. Capacity: concurrent-assignment count below per-agent cap.
5. Limits: amount within agent per-transaction limits; daily count/amount headroom (`§20` inheritance: tenant defaults, agent overrides).
6. `AVAILABLE ≥ amount` (the only float-coupled gate; under account lock).
Snapshot of the account version + creation of exposure happen atomically with the binding (Flow 1).

## 4. Withdrawal eligibility (hard gates)

1. Lifecycle **ACTIVE** — *only* ACTIVE (the V4.2-corrected §17.3 rule: SUSPENDED is never withdrawal-eligible; this was the historical merge-seam defect and is now a named regression test).
2. Presence-eligible (fail-closed as above; BUSY excludes per `domains/13 §5`).
3. Method capability: tenant policy marks which agents serve which withdrawal methods.
4. Capacity: concurrent withdrawal assignments below cap.
5. Limits: amount within per-agent withdrawal maxima (the operational liquidity lever, `domains/10 §9.4`).
6. Rank/probation gates per tenant policy (`domains/14` may exclude probation agents from high amounts).
7. Exclusion set: never any prior assignee of this withdrawal (Flow 9; DB-backstopped).
**No float condition** — withdrawals never check or reserve float (Spec §16.4).

**Hold-horizon gate (audit P0-004/INV-016 — Stage-2 hard gate):** for withdrawals, candidates are refused when `hold_expires_at − now() < tenant_min_hold_headroom` (typed tenant setting, `database/02 §6`; default = agent-processing SLA). Present in both stages per the no-Stage-1-only rule; gate-elimination histogram includes it.

**Emergency agent-stop gate (CHG-0005 — Stage-2 hard gate, both directions):** a candidate with an ACTIVE agent-scoped emergency control (`emergency_stopped`, `domains/23 §3.1`) is ineligible for deposit and withdrawal assignment and for redirect selection; present in both stages per the no-Stage-1-only rule; it is an exclusion, not a lifecycle change (no disposition fan-out), and lifts the instant the control is deactivated or expires. Gate-elimination histogram includes it.

**Cap checks (CHG-0005):** deposit gates 4–5 and withdrawal gates 4–5 are decided per `domains/24 §5–§6` — under the agent's float-account lock inside the assignment closure (Flow 1; Flow 8 takes the account lock for cap arithmetic only when agent-level caps are configured — `backend/04` Flow 8 note); `cap_day` derives from the admitted DB event time sampled after serialization locks and the historical settings effective for that assignment. Request creation and a pre-lock transaction-start time cannot supply the assignment day; each redirected assignee has its own immutable consumption day. Pre-filtering in Stage 1 may use unlocked reads (conservative: may exclude, never admits).

## 5. Weighted selection (policy layer)

Among eligible: score = tenant-weighted blend of live routing weight (`domains/14 §6` — published rank adjusted by confidence/probation/active fraud-case damping), load balance (open-assignment count inverse), recency fairness (anti-starvation rotation), and tenant-configured boosts (e.g., method specialists). Deterministic tie-break (stable hash) so replays don't flap. Weights are tenant config with SaaS defaults; changing weights is config-audited, never code. **Selection never overrides a hard gate.**

## 6. Race handling (normative)

- Candidate-vs-candidate: Stage-2 CAS/lock arbitration; loser advances down the list (Flow 1 loop).
- Stale Stage-1 data: harmless by design — worst case wasted attempts; Stage-2 truth guards.
- Eligibility change mid-selection (suspend, account deactivation, presence drop): Stage-2 re-check catches it.
- Duplicate routing job: request CAS no-ops.
- Withdrawal redirect selection uses the same two-stage model with the exclusion set applied in both stages.

## 7. Exhaustion & no-candidate outcomes

Deposits: empty eligible set or all commits fail ⇒ `NO_AGENT_AVAILABLE` (Spec §12.12) + Health metric/threshold alert; no queueing (V1 locked; retry-UX ODR §50.6). Withdrawals: initial routing empty ⇒ retry-policy window then `ROUTING_EXHAUSTED` cancel (`domains/10 §6.2`); redirect exhaustion ⇒ Flow 9 tail. Exhaustion causes are recorded (which gate eliminated whom — aggregate telemetry, not per-decision persistence) to make "why no agent?" answerable (`operations/02`).

## 8. Authorization / Errors

Routing is system-only; config edits the `routing.configure_*` strings (`security/13 §7`) (dangerous). Errors are outcomes, not API errors (`api/09 §3.5` note on NO_AGENT_AVAILABLE).

## 9. Observability

Per tenant/method: routing latency (request→binding), attempts-per-binding distribution, gate-elimination histogram (which rules bite), no-agent rate, exhaustion rate, fairness dispersion (assignment share vs weight share), stale-candidate waste rate. Alerts: no-agent threshold, latency SLO, fairness anomaly.

## 10. Edge cases

Single-agent tenant ⇒ policy still runs (list of one); repeated NO_AGENT with agents "online" ⇒ gate histogram diagnoses (usually float or account coverage); presence flap mid-window ⇒ existing bindings unaffected (Spec §39.4); weight config race with selection ⇒ selection reads a config snapshot per decision.

## 11. Tests / acceptance criteria

`qa/04/06`: every gate individually eliminates (both directions); Stage-2 catches each Stage-1 staleness class; the §4.1 SUSPENDED regression test; exclusion-set property under redirect chains; fairness statistical test on fixtures; 100-way contention (deposits) and assignment races (withdrawals). Acceptance: no eligibility logic outside the shared `EligibilityGate` implementations (architecture test); gate lists here ↔ code parity (fixture-generated).

## 12. Dependencies / implementation notes

`domains/02/04/13/14`, `backend/04` Flows 1/8/9, `database/03` (AVAILABLE). Implementation: `DepositEligibility` / `WithdrawalEligibility` gates share evaluators with the flows' in-lock re-checks (one rule, two call sites — same code object, preventing drift).
