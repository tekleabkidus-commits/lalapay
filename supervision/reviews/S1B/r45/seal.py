from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-045';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='61846f42b9b4bc55dd112e41edd3dffc6db35f780829c6f7ddc583283330b278';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==2373 and all(sha(Q/x['path'])==x['sha256'] and (Q/x['path']).stat().st_size==x['bytes'] for x in m['files'])
inputs=json.loads((R/'copied-inputs.json').read_text());assert len(inputs)==773 and all(sha(R/n)==pin for n,pin in inputs.items())
deps=json.loads((R/'dependency-copy.json').read_text());assert len(deps['files'])==7804 and all(sha(R/'application/vendor'/x['path'])==x['sha256'] for x in deps['files'])
commands=json.loads((R/'commands.json').read_text());assert [x['exit_code'] for x in commands]==[2,0,1,0] and all(not x['copied_application_inputs_changed'] and sha(R/'logs'/(x['label']+'.log'))==x['raw_log_sha256'] for x in commands)
findings=[{'id':'APP045-F01','priority':2,'status':'OPEN','summary':'Raw message/context delivered through standard post-format Laravel MessageLogged event on default and emergency channels.'},{'id':'APP045-F02','priority':2,'status':'OPEN','summary':'Frozen packet omits public .env.example; unchanged inventory test skips8 assertions with2 warnings and exit0.'}]
obs=json.loads((R/'independent-boundary-results.json').read_text());assert all(x['event_received_raw_marker_and_authorization'] and not x['formatted_sink_contains_marker'] for x in obs['post_format_message_logged_event'])
audit=json.loads((R/'evidence-audit.json').read_text());assert len(audit['all15_A56_prefixes_and_identical_A57'])==15 and audit['r44_scoped_acceptance_verified_once'] and audit['new045_zip_all_members_byte_compared']==2377
final=R/'final-preservation.json';assert not final.exists();final.write_text(json.dumps({'request_members_stable':2373,'copied_application_stable':773,'dependency_copy_stable':7804,'findings':findings,'B_command_exits':[2,0,1,0],'B_original_suite':'341 tests3275 assertions2warnings after retained isolated-runtime-directory correction; not clean full pass','author_failed_commands_retained':3,'r44_acceptance_verified_once':True,'no_stage_or_operational_authority':True},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'application','implementation-playbook-1.0.1','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ045 independent repair review; copied application and dependencies separately hash-bound, all raw failed and warning-bearing results retained','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T1935.json';assert sha(prev)=='af2ea55c8b17cbb03226db2843132f2fdd055fc8efe56894d44135fa796b4c3b';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r45/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-045.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'REPAIR_REQUIRED','open_current_repair_findings':findings,'r44_acceptance':'SCOPED_NO_EFFECT_PREPARATION_RECONCILED_A57','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';old=status.read_text();note=f'''# S1B review status

Current checkpoint {now.strftime('%Y-%m-%d %H:%M UTC')}: REQ045 REPAIR REQUIRED. APP045-F01/P2 raw MessageLogged diagnostics on default/emergency channels; APP045-F02/P2 omitted public .env.example makes341-test run skip8 assertions with2 warnings and exit0. Full report r45/S1B-REV-045.md. Existing044 acceptance remains bounded no-effect only, all15 exact A56/A57 reconciliation verified once.

-2373 immutable inputs/773 application and7804 dependency copies stable.75 independent HTTP status paths,11 correlation,14 retry/3version controls and stream redaction pass; two downstream event leaks reproduced in six tests675 assertions/one failure. Actual log-sink failure withholds success but escapes HTTP kernel.
- B initial missing bootstrap/cache setup failure retained separately; runtime-corrected full suite341/3275 with2warnings, not clean341/3283. Four captured commands exit2,0,1,0; no source inputs changed. Three author failures, seven code snapshots/651 reconstructed joins, nine approved sources/nine framework joins and102 locked package identities verified; missing env and two unpreserved cache inputs qualified.
- All2377 ZIP members byte-compared;280 frozen044/27 sealed r44 evidence/240 prior current-B fixture/source identities intact. No broad original/archive sweep or actual fixture material/resource/host work. Source2.1.0/approved1.0.1 active; r3 NOT_ADOPTED and E0/G004/FX/qualified/hosted gates OPEN.
- FEX01 map saved with D1 stage/security scope, D2 TenantContext-before-tenant-schema, D3 health auth/URI owner questions; FEX02/03 remain open. Application repair takes priority. Await separately frozen repair/supplement; no idle suite or acknowledgment loop.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';status.write_text(note+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-045.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e)},indent=2))
