"""Every database/11 section4 rule has a negative fixture and supported positive control."""
from __future__ import annotations
import copy
import hashlib
import unittest
import contextlib
import io
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
import migration_lint as ml


def meta(sql, phase='EXPAND'):
    return {'schema_version':1,'migration_id':f'2026_09_09_000001_{phase.lower()}_example',
            'phase':phase,'sql_sha256':hashlib.sha256(sql.encode()).hexdigest(),
            'logical_change':'A single declared fixture change','transactional':True,
            'idempotency':{'retry_safe':True,'strategy':'PostgreSQL IF NOT EXISTS or named runner preflight'},
            'rollback':{'strategy':'forward_only','previous_binary_compatibility':'Old binaries retain their existing columns and shapes'},
            'compatibility':{'queue_payloads':'UNCHANGED','old_reader_behavior':'No existing writer or reader contracts are changed'},
            'tables':{'agents':{'size':'small','size_evidence':'fixture:100 rows'},
                      'audit_events':{'size':'new','size_evidence':'fixture:new table'}},
            'contract':{'enabled_release_sequence':1,'fully_deployed_release_sequence':2,'current_release_sequence':3,
                        'zero_old_shape_reads_writes':True,'telemetry_evidence':'fixture:full-release zero counters','fully_deployed_evidence':'fixture:all-web-and-workers-release2'}}


def plan(verified=True):
    return {'nullable_expand_migration':'2026_09_01_000001_expand_optional_display',
            'verified_complete':verified,'completion_evidence':'fixture:completion query',
            'execution':'OUTSIDE_DEPLOY','batch_size':100,'idempotent':True,'resumable':True,
            'command':'backfill-agent-display --after-id=<cursor> --limit=100','progress_table':'migration_backfill_progress'}


