from pathlib import Path
import hashlib,json,shutil
root=Path(__file__).resolve().parents[4]
req=root/'supervision/requests/S2A/S2A-REQ-045.md';rr=root/'supervision/requests/S2A/S2A-REQ-045';snap=rr/'snapshot';mp=rr/'SNAPSHOT-MANIFEST.json'
m=json.loads(mp.read_text(encoding='utf-8'))
h=hashlib.sha256(req.read_bytes()).hexdigest();archive=f'e/{h[:24]}.bin';dst=snap/archive;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(req,dst)
if not any(x.get('path')=='supervision/requests/S2A/S2A-REQ-045.md' for x in m['files']):
 m['files'].append({'path':'supervision/requests/S2A/S2A-REQ-045.md','archivePath':archive,'bytes':req.stat().st_size,'sha256':h})
mp.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'manifestSha256':hashlib.sha256(mp.read_bytes()).hexdigest(),'requestSha256':h,'fileCount':len(m['files'])},indent=2))
for summary in root.glob('delivery/ui/U00/consolidation-p2/REQ045-CAPTURE-*.json'):
 s=json.loads(summary.read_text(encoding='utf-8'));s['manifestSha256']=hashlib.sha256(mp.read_bytes()).hexdigest();s['fileCount']=len(m['files']);summary.write_text(json.dumps(s,indent=2)+'\n',encoding='utf-8')
