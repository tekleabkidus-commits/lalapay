"""Exercise the independent large-list draft without mutating the live REQ006 frontend."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
run=ROOT/'frontend/.verification'/f'large-list-007-{stamp}';work=run/'frontend';evidence=OUT/f'prototype-{stamp}'
shutil.copytree(ROOT/'frontend',work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
evidence.mkdir(parents=True);(run/'delivery/ui/U00').mkdir(parents=True)
catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md');(run/catalog).parent.mkdir(parents=True);shutil.copyfile(ROOT/catalog,run/catalog)
for name in ['VirtualizedTable.tsx','virtualized-table.css']:shutil.copyfile(OUT/'draft'/name,work/'packages/design-system/src'/name)
for name in ['CollectionExample.tsx','collection-copy.ts']:shutil.copyfile(OUT/'draft'/name,work/'apps/agent-portal/src'/name)
index=work/'packages/design-system/src/index.ts';index.write_text(index.read_text()+"export * from './VirtualizedTable';\n",encoding='utf-8')
main=work/'apps/agent-portal/src/main.tsx';main.write_text(main.read_text().replace("import {FoundationInputs} from './FoundationInputs';","import {FoundationInputs} from './FoundationInputs';\nimport {CollectionExample} from './CollectionExample';").replace('<FoundationInputs/>','<FoundationInputs/><CollectionExample/>'),encoding='utf-8')
test=work/'tests/browser/large-collection.spec.ts';test.write_text((OUT/'draft/large-collection.spec.ts').read_text().replace('127.0.0.1:4310','127.0.0.1:4910'),encoding='utf-8')
(work/'playwright.prototype.config.ts').write_text("import {defineConfig} from '@playwright/test';\nexport default defineConfig({testDir:'./tests/browser',testMatch:'large-collection.spec.ts',workers:1,timeout:30000,reporter:[['list'],['json',{outputFile:'../delivery/ui/U00/prototype-browser-results.json'}]],use:{browserName:'chromium',channel:process.platform==='win32'?'msedge':undefined,headless:true,trace:'retain-on-failure'},webServer:{command:'node tools/serve-artifacts.mjs agent-portal 4910',url:'http://127.0.0.1:4910',reuseExistingServer:false}});\n",encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
commands=[['npm','ci','--ignore-scripts','--no-audit'],['npm','install','--workspace','@lalapay/design-system','--save-exact','--ignore-scripts','--no-audit','@tanstack/react-virtual@3.14.11'],['npm','run','typecheck'],['npm','run','check:boundaries'],['npm','test'],['npm','run','build'],['npm','run','check:artifacts'],['npx','playwright','test','--config','playwright.prototype.config.ts'],['npm','audit','--json']]
results=[]
for i,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();result=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 for suffix,stream in [('stdout',result.stdout),('stderr',result.stderr)]:(evidence/f'{i:02d}-{suffix}.log').write_bytes(stream)
 row={'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'stdoutSha256':sha(evidence/f'{i:02d}-stdout.log'),'stderrSha256':sha(evidence/f'{i:02d}-stderr.log')};results.append(row);(evidence/'COMMANDS.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8');print(json.dumps(row),flush=True)
 if result.returncode:break
inputs={}
for p in work.rglob('*'):
 if p.is_file() and not any(part in p.relative_to(work).parts for part in ['node_modules','dist','test-results']):
  rel=p.relative_to(work);inputs[rel.as_posix()]=sha(p);target=evidence/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
(evidence/'INPUT-MANIFEST.json').write_text(json.dumps(inputs,indent=2)+'\n',encoding='utf-8')
for name,source in [('artifacts',run/'delivery/ui/U00'),('test-results',work/'test-results')]:
 if source.exists():shutil.copytree(source,evidence/name)
status='PROTOTYPE_PASS_ONLY' if len(results)==len(commands) and all(row['exitCode']==0 for row in results) else 'PROTOTYPE_FAILED_OR_INCOMPLETE'
(evidence/'RESULTS.json').write_text(json.dumps({'status':status,'work':str(work),'commands':results,'limitations':['Separate draft overlay; live frontend unchanged','Only new large-collection browser cases, not full default suite','No manual AT/device or backend adapter qualification']},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'evidence':str(evidence),'status':status}),flush=True)
