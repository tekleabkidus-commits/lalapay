from pathlib import Path
import hashlib,json
root=Path('.')
m=json.loads((root/'supervision/requests/S2A/S2A-REQ-045/SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'))
bad=[]
for x in m['files']:
 p=root/'supervision/requests/S2A/S2A-REQ-045/snapshot'/x['archivePath']
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 if h!=x['sha256'] or p.stat().st_size!=x['bytes']: bad.append({'path':x['path'],'actual':h,'expected':x['sha256']})
print(json.dumps({'files':len(m['files']),'bad':bad,'manifestSha256':hashlib.sha256((root/'supervision/requests/S2A/S2A-REQ-045/SNAPSHOT-MANIFEST.json').read_bytes()).hexdigest()},indent=2))
raise SystemExit(1 if bad else 0)
