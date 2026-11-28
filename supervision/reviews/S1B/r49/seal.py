from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-049'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();read=lambda p:json.loads(ex(p).read_bytes())
assert sha(Q/'files-manifest.json')=='b92f92c522a3721b829ad620d8daea7cab86a7ac2506f972abbd7c919f3054f9'
m=read(Q/'files-manifest.json');assert len(m['files'])==1920
for x in m['files']:
 for root in (Q,R/'packet'):assert sha(root/x['path'])==x['sha256'] and ex(root/x['path']).stat().st_size==x['bytes']
inputs=read(R/'copied-inputs.json');assert len(inputs)==823 and all(sha(R/'packet'/n)==h for n,h in inputs.items())
commands=read(R/'commands.json');exits=[0,0,0,1,0,0,1,1];assert [x['exit_code'] for x in commands]==exits
assert all(not x['copied_application_inputs_changed'] and sha(R/'logs'/(x['label']+'.log'))==x['raw_log_sha256'] for x in commands)
assert read(R/'ignore-bypass-results.json')['after']['status']=='COMMAND_PASSED'
assert [x['status'] for x in read(R/'git-ignore-bypass-results.json')['after']]==['COMMAND_PASSED','COMMAND_PASSED']
assert read(R/'stdin-finding-results.json')['native_safe_fields'][0]['File']==''
assert len(read(R/'independent-controls-results.json')['nested_cases'])==69
pointer=read(R/'logs/actual-scanner-controls.log');control=Path(pointer['report']).resolve().parent;assert control.is_relative_to(R/'packet/work/scans/controls')
target=R/'actual-scanner-control-evidence';assert not target.exists();target.mkdir()
excluded={'tool-home','composer-cache','npm-cache','synthetic-secret-control','synthetic-git-fixture','node_modules','vendor'}
for p in control.rglob('*'):
 if p.is_file() and not excluded.intersection(p.relative_to(control).parts):
  d=target/p.relative_to(control);d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d);assert sha(d)==sha(p)
raw_roots=[R/'ignore-bypass/synthetic-source',R/'git-ignore-bypass/synthetic-repository',R/'independent-controls/source-baseline/synthetic-secret-control',control/'synthetic-secret-control',control/'synthetic-git-fixture']
raw=[]
for root in raw_roots:
 assert root.is_relative_to(R) and root.is_dir()
 for p in sorted(root.rglob('*')):
  if p.is_file():raw.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
(R/'independent-fixture-identities.json').write_text(json.dumps({'scope':'Hash identities only; never-issued raw token fixtures/Git objects retained locally, excluded from safe report seal file list. No real credential or application Git mutation.','files':raw},indent=2)+'\n',encoding='utf-8')
findings=[{'id':'SCN049-F01','priority':2,'status':'OPEN','summary':'Target-local ignores suppress real directory/Git/stdin secret findings despite the empty ignore flag.'},{'id':'SCN049-F02','priority':2,'status':'OPEN','summary':'Valid native stdin findings are rejected as malformed while status-only Git controls falsely claim successful detection.'}]
(R/'final-preservation.json').write_text(json.dumps({'immutable049_files':1920,'copied_packet_stable':1920,'copied_application_stable':823,'B_command_exits':exits,'findings':findings,'prior_DBP047_F01':'CLOSED_SCOPED_048_RECONCILED_A61','prior_APP045_F01_F02':'CLOSED_SCOPED_046_RECONCILED_A59','scope':'REPAIR REQUIRED; no Foundation/source/qualified/stage acceptance'},indent=2)+'\n',encoding='utf-8')
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'packet','temp','cache'} and not any(p.is_relative_to(root) for root in raw_roots)]
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();e.write_text(json.dumps({'scope':'REQ049 independent source/scan/CI review; safe defect evidence and raw command failures retained. Frozen packet and synthetic raw inputs separately bound by identities.','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T2143.json';assert sha(prev)=='38f16697c07aa954d97449c5cc4a6e1e4b1882b1d1c542563aa585583a5bfbd7';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r49/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-049.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'REPAIR_REQUIRED','open_current_repair_findings':findings,'prior_DBP047_F01':'CLOSED_SCOPED_048_RECONCILED_A61','prior_APP045_F01_F02':'CLOSED_SCOPED_046_RECONCILED_A59','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';old=status.read_text();status.write_text(f'''# S1B review status

Current checkpoint {now.strftime('%Y-%m-%d %H:%M UTC')}: REQ049 REPAIR REQUIRED. SCN049-F01/P2 target-local ignore bypass confirmed with pinned Gitleaks directory, Git history and stdin diff. SCN049-F02/P2 native stdin File-empty finding rejected as malformed, while original status-only Git controls still claim PASS. Both sent A/lead; A preparing separate immutable repair, not yet reviewed. Report r49/S1B-REV-049.md SHA256 {sha(R/'S1B-REV-049.md')}.

Independent policy10/runner14 tests, copied source22/four frozen artifacts and69 nested-report cases PASS. Actual source/npm controls enforce findings; actual-Git control's reported PASS qualified byF02. Eight B captures exits{exits}; three nonzero probes demonstrate the two defects, no helper failure. No broad PHP/Foundation rerun. Original integrated373/3917 is BLOCKED with nested documentary PASS_WITH_SKIPS and exact earlier snapshot; five final Python/test/README deltas separately reviewed.

1920 frozen/copied members and823 copied app stable;1922 ZIP byte comparisons,13 author commands4 nonzeros/10682 input joins/276blobs/two helpers/174 scanner subprocess records,6 source and5 public-pin joins,102 Composer/61 npm metadata entries per install,156 frontend files and7804 current vendor identities verified. Pre-scanner race remains separately disclosed.1245 frozen048/39 B048 evidence and original ZIP preserved; all15 A60 prefixes/singleA61 verify accepted048 reconciliation once. DBP047-F01 stays CLOSED_SCOPED_048; APP045 closures unchanged.

Latest index {idx.name} SHA256 {sha(idx)}; {len(rows)}-entry safe evidence seal {sha(e)}. Synthetic raw fixture identities separately bound; no values in reports. No real credentials/database/hosted/application Git mutation or financial action. All18 PG cases NOT_RUN/BLOCKED; source2.1.0/approved1.0.1 active, r3 NOT_ADOPTED; G004 A/B/C/full E0/source/qualified/security/current artifacts/signed remote/health/deployment-N−1 gates open. One bounded peer wait only; no idle rerun or acknowledgment loop.

Earlier checkpoints (preserved):

'''+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-049.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e),'raw_fixture_identity_entries':len(raw)},indent=2))
