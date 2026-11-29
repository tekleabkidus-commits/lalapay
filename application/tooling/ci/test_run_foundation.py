import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from run_foundation import Lane, REQUIRED, aggregate, application_snapshot, execute_lane, plan, run, sha, read_scan_result


class FoundationRunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='lp-ci-')
        self.root = Path(self.temp.name)
        self.app = self.root / 'application'
        self.app.mkdir()
        (self.app / 'composer.lock').write_text('{}', encoding='utf-8')
        self.out = self.root / 'output'
        self.out.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def fake_lane(self, name, code='pass', **kwargs):
        return Lane(name, (sys.executable, '-c', code), self.app, 'Synthetic orchestration control.', **kwargs)

    def test_nested_artifact_cannot_hide_local_finding_or_grant_release(self):
        lane = self.fake_lane('secret_scan', scan_report=True)
        path = self.out/'scans'/'run.json'
        path.parent.mkdir()
        def adjudicate(outer, local, release):
            row = {'name': 'backend-built-artifact', 'status': outer,
                   'local_candidate': {'status': local}, 'intended_release': {'status': release}}
            path.write_text(json.dumps({'lane': 'secret_scan', 'status': outer,
                                        'results': [row], 'acceptance': 'NOT_GRANTED'}))
            pointer = json.dumps({'lane': 'secret_scan', 'status': outer, 'report': str(path)}).encode()
            return read_scan_result(lane, pointer, {'FAIL': 1, 'BLOCKED': 2}[outer], self.out)
        self.assertIn('scan_results', adjudicate('FAIL', 'FAIL', 'BLOCKED'))
        self.assertIn('reason', adjudicate('BLOCKED', 'FAIL', 'BLOCKED'))
        self.assertIn('reason', adjudicate('FAIL', 'FAIL', 'COMMAND_PASSED'))

    def test_backend_local_success_requires_scanner_receipt_and_retained_build(self):
        lane = self.fake_lane('secret_scan', scan_report=True)
        directory = self.out/'scans'
        build_dir = directory/'backend-candidate/build'
        build_dir.mkdir(parents=True)
        report = directory/'run.json'
        profile = json.loads((Path(__file__).resolve().parents[1]/'security/toolchain.json').read_bytes())['backend_candidate']
        archive = build_dir/'backend-runtime.tar.gz'
        archive.write_bytes(b'fixture archive')
        build = {**profile, 'provenance': 'LOCAL_UNSIGNED', 'revision': '1'*40, 'application_tree': '2'*40,
                 'artifact': archive.name, 'artifact_sha256': sha(archive.read_bytes()), 'production_packages': 1,
                 'composer_lock_sha256': sha(b'fixture lock')}
        (build_dir/'artifact.json').write_text(json.dumps(build))
        scan = {'status': 'COMMAND_PASSED', 'scanner_started': True, 'scanner_exit_code': 0,
                'finding_count': 0, 'findings': []}
        scanner = directory/'backend-local-candidate.result.json'
        scanner.write_text(json.dumps(scan))
        success = {'exit_code': 0, 'failure_type': None}
        for label, field in [('revision', 'revision'), ('final-revision', 'revision'), ('tree', 'application_tree')]:
            output = (build[field] + '\n').encode()
            (directory/f'backend-candidate-{label}.stdout').write_bytes(output)
            (directory/f'backend-candidate-{label}.command.json').write_text(json.dumps({
                **success, 'stdout_sha256': sha(output)}))
        for label in ('backend-local-candidate', 'backend-candidate-build'):
            (directory/f'{label}.command.json').write_text(json.dumps(success))
        (directory/'backend-candidate-lock.command.json').write_text(json.dumps({
            **success, 'stdout_sha256': build['composer_lock_sha256']}))
        local = {**scan, 'name': 'backend-local-candidate', 'regular_files': 12, 'build': build}

        def parse(candidate):
            rows = [{'name': 'backend-built-artifact', 'status': 'BLOCKED', 'local_candidate': candidate,
                     'intended_release': {'status': 'BLOCKED'}}, {'name': 'diff', 'status': 'FAIL'}]
            report.write_text(json.dumps({'lane': lane.name, 'status': 'FAIL', 'acceptance': 'NOT_GRANTED', 'results': rows}))
            pointer = json.dumps({'lane': lane.name, 'status': 'FAIL', 'report': str(report)}).encode()
            return read_scan_result(lane, pointer, 1, self.out)

        self.assertIn('scan_results', parse(local))
        self.assertIn('reason', parse({'status': 'COMMAND_PASSED'}))
        for key, value in [('scanner_started', False), ('scanner_exit_code', False), ('findings', ['fixture']),
                           ('regular_files', 0), ('build', {**build, 'revision': '3'*40})]:
            with self.subTest(key=key):
                self.assertIn('reason', parse({**local, key: value}))
        scanner.write_text(json.dumps({**scan, 'scanner_exit_code': 20}))
        self.assertIn('reason', parse(local))
        scanner.write_text(json.dumps(scan))
        archive.write_bytes(b'different archive')
        self.assertIn('reason', parse(local))
        archive.write_bytes(b'fixture archive')
        for label in ('revision', 'final-revision', 'tree'):
            command = directory/f'backend-candidate-{label}.command.json'
            original = json.loads(command.read_bytes())
            for field, value in [('exit_code', 1), ('stdout_sha256', 'a'*64)]:
                with self.subTest(command=label, field=field):
                    command.write_text(json.dumps({**original, field: value}))
                    self.assertIn('reason', parse(local))
            command.write_text(json.dumps(original))
        (directory/'backend-candidate-final-revision.stdout').write_text('4'*40)
        self.assertIn('reason', parse(local))

    def test_frontend_local_success_requires_four_complete_builds_and_never_releases(self):
        lane = self.fake_lane('secret_scan', scan_report=True)
        path = self.out/'scans'/'run.json'
        path.parent.mkdir()
        apps = ('agent-portal', 'backoffice', 'saas-admin', 'iframe-checkout')
        files = [{'path': name, 'bytes': 1, 'sha256': 'a'*64} for name in ('index.html', '.vite/manifest.json', 'assets/a.js')]
        seal = sha(json.dumps(files, sort_keys=True, separators=(',', ':')).encode())
        local = {'status': 'COMMAND_PASSED',
                 'build': {'provenance': 'LOCAL_UNSIGNED', 'revision': '0'*40, 'frontend_tree': '1'*40,
                           'lock_sha256': '2'*64, 'node_archive_sha256': '3'*64, 'image': 'sha256:'+'4'*64,
                           'tracked_files': 1, 'npm_content_sha512': ['5'*128],
                           'steps': [{'name': app, 'exit_code': 0, 'log_sha256': '6'*64} for app in ('npm-ci', *apps)]},
                 'apps': [{'name': 'frontend-local-'+app, 'status': 'COMMAND_PASSED', 'scanner_started': True,
                           'scanner_exit_code': 0, 'finding_count': 0, 'findings': [], 'files': files,
                           'files_sha256': seal} for app in apps]}
        def parse(candidate, release='BLOCKED'):
            artifact = {'name': 'current-frontend-build', 'status': 'BLOCKED', 'local_candidate': candidate,
                        'intended_release': {'status': release}}
            rows = [artifact, {'name': 'other-existing-failure', 'status': 'FAIL'}]
            path.write_text(json.dumps({'lane': lane.name, 'status': 'FAIL', 'acceptance': 'NOT_GRANTED', 'results': rows}))
            pointer = json.dumps({'lane': lane.name, 'status': 'FAIL', 'report': str(path)}).encode()
            return read_scan_result(lane, pointer, 1, self.out)
        self.assertIn('scan_results', parse(local))
        self.assertIn('reason', parse(local, 'COMMAND_PASSED'))
        for key in ('build', 'apps'):
            changed = copy.deepcopy(local)
            del changed[key]
            self.assertIn('reason', parse(changed))
        for field, value in [('status', 'FAIL'), ('files', []), ('finding_count', 1), ('files_sha256', 'f'*64)]:
            changed = copy.deepcopy(local)
            changed['apps'][0][field] = value
            self.assertIn('reason', parse(changed))

    def test_success_does_not_conceal_failed_or_missing_postgres_lane(self):
        rows = [{'name': name, 'status': 'COMMAND_PASSED'} for name in REQUIRED]
        self.assertEqual('COMMANDS_PASSED', aggregate(rows, []))
        for status in ['FAIL', 'BLOCKED', 'NOT_RUN', 'SKIPPED', 'unknown']:
            changed = copy.deepcopy(rows)
            next(r for r in changed if r['name'] == 'postgresql_integration')['status'] = status
            self.assertNotEqual('COMMANDS_PASSED', aggregate(changed, []))
        self.assertEqual('FAIL', aggregate(rows[:-1], []))
        self.assertEqual('FAIL', aggregate(rows + [rows[0]], []))
        self.assertEqual('FAIL', aggregate(rows, ['changed.php']))

    def test_fixed_plan_uses_actual_migrations_and_no_success_placeholders(self):
        with patch('run_foundation.shutil.which', return_value='php'):
            lanes = plan(self.root, self.out)
        self.assertEqual(REQUIRED, tuple(l.name for l in lanes))
        migration = next(l for l in lanes if l.name == 'migration_lint')
        self.assertIn(str(self.app / 'database/migrations'), migration.argv)
        self.assertNotIn('fixtures', ' '.join(migration.argv))
        unit = next(l for l in lanes if l.name == 'unit_feature')
        self.assertIn(str(self.out / 'phpunit-cache'), unit.argv)
        for name in ('postgresql_integration', 'security_tenant_tests', 'nonproduction_rehearsal'):
            lane = next(l for l in lanes if l.name == name)
            self.assertIsNone(lane.argv)
            self.assertTrue(lane.blocked_reason)
        for name in ('dependency_audit', 'secret_scan'):
            lane = next(l for l in lanes if l.name == name)
            self.assertIn('scan_gates.py', ' '.join(lane.argv))
            self.assertTrue(lane.scan_report)

    def test_missing_php_blocks_every_php_lane(self):
        with patch('run_foundation.shutil.which', return_value=None):
            lanes = plan(self.root, self.out)
        for name in ('unit_feature', 'architecture', 'static_analysis'):
            lane = next(lane for lane in lanes if lane.name == name)
            self.assertIsNone(lane.argv)
            self.assertIn('PHP executable unavailable', lane.blocked_reason)

    def test_nested_scanner_blocks_propagate_and_incomplete_reports_fail(self):
        directory = self.out / 'scans' / 'synthetic'; directory.mkdir(parents=True)
        path = directory / 'run.json'
        lane = next(l for l in plan(self.root, self.out) if l.name == 'dependency_audit')
        names = ['composer-lock-validation', 'composer-install', 'npm-ci', 'composer-audit', 'npm-audit', 'seeded-dependency-enforcement', 'frozen-frontend-comparison']
        for status, code in [('COMMAND_PASSED', 0), ('BLOCKED', 2), ('FAIL', 1)]:
            report = {'lane': lane.name, 'status': status, 'acceptance': 'NOT_GRANTED',
                      'results': [{'name': n, 'status': status} for n in names]}
            path.write_text(json.dumps(report))
            pointer = json.dumps({'lane': lane.name, 'status': status, 'report': str(path)}).encode()
            self.assertEqual(status, read_scan_result(lane, pointer, code, self.out)['status'])
            self.assertEqual('FAIL', read_scan_result(lane, pointer, 9, self.out)['status'])
        report.update(status='COMMAND_PASSED', results=[{'name': names[0], 'status': 'COMMAND_PASSED'}])
        path.write_text(json.dumps(report))
        pointer = json.dumps({'lane': lane.name, 'status': 'COMMAND_PASSED', 'report': str(path)}).encode()
        self.assertEqual('FAIL', read_scan_result(lane, pointer, 0, self.out)['status'])
        incomplete = {'lane': lane.name, 'status': 'COMMAND_PASSED', 'acceptance': 'NOT_GRANTED',
                      'results': [{'name': n, 'status': 'COMMAND_PASSED'} for n in names if n != 'frozen-frontend-comparison']}
        path.write_text(json.dumps(incomplete))
        clean_pointer = json.dumps({'lane': lane.name, 'status': 'COMMAND_PASSED', 'report': str(path)}).encode()
        self.assertEqual('FAIL', read_scan_result(lane, clean_pointer, 0, self.out)['status'])
        self.assertEqual('FAIL', read_scan_result(lane, b'not-json', 0, self.out)['status'])
        report['results'] *= 2; path.write_text(json.dumps(report))
        self.assertEqual('FAIL', read_scan_result(lane, pointer, 0, self.out)['status'])
        for name in (None, [], {}, 42, ''):
            report['results'] = [{'name': name, 'status': 'COMMAND_PASSED'}]
            path.write_text(json.dumps(report))
            self.assertEqual('FAIL', read_scan_result(lane, pointer, 0, self.out)['status'])

    def test_raw_log_bytes_preserve_crlf_unicode_and_non_utf8(self):
        raw = b'one\r\n' + 'two —'.encode() + b'\xff\n'
        row = execute_lane(self.fake_lane('unit_feature', f'import sys;sys.stdout.buffer.write({raw!r})'), self.out)
        self.assertEqual('COMMAND_PASSED', row['status'])
        self.assertEqual(raw, (self.out / row['log']).read_bytes())
        self.assertEqual(sha(raw), row['log_sha256'])

    def test_failure_records_exit_and_does_not_throw_away_output(self):
        row = execute_lane(self.fake_lane('architecture', 'print("counterexample");raise SystemExit(7)'), self.out)
        self.assertEqual(('FAIL', 7), (row['status'], row['exit_code']))
        self.assertIn(b'counterexample', (self.out / row['log']).read_bytes())

    def test_missing_executable_is_structured_failure(self):
        row = execute_lane(Lane('unit_feature', (str(self.root / 'absent-executable'),), self.app, 'Control.'), self.out)
        self.assertEqual('FAIL', row['status'])
        self.assertEqual('FileNotFoundError', row['error_type'])

    def test_timeout_is_failure_with_available_raw_output(self):
        row = execute_lane(self.fake_lane('unit_feature', 'import time;print("started",flush=True);time.sleep(20)', timeout_seconds=0.2), self.out)
        self.assertEqual('FAIL', row['status'])
        self.assertIsNone(row['exit_code'])
        self.assertIn(b'started', (self.out / row['log']).read_bytes())

    def test_blocked_lane_does_not_spawn_process(self):
        with patch('run_foundation.subprocess.run') as invoke:
            row = execute_lane(Lane('postgresql_integration', None, self.app, 'Control.', 'Unqualified.'), self.out)
        invoke.assert_not_called()
        self.assertEqual('BLOCKED', row['status'])
        self.assertNotIn('log', row)

    def test_continues_after_failure_and_preserves_earlier_runs(self):
        lanes = [self.fake_lane(n, 'raise SystemExit(4)' if n == 'unit_feature' else 'pass') for n in REQUIRED]
        with patch('run_foundation.plan', return_value=lanes):
            code, first = run(self.root, self.out)
            original = (first / 'run.json').read_bytes()
            second_code, second = run(self.root, self.out)
        self.assertEqual((1, 1), (code, second_code))
        self.assertNotEqual(first, second)
        self.assertEqual(original, (first / 'run.json').read_bytes())
        report = json.loads(original)
        self.assertEqual(list(REQUIRED), [r['name'] for r in report['results']])
        self.assertEqual('COMMAND_PASSED', report['results'][-1]['status'])
        self.assertEqual('NOT_GRANTED', report['acceptance'])

    def test_synthetic_all_commands_pass_is_not_stage_acceptance(self):
        with patch('run_foundation.plan', return_value=[self.fake_lane(n) for n in REQUIRED]):
            code, directory = run(self.root, self.out)
        report = json.loads((directory / 'run.json').read_bytes())
        self.assertEqual(0, code)
        self.assertEqual('COMMANDS_PASSED', report['status'])
        self.assertEqual('NOT_GRANTED', report['acceptance'])

    def test_input_mutation_blocks_even_if_commands_return_zero(self):
        lanes = [self.fake_lane(n) for n in REQUIRED]
        lanes[0] = self.fake_lane(REQUIRED[0], 'from pathlib import Path;Path("changed.php").write_text("changed")')
        with patch('run_foundation.plan', return_value=lanes):
            code, directory = run(self.root, self.out)
        report = json.loads((directory / 'run.json').read_bytes())
        self.assertEqual(1, code)
        self.assertEqual(['changed.php'], report['changed_application_inputs'])

    def test_snapshot_excludes_secrets_and_generated_dependencies(self):
        (self.app / '.env').write_text('synthetic-only', encoding='utf-8')
        (self.app / '.env.example').write_text('APP_ENV=local', encoding='utf-8')
        (self.app / 'vendor').mkdir()
        (self.app / 'vendor/ignored').write_text('dependency', encoding='utf-8')
        (self.app / '.phpunit.cache').mkdir()
        (self.app / '.phpunit.cache/test-results').write_text('generated', encoding='utf-8')
        files = application_snapshot(self.app)
        self.assertEqual({'.env.example', 'composer.lock'}, set(files))

    def test_protected_evidence_destination_and_incomplete_plan_reject(self):
        for folder in ['application', 'documentation', 'implementation-playbook-1.0.1', 'claude-codex-stage-kit-1.0.1']:
            with self.subTest(folder=folder), self.assertRaises(ValueError):
                run(self.root, self.root / folder / 'output')
        with patch('run_foundation.plan', return_value=[]), self.assertRaises(ValueError):
            run(self.root, self.out)

    def test_only_configured_root_phpstan_cache_is_generated(self):
        (self.app / 'phpstan.neon').write_text('parameters:\n    tmpDir: .phpstan-cache\n', encoding='utf-8')
        before = application_snapshot(self.app)
        cache = self.app / '.phpstan-cache'
        cache.mkdir()
        result = cache / 'resultCache.php'
        result.write_text('cold generated cache', encoding='utf-8')
        self.assertEqual(before, application_snapshot(self.app))
        result.write_text('warm regenerated cache', encoding='utf-8')
        self.assertEqual(before, application_snapshot(self.app))
        nested = self.app / 'app/.phpstan-cache'
        nested.mkdir(parents=True)
        (nested / 'source.php').write_text('source, not the configured cache', encoding='utf-8')
        self.assertIn('app/.phpstan-cache/source.php', application_snapshot(self.app))
        (self.app / 'phpstan.neon').write_text('changed config', encoding='utf-8')
        self.assertNotEqual(before['phpstan.neon'], application_snapshot(self.app)['phpstan.neon'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
