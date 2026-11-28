from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,platform
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-041';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='546fd4126caff7c2fb0b8211e82d3aace68ca24f86c1973a59e6467a0a80acad';assert sha(Q/'files-manifest.json')==pin
manifest=json.loads((Q/'files-manifest.json').read_text());assert len(manifest['files'])==318 and all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in manifest['files'])
for folder in (R,S/'r40'):
 copies=json.loads((folder/'copied-inputs.json').read_text())
 for key,name in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(folder/name).as_posix():sha(p) for p in (folder/name).rglob('*') if p.is_file()}==copies[key]
old=json.loads((S/'r40/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(old['files'])==28 and all(sha(S/'r40'/f['path'])==f['sha256'] and (S/'r40'/f['path']).stat().st_size==f['bytes'] for f in old['files'])
commands=json.loads((R/'commands.json').read_text());assert len(commands)==4 and all(c['exit_code']==0 and sha(R/'logs'/(Path(c['argv'][-1]).stem+'.log'))==c['raw_log_sha256'] for c in commands)
audit=json.loads((R/'evidence-audit.json').read_text());assert len(audit['original_scratch_files_preserved'])==42
for row in audit['original_scratch_files_preserved']:
 p=P/row['path'];st=p.stat();assert sha(p)==row['sha256'] and (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)==(row['device'],row['inode'],row['bytes'],row['mtime_ns'])
scratch='work/transaction040/public-scratch-20260909T093244264014Z/RESULTS.json';assert sha(P/scratch)==audit['scratch_results_sha256']
assert json.loads((R/'independent-decoder-results.json').read_text())['status']==json.loads((R/'independent-input-results.json').read_text())['status']=='PASS'
(R/'final-preservation.json').write_text(json.dumps({'request_members_stable':318,'copied_candidate_stable':52,'copied_source_stable':182,'prior_accepted_code_unchanged':49,'r40_evidence_preserved':28,'r40_B_copies_preserved':231,'original_A_scratch_files_preserved_with_stat_identities':42,'original_A_scratch_results_preserved':True,'B_commands_successful':4,'B_test_or_evidence_helper_failures':0,'read_navigation_mistake':'One nonexistent filename corrected by rg; recorded in evidence audit.','B_runtime':{'executable':sys.executable,'version':sys.version,'platform':platform.platform()},'scope':'Pure decoder and read-only existing A Windows public artifacts; no new scratch/writer/actual Linux or broad original/archive sweep.'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ041 pure retained decoder review; copied trees separately bound; actual versus simulated distinctions retained','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T1133.json';assert sha(prev)=='6420db3e63fc78f75d3f665380ced323cf45142b060fff07da3cc32fbba091b4';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r41/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-041.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'PASS_PROPOSED_RETAINED_DECODER_PREPARATION_ONLY','open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','actual_Linux_or_crash_qualification':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';earlier=status.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ041 PASS within proposed retained decoder/assessment preparation at r41/S1B-REV-041.md. No new actionable finding; earlier scoped closures retained. No source, qualified-run, actual Linux/durability/crash, independent-tip or stage authority.

- All20 original methods pass. Independent checks pass25,605 every-byte prefixes,512 stream-cut combinations,24 setup combinations,48 acknowledgment separations,12 conflicting-expectation permutations,96 malformed inputs and72 line-bound edges. Every result remains pending/unverified/no authority, with coherent rollback/directory replacement undetectable and zero decoder opens.
- Input controls pass192 foreign-key cases across24 map positions plus190 container/scalar/bool/byte/bound cases, zero hooks/decoder entries. Sparse positive and owned-output controls pass; all3 executor calls deny.
- All42 original040 Windows public files and seven assessment hashes match frozen/author evidence with device/inode/size/mtime preserved. No new scratch/writer or actual Linux. Three A logs16/20/7 pass, production unchanged and exact four-test expansion verified. No A/B test or evidence helper failures; one read-navigation filename typo corrected and recorded.
- Actual035 registry and037 catalog schemas confirm missing fields prevent a complete bridge; no invented IDs/observations. Four owner-body joins/pins unchanged.318 immutable inputs/52code/182source stable,49 prior code unchanged,28 sealed r40 evidence/231 B copies preserved, all15 exact040/A49 prefixes+A49/A50 appends verified. No broad original/archive sweep; earlier B r35 proof retained.
- Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. SUP-G001–003/G004-A/B/C/FX01–13 and qualified/storage/global-history/tip/crash/recovery/watchdog/resource/E0/UI/hosted gates OPEN. No private material, actual fixture/resource/runtime action or archive rebuild.
- Next: A reconciliation of scoped review, then separately bounded immutable checkpoint selected by lead. One bounded peer wait; resume on input, without an acknowledgment loop.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';status.write_text(top+earlier.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-041.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e)},indent=2))
