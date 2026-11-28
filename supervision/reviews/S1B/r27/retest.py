from counterexample_helpers import *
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
  assert f.c.status=='CLEANUP_PENDING';retained=dict(f.audit.events[-1]);offset=len(f.audit.events);prefix=json.dumps(f.audit.events,sort_keys=True);f.c.cleanup();following=f.audit.events[offset:]
  assert retained['sequence']+1==following[0]['sequence'] and f.c.status=='INERT_NATIVE_CLEANUP_ACKNOWLEDGED'
  assert json.dumps(f.audit.events[:offset],sort_keys=True)==prefix
  ids=[e['sequence'] for e in f.audit.events];assert ids==sorted(set(ids))
  audit_cases.append({'plane':plane,'boundary':boundary,'retained_failed_append':retained,'first_cleanup_event':following[0],'sequence_reused':False,'retained_prefix_preserved':True,'final_status':f.c.status})
dump('audit-sequence-retest.json',audit_cases)
identities=[]
for kind in ('lease','process','removal'):
 for field in ('resource_id','kind','run_id','owner_uid','path'):
  f=Fixture();l=f.p.launches[0];seen=[]
  if kind=='process':f.c.publish(l)
  def transform(observation_kind,v):
   if observation_kind!=kind:return v
   carrier='family' if kind=='process' else 'resource';r=getattr(v,carrier);bad=replace(r,**{field:Liar('B-FOREIGN-'+field)})
   seen.append({'registered_field':getattr(r,field),'supplied_field':str(getattr(bad,field)),'field_type':'original Liar(str)'})
   return replace(v,**{carrier:bad})
  f.adapter.transform=transform
  try:
   if kind=='lease':f.c.publish(l)
   elif kind=='process':f.c.launch(l)
   else:f.c.revoke();f.c.cleanup()
   raise AssertionError('foreign identity accepted')
  except NativeMetadataFailure:pass
  assert f.c.status=='CLEANUP_PENDING'
  if kind=='removal':assert f.c._removed==set()
  assert not any(e['operation']==('lease.publish' if kind=='lease' else 'native.launch' if kind=='process' else 'resource.remove') and ('VALIDATED' in e['outcome'] or 'ACKNOWLEDGED' in e['outcome']) for e in f.audit.events)
  identities.append({'observation':kind,'nested_field':field,'denied':True,'state':f.c.state(l),'status':f.c.status,'observations':seen})
dump('nested-identity-retest.json',identities)
class CountingLiar(str):
 calls=0
 def __eq__(self,other):CountingLiar.calls+=1;return True
 def __ne__(self,other):CountingLiar.calls+=1;return False
 __hash__=str.__hash__
extra=[]
for field in ('resource_id','kind','run_id','owner_uid','path'):
 f=Fixture();l=f.p.launches[0];f.c.publish(l);obs=f.adapter.leases[l.consumer];f.adapter.leases[l.consumer]=replace(obs,resource=replace(obs.resource,**{field:CountingLiar('B-FOREIGN-'+field)}));CountingLiar.calls=0
 try:f.c.launch(l);raise AssertionError('reobservation allowed')
 except NativeMetadataFailure:pass
 assert CountingLiar.calls==0 and f.c.status=='CLEANUP_PENDING' and not any(x[0]=='launch' for x in f.adapter.calls)
 extra.append({'surface':'lease_reobservation','field':field,'denied':True,'custom_equality_calls':0})
for surface in ('inventory','launch_lease','launch_family','expected_binding'):
 fields=('resource_id','kind','run_id','owner_uid','path') if surface!='expected_binding' else tuple(ExpectedBinding.__dataclass_fields__)
 for field in fields:
  p=plan();l=p.launches[0];v=CountingLiar('B-FOREIGN-'+field)
  if surface=='inventory':bad=replace(p,resources=(replace(p.resources[0],**{field:v}),)+p.resources[1:])
  else:
   part='lease' if surface=='launch_lease' else 'family' if surface=='launch_family' else 'expected'
   bad=replace(p,launches=(replace(l,**{part:replace(getattr(l,part),**{field:v})}),)+p.launches[1:])
  CountingLiar.calls=0
  try:bad.validate();raise AssertionError('foreign plan scalar accepted')
  except NativeMetadataFailure:pass
  assert CountingLiar.calls==0;extra.append({'surface':surface,'field':field,'denied':True,'custom_equality_calls':0})
