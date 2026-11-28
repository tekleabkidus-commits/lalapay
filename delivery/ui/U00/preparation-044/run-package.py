"""Run local foundation verification in a fresh isolated sibling tree with raw stream evidence."""
from pathlib import Path
import datetime,hashlib,json,platform,re,shutil,subprocess,sys
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3];FRONTEND=ROOT/'frontend'
number='044'
if not re.fullmatch(r'\d{3}',number):raise SystemExit('Supply a three-digit checkpoint number')
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
run=FRONTEND/'.verification'/f'preparation-{number}-{stamp}'
work=run/'frontend';evidence=ROOT/f'delivery/ui/U00/preparation-{number}'/stamp
evidence.mkdir(parents=True,exist_ok=False)
shutil.copyfile(Path(__file__).resolve(),evidence/'RUNNER.py')
shutil.copytree(FRONTEND,work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
for p in (OUT/'draft/frontend').rglob('*'):
 if p.is_file():
  rel=p.relative_to(OUT/'draft/frontend');target=work/rel;target.parent.mkdir(parents=True,exist_ok=True);data=p.read_bytes()
  if rel.as_posix()=='tests/browser/lifecycle-gallery.spec.ts':assert data.count(b'4991')==1;data=data.replace(b'4991',b'4320')
  target.write_bytes(data)
(run/'delivery/ui/U00').mkdir(parents=True)
catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
(run/catalog).parent.mkdir(parents=True);shutil.copyfile(ROOT/catalog,run/catalog)
link_script="""
import {mkdir,readdir,stat,symlink,copyFile} from 'node:fs/promises';import path from 'node:path';
const [source,target]=process.argv.slice(1);await mkdir(path.join(target,'node_modules','@lalapay'),{recursive:true});
for(const item of await readdir(path.join(source,'node_modules'))){if(item==='@lalapay')continue;const from=path.join(source,'node_modules',item),to=path.join(target,'node_modules',item);if((await stat(from)).isDirectory())await symlink(from,to,'junction');else await copyFile(from,to);}
for(const name of ['design-system','api-client','realtime-client','shared-utils'])await symlink(path.join(target,'packages',name),path.join(target,'node_modules','@lalapay',name),'junction');
"""
subprocess.run([shutil.which('node'),'--input-type=module','-e',link_script,str(FRONTEND),str(work)],check=True)
resolution=subprocess.run([shutil.which('node'),'--input-type=module','-e',"for(const name of ['design-system','api-client','realtime-client','shared-utils']) console.log(import.meta.resolve('@lalapay/'+name));"],cwd=work,capture_output=True)
(evidence/'package-resolution.stdout.log').write_bytes(resolution.stdout);(evidence/'package-resolution.stderr.log').write_bytes(resolution.stderr)
assert resolution.returncode==0 and all(work.as_posix()+'/packages/'+name+'/src/index.ts' in resolution.stdout.decode() for name in ['design-system','api-client','realtime-client','shared-utils'])
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
inputs={p.relative_to(work).as_posix():digest(p) for p in work.rglob('*') if p.is_file() and not any(s in p.parts for s in ['node_modules','dist','test-results','__pycache__','.vite'])}
for rel in inputs:
 target=evidence/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
(evidence/'INPUT-MANIFEST.json').write_text(json.dumps(inputs,indent=2)+'\n',encoding='utf-8')
(evidence/'SOURCE-INPUT.json').write_text(json.dumps({'path':catalog.as_posix(),'sha256':digest(run/catalog),'purpose':'Existing frozen error-catalog unit fixture'},indent=2)+'\n',encoding='utf-8')
commands=[['npm','run','typecheck'],['npm','run','check:boundaries'],['npm','test'],['npm','run','build'],['npm','run','check:artifacts'],['npx','playwright','test','lifecycle-gallery.spec.ts','foundations.spec.ts','--grep','lifecycle|agent-portal|tabs keyboard|U0.04 visible']]
results=[]
for i,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat()
 result=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 stdout=f'{i:02d}-stdout.log';stderr=f'{i:02d}-stderr.log'
 (evidence/stdout).write_bytes(result.stdout);(evidence/stderr).write_bytes(result.stderr)
 row={'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'stdout':stdout,'stdoutSha256':digest(evidence/stdout),'stderr':stderr,'stderrSha256':digest(evidence/stderr)}
 results.append(row);(evidence/'COMMANDS.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8');print(json.dumps(row),flush=True)
 if result.returncode:break
changed=[p for p,h in inputs.items() if not (work/p).is_file() or digest(work/p)!=h]
shutil.copytree(run/'delivery/ui/U00',evidence/'artifacts')
if (work/'test-results').exists():shutil.copytree(work/'test-results',evidence/'test-results')
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 if (work/'apps'/app/'dist').exists():shutil.copytree(work/'apps'/app/'dist',evidence/'built'/app/'dist')
status='PASS_SCOPED' if len(results)==len(commands) and all(r['exitCode']==0 for r in results) and not changed else 'INCOMPLETE_OR_FAILED'
report={'checkpoint':number,'run':stamp,'environment':platform.platform(),'commands':results,'inputManifestSha256':digest(evidence/'INPUT-MANIFEST.json'),'changedInputs':changed,'status':status,'limitations':['Local synthetic fixtures; no generated/authenticated backend integration','No manual NVDA/VoiceOver, real mobile devices, deployed CSP/retention or golden financial journeys','No new dependency audit or independent B acceptance implied']}
(evidence/'RESULTS.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'evidence':str(evidence),'status':status,'changedInputs':changed}),flush=True)

sys.exit(0 if status=='PASS_SCOPED' else 1)
