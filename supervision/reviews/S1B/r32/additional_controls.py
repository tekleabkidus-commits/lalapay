from pathlib import Path
import sys,json,threading
from dataclasses import asdict
from datetime import datetime,timezone
from unittest.mock import patch
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import composition_owner as module
from composition_owner import DisabledCompositionOwner,CompositionOwnerFailure
from test_composition_profile import CompositionTests
from test_composition_owner import OwnerTests
from test_producer_journal import MemoryBackend
from test_native_metadata import InertAdapter
from test_run_lifecycle import InertEffects
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
failed=[]
for plane in ('local','ci'):
 for fault in ('preclaim_clock','postclaim_channel'):
  i=CompositionTests().inputs(plane);entered=threading.Event();release=threading.Event();dispatched=threading.Event();calls=0;results={};observations=[];channels=[];backend=MemoryBackend()
  def clock():
   global calls
   calls+=1
   if calls==1:
    entered.set()
    if not release.wait(timeout=4):raise RuntimeError('B-GATE-TIMEOUT')
    if fault=='preclaim_clock':raise RuntimeError('B-PRECLAIM-FAULT')
   return 100.
  class ObservedOwner(DisabledCompositionOwner):
   def _dispatch(self,operation,*,cleanup=False):
    observations.append({'run_is_none':self._run is None,'busy':self._busy});dispatched.set();return super()._dispatch(operation,cleanup=cleanup)
  o=ObservedOwner(clock=clock,wall_clock_ms=lambda:1000000,utc_clock=lambda:datetime(2026,9,9,tzinfo=timezone.utc),backend=backend,effects=InertEffects(),native_adapter=InertAdapter(i['native']))
  original=module.Channel
  def channel(**kwargs):
   if fault=='postclaim_channel' and len(channels)==2:raise RuntimeError('B-POSTCLAIM-FAULT')
   result=original(**kwargs);channels.append(result);return result
  def create():
   try:o.create(**i);results['create']='returned'
   except CompositionOwnerFailure as e:results['create']=str(e)
  def teardown():
   try:o.begin_teardown();results['teardown']='returned'
   except CompositionOwnerFailure as e:results['teardown']=str(e)
  with patch.object(module,'Channel',side_effect=channel):
   creator=threading.Thread(target=create);caller=threading.Thread(target=teardown);creator.start()
   try:
    assert entered.wait(timeout=2);caller.start();assert dispatched.wait(timeout=2);assert observations==[{'run_is_none':True,'busy':True}]
   finally:
    release.set();creator.join(timeout=3)
    if caller.ident is not None:caller.join(timeout=3)
  assert not creator.is_alive() and not caller.is_alive()
  assert results=={'create':'COMPOSITION_CONSTRUCTION_REJECTED','teardown':'COMPOSITION_GRAPH_UNAVAILABLE'}
  s=o.snapshot();assert backend.lines==[]
  if fault=='preclaim_clock':assert s.construction=='NOT_CREATED' and s.channels==() and o._registry._active is None
  else:assert s.construction=='PARTIAL_CONSTRUCTION_FAILED' and s.phase=='CLEANUP_PENDING' and s.failed and o._registry._pending and o._registry._active is not None and len(channels)==2 and all(c.closed for c in channels)
  failed.append({'plane':plane,'fault':fault,'results':results,'snapshot':asdict(s),'all_workers_completed':True,'audit_records':0})
dump('failed-construction-queue-controls.json',failed)
positive=[]
for plane in ('local','ci'):
 for phase in ('PROVISION','TEST'):
  h=OwnerTests();o=h.owner(plane,create=False)
  try:o.begin_teardown();raise AssertionError('uncreated teardown returned')
  except CompositionOwnerFailure as e:assert str(e)=='COMPOSITION_GRAPH_UNAVAILABLE'
  assert o._registry._active is None and o.snapshot().construction=='NOT_CREATED'
  o.create(**h.inputs);h.through(phase);o.begin_teardown();assert o.snapshot().phase=='TEARDOWN' and not o.snapshot().failed
  h.exchange('db.provision','database-bootstrap');o.revoke();assert o.snapshot().phase=='CLEANUP_PENDING' and o._registry._pending
  positive.append({'plane':plane,'start':phase,'precreate_denied_without_claim':True,'orderly_admin_allowed':True,'revocation_retains_claim':True})
dump('orderly-controls.json',positive)
# Queue valid teardown behind a real PROVISION -> TEST transition. The operation
# must inspect TEST under the same owner lock and then execute orderly teardown.
queued=[]
for plane in ('local','ci'):
 h=OwnerTests();o=h.owner(plane);h.through('PROVISION');entered=threading.Event();release=threading.Event();seen=threading.Event();results={};clock=o._clock;dispatch=o._dispatch;first=True
 def gated_clock():
  global first
  if first:
   first=False;entered.set()
   if not release.wait(timeout=4):raise RuntimeError('B-PHASE-GATE-TIMEOUT')
  return clock()
 def observed_dispatch(operation,*,cleanup=False):
  if threading.current_thread().name=='B-queued-teardown':seen.set()
  return dispatch(operation,cleanup=cleanup)
 o._clock=gated_clock;o._dispatch=observed_dispatch
 def advance():
  try:o.advance('TEST');results['advance']='returned'
  except CompositionOwnerFailure as e:results['advance']=str(e)
 def teardown():
  try:o.begin_teardown();results['teardown']='returned'
  except CompositionOwnerFailure as e:results['teardown']=str(e)
 advancer=threading.Thread(target=advance);caller=threading.Thread(target=teardown,name='B-queued-teardown');advancer.start()
 try:
  assert entered.wait(timeout=2);caller.start();assert seen.wait(timeout=2)
 finally:
  release.set();advancer.join(timeout=3)
  if caller.ident is not None:caller.join(timeout=3)
 assert not advancer.is_alive() and not caller.is_alive() and results=={'advance':'returned','teardown':'returned'}
 assert o.snapshot().phase=='TEARDOWN' and not o.snapshot().failed;h.exchange('db.provision','database-bootstrap')
 queued.append({'plane':plane,'results':results,'final_phase':'TEARDOWN','admin_exchange_allowed':True,'all_workers_completed':True})
dump('queued-valid-transition-controls.json',queued)
dump('additional-results.json',{'failed_constructor_queue_cases':len(failed),'precreate_and_orderly_controls':len(positive),'valid_queued_transition_cases':len(queued),'all_workers_completed':True,'scope':'Inert race repair; no operational teardown'})
print(json.dumps({'failed_constructor_queues':len(failed),'orderly_controls':len(positive),'valid_queued_transitions':len(queued),'all_workers_completed':True}))
