from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
base=Path(__file__).resolve().parent/'review-044'
work=base/'frontend'
assert work.is_dir()
baseline=json.loads((base/'FRONTEND-BASELINE.json').read_text(encoding='utf-8'))
rows=[]
for e in baseline:
    rel=e['path'].removeprefix('frontend/')
    p=work/rel
    assert p.is_file(), e['path']
    data=p.read_bytes()
    rows.append({'path':e['path'],'bytes':len(data),'expectedBytes':e['bytes'],'sha256':sha256(data).hexdigest(),'expectedSha256':e['sha256']})
changed=[r for r in rows if r['bytes']!=r['expectedBytes'] or r['sha256']!=r['expectedSha256']]
result={'verifiedAt':datetime.now(timezone.utc).isoformat(),'status':'PASS_SCOPED' if not changed else 'FAILED','checked':len(rows),'changed':changed,'scope':'Post-run hash comparison against the captured 148 frontend inputs and 16 artifacts in the actual independent runnable worktree. No test rerun.'}
(base/'independent-commands/POST-WORK-IDENTITIES.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
sys.exit(0 if not changed else 1)
