from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
target=ROOT/'supervision/requests/S1A/S1A-REQ-007';target.mkdir(exist_ok=False)
entry=(ROOT/'work/e001_fix_checkpoint.md').read_text(encoding='utf-8')
records=['delivery/engineering/E00/EXECUTION.md','delivery/engineering/E00/E0.01/EXECUTION.md',
'claude-codex-stage-kit-1.0.1/CONTINUITY-REGISTER.md','claude-codex-stage-kit-1.0.1/engineering/E00/SESSION-HANDOFF.md',
'claude-codex-stage-kit-1.0.1/engineering/E00/E0.01/SESSION-HANDOFF.md']
preserved=[]
for rel in records:
    path=ROOT/rel;before=path.read_bytes()
    with path.open('ab') as f:f.write(('\n\n'+entry+'\n').encode('utf-8'))
    assert path.read_bytes().startswith(before)
    preserved.append({'path':rel,'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':sha(path),'prefix_preserved':True})
original=json.loads((ROOT/'evidence/documentation-1.0.1/before-sha256.json').read_text(encoding='utf-8'))
count=0
for root,files in original['roots'].items():
    for name,expected in files.items():
        assert sha(ROOT/root/name)==expected,(root,name)
        count+=1
import yaml
workflow=yaml.safe_load((ROOT/'.github/workflows/documentation-baseline.yml').read_text(encoding='utf-8'))
assert any('orchestration' in row.get('name','') for row in workflow['jobs']['documentation-baseline']['steps'])
validation={'at_utc':datetime.now(timezone.utc).isoformat(),'result':'PASS','original_files_unchanged':count,
    'baseline_pin_sha256':sha(ROOT/'application/tooling/baseline/baseline-2.1.0.json'),'workflow_yaml':'PASS','handoffs':preserved}
report=ROOT/'evidence/e0/resumed/e001-fix-preservation.json';assert not report.exists()
report.write_bytes((json.dumps(validation,indent=2)+'\n').encode())
names=records+['.github/workflows/documentation-baseline.yml','work/e001_fix_checkpoint.md','work/snapshot_e001_fix.py',
    'evidence/e0/resumed/e001-fix-preservation.json','delivery/engineering/E00/source-identity.json',
    'evidence/documentation-1.0.1/log-hash-reconciliation.json']
for base in ['application/tooling/baseline','evidence/e0/wrapper']:
    names += [p.relative_to(ROOT).as_posix() for p in (ROOT/base).rglob('*') if p.is_file() and p.suffix!='.pyc']
for pattern in ['*e001-wrapper*']:
    names += [p.relative_to(ROOT).as_posix() for p in (ROOT/'evidence/e0/resumed/commands').glob(pattern)]
rows=[]
for rel in sorted(set(names)):
    dest=target/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,dest)
    rows.append({'path':rel,'bytes':dest.stat().st_size,'sha256':sha(dest)})
manifest={'request':'S1A-REQ-007','at_utc':validation['at_utc'],'HEAD':None,'branch':'main','scope':'E0.01 two wrapper findings only','files':rows}
(target/'files-manifest.json').write_bytes((json.dumps(manifest,indent=2)+'\n').encode())
print(count,'original files unchanged;',len(rows),'snapshot files;',sha(target/'files-manifest.json'))
