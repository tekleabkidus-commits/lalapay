from pathlib import Path
from datetime import datetime, timezone
import json, subprocess, hashlib
own=Path(__file__).resolve().parent
work=own/'precheck-001/frontend'
out=own/'review-002/independent-commands';out.mkdir(exist_ok=True)
for rel in ['tools/probe-boundaries.mjs','tests/browser/foundation-followup.spec.ts']:
 dest=work/rel;assert not dest.exists();dest.write_bytes((own/'review-002/snapshot/frontend'/rel).read_bytes())
(work.parent/'delivery/ui/U00/followup-002/screenshots').mkdir(parents=True,exist_ok=True)
records=[]
commands=[('findings-regressions',['npx.cmd','playwright','test','--config=reviewer.playwright.config.ts']),('negative-boundaries',['node','tools/probe-boundaries.mjs']),('browser-supplement',['npx.cmd','playwright','test','foundation-followup.spec.ts','--reporter=list']),('independence',['node','tools/verify-independence.mjs'])]
for name,command in commands:
 start=datetime.now(timezone.utc).isoformat();r=subprocess.run(command,cwd=work,capture_output=True)
 log=out/(name+'.log');log.write_bytes(r.stdout+b'\n--- STDERR ---\n'+r.stderr)
 row={'name':name,'command':command,'cwd':str(work),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'log':str(log),'sha256':hashlib.sha256(log.read_bytes()).hexdigest()};records.append(row)
 (out/'RESULTS.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(row),flush=True)
 # Findings must fail on the base. Other supplemental evidence must pass.
 assert r.returncode==(1 if name=='findings-regressions' else 0),name
