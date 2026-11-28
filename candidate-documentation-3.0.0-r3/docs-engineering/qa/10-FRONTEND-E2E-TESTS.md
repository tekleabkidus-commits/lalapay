---
doc_id: qa/10
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---

# QA 10 — FRONTEND E2E TESTS
## Golden journeys across the full stack: player → agent → provider, with realtime and resume

**Classification:** NORMATIVE. Owns the E2E journey inventory. Runs against staging (real stack, sandbox providers). Smoke subset gates PR; full set gates release.
**Source requirements:** `frontend/02–06/10`, `domains/07/10/18`, `qa/01 §2`.

---

## 1. Method

Browser-driven, full-stack, real dependencies (sandbox adapters). Journeys assert the *user-visible* correctness the component/integration suites can't: the deposit actually credits, the withdrawal actually completes, realtime updates land, resume works, and the accessible keyboard path completes (`frontend/10 §9`). Time controlled via the injectable clock exposed to staging.

## 2. Golden journeys (the release-gating set)

**J1 Deposit confirm-exact:** iframe create → routed to a seeded agent → agent portal shows assignment (realtime) → player submits reference → agent confirms → provider credits → both sides show CONFIRMED. Asserts one DEPOSIT_DEBIT, float updated, timeline complete.

**J2 Deposit customized (up + down):** as J1 with confirmed≠requested; upward with sufficient/insufficient float (insufficient ⇒ blocked, deposit still actionable, retry succeeds after top-up); player sees requested/credited pair.

**J3 Deposit expiry + late-payment recovery:** window elapses ⇒ EXPIRED both sides → agent creates manual deposit linked to the dead deposit (with supersede reference) → player credited → support lookup shows both linked.

**J4 Deposit PNF:** submit → agent PNF → player sees not-found guidance; no ledger movement.

**J5 Withdrawal happy path:** iframe create → provider hold → routed → agent Start Processing → Enter payout reference (claim) → provider confirm → CONFIRMED; one WITHDRAWAL_CREDIT.

**J6 Withdrawal redirect chain:** agent reports issue (REDIRECT reason) → reassigned (prior excluded) → to exhaustion ⇒ ROUTING_EXHAUSTED cancel; player sees neutral cancelled copy.

**J7 Withdrawal cancel (destination issue):** protected CANCEL reason → provider release → CANCELLED; player sees corrected-details guidance.

**J8 FROZEN_FOR_REVIEW → VERIFIED PAID:** agent blocked mid-PROCESSING → withdrawal frozen (player still sees Processing) → staff dual-control PAID exit (single approver rejected, self-approver rejected, then valid) → completes.

**J9 Realtime + Manual Refresh:** multi-tab agent; action in tab A ⇒ tab B stale button disappears; kill transport ⇒ Offline banner ⇒ agent completes a claim via Manual Refresh path (no-command-replay asserted).

**J10 Resume:** reload iframe at every deposit/withdrawal screen ⇒ correct state render; reload agent portal mid-task ⇒ state intact.

## 3. Accessibility E2E (keyboard-only)

J1, J5, J8's dual-flow, and the iframe deposit completable keyboard-only with screen-reader smoke on the financial dialogs (`frontend/10 §9`).

## 4. Standards

Data via API setup (not UI clicking through prerequisites); assertions on server state *and* rendered state (both must agree — the single-truth property); no fixed sleeps (wait on realtime events / state predicates); flake ⇒ investigate (may indicate a real realtime/resume gap), retry-once with telemetry outside the financial assertions.

## 5. Acceptance criteria

All 10 journeys green pre-release; the keyboard-only subset passes; J8's dual-control rejections asserted; J9's no-replay asserted via network spies; smoke subset (J1, J5) on PR.

## 6. Dependencies

`frontend/02–06/10`, `domains/07–11/18`, `qa/01`, staging (`infrastructure/02`).


## Addendum (CHG-0005) — release 1.5.0 journeys

- **Player cancel** (`domains/27 §11`): cancel from `awaiting_agent` and from `assigned`; loser-of-race copy ("being processed") when the agent starts processing first; cap-exceeded copy with reset time; feature OFF hides the button and the stale-UI path re-fetches on `FEATURE_DISABLED`.
- **Toggle mid-flight** (`domains/28 §9`): for each agent-facing key, flip OFF while an agent has in-flight work — banner appears, in-flight action completes, new action refused.
- **Agent funding request** (`domains/29 §7`): wizard (kind, amount, bank ref, proof upload with scan-pending state) → status timeline → withdraw a SUBMITTED request; backoffice queue: claim review, approve (MFA, dual where required), reject with reason; agent sees float change only after EXECUTED.
- **Emergency agent stop** (`domains/23 §3.1`): stopped agent's portal shows the banner and in-flight cards, receives no new card, cannot open the manual-deposit or funding wizards; instantly restored on deactivation.
- **Float control screen** (`domains/26 §7`): closing statement drill-down to entries; export produces string money.

## Release 2.0 conformance obligations (CHG-0007)

Journeys: parent30,000→child2,000 transfer5,000 yields25,000/7,000 without obligations; recipient recovery preview forces reconfirmation on changed impact; correction after recipient spends funds refuses without partial effects. Debt10,000 writeoff proposal→independent approval→writtenoff memo and unchanged float; no automatic unblock; gated later full receipt appears separately. Statement OPEN→CLOSING→FINAL; correction revision retains old download and causes replace-not-recredit instruction. Business dashboard shows invoice5,000/collected3,000/outstanding2,000; missing setup is NOT_CONFIGURED, not0. No new cashout settlement screen.
