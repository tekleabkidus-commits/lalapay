from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess
own=Path(__file__).resolve().parent;out=own/'review-021';work=out/'frontend';logs=out/'independent-commands-02';logs.mkdir();prior=json.loads((out/'independent-commands/RESULTS.json').read_bytes());assert [(r['name'],r['exit_code']) for r in prior]==[('install',0),('types',0),('boundaries',0),('units',1)]
commands=[('units',['npm.cmd','test']),('build',['npm.cmd','run','build']),('artifacts',['npm.cmd','run','check:artifacts']),('browser',['npm.cmd','run','test:browser'])];rows=[]
for name,command in commands:
 start=datetime.now(timezone.utc).isoformat();r=subprocess.run(command,cwd=work,capture_output=True);std=logs/(name+'-stdout.log');err=logs/(name+'-stderr.log');std.write_bytes(r.stdout);err.write_bytes(r.stderr);row={'name':name,'command':command,'cwd':str(work),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout':std.name,'stderr':err.name,'stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(r.stderr).hexdigest()};rows.append(row);(logs/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8');print(json.dumps(row),flush=True);assert r.returncode==0,name
manifest=json.loads((out/'SNAPSHOT-MANIFEST.json').read_bytes());checks=[]
for r in manifest['files']:
 if r['path'].startswith('frontend/'):
  digest=hashlib.sha256((out/r['path']).read_bytes()).hexdigest();checks.append({'path':r['path'],'sha256':digest,'matches':digest==r['sha256']})
(out/'POST-RUN-IDENTITY.json').write_text(json.dumps({'files':checks,'mismatches':sum(not r['matches'] for r in checks)},indent=2)+'\n',encoding='utf-8');assert len(checks)==128 and all(r['matches'] for r in checks);print('All128 submitted source/artifact identities match.',flush=True)
