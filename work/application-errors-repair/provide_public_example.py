"""Recover the public example from immutable016 and actual historical run inventories."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(__file__).resolve().parent/'public-example'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def row(path):return {'path':path.relative_to(ROOT).as_posix(),'bytes':path.stat().st_size,'sha256':sha(path)}
request=ROOT/'supervision/requests/S1A/S1A-REQ-016'
assert sha(request/'files-manifest.json')=='6f72e58db56132f2f2da33b0ade4b2958faa7c6ee1d4a884be9a6704fcc3b480'
manifest={x['path']:x for x in json.loads((request/'files-manifest.json').read_bytes())['files']}
name='application/.env.example'; expected='464604db82e6fb659097ace370e64441101db982e30ed824e3771f8ed3faa433'
assert manifest[name]['sha256']==expected and manifest[name]['bytes']==202
source=request/name; assert sha(source)==expected and source.stat().st_size==202
other=ROOT/'supervision/reviews/S1B/r16/application/.env.example';assert sha(other)==expected
proof=[]
for leaf in ('application-before.json','application-after.json'):
    path=ROOT/'evidence/e0/E0.06/20260909T030632-e3322050'/leaf
    rel=path.relative_to(ROOT).as_posix()
    assert sha(path)==manifest[rel]['sha256'] and sha(request/rel)==manifest[rel]['sha256'],rel
    assert json.loads(path.read_bytes())['.env.example']==expected
    proof.append(row(path))
assert sha(ROOT/name)==expected
target=OUT/name;assert not OUT.exists();target.parent.mkdir(parents=True);target.write_bytes(source.read_bytes())
result={'at_utc':datetime.now(timezone.utc).isoformat(),'recovered_from':row(source),
 'immutable016_manifest':row(request/'files-manifest.json'),'independent_B016_copy':row(other),
 'actual_20260909T030632_before_after_inventories':proof,'current_example_matches':row(ROOT/name),
 'supplement':row(target),
 'qualification':'The source bytes come from immutable016 and match before/after maps contemporaneous with the 03:06 E0 run, plus the independent B016 copy. The generic author commands for045 excluded every .env-prefixed file; those later command maps cannot retrospectively prove this omitted input. This is a separately disclosed historical input for reconstruction/retest, not an alteration of045 or a claim of contemporaneous045 capture.',
 'public_only':'Four non-secret example configuration entries and one comment; a reference URI names an unavailable secret, not its value. No other .env file is read or admitted.',
 'helper_sha256':sha(Path(__file__))}
(OUT/'PROVENANCE.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'example_bytes':202,'example_sha256':expected,'provenance_sha256':sha(OUT/'PROVENANCE.json')}))
