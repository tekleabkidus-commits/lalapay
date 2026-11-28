from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess
own=Path(__file__).resolve().parent;out=own/'retest-003';work=out/'frontend';logs=out/'independent-commands';logs.mkdir()
commands=[('types',['npm.cmd','run','typecheck']),('boundaries',['npm.cmd','run','check:boundaries']),('build',['npm.cmd','run','build']),('artifacts',['npm.cmd','run','check:artifacts']),('browser',['npm.cmd','run','test:browser']),('original-reproductions',['npx.cmd','playwright','test','--config=reviewer.playwright.config.ts'])]
rows=[]
for name,cmd in commands:
 start=datetime.now(timezone.utc).isoformat();r=subprocess.run(cmd,cwd=work,capture_output=True)
 std=logs/(name+'-stdout.log');err=logs/(name+'-stderr.log');std.write_bytes(r.stdout);err.write_bytes(r.stderr)
 row={'name':name,'command':cmd,'cwd':str(work),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout':std.name,'stderr':err.name,'stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(r.stderr).hexdigest()};rows.append(row)
 (logs/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8');print(json.dumps(row),flush=True)
 assert r.returncode==0,name
# Validate exact submitted source and emitted artifacts against the immutable capture.
manifest=json.loads((out/'SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'));checks=[]
for row in manifest['files']:
 if not row['path'].startswith('frontend/'):continue
 p=out/row['path'];b=p.read_bytes()
 checks.append({'path':row['path'],'matches':hashlib.sha256(b).hexdigest()==row['sha256']})
assert all(r['matches'] for r in checks)
(out/'POST-RUN-IDENTITY.json').write_text(json.dumps({'frontend_files':len(checks),'files':checks},indent=2)+'\n',encoding='utf-8');print('All submitted frontend source and built artifact identities match.',flush=True)
