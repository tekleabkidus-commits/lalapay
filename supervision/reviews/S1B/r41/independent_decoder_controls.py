from pathlib import Path
import sys,json,hashlib,copy,itertools
from unittest.mock import patch
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-041'
sys.path.insert(0,str(R/'candidate-fixture'))
import retained_transaction as d
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda obj:json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
NAMES=('pending.jsonl','seen-runs.jsonl','membership.jsonl','journal.jsonl','expected_tip.jsonl','receipt_ack.jsonl')
def wrap(files):return {'version':1,'files':dict(files),'observations':{k:[] for k in ('producer_acknowledgments','coordinator_acknowledgments','caller_returns','file_observations')},'expectations':[],'clock':{'status':'UNAVAILABLE','clock_epoch_id':None,'monotonic_ns':None}}
def assess(v):
 with patch('builtins.open',side_effect=AssertionError('unexpected decoder I/O')),patch.object(Path,'open',side_effect=AssertionError('unexpected decoder I/O')):
  a=d.assess_retained(v)
 m=json.loads(a.metadata_json)
 assert a.metadata_sha256==sha(a.metadata_json) and a.metadata_json==canon(m)
 assert a.status=='CLEANUP_PENDING' and m['pending_ownership'] and m['source_adoption']=='NOT_ADOPTED'
 assert all(m[k]==getattr(a,k)=='NONE' for k in ('effect_authority','admission_authority','cleanup_authority','recovery_authority'))
 assert m['completeness']=='NOT_PROVEN_COHERENT_ROLLBACK_OR_DIRECTORY_REPLACEMENT_UNDETECTABLE' and len(m['missing_integrations'])==8
 assert all(x['delivery']=='NEVER_INFERRED' and x['all_reports']=='SUPPLIED_UNVERIFIED' for x in m['fact_rows'])
 assert m['supplied_observations']==v['observations'] and m['supplied_expectations']==v['expectations'] and m['supplied_clock']==v['clock']
 return m
