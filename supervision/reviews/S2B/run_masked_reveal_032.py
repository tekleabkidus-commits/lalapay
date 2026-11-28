from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,shutil
own=Path(__file__).resolve().parent;out=own/'review-032';work=out/'frontend';logs=out/'independent-commands';assert (out/'CAPTURE-RESULT.json').exists();logs.mkdir()
shutil.copytree(own/'review-031/npm-cache/_cacache',out/'npm-cache/_cacache')
for rel in ['screenshots','followup-002/screenshots']:(out/'delivery/ui/U00'/rel).mkdir(parents=True,exist_ok=True)
commands=[('install',['npm.cmd','ci','--ignore-scripts','--prefer-offline','--no-audit','--cache',str(out/'npm-cache')]),('resolution',['node','--input-type=module','-e',"import {realpathSync,readFileSync} from 'node:fs';import {createHash} from 'node:crypto';import {createRequire} from 'node:module';const req=createRequire(import.meta.url);const p=realpathSync(req.resolve('@lalapay/design-system'));const h=createHash('sha256').update(readFileSync(p.replace(/index\\.tsx?$/, 'primitives.tsx'))).digest('hex');if(!p.replaceAll(String.fromCharCode(92),'/').includes('/review-032/frontend/'))throw Error(p);console.log(JSON.stringify({resolved:p,primitivesSha256:h}));"]),('types',['npm.cmd','run','typecheck']),('boundaries',['npm.cmd','run','check:boundaries']),('units',['npm.cmd','test']),('build',['npm.cmd','run','build']),('artifacts',['npm.cmd','run','check:artifacts']),('browser',['npm.cmd','run','test:browser'])]
rows=[]
for name,command in commands:
 start=datetime.now(timezone.utc).isoformat();r=subprocess.run(command,cwd=work,capture_output=True);std=logs/(name+'-stdout.log');err=logs/(name+'-stderr.log');std.write_bytes(r.stdout);err.write_bytes(r.stderr)
 row={'name':name,'command':command,'cwd':str(work),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout':std.name,'stderr':err.name,'stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(r.stderr).hexdigest()};rows.append(row);(logs/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8');print(json.dumps(row),flush=True)
 assert r.returncode==0,name
manifest=json.loads((out/'SNAPSHOT-MANIFEST.json').read_bytes());checks=[]
for row in manifest['files']:
 if row['path'].startswith('frontend/'):
  digest=hashlib.sha256((out/row['path']).read_bytes()).hexdigest();checks.append({'path':row['path'],'sha256':digest,'matches':digest==row['sha256']})
(out/'POST-RUN-IDENTITY.json').write_text(json.dumps({'files':checks,'mismatches':sum(not r['matches'] for r in checks)},indent=2)+'\n',encoding='utf-8');assert all(r['matches'] for r in checks)
print(f'All {len(checks)} submitted frontend source/artifact identities match.',flush=True)