for field,value in [('object_version',True),('expires_at_unix_ms',2800000.)]:
 p=plan();bad=replace(p,launches=(replace(p.launches[0],expected=replace(p.launches[0].expected,**{field:value})),)+p.launches[1:])
 try:bad.validate();raise AssertionError('numeric coercion accepted')
 except NativeMetadataFailure:pass
 extra.append({'surface':'expected_binding_numeric_coercion','field':field,'denied':True})
dump('additional-identity-controls.json',extra)
positive=[]
for plane in ('local','ci'):
 f=Fixture(plane)
 def cloned(kind,v):
  carrier='family' if kind=='process' else 'resource';r=getattr(v,carrier);copy=replace(r);assert copy is not r and copy==r;return replace(v,**{carrier:copy})
 f.adapter.transform=cloned;f.through();f.phase='TEARDOWN';f.c.retire(f.p.launches[2]);f.c.revoke();f.now=float('nan');f.wall=-1;f.c.cleanup();f.c.cleanup()
 assert f.c.status=='INERT_NATIVE_CLEANUP_ACKNOWLEDGED' and len(f.c._removed)==9 and len([x for x in f.adapter.calls if x[0]=='remove'])==9
 ids=[e['sequence'] for e in f.audit.events];assert ids==list(range(1,len(ids)+1))
 try:f.c.publish_material();raise AssertionError('material allowed')
 except FixtureExecutionDisabled:pass
 positive.append({'plane':plane,'independent_valid_observation_copies':True,'exactly_nine_removals':True,'cleanup_after_clock_fault':True,'material_denied':True})
dump('positive-controls.json',positive)
f=Fixture();f.c.revoke();seen=0
def partial(kind,v):
 global seen
 if kind=='removal':
  seen+=1
  if seen==6:raise RuntimeError('B-INERT-PARTIAL-CLEANUP')
 return v
f.adapter.transform=partial
try:f.c.cleanup();raise AssertionError('partial fault missing')
except NativeMetadataFailure:pass
assert f.c.status=='CLEANUP_PENDING' and len(f.c._removed)==5
completed=set(f.c._removed);prior_calls=list(f.adapter.calls);prefix=json.dumps(f.audit.events,sort_keys=True);count=len(f.audit.events);f.adapter.transform=lambda k,v:v;f.c.cleanup()
assert f.c.status=='INERT_NATIVE_CLEANUP_ACKNOWLEDGED' and len(f.c._removed)==9 and len(f.adapter.calls)==10
assert not any(rid in completed for op,rid in f.adapter.calls[len(prior_calls):]) and json.dumps(f.audit.events[:count],sort_keys=True)==prefix
dump('partial-cleanup-control.json',{'completed_before_failure':5,'completed_after_retry':9,'adapter_removal_attempts':10,'previously_completed_resources_not_repeated':True,'prior_audit_payloads_preserved':True})
f=Fixture();original=f.audit.append_and_sync;f.audit.append_and_sync=lambda e:(_ for _ in ()).throw(RuntimeError('B-INERT-BEFORE-RETENTION'))
try:f.c.publish(f.p.launches[0]);raise AssertionError('gap fault missing')
except NativeMetadataFailure:pass
assert f.c._sequence==1 and f.audit.events==[];f.audit.append_and_sync=original;f.c.cleanup();assert [e['sequence'] for e in f.audit.events]==list(range(2,21))
gap_ids=[e['sequence'] for e in f.audit.events]
f=Fixture();f.c._sequence=2**64-2;f.audit.hook=lambda e:(_ for _ in ()).throw(RuntimeError('B-INERT-LAST-ID'))
try:f.c.publish(f.p.launches[0]);raise AssertionError('last id fault missing')
except NativeMetadataFailure:pass
f.audit.hook=None
try:f.c.cleanup();raise AssertionError('exhausted cleanup allowed')
except NativeMetadataFailure:pass
assert f.c.status=='CLEANUP_PENDING' and len(f.audit.events)==1 and f.adapter.calls==[]
dump('sequence-controls.json',{'before_retention_burned_id':1,'retained_cleanup_ids':gap_ids,'last_uint64_id_burned':True,'exhaustion_keeps_cleanup_pending':True,'exhausted_adapter_calls':0})
dump('independent-results.json',{'exact_audit_repros_closed':len(audit_cases),'exact_foreign_identity_repros_denied':len(identities),'additional_identity_controls':len(extra),'positive_full_paths':len(positive),'partial_cleanup_control':True,'sequence_gap_exhaustion_controls':True,'scope':'Inert native metadata repair only'})
print(json.dumps({'audit_reuse_closed':len(audit_cases),'foreign_identities_denied':len(identities),'additional_identity_controls':len(extra),'positive_paths':len(positive),'partial_cleanup_and_sequence_controls':True}))
