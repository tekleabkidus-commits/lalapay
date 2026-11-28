from memory_oracle import *
import builtins,copy
hooks=[]
class HookKey:
 def __hash__(self):hooks.append('hash');return hash(self.collision)
 def __eq__(self,other):hooks.append('eq');return False
 def __ne__(self,other):hooks.append('ne');return True
 def __str__(self):hooks.append('str');return 'B-KEY'
 def __repr__(self):hooks.append('repr');return 'B-KEY'
class TextKey(HookKey,str):
 def __new__(cls):return str.__new__(cls,'B-KEY')
def table(valid,position,deleted,kind):
 fields=list(valid);key=kind();key.collision=fields[(position+1)%len(fields)];p={(key if i==position else k):valid[k] for i,k in enumerate(fields)}
 for i in range(deleted):p['B-DELETE-'+str(i)]=None
 for i in range(deleted):del p['B-DELETE-'+str(i)]
 hooks.clear();return p
def attempt(boundary,transform,stream='membership'):
 store=Store();clock=Clock();owner=None;called=False
 try:
  if boundary=='run':owner=t.TransactionCoordinator(h.ident(1),transform(h.run()),storage=store,clock=clock)
  else:
   owner,store,clock=make(store=store,clock=clock)
   if boundary=='intent':store.expected[1]=h.intent();owner.register_intent(transform(h.intent()))
   elif boundary=='clock':
    p=transform({'clock_epoch_id':h.ident(3),'monotonic_ns':clock.now});owner._clock=lambda:p;register(owner,store,1)
   elif boundary=='confirmation':receipt=register(owner,store,1);owner.confirm_receipt(transform(h.confirmation(receipt)))
   else:
    store.ack_hook=lambda ack:transform(ack) if ack['stream']==stream else ack
    finish(owner,store,1)
  called=True
 except t.TransactionFailure:pass
 assert not called and store.violations==[]
 if boundary=='run':assert store.opens==clock.calls==0
 else:
  snap=pending(owner,store);assert snap.state=='TERMINAL_UNCERTAIN_PENDING' and store.closes==1
  if boundary=='intent':assert snap.sequence==0 and store.requests==[]
  elif boundary=='clock':assert snap.sequence==1 and store.requests==[]
  elif boundary=='confirmation':assert snap.sequence==1 and len(store.requests)==3 and not json.loads(snap.attempts[0])['receipt_confirmed']
  else:assert json.loads(snap.attempts[0])['acknowledged_streams']==list(STREAMS[:STREAMS.index(stream)])
 return len(store.requests)
sizes={'run':10,'intent':4,'confirmation':2,'clock':2,'ack':10};keycases=[]
for boundary,size in sizes.items():
 for pos in range(size):
  for kind in (HookKey,TextKey):
   for deleted in (0,16,64,256):
    writes=attempt(boundary,lambda valid:table(valid,pos,deleted,kind));assert hooks==[]
    keycases.append({'boundary':boundary,'position':pos,'type':kind.__name__,'deleted_slots':deleted,'hooks':0,'writes_before_rejection':writes})
wrongkeys=[]
for boundary,size in sizes.items():
 for pos in range(size):
  def change(valid):return {('B-WRONG-FIELD' if i==pos else k):v for i,(k,v) in enumerate(valid.items())}
  writes=attempt(boundary,change);wrongkeys.append({'boundary':boundary,'position':pos,'writes':writes})
class ForeignValue:
 def __eq__(self,other):hooks.append('eq');return True
 def __str__(self):hooks.append('str');return 'B-VALUE'
ackfields=('namespace_id','run_id','owner_token','store_id','stream','sequence','previous_record_sha256','record_sha256','bytes_appended','status');acks=[]
for stream in STREAMS:
 for field in ackfields:
  for mode in ('wrong_builtin','foreign','bool'):
   def change(valid):
    p=dict(valid);value=p[field];p[field]=value+1 if mode=='wrong_builtin' and type(value) is int else 'WRONG' if mode=='wrong_builtin' else ForeignValue() if mode=='foreign' else True;return p
   hooks.clear();writes=attempt('ack',change,stream);assert hooks==[];acks.append({'stream':stream,'field':field,'mode':mode,'writes':writes,'foreign_hooks':0})
