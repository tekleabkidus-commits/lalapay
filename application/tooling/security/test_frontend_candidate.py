import base64
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import frontend_candidate as candidate
import scan_gates as gates
from scan_policy import InvalidReport


class FrontendCandidateTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.out = self.root/'evidence'
        self.out.mkdir()

    def git(self, *args):
        return subprocess.check_output(['git', '-c', 'user.name=test', '-c', 'user.email=test@invalid',
                                        *args], cwd=self.root)

    def stage(self):
        def command(label, argv, stdin=None):
            return subprocess.check_output(argv, cwd=self.root, input=stdin)
        return candidate.stage_source(self.root, self.root/'fresh', command)

    def test_stages_committed_bytes_only_and_rejects_wrong_or_absent_source(self):
        self.git('init', '-q')
        src = self.root/'frontend'
        src.mkdir()
        tracked = src/'package.json'
        tracked.write_text('{}')
        self.git('add', 'frontend')
        self.git('commit', '-qm', 'example')
        (src/'untracked.txt').write_text('not a build input')
        (src/'dist').mkdir()
        (src/'dist/stale').write_text('prior output')
        identity = self.stage()
        self.assertEqual(self.git('rev-parse', 'HEAD:frontend').strip().decode(), identity['frontend_tree'])
        self.assertEqual(['package.json'], [f.name for f in (self.root/'fresh').iterdir()])
        tracked.write_text('changed')
        with self.assertRaises(InvalidReport):
            self.stage()
        tracked.unlink()
        with self.assertRaises(InvalidReport):
            self.stage()

    def test_rejects_prebuilt_tracked_output_and_linked_inputs(self):
        self.git('init', '-q')
        src = self.root/'frontend'
        (src/'dist').mkdir(parents=True)
        (src/'dist/old.js').write_text('stale')
        (src/'link').symlink_to('dist/old.js')
        self.git('add', 'frontend')
        self.git('commit', '-qm', 'invalid build inputs')
        with self.assertRaises(InvalidReport):
            self.stage()

    def test_offline_cache_selects_only_verified_locked_content(self):
        data = b'fixture distribution'
        value = hashlib.sha512(data)
        key = value.hexdigest()
        meta = {'node_modules/p': {'integrity': 'sha512-' + base64.b64encode(value.digest()).decode(),
                                   'resolved': 'https://registry.npmjs.org/p/-/p-1.tgz'}}
        src = self.root/'cache'
        rel = candidate.CACHE_ROOT/key[:2]/key[2:4]/key[4:]
        (src/rel).parent.mkdir(parents=True)
        (src/rel).write_bytes(data)
        (src/'unreviewed').write_bytes(b'ignored')
        self.assertEqual([key], candidate.stage_cache(src, self.root/'first', meta))
        self.assertFalse((self.root/'first/unreviewed').exists())
        (src/rel).write_bytes(b'wrong')
        with self.assertRaises(InvalidReport):
            candidate.stage_cache(src, self.root/'second', meta)
        (src/rel).unlink()
        with self.assertRaises(InvalidReport):
            candidate.stage_cache(src, self.root/'third', meta)

    def dist(self, root):
        (root/'.vite').mkdir(parents=True)
        (root/'assets').mkdir()
        (root/'assets/app.js').write_text('fixture')
        (root/'assets/app.css').write_text('fixture')
        (root/'index.html').write_text('<script type="module" src="/assets/app.js"></script><link href="/assets/app.css" rel="stylesheet">')
        (root/'.vite/manifest.json').write_text(json.dumps({'index.html': {'isEntry': True, 'file': 'assets/app.js',
                                                                            'css': ['assets/app.css']}}))
        return root

    def test_all_manifest_and_html_members_must_be_present_and_local(self):
        root = self.dist(self.root/'dist')
        self.assertEqual(4, len(candidate.artifact_files(root)))
        (root/'assets/app.css').unlink()
        with self.assertRaises(InvalidReport):
            candidate.artifact_files(root)
        (root/'assets/app.css').write_text('present')
        (root/'index.html').write_text('<script src="/assets/app.js"></script><link href="/assets/other.css" rel="stylesheet">')
        with self.assertRaises(InvalidReport):
            candidate.artifact_files(root)
        (root/'assets/app.css').unlink()
        (root/'assets/app.css').symlink_to('app.js')
        with self.assertRaises(InvalidReport):
            candidate.artifact_files(root)

    def test_no_input_artifact_or_claim_can_grant_local_or_release_pass(self):
        (self.root/'current-frontend-build.result.json').write_text('{"status":"COMMAND_PASSED"}')
        self.dist(self.root/'frontend/apps/agent-portal/dist')
        with patch.object(gates, 'scan_target') as scanner:
            row = gates.scan_frontend_candidate(self.root, self.out, Path('unused'))
        scanner.assert_not_called()
        self.assertEqual(('BLOCKED', 'BLOCKED', 'BLOCKED'),
                         (row['status'], row['local_candidate']['status'], row['intended_release']['status']))

    def test_preserves_all_four_results_and_actual_local_finding(self):
        tools = self.root/'work/scans/tools/frontend-build'
        (tools/'npm-cache').mkdir(parents=True)
        (tools/candidate.NODE_ARCHIVE).touch()
        front = self.root/'built'
        for app in candidate.APPS:
            self.dist(front/'apps'/app/'dist')
        rev = 'a'*40
        def scan(executable, dist, out, label):
            fail = dist.parent.name == 'backoffice'
            return {'name': label, 'status': 'FAIL' if fail else 'COMMAND_PASSED', 'scanner_started': True,
                    'scanner_exit_code': 20 if fail else 0, 'finding_count': int(fail)}
        with patch.object(candidate, 'build', return_value=(front, {'revision': rev})), \
             patch.object(gates, 'run_command', return_value=(0, rev.encode(), {})), \
             patch.object(gates, 'scan_target', side_effect=scan):
            row = gates.scan_frontend_candidate(self.root, self.out, Path('unused'))
        self.assertEqual(('FAIL', 'FAIL', 'BLOCKED'), (row['status'], row['local_candidate']['status'], row['intended_release']['status']))
        self.assertEqual([0, 20, 0, 0], [r['scanner_exit_code'] for r in row['local_candidate']['apps']])
