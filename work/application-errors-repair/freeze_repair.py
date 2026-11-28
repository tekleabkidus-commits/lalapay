"""Reconcile sealed045 and complete repair inputs, then append/freeze046 once."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def row(p):return {'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)}
def write(name,data):
    p=OUT/name;assert not p.exists();p.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
request='S1A-REQ-046'
assert not (ROOT/'supervision/requests/S1A'/request).exists()
assert not (ROOT/'supervision/requests/S1A'/f'{request}.md').exists()
pins={
 'supervision/reviews/S1B/r45/S1B-REV-045.md':'5e276cbb46310177ac956659cd6863962725842d489c4470cd0305f3cca831e5',
 'supervision/reviews/S1B/r45/REVIEW-EVIDENCE-SHA256.json':'adcc95c1f8afbfd47ec49cc2fc31c4f953c5b38bdb0b7724b08d8459a77a5a4e',
 'supervision/reviews/S1B/REVIEW-INDEX-20260909T2002.json':'0d5df8fd42a289217a77e84b0f7aa0b80371f773930e8dfeab297a287581712c',
 'supervision/reviews/S1B/coordination/r45-public-example-verified.json':'7ff82cb508ce32d777bb8edf87ee481614cda1af7b4d25bf034828a0bb12c6b5',
 'work/FOUNDATION-DB-PROOF-WORKSHEET.md':'07d51e6b2aa7ba308c1f760f21bbd1ba5ce7a26fad194f05f4225d39d18c84d7',
 'work/foundation-db-proof/SOURCE-IDENTITIES.json':'e33d85334390759da578ba5c41da3c810a6263f83a965fd845752f6725e10656',
}
for name,expected in pins.items():assert sha(ROOT/name)==expected,name
evidence=read(ROOT/'supervision/reviews/S1B/r45/REVIEW-EVIDENCE-SHA256.json')['files']
assert len(evidence)==51
for item in evidence:
    p=ROOT/'supervision/reviews/S1B/r45'/item['path']
    assert sha(p)==item['sha256'] and p.stat().st_size==item['bytes'],str(p)
base=ROOT/'supervision/requests/S1A/S1A-REQ-045'
assert sha(base/'files-manifest.json')=='61846f42b9b4bc55dd112e41edd3dffc6db35f780829c6f7ddc583283330b278'
old=read(base/'files-manifest.json')['files'];oldapp={r['path']:r for r in old if r['path'].startswith('application/')}
expected_changed={'application/app/Kernel/Diagnostics/SafeLogManager.php','application/tests/Architecture/EnvironmentInventoryTest.php'}
for item in old:
    name=item['path'];assert sha(base/name)==item['sha256'],name
    if name not in expected_changed:assert sha(ROOT/name)==item['sha256'],name
live=read(ROOT/'evidence/e0/resumed/application-errors045-freeze-verification.json')['live']
for item in live:
    assert sha(ROOT/item['path'])==item['after_sha256'],item['path']
    assert b'E0-CHG-A58' not in (ROOT/item['path']).read_bytes()
runs=sorted((OUT/'runs').glob('*/command.json'));assert len(runs)==10
commands=[]
for path in runs:
    record=read(path);directory=path.parent
    assert sha(directory/'command.log')==record['log_sha256']
    assert record['input_changes']==[]
    for item in record['files']:
        target=directory/'inputs'/item['path']
        assert sha(target)==item['sha256'] and target.stat().st_size==item['bytes'],str(target)
    helper=directory/'capture_run.py'
    if not helper.exists():helper=OUT/'capture_run_original.py'
    assert sha(helper)==record['helper_sha256'],str(path)
    for item in record.get('extra_inputs',[]):
        assert sha(directory/'extra-inputs'/item['path'])==item['sha256']
    commands.append({'metadata':row(path),'raw_log':row(directory/'command.log'),
      'exit_code':record['exit_code'],'inputs':len(record['files']),'helper':row(helper),
      'extra_inputs':record.get('extra_inputs',[])})
assert sum(c['exit_code']!=0 for c in commands)==1
final_record=read(next((OUT/'runs').glob('*final-application-and-reviewer-regression*/command.json')))
final=final_record['files'];assert len(final)==776 and final_record['exit_code']==0
for item in final:assert sha(ROOT/item['path'])==item['sha256'],item['path']
assert len(final_record['extra_inputs'])==1
new=set(r['path'] for r in final)-set(oldapp)
assert new=={'application/.env.example','application/app/Kernel/Diagnostics/SafeLogger.php','application/tests/Feature/LogEventBoundaryTest.php'}
controls=read(OUT/'public-example-control/RESULT.json')
assert [x['exit_code'] for x in controls['commands']]==[1,0]
for command in controls['commands']:
    assert sha(OUT/'public-example-control'/(command['label']+'.log'))==command['log_sha256']
write('PRE-FREEZE-RECONCILIATION.json', {'at_utc':datetime.now(timezone.utc).isoformat(),'pins':pins,
 'r45_sealed_evidence_verified':51,'original045_frozen_members_preserved':len(old),
 'unchanged045_current_members_verified':len(old)-len(expected_changed),
 'modified_old_application_files':sorted(expected_changed),'newly_admitted_application_files':sorted(new),
 'application_files':final,'commands':commands,'failed_static_commands_retained':1,
 'expected_missing_example_child_exit':1,'restored_example_child_exit':0,
 'live_before':[row(ROOT/x['path']) for x in live],
 'findings':{'APP045-F01':'OPEN_REPAIR_PROPOSED','APP045-F02':'OPEN_REPAIR_PROPOSED'},
 'limits':'No retrospective045 public-input capture, no whole dependency/cache capture, no original archive rebuild or runtime/DB/qualified authority'})
files={r['path'] for r in final}|set(pins)|{
 'supervision/requests/S1A/S1A-REQ-045.md','supervision/requests/S1A/S1A-REQ-045/files-manifest.json',
 'evidence/e0/resumed/application-errors045-freeze-verification.json',
 'supervision/dispatches/E0-application-errors-correlation-redaction.md','supervision/FOUNDATION-DECISION-QUEUE.md',
 'work/application-errors/SOURCE-MAPPING.md','work/application-errors/POST-FREEZE-NEXT-HANDOFF.md',
 'work/application-errors/FEX01-RECEIPT.json',
 *(f"supervision/reviews/S1B/r45/{x['path']}" for x in evidence),
 *(p.relative_to(ROOT).as_posix() for p in OUT.rglob('*') if p.is_file()),
 *(p.relative_to(ROOT).as_posix() for p in (ROOT/'work/foundation-db-proof').rglob('*') if p.is_file()),
 *(p.relative_to(ROOT).as_posix() for p in (ROOT/'work/application-errors/pre-event-repair').rglob('*') if p.is_file()),
}
for item in read(ROOT/'work/foundation-db-proof/SOURCE-IDENTITIES.json')['selected_inputs']:
    if sha(ROOT/item['path'])==item['sha256']:files.add(item['path'])
for folder in ('fex01','foundation-exit'):
    files.update(p.relative_to(ROOT).as_posix() for p in (ROOT/'supervision/reviews/S1B'/folder).rglob('*') if p.is_file())
provenance=read(OUT/'public-example/PROVENANCE.json')
for key in ('recovered_from','immutable016_manifest','independent_B016_copy'):
    item=provenance[key];assert sha(ROOT/item['path'])==item['sha256'];files.add(item['path'])
for item in provenance['actual_20260909T030632_before_after_inventories']:
    assert sha(ROOT/item['path'])==item['sha256'];files.add(item['path'])
write('selection046.json',{'base_request':'S1A-REQ-045 REPAIR REQUIRED; APP045-F01/F02 OPEN; accepted044 scope unchanged','files':sorted(files)})
subprocess.run([sys.executable,str(ROOT/'work/freeze_fixture_increment.py'),request,
 'work/application_errors_repair_checkpoint.md','work/application-errors-repair/selection046.json'],cwd=ROOT,check=True)
