# S1B-REV-047 — REPAIR REQUIRED

**One new P2 finding: DBP047-F01, ordinary Eloquent mutation paths bypass tenant ownership enforcement.** The supplied suite passes, but an independent no-database reproduction reaches foreign-tenant SQL through five ordinary APIs. The cohesive package remains pending repair. APP045-F01/F02 remain CLOSED at accepted046 scope; this review does not reopen those repaired defects or grant database/stage authority.

Immutable047 manifest: `2fdfa12b0a02c81b0c530ca49d070e95b569821a1ba5d7c29a64a1ce8bce1eae`,1,274 files. All812 application inputs copied and verified;45 delta paths from046 are36 new/9 changed, with767 existing inputs unchanged. Request, report, source map, reproduction/run sheets, test-support README, full A59 append, changed PHP/tests, SQL/metadata, authored snapshot and changed linter logic were reviewed. The old source bodies retained by the delta were already reviewed; selected source clauses were checked against their actual contents, not headings alone.

## DBP047-F01 — P2, OPEN

Location: `application/app/Kernel/Tenancy/BelongsToTenant.php:16–22` and its lack of an owned mutation boundary for the inherited Eloquent APIs. The trait only registers `saving` and `deleting` listeners. Laravel bulk writes bypass those model events; existing-model increment fires `updating` and uses an unscoped key query. A global WHERE scope does not validate an INSERT payload or prevent changing tenant_id in an UPDATE.

With TenantContext17 bound and a model applying the actual trait, B captured these statements through actual Laravel PostgresConnection::pretend:

| Ordinary API | Captured behavior, without rejection |
| --- | --- |
| `query()->insert(['tenant_id'=>18,...])` |INSERT values include tenant18 |
| `query()->insertOrIgnore(['tenant_id'=>18,...])` |INSERT tenant18, ON CONFLICT DO NOTHING |
| `query()->upsert([['id'=>9,'tenant_id'=>18,...]], ['id'], ['counter'])` |INSERT tenant18; conflict update has no tenant ownership predicate |
| `query()->where('id',9)->update(['tenant_id'=>18])` |SET tenant_id18 WHERE id9 AND tenant_id17 |
| Loaded tenant18 instance `increment('counter')` |UPDATE counter WHERE id9, with no tenant predicate or ownership check |

There was no direct raw-SQL call, explicit scope removal or event-disabling API in the reproduction. The model declared guarded=['*']; that does not protect these calls. The PDO closure is a tripwire and was called zero times. SQL/bindings show an application enforcement defect, not a claim that a database row was actually mutated. The pretend model represents a normal mutable tenant model; the proof table's blanket immutability trigger does not cure this reusable Foundation trait for future models. A tenant-existence FK likewise cannot reject a valid foreign tenant identity.

Source: backend/07 §4 requires missing-context enforcement and write fill/validation with mismatch rejection; §15 requires this Foundation protection before tenant-keyed use. Existing author tests compile SELECT predicates and manually fire saving/deleting events, so they do not exercise these mutation entry points. Actual installed Model::incrementOrDecrement and Builder update/upsert/passthrough implementations confirm the captured paths.

Repair: enforce the supported ordinary mutation operations in the actual trait/builder/model boundary, or explicitly reject unsupported operations before SQL. Cover bulk row tenant validation/fill, tenant reassignment, upsert conflict ownership, and instance arithmetic/event variants. Preserve ordinary positive same-tenant use and missing-context denial; do not weaken architecture placement rules or substitute a documentation-only ban. Explicitly privileged raw access/scope-removal remains a different boundary. Add focused tests using the real Laravel mutation entry points, not only direct event invocation. No qualified external approval or database execution is needed to repair this code-level gap.

Evidence: `probes/TenantWriteIndependentTest.php`, `tenant-write-results.json`, `logs/independent-tenant-writes.log`. One test/two assertions/one failure; all five cases captured without rejection, zero PDO calls. Raw log SHA256 `1686f9e42471d6e2a459248f242ff997e498954dda281fcabedb30281dc9d3e0`. This finding was sent to A and lead promptly, before completing the remaining review.

## Passing checks and precise scope

The context object correctly rejects missing/invalid/rebound identities, provides scoped storage and finally-clear for its run helper, and rejects serialization. Ordinary tested SELECT queries resolve the current container binding. Existing saving/deleting checks validate current and original tenant values, including canonical integer strings. These positive paths do not close F01.

The test-only command retains canonical UUIDs/correlation; the handler rejects missing context/outer transactions, requests one transaction attempt, inserts state/audit/outbox within the callback and logs only after return. Repository ownership checks use context/ID/reference and returned correlation with bound parameters and primary-connection reads. Known returned results survive a later diagnostic failure for reconciliation. B's independent malformed-return tests cover eight identity failures with no audit/outbox/success logging. Five wrong connection identities and an absent ETB catalog stop loader creation; first/second audit failures clear temporary tenant context and do not retry. Three tests/67 assertions pass. These are actual PHP protocol checks with mocked connection behavior, not rollback or durability proof.

Typed diagnostics use the same046 pre-subscriber projection and formatter, now with an explicit tenant and closed event/module enum. The unchanged B045 probe still passes. The new TENANT_MISMATCH maps403/nonretryable as api/09 specifies; the supplemental approved source identity is retained. Full credential derivation, uniform404 resource binding, security-event persistence and P1 delivery remain pending.

