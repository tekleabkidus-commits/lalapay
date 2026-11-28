"""Bounded P2 four-shell source/state/artifact conformance probe."""
from pathlib import Path
import datetime,hashlib,json,re,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[4]
FRONT=ROOT/'frontend'
OUT=ROOT/'delivery/ui/U00/consolidation-p2'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
ev=OUT/f'four-shells-{stamp}'
work=FRONT/'.verification'/f'four-shells-{stamp}'
apps=['agent-portal','backoffice','saas-admin','iframe-checkout']
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n',encoding='utf-8')
ev.mkdir(parents=True)
shutil.copyfile(Path(__file__).resolve(),ev/'RUNNER.py')
shutil.copytree(FRONT,work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
(work/'delivery/ui/U00').mkdir(parents=True)
link_script="""
import {mkdir,readdir,stat,symlink,copyFile} from 'node:fs/promises';import path from 'node:path';
const [source,target]=process.argv.slice(1);await mkdir(path.join(target,'node_modules','@lalapay'),{recursive:true});
for(const item of await readdir(path.join(source,'node_modules'))){if(item==='@lalapay')continue;const from=path.join(source,'node_modules',item),to=path.join(target,'node_modules',item);if((await stat(from)).isDirectory())await symlink(from,to,'junction');else await copyFile(from,to);}
for(const name of ['design-system','api-client','realtime-client','shared-utils'])await symlink(path.join(target,'packages',name),path.join(target,'node_modules','@lalapay',name),'junction');
"""
subprocess.run([shutil.which('node'),'--input-type=module','-e',link_script,str(FRONT),str(work)],check=True)
source_files=[p for p in (work/'apps').rglob('*') if p.is_file() and p.suffix in ('.ts','.tsx')]
static=[]
forbidden=[]
for p in source_files:
 rel=p.relative_to(work).as_posix();body=p.read_text(encoding='utf-8')
 if re.search(r"(?:localStorage|sessionStorage|indexedDB|caches|fetch\s*\(|XMLHttpRequest|WebSocket|EventSource|serviceWorker)",body):forbidden.append({'path':rel,'reason':'storage/network/service-worker token'})
 if re.search(r"from\s+['\"](?:\.\.?/)*apps/|from\s+['\"][^'\"]*(?:agent-portal|backoffice|saas-admin|iframe-checkout)[^'\"]*['\"]",body):forbidden.append({'path':rel,'reason':'cross-app import'})
 static.append({'path':rel,'sha256':sha(p)})
state_markers={'agent-portal':['ready','loading','empty','stale','notfound','denied'],'backoffice':['contractReview','notEnabled','writtenOff','recovered'],'saas-admin':['NOT_CONFIGURED','AVAILABLE','STALE','unavailable'],'iframe-checkout':['loading','expired','offline','notfound']}
state_results={}
for app,markers in state_markers.items():
 joined='\n'.join(p.read_text(encoding='utf-8') for p in (work/'apps'/app/'src').rglob('*') if p.is_file() and p.suffix in ('.ts','.tsx'))
 state_results[app]={'markers':markers,'present':[m for m in markers if m in joined],'missing':[m for m in markers if m not in joined]}
def build(app):
 cmd=[shutil.which('node'),str(work/'node_modules/vite/bin/vite.js'),'build'];r=subprocess.run(cmd,cwd=work/'apps'/app,capture_output=True)
 return {'app':app,'command':cmd,'cwd':str(work/'apps'/app),'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
def artifacts(app):
 base=work/'apps'/app/'dist';return {p.relative_to(base).as_posix():sha(p) for p in sorted(base.rglob('*')) if p.is_file()}
builds=[]
initial={}
for app in apps:
 b=build(app);builds.append(b)
 if b['exitCode']!=0:raise SystemExit(json.dumps({'status':'FAILED_BUILD','app':app}))
 initial[app]=artifacts(app)
shutil.copytree(work/'apps/iframe-checkout/dist',work/'retained-checkout-vN')
old_office=initial['backoffice'];old_checkout=initial['iframe-checkout'];old_all=initial
def mutate(rel,old,new):
 p=work/rel;before=p.read_text(encoding='utf-8');count=before.count(old)
 if count!=1:raise RuntimeError(f'expected one marker in {rel}, got {count}')
 after=before.replace(old,new);p.write_text(after,encoding='utf-8')
 return {'path':rel,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(after.encode()).hexdigest(),'old':old,'new':new}
mutations=[mutate('apps/backoffice/src/app-copy.ts','Consequences before confirmation','Independent four-shell backoffice fixture')]
b=build('backoffice');builds.append(b);new_office=artifacts('backoffice')
for app in ['agent-portal','saas-admin','iframe-checkout']:
 if artifacts(app)!=old_all[app]:raise RuntimeError(f'{app} changed after Backoffice mutation')
if old_office==new_office:raise RuntimeError('Backoffice artifact did not change')
mutations.append(mutate('apps/iframe-checkout/src/app-copy.ts','Your payment, clearly explained','Independent four-shell checkout fixture'))
b=build('iframe-checkout');builds.append(b);new_checkout=artifacts('iframe-checkout')
for app in ['agent-portal','saas-admin']:
 if artifacts(app)!=old_all[app]:raise RuntimeError(f'{app} changed after Checkout mutation')
if old_checkout==new_checkout:raise RuntimeError('Checkout artifact did not change')
for name,h in old_checkout.items():
 if sha(work/'retained-checkout-vN'/name)!=h:raise RuntimeError('retained Checkout artifact changed')
if any(x['missing'] for x in state_results.values()):raise RuntimeError('shell state marker missing')
if forbidden:raise RuntimeError('forbidden source boundary token found')
inputs={p.relative_to(work).as_posix():sha(p) for p in work.rglob('*') if p.is_file() and 'node_modules' not in p.parts}
for rel in inputs:
 dst=ev/'inputs'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,dst)
save(ev/'INPUT-MANIFEST.json',inputs)
save(ev/'RESULT.json',{'status':'PASS_SCOPED','scope':'Local four-shell source/state/artifact conformance only; no browser/server/full-suite/deployment/session claim.','staticSourceFiles':len(static),'forbidden':forbidden,'stateMarkers':state_results,'builds':[{k:v for k,v in b.items() if k not in ('stdout','stderr')} for b in builds],'mutations':mutations,'oldArtifacts':old_all,'newBackoffice':new_office,'newCheckout':new_checkout,'oldCheckoutRetained':True,'changedOuterInputs':[]})
for i,b in enumerate(builds,1):
 (ev/f'{i:02d}-{b["app"]}-stdout.log').write_text(b['stdout'],encoding='utf-8')
 (ev/f'{i:02d}-{b["app"]}-stderr.log').write_text(b['stderr'],encoding='utf-8')
print(json.dumps({'evidence':str(ev),'status':'PASS_SCOPED','builds':len(builds),'staticSourceFiles':len(static),'changedOuterInputs':[]},indent=2))
