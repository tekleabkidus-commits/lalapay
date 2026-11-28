from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks={'supervision/reviews/S1B/r39/S1B-REV-039.md':'c3f9b0d62324be1a347535ec4513a430deb3c4e57245059f0c61f5beca589af5',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T0916.json':'77d3831abfffd3057537281197546af6ef9475bd0dd3033bf70b7925926ecedb',
 'supervision/reviews/S1B/r39/REVIEW-EVIDENCE-SHA256.json':'06c67d71479d4e30e74dd85e94fda11b18be712fda6b4227bc9d624102e5d8e9'}
for name,expected in checks.items():assert sha(ROOT/name)==expected,name
evidence=json.loads((ROOT/'supervision/reviews/S1B/r39/REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in evidence:assert sha(ROOT/'supervision/reviews/S1B/r39'/row['path'])==row['sha256'],row['path']
assert len(evidence)==30
base=ROOT/'supervision/requests/S1A/S1A-REQ-039'
assert sha(base/'files-manifest.json')=='b67503cbb43b09fe316b9e40a726e2413515f225644ad8010c626e12a0c7c7f1'
rows=json.loads((base/'files-manifest.json').read_bytes())['files'];joined={}
for row in rows:
    name=row['path'];assert sha(base/name)==row['sha256'],name
    assert sha(ROOT/name)==row['sha256'],name
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[name]=row['sha256'];assert sha(ROOT/'supervision/reviews/S1B/r39'/name)==row['sha256'],name
assert len(rows)==274 and len(joined)==228
entry_path='work/fixture_transaction_review_reconciliation.md';entry=(ROOT/entry_path).read_text(encoding='utf-8')
live=json.loads((ROOT/'evidence/e0/resumed/transaction039-freeze-verification.json').read_bytes())['live']
out=ROOT/'evidence/e0/resumed/r39-acceptance-reconciliation.json';assert not out.exists();records=[]
# Preflight every live record before changing any one of them.
for row in live:
    before=(ROOT/row['path']).read_bytes()
    assert hashlib.sha256(before).hexdigest()==row['after_sha256'],row['path']
    assert b'E0-CHG-A47' not in before,row['path']
for row in live:
    name=row['path'];path=ROOT/name;before=path.read_bytes()
    with path.open('a',encoding='utf-8') as stream:stream.write('\n\n'+entry.rstrip()+'\n')
    after=path.read_bytes();assert after.startswith(before),name
    records.append({'path':name,'before_bytes':len(before),'before_sha256':hashlib.sha256(before).hexdigest(),
                    'after_bytes':len(after),'after_sha256':sha(path)})
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'r39_evidence_entries_verified':len(evidence),
    'immutable_request_members_verified':len(rows),'current_and_B_candidate_source_members_verified':len(joined),
    'live_prefixes_preserved':len(records),'live':records,'entry':entry_path,'entry_sha256':sha(ROOT/entry_path),
    'scope':'Independent PASS within proposed public memory-backed transaction preparation; no operational/qualified authority'},indent=2)+'\n').encode())
print(json.dumps({'r39_evidence':len(evidence),'request_members':len(rows),'current_and_B_code_source':len(joined),'live_prefixes':len(records)}))
