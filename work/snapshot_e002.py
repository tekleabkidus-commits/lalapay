from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,shutil,zipfile
ROOT=Path(__file__).resolve().parents[1]
target=ROOT/'supervision/requests/S1A/S1A-REQ-003'
target.mkdir(exist_ok=False)
entry=(ROOT/'work/e002_checkpoint.md').read_text(encoding='utf-8')
for relative in ['delivery/engineering/E00/EXECUTION.md','delivery/engineering/E00/E0.02/EXECUTION.md']:
    with (ROOT/relative).open('a',encoding='utf-8') as f: f.write('\n\n'+entry+'\n')
names=[]
for base in ['application','delivery/engineering/E00','evidence/e0/E0.01/20260908T211718Z-6daf4704d329411ba27e5012fcf421a6','evidence/e0/resumed','evidence/documentation-1.0.1','work/release-1.0.1','application/tooling/baseline']:
    for p in (ROOT/base).rglob('*'):
        if not p.is_file():continue
        parts=p.relative_to(ROOT).parts
        if set(parts)&{'vendor','node_modules','.git','storage','__pycache__','.phpunit.cache','.phpstan-cache'}:continue
        if 'bootstrap' in parts and 'cache' in parts and p.suffix=='.php':continue
        if p.name.startswith('.env') and p.name!='.env.example':continue
        if p.suffix=='.pyc':continue
        names.append(p.relative_to(ROOT).as_posix())
names += ['.github/workflows/documentation-baseline.yml','work/run_e0.py','work/test_evidence_runners.py','work/e002_checkpoint.md','supervision/SUP-006-E0-SOURCE-DECISIONS.md']
rows=[]
for name in sorted(set(names)):
    dst=target/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,dst)
    rows.append({'path':name,'bytes':dst.stat().st_size,'sha256':hashlib.sha256(dst.read_bytes()).hexdigest()})
manifest={'request':'S1A-REQ-003','at_utc':datetime.now(timezone.utc).isoformat(),'root':str(ROOT),'HEAD':None,'branch':'main',
          'scope':'E0.01 tooling and E0.02 bounded foundation; not full E0 acceptance','files':rows}
(target/'files-manifest.json').write_bytes((json.dumps(manifest,indent=2)+'\n').encode())
print(len(rows),hashlib.sha256((target/'files-manifest.json').read_bytes()).hexdigest())
