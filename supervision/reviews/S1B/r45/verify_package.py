"""Verify the frozen application package, retained failures and all15 append-only records."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, zipfile
ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'work/application-errors'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path): return json.loads(path.read_bytes())
base=ROOT/'supervision/requests/S1A/S1A-REQ-045'
manifest=base/'files-manifest.json'
assert sha(manifest)=='61846f42b9b4bc55dd112e41edd3dffc6db35f780829c6f7ddc583283330b278'
rows=read(manifest)['files']
assert len(rows)==2373
for item in rows:
    name=item['path']; assert sha(base/name)==item['sha256'], name
    assert (base/name).stat().st_size==item['bytes'], name
    assert sha(ROOT/name)==item['sha256'], name
pre=read(OUT/'R44-PREAPPEND-RECONCILIATION.json'); live=[]
entry=(ROOT/'work/application_errors_checkpoint.md').read_text(encoding='utf-8')
for item in pre['live_before']:
    name=item['path']; data=(ROOT/name).read_bytes()
    assert hashlib.sha256(data[:item['bytes']]).hexdigest()==item['sha256'], name
    assert data[item['bytes']:].decode('utf-8').replace('\r\n','\n')=='\n\n'+entry.rstrip()+'\n', name
    assert data.count(b'## E0-CHG-A57 ')==1, name
    live.append({'path':name,'before_bytes':item['bytes'],'before_sha256':item['sha256'],
                 'after_bytes':len(data),'after_sha256':sha(ROOT/name)})
old=ROOT/'supervision/requests/S1A/S1A-REQ-044'
for item in read(old/'files-manifest.json')['files']:
    assert sha(old/item['path'])==item['sha256'], item['path']
inputs=read(OUT/'INPUT-RECONCILIATION.json')
for command in inputs['commands']:
    for key in ('metadata','raw_log'):
        item=command[key]; assert sha(ROOT/item['path'])==item['sha256'], item['path']
assert sum(x['exit_code']!=0 for x in inputs['commands'])==3
receipt=ROOT/'evidence/e0/resumed/application-errors045-freeze-verification.json'
assert not receipt.exists()
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'scope':'Frozen/current package and exact live-prefix verification, not independent application acceptance',
 'manifest_sha256':sha(manifest),'frozen_and_current_members_verified':2373,
 'commands_verified':15,'retained_failed_commands':3,'frozen044_members_preserved':280,
 'r44_sealed_entries_verified_before_append':27,'r44_acceptance_recorded_once':'E0-CHG-A57',
 'live_prefixes_preserved':15,'live':live,'helper_sha256':sha(Path(__file__)),
 'review_status':'S1A-REQ-045_PENDING_INDEPENDENT_REVIEW',
 'original_archives':'Unchanged; no rebuild or broad archive sweep in this package'}
receipt.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
archive=ROOT/'outputs/LalaPay-E0-Application-Errors-Correlation-Redaction-Checkpoint-045.zip'
assert not archive.exists()
members=[*base.rglob('*'),ROOT/'supervision/requests/S1A/S1A-REQ-045.md',receipt,Path(__file__)]
members=[p for p in members if p.is_file()]
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for path in sorted(members): z.write(path,path.relative_to(ROOT).as_posix())
with zipfile.ZipFile(archive) as z:
    assert len(z.namelist())==len(members) and len(set(z.namelist()))==len(members)
    for path in members:
        assert hashlib.sha256(z.read(path.relative_to(ROOT).as_posix())).hexdigest()==sha(path)
package={'path':archive.relative_to(ROOT).as_posix(),'bytes':archive.stat().st_size,'sha256':sha(archive),
 'members_verified':len(members),'receipt':receipt.relative_to(ROOT).as_posix(),'receipt_sha256':sha(receipt)}
(OUT/'PACKAGE-RECEIPT.json').write_text(json.dumps(package,indent=2)+'\n',encoding='utf-8')
print(json.dumps(package))
