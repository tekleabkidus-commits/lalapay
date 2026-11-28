"""Regression for S1B-PKG-001-F01: hash actual Windows multiline log bytes."""
from pathlib import Path
import hashlib, json, subprocess, sys, unittest, uuid

ROOT=Path(__file__).resolve().parents[1]

class EvidenceRunnerTests(unittest.TestCase):
    def test_both_runners_bind_saved_multiline_bytes(self):
        for runner,directory,key in [
            ('work/release-1.0.1/run.py','evidence/documentation-1.0.1/commands','output_sha256'),
            ('work/run_e0.py','evidence/e0/resumed/commands','log_sha256'),
        ]:
            with self.subTest(runner=runner):
                label='raw-log-regression-'+uuid.uuid4().hex[:8]
                process=subprocess.run([sys.executable,'-B',str(ROOT/runner),label,'.','--',sys.executable,'-X','utf8','-c',"print('alpha'); print('beta'); print('\\u2713')"],cwd=ROOT,capture_output=True,encoding='utf-8')
                self.assertEqual(process.returncode,0,process.stdout+process.stderr)
                records=list((ROOT/directory).glob('*'+label+'*.json'))
                self.assertEqual(len(records),1)
                record=records[0]
                raw=record.with_suffix('.log').read_bytes()
                self.assertEqual(raw,'alpha\nbeta\n✓\n'.encode())
                self.assertEqual(json.loads(record.read_text())[key],hashlib.sha256(raw).hexdigest())

if __name__=='__main__': unittest.main(verbosity=2)
