# E0.04 migration safety linter handoff

Foundation authoring update: the later concrete migrations admit empty-argument `DEFAULT now()` / `DEFAULT gen_random_uuid()`, the INET scalar, and only the exact function bodies, trigger calls and role grants enumerated in `foundation_sql.py`. Literal function bodies are compared without replacing their strings; changed bodies/privileges and general procedural SQL remain rejected. The earlier general functions/triggers rejection below has this narrow exception. These are static checks, not executed PostgreSQL, grant or rollout evidence. `database/schema.sql` is an authored expected snapshot, not an observed `pg_dump`.

This is an integrated static, conservative linter for literal PostgreSQL SQL companions, phase metadata and an exact thin Laravel PHP wrapper. It implements rejection checks for all nine rule classes in database/11 section4 and checks forward-only rollback/compatibility metadata from sections6–8. It does not prove SQL semantics, table size, fleet rollout, telemetry truth, production performance, runtime retry safety or actual database grants. Source2.1.0 remains active. Authenticated runtime checks are BLOCKED by SUP-G004-A/B; the separate3.0.0 candidate is NOT ADOPTED. Root owns integration and eventual permitted PostgreSQL execution.

## Placement and commands

Application placement: `tooling/migrations/migration_lint.py` and `tooling/migrations/test_migration_lint.py`. From the application root:

```text
python -B tooling/migrations/migration_lint.py database/migrations --json /unique/evidence/migration-lint.json
python -B -m unittest discover -s tooling/migrations -p test_migration_lint.py -v
```

The `fixtures/` directory demonstrates the complete file contract. Its minimal audit table is a **parser test fixture**, not a source-complete application migration. Do not copy it into application migrations. Run the same CLI against `tooling/migrations/fixtures` for this positive control. The real database/migrations directory currently has no migration; linting it returns FAIL rather than a misleading acceptance.

Each flat `database/migrations/<stem>.php` must have exactly `sql/<stem>.sql` and `metadata/<stem>.json`. The stem is `YYYY_MM_DD_HHMMSS_<phase>_<logical_name>`, with lowercase phase EXPAND/TOLERATE/ENABLE/CONTRACT. SQL bytes are UTF-8 LF without BOM; metadata SHA256 binds those exact bytes. The CLI rejects missing/unclassified files and orphaned companions.

Generate the PHP wrapper with `migration_lint.php_wrapper(stem, transactional, sql)`, passing the companion's exact UTF-8 LF text. The two-argument call still supports SQL-bearing phases and an empty metadata-only companion. Every wrapper reads one literal companion, rejects a missing read and raises in `down()`. For EXPAND and CONTRACT, `up()` sends the SQL through `DB::unprepared`. For TOLERATE and ENABLE, `up()` checks the reviewed companion's SHA-256 and returns without dispatching a query. Comments, whitespace and empty statements are allowed. Regenerate any previously generated TOLERATE or ENABLE wrapper before release. The four repository migrations are EXPAND. Normal Laravel migration recording and transaction handling are separate from this wrapper check.

The PHP transactional flag must match metadata. Rollout evidence, retry/preflight procedures and qualification of the PostgreSQL runner retain their existing review gates.

## Metadata contract

The fixture JSON is the exact starting shape. Required fields: schema_version1, migration_id, phase, sql_sha256, logical_change, transactional boolean, idempotency retry_safe plus strategy, rollback forward_only plus previous_binary_compatibility explanation, compatibility queue_payloads and old_reader_behavior. Queue values are UNCHANGED or N_AND_N_MINUS_1. ENABLE also requires tolerate_fleet_evidence; this subset permits TOLERATE/ENABLE only as metadata-only rollout gates.

Every touched table needs tables[name].size (new/small/large) and size_evidence. New table declarations correspond to CREATE TABLE; unknown size is rejected. Do not label an existing large table small without actual reviewed evidence. database/10 owns operational sizing; this implementation invents no threshold.

Indexes need indexes[name].table and consumer_query. A large-table index requires CONCURRENTLY and IF NOT EXISTS; all concurrent indexes require transactional=false, retry_safe and invalid_index_recovery identifying the runner's catalog-check/recovery protocol. IF NOT EXISTS alone does not fix a prior INVALID index. A concurrent index must be the only statement in its SQL companion. The wrapper sends one query string through PDO, and PostgreSQL treats multiple statements in that string as an implicit transaction even when Laravel disables its migration transaction.

CONTRACT requires a supported schema change. Omit the migration when there is no cleanup to perform. CONTRACT also needs increasing integer enabled_release_sequence < fully_deployed_release_sequence < current_release_sequence, fully_deployed_evidence, zero_old_shape_reads_writes=true and telemetry_evidence. These declare the gate and its evidence references; linter PASS is not verification that the referenced rollout happened.

