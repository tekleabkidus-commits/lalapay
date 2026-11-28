from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,difflib,shutil,zipfile
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-050';O=Q.parent/'S1A-REQ-049';W=Q/'work/scan-ignore-repair'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();read=lambda p:json.loads(ex(p).read_bytes())
final=read(R/'copied-inputs.json');rows=read(W/'COMMANDS.json')['commands'];blobs={p.name:p for p in (W/'blobs').iterdir() if p.is_file()};assert len(blobs)==275
for pin,p in blobs.items():assert sha(p)==pin
cases=[];used=set();total=0;helpers={};allowed={x['path'] for x in read(R/'application-delta.json')}
for row in rows:
 d=Q/row['path'];m=read(d/'command.json');inputs=read(d/'inputs.json');raw=(d/'command.log').read_bytes()
 assert sha(d/'inputs.json')==m['inputs_sha256'] and len(inputs)==m['input_count']==row['input_count']==823 and m['inputs_unchanged']
 assert sha(d/'command.log')==m['log_sha256']==row['log_sha256'] and m['exit_code']==row['exit_code'] and m['argv']==row['argv'] and m['hash_basis']=='raw subprocess bytes'
 for x in inputs+m.get('extra_inputs',[]):assert sha(blobs[x['sha256']])==x['sha256'] and blobs[x['sha256']].stat().st_size==x['bytes']
 used.update(x['sha256'] for x in inputs+m.get('extra_inputs',[]));actual={x['path']:x['sha256'] for x in inputs}
 assert (actual==final)==row['matches_final'] and [n for n in actual if Path(n).name.startswith('.env')]==['application/.env.example']
 h=sha(d/'capture.py');helpers[h]=(d/'capture.py').read_text();changes=sorted(n for n in actual.keys()|final.keys() if actual.get(n)!=final.get(n));assert set(changes)<=allowed
 cases.append({'run':d.name,'exit_code':m['exit_code'],'input_count':len(inputs),'different_from_final':changes,'final_input_identity':actual==final,'helper_sha256':h,'extra_inputs':m.get('extra_inputs',[]),'raw_log_sha256':sha(d/'command.log'),'log_tail':raw.decode('utf-8',errors='replace')[-1500:]});total+=len(inputs)
assert len(cases)==12 and sum(x['exit_code']!=0 for x in cases)==2 and len(used)==260 and total==9876
for h,content in helpers.items():(R/'reviewed-diffs'/('capture-'+h+'.py')).write_text(content,encoding='utf-8')
old=read(O/'files-manifest.json');assert len(old['files'])==1920
for x in old['files']:assert sha(O/x['path'])==x['sha256'] and ex(O/x['path']).stat().st_size==x['bytes']
old_app={x['path']:x for x in old['files'] if x['path'].startswith('application/')}
assert {x['path']:x for x in read(Q/rows[0]['path']/'inputs.json')}==old_app
assert read(R/'application-delta.json')==read(W/'APPLICATION-DELTA.json')['files']
base=R.parent/'r49';seal=base/'REVIEW-EVIDENCE-SHA256.json';assert sha(seal)=='930773c9859013e053ada907402517b93ffd5ae5c780e6242693a2640c26de85';sealed=read(seal)['files'];assert len(sealed)==354
for x in sealed:assert sha(base/x['path'])==x['sha256'] and ex(base/x['path']).stat().st_size==x['bytes']
oldraw=read(base/'independent-fixture-identities.json')['files'];assert len(oldraw)==65
for x in oldraw:assert sha(base/x['path'])==x['sha256'] and ex(base/x['path']).stat().st_size==x['bytes']
assert sha(P/'outputs/LalaPay-E0-Blocking-Scans-CI-Checkpoint-049.zip')=='6962e1475b3e3c9192b52a695cf972f45217453105fcfa6f1732b1c6d55ee8dd'
continuity=read(W/'CONTINUITY.json');body=(W/'HANDOFF-APPEND.md').read_bytes();assert sha(W/'HANDOFF-APPEND.md')==continuity['append_sha256'] and len(continuity['live'])==15
for x in continuity['live']:
 b=ex(O/x['path']).read_bytes();a=ex(Q/x['path']).read_bytes();assert a==b+body and len(b)==x['before_bytes'] and sha(O/x['path'])==x['before_sha256'] and a.count(b'## E0-CHG-A62 ')==1
 assert len(a)==x['after_bytes'] and sha(Q/x['path'])==x['after_sha256']
