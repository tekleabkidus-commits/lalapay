"""Run only the two new regressions against unchanged017 implementation."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');run=ROOT/'frontend/.verification'/f'withdrawal-copy-018-baseline-{stamp}';work=run/'frontend';evidence=OUT/f'baseline-{stamp}'
rows=json.loads((OUT/'DRAFT-IDENTITY.json').read_text())['files'];assert all(sha(ROOT/'frontend'/r['path'])==r['beforeSha256'] for r in rows)
shutil.copytree(ROOT/'frontend',work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'));evidence.mkdir(parents=True);(run/'delivery/ui/U00').mkdir(parents=True)
rel='tests/browser/withdrawal-dialogs.spec.ts';shutil.copyfile(OUT/'draft'/rel,work/rel)
for path,before,after in [(work/rel,'127.0.0.1:4320','127.0.0.1:4990'),(work/'tools/serve-dialog-harness.mjs','port:4320','port:4990')]:path.write_text(path.read_text().replace(before,after),encoding='utf-8')
(work/'playwright.baseline.config.ts').write_text("import {defineConfig} from '@playwright/test';\nexport default defineConfig({testDir:'./tests/browser',testMatch:'withdrawal-dialogs.spec.ts',grep:/method copy change/,workers:1,timeout:30000,reporter:[['list'],['json',{outputFile:'../delivery/ui/U00/baseline-browser-results.json'}]],use:{browserName:'chromium',channel:process.platform==='win32'?'msedge':undefined,headless:true,trace:'retain-on-failure'},webServer:[{command:'node tools/serve-dialog-harness.mjs',url:'http://127.0.0.1:4990',reuseExistingServer:false}]});\n",encoding='utf-8')
inputs={}
for p in work.rglob('*'):
 if p.is_file():
  rel=p.relative_to(work);inputs[rel.as_posix()]=sha(p);dst=evidence/'inputs/frontend'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
(evidence/'INPUT-MANIFEST.json').write_text(json.dumps(inputs,indent=2)+'\n',encoding='utf-8')
results=[]
for i,command in enumerate([['npm','ci','--ignore-scripts','--no-audit'],['npx','playwright','test','--config','playwright.baseline.config.ts']],1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 for name,stream in [('stdout',r.stdout),('stderr',r.stderr)]:(evidence/f'{i:02d}-{name}.log').write_bytes(stream)
 row={'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':r.returncode,'stdoutSha256':sha(evidence/f'{i:02d}-stdout.log'),'stderrSha256':sha(evidence/f'{i:02d}-stderr.log')};results.append(row);print(json.dumps(row),flush=True)
 if r.returncode:break
for name,src in [('artifacts',run/'delivery/ui/U00'),('test-results',work/'test-results')]:
 if src.exists():shutil.copytree(src,evidence/name)
(evidence/'RESULTS.json').write_text(json.dumps({'commands':results,'changedInputs':[p for p,h in inputs.items() if sha(work/p)!=h],'purpose':'Two new method-copy regressions against unchanged017 component, not a full suite; actual failures preserved.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'evidence':str(evidence),'lastExit':results[-1]['exitCode']}),flush=True)
