"""Run unchanged/fixed actual-config regressions in an isolated copied frontend."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
mode=sys.argv[1];assert mode in ['baseline','fixed'];stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');run=FRONT/'.verification'/f'title-repair-023-{mode}-{stamp}';work=run/'frontend';evidence=OUT/f'{mode}-{stamp}'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
shutil.copytree(FRONT,work,ignore=shutil.ignore_patterns('node_modules','.verification','dist','test-results','playwright-report','__pycache__'))
evidence.mkdir(parents=True);(run/'delivery/ui/U00').mkdir(parents=True)
catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md');assert sha(ROOT/catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
(run/catalog).parent.mkdir(parents=True);shutil.copyfile(ROOT/catalog,run/catalog);(evidence/'fixtures').mkdir();shutil.copyfile(ROOT/catalog,evidence/'fixtures/error-catalog.md');save(evidence/'SOURCE-INPUT.json',{'path':catalog.as_posix(),'sha256':sha(ROOT/catalog),'archivePath':'fixtures/error-catalog.md'})
shutil.copyfile(OUT/'draft/tests/document-title.test.ts',work/'tests/document-title.test.ts')
if mode=='fixed':
 for p in (OUT/'draft/apps').rglob('*'):
  if p.is_file():shutil.copyfile(p,work/'apps'/p.relative_to(OUT/'draft/apps'))
inputs={}
for p in work.rglob('*'):
 if p.is_file():
  rel=p.relative_to(work);inputs[rel.as_posix()]=sha(p);target=evidence/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
save(evidence/'INPUT-MANIFEST.json',inputs)
subprocess.run(['cmd','/c','mklink','/J',str(work/'node_modules'),str(FRONT/'node_modules')],capture_output=True,check=True)
commands=[['npm','run','typecheck'],['npm','run','check:boundaries'],['npx','vitest','run','tests/document-title.test.ts']];results=[]
for i,command in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run([shutil.which(command[0]),*command[1:]],cwd=work,capture_output=True)
 for suffix,stream in [('stdout',r.stdout),('stderr',r.stderr)]:(evidence/f'{i:02d}-{suffix}.log').write_bytes(stream)
 results.append({'command':command,'cwd':str(work),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exitCode':r.returncode,'stdoutSha256':sha(evidence/f'{i:02d}-stdout.log'),'stderrSha256':sha(evidence/f'{i:02d}-stderr.log')});save(evidence/'COMMANDS.json',results);print(json.dumps(results[-1]),flush=True)
 if r.returncode:break
changed=[p for p,h in inputs.items() if sha(work/p)!=h]
save(evidence/'RESULTS.json',{'mode':mode,'work':str(work),'commands':results,'changedInputs':changed,'inputManifestSha256':sha(evidence/'INPUT-MANIFEST.json'),'boundary':'Targeted36actual-config title regressions, dependency junction; no full suite/fresh install/browser claim','status':'PASS_TARGETED' if len(results)==3 and all(r['exitCode']==0 for r in results) and not changed else 'FAILED_TARGETED'})
print(json.dumps({'evidence':str(evidence),'lastExit':results[-1]['exitCode']}),flush=True)
