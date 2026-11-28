"""Preserve the exact public pinned-version upstream loader code used to explain SCN049-F01."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,urllib.request
base=Path(__file__).resolve().parent/'upstream';base.mkdir()
rows=[]
for tail in ('cmd/root.go','cmd/stdin.go','LICENSE'):
    url='https://raw.githubusercontent.com/gitleaks/gitleaks/v8.30.1/'+tail
    with urllib.request.urlopen(url,timeout=60) as response:data=response.read()
    path=base/Path(tail).name;assert not path.exists();path.write_bytes(data)
    rows.append({'url':url,'copy':path.name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
(base/'PROVENANCE.json').write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'files':rows,'scope':'Pinned-tag public source and license; not independent binary-build attestation.'},indent=2)+'\n')
print(json.dumps({'files':len(rows),'status':'PRESERVED'}))
