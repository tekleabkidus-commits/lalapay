"""Verify scoped author inputs/evidence and unchanged approved sources before freezing."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re
from capture import ROOT, APP, BASE, snapshot
def sha(data): return hashlib.sha256(data).hexdigest()
def read(rel): return (ROOT/rel).read_bytes()
def write(name, data): (BASE/name).write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
original='work/FOUNDATION-DB-PROOF-WORKSHEET.md'
assert sha(read(original))=='07d51e6b2aa7ba308c1f760f21bbd1ba5ce7a26fad194f05f4225d39d18c84d7'
assert read(original)==read('work/foundation-db-proof/AS-PREPARED.md')
catalog={r['path']:r for r in csv.DictReader((ROOT/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
selected=json.loads(read('work/foundation-db-proof/SOURCE-IDENTITIES.json'))['selected_inputs']
sources=[]; (BASE/'sources').mkdir(exist_ok=True)
for row in selected:
    if not row.get('matches_approved_playbook_inventory'): continue
    data=read(row['path']); assert sha(data)==row['sha256']
    rel=row['path'].split('implementation-playbook-1.0.1/',1)[1]
    assert sha(data)==catalog[rel]['sha256']
    copy='sources/'+str(len(sources)+1).zfill(2)+'.md'; path=BASE/copy
    if path.exists(): assert path.read_bytes()==data
    else: path.write_bytes(data)
    headings=[{'line':i,'heading':line} for i,line in enumerate(data.decode('utf-8-sig').splitlines(),1) if re.match(r'^#{1,4} ',line)]
    sources.append({**row,'copy':'work/dbp/'+copy,'actual_headings':headings})
assert len(sources)==17
review='supervision/reviews/S1B/r46/'
seal=read(review+'REVIEW-EVIDENCE-SHA256.json')
assert sha(seal)=='3fd86c5e34d20966846e69b843063f1d192539a2970095a9e5f64a81009a930b'
assert sha(read(review+'S1B-REV-046.md'))=='4d97684c74ec252dc0b5997be0b29d4e13da01beaa1f2035ca4e5a2ba9aa3a2c'
review_files=json.loads(seal)['files']
for row in review_files:
    data=read(review+row['path']); assert len(data)==row['bytes'] and sha(data)==row['sha256'],row['path']
assert len(review_files)==58
receipt=json.loads(read('evidence/e0/resumed/application-errors046-freeze-verification.json'))
for row in receipt['live']:
    data=read(row['path']); assert len(data)==row['after_bytes'] and sha(data)==row['after_sha256'],row['path']
baseline_path='supervision/requests/S1A/S1A-REQ-046/files-manifest.json'
assert sha(read(baseline_path))=='90b69617071b9ca841fd32a612e60b1987a0f413a81441c7e6aee1ce303c16b9'
before={r['path']:r for r in json.loads(read(baseline_path))['files'] if r['path'].startswith('application/')}
current=snapshot(); after={r['path']:r for r in current}
delta=[{'path':p,'before_sha256':before.get(p,{}).get('sha256'),'after_sha256':after.get(p,{}).get('sha256')} for p in sorted(before.keys()|after.keys()) if before.get(p)!=after.get(p)]
blob_hashes={p.name:sha(p.read_bytes()) for p in (BASE/'blobs').iterdir()}
assert all(k==v for k,v in blob_hashes.items())
runs=[]
for directory in sorted((BASE/'runs').iterdir()):
    report=json.loads((directory/'command.json').read_bytes()); data=(directory/'inputs.json').read_bytes()
    assert sha(data)==report['inputs_sha256']; rows=json.loads(data)
    assert len(rows)==report['input_count'] and report['inputs_unchanged']
    for row in rows+report.get('extra_inputs',[]):
        blob=BASE/'blobs'/row['sha256']; assert blob.is_file() and blob.stat().st_size==row['bytes'] and row['sha256'] in blob_hashes
    raw=(directory/'command.log').read_bytes(); assert sha(raw)==report['log_sha256']
    runs.append({'path':directory.relative_to(ROOT).as_posix(), 'exit_code':report['exit_code'],
        'raw_log_sha256':report['log_sha256'],'input_count':len(rows),
        'application_matches_final':rows==current,'argv':report['argv']})
final=[r for r in runs if 'final-application-and-r45-probe' in r['path']]
assert len(final)==1 and final[0]['exit_code']==0 and final[0]['application_matches_final']
write('SOURCE-IDENTITIES.json',{'sources':sources,'scope':'17 selected inputs rejoined to approved inventory; actual contents reviewed and headings recorded, no broad archive rewrite'})
write('APPLICATION-DELTA.json',{'baseline_count':len(before),'current_count':len(current),'files':delta})
write('COMMANDS.json',{'commands':runs,'nonzero_commands_retained':sum(r['exit_code']!=0 for r in runs),
    'qualification':'Initial proof-protocol exit0 had deprecations/notices and is not a clean pass; details captured in next exit1 run. Every failure retained.'})
write('AUDIT.json',{'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
    'scope':'Author evidence integrity, selected source preservation and A58 preconditions; no database/independent047 acceptance',
    'source_joins':len(sources),'review046_entries':len(review_files),'a58_live_preconditions':len(receipt['live']),
    'application_inputs':len(current),'delta_count':len(delta),'commands':len(runs),'blobs':len(blob_hashes)})
print(json.dumps({'sources':len(sources),'b46_entries':len(review_files),'live':len(receipt['live']),'app':len(current),'delta':len(delta),'runs':len(runs),'failed_runs':sum(r['exit_code']!=0 for r in runs)}))
