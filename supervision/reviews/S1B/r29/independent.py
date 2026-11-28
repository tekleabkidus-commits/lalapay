from pathlib import Path
import sys,json,hashlib,threading
from datetime import datetime,timezone,timedelta
from dataclasses import replace
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
from test_producer_journal import ProducerJournalTests,catalog_context,lifecycle_event
from test_native_metadata import plan,InertAdapter
from producer_journal import ProducerJournal,ProducerJournalFailure,BoundProducerSink
from producer_events import BEGIN,PENDING,validate_event
from protocol import Principal,Channel,MessageEvidence,ProtocolFailure
from native_metadata import NativeMetadataController,NativeMetadataFailure
from run_lifecycle import DisabledRunController,RunRegistry,LifecycleFailure
from test_run_lifecycle import descriptor,InertEffects
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
class Backend:
 def __init__(self):self.lines=[];self.attempts=0;self.fault=None;self.hook=None
 def append_and_fsync(self,line):
  self.attempts+=1
  if self.fault=='before':raise RuntimeError('B-INERT-BEFORE')
  if self.fault=='partial':self.lines.append(line[:41]);raise RuntimeError('B-INERT-PARTIAL')
  self.lines.append(bytes(line))
  if self.hook:self.hook(line)
  if self.fault=='after':raise RuntimeError('B-INERT-AFTER')
class Fixture:
 def __init__(self):
  self.p=plan();self.context=catalog_context(self.p);self.now=100.;self.utc=datetime(2026,9,9,tzinfo=timezone.utc);self.failures=[];self.backend=Backend()
  self.principals=tuple(Principal(n,6000+i,u,u,77,'a'*64) for i,(n,u) in enumerate({'db.provision':1103,'db.migrate':1104,'db.runtime':1105,'db.readonly':1106}.items()))
  self.j=ProducerJournal(self.context,principals=self.principals,clock=lambda:self.now,utc_clock=lambda:self.utc,backend=self.backend,on_failure=self.failures.append)
 def protocol(self,consumer='db.runtime',sequence=1,outcome=BEGIN,phase='TEST'):
  p=next(x for x in self.principals if x.consumer==consumer)
  ns={'db.provision':'database-bootstrap','db.migrate':'database-app-migrate','db.runtime':'database-app-rw','db.readonly':'database-app-ro'}[consumer]
  return dict(run_id=self.p.run_id,consumer=consumer,pid=p.pid,uid=p.uid,phase=phase,reference=self.context.reference(ns,'password'),sequence=sequence,correlation_id='b-inert-'+str(sequence),**{'class':'postgresql-connection-credential'},observed_monotonic=100.,operation='read',outcome=outcome)
 def native(self,sequence=1):
  l=self.p.launches[0]
  return dict(scope='INERT_NATIVE_METADATA_NO_LEASE_OR_PROCESS',run_id=self.p.run_id,plane=self.p.plane,contract_sha256=self.p.contract_sha256,phase='CERTIFICATE_ISSUE',operation='lease.publish',outcome='INERT_PENDING_BEFORE_ADAPTER_NO_MATERIAL',sequence=sequence,last_valid_monotonic=100.,last_valid_unix_ms=1000000,launch_id=l.launch_id,consumer=l.consumer,uid=l.uid,reference=l.expected.reference,class_id=l.expected.class_id,resource_id=l.lease.resource_id,resource_kind='lease')
 def rows(self):return [json.loads(x) for x in self.backend.lines]

