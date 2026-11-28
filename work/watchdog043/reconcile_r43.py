from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks={'supervision/reviews/S1B/r43/S1B-REV-043.md':'3b5f5a9036ecddc6ede0e240e5d65ebc58d441b0fa565e8503992b24130eef40',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T1839.json':'48a17a54ca8895a9eafae724b851f039ebb561ab8c518121ed9a2d58f26d8820',
 'supervision/reviews/S1B/r43/REVIEW-EVIDENCE-SHA256.json':'a1eefcee063a21cc70726fccf64884bc35fd366be8ebd964ce1809699286e046'}
for name,expected in checks.items():assert sha(ROOT/name)==expected,name
evidence=json.loads((ROOT/'supervision/reviews/S1B/r43/REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in evidence:assert sha(ROOT/'supervision/reviews/S1B/r43'/row['path'])==row['sha256'],row['path']
assert len(evidence)==24
base=ROOT/'supervision/requests/S1A/S1A-REQ-043'
assert sha(base/'files-manifest.json')=='c8418fed0ad43a18880dfa3750acf24e7fa6bdf52c1390ca530904cd47cc7ca1'
rows=json.loads((base/'files-manifest.json').read_bytes())['files'];joined={}
for row in rows:
    name=row['path'];assert sha(base/name)==row['sha256'],name;assert sha(ROOT/name)==row['sha256'],name
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[name]=row['sha256'];assert sha(ROOT/'supervision/reviews/S1B/r43'/name)==row['sha256'],name
assert len(rows)==284 and len(joined)==237
entry_path='work/fixture_watchdog_phase_review_reconciliation.md';entry=(ROOT/entry_path).read_text(encoding='utf-8')
live=json.loads((ROOT/'evidence/e0/resumed/watchdog043-freeze-verification.json').read_bytes())['live']
out=ROOT/'evidence/e0/resumed/r43-acceptance-reconciliation.json';assert not out.exists();records=[]
for row in live:
    before=(ROOT/row['path']).read_bytes()
    assert hashlib.sha256(before).hexdigest()==row['after_sha256'],row['path'];assert b'E0-CHG-A55' not in before,row['path']
for row in live:
    name=row['path'];path=ROOT/name;before=path.read_bytes()
    with path.open('a',encoding='utf-8') as stream:stream.write('\n\n'+entry.rstrip()+'\n')
    after=path.read_bytes();assert after.startswith(before),name
    records.append({'path':name,'before_bytes':len(before),'before_sha256':hashlib.sha256(before).hexdigest(),
                    'after_bytes':len(after),'after_sha256':sha(path)})
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'r43_evidence_entries_verified':len(evidence),
    'immutable_request_and_current_members_verified':len(rows),'current_and_B_candidate_source_members_verified':len(joined),
    'live_prefixes_preserved':len(records),'live':records,'entry':entry_path,'entry_sha256':sha(ROOT/entry_path),
    'finding':'WDG042-F01','disposition':'CLOSED_SCOPED_INDEPENDENT_RETEST',
    'scope':'Independent PASS within phase compatibility repair only; no broad sweep or operational/qualified authority'},indent=2)+'\n').encode())
print(json.dumps({'r43_evidence':len(evidence),'request_and_current':len(rows),'current_and_B_code_source':len(joined),
    'live_prefixes':len(records),'finding':'WDG042-F01_CLOSED'}))
