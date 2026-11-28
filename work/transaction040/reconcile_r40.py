from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks={'supervision/reviews/S1B/r40/S1B-REV-040.md':'88f8af1f29db54d071fcf7b158645cc31eabd4637f47a6036b167061446a468c',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T1133.json':'6420db3e63fc78f75d3f665380ced323cf45142b060fff07da3cc32fbba091b4',
 'supervision/reviews/S1B/r40/REVIEW-EVIDENCE-SHA256.json':'aa8281a7be27cca7c0e09dbdc9240dc1e761683080a02486ac47f7b843c2e6b7'}
for name,expected in checks.items():assert sha(ROOT/name)==expected,name
evidence=json.loads((ROOT/'supervision/reviews/S1B/r40/REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in evidence:assert sha(ROOT/'supervision/reviews/S1B/r40'/row['path'])==row['sha256'],row['path']
assert len(evidence)==28
base=ROOT/'supervision/requests/S1A/S1A-REQ-040'
assert sha(base/'files-manifest.json')=='856ae25889f61977c391d920ac1eeb3a9d3f1e914a91b07058538b375cacf1d9'
rows=json.loads((base/'files-manifest.json').read_bytes())['files'];joined={};scratch=0
for row in rows:
    name=row['path'];assert sha(base/name)==row['sha256'],name
    assert sha(ROOT/name)==row['sha256'],name
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[name]=row['sha256'];assert sha(ROOT/'supervision/reviews/S1B/r40'/name)==row['sha256'],name
    if name.startswith('work/transaction040/public-scratch-') and not name.endswith('/RESULTS.json'):scratch+=1
assert len(rows)==313 and len(joined)==231 and scratch==42
entry_path='work/fixture_physical_review_reconciliation.md';entry=(ROOT/entry_path).read_text(encoding='utf-8')
live=json.loads((ROOT/'evidence/e0/resumed/transaction040-freeze-verification.json').read_bytes())['live']
out=ROOT/'evidence/e0/resumed/r40-acceptance-reconciliation.json';assert not out.exists();records=[]
for row in live:
    before=(ROOT/row['path']).read_bytes()
    assert hashlib.sha256(before).hexdigest()==row['after_sha256'],row['path']
    assert b'E0-CHG-A49' not in before,row['path']
for row in live:
    name=row['path'];path=ROOT/name;before=path.read_bytes()
    with path.open('a',encoding='utf-8') as stream:stream.write('\n\n'+entry.rstrip()+'\n')
    after=path.read_bytes();assert after.startswith(before),name
    records.append({'path':name,'before_bytes':len(before),'before_sha256':hashlib.sha256(before).hexdigest(),
                    'after_bytes':len(after),'after_sha256':sha(path)})
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'r40_evidence_entries_verified':len(evidence),
    'immutable_request_and_current_members_verified':len(rows),'current_and_B_candidate_source_members_verified':len(joined),
    'original_public_scratch_files_verified':scratch,'live_prefixes_preserved':len(records),'live':records,
    'entry':entry_path,'entry_sha256':sha(ROOT/entry_path),
    'scope':'Independent PASS within proposed physical-adapter preparation; simulated controls and original Windows scratch only, no operational/qualified authority'},indent=2)+'\n').encode())
print(json.dumps({'r40_evidence':len(evidence),'request_and_current':len(rows),'current_and_B_code_source':len(joined),
    'scratch_files':scratch,'live_prefixes':len(records)}))
