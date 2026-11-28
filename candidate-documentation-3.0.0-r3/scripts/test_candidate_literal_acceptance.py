# Candidate-only adaptation: the expected current library tuple is3.0.0/160.
# Original E0.01 literal probes remain unchanged; all three negative mechanisms are retained.
"""Supplement frozen E0.01 verifier regressions without editing the source package.

Required environment: LALAPAY_DOCS_ROOT and LALAPAY_E0_EVIDENCE_DIR.
Run with Python -B. Evidence directory must be outside the frozen package.
These checks concern documentary acceptance, not application behavior.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

sys.dont_write_bytecode = True


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tree_identity(root):
    return {path.relative_to(root).as_posix(): sha(path)
            for path in sorted(root.rglob('*')) if path.is_file()}


class LiteralAcceptanceProbes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ['LALAPAY_DOCS_ROOT']).resolve(strict=True)
        cls.evidence = Path(os.environ['LALAPAY_E0_EVIDENCE_DIR']).resolve()
        if cls.evidence == cls.root or cls.evidence.is_relative_to(cls.root):
            raise ValueError('Evidence directory must be outside the frozen package')
        cls.evidence.mkdir(parents=True, exist_ok=True)
        cls.before = tree_identity(cls.root)
        cls.script = cls.root / 'scripts/verify_documentation.py'
        spec = importlib.util.spec_from_file_location('e001_frozen_verifier', cls.script)
        cls.vd = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.vd)
        cls.api = cls.vd.load_openapi(cls.root)
        cls.validator = cls.vd.statement_validator(cls.api)
        cls.fixtures = [(p.name, cls.vd.read_json(p))
                        for p in sorted((cls.root / cls.vd.FIXTURES).glob('*-final-v2.json'))]
        if len(cls.fixtures) != 3:
            raise AssertionError('Expected the three frozen FINAL fixtures')
        (cls.evidence / 'run-identity.json').write_text(json.dumps({
            'scope': 'Supplemental documentary acceptance probes only',
            'python': sys.version, 'executable': sys.executable, 'root': str(cls.root),
            'test_file_sha256': sha(Path(__file__)),
            'verifier_sha256': sha(cls.script),
            'root_manifest_sha256': sha(cls.root / 'docs-manifest.json'),
            'package_inventory_sha256': sha(cls.root / 'PACKAGE-CONTENTS-SHA256.csv'),
            'dependencies': {name: importlib.metadata.version(name)
                             for name in ['PyYAML', 'jsonschema', 'rfc8785']},
            'historical_comparison': 'NOT_RUN; no previous-package bytes supplied to this supplemental suite'
        }, indent=2) + '\n', encoding='utf-8')

    @classmethod
    def tearDownClass(cls):
        after = tree_identity(cls.root)
        changed = sorted(path for path in set(cls.before) | set(after)
                         if cls.before.get(path) != after.get(path))
        (cls.evidence / 'baseline-preservation.json').write_text(json.dumps({
            'result': 'FAIL' if changed else 'PASS',
            'files_before': len(cls.before), 'files_after': len(after),
            'changed_files': changed, 'original_file_hashes': cls.before
        }, indent=2) + '\n', encoding='utf-8')
        if changed:
            raise AssertionError('Frozen package changed: ' + ', '.join(changed))

    def cli(self, root, name):
        report_path = self.evidence / (name + '.json')
        command = [sys.executable, '-B', str(self.script), '--root', str(root), '--json', str(report_path)]
        completed = subprocess.run(command, cwd=root, text=True, capture_output=True, check=False)
        (self.evidence / (name + '.stdout.txt')).write_text(completed.stdout, encoding='utf-8')
        (self.evidence / (name + '.stderr.txt')).write_text(completed.stderr, encoding='utf-8')
        (self.evidence / (name + '.command.json')).write_text(json.dumps({
            'argv': command, 'cwd': str(root), 'exit_code': completed.returncode
        }, indent=2) + '\n', encoding='utf-8')
        self.assertTrue(report_path.is_file(), completed.stderr)
        return completed.returncode, json.loads(report_path.read_text(encoding='utf-8'))

    def test_E001_AC01_actual_archived_manifest_rejected_by_cli(self):
        """Positive complete package then real 1.5.1 archive substitution, no hash-skip flags."""
        fixtures = Path(os.environ.get('LALAPAY_E0_FIXTURE_DIR', str(self.evidence))).resolve()
        if fixtures.is_relative_to(self.root):
            raise ValueError('Mutation fixtures must be outside the frozen package')
        fixtures.mkdir(parents=True, exist_ok=True)
        sandbox = fixtures / 'ac01-package-copy'
        self.assertFalse(sandbox.exists(), 'Use a fresh evidence directory for each run')
        shutil.copytree(self.root, sandbox)
        historical = sandbox / 'docs-engineering/archive/docs-manifest.json'
        historical_bytes = historical.read_bytes()
        original = self.vd.read_json(sandbox / 'docs-manifest.json')
        old = self.vd.read_json(historical)
        self.assertEqual((original['library_release'], original['count']), ('3.0.0', 160))
        self.assertEqual((old['library_release'], old['count']), ('1.5.1', 155))
        code, report = self.cli(sandbox, 'ac01-positive')
        self.assertEqual(code, 0)
        self.assertEqual(report['result'], 'PASS_WITH_SKIPS')
        checks = {check['check']: check for check in report['checks']}
        for name in ['canonical_manifest_metadata_inventory', 'package_inventory']:
            self.assertEqual(checks[name]['status'], 'PASS')
        self.assertEqual(checks['explicit_baseline_hash_version_body_comparison']['status'], 'SKIPPED')
        (sandbox / 'docs-manifest.json').write_bytes(historical_bytes)
        code, report = self.cli(sandbox, 'ac01-historical-substitution')
        self.assertEqual(code, 1)
        checks = {check['check']: check for check in report['checks']}
        self.assertEqual(checks['canonical_manifest_metadata_inventory']['status'], 'FAIL')
        self.assertIn('Root manifest inventory mismatch', checks['canonical_manifest_metadata_inventory']['error'])
        self.assertEqual(historical.read_bytes(), historical_bytes)
        # A stale package hash failure is expected too; the manifest-specific failure above is required.

    def test_E001_AC04_missing_required_final_response_fields_rejected(self):
        """Delete every required envelope field from each actual FINAL response in memory."""
        schema = self.vd.local_pointer(self.api, self.vd.statement_content(self.api)['schema']['$ref'])
        required = schema['required']
        self.assertTrue({'rows', 'totals', 'revision', 'digest'} <= set(required))
        cases = []
        for name, fixture in self.fixtures:
            self.assertEqual(fixture['state'], 'FINAL')
            self.vd.assert_schema(fixture, self.validator)
            for field in required:
                with self.subTest(fixture=name, missing=field):
                    item = copy.deepcopy(fixture)
                    del item[field]
                    with self.assertRaisesRegex(ValueError, repr(field) + ' is a required property'):
                        self.vd.assert_schema(item, self.validator)
                    cases.append({'fixture': name, 'missing_field': field, 'result': 'REJECTED'})
        (self.evidence / 'ac04-required-field-cases.json').write_text(json.dumps(cases, indent=2) + '\n', encoding='utf-8')

    def test_E001_AC05_literal_added_cancelled_check_rejected_with_withdrawal_positive(self):
        """Retain all five approval states and add a sixth in the actual DDL block."""
        source = self.vd.read_text(self.root / self.vd.DDL)
        start = source.index('CREATE TABLE dual_approval_requests (')
        end = source.index('\n);', start) + len('\n);')
        block = source[start:end]
        expected = self.vd.validate_approval_enum(block)
        self.assertEqual(len(expected), 5)
        self.assertEqual(block.count("'EXECUTED'"), 1)
        mutated = block.replace("'EXECUTED'", "'EXECUTED','CANCELLED'", 1)
        actual = self.vd.approval_enum(mutated)
        self.assertEqual(len(actual), 6)
        self.assertEqual(set(actual), set(expected) | {'CANCELLED'})
        with self.assertRaisesRegex(ValueError, 'RW005: actual dual_approval_requests'):
            self.vd.validate_approval_enum(mutated)
        cancelled_rows = []
        for name, fixture in self.fixtures:
            rows = [r for r in fixture['rows'] if r['direction'] == 'WITHDRAWAL' and r['status'] == 'CANCELLED']
            if rows:
                self.vd.assert_schema(fixture, self.validator)
                self.vd.validate_totals(fixture)
                self.vd.validate_digest(fixture)
                cancelled_rows.extend({'fixture': name, 'public_ref': row['public_ref']} for row in rows)
        self.assertTrue(cancelled_rows, 'Actual CANCELLED withdrawal positive control is required')
        (self.evidence / 'ac05-added-state.json').write_text(json.dumps({
            'original_approval_states': expected, 'mutated_approval_states': actual,
            'added_approval_state_result': 'REJECTED', 'valid_cancelled_withdrawal_rows': cancelled_rows
        }, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    unittest.main(verbosity=2)
