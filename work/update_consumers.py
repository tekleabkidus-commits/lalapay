from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "documentation"


def append(path, text):
    target = ROOT / path
    current = target.read_text(encoding="utf-8-sig")
    if text.strip() in current:
        raise RuntimeError(f"Already applied: {path}")
    target.write_text(current.rstrip() + "\n\n" + text.strip() + "\n", encoding="utf-8")


def replace(path, before, after):
    target = ROOT / path
    current = target.read_text(encoding="utf-8-sig")
    if current.count(before) != 1:
        raise RuntimeError(f"Expected one match in {path}: {before[:80]}")
    target.write_text(current.replace(before, after), encoding="utf-8")


append("docs-engineering/infrastructure/12-SCALE-TARGETS.md", """
## 11. Bounded statement-capture budgets (CHG-0008; RW-001)

This section is the single numeric owner for `domains/20 §2.9.4`. These are **proposed engineering defaults, not measured results or approved production capacity**. They add acceptance targets without changing the public v2 response shape. The deployment record pins the policy version and measured tier; business volume inputs remain DEC-013.

| Policy key | Proposed default | Measurement / behavior |
|---|---|---|
| `report_gate_writer_wait_p99_ms` | 250 ms | Wall-clock delay from a financial writer's shared admission request to acquisition, including contention caused by closers; record failed waits as well as successful samples. This is a component of, not an addition to, existing Phase-A/Phase-C latency budgets. |
| `report_capture_exclusive_hold_p99_ms` | 500 ms | From exclusive admission acquisition until its release on commit/rollback, including source copy, integrity checks and commit. |
| `report_capture_cancel_deadline_target_ms` | 1,000 ms | Operational target to cancel/roll back an overlong capture and confirm lock release. It is not a theorem bounding transaction age. A tested independent watchdog handles multiple short statements, stalled clients and commit uncertainty; failure to confirm release raises an incident and suspends further captures for that tenant. |
| `report_capture_acquire_timeout_ms` | 100 ms | Upper target for a bounded exclusive-acquisition attempt. Prefer a nonblocking try-lock, immediately ending a failed transaction; never sleep/retry while holding a transaction or queue unbounded exclusive contenders. |
| `report_capture_attempt_interval_ms` | 1,000 ms | Minimum interval between attempt start times for the same tenant, including retries, automated closure, feeds and backfill; failed attempts consume the slot. One in-flight attempt per tenant. Queue/coalesce callers outside PostgreSQL transactions. |
| `report_capture_max_rows` | Required per tier | No universal default. Bound the entire capture, not the response page; record the largest complete supported day and feed scope used to qualify this limit. |
| `report_capture_max_bytes` | Required per tier | No universal default. Bound captured canonical source/control content before commit; independently budget retained bytes, indexes and derived artifacts in the capacity worksheet. |

No configured row/byte ceilings, missing watchdog/lock-release proof, or missing successful largest-scope load run means capture/publication is not enabled for that tier. An implementation must not infer capacity from the 200-row response page limit or the 31-day requested-span ceiling. The largest supported indivisible daily statement must fit its measured plan; a day cannot be silently truncated or published as independently final fragments.

Acceptance uses Launch ×3 and M12 ×2 with concurrent normal writers, recovery, transfers, historical corrections and abusive/repeated report requests. Show aggregate writer p99 as well as per-tenant distributions, exclusive duration, cancellation latency, failure rate, queue fairness and checkpoint/capture consistency. Repeated short captures must not starve writers. Measurements must include refused/aborted attempts and missing-telemetry status; success-only latency does not qualify a tier.

Tune a failed plan, narrow an investigative feed query, or retain CLOSING and defer publication. Raising a ceiling requires a new measured tier qualification and recorded policy change; removing the gate, asserting completeness from elapsed time, or treating a replica as capture proof is prohibited.
""")

