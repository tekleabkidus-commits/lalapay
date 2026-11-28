# S1B-REV-048 — scoped tenant mutation repair accepted

**Disposition: PASS within the immutable REQ048 repair scope. DBP047-F01 is CLOSED by independent retest. No new actionable finding.** The original REQ047 defect, failed probe, report and evidence remain unchanged. This accepts the ordinary Eloquent mutation repair; it does not establish PostgreSQL execution, full tenant security conformance or foundation/stage acceptance.

## Identity and scope

- Request: `supervision/requests/S1A/S1A-REQ-048.md` and its separately frozen tree.
- Manifest: 1,245 members, SHA256 `865a5efc209a8c8e6722bd1b59c8ad090b2cc13b1c36cffcf45456d8a6b159e7`.
- ZIP: `outputs/LalaPay-E0-Tenant-Mutation-Repair-Checkpoint-048.zip`; 4,307,821 bytes, 1,247 unique members, SHA256 `f8ec0a86439c20615d183368384d73a4aebad3cc6cfead739feefbc09862ff8e`. Every ZIP member was byte-compared with its frozen counterpart, including request and manifest.
- Author freeze receipt: `evidence/e0/resumed/tenant-mutation-repair048-freeze-verification.json`, SHA256 `77186bdbc0d06fa389b839ef3b10f8b08325cc46fe7d4a6c6480a47915dbb840`.
- B copied and verified all 815 application inputs into this review's isolated application directory and all 7,804 dependency files from the prior B copy. Composer files are unchanged and all 102 installed package versions/source/dist references join the lock. Dependencies were not installed or upgraded.

The complete delta is five paths: modified `BelongsToTenant.php`; new `TenantQueryBuilder.php`, `UnsupportedTenantMutationException.php` and `TenantMutationBoundaryTest.php`; and one explanatory addition to the foundation support README. All other application inputs are byte-identical to frozen047. Migration SQL, migration checker, proof/loader/writers, logging/error code and policy checks are unchanged.

## Repair reasoning

Backend07 §4 requires write ownership to be filled/validated from the current context. Ordinary bulk and eventless mutations cannot rely only on saving/deleting listeners. Backend02 retains sanctioned Infrastructure models/repositories and guarded mass assignment; api09 retains TENANT_MISMATCH/403. The three exact approved source bodies join the approved 1.0.1 inventory and live source hashes. The three supplied Laravel Model/Eloquent Builder/Query Builder copies match the actual locked dependency used by B.

The trait now installs an owned query builder below Eloquent, reaching passthrough writes and the base queries used by model internals. Insert families validate every row before calling the parent and fill tenant identity from the bound context. Explicit foreign/malformed tenant values reject. UPDATE validates mutation columns; UPDATE/DELETE wrap the complete prior predicate in a nested group and add a qualified current-tenant AND condition, preventing an earlier OR from escaping the boundary. Framework builder counter paths delegate into this UPDATE check.

Instance save/saveOrIgnore/saveOrFail and delete/deleteOrFail check ownership before delegating, including original ownership on existing models. Quiet/eventless variants resolve through these overrides; the transaction-opening variants check before entering the framework transaction. Both instance atomic-counter implementations reject after checking ownership. A valid same-tenant upsert and the documented query-conflict/source, alias/join/union/callback/truncate forms remain unsupported; rejecting them is a deliberate bounded capability restriction. The repair does not silently enable a global conflict-key update.

B read the full five-path delta, the author's new test class and the relevant actual Laravel mutation entry points/delegation, including insert-returning and the PostgreSQL ID processor. The accompanying README accurately distinguishes ordinary mutation enforcement, sanctioned raw repositories and database qualification. No architecture/standards rule, ignore, baseline or source clause was weakened.

## Independent validation

Six captured B commands have exit code 0 and unchanged copied application inputs. Raw logs and exact arguments are in `commands.json` and `logs/`.

| Check | Independent result |
| --- | --- |
| Full application plus unchanged B045 and B047 probes | **380 tests / 4,594 assertions PASS**, strict warning/notice/deprecation flags and no result cache |
| Additional B mutation probe | **3 tests / 30 assertions PASS**, zero PDO calls |
| PHPStan | Level 8 over app and Foundation test support, no errors |
| Architecture | No violations |
| Source standards | No violations; existing documented static-analysis limits retained |
| Evidence audit | PASS, all provenance and preservation comparisons below |

