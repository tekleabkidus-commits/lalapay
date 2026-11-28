"""Preserve both findings, all predecessor evidence and exact repair inputs before the new append."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
from capture import ROOT,BASE,snapshot
def read(p):return (Path('\\\\?\\'+str(p.resolve())) if os.name=='nt' else p).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(name,value):
    path=BASE/name;assert not path.exists();path.write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
old=ROOT/'supervision/requests/S1A/S1A-REQ-049';raw=read(old/'files-manifest.json')
assert sha(raw)=='b92f92c522a3721b829ad620d8daea7cab86a7ac2506f972abbd7c919f3054f9';manifest=json.loads(raw)
for row in manifest['files']:
    data=read(old/row['path']);assert len(data)==row['bytes'] and sha(data)==row['sha256'],row['path']
archive=ROOT/'outputs/LalaPay-E0-Blocking-Scans-CI-Checkpoint-049.zip'
assert sha(read(archive))=='6962e1475b3e3c9192b52a695cf972f45217453105fcfa6f1732b1c6d55ee8dd'
review=ROOT/'supervision/reviews/S1B/r49';seal=read(review/'REVIEW-EVIDENCE-SHA256.json')
assert sha(seal)=='930773c9859013e053ada907402517b93ffd5ae5c780e6242693a2640c26de85'
assert sha(read(review/'S1B-REV-049.md'))=='8239fe3d8287a043982c70c8d9f571ef36b5636006b3919cb867d5dea86cc8b4'
sealed=json.loads(seal)['files'];assert len(sealed)==354
for row in sealed:
    data=read(review/row['path']);assert len(data)==row['bytes'] and sha(data)==row['sha256'],row['path']
assert sha(read(ROOT/'supervision/reviews/S1B/REVIEW-INDEX-20260910T1527.json'))=='05dd02391f20326809c90b0dce6af2dbba7e4a532fcb9cc1dbe514a1dd6a1df7'
live=json.loads(read(old/'work/scans/CONTINUITY.json'))['live'];assert len(live)==15
for row in live:
    content=read(ROOT/row['path']);assert len(content)==row['after_bytes'] and sha(content)==row['after_sha256']
current=snapshot();old_app={r['path']:r for r in manifest['files'] if r['path'].startswith('application/')};new_app={r['path']:r for r in current}
delta=[{'path':p,'before':old_app.get(p),'after':new_app.get(p)} for p in sorted(old_app.keys()|new_app.keys()) if old_app.get(p)!=new_app.get(p)]
assert len(current)==823 and {r['path'] for r in delta}=={'application/tooling/security/'+name for name in ('scan_gates.py','scan_policy.py','test_scan_policy.py','README.md')}
blobs={p.name:sha(read(p)) for p in (BASE/'blobs').iterdir()};assert all(k==v for k,v in blobs.items())
runs=[];joins=0
for directory in sorted((BASE/'runs').iterdir()):
    report=json.loads(read(directory/'command.json'));content=read(directory/'inputs.json');inputs=json.loads(content)
    assert sha(content)==report['inputs_sha256'] and len(inputs)==report['input_count'] and report['inputs_unchanged']
    for row in inputs+report.get('extra_inputs',[]):
        assert row['sha256'] in blobs and (BASE/'blobs'/row['sha256']).stat().st_size==row['bytes']
    joins+=len(inputs)
    assert sha(read(directory/'command.log'))==report['log_sha256']
    runs.append({'path':directory.relative_to(ROOT).as_posix(),'exit_code':report['exit_code'],'argv':report['argv'],'input_count':len(inputs),
                 'log_sha256':report['log_sha256'],'matches_final':inputs==current})
assert sum(r['exit_code']!=0 for r in runs)==2
first=json.loads(read(BASE/'runs/20260910T151801-reproduce-scn049-f01-243c95/inputs.json'))
assert {r['path']:r for r in first}==old_app
before=json.loads(read(BASE/'before/ignore-bypass-results.json'));after=json.loads(read(BASE/'after/ignore-bypass-results.json'))
assert before['after']['status']=='COMMAND_PASSED' and after['after']['status']=='FAIL' and after['after']['ignore_policy_failed']
assert before['source_sha256']==after['source_sha256']
stdin_before=json.loads(read(BASE/'stdin-controls/before/result.json'));stdin_after=json.loads(read(BASE/'stdin-controls/after/result.json'))
assert stdin_before['native_exit']==stdin_after['native_exit']==20 and not stdin_before['interpreted'].get('finding_count')
assert stdin_after['interpreted']['finding_count']==1 and stdin_after['interpreted']['findings'][0]['stream_sha256']==stdin_after['stdin_sha256']
git_first=BASE/'git-controls/20260910T152207-244371/result.json';git_final=BASE/'git-controls/20260910T152746-625a1e/result.json'
early=json.loads(read(git_first));final=json.loads(read(git_final))
assert early['status']=='PASS' and any(r.get('error_type')=='InvalidReport' for r in early['actual_negative'])
assert final['status']=='PASS' and all(r['scanner_exit_code']==20 and r['finding_count']>0 for r in final['actual_negative'])
lane_root=ROOT/'evidence/e0/scan-ignore-repair/20260910T152755-0102d6';lane=json.loads(read(lane_root/'repair-run.json'))
assert lane['status']=='PASS' and lane['actual_secret_lane']['status']=='BLOCKED' and lane['synthetic_aggregate_with_actual_ignore_denial']=='FAIL'
source_report=lane_root/lane['actual_secret_lane']['scan_report']
for row in json.loads(read(source_report.parent/'secret-inputs.json'))['files']:assert sha(read(ROOT/row['path']))==row['sha256']
sources=json.loads(read(old/'work/scans/FINAL-SOURCE-IDENTITIES.json'))['sources']
for row in sources:assert sha(read(ROOT/row['path']))==row['sha256']
selected=set();excluded={'synthetic-source','synthetic-repository','synthetic-secret-control','tool-home','__pycache__','.git'};raw_inputs=[]
for base in (BASE,ROOT/'evidence/e0/scan-ignore-repair'):
    for directory,children,files in os.walk(base):
        for name in list(children):
            if name in excluded:
                path=Path(directory)/name
                for item in sorted(path.rglob('*')):
                    if item.is_file():raw_inputs.append({'path':item.relative_to(ROOT).as_posix(),'bytes':item.stat().st_size,'sha256':sha(read(item))})
        children[:]=[name for name in children if name not in excluded]
        for name in files:
            if name.endswith('.pyc'):continue
            selected.add((Path(directory)/name).relative_to(ROOT).as_posix())
put('APPLICATION-DELTA.json',{'before':len(old_app),'after':len(current),'files':delta})
put('COMMANDS.json',{'commands':runs,'nonzero_commands_retained':2,'application_input_joins':joins})
put('SOURCE-IDENTITIES.json',{'source_release':'2.1.0','sources':sources,'upstream':'upstream/PROVENANCE.json'})
put('EVIDENCE-SELECTION.json',{'files':sorted(selected),'excluded_raw_input_directories':sorted(excluded),'raw_inputs_bound_not_exported':raw_inputs})
put('PROOF-DISPOSITIONS.json',{'open_findings':['SCN049-F01','SCN049-F02'],
 'initial_f01_git_control':{'path':git_first.relative_to(ROOT).as_posix(),'recorded_status':'PASS','detection_proof':'NOT_ESTABLISHED_FOR_STDIN; retained F02 parser failure was accepted by status-only assertion',
                         'native_ignore_suppression_and_repaired_root_denial':'Established separately by actual raw-native commands/safe output and repaired policy rows'},
 'final_git_control':{'path':git_final.relative_to(ROOT).as_posix(),'detection_proof':'ACTUAL_NATIVE_EXIT20_AND_EXPECTED_FINDINGS_FOR_HISTORY_AND_STDIN; stream identity retained'},
 'original049_control':'Original recorded PASS remains frozen; B049 F02 disqualifies its stdin detection-proof claim',
 'full_php_dependency_foundation_suites':'NOT_RERUN_FOR_THIS_PYTHON_ONLY_REPAIR; original049 timestamps/inputs remain authoritative'})
put('AUDIT.json',{'status':'PASS','at_utc':datetime.now(timezone.utc).isoformat(),'frozen049_verified':len(manifest['files']),'sealed_b49_entries':len(sealed),'a61_live_preconditions':len(live),
 'application_inputs':len(current),'delta_paths':len(delta),'commands':len(runs),'nonzero_commands':2,'run_input_blobs_before_freeze':len(blobs),'source_joins':len(sources),
 'final_actual_secret_lane':'BLOCKED','scope':'Author repair/evidence validation only; both SCN049 findings remain OPEN pending independent retest.'})
print(json.dumps({'status':'PASS','app':len(current),'delta':len(delta),'runs':len(runs),'joins':joins,'run_blobs':len(blobs),'safe_selected':len(selected),'raw_input_identities':len(raw_inputs)}))
