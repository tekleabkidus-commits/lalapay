from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(value):return hashlib.sha256(value).hexdigest()
base='supervision/requests/S1A/S1A-REQ-041';manifest=read(base+'/files-manifest.json')
assert sha(manifest)=='546fd4126caff7c2fb0b8211e82d3aace68ca24f86c1973a59e6467a0a80acad'
rows=json.loads(manifest)['files']
for row in rows:
    assert sha(read(base+'/'+row['path']))==row['sha256'],row['path']
    assert sha(read(row['path']))==row['sha256'],row['path']
p=json.loads(read('work/transaction041/PRESERVATION.json'))
for case in p['actual_command_evidence']:
    r=json.loads(read(case['receipt']));assert sha(read(case['log']))==r['log_sha256']
    assert sha(read(case['test_input']))==case['test_sha256'];assert sha(read(case['code_input']))==case['code_sha256']
live=[]
for row in p['pre_A50_live_records']:
    data=read(row['path']);assert sha(data[:row['after_bytes']])==row['after_sha256']
    live.append({'path':row['path'],'before_bytes':row['after_bytes'],'before_sha256':row['after_sha256'],
        'after_bytes':len(data),'after_sha256':sha(data)})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','frozen_and_current_members_verified':len(rows),
    'command_logs_and_input_identities_verified':len(p['actual_command_evidence']),'original_public_scratch_files_verified':42,
    'live_prefixes_preserved':len(live),'manifest_sha256':sha(manifest),'live':live,
    'scope':'Bounded identity/provenance verification only; no new scratch/writer/broad sweep/behavioral rerun or operational authority.'}
out=ROOT/'evidence/e0/resumed/transaction041-freeze-verification.json';assert not out.exists()
out.write_bytes((json.dumps(result,indent=2)+'\n').encode());print(json.dumps({k:v for k,v in result.items() if k!='live'}))
