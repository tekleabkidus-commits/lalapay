from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks={'supervision/reviews/S1B/r41/S1B-REV-041.md':'4c1754d00fdf83853144bc8ee96cadbfa45508076bb8ffd4cb71872dcd14cbd3',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T1218.json':'1d29e0843e2feed55d819f8d2dfb3db57aec15f168c73d446bf3d7d5153893c4',
 'supervision/reviews/S1B/r41/REVIEW-EVIDENCE-SHA256.json':'26d61150ab520d458632115a8844249d9a343b1bc0f3e16414f98557d5bb9377'}
for name,expected in checks.items():assert sha(ROOT/name)==expected,name
evidence=json.loads((ROOT/'supervision/reviews/S1B/r41/REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in evidence:assert sha(ROOT/'supervision/reviews/S1B/r41'/row['path'])==row['sha256'],row['path']
assert len(evidence)==25
base=ROOT/'supervision/requests/S1A/S1A-REQ-041'
assert sha(base/'files-manifest.json')=='546fd4126caff7c2fb0b8211e82d3aace68ca24f86c1973a59e6467a0a80acad'
rows=json.loads((base/'files-manifest.json').read_bytes())['files'];joined={}
for row in rows:
    name=row['path'];assert sha(base/name)==row['sha256'],name;assert sha(ROOT/name)==row['sha256'],name
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[name]=row['sha256'];assert sha(ROOT/'supervision/reviews/S1B/r41'/name)==row['sha256'],name
assert len(rows)==318 and len(joined)==234
scratch=json.loads((ROOT/'work/transaction041/scratch-read-comparison.json').read_bytes())['original_files']
for row in scratch:
    p=ROOT/row['path'];node=p.stat();assert sha(p)==row['sha256'],row['path']
    assert (node.st_dev,node.st_ino,node.st_size,node.st_mtime_ns)==(row['device'],row['inode'],row['bytes'],row['mtime_ns'])
assert len(scratch)==42
entry_path='work/fixture_retained_review_reconciliation.md';entry=(ROOT/entry_path).read_text(encoding='utf-8')
live=json.loads((ROOT/'evidence/e0/resumed/transaction041-freeze-verification.json').read_bytes())['live']
out=ROOT/'evidence/e0/resumed/r41-acceptance-reconciliation.json';assert not out.exists();records=[]
for row in live:
    before=(ROOT/row['path']).read_bytes()
    assert hashlib.sha256(before).hexdigest()==row['after_sha256'],row['path'];assert b'E0-CHG-A51' not in before,row['path']
for row in live:
    name=row['path'];path=ROOT/name;before=path.read_bytes()
    with path.open('a',encoding='utf-8') as stream:stream.write('\n\n'+entry.rstrip()+'\n')
    after=path.read_bytes();assert after.startswith(before),name
    records.append({'path':name,'before_bytes':len(before),'before_sha256':hashlib.sha256(before).hexdigest(),
                    'after_bytes':len(after),'after_sha256':sha(path)})
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'r41_evidence_entries_verified':len(evidence),
    'immutable_request_and_current_members_verified':len(rows),'current_and_B_candidate_source_members_verified':len(joined),
    'original_public_scratch_files_and_stat_identities_verified':len(scratch),'live_prefixes_preserved':len(records),'live':records,
    'entry':entry_path,'entry_sha256':sha(ROOT/entry_path),
    'scope':'Independent PASS within pure retained-decoder preparation; no operational/qualified authority or broad sweep'},indent=2)+'\n').encode())
print(json.dumps({'r41_evidence':len(evidence),'request_and_current':len(rows),'current_and_B_code_source':len(joined),
    'original_scratch_identities':len(scratch),'live_prefixes':len(records)}))
