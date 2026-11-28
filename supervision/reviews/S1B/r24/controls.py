from independent import *
from dataclasses import replace
controls=[]
for plane in ('local','ci'):
 for phase in ('PROVISION','TEST'):
  f=Fixture(plane).at(phase);f.run.begin_teardown();c,peer,req,resp=f.channel();c.begin(req,peer);assert c.finish_inert_exchange(resp)==b'B-INERT';assert not f.run.revoked
  f.run.revoke();f.now=float('nan');f.wall=-1;f.run.finish_cleanup();assert f.run.phase=='DESTROYED'
  controls.append({'plane':plane,'orderly_start':phase,'orderly_admin_channel_allowed':True,'cleanup_after_clock_failure':True})
faults=[]
for name,now,wall in [('mono-bool',True,1000000),('mono-nan',float('nan'),1000000),('mono-inf',float('inf'),1000000),('mono-overflow',10**400,1000000),('mono-backward',99.,1000000),('exact-expiry',1900.,2800000),('wall-bool',100.,True),('wall-backward',100.,999999),('wall-float',100.,1000000.),('clock-divergence',100.,1000002)]:
 f=Fixture().at('TEST');f.now=now;f.wall=wall
 try:f.run.inspect_unverified(f.tickets[('database-app-rw','password')],'db.runtime');raise AssertionError(name)
 except LifecycleFailure:pass
 assert f.run.revoked and f.run.phase=='CLEANUP_PENDING' and all(e['record'] is None for e in f.run._entries.values())
 f.now=100.;f.wall=1000000
 try:f.run.inspect_unverified(f.tickets[('database-app-rw','password')],'db.runtime');raise AssertionError('recovered')
 except LifecycleFailure:pass
 f.run.finish_cleanup();assert f.run.phase=='DESTROYED';faults.append(name)
effects=[]
for kind in ('leave','enter','destroy'):
 f=Fixture()
 if kind=='destroy':f.run.revoke()
 def fail(action,phase):
  if action==kind:raise RuntimeError('B-INERT-EFFECT-ERROR')
 f.effects.hook=fail
 try:
  if kind=='destroy':f.run.finish_cleanup()
  else:f.run.advance('AUDIT_READY')
  raise AssertionError('not failed')
 except LifecycleFailure as exc:assert str(exc)=='LIFECYCLE_FAILED_OR_UNCERTAIN'
 assert f.run.revoked and f.run.phase=='CLEANUP_PENDING'
 assert not any('ACKNOWLEDGED' in e['outcome'] for e in f.audit.events)
 effects.append({'kind':kind,'terminal':True,'no_acknowledgment_retained':True})
registry=RunRegistry();claimed=[];guard=threading.Lock()
def claim(i):
 try:token=registry.claim(format(i,'032x'))
 except LifecycleFailure:token=None
 with guard:claimed.append((i,token))
workers=[threading.Thread(target=claim,args=(i,)) for i in range(1,17)]
for t in workers:t.start()
for t in workers:t.join(timeout=2);assert not t.is_alive()
assert sum(token is not None for i,token in claimed)==1
i,token=next((i,t) for i,t in claimed if t is not None);registry.cleanup_pending(token)
try:registry.claim('f'*32);raise AssertionError('pending permitted')
except LifecycleFailure:pass
registry.destroyed(token)
try:registry.claim(format(i,'032x'));raise AssertionError('reuse permitted')
except LifecycleFailure:pass
registry.claim('f'*32)
dump('control-results.json',{'orderly_admin_cleanup_controls':controls,'terminal_clock_faults':faults,'effect_failures':effects,'concurrent_registry_attempts':16,'successful_claims':1,'old_run_reuse_denied':True,'all_workers_completed':True})
print(json.dumps({'orderly_admin_cleanup_controls':len(controls),'clock_faults':len(faults),'effect_failures':len(effects),'registry_attempts':16,'successful_claims':1}))