append("docs-engineering/infrastructure/08-OBSERVABILITY.md", """
## 9. Admission and capture alerts (CHG-0008; RW-001)

The threshold source is `infrastructure/12 §11`; dashboards and alerts reference its policy keys instead of copying numeric constants. Required metric families: `report_gate_writer_wait_ms`, `report_capture_exclusive_hold_ms`, `report_capture_cancel_release_ms`, `report_capture_attempts_total` (success, contention, oversize, deadline, cancelled, release_unknown), `report_capture_rows`, `report_capture_bytes`, and `report_capture_queue_age_ms`. Capture timing spans all statements through confirmed transaction completion and lock release. Count all attempts, including refusals/timeouts, and expose missing/insufficient-sample telemetry as Unavailable.

Evaluate per-tenant and aggregate rolling five-minute p99 writer wait and exclusive hold against their named budgets; a sustained breach for five minutes raises an operational P2 and throttles new capture attempts while preserving financial recovery/writers. Any cancellation-deadline breach alerts immediately. If rollback/commit outcome or lock release cannot be confirmed, treat it as an incident: suspend new captures for that tenant, identify the exact backend/transaction, and follow `operations/03 §8`. Never report a timeout as a guaranteed rollback.

Record the normalized scope kind, policy version, captured row/byte counts, cutoff, correction version and outcome in audited diagnostic records; do not put high-cardinality source IDs or payment details into metric labels. Store the exact measurement query and policy with the deployment evidence. `CLOSING` age and retained prior FINAL revision health remain separate alerts.
""")

replace("docs-engineering/infrastructure/10-SCALING-CAPACITY.md",
        "share durable captures where possible, bound request concurrency and apply backpressure.",
        "reuse only matching durable captures with proven scope/version coverage, bound request concurrency and apply backpressure under domains/20 §2.9.4 and infrastructure/12 §11.")
append("docs-engineering/infrastructure/10-SCALING-CAPACITY.md", """
### 7.1 Scope qualification worksheet (CHG-0008; RW-001)

For each tier record: largest lineage/day, largest tenant-control/day, largest normalized feed query, projected row count and retained source/control bytes, policy row/byte ceilings, qualifying query plans/indexes, correction burst, backfill backlog, and concurrent caller profile. Distinguish capture cost from later serialization/download cost and from retained 24-hour feed snapshots. A tenant checkpoint is an admission floor; it does not prove all lineages or historical dates have persisted captures.

Normal closure and historical backlog use complete bounded scopes, not a whole-tenant-history copy. Many small feed requests also consume the shared per-tenant attempt budget. A complete day that cannot fit the qualified plan blocks publication enablement for that tier. Any future immutable-base/delta optimization needs an independently reviewed coverage, source-version, historical-correction, control-input and retention proof before it replaces complete captures.
""")

append("docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md", """
## 6. Bounded capture qualification (CHG-0008; RW-001)

Run against the actual PostgreSQL/pooler/worker configuration with the policy from `infrastructure/12 §11`. These are required future application tests; this documentation release supplies no performance or runtime PASS.

1. At Launch ×3 and M12 ×2, capture the largest supported complete lineage/day, tenant-control/day and normalized feed query during active financial writes. Assert row/byte ceilings, p99 admission/hold budgets, existing financial action budgets and post-run reconciliation simultaneously.
2. Flood same-tenant callers across credentials, days, feed filters and backfill. Assert one in-flight attempt, minimum attempt interval including failures, queue/coalescing outside transactions, bounded retries and no writer starvation; a response page limit is never a materialization limit.
3. Exceed rows/bytes and inject an overlong multistatement capture, client crash and uncertain commit/cancellation. Verify atomic evidence/checkpoint outcome, confirmed release or incident/suspension, no partial FINAL, and continued serving of a prior FINAL revision. Measure aborted and failed attempts.
4. Queue a correction to an old finalized day, request a different lineage and earlier feed interval after another scope advanced H, and seed an event exactly at the previous cutoff. Require complete scoped contents; a new-event delta or tenant H alone cannot satisfy these cases.
5. Bootstrap/backfill many historical days with live guarded writers. Each published scope must have its own complete capture and version evidence; no mixed-time batch reconstruction, silent truncation, or checkpoint initialized to wall time. An outside-gate optimization must separately prove an immutable baseline and catch-up handoff.

Save policy, plans, dataset shape, histograms, row/byte measurements and outcomes in the tier's release evidence. An untested ceiling or a failed largest indivisible day leaves that tier unqualified; do not solve the failure by skipping invariants.
""")
replace("docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md",
        "windows and24h feed snapshot expiry", "windows and 24h feed snapshot expiry")

