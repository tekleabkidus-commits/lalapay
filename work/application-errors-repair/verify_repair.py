"""Verify recovered046 and create a new ZIP without touching historical packages."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[2];OUT=Path(__file__).resolve().parent
base=ROOT/'supervision/requests/S1A/S1A-REQ-046'
def extended(p):return Path('\\\\?\\'+str(p.resolve()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
manifest=base/'files-manifest.json'
assert sha(manifest)=='90b69617071b9ca841fd32a612e60b1987a0f413a81441c7e6aee1ce303c16b9'
rows=read(manifest)['files'];assert len(rows)==8865
for item in rows:
    name=item['path'];assert sha(extended(base/name))==item['sha256'],name
    assert extended(base/name).stat().st_size==item['bytes'],name
    assert sha(extended(ROOT/name))==item['sha256'],name
pre=read(OUT/'PRE-FREEZE-RECONCILIATION.json');live=[]
entry=(ROOT/'work/application_errors_repair_checkpoint.md').read_text(encoding='utf-8')
for item in pre['live_before']:
    data=(ROOT/item['path']).read_bytes()
    assert hashlib.sha256(data[:item['bytes']]).hexdigest()==item['sha256'],item['path']
    assert data[item['bytes']:].decode('utf-8').replace('\r\n','\n')=='\n\n'+entry.rstrip()+'\n',item['path']
    assert data.count(b'## E0-CHG-A58 ')==1,item['path']
    live.append({'path':item['path'],'before_bytes':item['bytes'],'before_sha256':item['sha256'],
      'after_bytes':len(data),'after_sha256':sha(ROOT/item['path'])})
receipt=ROOT/'evidence/e0/resumed/application-errors046-freeze-verification.json';assert not receipt.exists()
receipt.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'scope':'Recovered frozen/current package, raw command identities and exact single live append; not independent finding closure',
 'manifest_sha256':sha(manifest),'frozen_and_current_members_verified':8865,'application_inputs':776,
 'repair_commands':10,'failed_static_commands_retained':1,'expected_missing_fixture_failure_retained':True,
 'r45_sealed_evidence_verified_before_append':51,'original045_frozen_verified_before_append':2373,
 'live_prefixes_preserved':15,'live':live,'recovery':read(manifest)['recovery'],
 'findings':{'APP045-F01':'OPEN_PENDING_RETEST','APP045-F02':'OPEN_PENDING_RETEST'},
 'helper_sha256':sha(Path(__file__))},indent=2)+'\n',encoding='utf-8')
archive=ROOT/'outputs/LalaPay-E0-Application-Logging-Repair-Checkpoint-046.zip';assert not archive.exists()
members=[p for p in extended(base).rglob('*') if p.is_file()]
members += [extended(ROOT/'supervision/requests/S1A/S1A-REQ-046.md'),extended(receipt),extended(Path(__file__))]
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for path in sorted(members):z.write(path,path.relative_to(extended(ROOT)).as_posix())
with zipfile.ZipFile(archive) as z:
    assert len(z.namelist())==len(members) and len(set(z.namelist()))==len(members)
    for path in members:assert hashlib.sha256(z.read(path.relative_to(extended(ROOT)).as_posix())).hexdigest()==sha(path)
result={'path':archive.relative_to(ROOT).as_posix(),'bytes':archive.stat().st_size,'sha256':sha(archive),
 'members_verified':len(members),'receipt':receipt.relative_to(ROOT).as_posix(),'receipt_sha256':sha(receipt)}
(OUT/'PACKAGE-RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
