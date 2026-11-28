"""Verify twenty new on-behalf cases in an isolated draft, without a baseline/full-suite claim."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');run=FRONT/'.verification'/f'onbehalf024-{stamp}';work=run/'frontend';evidence=OUT/f'prototype-{stamp}'
rows=json.loads((OUT/'DRAFT-IDENTITY.json').read_text())['files']
for r in rows:
 assert sha(OUT/'draft'/r['path'])==r['draftSha256'] and (not (FRONT/r['path']).exists() if r['beforeSha256'] is None else sha(FRONT/r['path'])==r['beforeSha256'])
shutil.copytree(FRONT,work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'));evidence.mkdir(parents=True);(run/'delivery/ui/U00').mkdir(parents=True)
catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md');assert sha(ROOT/catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
(run/catalog).parent.mkdir(parents=True);shutil.copyfile(ROOT/catalog,run/catalog);(evidence/'fixtures').mkdir();shutil.copyfile(ROOT/catalog,evidence/'fixtures/error-catalog.md');save(evidence/'SOURCE-INPUT.json',{'path':catalog.as_posix(),'sha256':sha(ROOT/catalog),'archivePath':'fixtures/error-catalog.md'})
for p in (OUT/'draft').rglob('*'):
 if p.is_file():target=work/p.relative_to(OUT/'draft');target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
test=work/'tests/browser/on-behalf-dialogs.spec.ts';test.write_text(test.read_text(encoding='utf-8').replace('127.0.0.1:4320','127.0.0.1:4997'),encoding='utf-8')
server=work/'tools/serve-dialog-harness.mjs';server.write_text(server.read_text().replace('port:4320','port:4997'),encoding='utf-8')
(work/'playwright.prototype.config.ts').write_text("import {defineConfig} from '@playwright/test';\nexport default defineConfig({testDir:'./tests/browser',testMatch:'on-behalf-dialogs.spec.ts',workers:1,timeout:30000,reporter:[['list'],['json',{outputFile:'../delivery/ui/U00/prototype-browser-results.json'}]],use:{browserName:'chromium',channel:process.platform==='win32'?'msedge':undefined,headless:true,trace:'retain-on-failure'},webServer:[{command:'node tools/serve-dialog-harness.mjs',url:'http://127.0.0.1:4997',reuseExistingServer:false}]});\n",encoding='utf-8')
inputs={}
for p in work.rglob('*'):
 if p.is_file():
  rel=p.relative_to(work);inputs[rel.as_posix()]=sha(p);target=evidence/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
save(evidence/'INPUT-MANIFEST.json',inputs)
commands=[['npm','ci','--ignore-scripts','--no-audit'],['npm','run','typecheck'],['npm','run','check:boundaries'],['npm','test'],['npm','run','build'],['npm','run','check:artifacts'],['npx','playwright','test','--config','playwright.prototype.config.ts']];results=[]
for i,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 for suffix,stream in [('stdout',r.stdout),('stderr',r.stderr)]:(evidence/f'{i:02d}-{suffix}.log').write_bytes(stream)
 row={'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':r.returncode,'stdoutSha256':sha(evidence/f'{i:02d}-stdout.log'),'stderrSha256':sha(evidence/f'{i:02d}-stderr.log')};results.append(row);save(evidence/'COMMANDS.json',results);print(json.dumps(row),flush=True)
 if r.returncode:break
changed=[p for p,h in inputs.items() if sha(work/p)!=h]
for name,src in [('artifacts',run/'delivery/ui/U00'),('test-results',work/'test-results')]:
 if src.exists():shutil.copytree(src,evidence/name)
status='PROTOTYPE_PASS_ONLY' if len(results)==7 and all(r['exitCode']==0 for r in results) and not changed else 'PROTOTYPE_FAILED_OR_INCOMPLETE'
save(evidence/'RESULTS.json',{'status':status,'work':str(work),'commands':results,'inputManifestSha256':sha(evidence/'INPUT-MANIFEST.json'),'changedInputs':changed,'scope':'Twenty new on-behalf browser cases only; no default full suite, actual evidence/permissions/auth/provider/financial or stage qualification'})
print(json.dumps({'evidence':str(evidence),'status':status}),flush=True)
