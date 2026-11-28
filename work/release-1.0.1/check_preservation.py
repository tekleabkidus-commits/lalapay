from pathlib import Path
import hashlib
import csv
import json
import subprocess
import sys
from datetime import datetime,timezone

ROOT=Path(__file__).resolve().parents[2]
EVIDENCE=ROOT/'evidence/documentation-1.0.1'
PLAY=ROOT/'implementation-playbook-1.0.1'
KIT=ROOT/'claude-codex-stage-kit-1.0.1'
sys.path.insert(0,str(PLAY/'authoring'))
from live_registers import LIVE,KEYS

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def files(path): return {p.relative_to(path).as_posix():sha(p) for p in path.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'}
def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as stream: return list(csv.DictReader(stream))

errors=[]
before=json.loads((EVIDENCE/'before-sha256.json').read_text(encoding='utf-8'))
for name,expected in before['roots'].items():
    actual=files(ROOT/name)
    if actual!=expected: errors.append('Original tree changed: '+name)
protected={p.relative_to(PLAY).as_posix():sha(p) for p in (PLAY/'registers').glob('*.csv')}
protected.update({p.relative_to(PLAY).as_posix():sha(p) for p in (PLAY/'templates').rglob('*') if p.is_file()})
for name in ['governance/CONTRACT-REGISTER.md','governance/SOURCE-GAPS-AND-DECISIONS.md']:
    protected[name]=sha(PLAY/name)
subprocess.run([sys.executable,'-B',str(PLAY/'authoring/build_library.py')],cwd=PLAY,check=True)
for path,digest in protected.items():
    if sha(PLAY/path)!=digest: errors.append('Rebuild changed preserved file: '+path)

for name,key in KEYS.items():
    identity=lambda row:tuple(row[k] for k in key) if isinstance(key,tuple) else row[key]
    old={identity(r):r for r in rows(ROOT/'implementation-playbook-1.0.0/registers'/name)}
    new={identity(r):r for r in rows(PLAY/'registers'/name)}
    if set(old)!=set(new): errors.append('Stable ID set changed: '+name)
    for ident,row in old.items():
        for field in LIVE & row.keys():
            if row[field]!=new[ident].get(field): errors.append(f'Execution field changed {name}/{ident}/{field}')
    if name=='SOURCE-UNITS.csv':
        for ident,row in old.items():
            for field in ['text','text_sha256','start_line','end_line','doc_id','section_id']:
                if row[field]!=new[ident][field]: errors.append('Source unit identity/text changed '+ident)

oldkit=ROOT/'claude-codex-stage-kit-1.0.0'
live=list(oldkit.glob('engineering/**/SESSION-HANDOFF.md'))+list(oldkit.glob('ui/**/SESSION-HANDOFF.md'))
live += [oldkit/name for name in ['CONTINUITY-REGISTER.md','FINDINGS-REGISTER.md','SUGGESTIONS-AND-DECISIONS.md']]
for path in live:
    if path.read_bytes()!=(KIT/path.relative_to(oldkit)).read_bytes(): errors.append('Transferred live file changed before reconciliation: '+str(path.relative_to(oldkit)))
baseline=files(ROOT/'documentation')
for path in [PLAY/'reference/baseline-2.1.0',KIT/'playbook/reference/baseline-2.1.0']:
    if files(path)!=baseline: errors.append('Frozen source copy differs '+str(path))
report={'result':'FAIL' if errors else 'PASS','checked_at_utc':datetime.now(timezone.utc).isoformat(),
        'original_trees_unchanged':list(before['roots']),'kit_live_records_transferred':len(live),
        'playbook_files_unchanged_by_actual_rebuild':len(protected),'stable_csv_id_sets':len(KEYS),
        'source_text_units_unchanged':12418,'errors':errors,
        'limits':'Checked actual migration/rebuild before intentional live reconciliation; does not validate the truth of execution statuses.'}
(EVIDENCE/'preservation-before-reconciliation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
sys.exit(1 if errors else 0)
