from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,platform
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-039';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='b67503cbb43b09fe316b9e40a726e2413515f225644ad8010c626e12a0c7c7f1';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==274 and all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in m['files'])
for folder in (R,S/'r38'):
 c=json.loads((folder/'copied-inputs.json').read_text())
 for key,name in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(folder/name).as_posix():sha(p) for p in (folder/name).rglob('*') if p.is_file()}==c[key]
previous=S/'r38';old=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(old['files'])==52 and all(sha(previous/f['path'])==f['sha256'] and (previous/f['path']).stat().st_size==f['bytes'] for f in old['files'])
commands=json.loads((R/'commands.json').read_text());assert len(commands)==5 and all(c['exit_code']==0 and sha(R/'logs'/(Path(c['argv'][-1]).stem+'.log'))==c['raw_log_sha256'] for c in commands)
assert json.loads((R/'concurrency-controls-results.json').read_text())['all_workers_finished']
(R/'final-preservation.json').write_text(json.dumps({'request_members_stable':274,'copied_candidate_stable':46,'copied_source_stable':182,'prior_accepted_code_unchanged':43,'r38_evidence_preserved':52,'r38_B_copies_preserved':225,'B_commands_successful':5,'B_helper_failures':0,'all_workers_finished':True,'B_runtime':{'executable':sys.executable,'version':sys.version,'platform':platform.platform()},'scope':'Public owned-memory review; no repeated broad protected-original/archive sweep. Original r35 independent preservation proof retained.'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}];e.write_text(json.dumps({'scope':'REQ039 proposed public transaction coordinator review; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0830.json';assert sha(prev)=='bb2fd48f1b3536370c25b0863b5fb4d9654e0def863eef0a542358c4bf3e07dd';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r39/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-039.md','REVIEW-EVIDENCE-SHA256.json']],'disposition':'PASS_PROPOSED_PUBLIC_MEMORY_PREPARATION_ONLY','open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';oldtext=status.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ039 PASS within proposed public/memory-backed transaction preparation at r39/S1B-REV-039.md. No new actionable finding; earlier findings retain scoped closures. No source/operational/durable transaction/qualified/stage authority.

-24 original methods pass. B separate memory adapter passes144 write/ack cuts,80 clock cuts, two64-operation/256-record chains and65th-operation denial.12 queued failures complete108 workers without new IDs/writes;12 swallowed post-record and9 construction reentries fail conservatively with deferred close. All workers finish.
-224 foreign-key cases/28 wrong builtin fields/120 ack-field controls pass with zero hooks; both planes13-family sparse positives retain owned data at all5 boundaries.6 receipt-loss/replay controls preserve original facts; unobservable post-return loss explicit. No reference reads;3 effect denials.
-274input/46code/182source stable;43 prior code unchanged;52 r38 evidence/225 B copies preserved.15 exact original/A45 prefixes and A46 histories verified. Four actual owner-body joins/contract pins and13 family labels match. Five raw logs and complete inputs retain27 helper errors,10pass,22pass,4 real interruption failures,24finalpass; both diffs reconstructed and earlier methods unchanged. Candidate-input provenance is separately bound from the wrapper's application snapshot. No B helper failure/correction.
-Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. SUP-G001–003/G004-A/B/C/FX01–13 and all actual qualified review/run/durable storage/independent tip/recovery/watchdog/resource/E0/UI/hosted gates OPEN. No actual fixture/storage/clock/Linux/private material/runtime or new scratch. No archive/full-suite/protected-original sweep; prior B preservation retained.
-Next: separately bounded immutable integration/preparation checkpoint selected by lead. One bounded peer wait, then resume on input; no operational authority from this pass.
-Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';status.write_text(top+oldtext.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-039.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows)},indent=2))
