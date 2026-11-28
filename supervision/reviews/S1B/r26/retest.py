from counterexample_helpers import *
from protocol import ProtocolFailure
revocation=[]
for plane in ('local','ci'):
 for phase,pending in [('PROVISION',True),('TEARDOWN',True),('PROVISION',False),('TEST',False),('TEARDOWN',False)]:
  f=Fixture(plane).at(phase);c,peer,req,resp=f.channel()
  if pending:c.begin(req,peer)
  f.run.revoke()
  try:f.run.inspect_unverified(f.tickets[('database-bootstrap','password')],'db.provision');raise AssertionError('controller allowed revoked inspection')
  except LifecycleFailure:pass
  try:
   if not pending:c.begin(req,peer)
   else:c.finish_inert_exchange(resp)
   raise AssertionError('revoked channel accepted')
  except ProtocolFailure:pass
  assert f.run.revoked and f.run.phase=='CLEANUP_PENDING' and c.closed and c.pending is None and c.next_sequence==1
  revocation.append({'plane':plane,'prior_phase':phase,'pending_before_revocation':pending,'revoked':True,'phase_after_revocation':f.run.phase,'controller_inspection_denied':True,'channel_denied':True,'channel_closed':True,'next_sequence':c.next_sequence})
dump('revocation-retest.json',revocation)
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
  if e['operation']==operation and (outcome is None or e['outcome']==outcome):f.audit.hook=None;raise RuntimeError('B-INERT-APPEND-RETAINED-THEN-FAILED')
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
 retained=dict(f.audit.events[-1]);offset=len(f.audit.events);prefix=json.dumps(f.audit.events,sort_keys=True);f.run.finish_cleanup();following=f.audit.events[offset:]
 assert retained['sequence']+1==following[0]['sequence'] and f.run.phase=='DESTROYED'
 assert json.dumps(f.audit.events[:offset],sort_keys=True)==prefix
 ids=[e['sequence'] for e in f.audit.events];assert ids==sorted(set(ids))
 audit_cases.append({'boundary':boundary,'retained_failed_append':retained,'subsequent_cleanup':following,'sequence_reused':False,'original_retained_prefix_preserved':True,'final_phase':f.run.phase})
dump('audit-sequence-retest.json',audit_cases)
positive=[]
for plane in ('local','ci'):
 for phase in ('PROVISION','TEST'):
  for pending_transition in (False,True):
   if phase=='TEST' and pending_transition:continue
   f=Fixture(plane).at(phase);c,peer,req,resp=f.channel()
   if pending_transition:c.begin(req,peer)
   f.run.begin_teardown()
   if not pending_transition:c.begin(req,peer)
   assert c.finish_inert_exchange(resp)==b'B-INERT' and not c.closed and not f.run.revoked and f.run.phase=='TEARDOWN'
   f.run.revoke();f.now=float('nan');f.wall=-1;f.run.finish_cleanup();assert f.run.phase=='DESTROYED'
   positive.append({'plane':plane,'start':phase,'pending_transition':pending_transition,'orderly_admin_allowed':True,'cleanup_after_fault':True})
dump('positive-controls.json',positive)
extra=[]
f=Fixture();original=f.audit.append_and_sync
def before(e):raise RuntimeError('B-INERT-BEFORE-RETENTION')
f.audit.append_and_sync=before
try:f.run.advance('AUDIT_READY');raise AssertionError('fault missing')
except LifecycleFailure:pass
assert f.run._audit_sequence==1 and f.audit.events==[];f.audit.append_and_sync=original;f.run.finish_cleanup();assert [e['sequence'] for e in f.audit.events]==[2,3]
extra.append({'before_retention_burned_id':1,'retained_cleanup_ids':[2,3]})
f=Fixture();f.run.revoke()
for i in range(3):
 f.audit.hook=lambda e:(_ for _ in ()).throw(RuntimeError('B-INERT-RETAINED-UNCERTAIN'))
 try:f.run.finish_cleanup();raise AssertionError('fault missing')
 except LifecycleFailure:pass
 assert f.run.phase=='CLEANUP_PENDING' and f.run._audit_sequence==i+1
f.audit.hook=None;f.run.finish_cleanup();assert [e['sequence'] for e in f.audit.events]==[1,2,3,4,5]
extra.append({'repeated_cleanup_failures':3,'unique_retained_ids':[1,2,3,4,5]})
f=Fixture();f.run._audit_sequence=2**64-2;f.audit.hook=lambda e:(_ for _ in ()).throw(RuntimeError('B-INERT-LAST-ID-UNCERTAIN'))
try:f.run.advance('AUDIT_READY');raise AssertionError('fault missing')
except LifecycleFailure:pass
f.audit.hook=None
try:f.run.finish_cleanup();raise AssertionError('exhausted cleanup allowed')
except LifecycleFailure:pass
assert f.run.phase=='CLEANUP_PENDING' and len(f.audit.events)==1 and f.audit.events[0]['sequence']==2**64-1 and f.effects.calls==[]
extra.append({'last_id_burned':2**64-1,'cleanup_exhaustion_stays_pending':True,'adapter_effects':0})
dump('additional-controls.json',extra)
dump('independent-results.json',{'exact_revocation_repros_now_denied':len(revocation),'exact_uncertain_append_repros_unique':len(audit_cases),'orderly_admin_controls':len(positive),'additional_sequence_controls':len(extra),'scope':'Inert lifecycle repair only; no material/runtime operation'})
print(json.dumps({'revocation_denials':len(revocation),'audit_reuse_closed':len(audit_cases),'positive_orderly_admin':len(positive),'extra_sequence_controls':len(extra)}))
