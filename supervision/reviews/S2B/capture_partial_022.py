from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-022';folder=out/'snapshot/delivery/ui/U00/preparation-022';sha=lambda b:hashlib.sha256(b).hexdigest();record=json.loads((folder/'CAPTURE-RECOVERY.json').read_bytes());target=out/'supplemental-partial-history';assert not target.exists();target.mkdir();entries=[]
for i,r in enumerate(record['partialFiles']):
 source=root/record['partialDirectory']/r['path'];b=source.read_bytes();assert sha(b)==r['sha256'];p=target/f'{i:03d}.bin';p.write_bytes(b);assert sha(p.read_bytes())==r['sha256'];entries.append({'source_path':str(source),'recorded_partial_path':r['path'],'archive_path':p.relative_to(out).as_posix(),'bytes':len(b),'sha256':r['sha256']})
assert len(entries)==52
(out/'PARTIAL-HISTORY-CAPTURE.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'qualification':'Supplemental read-only capture of the52 historical files explicitly enumerated by immutable REQ022 CAPTURE-RECOVERY, from the preserved failed partial directory. Not part of REQ022281entries; no producer script execution or rewritten original history.','files':entries},indent=2)+'\n',encoding='utf-8');print('Verified and captured all52 original partial-history bytes.')
