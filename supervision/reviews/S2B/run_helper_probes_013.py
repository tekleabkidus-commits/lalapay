from pathlib import Path
from datetime import datetime,timezone
import subprocess,json,hashlib
own=Path(__file__).resolve().parent;out=own/'review-013';logs=out/'independent-probes';logs.mkdir();rows=[]
for name,command in [('helper-audit',['node.exe','reviewer-helper-audit.mjs']),('browser',['node.exe','node_modules/@playwright/test/cli.js','test','--config=reviewer.playwright.config.ts'])]:
 start=datetime.now(timezone.utc).isoformat();r=subprocess.run(command,cwd=out/'frontend',capture_output=True);(logs/(name+'-stdout.log')).write_bytes(r.stdout);(logs/(name+'-stderr.log')).write_bytes(r.stderr)
 result={'name':name,'command':command,'cwd':str(out/'frontend'),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(r.stderr).hexdigest()};rows.append(result);(logs/'COMMANDS.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8');print(json.dumps(result),flush=True)
 assert r.returncode==0,name
