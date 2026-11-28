from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,socket,subprocess,zipfile,shutil
own=Path(__file__).resolve().parent;out=own/'review-041';work=out/'frontend';logs=out/'independent-timeout-retry';logs.mkdir()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):(logs/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
manifest=json.loads((out/'SNAPSHOT-MANIFEST.json').read_bytes())
def identity(name):
 rows=[{'path':r['path'],'sha256':sha(out/r['path']),'matches':sha(out/r['path'])==r['sha256']} for r in manifest['files'] if r['path'].startswith('frontend/')]
 save(name,{'files':rows,'mismatches':sum(not r['matches'] for r in rows)});assert len(rows)==158 and all(r['matches'] for r in rows)
identity('PRE-RETRY-IDENTITY.json')
original=out/'independent-original-browser';original.mkdir()
shutil.copytree(out/'delivery',original/'delivery');shutil.copytree(work/'test-results',original/'test-results');shutil.copytree(out/'independent-commands',original/'commands')
save('ORIGINAL-ARCHIVE-MANIFEST.json',{'files':[{'path':p.relative_to(original).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(original.rglob('*')) if p.is_file()]})
trace=original/'test-results/foundations-backoffice-390-a3c43-ility-parity-and-no-storage/trace.zip'
events=[]
with zipfile.ZipFile(trace) as z:
 for name in z.namelist():
  if name.endswith('.trace'):
   rows=[json.loads(x) for x in z.read(name).splitlines()];before={r['callId']:r for r in rows if r.get('type')=='before'}
   for r in rows:
    if r.get('type')=='after' and r.get('callId') in before:
     b=before[r['callId']];duration=r['endTime']-b['startTime']
     if duration>1000 or r.get('error'):events.append({'entry':name,'before':b,'after':r,'duration_ms':duration})
save('ORIGINAL-TRACE-ANALYSIS.json',{'trace':trace.relative_to(out).as_posix(),'sha256':sha(trace),'long_or_error_calls':events,'classification':'Unchanged Backoffice390 page.screenshot timeout after preceding assertions passed. Original command spans supervisor-reported supervision gap Sep09 21:51UTC to Sep10 14:44UTC. Temporal overlap does not prove OS suspension, contention or product defect; underlying cause remains unresolved. Original253PASS/1FAIL exit1 is preserved, not a clean uninterrupted run.'})
ports={}
for port in [4310,4311,4312,4313,4320]:
 with socket.socket() as s:s.settimeout(.5);ports[str(port)]=s.connect_ex(('127.0.0.1',port))==0
save('PRE-RETRY-PORTS.json',ports);assert not any(ports.values())
config=work/'playwright.b041-timeout-retry.config.ts';assert not config.exists()
config.write_text("import original from './playwright.config';\nexport default {...original,outputDir:'../independent-timeout-retry/test-results',reporter:[['list'],['json',{outputFile:'../independent-timeout-retry/browser-results.json'}]]};\n",encoding='utf-8')
shutil.copyfile(Path(__file__),logs/'SCRIPT.py')
command=['node','node_modules/@playwright/test/cli.js','test','--config',config.name,'foundations.spec.ts','--grep','^backoffice 390px: accessibility, parity and no storage$']
start=datetime.now(timezone.utc).isoformat();r=subprocess.run(command,cwd=work,capture_output=True)
(logs/'stdout.log').write_bytes(r.stdout);(logs/'stderr.log').write_bytes(r.stderr)
result={'command':command,'cwd':str(work),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout_sha256':sha(logs/'stdout.log'),'stderr_sha256':sha(logs/'stderr.log'),'config_sha256':sha(config),'original_test_sha256':sha(work/'tests/browser/foundations.spec.ts'),'script_sha256':sha(logs/'SCRIPT.py')}
save('RESULTS.json',result);identity('POST-RETRY-IDENTITY.json');print(json.dumps(result),flush=True)
raise SystemExit(r.returncode)
