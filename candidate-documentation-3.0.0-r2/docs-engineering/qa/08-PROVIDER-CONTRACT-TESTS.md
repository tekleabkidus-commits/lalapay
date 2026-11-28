---
doc_id: qa/08
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# QA 08 — PROVIDER CONTRACT TESTS
## The adapter certification suite: proving declared capabilities against real sandbox behavior

**Classification:** NORMATIVE. Implements the `domains/19 §9` certification checklist as an executable suite. Gates adapter changes (PR) and production enablement (pre-enablement).
**Source requirements:** `domains/19` (all), `api/07 §9`, `api/08 §6`, Spec §26/§27.

---

## 1. Method

Run each adapter against its provider's **sandbox** with forced conditions (induced timeouts, malformed responses, replayed callbacks) and assert the adapter's normalization + the declared capability matrix match reality. Certification evidence is recorded on the adapter version; a declaration that fails its proof **blocks enablement** (`api/03 §2` capability-put gate) — the suite is the evidence source.

## 2. Certification battery (`domains/19 §9` executable)

1. **Three-outcome normalization**: every documented provider response maps to SUCCESS/DEFINITIVE_FAILURE/AMBIGUOUS as classified; **forced timeout ⇒ AMBIGUOUS** (never FAILED).
2. **Idempotency reality**: same-key double-send per financial op ⇒ provably one execution; failure ⇒ capability downgraded to NONE (test asserts the downgrade is honored by the executor — no blind retries when NONE).
3. **Status-lookup visibility**: pre-acceptance NOT_FOUND behavior matches `COMPLETED_ONLY`/`ACCEPTED_AND_COMPLETED` declaration; only ACCEPTED_AND_COMPLETED permits NOT_FOUND→DEFINITIVE_FAILURE.
4. **Callback semantics**: ack meaning matches `FINANCIAL_FINALITY`/`RECEIVED_ONLY`; replay/dedup verified (`api/07 §6`); dual-secret overlap window (`api/07 §9`).
5. **Refund path** (DEBIT_AND_REFUND): refund idempotency/status-lookup proven, or cancellation disabled and the disablement honored (`domains/10 §6.5`).
6. **Reference fidelity**: provider_ref stability; our-reference echo exactness (registry normalization inputs, `database/03 §7.3`).
7. **Failure taxonomy**: every provider error code reviewed→classified; the mapping table is a test artifact.
8. **Currency/scale round-trip**: decimal-string exactness through the adapter (no float drift).

## 3. Conflict & recovery scenarios

Conflicting-signal handling (`domains/19 §6.1`): callback-SUCCESS vs lookup-NOT_FOUND under COMPLETED_ONLY ⇒ finality artifact wins; two contradicting finality artifacts ⇒ AMBIGUOUS freeze + P1 (not auto-pick). Recovery ladder (`backend/04 §4.1`) exercised per operation class. Circuit-breaker behavior (`domains/19 §6.4`): OPEN blocks new sessions, in-flight continues, half-open probes use status lookups not new intents.

## 4. Paydrom rule (normative)

The Paydrom adapter is an **uncertified stub failing closed** until confirmed documentation exists (Spec §27); this suite asserts the stub refuses all financial operations and every capability gate treats it as absent — no invented behavior is ever tested (a test encoding assumed Paydrom behavior is itself a defect).

## 5. Acceptance criteria