Four additive SQL companions/wrappers/metadata and the expected schema snapshot retain the source catalog/tenant/audit/state/outbox fields, defaults and indexes, including nullable audit tenant FK, INET, BIGINT outbox resource_version, fixed financial state CHECK and existing JSONB payload correlation. Audit/state/probe mutation triggers and initial outbox INSERT/SELECT grants match the declared limited design. The outbox guard preserves immutable identity/content while allowing later controlled delivery metadata and PUBLISHED deletion; it grants no current publisher/purge authority and does not establish retention policy enforcement. Test probe installer/vocabulary remains separate from normal migration/route/command registration. Loader identity/ETB2/global provisioning provenance stays an explicit future prerequisite.

The linter adds INET, empty-argument default calls and exact guard/trigger/grant token sequences. Body literals are retained for comparison; other procedural SQL remains unsupported. All34 migration tests and all four actual migration lint checks pass. B's51 additional in-memory negatives reject removal of each of ten immutable outbox fields, changed roles/privileges, nontransactional exact statements, unsupported defaults and non-PUBLISHED purge. The authored schema is not an observed dump. Non-replacing function/trigger replay and uncertain migration-recorder state require the documented inspected reconciliation; a metadata retry_safe marker is not runtime proof. No PostgreSQL parser or database was invoked.

## Independent execution and failures

| Check | Result |
| --- | --- |
| Full application plus unchanged B045 probe, strict PHPUnit issue flags |372 tests/4,332 assertions PASS |
| Independent Eloquent write boundary |Five bypass cases;1 test/2 assertions/1 failure, zero PDO calls |
| Independent proof/loader failure protocols |3 tests/67 assertions PASS |
| PHPStan level8, including test support |PASS |
| Architecture/source standards, actual production scan scopes |PASS |
| Migration tests / actual migration lint |34 tests PASS / four files PASS |
| Independent linter negatives |51 PASS |
| Corrected evidence audit |PASS |

PHP8.3.30/PHPUnit12.5.34 observed.7,804 identified dependency files were reused from B046, hash-checked before/after copying. Source/lock identities match and102 installed package versions/source/dist references rejoin the lock. Six relevant actual framework identities are recorded. This does not certify target-platform support, dependencies or vulnerability status.

Eleven captured B commands have exits `[0,1,0,0,0,0,0,0,0,1,0]`. The first failure is the real tenant-write counterexample. The second is B's initial evidence helper incorrectly expecting245 total blobs from the pre-freeze author audit; the final packet adds15 prior handoff blobs. The original helper/log remain unchanged, and evidence_audit_v2.py verifies all260, including the exact15 A58 hashes. A separate attempted shell one-liner to write that correction failed on PowerShell quoting before running the correction; the checked-in v2 helper was then created and executed successfully. Neither bookkeeping/navigation failure is an application defect. All812 copied source inputs remained unchanged in every captured command. No failed output was overwritten or relabeled. The full-suite raw log SHA256 is `c67b3d0413c5ef53f0dfe62580ff22e13d03997e62d30bc817eed794063cc136`.

## Evidence continuity

All16 author commands independently join raw output/exit/argv to12,948 captured application input entries,245 run-input blobs and two saved capture-helper versions. Final combined suite matches the exact final812-input tree and binds the unchanged external B045 probe. The first context-only captured tree precedes the migration-containing trees. Transient model placement and other intermediate bytes remain available. All seven nonzero author runs and the earlier exit0 with two deprecations/one notice are preserved, including actual raw failure bodies. The final strict suite does not relabel the earlier issue-bearing pass.

Seventeen author-selected approved source files/copies and recorded heading line numbers verify, plus B's supplemental api/09 inventory join. All1,276 ZIP members byte-compare against the manifest/request. ZIP4,918,587 bytes SHA256 `eaaaa26973b72cc5885416da2e0f69a9161e23018449eb09a7beffa7eeaad4a8`; postfreeze receipt `ae56eb4e8f46ba672baae9ad21bf12a72fd1777e5158cd9199f599a471667478` copied into B evidence. All15 exact A58 prefixes and one identical A59 append verify. A59 reconciles accepted046 and the two scoped closures once, preserving pending-at-capture046 and failed045 history. No separate acknowledgment loop is needed.

Preserved predecessor evidence:8,865 immutable046 members,58 B046 sealed entries,51 B045 sealed entries,28 FEX03 entries and046 ZIP identity. No broad original archive rebuild or current application equality is claimed while A repairs its next package. Dependencies/runtime caches remain explicitly outside the author's captured source completeness claim.

Next action: repair DBP047-F01 in a separately frozen successor and retest the real mutation entry points. All18 PostgreSQL cases stay NOT_RUN/BLOCKED; no migration/credential/DB/provider/worker/publisher/financial/hosted action occurred. Full E0/E1, actual atomicity/N−1/environment/TLS/store/resolver, source/qualified/G004 A/B/C and formal D1/D3 gates remain open. The ordinary implementation repair can proceed under the existing lead dispatch; it does not require a new fixture-support chain or external design approval.
