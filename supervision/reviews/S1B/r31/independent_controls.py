from pathlib import Path
import sys,json,hashlib
from dataclasses import asdict,replace
from datetime import datetime,timezone
from unittest.mock import patch
R=Path(__file__).resolve().parent;P=R.parents[3];sys.path.insert(0,str(R/'candidate-fixture'))
from test_composition_owner import OwnerTests
from test_composition_profile import CompositionTests
from test_producer_journal import MemoryBackend
from test_native_metadata import InertAdapter
from test_run_lifecycle import InertEffects
from composition_owner import DisabledCompositionOwner,CompositionOwnerFailure
from precheck import FixtureExecutionDisabled
from object_format import CLASSES
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
def revoked(o):
 s=o.snapshot();assert s.failed and s.phase=='CLEANUP_PENDING' and all(closed and not pending for _,closed,_,pending in s.channels)
 assert s.whole_run_cleanup=='UNAVAILABLE_NOT_VERIFIED' and o._registry._active is not None and o._registry._pending;return s
positive=[]
for plane in ('local','ci'):
 for phase in ('PROVISION','TEST'):
  h=OwnerTests();o=h.owner(plane);h.through(phase);ids=(o._registry,o._journal,o._run,o._native,tuple(o._channels.values()),tuple(o._journal._sinks.values()))
  o.begin_teardown();assert o.snapshot().phase=='TEARDOWN' and not o.snapshot().failed
  h.exchange('db.provision','database-bootstrap');o.retire_native_metadata('tls.server');o.revoke();revoked(o)
  assert o.cleanup_native_subset()=='INERT_NATIVE_CLEANUP_ACKNOWLEDGED';revoked(o)
  assert o._native._removed=={x.resource_id for x in h.inputs['native'].resources}
  for operation in (o.finish_cleanup,o._run.finish_cleanup):
   try:operation();raise AssertionError('whole cleanup succeeded')
   except (FixtureExecutionDisabled,RuntimeError):pass
  revoked(o)
  try:o.create(**h.inputs);raise AssertionError('graph replaced')
  except CompositionOwnerFailure:pass
  assert ids==(o._registry,o._journal,o._run,o._native,tuple(o._channels.values()),tuple(o._journal._sinks.values()))
  positive.append({'plane':plane,'start':phase,'orderly_admin_exchange':True,'native_nine_acknowledged':True,'whole_run_pending':True,'same_graph_and_registry_retained':True})
dump('orderly-subset-controls.json',positive)

# Synchronous reentry is swallowed by the dependency, but the guarded fault
# counter must still fail the outside operation, including an already-failed run.
reentry=[]
for cleanup in (False,True):
 for surface in (('clock','utc','backend','native') if cleanup else ('clock','wall','utc','backend','effects','native')):
  inputs=CompositionTests().inputs();gate={'active':False};seen=[];backend=MemoryBackend();effects=InertEffects();adapter=InertAdapter(inputs['native']);holder={}
  def reenter():
   if not gate['active']:return
   try:holder['owner'].revoke()
   except CompositionOwnerFailure as e:seen.append(str(e))
  def clock():
   if surface=='clock':reenter()
   return 100.
  def wall():
   if surface=='wall':reenter()
   return 1000000
  def utc():
   if surface=='utc':reenter()
   return datetime(2026,9,9,tzinfo=timezone.utc)
  o=DisabledCompositionOwner(clock=clock,wall_clock_ms=wall,utc_clock=utc,backend=backend,effects=effects,native_adapter=adapter);holder['owner']=o;o.create(**inputs)
  if cleanup:o.revoke()
  elif surface=='native':
   from test_run_lifecycle import raw_record
   for phase in ('AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE'):o.advance(phase)
   t=o.reserve_object('database-tls-issuer','private-key');o.stage_unverified(t,raw_record(t))
  if surface=='backend':backend.hook=lambda *args:reenter()
  elif surface=='effects':effects.hook=lambda *args:reenter()
  elif surface=='native':adapter.hook=lambda *args:reenter()
  gate['active']=True
  try:
   if cleanup:o.cleanup_native_subset()
   elif surface=='native':o.publish_native_metadata('tls.issuer')
   else:o.advance('AUDIT_READY')
   raise AssertionError('swallowed reentry survived')
  except CompositionOwnerFailure:pass
  gate['active']=False;revoked(o);assert seen==['COMPOSITION_REENTRY_DENIED']
  assert not any(json.loads(line)['original_event']['operation']=='native.cleanup' for line in backend.lines)
  reentry.append({'prior_failed_cleanup':cleanup,'surface':surface,'nested_errors':seen,'outer_denied':True,'whole_graph_revoked':True})
