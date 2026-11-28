from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,platform
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-042';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='cd4e10732ddd87e820466af12240ee2b16d9302e28a50987f85480aec4060408';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==274 and all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in m['files'])
for folder in (R,S/'r41'):
 c=json.loads((folder/'copied-inputs.json').read_text())
 for key,name in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(folder/name).as_posix():sha(p) for p in (folder/name).rglob('*') if p.is_file()}==c[key]
old=json.loads((S/'r41/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(old['files'])==25 and all(sha(S/'r41'/f['path'])==f['sha256'] and (S/'r41'/f['path']).stat().st_size==f['bytes'] for f in old['files'])
commands=json.loads((R/'commands.json').read_text());assert len(commands)==5 and all(c['exit_code']==0 and sha(R/'logs'/(Path(c['argv'][-1]).stem+'.log'))==c['raw_log_sha256'] for c in commands)
phase=json.loads((R/'phase-compatibility-results.json').read_text());assert phase['status']=='CONFIRMED_FINDING_WDG042_F01' and len(phase['mismatches'])==18 and len(phase['permanent_block_reproductions'])==4
assert json.loads((R/'concurrency-input-results.json').read_text())['all_workers_finished']
audit=json.loads((R/'evidence-audit.json').read_text());assert len(audit['all15_A51_prefixes'])==15 and len(audit['four_actual_source_body_joins'])==4
extra=json.loads((R/'watchdog042-freeze-verification.json').read_text())
for row in extra['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
(R/'final-preservation.json').write_text(json.dumps({'request_members_stable':274,'copied_candidate_stable':55,'copied_source_stable':182,'prior_accepted_code_unchanged':52,'r41_evidence_preserved':25,'r41_B_copies_preserved':234,'commands_completed_exit0':5,'candidate_disposition':'REPAIR_REQUIRED_WDG042_F01','phase_oracle_mismatches_retained':18,'permanent_block_reproductions':4,'B_test_or_evidence_helper_failures':0,'all_workers_finished':True,'read_navigation_mistake':'Two guessed lifecycle filenames in one rg read corrected by inventory; recorded in evidence audit.','B_runtime':{'executable':sys.executable,'version':sys.version,'platform':platform.platform()},'scope':'No-effect watchdog core only; no old original scratch read, new scratch/writer/actual host/Linux, unchanged broad suite or broad original/archive sweep.'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ042 watchdog decision core review; confirmed defect reproduction is distinct from passing no-effect controls; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T1218.json';assert sha(prev)=='1d29e0843e2feed55d819f8d2dfb3db57aec15f168c73d446bf3d7d5153893c4';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r42/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-042.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'REPAIR_REQUIRED_PROPOSED_WATCHDOG_CONTROLLER','open_current_repair_findings':[{'id':'WDG042-F01','priority':2,'file':'candidate-fixture/watchdog_controller.py','line':101,'title':'Accept actual TLS_VERIFIED observation phase','status':'OPEN'}],'source_adoption':'NOT_GRANTED','actual_independent_host_deadline_enforcement':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';earlier=status.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ042 REPAIR REQUIRED at r42/S1B-REV-042.md: one P2 WDG042-F01 OPEN. Missing TLS_VERIFIED in observation whitelist rejects a valid source lifecycle phase, permanently blocking later failure-revocation decisions. No author-code repair by B.

- All34 original methods pass but omit that phase. B198 source-phase/health/deadline cases retain18 mismatches (all TLS_VERIFIED) and4 explicit irreversible-block transitions. Probe exit0 means defect reproduced, not candidate PASS. A confirms in supplemental triage;042 stays fixed.
- Passing independent no-effect controls:66 action exception cuts,66 observer exception cuts,729 complete health combinations,154 clock boundaries,8192 family presence/absence subsets;33 swallowed reentries and9 queued cases finish81 threads.272 foreign-key/138 foreign-scalar controls reject without hooks. Reports never verify actions or establish actual host enforcement.
- Two A logs28/34 pass; initial/final code identical, old28 ASTs unchanged, six-test diff verified. No A/B test/evidence-helper failures; reported transport failure and one read-navigation mistake separately retained.274 inputs/55code/182source stable,52 prior code unchanged;25 r41 evidence/234 B copies intact; all15 exact041/A51 prefixes and full A51/A52 appends read/verified. Four owner-body joins/pins and source phase/cleanup mapping checked.
- No old original scratch read, new scratch/writer, actual process/signal/resource/Linux/runtime action, broad suite/original/archive sweep or archive rebuild. Prior r41/A51 scratch proof and B r35 broad proof retained.
- Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. WDG042-F01, SUP-G001–003/G004-A/B/C/FX01–13 and qualified/storage/history/tip/crash/recovery/watchdog/resource/E0/UI/hosted gates OPEN.
- Next: A reconciliation, then lead-selected separately frozen repair checkpoint. Keep042 and all historical evidence immutable; no further acknowledgment loop.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';status.write_text(top+earlier.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-042.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e)},indent=2))
