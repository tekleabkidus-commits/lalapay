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

if __name__=='__main__':
 matrix=[]
 for plane in ('local','ci'):
  for phase in ('CERTIFICATE_ISSUE','INITDB','TLS_START','TLS_VERIFIED','PROVISION','TEST','TEARDOWN'):
   keys=[k for k in CLASSES if phase!='CERTIFICATE_ISSUE' or k[0].startswith('database-tls-')]
   for key in keys:
    for consumer in UIDS:
     f=Fixture(plane).at(phase);expected=(*key,consumer,phase) in SOCKET_GRANTS|NATIVE_GRANTS
     try:result=f.run.inspect_unverified(f.tickets[key],consumer);allowed=True;assert type(result) is UnverifiedRecord
     except LifecycleFailure:allowed=False;assert f.run.revoked
     assert allowed==expected,(plane,phase,key,consumer,expected)
     matrix.append({'plane':plane,'phase':phase,'key':key,'consumer':consumer,'allowed':allowed})
 dump('grant-matrix.json',matrix);assert len(matrix)==896 and sum(x['allowed'] for x in matrix)==24

 revocation=[]
 for plane in ('local','ci'):
  for phase,pending in [('PROVISION',True),('TEARDOWN',True),('PROVISION',False),('TEST',False),('TEARDOWN',False)]:
   f=Fixture(plane).at(phase);c,peer,req,resp=f.channel()
   if pending:c.begin(req,peer)
   f.run.revoke()
   try:f.run.inspect_unverified(f.tickets[('database-bootstrap','password')],'db.provision');raise AssertionError('controller allowed revoked inspection')
   except LifecycleFailure:pass
   if not pending:c.begin(req,peer)
   value=c.finish_inert_exchange(resp)
   assert f.run.revoked and f.run.phase=='TEARDOWN' and value==b'B-INERT' and not c.closed
   revocation.append({'plane':plane,'prior_phase':phase,'pending_before_revocation':pending,'revoked':f.run.revoked,'phase_after_revocation':f.run.phase,'controller_inspection_denied':True,'channel_returned_inert_response':True,'channel_closed':c.closed,'next_sequence':c.next_sequence})
 dump('revocation-counterexamples.json',revocation)

 audit_cases=[]
 for boundary in ('advance_attempt','advance_ack','reserve','stage','inspect','remove','cleanup_attempt','cleanup_ack'):
  f=Fixture();ticket=None
  if boundary in ('reserve','stage'):
   for phase in ('AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE'):f.run.advance(phase)
   if boundary=='stage':ticket=f.run.reserve_object('database-tls-server','private-key')
  elif boundary in ('inspect','remove'):f.at('TEST');ticket=f.tickets[('database-app-rw','password')]
  elif boundary.startswith('cleanup'):f.run.revoke()
  mapping={'advance_attempt':('phase.leave',None),'advance_ack':('phase.enter','INERT_EFFECT_ACKNOWLEDGED_PENDING_FINAL_CHECKS_NO_ISSUANCE'),'reserve':('object.reserve',None),'stage':('object.stage',None),'inspect':('object.inspect',None),'remove':('object.remove',None),'cleanup_attempt':('run.destroy','INERT_ATTEMPT_NO_ISSUANCE'),'cleanup_ack':('run.destroy','INERT_CLEANUP_ACKNOWLEDGED_NO_MATERIAL')}
  operation,outcome=mapping[boundary]
  def once(e):
   if e['operation']==operation and (outcome is None or e['outcome']==outcome):
    f.audit.hook=None;raise RuntimeError('B-INERT-APPEND-RETAINED-THEN-FAILED')
  f.audit.hook=once
  try:
   if boundary.startswith('advance'):f.run.advance('AUDIT_READY')
   elif boundary=='reserve':f.run.reserve_object('database-tls-server','private-key')
   elif boundary=='stage':f.run.stage_unverified(ticket,f.raw(ticket))
   elif boundary=='inspect':f.run.inspect_unverified(ticket,'db.runtime')
   elif boundary=='remove':f.run.remove_object(ticket)
   else:f.run.finish_cleanup()
   raise AssertionError('fault did not fire')
  except LifecycleFailure:pass
  assert f.run.phase=='CLEANUP_PENDING' and f.run.revoked
  retained=dict(f.audit.events[-1]);offset=len(f.audit.events);f.run.finish_cleanup();following=f.audit.events[offset:]
  assert retained['sequence']==following[0]['sequence'] and f.run.phase=='DESTROYED'
  audit_cases.append({'boundary':boundary,'retained_failed_append':retained,'subsequent_cleanup':following,'sequence_reused':True,'final_phase':f.run.phase})
 dump('audit-sequence-counterexamples.json',audit_cases)

 checks=[]
 for boundary in ('audit','effect'):
  f=Fixture();errors=[]
  def catch_reentry(*args):
   try:f.run.revoke()
   except LifecycleFailure as e:errors.append(str(e))
  if boundary=='audit':f.audit.hook=catch_reentry
  else:f.effects.hook=catch_reentry
  f.run.advance('AUDIT_READY')
  checks.append({'adapter':boundary,'caught_nested_errors':errors,'outer_phase':f.run.phase,'outer_revoked':f.run.revoked,'interpretation':'nested call rejected; trusted adapter swallowed it; no material or nested mutation'})
 dump('caught-reentry-observations.json',checks)
 dump('independent-results.json',{'matrix_cases':len(matrix),'allowed_exact_grants':24,'revocation_counterexamples':len(revocation),'retained_audit_sequence_counterexamples':len(audit_cases),'caught_reentry_observations':checks,'scope':'All fixed inert bytes and metadata; no material or runtime effects'})
 print(json.dumps({'matrix_cases':len(matrix),'allowed':24,'revocation_counterexamples':len(revocation),'audit_sequence_counterexamples':len(audit_cases)}))
