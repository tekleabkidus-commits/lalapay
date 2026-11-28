from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,socket,subprocess,zipfile
own=Path(__file__).resolve().parent;out=own/'review-034';work=out/'frontend';logs=out/'independent-timeout-retry';logs.mkdir()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((out/'SNAPSHOT-MANIFEST.json').read_bytes())
def identity(name):
 rows=[{'path':r['path'],'sha256':sha(out/r['path']),'matches':sha(out/r['path'])==r['sha256']} for r in manifest['files'] if r['path'].startswith('frontend/')]
 (logs/name).write_text(json.dumps({'files':rows,'mismatches':sum(not r['matches'] for r in rows)},indent=2)+'\n',encoding='utf-8');assert all(r['matches'] for r in rows);return len(rows)
identity('PRE-RETRY-IDENTITY.json')
original=out/'frontend/test-results/frozen-dialogs-frozen-redi-26b7b-nd-reason-and-remains-local/trace.zip'
z=zipfile.ZipFile(original);rows=[json.loads(x) for x in z.read('test.trace').splitlines()];before={r['callId']:r for r in rows if r.get('type')=='before'}
long=[]
for r in rows:
 if r.get('type')=='after' and r['callId'] in before:
  b=before[r['callId']];duration=r['endTime']-b['startTime']
  if duration>1000:long.append({'before':b,'after':r,'duration_ms':duration})
(logs/'ORIGINAL-TRACE-ANALYSIS.json').write_text(json.dumps({'trace':str(original.relative_to(out)),'sha256':sha(original),'longCalls':long,'classification':'Unresolved page-fixture setup timeout, before frozen redirect interaction assertions. Long gap alone does not establish OS sleep, contention or a product defect. One unchanged case retried; no original output overwritten.'},indent=2)+'\n',encoding='utf-8')
ports={}
for port in [4310,4311,4312,4313,4320]:
 with socket.socket() as s:s.settimeout(.5);ports[str(port)]=s.connect_ex(('127.0.0.1',port))==0
(logs/'PRE-RETRY-PORTS.json').write_text(json.dumps(ports,indent=2)+'\n',encoding='utf-8');assert not any(ports.values())
config=work/'playwright.b034-timeout-retry.config.ts';assert not config.exists()
config.write_text("import original from './playwright.config';\nexport default {...original,outputDir:'../independent-timeout-retry/test-results',reporter:[['list'],['json',{outputFile:'../independent-timeout-retry/browser-results.json'}]]};\n",encoding='utf-8')
command=['node','node_modules/@playwright/test/cli.js','test','--config',config.name,'frozen-dialogs.spec.ts','--grep','frozen redirect proposal requires exact evidence notes and reason and remains local']
start=datetime.now(timezone.utc).isoformat();r=subprocess.run(command,cwd=work,capture_output=True)
(logs/'stdout.log').write_bytes(r.stdout);(logs/'stderr.log').write_bytes(r.stderr)
result={'command':command,'cwd':str(work),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout_sha256':sha(logs/'stdout.log'),'stderr_sha256':sha(logs/'stderr.log'),'config_sha256':sha(config),'original_test_sha256':sha(work/'tests/browser/frozen-dialogs.spec.ts')}
(logs/'RESULTS.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result),flush=True)
count=identity('POST-RETRY-IDENTITY.json');print(f'Unchanged submitted frontend source/artifact identities: {count}',flush=True)
raise SystemExit(r.returncode)
