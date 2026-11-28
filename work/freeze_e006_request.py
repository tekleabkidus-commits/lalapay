"""Create a new immutable application/evidence snapshot; append explicit handoffs."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil,argparse
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('request');p.add_argument('entry');p.add_argument('scopes',nargs='+');args=p.parse_args()
target=ROOT/'supervision/requests/S1A'/args.request
target.mkdir(exist_ok=False)
entry=(ROOT/args.entry).read_text(encoding='utf-8')
for relative in ['delivery/engineering/E00/EXECUTION.md']+['delivery/engineering/E00/'+scope+'/EXECUTION.md' for scope in args.scopes]:
    with (ROOT/relative).open('a',encoding='utf-8') as f:f.write('\n\n'+entry+'\n')
names=[]
for base in ['application','delivery/engineering/E00','evidence/e0/resumed','evidence/e0/E0.06']:
    for path in (ROOT/base).rglob('*'):
        if not path.is_file():continue
        parts=path.relative_to(ROOT).parts
        if set(parts)&{'vendor','node_modules','.git','storage','__pycache__','.phpunit.cache','.phpstan-cache'}:continue
        if 'bootstrap' in parts and 'cache' in parts and path.suffix=='.php':continue
        if path.name.startswith('.env') and path.name!='.env.example':continue
        if path.suffix=='.pyc':continue
        names.append(path.relative_to(ROOT).as_posix())
names += [args.entry,'work/run_e0.py','work/freeze_checkpoint.py','supervision/SUP-006-E0-SOURCE-DECISIONS.md','supervision/SUP-008-DB-FIXTURE-SECRET-SCOPE.md','supervision/SUP-009-FIXTURE-TLS-PROPOSAL-SCOPE.md']
names += ['claude-codex-stage-kit-1.0.1/CONTINUITY-REGISTER.md','claude-codex-stage-kit-1.0.1/engineering/E00/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/engineering/E00/E0.06/SESSION-HANDOFF.md','work/freeze_e006_request.py']
rows=[]
for relative in sorted(set(names)):
    dest=target/relative;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/relative,dest)
    rows.append({'path':relative,'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
manifest={'request':args.request,'at_utc':datetime.now(timezone.utc).isoformat(),'branch':'main','HEAD':None,'files':rows}
(target/'files-manifest.json').write_bytes((json.dumps(manifest,indent=2)+'\n').encode())
print(len(rows),hashlib.sha256((target/'files-manifest.json').read_bytes()).hexdigest())
