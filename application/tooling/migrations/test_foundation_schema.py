"""Authored schema/static negative controls; no PostgreSQL connection or migration execution."""
import hashlib, json, unittest
from pathlib import Path
import migration_lint as ml
import foundation_sql as fs
from test_migration_lint import meta

ROOT = Path(__file__).resolve().parents[2]
class FoundationSchema(unittest.TestCase):
    def test_all_actual_migrations_and_snapshot_agree(self):
        root = ROOT/'database/migrations'; chunks=[]
        phps = sorted(root.glob('*.php')); self.assertEqual(4,len(phps))
        for php in phps:
            sql=(root/'sql'/(php.stem+'.sql')).read_text(encoding='utf-8')
            metadata=json.loads((root/'metadata'/(php.stem+'.json')).read_text())
            self.assertEqual([],ml.lint(sql,metadata,php.read_text()),php.name)
            chunks.append('-- '+php.stem+'\n'+sql)
        expected='\n'.join(['-- Authored expected PostgreSQL schema; NOT a pg_dump or executed-state attestation.\n',*chunks])
        self.assertEqual(expected,(ROOT/'database/schema.sql').read_text())

    def test_only_exact_guard_bodies_and_privileges_are_admitted(self):
        for sql in fs.exact_statements():
            self.assertEqual([],ml.lint(sql,meta(sql)),sql)
        for sql in [fs.IMMUTABLE.replace('RAISE EXCEPTION','RETURN'),
                    fs.OUTBOX.replace("OLD.status = ''PUBLISHED''","TRUE"),
                    fs.OUTBOX.replace('NEW.payload,',''),
                    fs.trigger('audit_events').replace('forbid_foundation_mutation_v1','other'),
                    'GRANT SELECT, INSERT, UPDATE ON TABLE public.outbox_messages TO app_rw;',
                    'GRANT ALL ON TABLE public.audit_events TO app_rw;',
                    'CREATE FUNCTION arbitrary() RETURNS void LANGUAGE sql AS \'SELECT 1\';']:
            self.assertIn('MIG000',{e['rule'] for e in ml.lint(sql,meta(sql))},sql)

    def test_required_source_semantics_and_fixture_separation(self):
        sql=(ROOT/'database/schema.sql').read_text()
        self.assertNotIn('e0_test',sql); self.assertNotIn('E0_PROBE',sql)
        self.assertEqual(3,sql.count('tenant_id BIGINT'))
        self.assertEqual(3,sql.count('REFERENCES public.tenants(id)'))
        self.assertIn('tenant_id BIGINT NULL REFERENCES public.tenants(id)',sql)
        self.assertIn("('DEPOSIT','MANUAL_DEPOSIT','WITHDRAWAL')",sql)
        self.assertIn('ip INET NULL',sql)
        outbox=sql.split('CREATE TABLE IF NOT EXISTS public.outbox_messages (')[1].split(');')[0]
        self.assertNotIn('correlation_id',outbox)
        for table in ('audit_events','transaction_state_events','outbox_messages'):
            self.assertIn(f'GRANT SELECT, INSERT ON TABLE public.{table} TO app_rw;',sql)
            self.assertNotIn(f'GRANT UPDATE ON TABLE public.{table}',sql)
        fixture=(ROOT/'tests/Support/Foundation/install.sql').read_text()
        self.assertIn('UNIQUE (tenant_id, id)',fixture)
        self.assertIn('REFERENCES public.tenants(id)',fixture)

    def test_unknown_default_functions_still_fail(self):
        for call in ['pg_sleep(1)','now(1)','gen_random_uuid(1)','dangerous()']:
            sql=f'CREATE TABLE IF NOT EXISTS audit_events (created_at TIMESTAMPTZ DEFAULT {call});'
            self.assertIn('MIG000',{e['rule'] for e in ml.lint(sql,meta(sql))})

if __name__=='__main__': unittest.main()
