from pathlib import Path
from dataclasses import asdict
from types import SimpleNamespace
from unittest.mock import patch
import sys,json,ctypes,hashlib,itertools
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import test_resource_registry as h
import test_registry_filesystem as kh
import registry_filesystem as fs
from registry_records import _ReplayModel,SCOPE,CONTRACT_SHA256,OWNER_SHA256,PendingObservation,RegistryFailure,replay_records,MAX_LOG
from resource_registry import RegistrationWriter,inspect_existing_registry
plain=[]
for plane,bits in itertools.product(('local','ci'),range(16)):
 s=h.MemoryStorage();w=RegistrationWriter(h.REGISTRY,storage=s)
 values=[h.run(plane),h.intent(),h.observation(),PendingObservation(h.RUN,'5'*32,'IDENTITY_UNRESOLVED','CLEANUP_PENDING')]
 methods=[w.register_run,w.acquisition_intent,w.observe_identity,w.record_pending]
 for i,(method,value) in enumerate(zip(methods,values)):
  if bits&(1<<i):value=dict(reversed(list(asdict(value).items())))
  receipt=method(value);assert receipt.effect_authority=='NONE' and receipt.resource_existence=='NOT_VERIFIED'
 w.close();r=inspect_existing_registry(h.REGISTRY,storage=s)
 assert r.disposition=='VALID_PREFIX_PENDING_UNVERIFIED' and len(r.safe_records)==5 and r.pending_ownership and not r.supplied_identity_conflicts
 assert [json.loads(x.payload_json) for x in r.safe_records[1:]]==[asdict(v) for v in values]
 plain.append({'plane':plane,'dictionary_bitmask':bits,'five_records_roundtrip':True})
class Key(str):
 def __new__(cls,target):obj=super().__new__(cls,'FOREIGN');obj.target=target;obj.calls=0;return obj
 def __hash__(self):return hash(self.target)
 def __eq__(self,other):self.calls+=1;return True
 def __ne__(self,other):self.calls+=1;return False
header={'scope':SCOPE,'contract_sha256':CONTRACT_SHA256,'owner_sha256':OWNER_SHA256};hc=[]
for field in header:
 key=Key(field);payload={key if k==field else k:v for k,v in header.items()};key.calls=0
 try:_ReplayModel().accept('registry.header',payload,1)
 except RegistryFailure:pass
 else:raise AssertionError('foreign header key accepted')
 assert key.calls==0;hc.append(field)

probe=fs._disk_filesystem;rows=[]
for create,parent_magic,file_magic,device in itertools.product((False,True),(0xEF53,0x58465342),(0xEF53,0x58465342,0x01021994,0x6969,0x794c7630),(1,77)):
 k=kh.Kernel()
 if not create:
  with k.install():k.storage().open_new(h.REGISTRY).close()
  k.nodes['file'].st_dev=device
 k.calls=[];calls=[];reads=[];ordinary=k.os.open;read=k.os.pread
 def opening(name,flags,mode=None,*,dir_fd=None):
  fd=ordinary(name,flags,mode,dir_fd=dir_fd)
  if name.startswith('registry-') and create:k.node(fd).st_dev=device
  return fd
 def reading(*args):reads.append(args);return read(*args)
 k.os.open=opening;k.os.pread=reading
 class Call:
  def __call__(self,fd,pointer):
   name=k.handles[fd];calls.append(name);v=ctypes.cast(pointer,ctypes.POINTER(fs._StatFs64)).contents;v.f_type=file_magic if name=='file' else parent_magic;v.f_flags=0;return 0
 libc=SimpleNamespace(gnu_get_libc_version=lambda:b'public',fstatfs=Call());expected=file_magic==parent_magic and device==1
 with k.install(),patch.object(fs,'_disk_filesystem',probe),patch.object(fs.ctypes,'CDLL',return_value=libc):
  try:
   session=(k.storage().open_new if create else k.storage().open_existing)(h.REGISTRY)
  except RegistryFailure:assert not expected
  else:
   assert expected and session._filesystem==parent_magic and session._file_filesystem==file_magic
   assert session.read_bounded(MAX_LOG)==b''
   if create:session.append_and_sync(b'B-PUBLIC-ONLY\n',expected_size=0);assert session.read_bounded(MAX_LOG)==b'B-PUBLIC-ONLY\n'
   else:
    try:session.append_and_sync(b'DENIED\n',expected_size=0)
    except RegistryFailure:pass
    else:raise AssertionError('existing became writable')
   session.close()
 assert calls==['registry','file'] and not k.handles and not k.locks
 if not expected:assert not reads and not any(x[0]=='flock' for x in k.calls) and k.nodes['file'].data==b''
 rows.append({'create':create,'parent_magic':hex(parent_magic),'file_magic':hex(file_magic),'file_device':device,'accepted':expected,'both_descriptors_probed':True,'all_handles_closed':True})
assert len(rows)==40 and sum(r['accepted'] for r in rows)==4
(R/'positive-and-file-results.json').write_text(json.dumps({'mixed_plain_dict_dataclass_runs':plain,'header_foreign_keys_denied_without_equality':hc,'real_helper_simulated_file_matrix':rows,'scope':'Portable metadata and mocked syscall/libc only; no actual filesystem or target operation'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'plain_mixed_runs':len(plain),'header_keys':len(hc),'file_matrix':len(rows),'matching_positive_paths':4,'mismatch_rejections':36}))