Full regression raw SHA256: `9bd5b63e09e60cd22af7552dc08e9a5e8a0c8053e715ea58298b46320f667d68`. Additional independent probe raw SHA256: `892d932aa47df3e018287985042172ace15189ee15b7424004fbc91e7000f80e`.

The original unchanged B047 probe now rejects all five former bypasses: foreign bulk insert, insertOrIgnore, upsert, tenant reassignment UPDATE and existing foreign-model increment. All five produce no pretend query, with zero PDO calls. B's exact observations equal the author's repaired observations. The author also retained its pre-repair observations showing one generated statement and no rejection for each original case. The original B047 raw failure remains sealed in r47.

The new independent probe checks adjacent behavior beyond that counterexample:

- INSERT GET ID uses the actual PostgreSQL processor with an explicitly simulated return row; generated bindings contain the bound tenant. INSERT IGNORE RETURNING validates/fills a two-row batch and compiles conflict DO NOTHING. The simulated ID `901` is a test value, not a server-generated fact.
- Schema-qualified, ordered/limited UPDATE and DELETE retain the tenant predicate in the actual PostgreSQL grammar's ctid subquery. Both SQL and binding order are asserted.
- Reusing a base builder after clearing/rebinding context, then adding another OR and a delete ID, still appends the current tenant outside the entire earlier predicate. This proves current-scope SQL construction; stale builder predicates can still narrow the result.
- A later foreign row invalidates the complete batch before any statement. Foreign returning/get-ID inputs, UNION mutation and before-query callback mutation reject without SQL; the callback is never invoked.

The seven authored mutation tests (260 assertions) also pass within the full suite, covering missing context, malformed tenant values, bulk/counter paths, foreign original model identity, quiet/eventless methods, positive same-tenant saves/deletes and explicit unsupported forms. These are local Laravel grammar/protocol checks. B did not repeat unchanged migration tests or claim they execute PostgreSQL.

## Evidence and failure history

`evidence-audit.json` joins all ten author command metadata records to raw logs, exact inputs, extra probe inputs and content-addressed blobs: **8,145 application-input joins; 256 blobs comprising 241 command-input versions and 15 predecessor handoffs; one capture-helper version**. Every run preserved its own input list and reported unchanged inputs. The four final commands match all 815 final application inputs. The public `.env.example` is explicitly admitted with the previously accepted identity; other environment files are excluded.

Three author failures remain intact and were read:

1. Original B047 counterexample: one failing test, all five bypasses reproduced on the exact original 812 application inputs.
2. Initial PHPStan: four errors concerning collection/generic parameter annotations and retaining a validated string target. The repair supplies the precise types and returns the checked table name; no suppression was added.
3. Initial mutation tests: two failures expected `?` placeholders in Laravel's interpolated pretend log. The final tests assert the actual interpolated SQL while retaining separate parameter-binding assertions. The exact intermediate-to-final diffs are retained under `reviewed-diffs/`.

`history_review.py` independently verifies the initial 812-input run equals frozen047 exactly and every intermediate difference remains within the five reviewed paths. B's six captured commands passed; no B test or helper failure occurred in this repair review.

Preservation checks cover all **1,274 frozen047 members**, its original ZIP, and all **85 sealed r47 evidence entries**. Every frozen048 handoff equals its complete frozen047 A59 prefix plus the identical A60 body; exactly one A60 marker exists in each of the **15** records. A60 correctly keeps the finding open pending this retest. Prior APP045-F01/F02 acceptance at046 remains reconciled once in A59. This report supplies the new scoped closure for the next authorized A reconciliation; B did not edit any A record.

## Remaining boundaries and next action

All 18 PostgreSQL integration cases remain NOT_RUN/BLOCKED. Local captures do not establish server SQL acceptance, real grants/FKs, transaction rollback/commit, isolation, crash/log durability, N−1 compatibility, a qualified fixture, TLS or resolver/store readiness. Source2.1.0 and approved Playbook/Kit1.0.1 remain active; candidate3.0.0-r3 is not adopted. SUP-G004 A/B/C, qualified execution and the existing foundation/stage/security/health questions remain open. Wider tenant derivation/security-event/worker/soak coverage is not granted by closing this mutation finding.

A may reconcile DBP047-F01 as CLOSED at this exact048 scope once in its next handoff append and continue the lead's separate blocking scan/CI package. Preserve047's historical REPAIR REQUIRED state and all raw failures. B performed only isolated local review/test/evidence work under `supervision/reviews/S1B/`; no database, credentials, cryptographic fixture material, provider, financial, worker/publisher or hosted action occurred.
