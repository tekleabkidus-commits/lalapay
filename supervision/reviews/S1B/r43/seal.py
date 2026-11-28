from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,platform
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-043';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='c8418fed0ad43a18880dfa3750acf24e7fa6bdf52c1390ca530904cd47cc7ca1';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==284 and all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in m['files'])
for folder in (R,S/'r42'):
 c=json.loads((folder/'copied-inputs.json').read_text())
 for key,name in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(folder/name).as_posix():sha(p) for p in (folder/name).rglob('*') if p.is_file()}==c[key]
old=json.loads((S/'r42/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(old['files'])==29 and all(sha(S/'r42'/f['path'])==f['sha256'] and (S/'r42'/f['path']).stat().st_size==f['bytes'] for f in old['files'])
commands=json.loads((R/'commands.json').read_text());assert len(commands)==3 and all(c['exit_code']==0 and sha(R/'logs'/(Path(c['argv'][-1]).stem+'.log'))==c['raw_log_sha256'] for c in commands)
retest=json.loads((R/'phase-retest-results.json').read_text());assert retest['status']=='PASS_WDG042_F01_INDEPENDENT_RETEST' and retest['old_mismatches_resolved']==18 and len(retest['exact_original_transition_results'])==4 and len(retest['all198_original_phase_cases'])==198
for path,pin42 in retest['original_B_evidence_preserved'].items():assert sha(S/'r42'/path)==pin42
audit=json.loads((R/'evidence-audit.json').read_text());assert len(audit['all15_A53_prefixes'])==15 and len(audit['five_actual_source_body_joins'])==5 and audit['frozen042_members_preserved']==274
extra=json.loads((R/'watchdog043-freeze-verification.json').read_text())
for row in extra['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
(R/'final-preservation.json').write_text(json.dumps({'request_members_stable':284,'copied_candidate_stable':55,'copied_source_stable':182,'other_code_unchanged':52,'r42_evidence_preserved':29,'r42_B_copies_preserved':237,'commands_completed_exit0':3,'candidate_disposition':'PASS_BOUNDED_PHASE_REPAIR','finding':'WDG042-F01_CLOSED','original_phase_cases_matching':198,'original_mismatches_resolved':18,'original_permanent_blocks_resolved':4,'B_test_or_evidence_helper_failures':0,'B_runtime':{'executable':sys.executable,'version':sys.version,'platform':platform.platform()},'scope':'No-effect phase repair only; no old original scratch read/new scratch/writer/actual host/resource/runtime, unchanged broad suite or original/archive sweep.'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ043 bounded watchdog phase repair review; original r42 failures preserved separately, copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T1823.json';assert sha(prev)=='22d45f9806d99aaffcff213af20daccf5ae3b98fd62fd610bb099274eedcc737';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r43/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-043.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'PASS_BOUNDED_WATCHDOG_PHASE_REPAIR','open_current_repair_findings':[],'closed_findings':[{'id':'WDG042-F01','status':'CLOSED','scope':'Original198 phase cases and4 permanent-block counterexamples independently retested; actual watchdog qualification not granted'}],'source_adoption':'NOT_GRANTED','actual_independent_host_deadline_enforcement':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';earlier=status.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ043 PASS within bounded phase compatibility repair at r43/S1B-REV-043.md. WDG042-F01 CLOSED by independent retest; no new actionable finding. Earlier scoped closures retained. No operational watchdog/source/qualified/stage acceptance.

- Production change exactly TLS_VERIFIED tuple entry.55 candidate/182 source copied;52 other code/182 source unchanged. Existing34 ASTs intact, three source-derived methods added; all37 focused methods PASS.
- B original198 phase cases now match, all18 former mismatches/four exact permanent-block counterexamples resolve. Adjacent68 health/clock/deadline takeovers,2 no-admin-expansion,22 invalid-phase/no-reset,54 action uncertainty,6 swallowed reentry and8 original-binding cases pass. Original run/history/pending/no-authority retained; zero guarded step opens.
- Author unchanged042 reproduction retains18/198 failures/four identical snapshot hashes; final37 PASS separately identified. All3 exact diffs/log/input associations verify, five actual owner-body joins/source-protocol-registry-repaired phases agree. No A/B test or evidence-helper failures; earlier transport/navigation/FIFO/helper qualifications retained.
-284 immutable inputs stable;274 frozen042,29 sealed r42 evidence and237 B original copies preserved; all15 exact042/A53 prefixes and full A53/A54 appends read/verified. No old original scratch read/new scratch/writer/actual host-resource action, broad suite/original/archive sweep or archive rebuild; earlier preservation proof retained.
- Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. SUP-G001–003/G004-A/B/C/FX01–13 and qualified/storage/history/tip/recovery/watchdog/resource/E0/UI/hosted gates OPEN. Synchronous callback limits and eight missing integrations unchanged.
- Next: A scoped-closure reconciliation, then lead-selected separately bounded checkpoint. One bounded peer wait; no acknowledgment loop or idle retests.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';status.write_text(top+earlier.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-043.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e)},indent=2))
