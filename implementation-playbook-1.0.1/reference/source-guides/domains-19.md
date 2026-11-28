# Source guide — domains/19

Baseline version: **1.5.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md](../baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md). SHA-256: `87ceb98a44a295bf794d71878a7ed55f67818bd178519ba0eef49da440a63edb`.

Primary planning allocation: [E5](../../engineering/E05/README.md). Consuming work packages: [E5.01](../../engineering/E05/E5.01/README.md), [E5.03](../../engineering/E05/E5.03/README.md), [E5.04](../../engineering/E05/E5.04/README.md), [E5.05](../../engineering/E05/E5.05/README.md), [E5.07](../../engineering/E05/E5.07/README.md), [E6.04](../../engineering/E06/E6.04/README.md), [E6.07](../../engineering/E06/E6.07/README.md), [E7.02](../../engineering/E07/E7.02/README.md), [E7.09](../../engineering/E07/E7.09/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E8.01](../../engineering/E08/E8.01/README.md), [E15.02](../../engineering/E15/E15.02/README.md), [E17.01](../../engineering/E17/E17.01/README.md), [E17.02](../../engineering/E17/E17.02/README.md), [E17.03](../../engineering/E17/E17.03/README.md), [E17.04](../../engineering/E17/E17.04/README.md), [U5.01](../../ui/U05/U5.01/README.md), [U5.02](../../ui/U05/U5.02/README.md), [U5.03](../../ui/U05/U5.03/README.md), [U5.04](../../ui/U05/U5.04/README.md), [U17.01](../../ui/U17/U17.01/README.md), [U17.02](../../ui/U17/U17.02/README.md), [U17.03](../../ui/U17/U17.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC057-S001: Document preamble and metadata](#src057-s001)
- [SRC057-S002: DOMAINS 19 — PROVIDER INTEGRATIONS](#src057-s002)
- [SRC057-S003: The provider abstraction: adapter contract, capability matrix, operation journal, ambiguity handling, certification](#src057-s003)
- [SRC057-S004: 1. Purpose](#src057-s004)
- [SRC057-S005: 2. Scope / Non-goals](#src057-s005)
- [SRC057-S006: 3. Adapter contract (normative interface)](#src057-s006)
- [SRC057-S007: 4. ProviderOperation journal lifecycle](#src057-s007)
- [SRC057-S008: 5. Capability matrix (normative gating)](#src057-s008)
- [SRC057-S009: 6. Ambiguity recovery & conflict policy (normative)](#src057-s009)
- [SRC057-S010: 7. Environments & configuration](#src057-s010)
- [SRC057-S011: 8. Observability](#src057-s011)
- [SRC057-S012: 9. Adapter certification (normative checklist)](#src057-s012)
- [SRC057-S013: 10. Errors](#src057-s013)
- [SRC057-S014: 11. Tests / acceptance criteria](#src057-s014)
- [SRC057-S015: 12. Open decisions](#src057-s015)
- [SRC057-S016: 13. Dependencies / implementation notes](#src057-s016)

<a id="src057-s001"></a>

## SRC057-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/19
doc_version: 1.5.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.4.0
---


---

<a id="src057-s002"></a>

## SRC057-S002 — DOMAINS 19 — PROVIDER INTEGRATIONS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 19 — PROVIDER INTEGRATIONS

---

<a id="src057-s003"></a>

## SRC057-S003 — The provider abstraction: adapter contract, capability matrix, operation journal, ambiguity handling, certification

Original source lines 11–17. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The provider abstraction: adapter contract, capability matrix, operation journal, ambiguity handling, certification

**Classification:** NORMATIVE. Normative owner of: the adapter interface, the capability matrix and its gating rules, ProviderOperation lifecycle semantics, ambiguity/conflict policy, and adapter certification requirements. Physical tables: `database/02 §4.8, §5.9–5.11`. Phase mechanics: `backend/04 §4`. Callback transport/security: `api/07`. Idempotency key policy: `api/08`.
**Source requirements:** Spec §26 (all), §27 (Paydrom), §30.2–30.4, §34.3, §39.8, §39.17, §46.5.8; V4.4 capability corrections (§53).

---


---

<a id="src057-s004"></a>

## SRC057-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Isolate every betting-provider/PSP behind one adapter contract so the financial flows are provider-agnostic, while making each provider's *actual* semantics (hold model, callback meaning, lookup visibility, idempotency reality) explicit, declared, and gated — never assumed.


---

<a id="src057-s005"></a>

## SRC057-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Adapter contract, capabilities, operation journal, recovery/conflict policy, environments, certification. Not: flow state machines (`domains/07`, `domains/10`), callback HTTP surface (`api/07`), specific provider docs. **Paydrom rule (normative, Spec §27):** nothing may be assumed or invented about Paydrom's API; its adapter is written only against confirmed documentation; until then it exists as an uncertified stub failing closed.


---

<a id="src057-s006"></a>

## SRC057-S006 — 3. Adapter contract (normative interface)

Original source lines 26–42. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Adapter contract (normative interface)

```php
interface ProviderAdapter {
    public function lookupPlayer(LookupPlayerIntent $i): PlayerIdentity;      // non-financial
    public function getBalance(GetBalanceIntent $i): ?ProviderBalance;        // optional capability
    public function creditPlayer(CreditIntent $i): ProviderResult;            // deposits (Flows 2–5)
    public function holdWithdrawal(HoldIntent $i): ProviderResult;            // Flow 7
    public function confirmWithdrawal(ConfirmIntent $i): ProviderResult;      // Flows 12/14
    public function releaseWithdrawal(ReleaseIntent $i): ProviderResult;      // Flow 10/16 (RESERVE mode)
    public function refundWithdrawal(RefundIntent $i): ProviderResult;        // Flow 10/16 (DEBIT mode)
    public function getTransactionStatus(StatusIntent $i): StatusResult;      // recovery (§4.1 machinery)
}
```

Rules: every intent carries the persisted idempotency key + our transaction reference; every method returns a normalized `ProviderResult ∈ {SUCCESS(providerRef), DEFINITIVE_FAILURE(code), AMBIGUOUS}` — adapters map provider-specific responses into exactly these three; **timeout/transport loss/unclassifiable responses normalize to AMBIGUOUS, never FAILED** (Spec §30.2). Adapters are pure clients: no DB access, no state decisions, no retries beyond single-attempt transport policy (retry orchestration belongs to the recovery machinery). PSP-callback-mode deposits have no synchronous credit result: `creditPlayer` returns an ACCEPTED-style AMBIGUOUS-until-callback result and finality arrives via `api/07` (capability-gated, §5).


---

<a id="src057-s007"></a>

## SRC057-S007 — 4. ProviderOperation journal lifecycle

Original source lines 43–56. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. ProviderOperation journal lifecycle

*(Table: `database/02 §5.9`; written in Phase A, resolved in Phase C.)*

```text
PENDING    intent committed, no attempt yet         → recovery fires Phase B
IN_FLIGHT  attempt started (attempt_count++, last_attempt_at)
SUCCESS    normalized success + provider_ref recorded
FAILED     normalized definitive failure
AMBIGUOUS  outcome unknown — drives §6 recovery
```

Invariant couplings: every finality ledger entry references its operation (`database/03 §4.4`); reconciliation proves the converse — every SUCCESS financial operation has its ledger/state effect (Spec §46.5.8, `operations/03`). One journal row per intent; a genuine *new* business attempt (never a retry of an unknown outcome) gets a new intent + key only where the flow explicitly defines it — retries of unknown outcomes always reuse the persisted key.


---

<a id="src057-s008"></a>

## SRC057-S008 — 5. Capability matrix (normative gating)

Original source lines 57–78. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Capability matrix (normative gating)

Declared per integration (`provider_capabilities`, typed columns — `database/02 §6`). No code path may infer a capability; absence ⇒ feature disabled for that integration, fail-closed.

| Capability | Values | Gates |
|---|---|---|
| `withdrawal_mode` | `RESERVE_CONFIRM_RELEASE` \| `DEBIT_AND_REFUND` \| `PSP_CALLBACK` | which of hold/confirm/release/refund the flows call; adapter normalizes both models into the hold semantics the state machine assumes (Spec §26.4) |
| `status_lookup` | bool | whether §6 recovery step 1 exists |
| `hold_lifetime_seconds` / `hold_renewal_supported` | int nullable / bool | provider-side hold horizon, declared from certification evidence (questionnaire §4.3 lands here — audit P0-004/INV-016): NULL = unlimited; routing/redirect refuse assignment when `hold_expires_at − now() < tenant_min_hold_headroom`; the horizon scheduler freezes PROCESSING / cancels-with-release earlier states while the hold is provably live (DEC-004) |
| `emits_credit_reversal_events` / `emits_hold_revocation_events` / `reversal_reference_model` | bool / bool / `OUR_REFERENCE` \| `PROVIDER_REF` \| `BOTH` | whether the provider may push `player_credit.reversed` / `withdrawal_hold.revoked` and which reference the events carry; handling is mandatory when declared and owned by `domains/25` (CHG-0005) |
| `numeric_representation` | `decimal_string` \| `minor_unit_integer` \| `float_json` | adapter scale fidelity per `backend/11 §7` (`float_json` is a certification warning) — CHG-0005 |
| `transaction_list` | bool (+ endpoint class) | optional bulk statement/listing capability powering the capability-gated provider-side reconciliation suite (`operations/03` addendum / P2-015; spec §34.3 optional half) — absent ⇒ journal-based reconciliation only |
| `status_lookup_visibility` | `COMPLETED_ONLY` \| `ACCEPTED_AND_COMPLETED` | whether NOT_FOUND proves non-execution: only `ACCEPTED_AND_COMPLETED` may map NOT_FOUND→DEFINITIVE_FAILURE; `COMPLETED_ONLY` NOT_FOUND stays AMBIGUOUS (Spec §26.7) |
| `native_idempotency` | `NATIVE` \| `EMULATED` \| `NONE` | same-key retry legality: NATIVE always; EMULATED only after certification of the emulation (dedup window + collision behavior); NONE ⇒ no blind retry — status lookup or RECOVERY_PENDING only |
| `callback_ack_semantics` | `FINANCIAL_FINALITY` \| `RECEIVED_ONLY` | what our 2xx to their callback means and what their 2xx to ours means; RECEIVED_ONLY without a finality mechanism ⇒ PSP-mode deposits disabled (Spec §26.8; `api/07 §5`) |
| `refund_idempotency` / `refund_status_lookup` | bool | DEBIT_AND_REFUND cancellation availability: neither ⇒ cancellation unavailable ⇒ withdrawals disabled for the adapter by default posture (Spec §26.9; exception is ODR §50.1.6) |
| `player_lookup` | bool | manual deposits require it (`domains/09 §5.2`); deposits/withdrawals require it for identity display |
| `get_balance` | bool | withdrawal pre-check UX only — never financial authority |
| currency list | ISO codes | must include tenant currency; else integration unusable |

Capability edits are SaaS-permissioned, versioned, audited; tightening a capability (e.g., discovering idempotency is not real) takes effect immediately and may disable features — Health Center surfaces the impact.


---

<a id="src057-s009"></a>

## SRC057-S009 — 6. Ambiguity recovery & conflict policy (normative)

Original source lines 79–87. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Ambiguity recovery & conflict policy (normative)

Recovery ladder per `backend/04 §4.1` (status lookup → same-key retry where legal → circuit/alert → RECOVERY_PENDING + runbook). Conflict rules this document fixes:

1. **Conflicting provider signals** (e.g., callback says SUCCESS, status lookup says NOT_FOUND under COMPLETED_ONLY): the *stronger finality artifact wins* — an authenticated success callback or success response with provider_ref outranks a NOT_FOUND lookup (which proves nothing under COMPLETED_ONLY). Genuine contradictions between two finality-grade artifacts (success callback vs explicit FAILED status) freeze the operation in AMBIGUOUS, page ops (P1), and resolve only via provider-side verification (`operations/05`) — never auto-pick.
2. **Late definitive signal after RECOVERY_PENDING:** Phase C runs normally (CAS makes it a no-op if staff already resolved with the same outcome; a *different* outcome than a staff resolution is a P1 contradiction case, not an auto-overwrite).
3. **Duplicate/replayed callbacks:** inbox dedup (`database/02 §5.10`); replay of a processed event acknowledges without reprocessing (`api/07 §6`).
4. **Circuit breakers:** per integration+operation-class; OPEN blocks *new* session creation/feature entry (Spec §26.6) while in-flight operations continue recovery; half-open probes use status lookups, never new financial intents.


---

<a id="src057-s010"></a>

## SRC057-S010 — 7. Environments & configuration

Original source lines 88–91. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Environments & configuration

Per integration: `SANDBOX`/`PRODUCTION` (typed column), endpoint config, credential refs (KMS only — `database/02 §6`), signing config for callbacks (`api/07`), timeout budget per operation class, rate ceilings. Sandbox certification precedes production enablement (§9); production credential rotation follows `security/09` with the §30.9 cache-miss-by-design note (`api/08 §7`).


---

<a id="src057-s011"></a>

## SRC057-S011 — 8. Observability

Original source lines 92–95. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Observability

Per integration+operation: attempt/outcome distribution, latency histograms, AMBIGUOUS dwell, recovery-ladder step counts, circuit state, callback validity/replay counts, contradiction cases (target zero). Health Center rolls these into provider health per tenant (Spec §36).


---

<a id="src057-s012"></a>

## SRC057-S012 — 9. Adapter certification (normative checklist)

Original source lines 96–110. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Adapter certification (normative checklist)

An adapter reaches production only after passing, in sandbox, the contract suite (`qa/08`):

1. Three-outcome normalization correctness incl. forced timeouts → AMBIGUOUS.
2. Idempotency reality test: same-key double-send per financial op ⇒ provably one execution (or capability downgraded to NONE).
3. Status-lookup visibility proof: pre-acceptance NOT_FOUND behavior matches declaration.
4. Callback semantics proof: ack meaning matches declaration; replay/dedup behavior verified.
5. Refund path proof for DEBIT_AND_REFUND (or cancellation disabled).
6. Reference formats: provider_ref stability, our-reference echo fidelity (registry normalization inputs, `database/03 §7.3`).
7. Failure taxonomy mapped: every documented provider error → SUCCESS/FAILED/AMBIGUOUS classification reviewed.
8. Currency/scale round-trip exactness per `backend/11 §7`: 10,000 random amounts at scale (including `.01`, `.99`, maximum limits) round-trip byte-identically through the adapter's declared `numeric_representation` (CHG-0005 wording).
9. Reversal/revocation event contract (where `emits_*` is declared): content matrix per `domains/25 §3` — mismatch ⇒ contradiction case, replay ⇒ dedup, before-finality ⇒ never applied.
Certification results are recorded on the adapter version; capability declarations must match certified evidence (mismatch blocks enablement).


---

<a id="src057-s013"></a>

## SRC057-S013 — 10. Errors

Original source lines 111–114. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Errors

Adapters throw transport exceptions normalized to AMBIGUOUS by the executor; capability-gate denials surface as `FEATURE_DISABLED`/`PROVIDER_UNAVAILABLE` per context (`api/09`); contradiction cases emit `PROVIDER_AMBIGUOUS` internals + P1.


---

<a id="src057-s014"></a>

## SRC057-S014 — 11. Tests / acceptance criteria

Original source lines 115–118. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Tests / acceptance criteria

`qa/08` implements §9 per adapter + regression fixtures per provider quirk discovered; `qa/12` chaos: response-loss injection at each operation class. Acceptance: no financial flow callable against an integration lacking its gating capabilities (matrix-driven feature flags proven by tests); Paydrom stub fails closed everywhere.


---

<a id="src057-s015"></a>

## SRC057-S015 — 12. Open decisions

Original source lines 119–122. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Open decisions

DEBIT_AND_REFUND exception governance (ODR §50.1.6). Everything else engineering-owned.


---

<a id="src057-s016"></a>

## SRC057-S016 — 13. Dependencies / implementation notes

Original source lines 123–125. Mapping: document-level fallback. Review queue: E5.01, E5.03, E5.04, E5.05, E5.07, E6.04, E6.07, E7.02, E7.09, E7.10, E8.01, E15.02, E17.01, E17.02, E17.03, E17.04, U5.01, U5.02, U5.03, U5.04, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Dependencies / implementation notes

`backend/04`, `database/02–03`, `api/07–08`, `operations/05`. Implementation: one `ProviderExecutor` service owns Phase-B execution + journal updates + normalization enforcement; adapters are registered per `provider_adapter_versions` with capability snapshots; feature gates read capabilities through one `CapabilityGate` helper (no inline capability checks scattered in flows).
