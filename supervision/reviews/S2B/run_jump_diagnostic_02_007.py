from pathlib import Path
from datetime import datetime,timezone
import subprocess,json,hashlib
own=Path(__file__).resolve().parent;out=own/'review-007';logs=out/'jump-diagnostic-02';logs.mkdir();start=datetime.now(timezone.utc).isoformat();command=['npx.cmd','playwright','test','--config=reviewer-diagnostic-02.config.ts'];r=subprocess.run(command,cwd=out/'frontend',capture_output=True)
(logs/'stdout.log').write_bytes(r.stdout);(logs/'stderr.log').write_bytes(r.stderr);result={'command':command,'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(r.stderr).hexdigest()};(logs/'COMMAND.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result))
