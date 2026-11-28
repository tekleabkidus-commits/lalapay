"""Independent preservation regressions; all writes confined under OUT."""
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone
import csv, hashlib, importlib.util, io, json, os, stat, subprocess, sys, zipfile

ROOT=Path(r'C:\Users\Kidus\Documents\ChatGPT\Lapay')
OUT=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
RUN=OUT/'isolated-20260908T2129'
RUN.mkdir(exist_ok=False)
records=[]
errors=[]
# Use request-bound values from the independently verified results.
verified=json.loads((OUT/'snapshot-check-results.json').read_text())
EXPECTED={name:row['sha256'] for name,row in verified['archives'].items() if '1.0.1' in name}

def assert_(ok,label,details=None):
    records.append({'check':label,'result':'PASS' if ok else 'FAIL','details':details})
    if not ok:errors.append(label)

def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def putrows(path,rs):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)

def files(paths):return {p.relative_to(RUN).as_posix():sha(p) for p in paths}

def run(label,args,cwd):
    started=datetime.now(timezone.utc).isoformat()
    result=subprocess.run([sys.executable,'-B',*args],cwd=cwd,capture_output=True,text=True,encoding='utf-8',env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONUTF8':'1'})
    (OUT/(label+'.stdout.log')).write_text(result.stdout,encoding='utf-8')
    (OUT/(label+'.stderr.log')).write_text(result.stderr,encoding='utf-8')
    records.append({'command':label,'argv':[sys.executable,'-B',*args],'cwd':str(cwd),'started_utc':started,'finished_utc':datetime.now(timezone.utc).isoformat(),'exit_code':result.returncode})
    assert_(result.returncode==0,label+' exits successfully')

for name,expected in EXPECTED.items():
    path=ROOT/'outputs'/name
    assert sha(path)==expected
    with zipfile.ZipFile(path) as z:
        for i in z.infolist():
            p=PurePosixPath(i.filename); mode=i.external_attr>>16
            assert not p.is_absolute() and '..' not in p.parts and '\\' not in i.filename and ':' not in i.filename and not stat.S_ISLNK(mode)
            dest=(RUN/i.filename).resolve();assert dest.is_relative_to(RUN.resolve())
            if i.is_dir():dest.mkdir(parents=True,exist_ok=True)
            else:dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(i))

PLAY=RUN/'LalaPay-Implementation-Playbook-1.0.1'
KIT=RUN/'LalaPay-Claude-Codex-Stage-Kit-1.0.1'
sys.path.insert(0,str(PLAY/'authoring'))
from live_registers import KEYS,LIVE,write_register,passing_evidence_errors
module_hashes={str(p.relative_to(RUN)):sha(p) for base in [PLAY,KIT] for p in (base/'authoring').glob('*.py')}
original_files=files([p for p in RUN.rglob('*') if p.is_file()])
run('kit-snapshot-seven-checks',[str(KIT/'authoring/validate_kit.py')],KIT)

# Simulate real execution evidence and a changed definition in an isolated acceptance register.
accept=PLAY/'registers/ACCEPTANCE-SCENARIOS.csv'
accept_rows=rows(accept); original_scenario=accept_rows[0]['scenario'];probe_id=accept_rows[0]['test_id']
for row in accept_rows:row['s1b_custom_notes']=''
accept_rows[0].update(scenario='S1B old scenario definition',status='PASSED',command='s1b-synthetic-probe',build_id='s1b-isolated-fixture',environment='isolated reviewer copy',result_artifact='S1B synthetic fixture, not an application test',reviewer='S1B',s1b_custom_notes='Preserve custom execution notes')
putrows(accept,accept_rows)
source_path=PLAY/'registers/SOURCE-UNITS.csv';source_rows=rows(source_path)
source_rows[0].update(review_status='REVIEWED_WITH_FINDINGS',requirement_classification='NORMATIVE_REQUIREMENT',implemented_by='s1b synthetic owner',verified_by='s1b evidence',disposition_reason='S1B isolated preservation probe')
putrows(source_path,source_rows)
before_sets={name:rows(PLAY/'registers'/name) for name in KEYS}
recon=PLAY/'registers/DEFINITION-RECONCILIATION.json';before_recon=json.loads(recon.read_text())
protected=list((PLAY/'templates').rglob('*'))+[PLAY/'governance/CONTRACT-REGISTER.md',PLAY/'governance/SOURCE-GAPS-AND-DECISIONS.md']
protected=[p for p in protected if p.is_file()]
protected_before=files(protected)
run('playbook-rebuild-with-live-fixtures',[str(PLAY/'authoring/build_library.py')],PLAY)
for name,keys in KEYS.items():
    key=lambda r:tuple(r[k] for k in keys) if isinstance(keys,tuple) else r[keys]
    a={key(r):r for r in before_sets[name]};b={key(r):r for r in rows(PLAY/'registers'/name)}
    assert_(set(a)==set(b),'Rebuild preserves IDs: '+name,{'rows':len(a)})
    mismatches=[{'id':ident,'field':field} for ident,row in a.items() for field in (LIVE | {'s1b_custom_notes'})&row.keys() if b.get(ident,{}).get(field)!=row[field]]
    assert_(not mismatches,'Rebuild preserves live/custom fields: '+name,mismatches)
