from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks={'supervision/reviews/S1B/r38/S1B-REV-038.md':'bd1e9e10f30f0c4504dece6eb0f47aafe4d471d38f8ba84d482191054683f1c2',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T0830.json':'bb2fd48f1b3536370c25b0863b5fb4d9654e0def863eef0a542358c4bf3e07dd',
 'supervision/reviews/S1B/r38/REVIEW-EVIDENCE-SHA256.json':'e66508d194196380649743830369fe1ecc1495b46cd623852f8daa08e5570651'}
for name,expected in checks.items():assert sha(ROOT/name)==expected,name
evidence=json.loads((ROOT/'supervision/reviews/S1B/r38/REVIEW-EVIDENCE-SHA256.json').read_bytes())['files']
for row in evidence:assert sha(ROOT/'supervision/reviews/S1B/r38'/row['path'])==row['sha256'],row['path']
assert len(evidence)==52
joined={};counts=[]
for number,expected in [('037','c59dd8f7855ef45ad981425e471e58c073a41a14e9c93114f0e78b51f142f342'),
                        ('038','492f512726cedf9585b1b52a8ac0fa65b4264199aa248f2ca6ba26bb78f40798')]:
    base=ROOT/'supervision/requests/S1A'/('S1A-REQ-'+number)
    assert sha(base/'files-manifest.json')==expected
    rows=json.loads((base/'files-manifest.json').read_bytes())['files'];counts.append(len(rows))
    for row in rows:
        name=row['path'];assert sha(base/name)==row['sha256'],name
        if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):joined[name]=row['sha256']
for name,expected in joined.items():
    assert sha(ROOT/name)==expected,name
    assert sha(ROOT/'supervision/reviews/S1B/r38'/name)==expected,name
assert len(joined)==225
entry_path='work/fixture_catalog_review_reconciliation.md';entry=(ROOT/entry_path).read_text(encoding='utf-8')
live=json.loads((ROOT/'evidence/e0/resumed/catalog-followon-preparation.json').read_bytes())['live']
out=ROOT/'evidence/e0/resumed/r38-acceptance-reconciliation.json';assert not out.exists();records=[]
for row in live:
    name=row['path'];path=ROOT/name;before=path.read_bytes()
    assert before.startswith((ROOT/'supervision/requests/S1A/S1A-REQ-038'/name).read_bytes()),name
    assert b'E0-CHG-A45' not in before,name
    with path.open('a',encoding='utf-8') as stream:stream.write('\n\n'+entry.rstrip()+'\n')
    after=path.read_bytes();assert after.startswith(before),name
    records.append({'path':name,'before_bytes':len(before),'before_sha256':hashlib.sha256(before).hexdigest(),
                    'after_bytes':len(after),'after_sha256':sha(path)})
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'r38_evidence_entries_verified':len(evidence),
    'base_overlay_members_verified':counts,'current_and_B_candidate_source_members_verified':len(joined),
    'live_prefixes_preserved':len(records),'live':records,'entry':entry_path,'entry_sha256':sha(ROOT/entry_path),
    'scope':'S1B-CAT-037-F01 independently closed within pure stable-input validation; no operational/qualified authority'},indent=2)+'\n').encode())
print(json.dumps({'r38_evidence':len(evidence),'base_overlay':counts,'current_and_B_code_source':len(joined),'live_prefixes':len(records)}))
