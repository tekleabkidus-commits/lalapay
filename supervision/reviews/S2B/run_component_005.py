from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess, shutil
own = Path(__file__).resolve().parent
out = own/'review-005'
work = out/'frontend'
logs = out/'independent-commands-02'
logs.mkdir()
shutil.copytree(own/'precheck-001/npm-cache/_cacache', out/'npm-cache/_cacache', dirs_exist_ok=True)
for rel in ['screenshots','followup-002/screenshots']:
    (out/'delivery/ui/U00'/rel).mkdir(parents=True, exist_ok=True)
commands = [('install',['npm.cmd','ci','--ignore-scripts','--no-audit','--offline','--cache',str(out/'npm-cache')]),
    ('types',['npm.cmd','run','typecheck']),('boundaries',['npm.cmd','run','check:boundaries']),
    ('units',['npm.cmd','test']),('build',['npm.cmd','run','build']),
    ('artifacts',['npm.cmd','run','check:artifacts']),('browser',['npm.cmd','run','test:browser'])]
rows = []
for name, command in commands:
    start = datetime.now(timezone.utc).isoformat()
    result = subprocess.run(command, cwd=work, capture_output=True)
    stdout = logs/(name+'-stdout.log'); stderr = logs/(name+'-stderr.log')
    stdout.write_bytes(result.stdout); stderr.write_bytes(result.stderr)
    row = {'name':name,'command':command,'cwd':str(work),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':result.returncode,'stdout':stdout.name,'stderr':stderr.name,'stdout_sha256':hashlib.sha256(result.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(result.stderr).hexdigest()}
    rows.append(row)
    (logs/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(row),flush=True)
    assert result.returncode == 0, name
manifest = json.loads((out/'S2A-REQ-005-MANIFEST.json').read_bytes())
checks = []
for row in manifest['files']:
    if row['path'].startswith('frontend/'):
        data = (out/row['path']).read_bytes()
        checks.append({'path':row['path'],'sha256':hashlib.sha256(data).hexdigest(),'matches':hashlib.sha256(data).hexdigest()==row['sha256']})
(out/'POST-RUN-IDENTITY.json').write_text(json.dumps({'files':checks,'mismatches':sum(not row['matches'] for row in checks)},indent=2)+'\n',encoding='utf-8')
assert all(row['matches'] for row in checks)
print(f'All {len(checks)} submitted frontend source/artifact identities match.',flush=True)