Every adapter has a passing §2 battery before production; capability declarations match certification evidence (the `api/03 §2` gate reads this suite's results); regression fixtures accrue per provider quirk discovered in production (findings→tests, `security/10 §5`); Paydrom stub fail-closed proven.

## 6. Dependencies

`domains/19`, `api/03/07/08`, `backend/04`, `database/03`, `qa/01/12`.


## 7. Reconciliation v2 contract fixtures (CHG-0007)

Authoritative reusable JSON is under `docs-external/integration/fixtures/`; identical values are embedded in OpenAPI. Required automated tests validate each against DailyStatement, reproduce totals from rows using decimal arithmetic, and SHA-256 the RFC8785 object specified by `api/02 §8.2`. The JSON examples are expected outcomes, not application execution evidence.

| Fixture | Required values |
|---|---|
| five-withdrawals-final-v2.json | Five withdrawals ×2,000; four confirmed FINALIZED, one CANCELLED; row_count5, requested10,000, confirmed8,000, provider-finalized8,000, cancelled2,000; counts5/4/1. Requests created before the statement finality day. |
| zero-activity-final-v2.json | Proven FINAL, row_count0, empty rows, all count0, all ETB amount strings0.00, nonempty valid digest. Distinct from null unavailable preview. |
| customization-exception-final-v2.json | Deposit R2,000/C2,500 plus withdrawal2,000 confirmed NONE; deposit confirmed2,500; withdrawal confirmed2,000 but provider-finalized0/provider-unfinalized2,000. |

Fixture consumers must also assert deposit/withdrawal count identities, withdrawal amount/subset identities, exact money strings, schema-required fields, excluded provider_reversal_status, historical window bounds, and page totals over **all** rows. Compare to an independent recomputation, not the production serializer's own helper.

## 8. Closure, mutation and consumer scenarios

1. **Writer older than G:** several individually short statements exceed G without idleness. Hold the writer across midnight. The closer cannot pass the admission gate; endpoint CLOSING, never FINAL from elapsed time. Releasing commit includes its admitted event; abort excludes it. A blocked writer admitted after closure uses the new floor/time and cannot backdate.
2. **Reader visibility:** begin closer before writer commit; after exclusive admission acquisition the capture statement's fresh READ COMMITTED snapshot includes it. A REPEATABLE READ snapshot obtained before draining must fail the test. Direct covered DML without the shared gate is rejected for every runtime/import path.
3. **Recovery:** fault before capture commit, after commit before hashing, and after artifact publication before response. Checkpoint/capture atomicity; resume captured content only; one revision/notice; failover cannot advance from lost/unverified evidence. Missing history/guard failure keeps CLOSING and alerts.
4. **Mutable projection:** capture a Flow-24 exception with NONE then reconfirm FINALIZED. Old canonical values and pages remain identical. New revision updates subset classification/resource_version, preserves first finalized_at and supersedes linkage. Provider reversal case status never enters the canonical rows.
5. **Correction race:** new source correction occurs after a capture but before publication. Its durable correction request remains pending for the next revision; it is not marked covered by the earlier capture. Duplicate manual approvals/publication and duplicate notices cannot double-apply. Current published revision remains downloadable while a replacement is CLOSING internally.
6. **Pagination:** insert terminal rows or mutate source while traversing a feed; fixed snapshot membership/content and horizon. Revisions publishing between pages do not switch day content. Cursor binds lineage/query/revision; expiry causes explicit restart. Notice cursor from an empty poll observes later committed notice; simulate out-of-order sequence allocation to prove serialization prevents skips.
7. **Consumer correction:** replace revision1 with2 transactionally, replay notice, receive an older notice after3, and crash during replacement. Exactly one day contribution survives, no wallet operation occurs. Retained revision and notice lookup obey lineage/rotation boundaries.
8. **Historical time:** DST23/25-hour days; settings effective history chosen for requested day; no current-timezone joins. Midnight assignment and redirect preserve each consumption day. Timezone changes cannot manufacture another cap allowance.
9. **Caps:** enumerate every `domains/24 §5.1` key. 2,000 Monday assignment →2,500 Tuesday confirmation consumes500 Tuesday if600 headroom; fails without provider intent/call or cap/hold mutation if400. Downward1,500 releases500 only Monday. Definitive provider failure releases original and delta in their own days; ambiguous retains. Same-day R+delta=C. On-behalf proposal/approval has no consumption; accepted execution does. Player cancellations consume at accepted CAS, not request creation or later provider release.
10. **Metric consistency:** `domains/20 §8` source/as-of/basis checks, missing billing value null NOT_CONFIGURED, real complete zero AVAILABLE, stale source STALE, no agent float or transaction volume labeled revenue. Transfer IN/OUT netzero, independent recipient recovery separate; written-off obligation is not recovered money.

## 9. Required evidence and acceptance

Archive actual schema/fixture/digest checks separately from application/provider tests. Production enablement requires executable gate coverage, deployed PostgreSQL/pool configuration checks, concurrency/failure scenarios, and external certification E6 evidence. A documentation package or fixture script alone cannot mark those runtime requirements PASS.