append("docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md", """
## 8. Capture-scope and availability regression cases (CHG-0008; RW-001)

| ID | Race / boundary | Required outcome |
|---|---|---|
| R54 | Flood of same-tenant captures vs normal/recovery writers | Per-tenant attempt admission/coalescing, no queued exclusive herd or sleeping transactions, writer and hold budgets measured together; no starvation. |
| R55 | Capture oversize/deadline/client loss vs checkpoint commit | Atomic complete capture+checkpoint or rollback; uncertain completion is reconciled by capture identity, lock release is confirmed or incident/suspension follows; no partial FINAL. |
| R56 | Writer admitted exactly at previous H vs next capture | New admitted events at previous H are included in the next eligible scope; events at current H are outside the proven prefix. Any append-only optimization uses [previous_safe_through,H), never (previous_safe_through,H]. Equal cutoffs establish no additional time interval. |
| R57 | One scope advances tenant H while another lineage/day/feed first captures | Second scope obtains its own complete snapshot including eligible older rows; H is not a scope-coverage marker. |
| R58 | Old-day source correction or changing control memo vs capture/backfill | Source versions/full canonical contents and mutable control inputs are captured coherently; no timestamp-only delta loss, unapproved correction, mixed-time batch publication or mutation of prior evidence. |

These extend R40/R49/R50, not replace them. Test-case definitions are not execution evidence. The same scenarios feed `qa/11 §6` load and `implementation/06` release gates.
""")

append("docs-engineering/operations/03-RECONCILIATION.md", """
## 8. Capture contention, oversize and uncertain cancellation (CHG-0008; RW-001)

Use `domains/20 §2.9.4` and the deployed `infrastructure/12 §11` policy. A scope-limit refusal leaves an unpublished day CLOSING; an already published revision remains available while its replacement is pending. For investigative feeds, return safe range-narrowing guidance for a known oversized query or retry guidance for transient contention.

On budget alerts, coalesce/throttle new report attempts and inspect scope size, query plan, primary load and correction/backfill queue fairness. Financial writers and recovery retain admission priority. Do not repeatedly retry the same unqualified whole day, enlarge limits without measurements, kill arbitrary database sessions, or bypass the gate.

On cancellation or commit uncertainty, identify the exact attempt/capture ID and backend/transaction. An authorized recovery action verifies whether the atomic checkpoint/capture committed and confirms lock release; if neither can be established, stop new captures for that tenant and escalate. Preserve any committed capture for idempotent publication and reconcile source versions. A timeout alone is not proof of rollback or release.

Historical work runs bounded complete scopes with the same admission policy. Outside-gate batch materialization remains disabled without an explicitly proven immutable baseline/change-capture handoff. Restore service only after capture/checkpoint/source reconciliation and a measured plan meet the pinned policy. Record incident decisions; this runbook never repairs financial source rows.
""")

append("docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md", """
## Capture and documentation follow-up gates (CHG-0008)

- [ ] Pin the canonical root `docs-manifest.json`, library release, implemented owner versions and operational capture policy in the release evidence; archived snapshots never define current inventory.
- [ ] Run `scripts/verify_documentation.py` and its negative regression suite against the delivered package. Record actual results, baseline used, and skipped checks separately.
- [ ] For RW-001, demonstrate R54–R58 plus the existing closing/correction cases on real PostgreSQL; qualify the largest indivisible day and supported feed query at the prescribed load.
- [ ] Required per-tier row/byte ceilings and watchdog/cancellation-release behavior are configured and tested. Gate-wait/hold alerts consume `infrastructure/12 §11`; absent measurements/configuration prevent capture enablement.
- [ ] Forced oversize, deadline, stalled-client and uncertain-commit cases leave no partial FINAL, retain prior evidence and follow `operations/03 §8`.
- [ ] Two-approver transitions use the canonical approval vocabulary; legitimate withdrawal CANCELLED and independent case states remain distinct. Naming lint is supplemented by actual authorization/settlement tests.

This library update does not tick any application, provider, security, owner-sign-off or production box.
""")

