from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(value):return hashlib.sha256(value).hexdigest()
base='supervision/requests/S1A/S1A-REQ-039'
manifest=read(base+'/files-manifest.json')
assert sha(manifest)=='b67503cbb43b09fe316b9e40a726e2413515f225644ad8010c626e12a0c7c7f1'
rows=json.loads(manifest)['files']
for row in rows:
    assert sha(read(base+'/'+row['path']))==row['sha256'],row['path']
    assert sha(read(row['path']))==row['sha256'],row['path']
p=json.loads(read('work/transaction039/PRESERVATION.json'))
for case in p['actual_command_evidence']:
    r=json.loads(read(case['receipt']))
    assert sha(read(case['log']))==r['log_sha256']
    assert sha(read(case['test_input']))==case['test_sha256']
    assert sha(read(case['code_input']))==case['code_sha256']
live=[]
for row in p['pre_A46_live_records']:
    data=read(row['path']);assert sha(data[:row['after_bytes']])==row['after_sha256']
    live.append({'path':row['path'],'before_bytes':row['after_bytes'],'before_sha256':row['after_sha256'],
        'after_bytes':len(data),'after_sha256':sha(data)})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','frozen_and_current_members_verified':len(rows),
    'command_logs_and_input_identities_verified':len(p['actual_command_evidence']),'live_prefixes_preserved':len(live),
    'manifest_sha256':sha(manifest),'live':live,'scope':'Identity/provenance verification; no additional behavioral test or authority.'}
out=ROOT/'evidence/e0/resumed/transaction039-freeze-verification.json';assert not out.exists()
out.write_bytes((json.dumps(result,indent=2)+'\n').encode())
print(json.dumps({k:v for k,v in result.items() if k!='live'}))
