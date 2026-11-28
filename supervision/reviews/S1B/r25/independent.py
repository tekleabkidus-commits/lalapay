from pathlib import Path
import sys,json,threading
from dataclasses import replace
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
from native_metadata import *
from object_format import ExpectedBinding,CLASSES
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
def plan(plane='ci'):
 run='b'*32;root='/b-inert';launches=[];resources=[]
 for i,(consumer,(uid,phase,namespace,item,kind)) in enumerate(NATIVE.items(),1):
  lease=ResourceIdentity(format(i*2,'032x'),'lease',run,uid,f'{root}/{run}/leases/{consumer.replace(".","-")}/private')
  family=ResourceIdentity(format(i*2+1,'032x'),'native-family',run,uid,None)
  expected=ExpectedBinding(plane,namespace,item,run,CLASSES[namespace,item],2800000,CONTRACT_SHA256)
  launches.append(NativeLaunch(format(i+20,'032x'),expected,consumer,uid,phase,kind,NativeProfile(consumer,'1'*64,'2'*64,'3'*64),lease,family));resources.extend([lease,family])
 for i,(kind,path) in enumerate([('network',None),('tmpfs',f'{root}/{run}'),('trust-context',f'{root}/{run}/public-trust')],10):resources.append(ResourceIdentity(format(i,'032x'),kind,run,1100,path))
 return NativePlan(plane,run,CONTRACT_SHA256,root,100.,1900.,1000000,2800000,4300,55,tuple(launches),tuple(resources))
class Audit:
 def __init__(self):self.events=[];self.hook=None
 def append_and_sync(self,e):
  self.events.append(dict(e))
  if self.hook:self.hook(e)
class Adapter:
 def __init__(self,p):self.p=p;self.calls=[];self.leases={};self.transform=lambda kind,value:value
 def publish_metadata(self,l):
  self.calls.append(('publish',l.consumer));v=LeaseObservation(SCOPE,l.lease,9,int(l.lease.resource_id,16)+300,l.uid,0o400,0o700,1,True,True,True,True);v=self.transform('lease',v);self.leases[l.consumer]=v;return v
 def observe_lease_metadata(self,l):self.calls.append(('observe',l.consumer));return self.leases[l.consumer]
 def launch_metadata(self,l):
  self.calls.append(('launch',l.consumer));return self.transform('process',ProcessObservation(SCOPE,l.family,7000+int(l.launch_id,16),91,l.uid,l.uid,self.p.launcher_pid,self.p.launcher_start_ticks,l.profile.executable_sha256,l.profile.public_arguments_sha256,l.profile.native_policy_sha256,True,True,True,True))
 def remove_metadata(self,r,p,l):self.calls.append(('remove',r.resource_id));return self.transform('removal',RemovalObservation(SCOPE,r,True,True))
class Fixture:
 def __init__(self,plane='ci'):
  self.p=plan(plane);self.now=100.;self.wall=1000000;self.phase='CERTIFICATE_ISSUE';self.audit=Audit();self.adapter=Adapter(self.p)
  self.c=NativeMetadataController(self.p,clock=lambda:self.now,wall_clock_ms=lambda:self.wall,phase=lambda:self.phase,audit=self.audit,adapter=self.adapter)
 def through(self):
  for l in self.p.launches:
   self.phase=l.phase;self.c.publish(l);self.c.launch(l)
   if l.consumer!='tls.server':self.c.retire(l)
  self.phase='TEST';self.c.check_boundary();return self
class Liar(str):
 def __eq__(self,other):return True
 def __ne__(self,other):return False

