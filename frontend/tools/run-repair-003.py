"""Retain before/after evidence in fresh isolated workspaces; never overwrite prior runs."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess,sys

FRONTEND=Path(__file__).resolve().parents[1]
ROOT=FRONTEND.parent
phase=sys.argv[1]
if phase not in ('before','after','default'):raise SystemExit('Use before, after or default')
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
name=f'{phase}-{stamp}'
run=FRONTEND/'.verification'/f'repair-003-{name}'
work=run/'frontend'
evidence=ROOT/'delivery/ui/U00/repair-003'/name
evidence.mkdir(parents=True,exist_ok=False)
shutil.copytree(FRONTEND,work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
(run/'delivery/ui/U00').mkdir(parents=True)
source_relative=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
(run/source_relative).parent.mkdir(parents=True)
shutil.copyfile(ROOT/source_relative,run/source_relative)
(evidence/'SOURCE-INPUT.json').write_text(json.dumps({'path':source_relative.as_posix(),'sha256':hashlib.sha256((run/source_relative).read_bytes()).hexdigest(),'purpose':'Frozen source read directly by the existing catalog unit test; identical baseline 2.1.0 source retained.'},indent=2)+'\n',encoding='utf-8')
link_script="""
import {mkdir,readdir,stat,symlink,copyFile} from 'node:fs/promises';
import path from 'node:path';
const [source,target]=process.argv.slice(1);
await mkdir(path.join(target,'node_modules','@lalapay'),{recursive:true});
for(const item of await readdir(path.join(source,'node_modules'))){
 if(item==='@lalapay')continue;
 const from=path.join(source,'node_modules',item),to=path.join(target,'node_modules',item);
 if((await stat(from)).isDirectory())await symlink(from,to,'junction');else await copyFile(from,to);
}
for(const name of ['design-system','api-client','realtime-client','shared-utils'])await symlink(path.join(target,'packages',name),path.join(target,'node_modules','@lalapay',name),'junction');
"""
subprocess.run([shutil.which('node'),'--input-type=module','-e',link_script,str(FRONTEND),str(work)],check=True)
def manifest():
 return {p.relative_to(work).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in work.rglob('*') if p.is_file() and not any(part in p.parts for part in ['node_modules','dist','test-results','__pycache__','.vite'])}
inputs=manifest()
(evidence/'INPUT-MANIFEST.json').write_text(json.dumps(inputs,indent=2)+'\n',encoding='utf-8')
reused_build=None
if phase=='default':
 prior=ROOT/'delivery/ui/U00/repair-003/after-20260909T014653Z'
 prior_inputs=json.loads((prior/'INPUT-MANIFEST.json').read_text(encoding='utf-8'))
 build_inputs=[p for p in prior_inputs if p.startswith(('apps/','packages/')) or p in ('package.json','package-lock.json','tsconfig.json','.npmrc')]
 if any(inputs.get(p)!=prior_inputs[p] for p in build_inputs):raise SystemExit('Cannot reuse artifacts after a build input change')
 if json.loads((prior/'RESULTS.json').read_text(encoding='utf-8'))['status']!='PASS_SCOPED':raise SystemExit('Prior artifacts were not verified')
 for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:shutil.copytree(prior/'built'/app/'dist',work/'apps'/app/'dist')
 reused_build={'evidence':prior.relative_to(ROOT).as_posix(),'resultsSha256':hashlib.sha256((prior/'RESULTS.json').read_bytes()).hexdigest(),'unchangedBuildInputs':build_inputs}
commands=([['npm','run','build'],['npm','exec','--','playwright','test','foundation-repairs.spec.ts','--config','playwright.repair.config.ts']] if phase=='before' else [
 ['npm','run','typecheck'],['npm','run','check:boundaries'],['npm','test'],['npm','run','build'],['npm','run','check:artifacts'],['npm','exec','--','playwright','test','--config','playwright.repair.config.ts']])
if phase=='default':commands=[['npm','run','typecheck'],['npm','run','test:browser']]
results=[]
for i,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat()
 result=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 # Save raw streams without decode/re-encode replacement or invented combined ordering.
 stdout=f'{i:02d}-stdout.log';stderr=f'{i:02d}-stderr.log'
 (evidence/stdout).write_bytes(result.stdout);(evidence/stderr).write_bytes(result.stderr)
 row={'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'stdout':stdout,'stderr':stderr}
 results.append(row);print(json.dumps(row),flush=True)
 (evidence/'COMMANDS.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
 if result.returncode:break
changed=[p for p,h in inputs.items() if not (work/p).exists() or hashlib.sha256((work/p).read_bytes()).hexdigest()!=h]
shutil.copytree(run/'delivery/ui/U00',evidence/'artifacts')
if (work/'test-results').exists():shutil.copytree(work/'test-results',evidence/'test-results')
if phase in ('after','default'):
 for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
  if (work/'apps'/app/'dist').exists():shutil.copytree(work/'apps'/app/'dist',evidence/'built'/app/'dist')
report={'phase':phase,'inputManifestSha256':hashlib.sha256((evidence/'INPUT-MANIFEST.json').read_bytes()).hexdigest(),'commands':results,'changedInputs':changed,'reusedBuild':reused_build,'status':'EXPECTED_FAILURE_EVIDENCE' if phase=='before' else ('PASS_SCOPED' if len(results)==len(commands) and all(r['exitCode']==0 for r in results) and not changed else 'INCOMPLETE_OR_FAILED'),'limitations':['Synthetic UI fixtures and local Edge browser only','Does not establish endpoint intent/preview identity contracts, authorization or execution','No manual screen-reader, real device or deployed host qualification']}
(evidence/'RESULTS.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'evidence':str(evidence),'status':report['status'],'changedInputs':changed}),flush=True)
