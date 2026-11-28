from pathlib import Path
from datetime import datetime,timezone
import subprocess,json,hashlib,sys
own=Path(__file__).resolve().parent;out=own/'retest-023';logs=out/'independent-build-probes';logs.mkdir();sha=lambda b:hashlib.sha256(b).hexdigest();script=out/'frontend/reviewer-build-titles.mjs';assert script.read_bytes()==(own/'review-021/frontend/reviewer-build-titles.mjs').read_bytes();start=datetime.now(timezone.utc).isoformat()
command=['node.exe','reviewer-build-titles.mjs'];r=subprocess.run(command,cwd=out/'frontend',capture_output=True);(logs/'stdout.log').write_bytes(r.stdout);(logs/'stderr.log').write_bytes(r.stderr)
result={'command':command,'cwd':str(out/'frontend'),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout_sha256':sha(r.stdout),'stderr_sha256':sha(r.stderr),'original_B021_probe_byte_identical':True,'probe_sha256':sha(script.read_bytes())};(logs/'COMMAND.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result));print(r.stdout.decode('utf-8'));sys.exit(r.returncode)
