from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks={'supervision/reviews/S1B/r42/S1B-REV-042.md':'7add16a48563e13d4efa4e2fcb153f0af05d980de8451b1cc4b3e1241c7ba273',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T1823.json':'22d45f9806d99aaffcff213af20daccf5ae3b98fd62fd610bb099274eedcc737',
 'supervision/reviews/S1B/r42/REVIEW-EVIDENCE-SHA256.json':'4f71ca17f73e4d54510e4d371e92b9046854c592bb52851ad1b290715aa1a11b'}
for name,expected in checks.items():assert sha(ROOT/name)==expected,name
evidence=json.loads((ROOT/'supervision/reviews/S1B/r42/REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in evidence:assert sha(ROOT/'supervision/reviews/S1B/r42'/row['path'])==row['sha256'],row['path']
assert len(evidence)==29
base=ROOT/'supervision/requests/S1A/S1A-REQ-042'
assert sha(base/'files-manifest.json')=='cd4e10732ddd87e820466af12240ee2b16d9302e28a50987f85480aec4060408'
rows=json.loads((base/'files-manifest.json').read_bytes())['files'];joined={}
for row in rows:
    name=row['path'];assert sha(base/name)==row['sha256'],name;assert sha(ROOT/name)==row['sha256'],name
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[name]=row['sha256'];assert sha(ROOT/'supervision/reviews/S1B/r42'/name)==row['sha256'],name
assert len(rows)==274 and len(joined)==237
entry_path='work/fixture_watchdog_review_reconciliation.md';entry=(ROOT/entry_path).read_text(encoding='utf-8')
live=json.loads((ROOT/'evidence/e0/resumed/watchdog042-freeze-verification.json').read_bytes())['live']
out=ROOT/'evidence/e0/resumed/r42-review-reconciliation.json';assert not out.exists();records=[]
for row in live:
    before=(ROOT/row['path']).read_bytes()
    assert hashlib.sha256(before).hexdigest()==row['after_sha256'],row['path'];assert b'E0-CHG-A53' not in before,row['path']
for row in live:
    name=row['path'];path=ROOT/name;before=path.read_bytes()
    with path.open('a',encoding='utf-8') as stream:stream.write('\n\n'+entry.rstrip()+'\n')
    after=path.read_bytes();assert after.startswith(before),name
    records.append({'path':name,'before_bytes':len(before),'before_sha256':hashlib.sha256(before).hexdigest(),
                    'after_bytes':len(after),'after_sha256':sha(path)})
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'r42_evidence_entries_verified':len(evidence),
    'immutable_request_and_current_members_verified':len(rows),'current_and_B_candidate_source_members_verified':len(joined),
    'live_prefixes_preserved':len(records),'live':records,'entry':entry_path,'entry_sha256':sha(ROOT/entry_path),
    'finding':'WDG042-F01','disposition':'OPEN_REPAIR_REQUIRED',
    'scope':'Sealed review reconciliation only; no repair, broad sweep or operational/qualified authority'},indent=2)+'\n').encode())
print(json.dumps({'r42_evidence':len(evidence),'request_and_current':len(rows),'current_and_B_code_source':len(joined),
    'live_prefixes':len(records),'finding':'WDG042-F01_OPEN'}))
