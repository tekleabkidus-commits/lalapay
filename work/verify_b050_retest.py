"""Read-only verification of B050's sealed retest; no closure or new checkpoint."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
ROOT=Path(__file__).resolve().parents[1];review=ROOT/'supervision/reviews/S1B/r50'
def read(p):return (Path('\\\\?\\'+str(p.resolve())) if os.name=='nt' else p).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
report=read(review/'S1B-REV-050.md');seal=read(review/'REVIEW-EVIDENCE-SHA256.json')
assert sha(report)=='06bfb1f246c90803e82fc010e1f9dcda9e8922a75a78202474dff86644cc6602'
assert sha(seal)=='9c27e934871752f3a1c642c114ddeafa1faec51ef817fa6df99280cd965a34a9'
rows=json.loads(seal)['files'];assert len(rows)==182
for row in rows:
    content=read(review/row['path']);assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
index=ROOT/'supervision/reviews/S1B/REVIEW-INDEX-20260910T1546.json'
assert sha(read(index))=='4ecb43d48c4167bf0f40b61a783a9af4226d22b28755c5b65eb4b86b4f47c04c'
out=ROOT/'evidence/e0/resumed/b050-retest-identity.json';assert not out.exists()
record={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','sealed_entries_verified':len(rows),
 'report_sha256':sha(report),'seal_sha256':sha(seal),'index_sha256':sha(read(index)),
 'finding_status':'SCN049-F01/F02 INDEPENDENT_RETEST_PASS_PENDING_LEAD_VERIFICATION',
 'scope':'Author identity verification only; no new tests, handoff append, checkpoint or closure.'}
out.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','entries':len(rows),'receipt':out.relative_to(ROOT).as_posix(),'receipt_sha256':sha(read(out))}))