# Reuse submitted composition setup to collect actual accepted producer traces;
# independent assertions below inspect field preservation and every family meaning.
traces=[];corpus=[]
for plane in ('local','ci'):
 h=ProducerJournalTests();h.integration(plane);rows=[json.loads(line) for line in h.backend.lines]
 original_bytes=[json.dumps(row['original_event'],sort_keys=True,separators=(',',':'),allow_nan=False).encode() for row in rows]
 assert len(rows)>80 and {r['producer_family'] for r in rows}=={'protocol','lifecycle','native'}
 assert all(r['meaning']['actor']=='NOT_ADDED' for r in rows)
 assert not any('pid' in r['original_event'] for r in rows if r['producer_family']=='native')
 assert not any(r['original_event']['operation'] in {'encrypt_object','decrypt_object','native.identity'} for r in rows)
 for r in rows:
  if r['producer_family']=='native':assert r['meaning']['completion']=='INERT_SUBSET_ONLY'
  if r['producer_family']=='protocol':assert r['meaning']['completion']=='PENDING_NOT_DELIVERY'
  if r['producer_family']!='protocol':assert r['producer_attempt_id']==r['original_event']['sequence'] and r['protocol_request_id'] is None
  else:assert r['protocol_request_id']==r['original_event']['sequence'] and r['producer_attempt_id'] is None
 traces.append({'plane':plane,'records':len(rows),'by_family':{family:sum(x['producer_family']==family for x in rows) for family in ('protocol','lifecycle','native')},'exact_source_event_stream_verified_by_composed_capture':True,'original_event_stream_sha256':hashlib.sha256(b'\n'.join(original_bytes)).hexdigest(),'no_added_actor_crypto_pid_or_delivery':True})
 if plane=='ci':corpus=rows
dump('actual-producer-traces.json',traces)

# Interleave all six bindings. Request IDs repeat only for their own two stages;
# producer attempt gaps and global IDs retain separate meanings.
f=Fixture();items=[('lifecycle',lifecycle_event()),('native',f.native())]
for consumer in ('db.provision','db.migrate','db.runtime','db.readonly'):
 phase='PROVISION' if consumer=='db.provision' else 'TEST';items.extend([('protocol.'+consumer,f.protocol(consumer,1,BEGIN,phase)),('protocol.'+consumer,f.protocol(consumer,1,PENDING,phase))])
items.extend([('lifecycle',lifecycle_event(sequence=4)),('native',f.native(sequence=7))])
for name,e in items:f.j.sink(name).append_and_sync(e)
rows=f.rows();assert [(r['producer_id'],r['original_event']) for r in rows]==items
assert [r['journal_global_id'] for r in rows]==list(range(1,13))
assert [(r['producer_id'],r['producer_attempt_id'],r['unobserved_producer_attempts_before']) for r in rows if r['producer_family']!='protocol']==[('lifecycle',1,0),('native',1,0),('lifecycle',4,2),('native',7,5)]
dump('six-sink-interleaving.json',rows)

faults=[]
for fault in ('before','partial','after','post-clock'):
 f=Fixture();f.backend.fault=fault if fault!='post-clock' else None
 if fault=='post-clock':f.backend.hook=lambda line:setattr(f,'now',float('nan'))
 try:f.j.sink('lifecycle').append_and_sync(lifecycle_event());raise AssertionError('fault not raised')
 except ProducerJournalFailure:pass
 retained=list(f.backend.lines);f.now=100.;f.backend.fault=None;f.backend.hook=None
 for name in ('lifecycle','native','protocol.db.provision','protocol.db.migrate','protocol.db.runtime','protocol.db.readonly'):
  try:f.j.sink(name).append_and_sync({});raise AssertionError('terminal sink resumed')
  except ProducerJournalFailure as e:assert str(e)=='PRODUCER_JOURNAL_DISABLED'
 assert f.j.disabled and f.backend.lines==retained and f.backend.attempts==1 and len(f.failures)==1 and f.j._global_sequence==1
 faults.append({'fault':fault,'backend_attempts':1,'global_id_burned':1,'retained_lengths':[len(x) for x in retained],'retained_sha256':[hashlib.sha256(x).hexdigest() for x in retained],'all_six_sinks_terminal':True,'callback_count':1})
dump('terminal-fault-controls.json',faults)

# Concurrent writers must reject while the failure callback is still held.
f=Fixture();f.backend.fault='partial';entered=threading.Event();release=threading.Event();callback_codes=[];errors=[]
def callback(code):callback_codes.append(code);entered.set();release.wait(timeout=4)
f.j._on_failure=callback
def write(name):
 try:f.j.sink(name).append_and_sync(lifecycle_event())
 except ProducerJournalFailure as e:errors.append(str(e))