class MigrationRules(unittest.TestCase):
    def bad(self,sql,code,metadata=None):
        errors=ml.lint(sql,metadata or meta(sql))
        self.assertIn(code,{e['rule'] for e in errors},errors)

    def good(self,sql,metadata=None):
        m=metadata or meta(sql)
        self.assertEqual([],ml.lint(sql,m,ml.php_wrapper(m['migration_id'],m['transactional'],sql)))

    def test_rule01_all_floating_money_types_rejected(self):
        for data_type in ['float4','float8','real','double precision','FLOAT','float(24)']:
            with self.subTest(data_type=data_type):
                self.bad(f'CREATE TABLE IF NOT EXISTS audit_events (amount {data_type});','MIG001')

    def test_rule01_exact_numeric_positive(self):
        self.good('CREATE TABLE IF NOT EXISTS audit_events (amount NUMERIC(18,2) NOT NULL);')

    def test_rule02_native_enum_rejected(self):
        self.bad("CREATE TYPE status AS ENUM ('OPEN','DONE');",'MIG002')

    def test_rule02_text_check_positive(self):
        self.good("CREATE TABLE IF NOT EXISTS audit_events (status TEXT CHECK (status IN ('OPEN','DONE')));")

    def test_rule03_every_protected_name_and_snapshot_wildcard(self):
        for table in sorted(ml.PROTECTED | {'future_financial_snapshot_rows','snapshots_snapshot_archive'}):
            for sql in [f'UPDATE {table} SET amount=0;',f'DELETE FROM {table};',
                        f'TRUNCATE {table};',f'DROP TABLE IF EXISTS {table};',
                        f'ALTER TABLE {table} DROP COLUMN IF EXISTS amount;']:
                with self.subTest(table=table,sql=sql):self.bad(sql,'MIG003')

    def test_rule03_nullable_additive_history_positive(self):
        sql='ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS safe_note TEXT;'
        m=meta(sql);m['tables']['audit_events']['size']='small'
        self.good(sql,m)

    def test_rule04_large_plain_index_and_transactional_concurrent_rejected(self):
        for concurrent,transactional in [('',True),('CONCURRENTLY ',True)]:
            sql=f'CREATE INDEX {concurrent}IF NOT EXISTS ix_agents_display ON agents (display_name);'
            m=meta(sql);m['tables']['agents']['size']='large';m['transactional']=transactional
            m['indexes']={'ix_agents_display':{'table':'agents','consumer_query':'fixture:agent roster','invalid_index_recovery':'fixture:catalog check and same-index drop/retry'}}
            self.bad(sql,'MIG004',m)

    def test_rule04_large_concurrent_idempotent_positive(self):
        sql='CREATE INDEX CONCURRENTLY IF NOT EXISTS ix_agents_display ON agents (display_name);'
        m=meta(sql);m['tables']['agents']['size']='large';m['transactional']=False
        m['indexes']={'ix_agents_display':{'table':'agents','consumer_query':'fixture:agent roster','invalid_index_recovery':'fixture:catalog check and same-index drop/retry'}}
        self.good(sql,m)

    def test_concurrent_index_is_the_only_statement_sent_by_the_wrapper(self):
        concurrent = 'CREATE UNIQUE INDEX CONCURRENTLY IF NOT EXISTS ix_agents_ref ON agents (external_ref);'
        add_column = 'ALTER TABLE agents ADD COLUMN IF NOT EXISTS note TEXT;'
        index_metadata = {'table': 'agents', 'consumer_query': 'fixture:public lookup',
                          'invalid_index_recovery': 'fixture:index inspection before retry'}
        for sql in (add_column + concurrent, concurrent + add_column, concurrent + concurrent):
            with self.subTest(sql=sql):
                declaration = meta(sql)
                declaration.update(transactional=False, indexes={'ix_agents_ref': index_metadata})
                self.bad(sql, 'MIG004', declaration)

        sql = '-- a comment; contains no command\n' + concurrent + ' /* trailing; comment */ ;'
        declaration = meta(sql)
        declaration.update(transactional=False, indexes={'ix_agents_ref': index_metadata})
        self.good(sql, declaration)

    def test_rule05_contract_without_lag_or_telemetry_rejected(self):
        sql='ALTER TABLE agents DROP COLUMN IF EXISTS old_display;'
        m=meta(sql,'CONTRACT');m['contract']['enabled_release_sequence']=3
        self.bad(sql,'MIG005',m)
        m=meta(sql,'CONTRACT');m['contract']['telemetry_evidence']=''
        self.bad(sql,'MIG005',m)
        sql='ALTER TABLE agents DROP CONSTRAINT IF EXISTS ck_status;'
        self.bad(sql,'MIG005')

    def test_rule05_lagged_nonhistory_contract_positive(self):
        sql='ALTER TABLE agents DROP COLUMN IF EXISTS old_display;'
        self.good(sql,meta(sql,'CONTRACT'))

    def test_rule06_direct_not_null_and_unverified_backfill_rejected(self):
        self.bad('ALTER TABLE agents ADD COLUMN IF NOT EXISTS display_name TEXT NOT NULL;','MIG006')
        sql='ALTER TABLE agents ALTER COLUMN display_name SET NOT NULL;'
        self.bad(sql,'MIG006',meta(sql,'CONTRACT'))

    def test_rule06_staged_backfill_then_not_null_positive(self):
        sql='ALTER TABLE agents ALTER COLUMN display_name SET NOT NULL;'
        m=meta(sql,'CONTRACT');m['backfills']={'agents.display_name':plan()}
        self.good(sql,m)

    def test_rule07_inplace_renames_rejected(self):
        for sql in ['ALTER TABLE agents RENAME COLUMN display_name TO name;', 'ALTER TABLE agents RENAME TO agent_roster;']:
            self.bad(sql,'MIG007')

    def test_rule07_add_new_column_positive(self):
        self.good('ALTER TABLE agents ADD COLUMN IF NOT EXISTS next_display_name TEXT;')

    def test_rule08_large_fk_and_same_migration_validation_rejected(self):
        sql='ALTER TABLE agents ADD CONSTRAINT fk_agents_tenant FOREIGN KEY (tenant_id) REFERENCES tenants (id);'
        m=meta(sql);m['tables']['agents']['size']='large';m['constraint_guards']={'agents.fk_agents_tenant':'fixture:catalog preflight'}
        self.bad(sql,'MIG008',m)
        sql=sql[:-1]+' NOT VALID; ALTER TABLE agents VALIDATE CONSTRAINT fk_agents_tenant;'
        m=meta(sql);m['tables']['agents']['size']='large';m['constraint_guards']={'agents.fk_agents_tenant':'fixture:catalog preflight'};m['validation_evidence']={'agents.fk_agents_tenant':'fixture:prior migration'}
        self.bad(sql,'MIG008',m)

    def test_rule08_separate_large_validation_and_not_null_positive(self):
        sql='ALTER TABLE agents ADD CONSTRAINT fk_agents_tenant FOREIGN KEY (tenant_id) REFERENCES tenants (id) NOT VALID;'
        m=meta(sql);m['tables']['agents']['size']='large';m['constraint_guards']={'agents.fk_agents_tenant':'fixture:catalog preflight'}
        self.good(sql,m)
        sql='ALTER TABLE agents VALIDATE CONSTRAINT fk_agents_tenant;'
        m=meta(sql);m['tables']['agents']['size']='large';m['validation_evidence']={'agents.fk_agents_tenant':'fixture:prior NOT VALID migration and measured run'}
        self.good(sql,m)
        sql='ALTER TABLE agents ALTER COLUMN display_name SET NOT NULL;'
        m=meta(sql,'CONTRACT');m['tables']['agents']['size']='large';m['backfills']={'agents.display_name':plan()}
        m['not_null_validation']={'agents.display_name':{'check_constraint':'ck_display_not_null','not_valid_migration':'expand_check','validated_migration':'expand_validate','measurement_evidence':'fixture:lock-duration measurement'}}
        self.good(sql,m)

    def test_rule09_deploy_dml_and_unbounded_plan_rejected(self):
        self.bad("UPDATE agents SET display_name = 'backfilled';",'MIG009')
        sql='ALTER TABLE agents ADD COLUMN IF NOT EXISTS next_display_name TEXT;'
        m=meta(sql);m['backfills']={'agents.next_display_name':plan(False)};m['backfills']['agents.next_display_name']['batch_size']=0
        self.bad(sql,'MIG009',m)

    def test_rule09_nullable_expand_with_external_bounded_plan_positive(self):
        sql='ALTER TABLE agents ADD COLUMN IF NOT EXISTS next_display_name TEXT;'
        m=meta(sql);m['backfills']={'agents.next_display_name':plan(False)}
        self.good(sql,m)

    def test_dynamic_unclassified_or_down_mutating_php_rejected(self):
        sql='CREATE TABLE IF NOT EXISTS audit_events (id BIGINT);';m=meta(sql)
        self.assertEqual([],ml.lint(sql,m,ml.php_wrapper(m['migration_id'])))
        for php in [ml.php_wrapper(m['migration_id']).replace('DB::unprepared($sql);',"DB::unprepared(request('sql'));"),
                    ml.php_wrapper(m['migration_id']).replace("throw new LogicException('Forward-only migration; recover with a new reviewed migration.');", "DB::unprepared('DROP TABLE audit_events');")]:
            self.assertIn('MIG000',{e['rule'] for e in ml.lint(sql,m,php)})
        self.bad('DO $$ BEGIN EXECUTE dangerous_sql; END $$;','MIG000')
        m=meta(sql);del m['phase'];self.bad(sql,'MIG000',m)

    def test_comments_literals_and_quoted_identifiers_do_not_hide_mutation(self):
        self.good("CREATE TABLE IF NOT EXISTS audit_events (note TEXT DEFAULT 'UPDATE; real DROP TABLE');")
        self.bad('UPDATE /* review */ "audit_events" SET note=\'x\';','MIG003')
        self.bad('ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS note TEXT, DROP COLUMN amount;','MIG000')

    def test_schema_phase_and_rollback_metadata_required(self):
        sql='CREATE TABLE IF NOT EXISTS audit_events (id BIGINT);';m=meta(sql)
        m['rollback']['strategy']='destructive_down';self.bad(sql,'MIG010',m)
        m=meta(sql,'ENABLE');self.bad(sql,'MIG000',m)
        m=meta(sql);m['sql_sha256']='0'*64;self.bad(sql,'MIG000',m)

    def test_new_constraint_name_cannot_hide_existing_status_narrowing(self):
        sql="ALTER TABLE agents ADD CONSTRAINT ck_new_status CHECK (status IN ('ACTIVE'));"
        m=meta(sql);m['constraint_guards']={'agents.ck_new_status':'fixture:catalog preflight'}
        self.bad(sql,'MIG005',m)

    def test_filename_phase_cannot_be_hidden_in_logical_name(self):
        sql='ALTER TABLE agents DROP COLUMN IF EXISTS old_display;'
        m=meta(sql,'CONTRACT');m['migration_id']='2026_09_09_000001_expand_named_contract_change'
        self.bad(sql,'MIG000',m)

    def test_new_table_label_cannot_bypass_large_existing_index_controls(self):
        sql='CREATE INDEX IF NOT EXISTS ix_agents_display ON agents (display_name);'
        m=meta(sql);m['tables']['agents']['size']='new'
        m['indexes']={'ix_agents_display':{'table':'agents','consumer_query':'fixture:roster'}}
        self.bad(sql,'MIG000',m);self.bad(sql,'MIG004',m)

    def test_empty_expand_and_ungated_empty_contract_rejected(self):
        self.bad('-- no SQL\n','MIG000')
        m=meta('','CONTRACT');m['contract']={};self.bad('','MIG005',m)
        m=meta('','TOLERATE');self.good('',m)
        m=meta('','ENABLE');m['tolerate_fleet_evidence']='fixture:every web and worker';self.good('',m)

    def test_contract_requires_schema_cleanup_even_with_complete_release_evidence(self):
        for sql in ('', ' \n', '-- deferred cleanup\n', '; /* no schema change */ ;'):
            with self.subTest(sql=sql):
                self.bad(sql, 'MIG000', meta(sql, 'CONTRACT'))
        sql = 'ALTER TABLE agents DROP COLUMN IF EXISTS previous_name;'
        self.good(sql, meta(sql, 'CONTRACT'))

    def test_metadata_only_wrappers_bind_the_reviewed_bytes_and_phase(self):
        for phase in ('TOLERATE', 'ENABLE'):
            sql = '-- staged release gate\n/* no schema changes */ ;\n'
            m = meta(sql, phase)
            m['tolerate_fleet_evidence'] = 'fixture: web and workers'
            wrapper = ml.php_wrapper(m['migration_id'], sql=sql)
            self.assertEqual([], ml.lint(sql, m, wrapper))
            self.assertNotIn('DB::unprepared', wrapper)
            self.assertIn(m['sql_sha256'], wrapper)
            empty_wrapper = ml.php_wrapper(m['migration_id'])
            self.assertIn('MIG000', {e['rule'] for e in ml.lint(sql, m, empty_wrapper)})
            expand_stem = meta(sql)['migration_id']
            old_wrapper = ml.php_wrapper(expand_stem).replace(expand_stem, m['migration_id'])
            self.assertIn('MIG000', {e['rule'] for e in ml.lint(sql, m, old_wrapper)})
            with self.assertRaises(ValueError):
                ml.php_wrapper(m['migration_id'], sql='CREATE TABLE example (id bigint);')
            if phase == 'ENABLE':
                del m['tolerate_fleet_evidence']
                self.assertIn('MIG010', {e['rule'] for e in ml.lint(sql, m, wrapper)})

    @unittest.skipUnless(shutil.which('php'), 'PHP CLI required to execute the generated wrapper')
    def test_generated_gate_up_rejects_changed_bytes_before_dispatch(self):
        # No DB facade exists in this process. Any SQL dispatch fails the positive control.
        run_up = (r'namespace Illuminate\Database\Migrations { class Migration {} } '
                  r'namespace { $gate = require $argv[1]; $gate->up(); }')
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'sql').mkdir()
            for phase, sql in [('TOLERATE', ''), ('ENABLE', '-- reviewed gate\n')]:
                stem = meta(sql, phase)['migration_id']
                wrapper = root / (stem + '.php')
                companion = root / 'sql' / (stem + '.sql')
                wrapper.write_text(ml.php_wrapper(stem, sql=sql), encoding='utf-8')
                companion.write_bytes(sql.encode('utf-8'))
                command = ['php', '-r', run_up, str(wrapper)]
                positive = subprocess.run(command, capture_output=True, text=True)
                self.assertEqual(0, positive.returncode, positive.stdout + positive.stderr)
                companion.write_bytes(b'-- changed bytes\n')
                changed = subprocess.run(command, capture_output=True, text=True)
                self.assertNotEqual(0, changed.returncode)
                self.assertIn('Metadata-only migration companion digest differs.', changed.stdout + changed.stderr)
                companion.unlink()
                missing = subprocess.run(command, capture_output=True, text=True)
                self.assertNotEqual(0, missing.returncode)
                self.assertIn('Missing immutable migration SQL companion.', missing.stdout + missing.stderr)

    def test_function_calls_are_unsupported_not_assumed_pure(self):
        for sql in ["CREATE TABLE IF NOT EXISTS audit_events (note TEXT DEFAULT pg_read_file('/path'));",
                    'ALTER TABLE agents ADD COLUMN IF NOT EXISTS note TEXT DEFAULT custom.mutate();',
                    'CREATE INDEX IF NOT EXISTS ix_agents_display ON agents (custom.touch(display_name));']:
            with self.subTest(sql=sql):self.bad(sql,'MIG000')
        self.good("CREATE TABLE IF NOT EXISTS audit_events (note TEXT DEFAULT 'custom.mutate()');")

    def test_cli_rejects_nonobject_duplicate_and_unclassified_members(self):
        sql='CREATE TABLE IF NOT EXISTS audit_events (id BIGINT);';m=meta(sql)
        with tempfile.TemporaryDirectory(prefix='e004-cli-') as d:
            root=Path(d);(root/'sql').mkdir();(root/'metadata').mkdir()
            (root/(m['migration_id']+'.php')).write_text(ml.php_wrapper(m['migration_id']),encoding='utf-8')
            (root/'sql'/(m['migration_id']+'.sql')).write_bytes(sql.encode())
            mp=root/'metadata'/(m['migration_id']+'.json')
            for bad in ['[]',json.dumps(m)[:-1]+',"phase":"CONTRACT"}']:
                mp.write_text(bad,encoding='utf-8')
                with contextlib.redirect_stdout(io.StringIO()) as output:code=ml.main([str(root)])
                self.assertEqual(1,code);self.assertEqual('FAIL',json.loads(output.getvalue())['result'])
            mp.write_text(json.dumps(m),encoding='utf-8')
            for name in ['nested/hidden.php','sql/unclassified.txt','manual.sql']:
                p=root/name;p.parent.mkdir(exist_ok=True);p.write_text('unclassified',encoding='utf-8')
                with contextlib.redirect_stdout(io.StringIO()) as output:code=ml.main([str(root)])
                self.assertEqual(1,code);self.assertIn('Unclassified or nested',output.getvalue());p.unlink()
            with contextlib.redirect_stdout(io.StringIO()) as output:code=ml.main([str(root)])
            self.assertEqual(0,code)

    def test_implicit_column_constraints_and_generation_rejected(self):
        for table,size in [('audit_events','small'),('agents','large')]:
            for definition in ['BIGINT GENERATED ALWAYS AS IDENTITY','BIGSERIAL','SMALLSERIAL','BIGINT PRIMARY KEY','TEXT UNIQUE','TEXT CHECK (note IS NULL)','TEXT CONSTRAINT ck_inline CHECK (note IS NULL)','TEXT GENERATED ALWAYS AS (note) STORED']:
                sql=f'ALTER TABLE {table} ADD COLUMN IF NOT EXISTS note {definition};';m=meta(sql);m['tables'][table]['size']=size
                with self.subTest(table=table,definition=definition):
                    self.bad(sql,'MIG000',m)
                    if table=='audit_events':self.bad(sql,'MIG003',m)
        self.good("ALTER TABLE agents ADD COLUMN IF NOT EXISTS safe_note TEXT DEFAULT 'PRIMARY KEY IDENTITY BIGSERIAL';")
        for data_type in ['TEXT','BIGINT','NUMERIC(18,2)','TIMESTAMPTZ','UUID','JSONB','VARCHAR(50)']:
            with self.subTest(data_type=data_type):self.good(f'ALTER TABLE agents ADD COLUMN IF NOT EXISTS safe_value {data_type} NULL;')

    def test_existing_check_semantics_not_inferred_from_spelling(self):
        for expression in ["status IN ('ACTIVE')","status = 'ACTIVE'","status = 'ACTIVE' OR status = 'PAUSED'","NOT (status <> 'ACTIVE')","counter >= 0"]:
            sql=f'ALTER TABLE agents ADD CONSTRAINT ck_next CHECK ({expression}) NOT VALID;';m=meta(sql);m['constraint_guards']={'agents.ck_next':'fixture:preflight'}
            with self.subTest(expression=expression):self.bad(sql,'MIG005',m)
        sql='ALTER TABLE agents ADD CONSTRAINT ck_note CHECK (note IS NOT NULL) NOT VALID;';m=meta(sql);m['tables']['agents']['size']='large';m['constraint_guards']={'agents.ck_note':'fixture:preflight'};self.good(sql,m)

    def test_missing_or_file_root_produces_failed_json(self):
        with tempfile.TemporaryDirectory(prefix='e004-root-') as d:
            base=Path(d);file=base/'not-a-directory';file.write_text('fixture',encoding='utf-8')
            for root in [base/'missing',file]:
                report=base/(root.name+'-report.json')
                with contextlib.redirect_stdout(io.StringIO()) as output:code=ml.main([str(root),'--json',str(report)])
                self.assertEqual(1,code);saved=json.loads(report.read_text(encoding='utf-8'));self.assertEqual('FAIL',saved['result']);self.assertEqual('MIG000',saved['migrations'][0]['errors'][0]['rule']);self.assertEqual(saved,json.loads(output.getvalue()))


if __name__=='__main__':unittest.main()
