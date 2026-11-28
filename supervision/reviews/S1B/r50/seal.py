from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-050'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();read=lambda p:json.loads(ex(p).read_bytes())
assert sha(Q/'files-manifest.json')=='39d0540887ef5943ee1f5df05d7bb85b2bb15183797019ff073048e3862db7aa';m=read(Q/'files-manifest.json');assert len(m['files'])==2020
for x in m['files']:
 for root in (Q,R/'packet'):assert sha(root/x['path'])==x['sha256'] and ex(root/x['path']).stat().st_size==x['bytes']
inputs=read(R/'copied-inputs.json');assert len(inputs)==823 and all(sha(R/'packet'/n)==h for n,h in inputs.items())
commands=read(R/'commands.json');exits=[0]*6;assert [x['exit_code'] for x in commands]==exits
assert all(not x['copied_application_inputs_changed'] and sha(R/'logs'/(x['label']+'.log'))==x['raw_log_sha256'] for x in commands)
for name,folder in [('ignore-bypass-results.json','ignore-bypass/synthetic-source'),('git-ignore-bypass-results.json','git-ignore-bypass/synthetic-repository')]:
 result=read(R/name);assert sha(R/folder/'synthetic.txt')==result['source_sha256'] and sha(R/folder/'.gitleaksignore')==result['ignore_sha256']
assert read(R/'repair-boundaries-results.json')['checks']==28
pointer=read(R/'logs/fixed-secret-lane.log');lane_root=Path(pointer['report']).resolve().parent;assert lane_root.is_relative_to(R/'packet/evidence/e0/scan-ignore-repair')
target=R/'fixed-secret-lane-evidence';assert not target.exists();target.mkdir();excluded={'tool-home','synthetic-secret-control','__pycache__'}
for p in lane_root.rglob('*'):
 if p.is_file() and not excluded.intersection(p.relative_to(lane_root).parts):
  d=target/p.relative_to(lane_root);d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d);assert sha(d)==sha(p)
raw_roots=[R/'ignore-bypass/synthetic-source',R/'git-ignore-bypass/synthetic-repository']+list(lane_root.rglob('synthetic-secret-control'))
raw=[]
for root in raw_roots:
 assert root.is_relative_to(R) and root.is_dir()
 for p in sorted(root.rglob('*')):
  if p.is_file():raw.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
(R/'independent-fixture-identities.json').write_text(json.dumps({'scope':'Hash identities only; raw never-issued fixtures/Git objects retained locally and excluded from safe report file list.','files':raw},indent=2)+'\n',encoding='utf-8')
findings=[{'id':n,'priority':2,'status':'INDEPENDENT_RETEST_PASS_PENDING_LEAD_VERIFICATION','recommendation':'CLOSE_SCOPED_050_AFTER_REQUIRED_LEAD_VERIFICATION'} for n in ('SCN049-F01','SCN049-F02')]
(R/'final-preservation.json').write_text(json.dumps({'immutable050_files':2020,'copied_packet_stable':2020,'copied_application_stable':823,'B_command_exits':exits,'repair_findings':findings,'new_actionable_findings':[],'scope':'PASS scoped independent retest; recorded lead verification remains required before closure.'},indent=2)+'\n',encoding='utf-8')
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'packet','temp','cache'} and not any(p.is_relative_to(root) for root in raw_roots)]
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();e.write_text(json.dumps({'scope':'REQ050 independent scoped repair PASS; lead verification required before closure. Frozen packet/raw synthetic inputs separately bound.','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260910T1527.json';assert sha(prev)=='05dd02391f20326809c90b0dce6af2dbba7e4a532fcb9cc1dbe514a1dd6a1df7';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r50/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-050.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'PASS_SCOPED_RETEST_PENDING_LEAD_VERIFICATION','repair_findings':findings,'new_actionable_findings':[],'prior_DBP047_F01':'CLOSED_SCOPED_048_RECONCILED_A61','prior_APP045_F01_F02':'CLOSED_SCOPED_046_RECONCILED_A59','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';old=status.read_text();status.write_text(f'''# S1B review status

Current checkpoint {now.strftime('%Y-%m-%d %H:%M UTC')}: REQ050 PASS within scoped independent repair retest. SCN049-F01/F02 independently pass; recommend CLOSED_SCOPED_050 after lead verification required by the recorded049 disposition. No new actionable finding and no further source repair requested by B. Report r50/S1B-REV-050.md SHA256 {sha(R/'S1B-REV-050.md')}.

Original unchanged B049 directory/Git probes PASS;14 policy tests and28 additional boundaries including3 actual streams PASS; fixed real secret lane remains BLOCKED/child2 with22 source/four frozen artifacts and enhanced controls passing. Other aggregate peers explicitly synthetic. Six B captures all0,823 copied app inputs stable, no B failures. No PHP/dependency/advisory/migration/full Foundation rerun.

2020 frozen/copied files and2022 ZIP members verified;12 author captures/two preserved failures/9876input joins/275blobs/one helper;6 approved sources/3 upstream source-license identities/156frontend files.1920 frozen049/354B049 entries/originalZIP and65 prior B+70author raw synthetic identities preserved. All15 A61 prefixes/singleA62 reconcile049 finding/lead disposition once. First F01-phase Git PASS remains disqualified for stdin detection proof; final helper requires real native exit20/findings.

Latest index {idx.name} SHA256 {sha(idx)}; {len(rows)}-entry safe evidence seal {sha(e)}. Accepted048/DBP047-F01 and earlier APP045 closures unchanged. No real credential/database/application Git/financial/provider/worker/hosted operation. Source2.1.0/approved1.0.1 active, r3 NOT_ADOPTED; PG18/G004 A/B/C/full E0/source/qualified/security/artifact/remote/health/deployment-N−1 gates remain open. Submit exact report/seal to lead and A; one bounded peer wait only, no acknowledgment loop or idle suite.

Earlier checkpoints (preserved):

'''+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-050.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e),'raw_fixture_identity_entries':len(raw)},indent=2))
