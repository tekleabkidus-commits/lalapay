from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,platform
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for a in json.loads((R/'input-audit.json').read_text()):
 Q=Path(a['root']);assert sha(Q/'files-manifest.json')==a['manifest_sha256']
 assert all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in a['manifest']['files'])
for folder in [R,S/'r37']:
 c=json.loads((folder/'copied-inputs.json').read_text())
 for key,name in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(folder/name).as_posix():sha(p) for p in (folder/name).rglob('*') if p.is_file()}==c[key]
old=S/'r37';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(oldindex['files'])==21 and all(sha(old/f['path'])==f['sha256'] and (old/f['path']).stat().st_size==f['bytes'] for f in oldindex['files'])
assert sha(old/'S1B-REV-037.md')=='a0d59638cfc5ba886190017f9eb107cffdc5d08ea9d0bfef2443475ef679a218'
assert sha(S/'REVIEW-INDEX-20260909T0817.json')=='c356c4c934683bcded002e7ddeb9d8f2aff19400b6e794e0f5a14ce537d90de0'
commands=json.loads((R/'commands.json').read_text());assert [x['exit_code'] for x in commands]==[0,0,0,0,0,1,0,0]
assert all(sha(R/'logs'/('original-tests.log' if i==0 else Path(cmd['argv'][-1]).stem+'.log'))==cmd['raw_log_sha256'] for i,cmd in enumerate(commands))
assert json.loads((R/'copy-callback-counterexample.json').read_text())['all_workers_finished']
controls=json.loads((R/'independent-controls-results.json').read_text());assert len(controls['foreign_key_cases'])==342 and len(controls['sparse_builtin_owned_results'])==114 and len(controls['plain_wrong_field_cases'])==57
(R/'final-preservation.json').write_text(json.dumps({'base_members_stable':257,'overlay_members_stable':37,'copied_candidate_stable':43,'copied_source_stable':182,'unchanged_other_candidate':40,'r37_evidence_preserved':21,'r37_B_copies_preserved':225,'all_B_workers_finished':True,'B_commands_exit_codes':[x['exit_code'] for x in commands],'B_runtime':{'executable':sys.executable,'version':sys.version,'platform':platform.platform()},'scope':'Retains prior r35 independent protected-original/archive proof; no repeated broad sweep in this narrow review.'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}];e.write_text(json.dumps({'scope':'REQ038 narrow pure catalog repair review; copied trees separately bound; original B helper error retained','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0817.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r38/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-038.md','REVIEW-EVIDENCE-SHA256.json']],'disposition':'PASS','closed_current_repair_findings':['S1B-CAT-037-F01'],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';oldtext=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ038 PASS at r38/S1B-REV-038.md closes S1B-CAT-037-F01 within pure stable-input validation. Exact36 sparse/compact cases reject with zero equality; original bounded callback input never enters barrier, zero stack/equality, fixed rejection and completed worker. All prior findings retain scoped closures.

-26 final methods pass. Independent342 foreign keys at57 positions/9 boundaries/3 types/2 deletion histories invoke zero hooks;57 wrong builtin fields reject;114 local/ci sparse rotations preserve owned canonical metadata after input clear. No supplied-reference reads;3 executor denials. All8 actual requirements remain open.
-257base/37overlay/43copied code/182source stable;40other code unchanged. All15 original/A43 prefixes and A44 appends verified;21 r37 evidence/225 B copies preserved;4 original actual source-body joins unchanged. A's28/27 failed-before and26 final logs retained; complete initial helper differs only by counter placement. B's one executor-name helper AttributeError, exact correction and successful separate rerun are all retained.
-Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. SUP-G001–003/G004-A/B/C/FX01–13, qualified reviewer/code/runtime/run authority and incomplete E0/UI/hosted gates OPEN. No actual resource/material/storage/clock or new scratch/Linux work. No repeated full suite/protected-original/archive sweep; prior independent preservation remains bound.
-Next: separately bounded immutable follow-on selected by lead; no operational permission from this closure. One bounded peer wait, then resume on input.
-Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+oldtext.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-038.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows)},indent=2))