assert set(blobs)-used=={x['before_sha256'] for x in continuity['live']}
catalog={x['path']:x for x in csv.DictReader((P/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))};sources=read(W/'SOURCE-IDENTITIES.json')['sources'];assert len(sources)==6
for x in sources:
 tail=x['path'].split('docs-engineering/',1)[1]
 assert sha(Q/x['path'])==x['sha256']==sha(O/x['path'])==sha(P/'documentation/docs-engineering'/tail)==catalog[x['path'].split('/',1)[1]]['sha256']
upstream=read(W/'upstream/PROVENANCE.json')['files'];assert len(upstream)==3
for x in upstream:assert sha(W/'upstream'/x['copy'])==x['sha256'] and (W/'upstream'/x['copy']).stat().st_size==x['bytes']
before=read(W/'before/ignore-bypass-results.json');after=read(W/'after/ignore-bypass-results.json');assert before['after']['status']=='COMMAND_PASSED' and after['after']['ignore_policy_failed'] and after['after']['scanner_started'] is False and before['source_sha256']==after['source_sha256']
stdin_before=read(W/'stdin-controls/before/result.json');stdin_after=read(W/'stdin-controls/after/result.json');assert stdin_before['native_exit']==stdin_after['native_exit']==20 and not stdin_before['interpreted'].get('finding_count')
assert stdin_after['interpreted']['finding_count']==1 and stdin_after['interpreted']['findings'][0]['stream_sha256']==stdin_after['stdin_sha256']
disposition=read(W/'PROOF-DISPOSITIONS.json');early=read(Q/disposition['initial_f01_git_control']['path']);latest=read(Q/disposition['final_git_control']['path'])
assert early['status']=='PASS' and any(x.get('error_type')=='InvalidReport' for x in early['actual_negative']) and 'NOT_ESTABLISHED_FOR_STDIN' in disposition['initial_f01_git_control']['detection_proof']
assert latest['status']=='PASS' and all(x['scanner_exit_code']==20 and x['finding_count']>0 and any(f['rule_id']=='github-pat' for f in x['findings']) for x in latest['actual_negative'])
assert all(x['scanner_started'] is False and x['ignore_policy_failed'] for x in latest['repaired_boundary'])
initial_helper=next(x for x in read(Q/rows[3]['path']/'command.json')['extra_inputs'] if x['path'].endswith('git_controls.py'));initial=(blobs[initial_helper['sha256']]).read_text();latest_helper=(W/'git_controls.py').read_text()
(R/'reviewed-diffs/actual-git-control-strengthening.diff').write_text(''.join(difflib.unified_diff(initial.splitlines(True),latest_helper.splitlines(True),fromfile='first-F01-helper',tofile='final-evidence-helper')),encoding='utf-8')
lane_root=Q/'evidence/e0/scan-ignore-repair/20260910T152755-0102d6';lane=read(lane_root/'repair-run.json');lr=lane['actual_secret_lane'];assert lr['status']=='BLOCKED' and lr['exit_code']==2 and lane['synthetic_aggregate_with_actual_ignore_denial']=='FAIL' and lane['synthetic_aggregate_with_actual_blocked_lane']=='BLOCKED'
assert sha(lane_root/lr['log'])==lr['log_sha256'] and sha(lane_root/lr['scan_report'])==lr['scan_report_sha256']
assert read(lane_root/'application-before.json')==read(lane_root/'application-after.json')=={n.removeprefix('application/'):h for n,h in final.items()}
assert sum(x['name'].startswith('source-') and x['status']=='COMMAND_PASSED' for x in lr['scan_results'])==22 and sum(x['name'].startswith('artifact-') and x['status']=='COMMAND_PASSED' for x in lr['scan_results'])==4
assert {x['name'] for x in lr['scan_results'] if x['status']=='BLOCKED'}=={'repository-history','diff','current-frontend-build','backend-built-artifact'}
records=[]
for p in W.rglob('*.command.json'):
 meta=read(p)
 if 'raw_output_retained' not in meta:continue
 if meta['raw_output_retained']:
  for suffix in ('stdout','stderr'):assert sha(p.with_name(p.name.removesuffix('.command.json')+'.'+suffix))==meta[suffix+'_sha256']
 else:assert not p.with_name(p.name.removesuffix('.command.json')+'.stdout').exists() and not p.with_name(p.name.removesuffix('.command.json')+'.stderr').exists()
 records.append({'path':p.relative_to(Q).as_posix(),'exit_code':meta['exit_code'],'private':not meta['raw_output_retained']})
