from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(value):return hashlib.sha256(value).hexdigest()
base='supervision/requests/S1A/S1A-REQ-044';manifest=read(base+'/files-manifest.json')
assert sha(manifest)=='92b7f9990f6875df1a97cd00a68aa90551d1e29da3ba63a0d4da7f8d511928c0'
rows=json.loads(manifest)['files']
for row in rows:
    assert sha(read(base+'/'+row['path']))==row['sha256'],row['path']
    assert sha(read(row['path']))==row['sha256'],row['path']
p=json.loads(read('work/watchdog044/PRESERVATION.json'))
for case in p['actual_command_evidence']:
    r=json.loads(read(case['receipt']));assert sha(read(case['log']))==r['log_sha256']
    for kind in ('test','code'):assert sha(read(case[kind+'_input']))==case[kind+'_sha256']
    assert sha(read(case['actual_controller_input']))==case['actual_controller_sha256']
    assert sha(read(case['test_seams_input']))==case['test_seams_sha256']
live=[]
for row in p['pre_A56_live_records']:
    data=read(row['path']);assert sha(data[:row['after_bytes']])==row['after_sha256']
    live.append({'path':row['path'],'before_bytes':row['after_bytes'],'before_sha256':row['after_sha256'],
        'after_bytes':len(data),'after_sha256':sha(data)})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','frozen_and_current_members_verified':len(rows),
    'command_logs_and_input_identities_verified':len(p['actual_command_evidence']),'retained_failed_commands':1,
    'live_prefixes_preserved':len(live),'manifest_sha256':sha(manifest),'live':live,
    'scope':'Bounded identity/provenance verification only; no scratch/writer/broad sweep/behavioral rerun or operational authority.'}
out=ROOT/'evidence/e0/resumed/watchdog044-freeze-verification.json';assert not out.exists()
out.write_bytes((json.dumps(result,indent=2)+'\n').encode());print(json.dumps({k:v for k,v in result.items() if k!='live'}))
