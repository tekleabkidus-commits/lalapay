from pathlib import Path
import os,sys,json,hashlib,subprocess
R=Path(__file__).resolve().parent
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
receipts=[]
for name in ('independent','controls'):
 argv=[sys.executable,'-X','utf8','-B',str(R/(name+'.py'))]
 p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs'/(name+'.log');log.write_bytes(p.stdout)
 receipts.append({'argv':argv,'cwd':str(R),'exit_code':p.returncode,'log':log.relative_to(R).as_posix(),'log_sha256':hashlib.sha256(p.stdout).hexdigest()})
 print(p.stdout.decode('utf-8',errors='replace').strip());assert p.returncode==0
(R/'independent-commands.json').write_text(json.dumps(receipts,indent=2)+'\n',encoding='utf-8')