def codes(m):return {x['code'] for x in m['discrepancies']}
def file(m,name):return next(x for x in m['files'] if x['file']==name)
scratch=json.loads((Q/'work/transaction040/public-scratch-20260909T093244264014Z/RESULTS.json').read_text())
positives=[c for c in scratch['cases'] if c['name'].startswith('positive-')]
counts={};examples=[]
def counted(k):counts[k]=counts.get(k,0)+1
# Enumerate all complete-prefix combinations and missing-input combinations independently
# against the nine prefixes of a serial two-operation four-append history.
allowed={tuple(sum(1 for n in range(step) if n%4==s) for s in range(4)) for step in range(9)}
for case in positives:
 original={name:(Q/case['directory']/name).read_bytes() for name in NAMES};lines={n:original[n].splitlines(True) for n in NAMES}
 baseline=wrap(original);assert assess(baseline)['byte_structure']=='STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES'
 for sizes in itertools.product((None,0,1,2),repeat=4):
  v=copy.deepcopy(baseline)
  for name,n in zip(NAMES[2:],sizes):v['files'][name]=None if n is None else b''.join(lines[name][:n])
  m=assess(v);c=codes(m)
  if None in sizes:
   assert 'RETAINED_CUT_UNDETERMINED_NOT_SUPPLIED' in c
   for name,n in zip(NAMES[2:],sizes):
    if n is None:assert file(m,name)['complete_line_count'] is None and file(m,name)['supplied'] is False
  else:
   assert ('INCONSISTENT_RETAINED_CROSS_STREAM_CUT' not in c)==(sizes in allowed),(sizes,c)
   assert (m['byte_structure']=='STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES')==(sizes in allowed)
  counted('stream_cut_matrix')
 # All combinations of setup absence/empty/claim/full and seen absence/empty/full.
 for pending,seen in itertools.product((None,b'',lines[NAMES[0]][0],original[NAMES[0]]),(None,b'',original[NAMES[1]])):
  v=copy.deepcopy(baseline);v['files'][NAMES[0]]=pending;v['files'][NAMES[1]]=seen;m=assess(v)
  assert (m['byte_structure']=='STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES')==(pending==original[NAMES[0]] and seen==original[NAMES[1]])
  counted('setup_matrix')
 # Every byte offset of each original public file: exact accounting, safe complete
 # rows and retained tail digest. This does not invoke a producer or write a file.
 for name in NAMES:
  raw=original[name]
  for end in range(len(raw)+1):
   v=copy.deepcopy(baseline);prefix=raw[:end];v['files'][name]=prefix;m=assess(v);f=file(m,name)
   complete=prefix.count(b'\n');consumed=prefix.rfind(b'\n')+1
   assert f['byte_count']==end and f['sha256']==sha(prefix) and f['complete_line_count']==complete and len(f['records'])==complete
   assert f['unconsumed_bytes']==end-consumed
   assert f['unconsumed_offset']==(consumed if end>consumed else None)
   assert f['unconsumed_sha256']==(sha(prefix[consumed:]) if end>consumed else None)
   for i,row in enumerate(f['records']):
    piece=lines[name][i];offset=sum(map(len,lines[name][:i]))
    assert (row['index'],row['offset'],row['bytes'],row['sha256'])==(i,offset,len(piece),sha(piece))
   counted('every_original_byte_prefix')
 # Missing receiver and caller reports remain missing, even with all confirmations.
 m=assess(baseline)
 assert all(not row['producer_acknowledgment_report_indices'] and not row['coordinator_acknowledgment_report_indices'] and not row['caller_return_report_indices'] for row in m['fact_rows'])
 # Build public acknowledgment reports from already retained immutable record bytes.
 for stream,name in zip(d.STREAMS,NAMES[2:]):
  record=json.loads(lines[name][0]);ack={'namespace_id':record['namespace_id'],'run_id':record['original_run']['run_id'],'owner_token':record['owner_token'],'store_id':record['declared_store_id'],'stream':stream,'sequence':1,'previous_record_sha256':record['previous_record_sha256'],'record_sha256':sha(lines[name][0]),'bytes_appended':len(lines[name][0]),'status':'ACK_REPORTED'}
  for supplied in (None,b'',original[name]):
   for receiver in (False,True):
    v=copy.deepcopy(baseline);v['files'][name]=supplied;v['observations']['producer_acknowledgments']=[{'report_id':'a'*32,'ack':ack}]
    if receiver:v['observations']['coordinator_acknowledgments']=[{'report_id':'b'*32,'ack':copy.deepcopy(ack)}]
    m=assess(v);fact=next(x for x in m['fact_rows'] if x['sequence']==1)
    assert fact['producer_acknowledgment_report_indices']==[0] and fact['coordinator_acknowledgment_report_indices']==([0] if receiver else []) and not fact['caller_return_report_indices']
    assert ('ACK_RETAINED_RECORD_UNAVAILABLE' in codes(m))==(supplied!=original[name]);counted('ack_retention_separation')
 # Every permutation preserves three conflicting expectations, including an
 # earlier longer expectation after a coherent four-stream suffix loss.
 rows=[{'report_id':format(900+i,'032x'),'file':'membership.jsonl','record_count':n,'tip_sha256':sha(lines['membership.jsonl'][n-1]) if n else '0'*64,'public_file_sha256':sha(b''.join(lines['membership.jsonl'][:n])),'independence':ind} for i,(n,ind) in enumerate(((2,'INDEPENDENT_REPORTED'),(1,'SAME_STORE_REPORTED'),(0,'UNKNOWN')))]
 for order in itertools.permutations(rows):
  v=copy.deepcopy(baseline);v['expectations']=list(order)
  for name in NAMES[2:]:v['files'][name]=lines[name][0]
  m=assess(v);assert m['byte_structure']=='STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES'
  assert {'CONFLICTING_SUPPLIED_REPORTS','EXPECTED_RECORD_COUNT_DISAGREEMENT','EXPECTED_TIP_DISAGREEMENT','EXPECTED_FILE_HASH_DISAGREEMENT'}<=codes(m)
  counted('conflicting_expectation_permutations')
 # Boundaries and malformed raw input do not echo arbitrary data; later complete
 # rows survive the malformed first row, with an invalid predecessor issue.
 for name in NAMES:
  for bad in (b'\n',b'{}\n',b'{"secret":"B_SENTINEL_DO_NOT_ECHO"}\n',b'{"a":1,"a":2}\n',b'NaN\n',b'\xff\n',b'['*1200+b']'*1200+b'\n',b'1'*4500+b'\n'):
   v=copy.deepcopy(baseline);v['files'][name]=bad+(lines[name][1] if len(lines[name])>1 else b'');m=assess(v);f=file(m,name)
   assert f['records'][0]['value'] is None and f['records'][0]['status']=='MALFORMED' and 'B_SENTINEL_DO_NOT_ECHO' not in json.dumps(m)
   if len(lines[name])>1:assert len(f['records'])==2 and f['records'][1]['value']==json.loads(lines[name][1])
   counted('malformed_safe_retention')
  for length,newline in itertools.product((8191,8192,8193),(False,True)):
   raw=b'x'*(length-int(newline))+(b'\n' if newline else b'');v=copy.deepcopy(baseline);v['files'][name]=raw
   if name=='seen-runs.jsonl' and length>8192:
    try:d.assess_retained(v)
    except d.RetainedInputInvalid:pass
    else:raise AssertionError('file bound accepted')
   else:
    m=assess(v);f=file(m,name)
    parsed=newline and length<=8192
    assert len(f['records'])==int(parsed) and f['unconsumed_bytes']==(0 if parsed else length)
   counted('line_bound_edges')
 examples.append({'case':case['name'],'original_file_sha256':{n:sha(original[n]) for n in NAMES},'baseline_assessment_sha256':sha(canon(assess(baseline)))})
result={'status':'PASS','counts':counts,'input_examples':examples,'all_results_no_authority':True,'decoder_file_opens':0,'new_scratch_or_writer_runs':0}
(R/'independent-decoder-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
