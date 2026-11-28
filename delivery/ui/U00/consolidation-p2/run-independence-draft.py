"""Test the P2 independence probe in an isolated copy; live044 remains unchanged."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess,sys
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3];FRONT=ROOT/'frontend'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');evidence=OUT/f'independence-{stamp}';run=FRONT/'.verification'/f'p2-{stamp}';work=run/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
evidence.mkdir();shutil.copyfile(Path(__file__).resolve(),evidence/'RUNNER.py')
shutil.copytree(FRONT,work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
for p in (OUT/'draft/frontend').rglob('*'):
 if p.is_file():
  target=work/p.relative_to(OUT/'draft/frontend');target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
(run/'delivery/ui/U00').mkdir(parents=True)
inputs={p.relative_to(work).as_posix():sha(p) for p in work.rglob('*') if p.is_file()}
for rel in inputs:
 target=evidence/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
save(evidence/'INPUT-MANIFEST.json',inputs)
script="""
import {mkdir,readdir,stat,symlink,copyFile} from 'node:fs/promises';import path from 'node:path';
const [source,target]=process.argv.slice(1);await mkdir(path.join(target,'node_modules','@lalapay'),{recursive:true});
for(const item of await readdir(path.join(source,'node_modules'))){if(item==='@lalapay')continue;const from=path.join(source,'node_modules',item),to=path.join(target,'node_modules',item);if((await stat(from)).isDirectory())await symlink(from,to,'junction');else await copyFile(from,to);}
for(const name of ['design-system','api-client','realtime-client','shared-utils'])await symlink(path.join(target,'packages',name),path.join(target,'node_modules','@lalapay',name),'junction');
"""
subprocess.run([shutil.which('node'),'--input-type=module','-e',script,str(FRONT),str(work)],check=True)
command=[shutil.which('node'),'tools/verify-independence.mjs'];start=datetime.datetime.now(datetime.timezone.utc).isoformat();result=subprocess.run(command,cwd=work,capture_output=True)
(evidence/'stdout.log').write_bytes(result.stdout);(evidence/'stderr.log').write_bytes(result.stderr)
report=run/'delivery/ui/U00/independence-results.json'
if report.exists():
 shutil.copyfile(report,evidence/'independence-results.json');details=json.loads(report.read_text());inner=Path(details['run'])
 for name in ['evidence.json','retained-checkout-vN']:
  p=inner/name
  if p.is_dir():shutil.copytree(p,evidence/name)
  elif p.exists():shutil.copyfile(p,evidence/name)
 for app in ['iframe-checkout','backoffice']:
  p=inner/'apps'/app/'dist'
  if p.exists():shutil.copytree(p,evidence/'built'/app/'dist')
changed=[p for p,h in inputs.items() if sha(work/p)!=h]
save(evidence/'RESULTS.json',{'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':result.returncode,'stdoutSha256':sha(evidence/'stdout.log'),'stderrSha256':sha(evidence/'stderr.log'),'changedOuterInputs':changed,'status':'PASS_SCOPED_PROBE' if result.returncode==0 and not changed else 'FAILED_PROBE','scope':'Draft P2 probe only. Five isolated builds, no browser/server/install, no live source/dist mutation or real session completion.'})
print(json.dumps({'evidence':str(evidence),'exitCode':result.returncode,'changedOuterInputs':changed}))
sys.exit(result.returncode or (1 if changed else 0))