def sparse(p):
 fields=list(p);p={k:p[k] for k in reversed(fields)}
 for i in range(256):p['B-DELETE-'+str(i)]=None
 for i in range(256):del p['B-DELETE-'+str(i)]
 return p
positive=[]
for plane in ('local','ci'):
 run_input=sparse(h.run(plane));store=Store();clock=Clock();owner=t.TransactionCoordinator(h.ident(1),run_input,storage=store,clock=lambda:sparse(clock()));store.ack_hook=sparse
 for n,family in enumerate(t.FAMILIES,1):
  value=sparse(dict(h.intent(n),family=family));store.expected[n]=dict(value);receipt=owner.register_intent(value);store.offered=receipt;value.clear();run_input.clear()
  done=owner.confirm_receipt(sparse(h.confirmation(receipt)));snap=pending(owner,store)
  assert json.loads(snap.attempts[-1])['intent']==store.expected[n] and snap.original_run_metadata==encode(h.run(plane)) and done.sequence==n
 assert len(store.requests)==52 and snap.sequence==13;positive.append({'plane':plane,'families':13,'all5_boundaries_sparse':True,'writes':52,'originals_owned_after_clear':True})
loss=[]
for scenario in ('wrong_operation','wrong_hash','replayed_after_complete','replayed_against_new_offer','dropped_offer_then_new_id','dropped_confirmation_response'):
 owner,store,clock=make();receipt=register(owner,store,1)
 if scenario in ('replayed_after_complete','replayed_against_new_offer','dropped_confirmation_response'):owner.confirm_receipt(h.confirmation(receipt))
 if scenario=='replayed_against_new_offer':register(owner,store,2)
 count=len(store.requests);prior=copy.deepcopy(store.raw);before=owner.snapshot()
 try:
  if scenario=='wrong_operation':owner.confirm_receipt(dict(h.confirmation(receipt),operation_id=h.ident(999)))
  elif scenario=='wrong_hash':owner.confirm_receipt(dict(h.confirmation(receipt),receipt_sha256='f'*64))
  elif scenario=='dropped_offer_then_new_id':owner.register_intent(h.intent(2))
  else:owner.confirm_receipt(h.confirmation(receipt))
  raise AssertionError('Receipt misuse returned')
 except t.TransactionFailure:pass
 snap=pending(owner,store);assert store.raw==prior and len(store.requests)==count and snap.sequence==before.sequence and snap.attempts==before.attempts
 loss.append({'scenario':scenario,'retained_writes':count,'terminal':True,'original_attempts_unchanged':True})
owner,store,clock=make();receipt=register(owner,store,1);owner.confirm_receipt(h.confirmation(receipt));finish(owner,store,2)
assert owner.snapshot().state=='READY_FOR_PUBLIC_INTENT' and store.pending is not None
saved=(builtins.open,Path.open,Path.read_bytes,Path.read_text);reads=[]
def deny(*args,**kwargs):reads.append(True);raise AssertionError('Unexpected reference read')
builtins.open=Path.open=Path.read_bytes=Path.read_text=deny
try:
 o,s,c=make();r,d=finish(o,s,1);denials=0
 for value in (r,t.BookkeepingReceipt(b'{}','f'*64,h.ident(42),1,effect_authority='FORGED'),None):
  try:o.execute_effect(value)
  except t.TransactionExecutionUnavailable:denials+=1
 assert denials==3 and reads==[]
finally:builtins.open,Path.open,Path.read_bytes,Path.read_text=saved
assert len(keycases)==224 and len(wrongkeys)==28 and len(acks)==120
(R/'validation-controls-results.json').write_text(json.dumps({'foreign_key_cases':keycases,'wrong_plain_field_cases':wrongkeys,'ack_field_cases':acks,'sparse_positive_runs':positive,'receipt_loss_and_replay':loss,'post_return_delivery_loss_unobservable_next_distinct_metadata_permitted':True,'guarded_reference_reads':reads,'executor_denials':denials,'scope':'Stable builtin payloads; no transactional snapshot under caller mutation, independent acknowledgment trust or actual resource/delivery authority.'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'foreign_key_cases':len(keycases),'wrong_plain_fields':len(wrongkeys),'ack_field_cases':len(acks),'sparse_positive_runs':positive,'receipt_loss_and_replay_cases':len(loss),'reads':reads,'effect_denials':denials},indent=2))
