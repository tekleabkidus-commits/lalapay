"""Exercise three app catalogs through their actual components in a separate copy."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');run=ROOT/'frontend/.verification'/f'copy-010-{stamp}';work=run/'frontend';evidence=OUT/f'prototype-{stamp}'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ledger=json.loads((OUT/'EXTRACTION-LEDGER.json').read_text())
for row in ledger['applications']:
 if sha(ROOT/row['source'])!=row['beforeSha256']:raise SystemExit('App base changed')
shutil.copytree(ROOT/'frontend',work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
evidence.mkdir(parents=True);(run/'delivery/ui/U00').mkdir(parents=True)
catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md');(run/catalog).parent.mkdir(parents=True);shutil.copyfile(ROOT/catalog,run/catalog)
for row in ledger['applications']:
 for name in ['App.tsx','app-copy.ts','main.tsx']:shutil.copyfile(OUT/'draft'/row['app']/name,work/'apps'/row['app']/'src'/name)
shutil.copyfile(OUT/'draft/AppCopyHarness.tsx',work/'tests/harness/dialog/AppCopyHarness.tsx')
harness=work/'tests/harness/dialog/main.tsx';body=harness.read_text();marker=".render(new URLSearchParams(location.search).has('typed')"
if marker not in body:raise SystemExit('Harness base changed')
harness.write_text("import {AppCopyHarness} from './AppCopyHarness';\n"+body.replace(marker,".render(new URLSearchParams(location.search).has('appcopy')?<AppCopyHarness/>:new URLSearchParams(location.search).has('typed')"),encoding='utf-8')
server=work/'tools/serve-dialog-harness.mjs';server.write_text(server.read_text().replace('port:4320','port:4962'),encoding='utf-8')
(work/'tests/browser/app-copy.spec.ts').write_text((OUT/'draft/app-copy.spec.ts').read_text().replace('127.0.0.1:4320','127.0.0.1:4962'),encoding='utf-8')
(work/'playwright.prototype.config.ts').write_text("import {defineConfig} from '@playwright/test';\nexport default defineConfig({testDir:'./tests/browser',testMatch:'app-copy.spec.ts',workers:1,timeout:30000,reporter:[['list'],['json',{outputFile:'../delivery/ui/U00/prototype-browser-results.json'}]],use:{browserName:'chromium',channel:process.platform==='win32'?'msedge':undefined,headless:true,trace:'retain-on-failure'},webServer:[{command:'node tools/serve-dialog-harness.mjs',url:'http://127.0.0.1:4962',reuseExistingServer:false}]});\n",encoding='utf-8')
commands=[['npm','ci','--ignore-scripts','--no-audit'],['npm','run','typecheck'],['npm','run','check:boundaries'],['npm','test'],['npm','run','build'],['npm','run','check:artifacts'],['npx','playwright','test','--config','playwright.prototype.config.ts']];results=[]
for index,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();result=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 for suffix,stream in [('stdout',result.stdout),('stderr',result.stderr)]:(evidence/f'{index:02d}-{suffix}.log').write_bytes(stream)
 row={'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'stdoutSha256':sha(evidence/f'{index:02d}-stdout.log'),'stderrSha256':sha(evidence/f'{index:02d}-stderr.log')};results.append(row);(evidence/'COMMANDS.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8');print(json.dumps(row),flush=True)
 if result.returncode:break
inputs={}
for p in work.rglob('*'):
 if p.is_file() and not any(part in p.relative_to(work).parts for part in ['node_modules','dist','test-results']):
  rel=p.relative_to(work);inputs[rel.as_posix()]=sha(p);target=evidence/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
(evidence/'INPUT-MANIFEST.json').write_text(json.dumps(inputs,indent=2)+'\n',encoding='utf-8')
for name,source in [('artifacts',run/'delivery/ui/U00'),('test-results',work/'test-results')]:
 if source.exists():shutil.copytree(source,evidence/name)
status='PROTOTYPE_PASS_ONLY' if len(results)==len(commands) and all(row['exitCode']==0 for row in results) else 'PROTOTYPE_FAILED_OR_INCOMPLETE'
(evidence/'RESULTS.json').write_text(json.dumps({'status':status,'work':str(work),'commands':results,'limitations':['Separate draft overlay;live frontend unchanged','Ten new copy browser cases only, not default suite','No real tenant-language pack, authentication, audit, AT/device or financial qualification']},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'evidence':str(evidence),'status':status}),flush=True)
