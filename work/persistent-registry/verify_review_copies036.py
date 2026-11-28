from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
manifest=json.loads((ROOT/'supervision/requests/S1A/S1A-REQ-035/files-manifest.json').read_bytes())
rows=[r for r in manifest['files'] if r['path'].startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/'))]
for row in rows:
    path=ROOT/'supervision/reviews/S1B/r35'/row['path']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256'],row['path']
assert len(rows)==222
out=ROOT/'work/persistent-registry/REPAIR036-REVIEW-COPIES.json'
assert not out.exists()
out.write_bytes((json.dumps({'B_original_candidate_and_source_members_verified':len(rows),'bindings':rows},indent=2)+'\n').encode())
selection=ROOT/'work/persistent-registry/selection036.json'
value=json.loads(selection.read_bytes())
value['files']+=['work/persistent-registry/verify_review_copies036.py','work/persistent-registry/REPAIR036-REVIEW-COPIES.json']
selection.write_bytes((json.dumps(value,indent=2)+'\n').encode())
print('PASS:222 original B candidate/source copies match immutable REQ035; added verification to unfrozen036 selection.')
