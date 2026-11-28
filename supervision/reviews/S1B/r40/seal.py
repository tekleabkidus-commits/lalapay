from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,platform
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-040';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='856ae25889f61977c391d920ac1eeb3a9d3f1e914a91b07058538b375cacf1d9';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==313 and all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in m['files'])
for folder in (R,S/'r39'):
 c=json.loads((folder/'copied-inputs.json').read_text())
 for key,name in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(folder/name).as_posix():sha(p) for p in (folder/name).rglob('*') if p.is_file()}==c[key]
previous=S/'r39';old=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(old['files'])==30 and all(sha(previous/f['path'])==f['sha256'] and (previous/f['path']).stat().st_size==f['bytes'] for f in old['files'])
commands=json.loads((R/'commands.json').read_text());assert len(commands)==5 and all(c['exit_code']==0 and sha(R/'logs'/(Path(c['argv'][-1]).stem+'.log'))==c['raw_log_sha256'] for c in commands)
audit=json.loads((R/'evidence-audit.json').read_text());assert len(audit['original_and_frozen_A_scratch_files'])==42
for row in audit['original_and_frozen_A_scratch_files']:assert sha(P/row['original_path'])==row['sha256'] and (P/row['original_path']).stat().st_size==row['bytes']
supplement=json.loads((R/'transaction040-freeze-verification.json').read_text());assert supplement['manifest_sha256']==pin and supplement['frozen_and_current_members_verified']==313 and supplement['command_logs_and_input_identities_verified']==3 and supplement['public_scratch_files_verified']==42
for row in supplement['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
assert json.loads((R/'concurrency-and-identity-results.json').read_text())['all_workers_finished']
(R/'final-preservation.json').write_text(json.dumps({'request_members_stable':313,'copied_candidate_stable':49,'copied_source_stable':182,'prior_accepted_code_unchanged':46,'r39_evidence_preserved':30,'r39_B_copies_preserved':228,'original_A_scratch_files_preserved':42,'post_freeze_15_handoff_hashes_verified':True,'B_commands_successful':5,'B_helper_failures':0,'all_workers_finished':True,'B_runtime':{'executable':sys.executable,'version':sys.version,'platform':platform.platform()},'scope':'Simulated descriptor review and read-only existing A Windows public artifact verification; no new scratch/actual Linux or broad original/archive sweep.'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}];e.write_text(json.dumps({'scope':'REQ040 proposed physical adapter review; actual/simulated distinctions retained and copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0916.json';assert sha(prev)=='77d3831abfffd3057537281197546af6ef9475bd0dd3033bf70b7925926ecedb';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r40/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-040.md','REVIEW-EVIDENCE-SHA256.json']],'disposition':'PASS_PROPOSED_PHYSICAL_ADAPTER_PREPARATION_ONLY','open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','actual_Linux_or_crash_qualification':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';oldtext=status.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ040 PASS within proposed physical-adapter preparation at r40/S1B-REV-040.md. No new actionable finding; earlier scoped closures retained. No actual Linux/durability/crash/independent-tip/source/qualified/stage authority.

-19 original methods pass, including Windows guard denial before open. B120 own-file filesystem/device cases(12 eligible/108 deny before target lock),42 created-custody cases,24 same-length tamper cases,124 first/last metadata-probe cuts across31 labels,132 malformed records and54 all-nine-handle close cuts pass. Known handles attempted once; before-close uncertainty retained, no descriptor retry.
-12 queued failure cases finish108 workers;36 swallowed reentries preserve correct physical-versus-owner ack facts and defer close.105 root/six-file identity input cases reject with zero hooks. All workers finish.
-42 actual original A Windows scratch files and frozen copies match sizes/hashes/live recorded identities; exact public records/links/7-byte partial prefix reconstruct. Seven cases retain actual file-fsync versus explicitly simulated directory-sync and process-local locks. No new B scratch or actual Linux I/O. Three A logs/inputs16simulated,7scratch,19simulated pass; initial/final production identical,16 original methods unchanged; diff reconstructed. No B helper failure/correction.
-313input/49code/182source stable;46 prior code unchanged;30 r39 evidence/228 B copies intact;15 exact original/A47 prefixes+A48 appends verified. Four actual owner-body joins/pins unchanged; author original/archive claim inspected, earlier B r35 proof retained without broad sweep.
-Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. SUP-G001–003/G004-A/B/C/FX01–13 and actual qualified run/storage/global history/tip/crash/recovery/watchdog/resource/E0/UI/hosted gates OPEN. No private material/actual fixture/resource/runtime action, archive or unchanged broad suite.
-Next: separately bounded immutable checkpoint selected by lead. One bounded peer wait, then resume on input; this pass grants no operational or actual qualification authority.
-Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';status.write_text(top+oldtext.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-040.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows)},indent=2))
