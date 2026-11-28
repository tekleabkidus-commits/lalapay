"""Reproduce F01 and verify the suggested byte-hash strategy in reviewer files only."""
from pathlib import Path
import hashlib,json,shutil

ROOT=Path(r'C:\Users\Kidus\Documents\ChatGPT\Lapay')
OUT=Path(__file__).resolve().parent
PROBE=OUT/'log-hash-contract-probe'
PROBE.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
copies=PROBE/'historical-copies';copies.mkdir(exist_ok=True)
for rel in ['evidence/documentation-1.0.1/commands/012-preservation-before-reconciliation.json','evidence/documentation-1.0.1/commands/012-preservation-before-reconciliation.log','work/release-1.0.1/run.py']:
    source=ROOT/rel;dest=copies/source.name
    shutil.copyfile(source,dest)
    assert sha(source)==sha(dest)
text='First output line\nSecond output line\n'
legacy=PROBE/'before-legacy.log';legacy.write_text(text,encoding='utf-8')
legacy_record={'output':legacy.name,'output_sha256':hashlib.sha256(text.encode()).hexdigest()}
(PROBE/'before-legacy.json').write_text(json.dumps(legacy_record,indent=2)+'\n',encoding='utf-8')
corrected=PROBE/'after-byte-hash.log';corrected.write_text(text,encoding='utf-8')
new_record={'output':corrected.name,'output_sha256':sha(corrected),'output_hash_basis':'raw file bytes','stdout_lf_utf8_sha256':hashlib.sha256(text.encode()).hexdigest()}
(PROBE/'after-byte-hash.json').write_text(json.dumps(new_record,indent=2)+'\n',encoding='utf-8')
assert legacy.read_bytes()==corrected.read_bytes()
assert legacy_record['output_sha256']!=sha(legacy)
assert new_record['output_sha256']==sha(corrected)
historical=json.loads((copies/'012-preservation-before-reconciliation.json').read_text())
result={'review_id':'S1B-PKG-001-F01','result':'PASS','platform':'Windows','legacy_raw_mismatch_reproduced':True,'suggested_raw_hash_matches_file_bytes':True,'before_after_log_bytes_equal':True,'legacy_hash':legacy_record['output_sha256'],'raw_log_hash':sha(legacy),'runner_copy_sha256':sha(copies/'run.py'),'historical_runner_hash_binding':'UNAVAILABLE: 012 metadata authoring_snapshot is empty and has no runner/tool hash','historical_authoring_snapshot':historical['authoring_snapshot'],'limitations':'This is a bounded reviewer-only reproduction, not a change to A runner or historical logs.'}
(OUT/'log-hash-contract-reproduction.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