if __name__=='__main__':
 positive=[]
 for plane in ('local','ci'):
  f=Fixture(plane).through();assert [f.c.state(l) for l in f.p.launches]==['RETIRED','RETIRED','RUNNING']
  f.phase='TEARDOWN';f.c.retire(f.p.launches[2]);f.c.revoke();f.now=float('nan');f.wall=-1;f.c.cleanup();f.c.cleanup()
  assert f.c.status=='INERT_NATIVE_CLEANUP_ACKNOWLEDGED' and len(f.c._removed)==9
  assert len([x for x in f.adapter.calls if x[0]=='remove'])==9
  assert [e['sequence'] for e in f.audit.events]==list(range(1,len(f.audit.events)+1))
  try:f.c.publish_material();raise AssertionError('material allowed')
  except FixtureExecutionDisabled:pass
  positive.append({'plane':plane,'three_lifecycles':True,'exactly_nine_removals':True,'cleanup_without_valid_clock':True,'no_material':True,'audit_events':len(f.audit.events)})
 dump('positive-results.json',positive)
 audit_cases=[]
 mapping={'publish_pre':('lease.publish','INERT_PENDING_BEFORE_ADAPTER_NO_MATERIAL'),'publish_post':('lease.publish','INERT_METADATA_VALIDATED_PENDING_FINAL_CHECKS'),'launch_pre':('native.launch','INERT_PENDING_BEFORE_ADAPTER_NO_PROCESS'),'launch_post':('native.launch','INERT_IDENTITY_VALIDATED_PENDING_FINAL_CHECKS'),'retire_pre':('resource.remove','INERT_REMOVAL_PENDING'),'retire_post':('resource.remove','INERT_ABSENCE_ACKNOWLEDGED_NO_ACTUAL_REMOVAL'),'cleanup_final':('native.cleanup','INERT_SUBSET_ACKNOWLEDGED_NOT_RUN_DESTROYED')}
 for plane in ('local','ci'):
  for boundary,(operation,outcome) in mapping.items():
   f=Fixture(plane);l=f.p.launches[0]
   if boundary.startswith(('launch','retire')):f.c.publish(l)
   if boundary.startswith('retire'):f.c.launch(l)
   if boundary=='cleanup_final':f.c.revoke()
   def once(e):
    if (e['operation'],e['outcome'])==(operation,outcome):f.audit.hook=None;raise RuntimeError('B-INERT-RETAINED-APPEND-ERROR')
   f.audit.hook=once
   try:
    if boundary.startswith('publish'):f.c.publish(l)
    elif boundary.startswith('launch'):f.c.launch(l)
    elif boundary.startswith('retire'):f.c.retire(l)
    else:f.c.cleanup()
    raise AssertionError('fault missing')
   except NativeMetadataFailure:pass
   assert f.c.status=='CLEANUP_PENDING';retained=dict(f.audit.events[-1]);offset=len(f.audit.events);f.c.cleanup();following=f.audit.events[offset:]
   assert retained['sequence']==following[0]['sequence'] and f.c.status=='INERT_NATIVE_CLEANUP_ACKNOWLEDGED'
   audit_cases.append({'plane':plane,'boundary':boundary,'retained_failed_append':retained,'first_cleanup_event':following[0],'sequence_reused':True,'final_status':f.c.status})
 dump('audit-sequence-counterexamples.json',audit_cases)
 identities=[]
 for kind in ('lease','process','removal'):
  for field in ('resource_id','kind','run_id','owner_uid','path'):
   f=Fixture();l=f.p.launches[0];seen=[]
   if kind=='process':f.c.publish(l)
   def transform(observation_kind,v):
    if observation_kind!=kind:return v
    carrier='family' if kind=='process' else 'resource';r=getattr(v,carrier);bad=replace(r,**{field:Liar('B-FOREIGN-'+field)})
    assert getattr(bad,field).__class__ is Liar and str(getattr(bad,field))!=''+str(getattr(r,field))
    seen.append({'registered_field':getattr(r,field),'supplied_field':str(getattr(bad,field)),'field_type':'Liar(str): equality true, inequality false'})
    return replace(v,**{carrier:bad})
   f.adapter.transform=transform
   if kind=='lease':f.c.publish(l);assert f.c.state(l)=='LEASE_STAGED'
   elif kind=='process':f.c.launch(l);assert f.c.state(l)=='RUNNING'
   else:f.c.revoke();f.c.cleanup();assert f.c.status=='INERT_NATIVE_CLEANUP_ACKNOWLEDGED' and len(f.c._removed)==9
   identities.append({'observation':kind,'nested_field':field,'accepted':True,'state':f.c.state(l),'status':f.c.status,'observations':seen})
 dump('nested-identity-counterexamples.json',identities)
 negative=[]
 # Plain wrong values remain rejected; the bug is nested scalar validation before equality.
 for kind in ('lease','process','removal'):
  for field in ('resource_id','kind','run_id','owner_uid','path'):
   f=Fixture();l=f.p.launches[0]
   if kind=='process':f.c.publish(l)
   def wrong(k,v):
    if k!=kind:return v
    carrier='family' if kind=='process' else 'resource';return replace(v,**{carrier:replace(getattr(v,carrier),**{field:'B-FOREIGN-'+field})})
   f.adapter.transform=wrong
   try:
    if kind=='lease':f.c.publish(l)
    elif kind=='process':f.c.launch(l)
    else:f.c.revoke();f.c.cleanup()
    raise AssertionError('plain wrong value accepted')
   except NativeMetadataFailure:pass
   assert f.c.status=='CLEANUP_PENDING';negative.append({'observation':kind,'field':field,'plain_wrong_value_denied':True})
 dump('identity-negative-controls.json',negative)
 # Audit uint64 exhaustion and one-use concurrent publication remain bounded.
 f=Fixture();f.c._sequence=2**64-1
 try:f.c.publish(f.p.launches[0]);raise AssertionError('exhaustion allowed')
 except NativeMetadataFailure:pass
 assert f.audit.events==[] and f.adapter.calls==[]
 f=Fixture();results=[]
 def publish():
  try:f.c.publish(f.p.launches[0]);results.append('staged')
  except NativeMetadataFailure:results.append('denied')
 workers=[threading.Thread(target=publish) for _ in range(12)]
 for t in workers:t.start()
 for t in workers:t.join(timeout=2);assert not t.is_alive()
 assert results.count('staged')==1 and results.count('denied')==11 and f.c.status=='CLEANUP_PENDING'
 assert f.adapter.calls==[('publish','tls.issuer')]
 dump('independent-results.json',{'positive_full_metadata_runs':2,'audit_sequence_counterexamples':len(audit_cases),'nested_identity_counterexamples':len(identities),'plain_wrong_identity_controls':len(negative),'uint64_exhaustion_denied_before_adapter':True,'concurrent_publications':12,'successful_publications':1,'all_workers_completed':True,'scope':'Inert native metadata only; no actual filesystem/process/material effects'})
 print(json.dumps({'positive_runs':2,'audit_sequence_counterexamples':len(audit_cases),'nested_identity_counterexamples':len(identities),'plain_wrong_identity_controls':len(negative),'concurrent_publications':12,'successes':1}))