selection=read(W/'EVIDENCE-SELECTION.json');assert all((Q/n).is_file() for n in selection['files']);rawinputs=selection['raw_inputs_bound_not_exported'];assert len(rawinputs)==70
for x in rawinputs:
 assert x['path'].startswith(('work/scan-ignore-repair/','evidence/e0/scan-ignore-repair/')) and '..' not in Path(x['path']).parts
 assert sha(P/x['path'])==x['sha256'] and ex(P/x['path']).stat().st_size==x['bytes']
pin=read(Q/'application/tooling/security/toolchain.json');frontpin=pin['frontend_reference'];assert sha(Q/frontpin['manifest'])==frontpin['sha256'];front=[x for x in read(Q/frontpin['manifest'])['files'] if x['path'].startswith('frontend/')];assert len(front)==156
for x in front:assert sha(Q/frontpin['root']/x['path'].removeprefix('frontend/'))==x['sha256']
assert sha(Q/'work/scans/tools/gitleaks.exe')==pin['gitleaks']['windows_executable_sha256'] and sha(Q/'work/scans/tools/checksums.txt')==pin['gitleaks']['checksums_sha256']
for n in ('ignore_bypass.py','git_ignore_bypass.py'):assert sha(R/'probes'/n)==sha(base/'probes'/n)
receipt=P/'evidence/e0/resumed/secret-scan-repair050-freeze-verification.json';assert sha(receipt)=='cbdc8ab898682b0ddaeb48842fecbb3b3b28ea32f31bcb44eb1e2d117830e82d';shutil.copy2(receipt,R/receipt.name)
z=P/'outputs/LalaPay-E0-Secret-Scan-Repair-Checkpoint-050.zip';assert z.stat().st_size==13651134 and sha(z)=='8d9fa7c0a2e0732bf46b1a1b3344f49871f8ab717e63e4e871a619e9c800b8ea'
m=read(Q/'files-manifest.json');assert len(m['files'])==2020
with zipfile.ZipFile(z) as archive:
 names=archive.namelist();expected={x['path'] for x in m['files']}|{'files-manifest.json','S1A-REQ-050.md'};assert len(names)==len(set(names))==2022 and set(names)==expected
 for n in names:assert archive.read(n)==ex(Q.parent/n if n=='S1A-REQ-050.md' else Q/n).read_bytes()
out=R/'evidence-audit.json';assert not out.exists();out.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS_EVIDENCE_AUDIT','author_commands':cases,'verified_input_joins':total,'blobs':275,'run_input_blobs':260,'prior_handoff_blobs':15,'helper_versions':list(helpers),'approved_source_joins':sources,'upstream_inputs':upstream,'old049_frozen_preserved':1920,'r49_evidence_preserved':354,'r49_raw_fixture_identities_verified':65,'author_raw_fixture_identities_verified':70,'all15_A61_prefixes_single_A62':True,'original049_repair_disposition_reconciled_once':True,'proof_dispositions_verified':disposition,'final_actual_secret_lane':'BLOCKED','source_partitions':22,'frozen_artifacts':4,'frozen_frontend_files':156,'repair_helper_subprocess_records':records,'selected_safe_files':len(selection['files']),'new_zip_byte_comparisons':2022,'new_zip_sha256':sha(z),'scope':'Focused repair evidence/preservation; no full Foundation/source/qualified/stage acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS_EVIDENCE_AUDIT','author_runs':12,'author_nonzero':2,'blobs':275,'input_joins':total,'source_joins':6,'old049_frozen':1920,'r49_seal':354,'raw_identities':135,'all15_A62':15,'zip_members':2022,'helper_versions':len(helpers)}))
