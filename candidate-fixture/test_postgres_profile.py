"""Inert PG17 configuration rendering. No fixture, credentials, SQL or sockets."""
from dataclasses import replace
import unittest

from native_metadata import NativeMetadataFailure
from postgres_profile import prepare_postgres_pdo_input, prepare_postgres_profile
from test_native_metadata import plan


class PostgresProfileTests(unittest.TestCase):
    def setUp(self):
        self.plan = plan()
        self.prefix = 'lp_' + self.plan.run_id
        self.root = self.plan.approved_root + '/' + self.plan.run_id

    def test_server_profile_binds_lease_and_admits_only_five_exact_tls_tuples(self):
        profile = prepare_postgres_profile(self.plan, consumer='db.runtime', phase='TEST')
        config = dict(line.split(' = ', 1) for line in profile.server_config.splitlines())
        self.assertEqual(config['listen_addresses'], "'127.0.0.1'")
        self.assertEqual(config['unix_socket_directories'], "''")
        self.assertEqual(config['ssl'], "'on'")
        self.assertEqual(config['ssl_min_protocol_version'], "'TLSv1.2'")
        self.assertEqual(config['hba_file'], f"'{self.root}/pg_hba.conf'")
        self.assertEqual(config['ssl_cert_file'], f"'{self.root}/public-trust/server.crt'")
        self.assertEqual(config['ssl_key_file'], f"'{self.root}/leases/tls-server/private'")
        lines = profile.hba_config.splitlines()
        self.assertEqual(lines[:6], [
            'local replication all reject', 'local all all reject',
            'host replication all 0.0.0.0/0 reject', 'host replication all ::/0 reject',
            'hostnossl all all 0.0.0.0/0 reject', 'hostnossl all all ::/0 reject',
        ])
        self.assertEqual(lines[-2:], ['host all all 0.0.0.0/0 reject', 'host all all ::/0 reject'])
        self.assertEqual(len(lines[6:-2]), 5)
        expected = [(self.prefix, self.prefix + '_' + r) for r in ('admin','rw','migrate','ro')]
        expected += [('postgres', self.prefix + '_admin')]
        self.assertEqual(set(lines[6:-2]), {
            f'hostssl {db} {role} 127.0.0.1/32 scram-sha-256' for db, role in expected})

    def test_client_profiles_select_admitted_roles_and_verify_the_per_run_endpoint(self):
        for consumer, suffix, phases in [('db.provision','admin',('PROVISION','TEARDOWN')),
                                         ('db.migrate','migrate',('PROVISION','TEST')),
                                         ('db.runtime','rw',('TEST',)), ('db.readonly','ro',('TEST',))]:
            for phase in phases:
                with self.subTest(consumer=consumer, phase=phase):
                    p = prepare_postgres_profile(self.plan, consumer=consumer, phase=phase)
                    self.assertEqual(dict(p.public_client_parameters), {
                        'host':'pg-' + self.plan.run_id + '.fixture.invalid','hostaddr':'127.0.0.1','port':'5432',
                        'user':self.prefix + '_' + suffix,'dbname':self.prefix,'sslmode':'verify-full',
                        'sslrootcert':self.root+'/public-trust/ca.crt','ssl_min_protocol_version':'TLSv1.2',
                        'gssencmode':'disable','sslcertmode':'disable','require_auth':'scram-sha-256',
                        'passfile':'/dev/null'})
        admin = prepare_postgres_profile(self.plan, consumer='db.provision', phase='PROVISION', maintenance=True)
        self.assertEqual(dict(admin.public_client_parameters)['dbname'], 'postgres')

    def test_unbound_consumers_unadmitted_phases_and_maintenance_access_deny(self):
        for consumer, phase, maintenance in [('db.loader','TEST',False), ('db.runtime','PROVISION',False),
                                             ('db.provision','TEST',False), ('db.initdb','INITDB',False),
                                             ('db.migrate','PROVISION',True), ('db.provision','PROVISION',1),
                                             (None,'TEST',False), ('db.runtime',[] ,False)]:
            with self.subTest(consumer=consumer, phase=phase, maintenance=maintenance), self.assertRaises(ValueError):
                prepare_postgres_profile(self.plan, consumer=consumer, phase=phase, maintenance=maintenance)

    def test_wrong_run_or_unsealed_native_identity_denies_before_rendering(self):
        for changed in (replace(self.plan, run_id='b'*32), replace(self.plan, approved_root="bad'root"),
                        replace(self.plan, contract_sha256='f'*64)):
            with self.assertRaises(NativeMetadataFailure):
                prepare_postgres_profile(changed, consumer='db.runtime', phase='TEST')

    def test_pdo_boundary_preserves_entire_public_profile_for_each_admitted_target(self):
        for client, phase, maintenance in (
            ('db.provision', 'PROVISION', False), ('db.provision', 'PROVISION', True),
            ('db.provision', 'TEARDOWN', False), ('db.provision', 'TEARDOWN', True),
            ('db.migrate', 'PROVISION', False), ('db.migrate', 'TEST', False),
            ('db.runtime', 'TEST', False), ('db.readonly', 'TEST', False),
        ):
            with self.subTest(client=client, phase=phase, maintenance=maintenance):
                admitted = dict(prepare_postgres_profile(
                    self.plan, consumer=client, phase=phase, maintenance=maintenance
                ).public_client_parameters)
                pdo = prepare_postgres_pdo_input(
                    self.plan, dict(reversed(admitted.items())), consumer=client, phase=phase, maintenance=maintenance
                )
                self.assertTrue(pdo.dsn.startswith('pgsql:'))
                fields = dict(item.split('=', 1) for item in pdo.dsn.removeprefix('pgsql:').split(';'))
                self.assertNotIn('user', fields)
                self.assertEqual({**fields, 'user': pdo.username}, admitted)

    def test_pdo_boundary_denies_missing_added_changed_and_rebound_parameters(self):
        admitted = dict(prepare_postgres_profile(self.plan, consumer='db.runtime', phase='TEST').public_client_parameters)
        changed = {
            'hostaddr': '127.0.0.2', 'ssl_min_protocol_version': 'TLSv1.1',
            'gssencmode': 'prefer', 'sslcertmode': 'allow', 'require_auth': 'none',
            'passfile': '/unapproved-file', 'sslmode': 'require', 'sslrootcert': '/other/ca.crt',
            'host': 'other.fixture.invalid', 'user': self.prefix + '_ro', 'dbname': 'postgres',
            'port': '5432;service=override',
        }
        for key, value in changed.items():
            missing = {k: v for k, v in admitted.items() if k != key}
            for supplied in (missing, {**admitted, key: value}):
                with self.subTest(key=key), self.assertRaisesRegex(ValueError, '^PDO_PROFILE_MISMATCH$'):
                    prepare_postgres_pdo_input(self.plan, supplied, consumer='db.runtime', phase='TEST')
        for added_key in ('password', 'service', 'options'):
            with self.subTest(key=added_key), self.assertRaisesRegex(ValueError, '^PDO_PROFILE_MISMATCH$'):
                prepare_postgres_pdo_input(self.plan, {**admitted, added_key: None}, consumer='db.runtime', phase='TEST')
        for consumer, phase, maintenance in (
            ('db.readonly', 'TEST', False), ('db.runtime', 'PROVISION', False), ('db.runtime', 'TEST', True)
        ):
            with self.subTest(consumer=consumer, phase=phase, maintenance=maintenance), self.assertRaises(ValueError):
                prepare_postgres_pdo_input(self.plan, admitted, consumer=consumer, phase=phase, maintenance=maintenance)


if __name__ == '__main__':
    unittest.main()