first=threading.Thread(target=write,args=('lifecycle',),daemon=True);first.start();assert entered.wait(timeout=2)
workers=[threading.Thread(target=write,args=(name,)) for name in ('native','protocol.db.provision','protocol.db.migrate','protocol.db.runtime','protocol.db.readonly','lifecycle')]
for t in workers:t.start()
for t in workers:t.join(timeout=1);assert not t.is_alive()
assert first.is_alive() and not release.is_set() and errors==['PRODUCER_JOURNAL_DISABLED']*6
release.set();first.join(timeout=2);assert not first.is_alive() and len(callback_codes)==1 and f.backend.attempts==1
dump('concurrent-failure-control.json',{'six_other_writers_denied_while_callback_active':True,'initial_writer_still_alive_before_release':True,'callback_count':1,'backend_attempts':1,'all_workers_completed':True})

# Bound callback reentry: it sees disabled before acquiring another producer state.
f=Fixture();f.backend.fault='after';callback_results=[]
def callback_reentry(code):
 callback_results.append(code)
 try:f.j.sink('native').append_and_sync(f.native())
 except ProducerJournalFailure as e:callback_results.append(str(e))
 raise RuntimeError('B-INERT-CALLBACK-ERROR')
f.j._on_failure=callback_reentry
try:f.j.sink('lifecycle').append_and_sync(lifecycle_event());raise AssertionError('failure missing')
except ProducerJournalFailure:pass
assert callback_results==['PRODUCER_JOURNAL_FAILED_OR_UNCERTAIN','PRODUCER_JOURNAL_DISABLED'] and f.backend.attempts==1
dump('callback-reentry-control.json',{'results':callback_results,'callback_exception_contained':True,'backend_attempts':1})

# All actual emitted event shapes reject every extra/missing field, without
# filtering source records. Distinct shape signatures include operation/outcome.
shapes={}
for row in corpus:
 e=row['original_event'];signature=(row['producer_family'],e['operation'],e['outcome'],tuple(sorted(e)))
 shapes.setdefault(signature,row)
schema_checks=[]
f=Fixture()
for signature,row in shapes.items():
 e=row['original_event'];family=row['producer_family'];principal=None
 if family=='protocol':principal=next(p for p in f.principals if p.consumer==e['consumer']);e=dict(e,pid=principal.pid)
 assert validate_event(e,context=f.context,family=family,principal=principal)==e
 cases=[('extra-'+k,dict(e,**{k:'B-INERT-UNKNOWN'})) for k in ('value','ciphertext','claimed_actor','completion')]
 cases += [('missing-'+k,{n:v for n,v in e.items() if n!=k}) for k in e]
 for label,bad in cases:
  try:validate_event(bad,context=f.context,family=family,principal=principal);raise AssertionError('schema mutation allowed')
  except Exception as exc:assert type(exc).__name__=='ProducerEventFailure' and str(exc)=='PRODUCER_EVENT_INVALID'
 schema_checks.append({'family':family,'operation':e['operation'],'outcome':e['outcome'],'mutations_denied':len(cases)})
dump('actual-shape-schema-controls.json',schema_checks)

