from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import sys
sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parents[3]
request=root/'supervision/requests/S2A/S2A-REQ-044'
out=root/'supervision/reviews/S2B/review-044'
assert not out.exists(), 'One-time capture already exists'
raw=(request/'SNAPSHOT-MANIFEST.json').read_bytes()
assert sha256(raw).hexdigest()=='2f5b09e841900f26ba1210a2e40c0c991c3c193d5347f340d56168b40477e4dc'
m=json.loads(raw)
assert len(m['files'])==1226
seen=set(); paths={}; payloads=[]
for e in m['files']:
    archive=e['archivePath']
    target=(out/'snapshot'/archive).resolve()
    assert target.is_relative_to(out.resolve()) and archive not in seen and e['path'] not in paths
    seen.add(archive);paths[e['path']]=archive
    b=(request/'snapshot'/archive).read_bytes()
    assert len(b)==e['bytes'] and sha256(b).hexdigest()==e['sha256'],e['path']
    payloads.append((e,b))
out.mkdir(parents=True)
(out/'REQUEST-MANIFEST.json').write_bytes(raw)
(out/'REQUEST.md').write_bytes(request.with_suffix('.md').read_bytes())
(out/'capture_lifecycle_044.py').write_bytes(Path(__file__).read_bytes())
frontend=[]
for e,b in payloads:
    target=out/'snapshot'/e['archivePath'];target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
    if e['path'].startswith('frontend/'):
        target=out/e['path'];target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b);frontend.append(e)
    assert (request/'snapshot'/e['archivePath']).read_bytes()==b,e['path']
assert len(frontend)==164,len(frontend)
(out/'PATH-MAP.json').write_text(json.dumps(paths,indent=2)+'\n',encoding='utf-8')
(out/'FRONTEND-BASELINE.json').write_text(json.dumps(frontend,indent=2)+'\n',encoding='utf-8')
result={'capturedAt':datetime.now(timezone.utc).isoformat(),'status':'PASS','requestFiles':1226,'frontendInputs':148,'artifacts':16,'requestManifestSha256':sha256(raw).hexdigest(),'scope':'Exact archivePath copy, before/after hashes; no runtime claim.'}
(out/'CAPTURE.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
