from pathlib import Path
import json,hashlib,shutil,subprocess
from datetime import datetime,timezone
own=Path(__file__).resolve().parent
out=own/'retest-003';assert not out.exists();out.mkdir()
base=own/'review-001/snapshot';supp=own/'review-002/snapshot'
inputs=json.loads((own/'precheck-001/PRODUCER-INPUT-MANIFEST.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
for rel,digest in inputs.items():
 b=(base/'frontend'/rel).read_bytes();assert sha(b)==digest
 p=out/'frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
for rel in ['frontend/tools/probe-boundaries.mjs','frontend/tests/browser/foundation-followup.spec.ts']:
 p=out/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((supp/rel).read_bytes())
rel='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'
p=out/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((own/'precheck-001'/rel).read_bytes())
for d in ['screenshots','followup-002/screenshots']:(out/'delivery/ui/U00'/d).mkdir(parents=True,exist_ok=True)
cmd=['npm.cmd','ci','--ignore-scripts','--cache','../../precheck-001/npm-cache','--no-audit']
start=datetime.now(timezone.utc).isoformat();r=subprocess.run(cmd,cwd=out/'frontend',capture_output=True)
(out/'npm-ci.log').write_bytes(r.stdout+b'\n--- STDERR ---\n'+r.stderr)
result={'base_source_files':len(inputs),'supplement_files':2,'current_state':'Base copy only; waiting immutable REQ003 before test/build','command':cmd,'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode}
(out/'PREPARATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2));assert r.returncode==0
