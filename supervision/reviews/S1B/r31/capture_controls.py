from pathlib import Path
import sys,os,json,hashlib,subprocess
R=Path(__file__).resolve().parent;env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'independent_controls.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(R/'logs/independent-controls.log').write_bytes(p.stdout)
(R/'controls-command.json').write_text(json.dumps({'argv':argv,'cwd':str(R),'exit_code':p.returncode,'log':'logs/independent-controls.log','log_sha256':hashlib.sha256(p.stdout).hexdigest()},indent=2)+'\n',encoding='utf-8');print(p.stdout.decode('utf-8',errors='replace'));assert p.returncode==0