append("docs-engineering/implementation/05-DEFINITION-OF-DONE.md", """
## 18. Review-follow-up evidence (CHG-0008)

E0 integrates the repeatable documentation verifier and negative tests; each DoD pins the root manifest explicitly. Financial writer and reporting DoD additionally bind `domains/20 §2.9.4` complete-scope semantics, the required per-tier limits and measured `infrastructure/12 §11` policy, R54–R58, watchdog/uncertain-outcome recovery and the largest-scope load result. The first party completing a scoped capture cannot mark unrelated lineages/days complete via the tenant checkpoint.

Record proposed, implemented, executed and passing separately. A documentation verification PASS cannot satisfy these application tests or human release reviews.
""")

append("docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md", """
## Release-2.1 review follow-up (CHG-0008)

E0 adds the root-manifest/docs verifier and its negative tests. RW-002 is resolved by an explicit canonical location in the owner; historical manifests remain unchanged. The original CHG-0007 metadata-only infrastructure bumps are transparently annotated in the new change record, not silently rewritten or represented as functional changes.

Before financial writer/reporting implementation is treated as conformant, consume the bounded complete-scope capture contract in `domains/20 §2.9.4`, its database/backend consumers and `infrastructure/12 §11`. E14 implements scoped full captures, historical correction preservation and graceful refusal; E16 runs R54–R58 and the load/watchdog qualification; E18 retains all original enablement gates. This is an additive engineering-acceptance clarification, not an API version or new payment feature.

Repository setup, tenancy and authentication may proceed independently. No timestamp-only delta optimization, outside-gate live backfill or production readiness is implied by this documentation update.
""")

replace("docs-engineering/api/02-PROVIDER-PUBLIC-API.md",
        "Each new feed traversal may observe later provider-finality evidence; existing traversals remain stable.",
        "Each new feed traversal may observe later provider-finality evidence; existing traversals remain stable. Capture means the complete normalized bounded query, including eligible rows older than a previously advanced tenant checkpoint. The checkpoint is an admission floor, not proof of coverage for another lineage, day or query. Per-tier whole-capture row/byte limits and attempt budgets follow domains/20 §2.9.4 and infrastructure/12 §11; response pagination does not bound capture work. A known oversized investigative query returns VALIDATION_FAILED with safe range-narrowing guidance; transient contention or deadline failure returns SERVICE_UNAVAILABLE with Retry-After. Never silently truncate results or substitute a partial capture. Reuse requires matching normalized scope, immutable content/version coverage and valid retention.")
replace("docs-engineering/api/02-PROVIDER-PUBLIC-API.md",
        "publish the replacement only when verified.",
        "publish the replacement only when verified. Each daily capture covers one complete lineage/day (or the separate tenant-control/day), with all relevant historical source-version corrections. Oversize or cancellation leaves the day CLOSING, or the old FINAL revision available with correction pending; a day is never silently split into independently final fragments. A largest supported day that cannot meet the qualified capture budgets prevents publication enablement for that tier.")

replace("docs-external/integration/02-INTEGRATION-GUIDE.md",
        "## 7. Callbacks from you (if your model pushes events)",
        """### 6A.1 Capture limits and retry behavior (CHG-0008)

The server persists a complete snapshot for your normalized feed query or daily statement. Pagination limits response size; they do not guarantee that every requested range fits the deployment's qualified capture limits. A known oversized feed query returns `VALIDATION_FAILED` with range-narrowing guidance. Transient capture contention or deadline failure returns `SERVICE_UNAVAILABLE`; honor `Retry-After`.

A daily statement stays CLOSING until the entire day is proven. A previous FINAL revision remains available while a correction is pending. The server never silently truncates a day or changes an existing snapshot. A later correction to an older transaction is discovered through statement revision notices, not by advancing a timestamp-only feed cursor. The v2 response shape and v1 checkout/callback contracts remain unchanged.

## 7. Callbacks from you (if your model pushes events)""")

