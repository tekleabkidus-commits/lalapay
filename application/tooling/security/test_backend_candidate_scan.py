import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

import scan_gates as gates


class BackendCandidateScanTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.workspace = Path(self.temp.name)
        self.out = self.workspace/'out'
        self.out.mkdir()
        self.cache = self.workspace/'work/scans/tools/backend-dist'
        self.cache.mkdir(parents=True)
        self.provenance = self.cache/'provenance.json'
        self.provenance.write_bytes(b'benign fixture')
        self.pin = {'image': 'sha256:' + '4'*64,
                    'distribution_provenance_sha256': gates.sha(self.provenance.read_bytes())}
        profile = patch.dict(gates.PIN, backend_candidate=self.pin)
        profile.start()
        self.addCleanup(profile.stop)
        self.entries = [('composer.lock', b'{}'), ('vendor/composer/installed.json', b'{}'),
                        ('vendor/example/package/data', b'benign vendor bytes')]
        self.wrong_hash = False

    def build_command(self, argv, cwd, out, label, **kwargs):
        if label in ('backend-candidate-revision', 'backend-candidate-final-revision'):
            return 0, b'1'*40, {}
        if label == 'backend-candidate-tree':
            return 0, b'2'*40, {}
        if label == 'backend-candidate-lock':
            return 0, b'{}', {}
        self.assertEqual('backend-candidate-build', label)
        self.assertEqual(self.workspace, cwd)
        self.assertIn(self.pin['image'], argv)
        directory = Path(argv[argv.index('--output')+1])
        directory.mkdir()
        archive = directory/'backend-runtime.tar.gz'
        with tarfile.open(archive, 'w:gz') as tar:
            for name, data in self.entries:
                member = tarfile.TarInfo(name)
                member.size = len(data)
                tar.addfile(member, io.BytesIO(data))
        gates.save(directory/'artifact.json', {
            'revision': '1'*40, 'application_tree': '2'*40, 'artifact': archive.name,
            'provenance': 'LOCAL_UNSIGNED', 'image': self.pin['image'],
            'distribution_provenance_sha256': self.pin['distribution_provenance_sha256'],
            'composer_lock_sha256': gates.sha(b'{}'), 'production_packages': 1,
            'artifact_sha256': '0'*64 if self.wrong_hash else gates.sha(archive.read_bytes())})
        return 0, b'', {}

    def scan(self):
        return gates.scan_backend_candidate(self.workspace, self.out, Path('scanner-fixture'))

    def test_missing_build_input_stays_blocked(self):
        self.provenance.unlink()
        with patch.object(gates, 'run_command') as command:
            row = self.scan()
        command.assert_not_called()
        self.assertEqual('BLOCKED', row['local_candidate']['status'])
        self.assertEqual('BLOCKED', row['status'])

    def test_wrong_seal_fails_before_build(self):
        self.provenance.write_bytes(b'changed')
        with patch.object(gates, 'run_command') as command:
            row = self.scan()
        command.assert_not_called()
        self.assertEqual('FAIL', row['status'])

    def test_linked_provenance_fails_before_any_build(self):
        original = self.cache/'regular'
        self.provenance.rename(original)
        self.provenance.symlink_to(original)
        with patch.object(gates, 'run_command') as command:
            row = self.scan()
        command.assert_not_called()
        self.assertEqual('FAIL', row['status'])

    def test_changed_archive_is_never_scanned(self):
        self.wrong_hash = True
        with patch.object(gates, 'run_command', side_effect=self.build_command), patch.object(gates, 'scan_target') as scan:
            row = self.scan()
        scan.assert_not_called()
        self.assertEqual('FAIL', row['status'])

    def test_initial_archive_must_contain_locked_vendor(self):
        self.entries = self.entries[:1]
        with patch.object(gates, 'run_command', side_effect=self.build_command), patch.object(gates, 'scan_target') as scan:
            row = self.scan()
        scan.assert_not_called()
        self.assertEqual('FAIL', row['status'])

    def test_real_artifact_partition_includes_vendor_and_propagates_findings(self):
        def inspect(executable, target, out, label):
            self.assertEqual(b'benign vendor bytes', (target/'vendor/example/package/data').read_bytes())
            return {'name': label, 'status': 'FAIL', 'scanner_started': True,
                    'scanner_exit_code': 20, 'finding_count': 1}
        with patch.object(gates, 'run_command', side_effect=self.build_command), patch.object(gates, 'scan_target', side_effect=inspect):
            row = self.scan()
        self.assertEqual('FAIL', row['status'])
        self.assertEqual(3, row['local_candidate']['regular_files'])
        self.assertEqual('BLOCKED', row['intended_release']['status'])

    def test_clean_local_candidate_cannot_supply_release_identity(self):
        with patch.object(gates, 'run_command', side_effect=self.build_command), patch.object(gates, 'scan_target', return_value={'status': 'COMMAND_PASSED'}):
            row = self.scan()
        self.assertEqual('COMMAND_PASSED', row['local_candidate']['status'])
        self.assertEqual('BLOCKED', row['status'])
