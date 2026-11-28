"""Materialize only declared current package inputs and run units without prior-snapshot fallback."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';FINAL=OUT/'20260909T071821Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');run=FRONT/'.verification'/f'package023-{stamp}';work=run/'frontend';evidence=OUT/f'package-{stamp}';work.mkdir(parents=True);evidence.mkdir()
inputs={'frontend/'+p:h for p,h in json.loads((FINAL/'INPUT-MANIFEST.json').read_text()).items()};fixture=json.loads((FINAL/'SOURCE-INPUT.json').read_text());inputs[fixture['path']]=fixture['sha256'];assert len(inputs)==114
for rel,h in inputs.items():
 p=ROOT/rel;assert sha(p)==h;target=run/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);assert sha(target)==h
save(evidence/'PACKAGE-INPUTS.json',inputs)
results=[]
for i,command in enumerate([['npm','ci','--ignore-scripts','--no-audit'],['npm','test']],1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 for suffix,stream in [('stdout',r.stdout),('stderr',r.stderr)]:(evidence/f'{i:02d}-{suffix}.log').write_bytes(stream)
 row={'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':r.returncode,'stdoutSha256':sha(evidence/f'{i:02d}-stdout.log'),'stderrSha256':sha(evidence/f'{i:02d}-stderr.log')};results.append(row);print(json.dumps(row),flush=True)
 if r.returncode:break
assert all(sha(run/p)==h for p,h in inputs.items())
save(evidence/'RESULTS.json',{'status':'PASS_SELF_CONTAINED_INPUT_PREFLIGHT' if len(results)==2 and all(r['exitCode']==0 for r in results) else 'FAILED_PREFLIGHT','work':str(work),'commands':results,'packageInputsSha256':sha(evidence/'PACKAGE-INPUTS.json'),'changedInputs':[],'priorSnapshotFallback':'NONE','qualification':'Freshly materialized exact proposed software and declared catalog inputs only; clean scripts-ignored install then units. B still independently retests the later immutable packet.'})
print(json.dumps({'evidence':str(evidence),'unitExit':results[-1]['exitCode']}),flush=True)
