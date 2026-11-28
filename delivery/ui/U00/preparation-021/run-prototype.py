"""Run four document-title cases in an isolated draft; no baseline claim."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
assert '--baseline' not in sys.argv,'021 is new preparation; no original-source baseline is claimed'
baseline=False;stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');label='baseline' if baseline else 'prototype'
run=ROOT/'frontend/.verification'/f'document-title-021-{label}-{stamp}';work=run/'frontend';evidence=OUT/f'{label}-{stamp}'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=json.loads((OUT/'DRAFT-IDENTITY.json').read_text())['files']
assert all(sha(ROOT/r['source'])==r['beforeSha256'] and sha(OUT/r['draft'])==r['draftSha256'] for r in rows)
shutil.copytree(ROOT/'frontend',work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
evidence.mkdir(parents=True);(run/'delivery/ui/U00').mkdir(parents=True)
catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md');(run/catalog).parent.mkdir(parents=True);shutil.copyfile(ROOT/catalog,run/catalog)
if not baseline:
 for p in (OUT/'draft').rglob('*'):
  if p.is_file():dst=work/p.relative_to(OUT/'draft');dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
else:shutil.copyfile(OUT/'draft/tests/browser/withdrawal-dialogs.spec.ts',work/'tests/browser/withdrawal-dialogs.spec.ts')
test=work/'tests/browser/document-title.spec.ts';test.write_text(test.read_text().replace('127.0.0.1:4320','127.0.0.1:4996').replace('artifactPort=4310','artifactPort=4992'),encoding='utf-8')
server=work/'tools/serve-dialog-harness.mjs';server.write_text(server.read_text().replace('port:4320','port:4996'),encoding='utf-8')
(work/'playwright.prototype.config.ts').write_text("import {defineConfig} from '@playwright/test';\nexport default defineConfig({testDir:'./tests/browser',testMatch:'document-title.spec.ts',workers:1,timeout:30000,reporter:[['list'],['json',{outputFile:'../delivery/ui/U00/prototype-browser-results.json'}]],use:{browserName:'chromium',channel:process.platform==='win32'?'msedge':undefined,headless:true,trace:'retain-on-failure'},webServer:[...['agent-portal','backoffice','saas-admin','iframe-checkout'].map((app,index)=>({command:`node tools/serve-artifacts.mjs ${app} ${4992+index}`,url:`http://127.0.0.1:${4992+index}`,reuseExistingServer:false})),{command:'node tools/serve-dialog-harness.mjs',url:'http://127.0.0.1:4996',reuseExistingServer:false}]});\n",encoding='utf-8')
inputs={}
for p in work.rglob('*'):
 if p.is_file():
  rel=p.relative_to(work);inputs[rel.as_posix()]=sha(p);dst=evidence/'inputs/frontend'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
(evidence/'INPUT-MANIFEST.json').write_text(json.dumps(inputs,indent=2)+'\n',encoding='utf-8')
browser=['npx','playwright','test','--config','playwright.prototype.config.ts']+(['--grep','collection existing result'] if baseline else [])
commands=[['npm','ci','--ignore-scripts','--no-audit'],['npm','run','typecheck'],['npm','run','check:boundaries'],['npm','test'],['npm','run','build'],['npm','run','check:artifacts'],browser];results=[]
for i,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();result=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 for suffix,stream in [('stdout',result.stdout),('stderr',result.stderr)]:(evidence/f'{i:02d}-{suffix}.log').write_bytes(stream)
 row={'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'stdoutSha256':sha(evidence/f'{i:02d}-stdout.log'),'stderrSha256':sha(evidence/f'{i:02d}-stderr.log')};results.append(row);(evidence/'COMMANDS.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8');print(json.dumps(row),flush=True)
 if result.returncode:break
changed=[p for p,h in inputs.items() if sha(work/p)!=h]
for name,src in [('artifacts',run/'delivery/ui/U00'),('test-results',work/'test-results')]:
 if src.exists():shutil.copytree(src,evidence/name)
status='PROTOTYPE_PASS_ONLY' if len(results)==7 and all(r['exitCode']==0 for r in results) and not changed else 'PROTOTYPE_FAILED_OR_INCOMPLETE'
(evidence/'RESULTS.json').write_text(json.dumps({'label':label,'status':status,'work':str(work),'commands':results,'changedInputs':changed,'inputManifestSha256':sha(evidence/'INPUT-MANIFEST.json'),'limitations':['Four title cases against built apps and runtime actual-App harness only; no default full suite or source-owner acceptance','No new audit, full suite, approved language, real AT/device/IME, authenticated or stage qualification']},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'evidence':str(evidence),'status':status}),flush=True)
