import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import precheck as p

ROOT = Path(__file__).resolve().parents[1]


class PrecheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='lp-precheck-')
        self.root = Path(self.temp.name)
        self.candidate = ROOT / 'candidate-documentation-3.0.0-r3'

    def tearDown(self):
        self.temp.cleanup()

    def test_exact_candidate_identity_and_authority_remain_unadopted(self):
        row = p.verify_candidate(self.candidate)
        self.assertEqual('NOT_ADOPTED', row['source_status'])
        self.assertEqual('NOT_GRANTED', row['source_or_runtime_acceptance'])

    def test_changed_candidate_owner_or_contract_rejects_before_discovery(self):
        for changed in ['FIXTURE-CONTRACT.json', 'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md']:
            candidate = self.root / ('c' + str(len(list(self.root.iterdir()))))
            for name in ['FIXTURE-CONTRACT.json', 'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md']:
                target = candidate / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(self.candidate / name, target)
            with (candidate / changed).open('ab') as f:
                f.write(b'\nchanged')
            with patch('precheck.discover') as discover, self.assertRaises(ValueError):
                p.precheck(candidate, self.root / 'evidence')
            discover.assert_not_called()

    def test_no_approval_argument_can_enable_issuance(self):
        for kwargs in [{}, {'approved': True}, {'qualified_review': 'PASS', 'gate': 'CLOSED'}]:
            with self.subTest(kwargs=kwargs), self.assertRaises(p.FixtureExecutionDisabled):
                p.issue_material(**kwargs)

    def test_observed_linux_and_image_metadata_never_grant_readiness(self):
        observed = {'observations': [{'exit_code': 0, 'metadata': {'OSType': 'linux', 'Id': p.IMAGE_ID}}]}
        with patch('precheck.discover', return_value=observed):
            report, destination = p.precheck(self.candidate, self.root)
        self.assertEqual('NOT_READY_ISSUANCE_DISABLED', report['status'])
        self.assertEqual(2, report['exit_code'])
        self.assertTrue(all(row['status'] == 'NOT_VERIFIED' for row in report['required_controls'].values()))
        self.assertEqual('OPEN', report['G004_A_B_C'])
        self.assertFalse(report['fixture_process_or_service_started'])
        self.assertFalse(report['operational_material_generated'])
        self.assertEqual(1, report['read_only_cli_processes_completed'])
        self.assertTrue((destination / 'precheck.json').is_file())

    def test_missing_docker_produces_no_process_and_no_success(self):
        with patch('precheck.shutil.which', return_value=None), patch('precheck.subprocess.run') as invoke:
            report, _ = p.precheck(self.candidate, self.root)
        invoke.assert_not_called()
        self.assertEqual(0, report['read_only_cli_invocations_attempted'])
        self.assertEqual('NOT_READY_ISSUANCE_DISABLED', report['status'])

    def test_discovery_command_set_is_read_only_and_image_identity_fixed(self):
        executable = Path(sys.executable).resolve()
        with patch('precheck.shutil.which', return_value=str(executable)), patch('precheck.inspect_command', return_value={}) as inspect:
            result = p.discover(self.root)
        commands = [args.args[1] for args in inspect.call_args_list]
        self.assertEqual(2, len(commands))
        self.assertEqual(('info', '--format'), commands[0][1:3])
        self.assertEqual(('image', 'inspect', p.IMAGE_ID, '--format'), commands[1][1:5])
        self.assertEqual(p.IMAGE_ID, result['requested_existing_image_id'])

    def test_raw_invalid_output_and_unavailable_commands_preserved(self):
        raw = b'\xff\r\ninvalid metadata'
        with patch('precheck.subprocess.run', return_value=subprocess.CompletedProcess(['control'], 0, raw)):
            row = p.inspect_command('invalid', ('control',), self.root)
        self.assertEqual('INVALID_OUTPUT', row['status'])
        self.assertEqual(raw, (self.root / row['log']).read_bytes())
        self.assertEqual(p.sha(raw), row['log_sha256'])
        for error in [FileNotFoundError(), subprocess.TimeoutExpired(['control'], 20, output=b'partial\r\n')]:
            with patch('precheck.subprocess.run', side_effect=error):
                row = p.inspect_command('missing-' + type(error).__name__, ('control',), self.root)
            self.assertEqual('UNAVAILABLE', row['status'])

    def test_repeated_capture_keeps_previous_evidence(self):
        with patch('precheck.discover', return_value={'observations': []}):
            _, first = p.precheck(self.candidate, self.root)
            before = (first / 'precheck.json').read_bytes()
            _, second = p.precheck(self.candidate, self.root)
        self.assertNotEqual(first, second)
        self.assertEqual(before, (first / 'precheck.json').read_bytes())

    def test_source_or_code_evidence_destinations_reject(self):
        for destination in [self.candidate / 'evidence', ROOT / 'candidate-fixture/output', ROOT / 'documentation/output']:
            with self.subTest(destination=destination), patch('precheck.discover') as discover, self.assertRaises(ValueError):
                p.precheck(self.candidate, destination)
            discover.assert_not_called()


if __name__ == '__main__':
    unittest.main(verbosity=2)
