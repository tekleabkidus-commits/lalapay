"""B's separate memory adapter and public-input helpers; no storage or effects."""
from pathlib import Path
import sys,json,hashlib,threading
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import transaction_coordinator as t
import test_transaction_coordinator as h
STREAMS=('membership','journal','expected_tip','receipt_ack');ZERO='0'*64
digest=lambda raw:hashlib.sha256(raw).hexdigest()
encode=lambda value:json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
class BStop(BaseException):pass
class Clock:
 def __init__(self):self.calls=0;self.cut=None;self.mode=None;self.hook=None;self.now=200_000_000_000
 def __call__(self):
  self.calls+=1
  if self.hook:self.hook(self.calls)
  p={'clock_epoch_id':h.ident(3),'monotonic_ns':self.now}
  if self.calls==self.cut:
   if self.mode=='runtime':raise RuntimeError('B clock unavailable')
   if self.mode=='keyboard':raise KeyboardInterrupt()
   if self.mode=='system':raise SystemExit()
   if self.mode=='base':raise BStop()
   if self.mode=='epoch':p['clock_epoch_id']=h.ident(99)
   if self.mode=='deadline':p['monotonic_ns']=h.run()['deadline_monotonic_ns']
   if self.mode=='before_start':p['monotonic_ns']=h.run()['started_monotonic_ns']-1
   if self.mode=='shape':p={'clock_epoch_id':p['clock_epoch_id'],'B-WRONG-KEY':self.now}
  return p
class Store:
 def __init__(self):
  self.lock=threading.RLock();self.pending=None;self.seen=set();self.active=False;self.opens=0;self.closes=0
  self.requests=[];self.records={s:[] for s in STREAMS};self.raw={s:b'' for s in STREAMS};self.produced=[];self.violations=[]
  self.cut=None;self.after_record=None;self.ack_hook=None;self.open_hook=None;self.close_hook=None;self.expected={};self.session=None
 def require(self,condition,reason):
  if not condition:self.violations.append(reason);raise AssertionError(reason)
 def open_new(self,namespace_id,run_metadata):
  with self.lock:
   self.opens+=1
   if self.pending is not None or self.active or json.loads(run_metadata)['run_id'] in self.seen:raise RuntimeError('B pending retained')
   self.pending=(namespace_id,bytes(run_metadata));self.seen.add(json.loads(run_metadata)['run_id']);self.active=True
   self.session=Session(self)
   if self.open_hook:self.open_hook(self.session)
   return self.session
class Session:
 def __init__(self,store):
  self.s=store;self.namespace_id=store.pending[0];self.run_id=json.loads(store.pending[1])['run_id'];self.owner_token=h.ident(700);self.store_id=h.ident(701);self.created_new=True
 def append_and_acknowledge(self,stream,record,*,expected_sequence,previous_record_sha256):
  s=self.s
  with s.lock:
   s.require(s.active and stream in STREAMS,'inactive or unknown stream');s.require(type(record) is bytes and record.endswith(b'\n') and len(record)<=8192,'record framing or bound')
   row=json.loads(record);s.require(encode(row)+b'\n'==record,'canonical bytes')
   s.require(set(row)=={'format','namespace_id','original_run','owner_token','declared_store_id','stream','sequence','previous_record_sha256','operation_id','resource_id','payload'},'record fields')
   prior=digest(s.records[stream][-1]) if s.records[stream] else ZERO
   s.require(row['format']=='LPFXTXN1' and row['namespace_id']==self.namespace_id and row['original_run']==json.loads(s.pending[1]),'original binding')
   s.require(row['owner_token']==self.owner_token and row['declared_store_id']==self.store_id and row['stream']==stream,'session binding')
   s.require(row['sequence']==expected_sequence==len(s.records[stream])+1 and row['previous_record_sha256']==previous_record_sha256==prior,'sequence or previous hash')
   value=s.expected[expected_sequence];s.require(row['operation_id']==value['operation_id'] and row['resource_id']==value['resource_id'],'intent identity')
   j=STREAMS.index(stream)
   s.require(all(len(s.records[x])==expected_sequence for x in STREAMS[:j]),'predecessors not retained')
   if stream=='membership':expected={'retained_run_id':self.run_id,'seen_run_reservation':'PENDING','family':value['family'],'public_intent_sha256':value['public_intent_sha256'],'journal_sequence':expected_sequence}
   elif stream=='journal':expected={'membership_record_sha256':digest(s.records['membership'][-1]),'family':value['family'],'public_intent_sha256':value['public_intent_sha256']}
   elif stream=='expected_tip':expected={'membership_record_sha256':digest(s.records['membership'][-1]),'journal_record_sha256':digest(s.records['journal'][-1]),'journal_sequence':expected_sequence,'tip_independence':'NOT_PROVEN'}
   else:expected={'receipt_sha256':s.offered.metadata_sha256,'caller_confirmation':'SUPPLIED_METADATA_ONLY','journal_record_sha256':digest(s.records['journal'][-1]),'tip_record_sha256':digest(s.records['expected_tip'][-1])}
   s.require(row['payload']==expected,'payload or predecessor link')
   s.requests.append((stream,record,expected_sequence));mode=s.cut[2] if s.cut and s.cut[:2]==(expected_sequence,stream) else None
   if mode=='before':raise RuntimeError('B before bytes')
   count=len(record)//2 if mode in ('partial','short_ack') else len(record);s.raw[stream]+=record[:count]
   if count==len(record):s.records[stream].append(record)
   if s.after_record:s.after_record(stream,expected_sequence)
   if mode=='partial':raise RuntimeError('B partial bytes')
   if mode=='after':raise RuntimeError('B acknowledgment unavailable')
   if mode=='keyboard':raise KeyboardInterrupt()
   if mode=='system':raise SystemExit()
   if mode=='base':raise BStop()
   ack={'namespace_id':self.namespace_id,'run_id':self.run_id,'owner_token':self.owner_token,'store_id':self.store_id,'stream':stream,'sequence':expected_sequence,'previous_record_sha256':prior,'record_sha256':digest(record),'bytes_appended':count,'status':'ACK_REPORTED'}
   s.produced.append(ack.copy())
   if mode=='lost':raise RuntimeError('B produced acknowledgment lost')
   if mode=='wrong':ack['record_sha256']='f'*64
   return s.ack_hook(ack) if s.ack_hook else ack
 def close(self):
  s=self.s
  with s.lock:
   s.closes+=1
   if s.close_hook:s.close_hook()
   s.active=False
def make(plane='ci',clock=None,store=None):
 store=Store() if store is None else store;clock=Clock() if clock is None else clock
 owner=t.TransactionCoordinator(h.ident(1),h.run(plane),storage=store,clock=clock);return owner,store,clock
def register(owner,store,n):
 value=h.intent(n);store.expected[n]=value;receipt=owner.register_intent(value);store.offered=receipt;return receipt
def finish(owner,store,n):
 receipt=register(owner,store,n);return receipt,owner.confirm_receipt(h.confirmation(receipt))
def pending(owner,store):
 snap=owner.snapshot();assert snap.pending_ownership and snap.effect_authority==snap.admission_authority=='NONE' and snap.tip_independence=='NOT_PROVEN' and snap.source_adoption=='NOT_ADOPTED' and len(snap.missing_integrations)==8
 assert store.pending is not None and store.seen=={h.ident(2)} and store.violations==[]
 return snap
