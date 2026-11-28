"""Run isolated composed lifecycle probes using local package junctions."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
mode=sys.argv[1];assert mode in ['unit','browser'];stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');run=FRONT/'.verification'/f'lifecycle-044-{mode}-{stamp}';work=run/'frontend';evidence=OUT/f'{mode}-{stamp}'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
shutil.copytree(FRONT,work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
evidence.mkdir(parents=True);(run/'delivery/ui/U00').mkdir(parents=True);shutil.copyfile(Path(__file__).resolve(),evidence/'RUNNER.py')
catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md');assert sha(ROOT/catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
(run/catalog).parent.mkdir(parents=True);shutil.copyfile(ROOT/catalog,run/catalog);(evidence/'fixtures').mkdir();shutil.copyfile(ROOT/catalog,evidence/'fixtures/error-catalog.md');save(evidence/'SOURCE-INPUT.json',{'path':catalog.as_posix(),'sha256':sha(ROOT/catalog),'archivePath':'fixtures/error-catalog.md'})
for p in (OUT/'draft/frontend').rglob('*'):
 if p.is_file():
  target=work/p.relative_to(OUT/'draft/frontend');target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
if mode=='browser':
 p=work/'tools/serve-dialog-harness.mjs';p.write_text(p.read_text().replace('port:4320','port:4991'),encoding='utf-8')
 (work/'playwright.repair.config.ts').write_text("import {defineConfig} from '@playwright/test';\nexport default defineConfig({testDir:'./tests/browser',testMatch:'lifecycle-gallery.spec.ts',workers:1,timeout:30000,expect:{timeout:3000},reporter:[['list'],['json',{outputFile:'repair-results.json'}]],use:{browserName:'chromium',channel:process.platform==='win32'?'msedge':undefined,headless:true,trace:'retain-on-failure'},webServer:{command:'node tools/serve-dialog-harness.mjs',url:'http://127.0.0.1:4991',reuseExistingServer:false,timeout:60000}});\n",encoding='utf-8')
inputs={}
for p in work.rglob('*'):
 if p.is_file():
  rel=p.relative_to(work);inputs[rel.as_posix()]=sha(p);target=evidence/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
save(evidence/'INPUT-MANIFEST.json',inputs)
link_script="""
import {mkdir,readdir,stat,symlink,copyFile} from 'node:fs/promises';import path from 'node:path';
const [source,target]=process.argv.slice(1);await mkdir(path.join(target,'node_modules','@lalapay'),{recursive:true});
for(const item of await readdir(path.join(source,'node_modules'))){if(item==='@lalapay')continue;const from=path.join(source,'node_modules',item),to=path.join(target,'node_modules',item);if((await stat(from)).isDirectory())await symlink(from,to,'junction');else await copyFile(from,to);}
for(const name of ['design-system','api-client','realtime-client','shared-utils'])await symlink(path.join(target,'packages',name),path.join(target,'node_modules','@lalapay',name),'junction');
"""
subprocess.run([shutil.which('node'),'--input-type=module','-e',link_script,str(FRONT),str(work)],check=True)
resolution=subprocess.run([shutil.which('node'),'--input-type=module','-e',"for(const name of ['design-system','api-client','realtime-client','shared-utils']) console.log(import.meta.resolve('@lalapay/'+name));"],cwd=work,capture_output=True)
(evidence/'package-resolution.stdout.log').write_bytes(resolution.stdout);(evidence/'package-resolution.stderr.log').write_bytes(resolution.stderr)
resolved=resolution.stdout.decode('utf-8').strip();assert resolution.returncode==0 and all(work.as_posix()+'/packages/'+name+'/src/index.ts' in resolved for name in ['design-system','api-client','realtime-client','shared-utils'])
save(evidence/'PACKAGE-RESOLUTION.json',{'resolved':resolved,'exitCode':resolution.returncode,'localSharedSourceSha256':sha(work/'packages/design-system/src/primitives.tsx'),'runnerSha256':sha(evidence/'RUNNER.py')})
commands=[['npm','run','typecheck'],['npm','run','check:boundaries'],(['npx','vitest','run','tests/lifecycle-fixture.test.ts','tests/state-contracts.test.ts'] if mode=='unit' else ['npx','playwright','test','--config','playwright.repair.config.ts'])];results=[]
for i,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 for suffix,stream in [('stdout',r.stdout),('stderr',r.stderr)]:(evidence/f'{i:02d}-{suffix}.log').write_bytes(stream)
 results.append({'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':r.returncode,'stdoutSha256':sha(evidence/f'{i:02d}-stdout.log'),'stderrSha256':sha(evidence/f'{i:02d}-stderr.log')});save(evidence/'COMMANDS.json',results);print(json.dumps(results[-1]),flush=True)
 if r.returncode:break
for name in ['test-results','repair-results.json']:
 p=work/name
 if p.is_dir():shutil.copytree(p,evidence/name)
 elif p.is_file():shutil.copyfile(p,evidence/name)
changed=[p for p,h in inputs.items() if sha(work/p)!=h]
save(evidence/'RESULTS.json',{'mode':mode,'work':str(work),'commands':results,'changedInputs':changed,'inputManifestSha256':sha(evidence/'INPUT-MANIFEST.json'),'boundary':'Composed app-owned lifecycle fixture probes, asserted local package junctions; no full suite/fresh install/build/real financial/API claim','status':'PASS_TARGETED' if len(results)==3 and all(r['exitCode']==0 for r in results) and not changed else 'FAILED_TARGETED'})
print(json.dumps({'evidence':str(evidence),'lastExit':results[-1]['exitCode']}),flush=True)

sys.exit(results[-1]['exitCode'] or (1 if changed else 0))
