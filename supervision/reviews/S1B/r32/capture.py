from pathlib import Path
import sys,os,json,hashlib,subprocess
R=Path(__file__).resolve().parent;env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'));receipts=[]
for name in ('exact_retest','additional_controls'):
 argv=[sys.executable,'-X','utf8','-B',str(R/(name+'.py'))];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log='logs/'+name+'.log';(R/log).write_bytes(p.stdout)
 receipts.append({'argv':argv,'cwd':str(R),'exit_code':p.returncode,'log':log,'log_sha256':hashlib.sha256(p.stdout).hexdigest()});print(p.stdout.decode('utf-8',errors='replace'));assert p.returncode==0
(R/'independent-commands.json').write_text(json.dumps(receipts,indent=2)+'\n',encoding='utf-8')
