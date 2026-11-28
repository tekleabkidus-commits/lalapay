from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;B=ROOT/'supervision/reviews/S2B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report=B/'review-021/S2B-UI-021.md';manifest=B/'review-021/REPORT-MANIFEST.json'
assert sha(report)=='c7c2ba353c0250945c51f3830a421de2c43d54d5f0a58b2643b5b7a29b701297'
assert sha(manifest)=='bd90fb3dcad20aeddf4825aa1a3d7d3599d718bf1b4915234c97c2adcfb8e0c0'
files=json.loads(manifest.read_text())['files'];assert len(files)==1001 and all(sha(B/r['path'])==r['sha256'] for r in files)
(OUT/'B021-DISPOSITION.json').write_text(json.dumps({'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'verifiedFiles':1001,'disposition':'CHANGES_REQUESTED_TWO_P3_FINDINGS','confidence':'high','findings':{'S2B-UI-021-F01':'P3 actual four build hooks interpret replacement tokens; B24cases12pass12fail; four currentdefaults unaffected','S2B-UI-021-F02':'P3 omitted pinned legacycatalog from715packet; untouched29unitpass1ENOENT; exact frozen020supplement separately recorded then30units126browser/build/artifacts pass'},'independentEvidence':'128submitted software/artifact identities unchanged;4runtime probes20updates pass and native agent current-copy/restoration;2producer prototypes/final/4sources3aspects/10prefix5pairs; B019220/B020849verify. First final verifier pass.','qualification':'B original actual-hook command observation retained without separate raw stderr; no rerun invented for log creation. B capture-helper assumption/premature start separately disclosed from A packaging omission. Runtime/native click focus claim qualified. No qualified-owner, actual tenant-copy or stage acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'verifiedB021Files':1001}))
