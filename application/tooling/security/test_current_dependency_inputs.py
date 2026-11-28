"""Regression coverage for current audit inputs when sealed historical objects are absent."""
import hashlib
import json
import sys
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import scan_gates
from scan_gates import current_dependency_inputs, InvalidReport


class CurrentDependencyInputsTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        frontend = self.root / "frontend"
        frontend.mkdir()
        (frontend / "package.json").write_text('{"name":"synthetic","workspaces":["apps/*","packages/*"]}')
        (frontend / ".npmrc").write_text("ignore-scripts=true\n")
        (frontend / "package-lock.json").write_text('{"lockfileVersion":3,"packages":{"":{},"node_modules/x":{}}}\n')
        backend = self.root / "application"
        backend.mkdir()
        (backend / "composer.json").write_text('{"name":"synthetic/test"}')
        (backend / "composer.lock").write_text('{"packages":[{"name":"synthetic/test"}]}')
        self.out = self.root / "audit"
        self.out.mkdir()
        self.manifests = [{"path": "frontend/" + p.name,
                           "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                          for p in sorted(frontend.iterdir())]
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.commit()

    def commit(self):
        subprocess.run(["git", "add", "frontend", "application"], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@invalid",
                        "commit", "-qm", "isolated inputs"], cwd=self.root, check=True)

    def run_inputs(self):
        with patch("scan_gates.frontend_inventory", return_value=self.manifests), \
             patch("scan_gates.frontend_reference", side_effect=InvalidReport("absent")):
            return current_dependency_inputs(self.root, self.out)

    def test_changed_committed_lock_retains_frozen_failure_and_proves_current_bytes(self):
        lock = self.root / "frontend/package-lock.json"
        lock.write_text('{"lockfileVersion":3}\n')
        self.commit()
        inputs, historical = self.run_inputs()
        self.assertEqual("FAIL", historical["status"])
        self.assertEqual(["frontend/package-lock.json"], historical["changed_dependency_paths"])
        by_path = {row["path"]: row["sha256"] for row in inputs}
        self.assertEqual(hashlib.sha256(lock.read_bytes()).hexdigest(), by_path["frontend/package-lock.json"])

    def test_uncommitted_input_is_rejected(self):
        (self.root / "frontend/package.json").write_text("changed")
        with self.assertRaisesRegex(InvalidReport, "committed blob"):
            self.run_inputs()

    def test_unreviewed_npm_config_is_rejected_even_if_committed(self):
        (self.root / "frontend/.npmrc").write_text("ignore-scripts=false\n")
        self.commit()
        with self.assertRaisesRegex(InvalidReport, "npm policy"):
            self.run_inputs()

    def test_inventory_only_parses_the_bytes_it_authenticated(self):
        records=[{'path': f'frontend/member-{n}', 'sha256':'a'*64} for n in range(156)]
        payload=json.dumps({'files':records}).encode()
        manifest=self.root/'manifest.json'
        manifest.write_bytes(payload)
        pin={'manifest':manifest.name,'sha256':hashlib.sha256(payload).hexdigest()}
        with (patch.dict(scan_gates.PIN,{'frontend_reference':pin}),
              patch.object(Path,'read_bytes',side_effect=[payload, b'{}']) as read):
            self.assertEqual(records,scan_gates.frontend_inventory(self.root))
            self.assertEqual(1,read.call_count)

    def test_uncommitted_backend_input_is_rejected(self):
        (self.root / "application/composer.lock").write_text("modified")
        with self.assertRaisesRegex(InvalidReport, "committed blob"):
            self.run_inputs()

    def test_new_package_manifest_requires_review(self):
        package = self.root / "frontend/apps/new/package.json"
        package.parent.mkdir(parents=True)
        package.write_text("{}")
        self.commit()
        with self.assertRaisesRegex(InvalidReport, "package layout"):
            self.run_inputs()

    def test_normal_entry_rejects_an_overriding_shrinkwrap_before_audit(self):
        shrinkwrap = self.root / 'frontend/npm-shrinkwrap.json'
        shrinkwrap.write_text('{"lockfileVersion":3}')
        argv = ['scan_gates.py','dependency_audit','--workspace-root',str(self.root),
                '--evidence-root',str(self.root/'evidence')]
        for state in ('untracked','committed','removed-from-working-tree'):
            with self.subTest(state=state):
                if state=='committed':
                    self.commit()
                elif state=='removed-from-working-tree':
                    shrinkwrap.unlink()
                with (patch.object(sys, 'argv', argv),
                      patch.object(scan_gates,'frontend_inventory',return_value=self.manifests),
                      patch.object(scan_gates,'frontend_reference',side_effect=InvalidReport('absent')),
                      patch.object(scan_gates,'tools',return_value={}),
                      patch.object(scan_gates,'dependency_negative_control') as control):
                    self.assertEqual(1, scan_gates.main())
                control.assert_not_called()
        reports=list((self.root/'evidence').glob('*/run.json'))
        self.assertEqual(3,len(reports))
        for report in reports:
            self.assertEqual('required-input-or-tool',json.loads(report.read_bytes())['results'][0]['name'])
            self.assertFalse((report.parent/'install').exists())

    def test_linked_and_untracked_workspace_members_are_rejected(self):
        frontend = self.root/'frontend'
        (frontend/'apps').mkdir()
        outside = self.root/'external'
        outside.mkdir()
        (outside/'package.json').write_text('{"name":"release-control"}')
        member = frontend/'apps/new'
        member.symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(InvalidReport,'Linked npm workspace'):
            self.run_inputs()
        self.commit()
        with self.assertRaisesRegex(InvalidReport,'workspace member in commit'):
            self.run_inputs()
        member.unlink()
        with self.assertRaisesRegex(InvalidReport,'workspace member in commit'):
            self.run_inputs()
        self.commit()
        member.mkdir()
        (member/'package.json').write_text('{}')
        with self.assertRaisesRegex(InvalidReport,'workspace package layout'):
            self.run_inputs()

    def test_unmounted_gitlink_is_rejected_from_git_tree(self):
        head = subprocess.check_output(['git','rev-parse','HEAD'],cwd=self.root,text=True).strip()
        subprocess.run(['git','update-index','--add','--cacheinfo','160000,'+head+',frontend/apps/other'],
                       cwd=self.root,check=True)
        subprocess.run(['git','-c','user.name=test','-c','user.email=test@invalid','commit','-qm','gitlink'],
                       cwd=self.root,check=True)
        with self.assertRaisesRegex(InvalidReport,'submodule'):
            self.run_inputs()

    def test_alternate_workspace_pattern_and_outside_lock_link_rejected(self):
        path=self.root/'frontend/package.json'
        original=path.read_bytes()
        path.write_text('{"workspaces":["../extras/*"]}')
        self.commit()
        with self.assertRaisesRegex(InvalidReport,'workspace patterns'):
            self.run_inputs()
        path.write_bytes(original)
        (self.root/'frontend/package-lock.json').write_text(
            '{"lockfileVersion":3,"packages":{"node_modules/new":{"link":true,"resolved":"../extra"}}}')
        self.commit()
        with self.assertRaisesRegex(InvalidReport,'lock workspace link'):
            self.run_inputs()

    def test_normal_dependency_lane_runs_both_audits_and_keeps_frozen_failure(self):
        actual_run = scan_gates.run_command
        called = []
        def run(argv, cwd, out, label, **options):
            if label.startswith('current-dependency-'):
                return actual_run(argv, cwd, out, label, **options)
            called.append(label)
            reports = {'composer-audit': {'advisories': {}, 'abandoned': {}},
                       'npm-audit': {'auditReportVersion': 2, 'vulnerabilities': {},
                                     'metadata': {'dependencies': {'total': 2}, 'vulnerabilities': dict.fromkeys(
                                         ['info','low','moderate','high','critical','total'], 0)}}}
            return 0, json.dumps(reports.get(label, {})).encode(), {}
        negative = {'name':'seeded-dependency-enforcement','status':'COMMAND_PASSED'}
        argv = ['scan_gates.py','dependency_audit','--workspace-root',str(self.root),
                '--evidence-root',str(self.root/'evidence')]
        with (patch.object(sys, 'argv', argv),
              patch.object(scan_gates, 'frontend_inventory', return_value=self.manifests),
              patch.object(scan_gates, 'frontend_reference', side_effect=InvalidReport('absent')),
              patch.object(scan_gates, 'tools', return_value={'composer':['composer'], 'npm':['npm']}),
              patch.object(scan_gates, 'run_command', side_effect=run),
              patch.object(scan_gates, 'dependency_negative_control', return_value=negative) as control):
            self.assertEqual(1, scan_gates.main())
        control.assert_called_once()
        self.assertEqual(['composer-lock-validation','composer-install','npm-ci','composer-audit','npm-audit'], called)
        report, = (self.root/'evidence').glob('*/run.json')
        full = json.loads(report.read_bytes())
        current = json.loads((report.parent/'current-dependency-result.json').read_bytes())
        self.assertEqual('COMMAND_PASSED', current['status'])
        self.assertEqual('FAIL', full['status'])
        self.assertEqual('FAIL', full['results'][-1]['status'])


if __name__ == "__main__":
    unittest.main()
