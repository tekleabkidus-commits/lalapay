from pathlib import Path
import sys,json,threading
from datetime import datetime,timezone
from dataclasses import asdict
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
from composition_owner import DisabledCompositionOwner,CompositionOwnerFailure
from test_composition_profile import CompositionTests
from test_producer_journal import MemoryBackend
from test_native_metadata import InertAdapter
from test_run_lifecycle import InertEffects

def reproduce(plane):
 inputs=CompositionTests().inputs(plane);clock_entered=threading.Event();clock_release=threading.Event();dispatch_entered=threading.Event();clock_calls=0;seen=[];results={}
 def clock():
  nonlocal clock_calls
  clock_calls+=1
  if clock_calls==1:
   clock_entered.set()
   if not clock_release.wait(timeout=4):raise AssertionError('B test gate timed out')
  return 100.
 class ObservedOwner(DisabledCompositionOwner):
  def _dispatch(self,operation,*,cleanup=False):
   # Passive dispatch-entry instrumentation: keep the candidate's already
   # selected operation and all original lock/dispatch logic unchanged.
   seen.append({'run_is_none_at_dispatch_entry':self._run is None,'construction_busy':self._busy,'operation_name':operation.__name__})
   dispatch_entered.set()
   return super()._dispatch(operation,cleanup=cleanup)
 backend=MemoryBackend();o=ObservedOwner(clock=clock,wall_clock_ms=lambda:1000000,utc_clock=lambda:datetime(2026,9,9,tzinfo=timezone.utc),backend=backend,effects=InertEffects(),native_adapter=InertAdapter(inputs['native']))
 def create():
  try:o.create(**inputs);results['create']='returned'
  except Exception as e:results['create']=type(e).__name__+':'+str(e)
 def teardown():
  try:results['teardown_return']=o.begin_teardown();results['teardown']='returned'
  except Exception as e:results['teardown']=type(e).__name__+':'+str(e)
 creator=threading.Thread(target=create);creator.start();assert clock_entered.wait(timeout=2)
 caller=threading.Thread(target=teardown);caller.start();assert dispatch_entered.wait(timeout=2)
 assert o._run is None and creator.is_alive() and caller.is_alive()
 clock_release.set()
 creator.join(timeout=3);caller.join(timeout=3);assert not creator.is_alive() and not caller.is_alive()
 snapshot=asdict(o.snapshot())
 assert results=={'create':'returned','teardown':'CompositionOwnerFailure:COMPOSITION_FAILED_OR_UNCERTAIN'}
 assert snapshot['construction']=='INERT_GRAPH_CREATED' and snapshot['phase']=='CLEANUP_PENDING' and snapshot['failed'] and len(backend.lines)==0
 assert all(closed and not pending for _,closed,_,pending in snapshot['channels'])
 assert o._registry._active is not None and o._registry._pending
 # Same call made after construction follows the real method and is rejected
 # because PRECHECK cannot enter orderly teardown.
 try:o.begin_teardown();raise AssertionError('ordinary PRECHECK teardown accepted')
 except CompositionOwnerFailure:pass
 assert o.snapshot().failed and o.snapshot().phase=='CLEANUP_PENDING'
 return {'plane':plane,'during_construction_results':results,'first_dispatch':seen[0],'snapshot_after_returned_teardown':snapshot,'audit_records_before_control':0,'nonracing_same_call_denied_and_revoked':True,'all_workers_completed':True,'scope':'Inert constructor-clock barrier and passive dispatch-entry observation only'}

if __name__=='__main__':
 rows=[reproduce(plane) for plane in ('local','ci')]
 (R/'exact-race-retest.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'both_planes_queued_teardown_now_denied_and_revoked':True,'ordinary_postcreate_PRECHECK_call_denies':True,'all_workers_completed':True}))