Setting an existing column NOT NULL needs CONTRACT plus backfills['table.column'] with nullable_expand_migration, verified_complete=true, completion_evidence, execution=OUTSIDE_DEPLOY, positive batch_size, idempotent=true, resumable=true, command and progress_table. For large tables, not_null_validation['table.column'] additionally names check_constraint, separate not_valid_migration and validated_migration, and measurement_evidence. The external command, bounded keyset behavior and completion measurements remain runtime review obligations.

Named large-table FK/CHECK additions require NOT VALID, and VALIDATE must be a separate migration. constraint_guards['table.constraint'] names the retry/preflight evidence; validation_evidence['table.constraint'] names prior NOT VALID provenance and validation measurements. References are explicit markers, not independently verified operational evidence.

## Rejections and supported scope

| Rule | Check |
| --- | --- |
| MIG001 | float, float4, float8, real and double precision; this subset rejects even non-money floating columns conservatively |
| MIG002 | Native ENUM; architect-approved closed non-financial exceptions require separate reviewed support |
| MIG003 | Financial/history UPDATE, DELETE, DROP, TRUNCATE and destructive ALTER; exact source table names plus every name containing `_snapshot` |
| MIG004 | Large plain indexes, concurrent-in-transaction execution, or missing retry/INVALID-index protocol |
| MIG005 | CONTRACT without release lag/telemetry and unsupported existing CHECK-list changes |
| MIG006 | Direct ADD NOT NULL, or SET NOT NULL without nullable expansion and verified backfill |
| MIG007 | In-place table/column renames |
| MIG008 | Unstaged large FK/NOT NULL validation or ADD+VALIDATE bundled together |
| MIG009 | Deploy DML/backfills or unbounded/untracked/nonresumable backfill plans |
| MIG010 | Missing forward-only recovery, old-reader/queue compatibility or ENABLE fleet evidence |
| MIG000 | Missing classification/hash, dynamic/unclassified PHP/SQL, unsupported grammar and mixed ALTER actions |

The protected list contains database/11 section4.3's exact table names, snapshot wildcard, and additional immutable history/evidence tables identified in database/02 (settings history, account versions, debt notes, evaluation receipts and statement/capture artifacts). Runtime controlled status updates to a workflow do not authorize migration-time rewrites of its preserved history.

Current unsupported syntax includes functions/triggers/dollar SQL, procedural blocks, SELECT/DML, type changes, DROP INDEX and existing CHECK changes other than the exact staged `CHECK (column IS NOT NULL)` form. List, equality, OR, and numeric predicates all require reviewed old/new semantics; none is assumed safe just because it avoids `IN`. This deliberately narrows the initially accepted non-status CHECK example too. **database/11 section5 explicitly permits a correctly controlled atomic CHECK widening in EXPAND**; this linter rejects it as unsupported rather than pretending all constraint drops require CONTRACT. Direct ADD NOT NULL with a constant default also remains outside this conservative subset. Use nullable EXPAND plus verified later enforcement. No new schema rule or baseline amendment is implied by a conservative rejection.

Existing-table ADD COLUMN now matches a complete closed scalar-type grammar (integer/text/UUID/JSONB/date/timestamp/NUMERIC/character types), optional explicit NULL, and only a simple constant default on non-protected tables. Protected history accepts only a plain nullable scalar without defaults or inline constraints. Serial/identity/generated columns, primary/unique keys, inline CHECK/FK and unsupported type/expression suffixes cannot hide implicit NOT NULL, backfill or index work behind an accepted prefix. Real constraints/defaults require their separate reviewed path. Missing and non-directory roots produce a structured FAIL/MIG000 JSON report when a writable --json path is provided.

Parser tests cover comments, literals, quoted identifiers and combined ALTER bypasses. Integration adds exact filename-phase extraction (a phase token inside the logical name cannot authorize another phase), object/duplicate-key metadata rejection, nested/unclassified member rejection, required CREATE evidence for a claimed new table, empty-phase checks and conservative rejection of expression/function calls outside structural/type forms. Function-based defaults/indexes and schema/programmatic expressions require reviewed support; the accepted subset is not a complete PostgreSQL parser or purity proof.

Actual native integration evidence: initial27 tests pass; independent review then found implicit column semantics, alternate CHECK syntax and missing-root reporting gaps. Their repairs pass30 tests with the new negative/positive controls and the positive CLI. The unchanged PHP wrapper's syntax check remains applicable. Initial inherited22-test proposal, its CRLF failure/repair and original artifact hashes are retained unchanged. Root integration changes are recorded in the execution handoff and provenance file. No migration was executed, and fixture metadata labels (size/backfill/rollout) are declared test inputs rather than actual telemetry. Owner review, schema drift, real grants/constraints, invalid-index recovery, lock measurements, failed-migration recording, forward rollback and rolling-window tests remain required. No shared CI hosted run or E0.04 acceptance is claimed.
