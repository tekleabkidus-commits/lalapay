from pathlib import Path
from datetime import datetime,timezone
import os,sys,json,subprocess,hashlib
R=Path(__file__).resolve().parent;label=sys.argv[1];argv=sys.argv[2:];assert label and argv
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();log=R/'logs'/(label+'.log');assert not log.exists()
inputs=json.loads((R/'copied-inputs.json').read_text());assert all(sha(R/'packet'/n)==pin for n,pin in inputs.items())
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',XDG_CACHE_HOME=str(R/'cache'))
started=datetime.now(timezone.utc).isoformat();p=subprocess.run(argv,cwd=R/'packet',env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log.write_bytes(p.stdout)
changed=[n for n,pin in inputs.items() if sha(R/'packet'/n)!=pin];commands=json.loads((R/'commands.json').read_text());commands.append({'label':label,'started_at_utc':started,'argv':argv,'cwd':str(R/'packet'),'exit_code':p.returncode,'raw_log_sha256':sha(log),'copied_application_inputs_changed':changed});(R/'commands.json').write_text(json.dumps(commands,indent=2)+'\n',encoding='utf-8')
print(p.stdout.decode('utf-8',errors='replace'));print(json.dumps({'exit_code':p.returncode,'inputs_changed':changed,'log_sha256':sha(log)}));assert p.returncode==0 and not changed