dump('guarded-reentry-controls.json',reentry)

# Fresh profile input can be retried before claim; once construction reaches
# individual channel creation, every possible failure position remains sealed.
partial=[]
import composition_owner as module
original_channel=module.Channel
for failure_index in range(4):
 h=OwnerTests();o=h.owner(create=False);created=[]
 def constructor(**kwargs):
  if len(created)==failure_index:raise RuntimeError('B-INERT-PARTIAL-CHANNEL-CONSTRUCTION')
  result=original_channel(**kwargs);created.append(result);return result
 with patch.object(module,'Channel',side_effect=constructor):
  try:o.create(**h.inputs);raise AssertionError('partial construction succeeded')
  except CompositionOwnerFailure:pass
 assert o.snapshot().construction=='PARTIAL_CONSTRUCTION_FAILED';revoked(o);assert all(c.closed and c.pending is None for c in created)
 try:o.create(**h.inputs);raise AssertionError('partial owner resumed')
 except CompositionOwnerFailure:pass
 partial.append({'failure_at_channel_index':failure_index,'constructed_channels':len(created),'all_closed':True,'registry_claim_pending':True,'replacement_denied':True})
dump('partial-construction-controls.json',partial)

# Request exhaustion on one client revokes another pending client through owner
# callbacks without requiring a failed journal append.
h=OwnerTests();o=h.owner();h.through('TEST')
for seq in range(1,65):h.exchange('db.runtime','database-app-rw',seq)
raw,peer,response=h.frames('db.readonly','database-app-ro');o.begin_request('db.readonly',raw,peer);before=len(h.backend.lines)
raw65,peer65,_=h.frames('db.runtime','database-app-rw',65)
try:o.begin_request('db.runtime',raw65,peer65);raise AssertionError('request65 accepted')
except CompositionOwnerFailure:pass
revoked(o)
try:o.finish_inert_exchange('db.readonly',response);raise AssertionError('other pending response returned')
except CompositionOwnerFailure:pass
assert len(h.backend.lines)==before and not o._journal.disabled
dump('cross-channel-exhaustion-control.json',{'completed_requests':64,'request65_denied':True,'other_pending_response_denied':True,'whole_graph_revoked':True,'no_invalid_request_audit_append':True,'journal_still_healthy_for_inert_subset_only':True})

# Independently recheck the explicit protected-original/archive preservation
# claims. This reads hashes only; no unchanged application/source suite runs.
baseline=P/'evidence/documentation-1.0.1/before-sha256.json';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(baseline)=='883725c415b0511d2b11c6f86910a90c726505f95c5e011d13564c7e65cd252d'
protected=json.loads(baseline.read_text());count=0
for root,files in protected['roots'].items():
 for name,expected in files.items():
  path=(P/root/name).resolve();assert path.is_relative_to(P.resolve()) and sha(path)==expected;count+=1
assert count==3463
archives=[]
for name,expected in {'LalaPay-Implementation-Playbook-1.0.1.zip':'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b','LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip':'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d','LalaPay-1.0.1-Live-Handoffs-and-Validation-20260909T040010.zip':'c6c0f11d998f3f64fdc1d5cd59cd9d86ff922271823a7aff96b81f53a2a00d0a'}.items():
 path=P/'outputs'/name;assert sha(path)==expected;archives.append({'name':name,'sha256':expected})
dump('protected-preservation.json',{'baseline_sha256':sha(baseline),'protected_originals_verified':count,'archives_verified':archives,'scope':'Read-only hash preservation; companion contents not re-reviewed or claimed to contain later handoffs'})
dump('independent-results.json',{'orderly_subset_controls':len(positive),'guarded_reentry_controls':len(reentry),'partial_construction_boundaries':len(partial),'cross_client_exhaustion_control':True,'protected_originals_verified':count,'held_archives_verified':len(archives),'scope':'Inert owner integration and read-only preservation; construction race separately reported'})
print(json.dumps({'orderly_subset':len(positive),'reentry':len(reentry),'partial_construction':len(partial),'cross_client_exhaustion':True,'protected_originals':count,'archives':len(archives)}))
