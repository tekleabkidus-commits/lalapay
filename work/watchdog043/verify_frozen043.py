from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(value):return hashlib.sha256(value).hexdigest()
base='supervision/requests/S1A/S1A-REQ-043';manifest=read(base+'/files-manifest.json')
assert sha(manifest)=='c8418fed0ad43a18880dfa3750acf24e7fa6bdf52c1390ca530904cd47cc7ca1'
rows=json.loads(manifest)['files']
for row in rows:
    assert sha(read(base+'/'+row['path']))==row['sha256'],row['path']
    assert sha(read(row['path']))==row['sha256'],row['path']
p=json.loads(read('work/watchdog043/PRESERVATION.json'))
for case in p['actual_command_evidence']:
    r=json.loads(read(case['receipt']));assert sha(read(case['log']))==r['log_sha256']
    assert sha(read(case['test_input']))==case['test_sha256'];assert sha(read(case['code_input']))==case['code_sha256']
live=[]
for row in p['pre_A54_live_records']:
    data=read(row['path']);assert sha(data[:row['after_bytes']])==row['after_sha256']
    live.append({'path':row['path'],'before_bytes':row['after_bytes'],'before_sha256':row['after_sha256'],
        'after_bytes':len(data),'after_sha256':sha(data)})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','frozen_and_current_members_verified':len(rows),
    'command_logs_and_input_identities_verified':len(p['actual_command_evidence']),'live_prefixes_preserved':len(live),
    'manifest_sha256':sha(manifest),'live':live,'finding':'WDG042-F01_OPEN_PENDING_INDEPENDENT_RETEST',
    'scope':'Bounded identity/provenance verification only; no scratch/writer/broad sweep/behavioral rerun or operational authority.'}
out=ROOT/'evidence/e0/resumed/watchdog043-freeze-verification.json';assert not out.exists()
out.write_bytes((json.dumps(result,indent=2)+'\n').encode());print(json.dumps({k:v for k,v in result.items() if k!='live'}))
