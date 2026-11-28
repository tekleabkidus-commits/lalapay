"""Complete only missing046 copies after verifying the one-time all15 append."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2];OUT=Path(__file__).resolve().parent
base=ROOT/'supervision/requests/S1A/S1A-REQ-046'
def extended(p):return Path('\\\\?\\'+str(p.resolve()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert base.is_dir() and not (base/'files-manifest.json').exists()
pre=json.loads((OUT/'PRE-FREEZE-RECONCILIATION.json').read_bytes())
entry=(ROOT/'work/application_errors_repair_checkpoint.md').read_text(encoding='utf-8')
for item in pre['live_before']:
    data=(ROOT/item['path']).read_bytes()
    assert hashlib.sha256(data[:item['bytes']]).hexdigest()==item['sha256'],item['path']
    assert data[item['bytes']:].decode('utf-8').replace('\r\n','\n')=='\n\n'+entry.rstrip()+'\n',item['path']
    assert data.count(b'## E0-CHG-A58 ')==1,item['path']
selection=json.loads((OUT/'selection046.json').read_bytes())
names=set(selection['files'])|{x['path'] for x in pre['live_before']}|{
 'work/application_errors_repair_checkpoint.md','work/application-errors-repair/selection046.json',
 'work/freeze_fixture_increment.py','work/application-errors-repair/WINDOWS-FREEZE-RECOVERY.md',
 'work/application-errors-repair/recover_freeze046.py'}
prior=[]
for path in extended(base).rglob('*'):
    if path.is_file():
        name=path.relative_to(extended(base)).as_posix();assert name in names,name
        assert sha(path)==sha(extended(ROOT/name)),name
        prior.append(name)
rows=[];missing=0;long_paths=0
for name in sorted(names):
    relative=Path(name);assert not relative.is_absolute() and '..' not in relative.parts,name
    target=(base/relative).resolve();assert target.is_relative_to(base.resolve()),name
    source=(ROOT/relative).resolve();assert source.is_relative_to(ROOT.resolve()),name
    data=extended(source).read_bytes();dest=extended(target)
    if dest.exists():assert dest.read_bytes()==data,name
    else:
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data);missing+=1
    assert dest.read_bytes()==data,name
    long_paths+=len(str(target))>=260
    rows.append({'path':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
manifest={'request':'S1A-REQ-046','at_utc':datetime.now(timezone.utc).isoformat(),'branch':'main','HEAD':None,
 'base_request':selection['base_request'],'live_prefixes_preserved':15,'files':rows,
 'recovery':{'first_freeze_failed_before_manifest':True,'prior_exact_copies_preserved':len(prior),
 'missing_copies_completed':missing,'targets_at_least_260_characters':long_paths,'handoff_reappended':False}}
(base/'files-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(rows),'manifest_sha256':sha(base/'files-manifest.json'),'recovery':manifest['recovery']}))
