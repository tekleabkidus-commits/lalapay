"""Narrow independent E0.01 repair retest; all writes stay within this B tree."""
import hashlib,io,json,os,shutil,subprocess,zipfile
from pathlib import Path,PurePosixPath
from datetime import datetime,timezone

OUT=Path(__file__).resolve().parent; ROOT=OUT.parents[3]
SNAP=ROOT/'supervision/requests/S1A/S1A-REQ-007'; WORK=OUT/'w'
RUNTIME=ROOT/'work/.venv/Scripts/python.exe'
HASH='29f6155e36842a241e99deec1a65b80516ec9a37c677c4f0301a081fdf7033b2'
sha=lambda b:hashlib.sha256(b).hexdigest()
def write(name,obj): (OUT/name).write_text(json.dumps(obj,indent=2),encoding='utf-8')
assert not WORK.exists()
assert sha((SNAP/'files-manifest.json').read_bytes())==HASH
m=json.loads((SNAP/'files-manifest.json').read_text(encoding='utf-8'));seen=set();selected=[]
for row in m['files']:
    rel=row['path'];p=(SNAP/rel).resolve();pure=PurePosixPath(rel)
    assert not pure.is_absolute() and '..' not in pure.parts and ':' not in rel and '\\' not in rel
    assert rel not in seen and p.is_relative_to(SNAP.resolve())
    data=p.read_bytes();assert len(data)==row['bytes'] and sha(data)==row['sha256'],rel;seen.add(rel)
    if rel.startswith('application/tooling/baseline/') or rel in ['application/composer.json','application/composer.lock','.github/workflows/documentation-baseline.yml']:
        dest=WORK/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data);selected.append(row)
assert len(seen)==447
pin=json.loads((WORK/'application/tooling/baseline/baseline-2.1.0.json').read_text(encoding='utf-8'))
source_archive=ROOT/pin['source_archive']['path'];archive=source_archive.read_bytes();assert sha(archive)==pin['source_archive']['sha256']
dest=WORK/pin['source_archive']['path'];dest.parent.mkdir(parents=True);dest.write_bytes(archive)
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    files=[i for i in z.infolist() if not i.is_dir()];assert len(files)==172
    for entry in files:
        dest=(WORK/'documentation'/entry.filename).resolve();assert dest.is_relative_to((WORK/'documentation').resolve())
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(entry))
tree=lambda:{p.relative_to(WORK/'documentation').as_posix():sha(p.read_bytes()) for p in (WORK/'documentation').rglob('*') if p.is_file()}
before=tree();write('input-audit.json',{'manifest_sha256':HASH,'verified_files':447,'selected':selected,'source_tree':before,'source_archive':pin['source_archive'],'runtime_sha256':sha(RUNTIME.read_bytes()),'at_utc':datetime.now(timezone.utc).isoformat()})
(OUT/'t').mkdir();(OUT/'logs').mkdir()
env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONUTF8':'1','TEMP':str(OUT/'t'),'TMP':str(OUT/'t'),'TMPDIR':str(OUT/'t'),'LALAPAY_WORKSPACE_ROOT':str(WORK),'LALAPAY_WRAPPER_CANDIDATE':str(WORK/'application/tooling/baseline/verify_baseline.py'),'LALAPAY_WRAPPER_TEST_EVIDENCE':str(OUT/'cases')}
commands=[];errors=[]
def run(name,args,extraenv=None):
    argv=[str(RUNTIME),'-X','utf8','-B',*map(str,args)]
    start=datetime.now(timezone.utc).isoformat();p=subprocess.run(argv,cwd=WORK,env={**env,**(extraenv or {})},capture_output=True,timeout=240)
    (OUT/'logs'/f'{name}.stdout.bin').write_bytes(p.stdout);(OUT/'logs'/f'{name}.stderr.bin').write_bytes(p.stderr)
    commands.append({'name':name,'argv':argv,'cwd':str(WORK),'start':start,'end':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)})
    write('commands.json',commands);print(json.dumps({'name':name,'exit_code':p.returncode,'tail':(p.stdout+p.stderr).decode('utf-8',errors='replace')[-1000:]}),flush=True)
    return p
reg=run('orchestration-suite',[WORK/'application/tooling/baseline/test_verify_baseline_orchestration.py'])
if reg.returncode!=0: errors.append('orchestration suite failed')
wrapper=WORK/'application/tooling/baseline/verify_baseline.py'
root_cases=[]
for label,extras,extraenv in [('default',[],{}),('git-unavailable',[],{'PATH':''})]:
    evidence=OUT/'runs'/label
    p=run(label,[wrapper,'--workspace-root',WORK,'--evidence-root',evidence,*extras],extraenv)
    reports=list(evidence.glob('*/run.json'));assert len(reports)==1
    r=json.loads(reports[0].read_text(encoding='utf-8'));probes=[x for x in r['commands'] if x['label'].startswith('acceptance-')]
    ok=p.returncode==0 and r['source_preservation']['status']=='PASS' and [x['tests_run'] for x in r['commands']]==[None,23,3]
    ok=ok and len(probes)==1 and probes[0]['mandatory'] and probes[0]['expected_tests']==3 and probes[0]['script_sha256']==sha((wrapper.parent/'test_e001_literal_acceptance.py').read_bytes())
    if label=='git-unavailable':ok=ok and r['git']['status']=='UNAVAILABLE' and r['result']=='PASS_WITH_SKIPS'
    root_cases.append({'case':label,'pass':ok,'report':str(reports[0]),'result':r['result'],'tests':[x['tests_run'] for x in r['commands']],'git':r['git']})
    if not ok:errors.append(label)
case_reports=[]
for case in sorted((OUT/'cases').glob('c-*')):
    names=json.loads((case/'case.json').read_text(encoding='utf-8'));runs=[]
    for rp in case.glob('runs/*/run.json'):
        r=json.loads(rp.read_text(encoding='utf-8'));runs.append({'path':str(rp),'result':r['result'],'failures':r['failures'],'tests':[{'label':x['label'],'tests':x['tests_run'],'status':x['status'],'mandatory':x.get('mandatory'),'hash':x.get('script_sha256')} for x in r['commands']],'source_preservation':r['source_preservation']})
    case_reports.append({'test':names['test'],'runs':runs})
stability={'isolated_source_unchanged':tree()==before,'snapshot_unchanged':all(sha((SNAP/x['path']).read_bytes())==x['sha256'] for x in m['files']),'selected_originals_unchanged':all(sha((WORK/x['path']).read_bytes())==x['sha256'] for x in selected),'source_archive_unchanged':source_archive.read_bytes()==archive}
assert all(stability.values())
write('retest-results.json',{'review':'S1B-E001-007','errors':errors,'root_cases':root_cases,'orchestration_cases':case_reports,'stability':stability,'historical_2_0_comparison':'NOT_RUN','remote_ci':'NOT_RUN','application_tests':'NOT_RUN','isolated_temp':str(OUT/'t')})
print(json.dumps({'errors':errors,'suite_case_count':len(case_reports),'stability':stability}),flush=True)
assert not errors
