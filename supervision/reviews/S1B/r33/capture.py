from pathlib import Path
import os,sys,json,subprocess,hashlib
R=Path(__file__).resolve().parent
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'independent_controls.py')]
p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/independent-controls.log';assert not log.exists();log.write_bytes(p.stdout)
commands=json.loads((R/'commands.json').read_text());commands.append({'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':hashlib.sha256(p.stdout).hexdigest()});(R/'commands.json').write_text(json.dumps(commands,indent=2)+'\n',encoding='utf-8');print(p.stdout.decode('utf-8'));assert p.returncode==0