# Independent channel threads share global ordering while reaching the complete
# 64-request bound on each channel. Request65 denies without another append.
f=Fixture();errors=[];channel_stats=[]
def channel_work(consumer):
 try:
  p=next(p for p in f.principals if p.consumer==consumer)
  ch=Channel(plane=f.p.plane,run_id=f.p.run_id,principal=p,started=100.,deadline=1900.,clock=lambda:100.,phase=lambda:'TEST',audit=f.j.sink('protocol.'+consumer))
  peer=MessageEvidence(p.pid,p.uid,p.gid,p.start_ticks,p.executable_sha256,live_pidfd=True,fixed_real_effective_saved_ids=True,no_capabilities_or_elevation=True,custody_profile_verified=True)
  import base64
  for seq in range(1,65):
   src=f.protocol(consumer,seq);req=dict(version=1,run_id=f.p.run_id,request_seq=seq,reference=src['reference'],operation='read',correlation_id=src['correlation_id']);ch.begin(json.dumps(req).encode(),peer)
   resp={k:v for k,v in req.items() if k!='operation'};resp.update(outcome='OK',value=base64.b64encode(b'B-INERT').decode());assert ch.finish_inert_exchange(json.dumps(resp).encode())==b'B-INERT'
  req['request_seq']=65
  try:ch.begin(json.dumps(req).encode(),peer);raise AssertionError('request65 allowed')
  except ProtocolFailure:pass
  channel_stats.append({'consumer':consumer,'completed_requests':64,'request65_denied':True,'channel_closed':ch.closed})
 except Exception as exc:errors.append(type(exc).__name__+':'+str(exc))
workers=[threading.Thread(target=channel_work,args=(c,)) for c in ('db.runtime','db.migrate','db.readonly')]
for t in workers:t.start()
for t in workers:t.join(timeout=4);assert not t.is_alive()
assert errors==[] and len(f.backend.lines)==384 and not f.j.disabled
rows=f.rows();assert [r['journal_global_id'] for r in rows]==list(range(1,385))
for c in ('db.runtime','db.migrate','db.readonly'):assert [r['protocol_request_id'] for r in rows if r['producer_id']=='protocol.'+c]==[n for n in range(1,65) for _ in range(2)]
dump('threaded-channel-controls.json',{'records':384,'channels':channel_stats,'global_ids_exact1_to384':True,'all_workers_completed':True,'scope':'Inert Channel metadata only; overall fixture failure notification remains composition responsibility'})

# Cleanup attempts through the failed shared sink cannot mark either controller done.
cleanup=[]
for family in ('lifecycle','native'):
 f=Fixture();f.backend.fault='partial'
 if family=='native':controller=NativeMetadataController(f.p,clock=lambda:100.,wall_clock_ms=lambda:1000000,phase=lambda:'CERTIFICATE_ISSUE',audit=f.j.sink('native'),adapter=InertAdapter(f.p));operation=lambda:controller.publish(f.p.launches[0]);finish=controller.cleanup
 else:controller=DisabledRunController(descriptor(),registry=RunRegistry(),clock=lambda:100.,wall_clock_ms=lambda:1000000,audit=f.j.sink('lifecycle'),effects=InertEffects());operation=lambda:controller.advance('AUDIT_READY');finish=controller.finish_cleanup
 try:operation();raise AssertionError('fault missing')
 except (NativeMetadataFailure,LifecycleFailure):pass
 retained=list(f.backend.lines);f.backend.fault=None
 try:finish();raise AssertionError('failed sink cleanup acknowledged')
 except (NativeMetadataFailure,LifecycleFailure):pass
 status=controller.status if family=='native' else controller.phase;assert status=='CLEANUP_PENDING' and f.backend.lines==retained and f.backend.attempts==1
 cleanup.append({'family':family,'state':'CLEANUP_PENDING','uncertain_bytes_unchanged':True,'backend_attempts':1})
dump('failed-sink-cleanup-controls.json',cleanup)
dump('independent-results.json',{'actual_composed_trace_counts':traces,'six_sink_interleaved_records':12,'terminal_faults':4,'concurrent_callback_writers':6,'shape_count':len(shapes),'schema_mutations_denied':sum(x['mutations_denied'] for x in schema_checks),'threaded_channel_records':384,'failed_sink_cleanup_controls':2,'scope':'Inert producer compatibility only; no material/runtime/backend creation'})
print(json.dumps({'trace_records':[r['records'] for r in traces],'six_sink_records':12,'terminal_faults':4,'shapes':len(shapes),'schema_mutations':sum(x['mutations_denied'] for x in schema_checks),'threaded_records':384,'cleanup_pending_controls':2}))
