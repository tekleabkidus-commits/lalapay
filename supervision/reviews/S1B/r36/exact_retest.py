from pathlib import Path
import sys,json,hashlib,threading,stat
from dataclasses import asdict
from unittest.mock import patch
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import test_resource_registry as h
import test_registry_filesystem as kmod
import registry_filesystem as fs
from registry_records import PendingObservation,RegistryFailure,replay_records,MAX_LOG
from resource_registry import RegistrationWriter,inspect_existing_registry
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')

class ForeignKey(str):
 def __new__(cls,expected):
  obj=super().__new__(cls,'B-FOREIGN-KEY-'+expected);obj.expected=expected;obj.calls=0;return obj
 def __hash__(self):return hash(self.expected)
 def __eq__(self,other):self.calls+=1;return other==self.expected or str.__eq__(self,other)
 def __ne__(self,other):return not self.__eq__(other)
 def __deepcopy__(self,memo):return self
keycases=[]
for kind,value in [('run',h.run()),('intent',h.intent()),('identity',h.observation()),('pending',PendingObservation(h.RUN,'5'*32,'INTERRUPTED_RUN','CLEANUP_PENDING'))]:
 for field in value.__dataclass_fields__:
  store=h.MemoryStorage();w=RegistrationWriter(h.REGISTRY,storage=store)
  if kind!='run':w.register_run(h.run())
  if kind in ('identity','pending'):w.acquisition_intent(h.intent())
  before=store.files[h.REGISTRY];prior=len(w.receipts);key=ForeignKey(field)
  payload={key if k==field else k:v for k,v in asdict(value).items()}
  call={'run':w.register_run,'intent':w.acquisition_intent,'identity':w.observe_identity,'pending':w.record_pending}[kind]
  try:call(payload)
  except RegistryFailure as e:assert str(e)=='REGISTRY_WRITE_FAILED_OR_UNCERTAIN'
  else:raise AssertionError('foreign key accepted')
  raw=store.files[h.REGISTRY];r=replay_records(raw,h.REGISTRY)
  assert w.disabled and raw==before and len(w.receipts)==prior
  assert r.fault_record is None and len(r.safe_records)==prior and r.disposition=='VALID_PREFIX_PENDING_UNVERIFIED'
  assert key.calls==0;w.close()
  keycases.append({'kind':kind,'field':field,'custom_equality_calls':key.calls,'writer_rejected_before_append_receipt':True,'own_replay_fault_record':r.fault_record,'prior_prefix_records':len(r.safe_records)})
assert len(keycases)==30;dump('foreign-dictionary-key-counterexamples.json',keycases)

# Model an already bind-mounted file from tmpfs under a protected EXT parent.
# The actual OS/bind mount is not executed. Only the documented filesystem
# probe is replaced by a descriptor-sensitive test double.
filesystem_cases=[]
for magic in (0x01021994,0x6969,0x794c7630):
 k=kmod.Kernel()
 with k.install():k.storage().open_new(h.REGISTRY).close()
 k.nodes['file'].st_dev=77
 probes=[]
 def disk(fd):
  name=k.handles[fd];probes.append(name)
  if name=='file':raise RegistryFailure('REGISTRY_LOCAL_DISK_FILESYSTEM_UNVERIFIED')
  return 0xEF53
 with k.install(),patch.object(fs,'_disk_filesystem',disk):
  try:k.storage().open_existing(h.REGISTRY)
  except RegistryFailure as e:assert str(e)=='REGISTRY_OPEN_OR_OWNERSHIP_UNCERTAIN'
  else:raise AssertionError('unsupported file accepted')
  assert probes==['registry','file'] and not k.handles and k.nodes['file'].data==b''
  filesystem_cases.append({'unsupported_file_magic':hex(magic),'parent_device':1,'file_device':77,'probed_nodes':list(probes),'rejected_existing_file':True})
dump('file-filesystem-probe-counterexamples.json',filesystem_cases)

# A FIFO's blocking open is modeled with a bounded Event barrier. Kernel's
# existing regular fixture node is changed to FIFO before open_existing.
# No real FIFO or filesystem adapter I/O occurs on Windows.
k=kmod.Kernel()
with k.install():k.storage().open_new(h.REGISTRY).close()
k.nodes['file'].st_mode=stat.S_IFIFO|0o600;k.calls=[]
entered=threading.Event();release=threading.Event();outcomes=[];observed={};ordinary=k.os.open
def fifo_open(name,flags,mode=None,*,dir_fd=None):
 if name.startswith('registry-'):
  observed.update(flags=flags,has_nonblock=bool(flags&2048))
  if not flags&2048:
   entered.set();assert release.wait(2),'B barrier timed out'
 return ordinary(name,flags,mode,dir_fd=dir_fd)
k.os.open=fifo_open
def inspect():
 try:inspect_existing_registry(h.REGISTRY,storage=k.storage());outcomes.append('returned')
 except RegistryFailure as e:outcomes.append(str(e))
with k.install():
 t=threading.Thread(target=inspect);t.start();t.join(1)
 was_alive=t.is_alive();release.set();t.join(2)
 observed['worker_waiting_inside_fifo_open_before_type_check']=was_alive
 assert not was_alive and not entered.is_set() and observed['has_nonblock']
 assert not t.is_alive() and outcomes==['REGISTRY_INSPECTION_UNAVAILABLE_OR_UNCERTAIN'] and not k.handles
 assert not any(call[0]=='flock' for call in k.calls)
observed.update(outcomes=outcomes,all_workers_finished=True,scope='Simulated blocking FIFO open; no real FIFO/Linux syscall')
dump('fifo-open-counterexample.json',observed)
print(json.dumps({'foreign_key_rejections':len(keycases),'unsupported_file_filesystem_rejections':len(filesystem_cases),'fifo_open_has_nonblock':observed['has_nonblock'],'all_workers_finished':True},indent=2))
