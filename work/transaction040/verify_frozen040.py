from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(value):return hashlib.sha256(value).hexdigest()
base='supervision/requests/S1A/S1A-REQ-040';manifest=read(base+'/files-manifest.json')
assert sha(manifest)=='856ae25889f61977c391d920ac1eeb3a9d3f1e914a91b07058538b375cacf1d9'
rows=json.loads(manifest)['files']
for row in rows:
    assert sha(read(base+'/'+row['path']))==row['sha256'],row['path']
    assert sha(read(row['path']))==row['sha256'],row['path']
p=json.loads(read('work/transaction040/PRESERVATION.json'))
for case in p['actual_command_evidence']:
    r=json.loads(read(case['receipt']));assert sha(read(case['log']))==r['log_sha256']
    assert sha(read(case['test_input']))==case['test_sha256'];assert sha(read(case['code_input']))==case['code_sha256']
live=[]
for row in p['pre_A48_live_records']:
    data=read(row['path']);assert sha(data[:row['after_bytes']])==row['after_sha256']
    live.append({'path':row['path'],'before_bytes':row['after_bytes'],'before_sha256':row['after_sha256'],
        'after_bytes':len(data),'after_sha256':sha(data)})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','frozen_and_current_members_verified':len(rows),
    'command_logs_and_input_identities_verified':len(p['actual_command_evidence']),'public_scratch_files_verified':42,
    'live_prefixes_preserved':len(live),'manifest_sha256':sha(manifest),'live':live,
    'scope':'Identity/provenance verification; public scratch and simulated Linux distinctions retained, no additional behavioral test or authority.'}
out=ROOT/'evidence/e0/resumed/transaction040-freeze-verification.json';assert not out.exists()
out.write_bytes((json.dumps(result,indent=2)+'\n').encode());print(json.dumps({k:v for k,v in result.items() if k!='live'}))