replace("docs-external/integration/03-CERTIFICATION-GUIDE.md",
        "### E7. Reversal / revocation events (only if you declared them)",
        """### E6A. Capture-limit and historical-correction behavior (CHG-0008)

Verify that an oversized investigative range gives `VALIDATION_FAILED` with safe range-narrowing guidance, and transient capture failure gives `SERVICE_UNAVAILABLE` with `Retry-After`. Verify CLOSING during incomplete daily capture, continued access to an existing FINAL revision during corrective capture failure, and a later replacement notice for old-day finality evidence. Across lineage/date queries, an already advanced tenant horizon never yields falsely empty older results. No silent truncation or mixed snapshot/revision is accepted. Server-side gate performance, cancellation and source-coverage proofs are internal pre-production prerequisites, not claims that partner tests alone certify them.

### E7. Reversal / revocation events (only if you declared them)""")

append("docs-engineering/97-CONSISTENCY-MATRIX.md", """
## 8. Independent-review follow-up traceability (CHG-0008)

| Finding / rule | Owner | Consumers | Required verification |
|---|---|---|---|
| RW-001 complete scoped capture, coverage distinct from horizon, historical corrections and exact boundaries | domains/20 §2.9.4; database/01; database/02; backend/04 | api/02; external integration/01–03; operations/03 §8 | R54–R58; qa/11 §6; implementation/05–06 |
| RW-001 bounded admission/cancellation and measured tier limits | infrastructure/12 §11 | infrastructure/08 §9; infrastructure/10 §7.1; domains/20 | simultaneous writer/load/hold measurements and watchdog/uncertain-outcome tests; no runtime evidence in this package |
| RW-002 canonical current inventory | implementation/08 §5 | root START-HERE/manifest; database/11; implementation/03 | verifier explicitly chooses root, excludes archive and checks live count/hash coverage |
| RW-003 honest metadata-only history | implementation/08 §4 | CHANGELOG CHG-0008 historical annotation | explicit prior-package body/version comparison; missing original 1.5.1 comparison reported NOT_RUN |
| RW-004 repeatable schema/rows/totals/canonical digest | implementation/03 §9; implementation/08 §6 | scripts/verify_documentation.py; scripts/test_verify_documentation.py | positive fixture runs and independent negative regression cases |
| RW-005 canonical linked approval vocabulary | database/02 §5.13; database/07 | funding, write-off, transfer and reversal re-credit; implementation/03 | contextual naming check and future runtime approval settlement tests |
""")

append("docs-engineering/98-OPEN-DECISION-REGISTER.md", """
## 11. DEC-024 implementation clarification (CHG-0008; RW-001)

DEC-024 keeps admitted writer/exclusive-drain correctness and immutable scoped contents. `domains/20 §2.9.4` now explicitly bounds complete lineage/day, control/day and normalized feed captures; tenant H does not attest every scope. Historical source-version corrections remain eligible regardless of original finalized_at. A timestamp-only delta is not the selected implementation.

Proposed operational latency/attempt defaults are centralized in `infrastructure/12 §11`. Per-tier whole-capture row/byte ceilings and measured largest-scope qualification are required engineering inputs before enablement; this package does not invent capacity evidence or record an owner sign-off. Existing DEC-013 business volume inputs and DEC-025–027 policy/pricing gates are unchanged. Outside-gate live batching or a base/delta optimization remains a separate reviewed design with coverage/retention/catch-up proof.
""")

append("docs-engineering/spec/ERRATA-V4.4.md", """
## Release 2.1 clarification of amendment 15 (CHG-0008; spec-conformant)

The admitted writer/exclusive closer design remains the authority. Its scope and availability acceptance rules are clarified in `domains/20 §2.9.4`, `backend/04`, `database/01–02`, and `infrastructure/12 §11`: complete bounded scopes and historical source changes, explicit scope coverage distinct from the tenant checkpoint, no unbounded whole-history capture, and measured contention/cancellation limits. Existing v2 payloads, immutable prior revisions and all 25 money flows are unchanged. Optional append-only optimization boundaries are [previous_safe_through,H); timestamp-only deltas cannot substitute for complete corrected projections. This adds verification constraints and introduces no new deviation from the frozen specification.
""")

replace("docs-engineering/database/11-MIGRATION-STANDARDS.md",
        "CI diffs it against migrations (drift detection).",
        "CI diffs it against migrations (drift detection). The current documentation inventory is always the package-root docs-manifest.json (implementation/08 §5); archival inventories never substitute for it.")

print("Updated reporting consumers, operations, QA and traceability.")
