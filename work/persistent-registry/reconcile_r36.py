from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks={'supervision/reviews/S1B/r36/S1B-REV-036.md':'0b7d50864a4fb98c29f8d62b4184d58af711695a7734583234dd89337eeb659d',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T0738.json':'bc099ac44ee076e71f7a0974727191365973e119c77cb9f5a466a547610c8ce9',
 'supervision/reviews/S1B/r36/REVIEW-EVIDENCE-SHA256.json':'31542709fcde34a59e308f0ce5ec0e9ebace49fb7499b273b4a549272b63d6ff'}
for name,value in checks.items():assert sha(ROOT/name)==value,name
evidence=json.loads((ROOT/'supervision/reviews/S1B/r36/REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in evidence:assert sha(ROOT/'supervision/reviews/S1B/r36'/row['path'])==row['sha256'],row['path']
joined={};counts=[]
for request in ('035','036'):
    base=ROOT/'supervision/requests/S1A'/('S1A-REQ-'+request)
    rows=json.loads((base/'files-manifest.json').read_bytes())['files'];counts.append(len(rows))
    for row in rows:
        assert sha(base/row['path'])==row['sha256'],row['path']
        if row['path'].startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):joined[row['path']]=row['sha256']
for name,value in joined.items():assert sha(ROOT/name)==value,name
entry_path='work/fixture_registry_review_reconciliation.md';entry=(ROOT/entry_path).read_text(encoding='utf-8')
live=json.loads((ROOT/'evidence/e0/resumed/registry-followon-preparation.json').read_bytes())['live']
out=ROOT/'evidence/e0/resumed/r36-acceptance-reconciliation.json';assert not out.exists()
records=[]
for old in live:
    name=old['path'];path=ROOT/name;before=path.read_bytes()
    assert before.startswith((ROOT/'supervision/requests/S1A/S1A-REQ-036'/name).read_bytes())
    assert b'E0-CHG-A41' not in before
    with path.open('a',encoding='utf-8') as f:f.write('\n\n'+entry.rstrip()+'\n')
    assert path.read_bytes().startswith(before)
    records.append({'path':name,'before_bytes':len(before),'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':sha(path)})
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'r36_evidence_entries_verified':len(evidence),
    'base_overlay_members_verified':counts,'current_candidate_source_identities_verified':len(joined),'live_prefixes_preserved':len(records),
    'live':records,'entry':entry_path,'entry_sha256':sha(ROOT/entry_path),'scope':'F01/F02/F03 scoped closed; no operational qualification'},indent=2)+'\n').encode())
print(json.dumps({'evidence':len(evidence),'base_overlay':counts,'current_code_source':len(joined),'live_prefixes':len(records)}))
