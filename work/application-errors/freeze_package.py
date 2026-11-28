"""Freeze the next available, explicitly numbered cohesive application request."""
from pathlib import Path
import hashlib, json, subprocess, sys
ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'work/application-errors'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path): return json.loads(path.read_bytes())
request='S1A-REQ-045'
assert not (ROOT/'supervision/requests/S1A'/request).exists()
assert not (ROOT/'supervision/requests/S1A'/f'{request}.md').exists()
pre=read(OUT/'R44-PREAPPEND-RECONCILIATION.json')
for item in pre['live_before']:
    path=ROOT/item['path']; assert sha(path)==item['sha256'], str(path)
    assert b'E0-CHG-A57' not in path.read_bytes()
pins=read(OUT/'INPUT-RECONCILIATION.json')
for item in pins['application_current']+pins['sources_match_approved_package_inventory']:
    assert sha(ROOT/item['path'])==item['sha256'], item['path']
challenge=ROOT/'supervision/reviews/S1B/foundation-exit'
assert sha(challenge/'review.md')=='142d961768b1170509a77471ea63088d9a2b933581feb8dc66f65bbb4b8558d0'
assert sha(challenge/'input-record.json')=='ff04aa67a42ef983f0cba30be754f1d1f37aefd1bec3a125a330fa0491c62ce1'
assert sha(challenge/'REVIEW-SHA256.json')=='f4de08f5ff22ba08cb0c2b05544dfd9ce928950c7197b9f03f54ba3806720a61'
for item in read(challenge/'REVIEW-SHA256.json')['files']:
    assert sha(challenge/item['path'])==item['sha256'], item['path']
selection=read(OUT/'selection-draft.json')
selection['files']=sorted(set(selection['files']) | {
    'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv',
    *(p.relative_to(ROOT).as_posix() for p in challenge.iterdir() if p.is_file()),
    *(p.relative_to(ROOT).as_posix() for p in OUT.rglob('*') if p.is_file()),
    *(f"supervision/reviews/S1B/r44/{r['path']}" for r in read(ROOT/'supervision/reviews/S1B/r44/REVIEW-EVIDENCE-SHA256.json')['files']),
})
selection['scope']='E0 application errors/correlation/redaction pending independent review; once-only accepted044 reconciliation; FEX-01/02/03 remain open'
target=OUT/'selection045.json'; assert not target.exists()
target.write_text(json.dumps(selection,indent=2)+'\n',encoding='utf-8')
subprocess.run([sys.executable, str(ROOT/'work/freeze_fixture_increment.py'),request,
    'work/application_errors_checkpoint.md','work/application-errors/selection045.json'],cwd=ROOT,check=True)
