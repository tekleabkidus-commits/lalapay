from pathlib import Path
import json,hashlib,subprocess,sys,os
R=Path(__file__).resolve().parent;L=R/'application/tooling/migrations';sys.path.insert(0,str(L))
import migration_lint as ml
import test_migration_lint as tm
sql="ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS safe_note TEXT CHECK (actor_type = 'SYSTEM');"
d=R/'probes/inline_history_existing_column';d.mkdir();(d/'sql').mkdir();(d/'metadata').mkdir()
m=tm.meta(sql);m['tables']['audit_events']['size']='small';stem=m['migration_id']
(d/(stem+'.php')).write_text(ml.php_wrapper(stem),encoding='utf-8');(d/'sql'/(stem+'.sql')).write_bytes(sql.encode());(d/'metadata'/(stem+'.json')).write_text(json.dumps(m),encoding='utf-8')
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
argv=[sys.executable,'-X','utf8','-B',str(L/'migration_lint.py'),str(d),'--json',str(R/'inline_history_existing_column.json')]
r=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/inline_history_existing_column.log';log.write_bytes(r.stdout)
(R/'extra-probe.json').write_text(json.dumps({'argv':argv,'exit_code':r.returncode,'raw_log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),'expected_reject':True,'actual_pass':r.returncode==0,'sql':sql,'source_context':'database/02 lines629-645 permits actor_type SAAS_USER,TENANT_USER,AGENT,SYSTEM,PROVIDER; this added column CHECK restricts preserved existing actor_type','scope':'Actual linter CLI only; PostgreSQL not executed'},indent=2)+'\n',encoding='utf-8')
print(r.stdout.decode('utf-8'))
