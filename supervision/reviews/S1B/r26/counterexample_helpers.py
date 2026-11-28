from pathlib import Path
import sys,json,base64,threading,hashlib
R=Path(__file__).resolve().parent; sys.path.insert(0,str(R/'candidate-fixture'))
from run_lifecycle import DisabledRunController,RunDescriptor,LaunchIdentity,RunRegistry,LifecycleFailure,UIDS,NATIVE_GRANTS
from precheck import CONTRACT_SHA256,FixtureExecutionDisabled
from object_format import CLASSES,UnverifiedRecord
from protocol import Channel,Principal,MessageEvidence,SOCKET_GRANTS,PHASES
def dump(n,v): (R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
class Audit:
 def __init__(self): self.events=[]; self.hook=None
 def append_and_sync(self,e):
  self.events.append(dict(e))
  if self.hook: self.hook(e)
class Effects:
 def __init__(self): self.calls=[]; self.hook=None
 def call(self,*args):
  self.calls.append(args)
  if self.hook:self.hook(*args)
 def enter_phase(self,d,p):self.call('enter',p)
 def leave_phase(self,d,p):self.call('leave',p)
 def destroy_and_verify(self,d):self.call('destroy','TEARDOWN')
class Fixture:
 def __init__(self,plane='ci'):
  self.now=100.;self.wall=1000000;self.audit=Audit();self.effects=Effects();self.registry=RunRegistry();self.tickets={}
  self.d=RunDescriptor(plane,'a'*32,CONTRACT_SHA256,100.,1900.,1000000,2800000,tuple(LaunchIdentity(n,u,'1'*64,'2'*64) for n,u in UIDS.items()))
  self.run=DisabledRunController(self.d,registry=self.registry,clock=lambda:self.now,wall_clock_ms=lambda:self.wall,audit=self.audit,effects=self.effects)
 def raw(self,t):
  e=t.expected
  return json.dumps(dict(format='LPFXENC1',reference=e.reference,**{'class':e.class_id},run_id=e.run_id,object_version=1,expires_at_unix_ms=e.expires_at_unix_ms,contract_sha256=e.contract_sha256,nonce_b64=base64.b64encode(t.nonce_counter.to_bytes(12,'big')).decode(),ciphertext_b64=base64.b64encode(b'B-INERT-UNENCRYPTED').decode(),tag_b64=base64.b64encode(b'B'*16).decode())).encode()
 def at(self,target):
  for phase in PHASES[1:9]:
   self.run.advance(phase)
   if phase in ('CERTIFICATE_ISSUE','INITDB'):
    for key in CLASSES:
     if key[0].startswith('database-tls-')==(phase=='CERTIFICATE_ISSUE'):
      t=self.run.reserve_object(*key);self.tickets[key]=t;self.run.stage_unverified(t,self.raw(t))
   if phase==target:return self
  if target=='TEARDOWN':self.run.begin_teardown();return self
  raise AssertionError(target)
 def channel(self):
  d=self.d
  c=Channel(plane=d.plane,run_id=d.run_id,principal=Principal('db.provision',4203,1103,1103,55,'3'*64),started=d.started_monotonic,deadline=d.deadline_monotonic,clock=lambda:self.now,phase=lambda:self.run.phase,audit=Audit())
  peer=MessageEvidence(4203,1103,1103,55,'3'*64,live_pidfd=True,fixed_real_effective_saved_ids=True,no_capabilities_or_elevation=True,custody_profile_verified=True)
  request=dict(version=1,run_id=d.run_id,request_seq=1,reference=self.tickets[('database-bootstrap','password')].expected.reference,operation='read',correlation_id='b-inert-1')
  response={k:v for k,v in request.items() if k!='operation'};response.update(outcome='OK',value=base64.b64encode(b'B-INERT').decode())
  return c,peer,json.dumps(request).encode(),json.dumps(response).encode()

