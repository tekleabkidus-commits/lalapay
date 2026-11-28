from pathlib import Path
from dataclasses import asdict,replace
from types import SimpleNamespace
from unittest.mock import patch
import sys,ctypes,json,hashlib,threading
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import test_resource_registry as h
import test_registry_filesystem as kh
import registry_filesystem as fs
from registry_records import PendingObservation,RegistryFailure,replay_records,_encode_record,MAX_LOG
from resource_registry import RegistrationWriter,inspect_existing_registry
counts={};detail=[]
def inc(k):counts[k]=counts.get(k,0)+1
def create(plane='ci'):
 s=h.MemoryStorage();w=RegistrationWriter(h.REGISTRY,storage=s);w.register_run(h.run(plane));return s,w
for plane in ('local','ci'):
 s,w=create(plane);w.acquisition_intent(h.intent());w.observe_identity(h.observation());w.record_pending(PendingObservation(h.RUN,'5'*32,'ACQUISITION_FAILED_OR_UNCERTAIN','CLEANUP_PENDING'));w.close()
 raw=s.files[h.REGISTRY];valid=replay_records(raw,h.REGISTRY);ends=[];offset=0
 for line in raw.splitlines(keepends=True):offset+=len(line);ends.append(offset)
 for n in range(len(raw)+1):
  result=replay_records(raw[:n],h.REGISTRY);expected=sum(end<=n for end in ends)
  assert result.safe_records==valid.safe_records[:expected] and result.pending_ownership and result.effect_authority=='NONE' and result.tail_completeness=='NOT_PROVEN_WITHOUT_INDEPENDENT_EXPECTED_TIP'
  assert result.fault_record is (None) if n in ends else result.fault_record==expected+1
  inc('every_byte_prefix')
 # Corrupt every record's source/chain/unknown key while keeping its preceding
 # bytes intact. A malformed next record must not add any state to the prefix.
 lines=raw.splitlines(keepends=True)
 for index,line in enumerate(lines):
  base=json.loads(line)
  changes=[dict(sequence=0),dict(registry_id='f'*32),dict(previous_record_sha256='e'*64),dict(extra='B-UNTRUSTED-MARKER'),dict(kind='run.destroyed')]
  for mutation in changes:
   item={**base,**mutation};bad=json.dumps(item,sort_keys=True,separators=(',',':')).encode()+b'\n';rr=replay_records(b''.join(lines[:index])+bad+b''.join(lines[index+1:]),h.REGISTRY)
   assert rr.safe_records==valid.safe_records[:index] and rr.fault_record==index+1 and 'B-UNTRUSTED-MARKER' not in repr(rr);inc('malformed_record_prefix')
 for kind in ('run','intent','identity','pending'):
  for fault in ('before','partial','after'):
   ss=h.MemoryStorage();ww=RegistrationWriter(h.REGISTRY,storage=ss)
   if kind!='run':ww.register_run(h.run(plane))
   if kind in ('identity','pending'):ww.acquisition_intent(h.intent())
   operation,payload={'run':(ww.register_run,h.run(plane)),'intent':(ww.acquisition_intent,h.intent()),'identity':(ww.observe_identity,h.observation()),'pending':(ww.record_pending,PendingObservation(h.RUN,'5'*32,'IDENTITY_UNRESOLVED','CLEANUP_PENDING'))}[kind]
   before=ss.files[h.REGISTRY];receipts=ww.receipts;ss.fail=fault
   try:operation(payload)
   except RegistryFailure:pass
   else:raise AssertionError('uncertain write accepted')
   assert ww.disabled and ww.receipts==receipts and ww._sequence==len(receipts)+1 and ss.files[h.REGISTRY].startswith(before)
   retained=ss.files[h.REGISTRY];ss.fail=None
   try:operation(payload)
   except RegistryFailure:pass
   else:raise AssertionError('retry accepted')
   assert ss.files[h.REGISTRY]==retained and not ss.active;inc('four_kind_three_boundary_write_faults')

# Hold a storage callback while eight peer writers queue behind the failing
# append. The outer write retains bytes and fails; all peers deny without writes.
s,w=create();entered=threading.Event();release=threading.Event();out=[]
def hook(line):entered.set();assert release.wait(3);raise RuntimeError('B-retained-public-write-fault')
s.hook=hook
def append(n):
 try:w.acquisition_intent(h.intent(f'{n:032x}'));out.append('accepted')
 except RegistryFailure:out.append('denied')
first=threading.Thread(target=append,args=(100,));first.start();assert entered.wait(1)
others=[threading.Thread(target=append,args=(101+i,)) for i in range(8)]
for t in others:t.start()
release.set()
for t in [first]+others:t.join(3)
assert not any(t.is_alive() for t in [first]+others) and out==['denied']*9 and len(s.files[h.REGISTRY].splitlines())==3 and len(w.receipts)==2 and not s.active
counts['queued_writers_after_retained_failure']=9

# Use the actual _disk_filesystem helper with mocked libc result structures,
# proving both rejection when queried and its omission for the opened file.
actual_probe=fs._disk_filesystem
for magic in (0x01021994,0x6969,0x794c7630):
 k=kh.Kernel()
 with k.install():k.storage().open_new(h.REGISTRY).close()
 k.nodes['file'].st_dev=77;calls=[]
 class Call:
  def __call__(self,fd,pointer):
   node=k.handles[fd];calls.append(node);v=ctypes.cast(pointer,ctypes.POINTER(fs._StatFs64)).contents;v.f_type=magic if node=='file' else 0xEF53;v.f_flags=0;return 0
 libc=SimpleNamespace(gnu_get_libc_version=lambda:b'public',fstatfs=Call())
 with k.install(),patch.object(fs,'_disk_filesystem',actual_probe),patch.object(fs.ctypes,'CDLL',return_value=libc):
  session=k.storage().open_existing(h.REGISTRY);assert session.read_bounded(MAX_LOG)==b'' and calls==['registry']
  try:actual_probe(session._fd)
  except RegistryFailure as e:assert str(e)=='REGISTRY_LOCAL_DISK_FILESYSTEM_UNVERIFIED'
  else:raise AssertionError('unsupported probe accepted')
  assert calls==['registry','file'];detail.append({'file_magic':hex(magic),'actual_helper_queried_by_adapter':['registry'],'direct_file_probe_rejected':True,'adapter_accepted_existing_file':True});session.close();assert not k.handles
 counts['actual_helper_file_probe_omission']=counts.get('actual_helper_file_probe_omission',0)+1
(R/'additional-results.json').write_text(json.dumps({'counts':counts,'descriptor_specific_real_helper_simulations':detail,'all_workers_finished':True,'all_expected_controls_passed':True,'scope':'Inert metadata and simulated OS/libc; no Linux or material operation'},indent=2)+'\n',encoding='utf-8');print(json.dumps(counts,indent=2))
