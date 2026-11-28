from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,socket,subprocess,zipfile,shutil
own=Path(__file__).resolve().parent;out=own/'review-041';work=out/'frontend';logs=out/'independent-timeout-retry-02';logs.mkdir()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):(logs/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
manifest=json.loads((out/'SNAPSHOT-MANIFEST.json').read_bytes())
def identity(name):
 rows=[{'path':r['path'],'sha256':sha(out/r['path']),'matches':sha(out/r['path'])==r['sha256']} for r in manifest['files'] if r['path'].startswith('frontend/')]
 save(name,{'files':rows,'mismatches':sum(not r['matches'] for r in rows)});assert len(rows)==158 and all(r['matches'] for r in rows)
identity('PRE-RETRY-IDENTITY.json')
ports={}
for port in [4310,4311,4312,4313,4320]:
 with socket.socket() as s:s.settimeout(.5);ports[str(port)]=s.connect_ex(('127.0.0.1',port))==0
save('PRE-RETRY-PORTS.json',ports);assert not any(ports.values())
config=work/'playwright.b041-timeout-retry-02.config.ts';assert not config.exists()
config.write_text("import original from './playwright.config';\nexport default {...original,outputDir:'../independent-timeout-retry-02/test-results',reporter:[['list'],['json',{outputFile:'../independent-timeout-retry-02/browser-results.json'}]]};\n",encoding='utf-8')
shutil.copyfile(Path(__file__),logs/'SCRIPT.py')
command=['node','node_modules/@playwright/test/cli.js','test','--config',config.name,'foundations.spec.ts','--grep','backoffice 390px: accessibility, parity and no storage$']
start=datetime.now(timezone.utc).isoformat();r=subprocess.run(command,cwd=work,capture_output=True)
(logs/'stdout.log').write_bytes(r.stdout);(logs/'stderr.log').write_bytes(r.stderr)
result={'command':command,'cwd':str(work),'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'stdout_sha256':sha(logs/'stdout.log'),'stderr_sha256':sha(logs/'stderr.log'),'config_sha256':sha(config),'original_test_sha256':sha(work/'tests/browser/foundations.spec.ts'),'script_sha256':sha(logs/'SCRIPT.py')}
save('RESULTS.json',result);identity('POST-RETRY-IDENTITY.json');print(json.dumps(result),flush=True)
raise SystemExit(r.returncode)
