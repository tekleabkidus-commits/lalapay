"""Behavioral regressions for baseline wrapper orchestration. Temp copies only."""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock
import uuid
import sys

sys.dont_write_bytecode = True


class WrapperOrchestrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workspace = Path(os.environ.get('LALAPAY_WORKSPACE_ROOT', Path(__file__).resolve().parents[3])).resolve(strict=True)
        cls.source = Path(os.environ.get('LALAPAY_WRAPPER_CANDIDATE', Path(__file__).with_name('verify_baseline.py'))).resolve(strict=True)
        cls.artifacts = Path(os.environ.get('LALAPAY_WRAPPER_TEST_EVIDENCE', cls.workspace / 'evidence/e0/wrapper' / uuid.uuid4().hex[:8])).resolve()
        cls.artifacts.mkdir(parents=True, exist_ok=True)
        cls.real_run = staticmethod(subprocess.run)
        cls.source_tools = cls.workspace / 'application/tooling/baseline'

    def setUp(self):
        # Never edit the shared source or its mandatory suite.
        # Short case paths avoid Windows MAX_PATH in the nested mandatory CLI reports.
        self.case = self.artifacts / ('c-' + uuid.uuid4().hex[:8])
        self.tools = self.case / 'tools'
        self.tools.mkdir(parents=True, exist_ok=False)
        (self.case / 'case.json').write_text(json.dumps({'test': self._testMethodName}) + '\n', encoding='utf-8')
        shutil.copy2(self.source, self.tools / 'verify_baseline.py')
        for name in ['baseline-2.1.0.json', 'requirements.lock.txt', 'test_e001_literal_acceptance.py']:
            shutil.copy2(self.source_tools / name, self.tools / name)
        self.pin_before = (self.tools / 'baseline-2.1.0.json').read_bytes()
        self.extra = self.case / 'test_extra.py'
        self.extra.write_text(
            'import unittest\n'
            'class AdditionalProbe(unittest.TestCase):'
            '\n    def test_additional_only(self):\n        self.assertTrue(True)\n'
            'if __name__ == "__main__": unittest.main(verbosity=2)\n',
            encoding='utf-8',
        )
        spec = importlib.util.spec_from_file_location('wrapper_' + uuid.uuid4().hex, self.tools / 'verify_baseline.py')
        self.wrapper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.wrapper)
        self.evidence_root = self.case / 'runs'

    def tearDown(self):
        self.assertEqual((self.tools / 'baseline-2.1.0.json').read_bytes(), self.pin_before)
        self.assertEqual((self.source_tools / 'baseline-2.1.0.json').read_bytes(), self.pin_before)

    def run_wrapper(self, extras=()):
        out = io.StringIO()
        argv = ['--workspace-root', str(self.workspace), '--evidence-root', str(self.evidence_root)]
        for extra in extras:
            argv.extend(['--acceptance-probe', str(extra)])
        with contextlib.redirect_stdout(out):
            code = self.wrapper.main(argv)
        (self.case / 'wrapper-stdout.txt').write_text(out.getvalue(), encoding='utf-8')
        paths = list(self.evidence_root.glob('*/run.json'))
        self.assertEqual(len(paths), 1, 'Every completed/failed wrapper invocation must write one run.json')
        report = json.loads(paths[0].read_text(encoding='utf-8'))
        self.assertEqual(report['source_preservation']['status'], 'PASS')
        self.assertEqual(report['pin_checks']['status'], 'PASS')
        return code, report

    def test_passing_extra_retains_actual_three_mandatory_acceptance_tests(self):
        code, report = self.run_wrapper([self.extra])
        self.assertEqual(code, 0)
        probes = [row for row in report['commands'] if row['label'].startswith('acceptance-')]
        self.assertEqual(len(probes), 2)
        self.assertEqual(Path(probes[0]['argv'][2]), self.tools / 'test_e001_literal_acceptance.py')
        self.assertTrue(probes[0]['mandatory'])
        self.assertEqual(probes[0]['tests_run'], 3)
        self.assertEqual(probes[0]['expected_tests'], 3)
        self.assertEqual(probes[0]['status'], 'PASS')
        self.assertFalse(probes[1]['mandatory'])
        self.assertEqual(probes[1]['tests_run'], 1)
        self.assertEqual(probes[1]['status'], 'PASS')

    def test_failing_mandatory_suite_cannot_be_hidden_by_passing_extra(self):
        mandatory = self.tools / 'test_e001_literal_acceptance.py'
        original = mandatory.read_text(encoding='utf-8')
        self.assertIn('self.assertEqual(code, 0)', original)
        mandatory.write_text(original.replace('self.assertEqual(code, 0)', 'self.assertEqual(code, 987654)', 1), encoding='utf-8')
        code, report = self.run_wrapper([self.extra])
        self.assertEqual(code, 1)
        self.assertEqual(report['result'], 'FAIL')
        probes = [row for row in report['commands'] if row['label'].startswith('acceptance-')]
        self.assertEqual(len(probes), 2)
        self.assertEqual((probes[0]['tests_run'], probes[0]['status']), (3, 'FAIL'))
        self.assertEqual((probes[1]['tests_run'], probes[1]['status']), (1, 'PASS'))
        self.assertIn('acceptance-01', report['failures'])

    def test_missing_git_still_writes_structured_unavailable_identity_report(self):
        def run_without_git(command, *args, **kwargs):
            if command and command[0] == 'git':
                raise FileNotFoundError(2, 'Fixture: Git executable unavailable', 'git')
            return self.real_run(command, *args, **kwargs)

        with mock.patch.object(self.wrapper.subprocess, 'run', side_effect=run_without_git):
            code, report = self.run_wrapper()
        self.assertEqual(code, 0)
        self.assertEqual(report['result'], 'PASS_WITH_SKIPS')
        self.assertEqual(report['git']['status'], 'UNAVAILABLE')
        self.assertEqual(report['git']['error_type'], 'FileNotFoundError')
        for key in ['branch', 'head', 'dirty_status']:
            self.assertEqual(report['git'][key], 'UNAVAILABLE')
            self.assertIsNone(report['git'][key + '_exit_code'])
        self.assertEqual(report['failures'], [])
        mandatory = next(row for row in report['commands'] if row['label'] == 'acceptance-01')
        self.assertEqual((mandatory['tests_run'], mandatory['status']), (3, 'PASS'))

    def test_duplicate_extra_and_explicit_mandatory_paths_are_deduplicated(self):
        mandatory = self.tools / 'test_e001_literal_acceptance.py'
        actual = self.wrapper.acceptance_probes([self.extra, self.extra.parent / '.' / self.extra.name, mandatory])
        self.assertEqual(actual, [(mandatory.resolve(), True), (self.extra.resolve(), False)])

    def test_two_extras_and_repeated_mandatory_execute_required_suite_once(self):
        second = self.case / 'second.py'
        shutil.copyfile(self.extra, second)
        mandatory = self.tools / 'test_e001_literal_acceptance.py'
        code, report = self.run_wrapper([self.extra, second, mandatory, self.extra])
        self.assertEqual(code, 0, report['failures'])
        probes = [row for row in report['commands'] if row['label'].startswith('acceptance-')]
        self.assertEqual([row['tests_run'] for row in probes], [3, 1, 1])
        self.assertEqual([row['mandatory'] for row in probes], [True, False, False])

    def test_zero_test_extra_fails_after_mandatory_suite_passes(self):
        self.extra.write_text('pass\n', encoding='utf-8')
        code, report = self.run_wrapper([self.extra])
        self.assertEqual(code, 1)
        probes = [row for row in report['commands'] if row['label'].startswith('acceptance-')]
        self.assertEqual((probes[0]['tests_run'], probes[0]['status']), (3, 'PASS'))
        self.assertEqual((probes[1]['tests_run'], probes[1]['status']), (None, 'FAIL'))
        self.assertIn('acceptance-02-no-tests', report['failures'])

    def test_actual_missing_git_path_still_preserves_complete_report(self):
        with mock.patch.dict(os.environ, {'PATH': str(self.case / 'no-tools')}):
            code, report = self.run_wrapper()
        self.assertEqual(code, 0, report['failures'])
        self.assertEqual(report['git']['status'], 'UNAVAILABLE')
        self.assertEqual(report['git']['error_type'], 'FileNotFoundError')
        self.assertEqual(report['result'], 'PASS_WITH_SKIPS')
        probes = [row for row in report['commands'] if row['label'].startswith('acceptance-')]
        self.assertEqual((probes[0]['tests_run'], probes[0]['status']), (3, 'PASS'))

    def test_zero_test_mandatory_cannot_be_hidden_by_passing_extra(self):
        (self.tools / 'test_e001_literal_acceptance.py').write_text('pass\n', encoding='utf-8')
        code, report = self.run_wrapper([self.extra])
        self.assertEqual(code, 1)
        probes = [row for row in report['commands'] if row['label'].startswith('acceptance-')]
        self.assertEqual((probes[0]['tests_run'], probes[0]['status']), (None, 'FAIL'))
        self.assertEqual((probes[1]['tests_run'], probes[1]['status']), (1, 'PASS'))
        self.assertIn('acceptance-01-no-tests', report['failures'])

    def test_failed_extra_fails_lane_after_required_suite_passes(self):
        text = self.extra.read_text(encoding='utf-8')
        self.extra.write_text(text.replace('self.assertTrue(True)', 'self.assertTrue(False)'), encoding='utf-8')
        code, report = self.run_wrapper([self.extra])
        self.assertEqual(code, 1)
        probes = [row for row in report['commands'] if row['label'].startswith('acceptance-')]
        self.assertEqual((probes[0]['tests_run'], probes[0]['status']), (3, 'PASS'))
        self.assertEqual((probes[1]['tests_run'], probes[1]['status']), (1, 'FAIL'))
        self.assertIn('acceptance-02', report['failures'])

    def test_unexpected_git_failure_remains_inside_report_lifecycle(self):
        with mock.patch.object(self.wrapper, 'git_identity', side_effect=RuntimeError('Injected identity failure')):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = self.wrapper.main(['--workspace-root', str(self.workspace), '--evidence-root', str(self.evidence_root)])
        reports = list(self.evidence_root.glob('*/run.json'))
        self.assertEqual(len(reports), 1)
        report = json.loads(reports[0].read_text(encoding='utf-8'))
        self.assertEqual(code, 1)
        self.assertEqual(report['result'], 'FAIL')
        self.assertEqual(report['git']['status'], 'NOT_RUN')
        self.assertIn('RuntimeError: Injected identity failure', report['failures'])
        self.assertEqual(report['source_preservation']['status'], 'PASS')


if __name__ == '__main__':
    unittest.main(verbosity=2)
