from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;B=ROOT/'supervision/reviews/S2B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=B/'review-017/S2B-UI-017.md';manifest=B/'review-017/REPORT-MANIFEST.json'
assert sha(report)=='646db41eebe4c4b68cae09be156a583dc3c3d07d75976bb852505988123e03f1'
assert sha(manifest)=='a2576f95c6dfe6aa562d05c8a8dcd37272635bf871cee805ad028f43071eb32b'
files=json.loads(manifest.read_text())['files'];assert len(files)==809 and all(sha(B/r['path'])==r['sha256'] for r in files)
(OUT/'B017-DISPOSITION.json').write_text(json.dumps({'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'verifiedFiles':809,'disposition':'CHANGES_REQUESTED_F01_P2_F02_P3','confidence':'high','evidence':'B verified542request/121source-artifact identities;107submittedbrowser/30units/cleaninstall/types/boundaries/fourbuilds/artifacts passed. Eight B cases:6pass/2true method-copy failures with original traces, no reviewer test correction. Forty reason cases and frozen four-state map passed. Actual CUA reproduced issue method change/default revert and claim method change with retained consent and local completion;80source/context+3supplemental units,12aspects,prototype/final exact deltas and all ten record prefixes verified. Earlier reports reverified with zero mismatches. F02 code correct, prose wrong.','qualification':'Independent018retest remains pending; no self-declared closure, whole-unit/stage/AT/device/authenticated qualification.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'verifiedB017Files':809}))
