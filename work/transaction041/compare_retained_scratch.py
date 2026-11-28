"""Read-only comparison of exact preserved040 public bytes with pure041 assessment."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'candidate-fixture'))
import retained_transaction as d
from test_retained_transaction import payload,codes,file_result
path=ROOT/'work/transaction040/public-scratch-20260909T093244264014Z/RESULTS.json'
original_result=path.read_bytes();scratch=json.loads(original_result);results=[];identities=[]
for case in scratch['cases']:
    files={};nodes=[]
    for row in case['files']:
        node=ROOT/case['directory']/row['name'];raw=node.read_bytes();before=node.stat()
        assert len(raw)==row['bytes'] and hashlib.sha256(raw).hexdigest()==row['sha256']
        files[row['name']]=raw;nodes.append((node,raw,before))
    supplied=payload(files)
    with patch('builtins.open',side_effect=AssertionError('DECODER_CANNOT_OPEN')),patch.object(Path,'open',side_effect=AssertionError('DECODER_CANNOT_OPEN')):
        assessment=d.assess_retained(supplied)
    meta=json.loads(assessment.metadata_json);name=case['name']
    if name=='partial':
        member=file_result(meta,'membership.jsonl');assert member['unconsumed_bytes']==7
        assert member['unconsumed_sha256']==hashlib.sha256(files['membership.jsonl']).hexdigest()
        assert 'PARTIAL_TRAILING_RECORD' in codes(meta)
    else:assert meta['byte_structure']=='STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES'
    assert all(not x['producer_acknowledgment_report_indices'] and not x['coordinator_acknowledgment_report_indices']
        and not x['caller_return_report_indices'] for x in meta['fact_rows'])
    assert assessment.effect_authority==assessment.admission_authority=='NONE'
    for node,raw,before in nodes:
        after=node.stat();assert node.read_bytes()==raw
        assert (before.st_dev,before.st_ino,before.st_size,before.st_mtime_ns)==(after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns)
        identities.append({'path':node.relative_to(ROOT).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),
            'device':after.st_dev,'inode':after.st_ino,'mtime_ns':after.st_mtime_ns})
    results.append({'case':name,'byte_structure':meta['byte_structure'],'codes':sorted(codes(meta)),
        'assessment_sha256':assessment.metadata_sha256,'decoded_record_counts':{x['file']:len(x['records']) for x in meta['files']},
        'delivery':'NOT_INFERRED','effect_authority':'NONE','admission_authority':'NONE'})
assert path.read_bytes()==original_result
out=ROOT/'work/transaction041/scratch-read-comparison.json';assert not out.exists()
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','cases':results,'original_files':identities,
    'original_result_sha256':hashlib.sha256(original_result).hexdigest(),
    'scope':'Read-only original040 Windows public bytes; guarded pure decoder performs no I/O. No new scratch, Linux, writer or qualification.'},indent=2)+'\n').encode())
print(json.dumps({'status':'PASS','cases':len(results),'original_files_preserved':len(identities),'decoder_open_calls':0,'result':out.relative_to(ROOT).as_posix()}))
