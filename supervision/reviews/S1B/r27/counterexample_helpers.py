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