after_recon=json.loads(recon.read_text());additions=after_recon[len(before_recon):]
assert_(after_recon[:len(before_recon)]==before_recon,'Reconciliation prior history retained')
assert_(any(r['register']=='ACCEPTANCE-SCENARIOS.csv' and r['id']==probe_id and r['definition_changes']['scenario']=={'before':'S1B old scenario definition','after':original_scenario} for r in additions),'Changed definition recorded for revalidation',additions)
assert_(files(protected)==protected_before,'Authored governance/templates preserved',{'files':len(protected)})
idempotent=[p for p in (PLAY/'registers').glob('*.csv')]+protected
idempotent_before=files(idempotent)
run('playbook-second-rebuild',[str(PLAY/'authoring/build_library.py')],PLAY)
assert_(files(idempotent)==idempotent_before,'Second rebuild retains all register/governance/template bytes',{'files':len(idempotent)})

orphan=RUN/'orphan-probe'/'WORK-PACKAGES.csv';orphan.parent.mkdir()
putrows(orphan,[{'task_id':'E0.01','status':'IN_PROGRESS','custom_note':'retain me'}]);digest=sha(orphan)
try:write_register(orphan,['task_id','status'],[])
except ValueError as e:rejected='Explicit migration required' in str(e)
else:rejected=False
assert_(rejected and sha(orphan)==digest,'Removed stable ID fails without overwriting original fixture')
for status in ['PASS','PASSED']:
    assert_(bool(passing_evidence_errors([{'test_id':'probe','status':status}])),'Missing evidence rejected: '+status)

live=list(KIT.glob('engineering/**/SESSION-HANDOFF.md'))+list(KIT.glob('ui/**/SESSION-HANDOFF.md'))+[KIT/n for n in ['CONTINUITY-REGISTER.md','FINDINGS-REGISTER.md','SUGGESTIONS-AND-DECISIONS.md']]
sentinel=KIT/'engineering/E00/E0.01/SESSION-HANDOFF.md'
with sentinel.open('ab') as f:f.write(b'\r\nS1B synthetic continuation; preserve these exact mixed-newline bytes.\n')
for folder in ['execution-evidence','reviews']:
    (KIT/folder/'S1B-preservation-fixture.txt').write_bytes(b'S1B synthetic preservation artifact\r\n')
extra=[KIT/'SESSION-CONTRACT.md',KIT/'REVIEW-AND-FIX-WORKFLOW.md']+[p for name in ['execution-evidence','reviews'] for p in (KIT/name).rglob('*') if p.is_file()]
kit_before=files(live+extra)
run('kit-rebuild-with-live-fixtures',[str(KIT/'authoring/build_kit.py')],KIT)
assert_(files(live+extra)==kit_before,'Kit rebuild preserves live, contracts, review and evidence bytes',{'live_files':len(live),'additional_files':len(extra)})
current_files=files([p for p in RUN.rglob('*') if p.is_file()])
mutation_diff=[{'path':name,'before_sha256':original_files.get(name),'after_sha256':current_files.get(name)} for name in sorted(set(original_files)|set(current_files)) if original_files.get(name)!=current_files.get(name)]
(OUT/'isolated-mutation-diff.json').write_text(json.dumps(mutation_diff,indent=2)+'\n',encoding='utf-8')
for name,expected in EXPECTED.items():assert_(sha(ROOT/'outputs'/name)==expected,'Original archive remains unchanged: '+name)
result={'review_id':'S1B-PKG-001','timestamp_utc':datetime.now(timezone.utc).isoformat(),'python':sys.version,'isolated_root':str(RUN),'module_hashes':module_hashes,'result':'FAIL' if errors else 'PASS','errors':errors,'checks':records,'limitations':['Synthetic evidence tests retention only, not application execution or acceptance.','Prior-release 2.0.0 comparison NOT_RUN.','No original generator, migration or test was run against S1A live files.']}
(OUT/'isolated-rebuild-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'result':result['result'],'checks':len([r for r in records if 'check' in r]),'commands':len([r for r in records if 'command' in r]),'errors':errors,'isolated_root':str(RUN)},indent=2))
raise SystemExit(bool(errors))
