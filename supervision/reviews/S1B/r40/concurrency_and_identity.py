from pathlib import Path
import sys,json,threading
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import transaction_coordinator as t
import transaction_filesystem as f
from test_transaction_filesystem import Kernel,Clock,ident,run,intent,confirmation
def make(k):return t.TransactionCoordinator(ident(1),run(),storage=k.storage(),clock=Clock())
queued=[];reentries=[]
for index,stream in enumerate(t.STREAMS):
 for phase in ('write','file_sync','directory_sync'):
  k=Kernel();entered=threading.Event();release=threading.Event();ready=[threading.Event() for _ in range(8)];out=[];timeouts=[];current=[]
  with k.install():
   owner=make(k)
   if stream=='receipt_ack':receipt=owner.register_intent(intent())
   def hook(kind):
    if kind.startswith('write:'):current[:]=[kind[6:]]
    match=kind=='write:'+stream+'.jsonl' if phase=='write' else kind=='sync:'+stream+'.jsonl' if phase=='file_sync' else kind=='sync:store' and current==[stream+'.jsonl']
    if match:
     entered.set()
     if not release.wait(3):timeouts.append(True)
     raise OSError('B physical writer failed')
   k.hook=hook
   def primary():
    try:
     if stream=='receipt_ack':owner.confirm_receipt(confirmation(receipt))
     else:owner.register_intent(intent())
     out.append(('primary','RETURNED'))
    except BaseException as e:out.append(('primary',type(e).__name__))
   def wait_call(n):
    ready[n].set()
    try:owner.register_intent(intent(n+2));out.append((n,'RETURNED'))
    except BaseException as e:out.append((n,type(e).__name__))
   first=threading.Thread(target=primary);threads=[];first.start()
   try:
    assert entered.wait(1);threads=[threading.Thread(target=wait_call,args=(n,)) for n in range(8)]
    for thread in threads:thread.start()
    assert all(e.wait(1) for e in ready) and len(k.handles)==9
   finally:
    release.set()
    for thread in [first,*threads]:thread.join(3)
   assert all(not x.is_alive() for x in [first,*threads]) and timeouts==[] and len(out)==9 and all(value=='TransactionFailure' for _,value in out)
   snap=owner.snapshot();a=json.loads(snap.attempts[0]);assert snap.sequence==1 and snap.state=='TERMINAL_UNCERTAIN_PENDING' and k.handles=={}
   assert a['acknowledged_streams']==list(t.STREAMS[:index]) and k.bytes()[stream+'.jsonl'].endswith(b'\n')
   queued.append({'stream':stream,'phase':phase,'all9_workers_denied_and_finished':True,'sequence':1,'received_streams':a['acknowledged_streams'],'full_target_record_retained':True})
  for action in ('physical_close','physical_append','owner_register'):
   k=Kernel();current=[];seen=[]
   with k.install():
    owner=make(k);session=owner._session
    if stream=='receipt_ack':receipt=owner.register_intent(intent())
    def hook(kind):
     if kind.startswith('write:'):current[:]=[kind[6:]]
     match=kind=='write:'+stream+'.jsonl' if phase=='write' else kind=='sync:'+stream+'.jsonl' if phase=='file_sync' else kind=='sync:store' and current==[stream+'.jsonl']
     if match:
      try:
       if action=='physical_close':session.close()
       elif action=='physical_append':session.append_and_acknowledge('membership',b'{}',expected_sequence=1,previous_record_sha256=t.ZERO)
       else:owner.register_intent(intent(2))
       seen.append('RETURNED')
      except t.TransactionFailure:seen.append(len(k.handles))
    k.hook=hook
    try:
     if stream=='receipt_ack':owner.confirm_receipt(confirmation(receipt))
     else:owner.register_intent(intent())
     raise AssertionError('Reentrant writer returned')
    except t.TransactionFailure:pass
    snap=owner.snapshot();a=json.loads(snap.attempts[0]);assert seen==[9] and k.handles=={} and snap.state=='TERMINAL_UNCERTAIN_PENDING' and snap.sequence==1
    # An owner-level reentry does not falsely erase the physical ack that the
    # separate session subsequently returns; session-level reentry denies it.
    expected=list(t.STREAMS[:index+1] if action=='owner_register' else t.STREAMS[:index]);assert a['acknowledged_streams']==expected
    reentries.append({'stream':stream,'phase':phase,'action':action,'received':a['acknowledged_streams'],'handles_closed_after_callback':True})
calls=[]
class Key(str):
 def __new__(cls,collision):o=str.__new__(cls,'B-FOREIGN');o.collision=collision;return o
 def __hash__(self):calls.append('hash');return hash(self.collision)
 def __eq__(self,other):calls.append('eq');return False
 def __ne__(self,other):calls.append('ne');return True
def change(valid,pos,deleted,mode):
 fields=list(valid)
 if mode=='foreign_key':
  key=Key(fields[(pos+1)%len(fields)]);out={(key if i==pos else k):v for i,(k,v) in enumerate(valid.items())}
 else:out=dict(valid);out[fields[pos]]=True
 for i in range(deleted):out['B-DELETE-'+str(i)]=None
 for i in range(deleted):del out['B-DELETE-'+str(i)]
 calls.clear();return out
identities=[]
for target in ('root',*f.LAYOUT):
 for pos in range(5):
  for mode,deleted in (('foreign_key',0),('foreign_key',256),('bool_scalar',0)):
   k=Kernel()
   with k.install():
    directory=f._LinuxDirectory('/home/store',1100)
    if target=='root':directory.root_identity=change(directory.root_identity,pos,deleted,mode)
    else:
     original=directory.create
     def altered_create(name):
      value=original(name)
      return change(value,pos,deleted,mode) if name==target else value
     directory.create=altered_create
    try:f._PhysicalSession(directory,ident(1),t._canonical(run()));raise AssertionError('Malformed identity accepted')
    except (ValueError,t.TransactionFailure):pass
    assert calls==[] and k.handles=={}
    if target=='root':assert k.bytes()=={}
    else:assert k.bytes()[target]==b''
   identities.append({'boundary':target,'field_position':pos,'mode':mode,'deleted_slots':deleted,'custom_hooks':0,'known_handles_closed':True})
assert len(queued)==12 and len(reentries)==36 and len(identities)==105
(R/'concurrency-and-identity-results.json').write_text(json.dumps({'queued_failures':queued,'swallowed_reentries':reentries,'identity_validation':identities,'all_workers_finished':True,'scope':'Bounded simulated physical callbacks/descriptor reports only; no actual Linux/thread-external storage qualification.'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'queued_cases':12,'completed_workers':108,'reentries':36,'identity_cases':105,'custom_hooks':0},indent=2))
