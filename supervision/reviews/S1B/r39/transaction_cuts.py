from memory_oracle import *
import copy
results=[]
faults=('before','partial','short_ack','after','lost','wrong','keyboard','system','base')
for plane in ('local','ci'):
 for completed in (0,2):
  for j,stream in enumerate(STREAMS):
   for fault in faults:
    owner,store,clock=make(plane)
    for n in range(1,completed+1):finish(owner,store,n)
    before=owner.snapshot();prior=dict(before.reported_stream_tips);store.cut=(completed+1,stream,fault);caught=None
    try:finish(owner,store,completed+1)
    except BaseException as e:caught=type(e)
    assert caught is {'keyboard':KeyboardInterrupt,'system':SystemExit,'base':BStop}.get(fault,t.TransactionFailure),(plane,completed,stream,fault,caught,store.violations)
    snap=pending(owner,store);attempt=json.loads(snap.attempts[-1]);assert snap.state=='TERMINAL_UNCERTAIN_PENDING' and snap.sequence==completed+1 and store.closes==1 and not store.active
    assert attempt['attempted_streams']==list(STREAMS[:j+1]) and attempt['acknowledged_streams']==list(STREAMS[:j])
    assert attempt['receipt_offered']==(stream=='receipt_ack') and not attempt['receipt_confirmed']
    assert len(store.requests)==completed*4+j+1
    for k,s in enumerate(STREAMS):
     assert dict(snap.reported_stream_tips)[s]==(digest(store.records[s][-1]) if k<j else prior[s])
     if k<=j:assert attempt['attempted_records'][s].encode()==store.requests[completed*4+k][1]
    record=attempt['attempted_records'][stream].encode();after_previous=b''.join(store.records[stream][:completed]);delta=store.raw[stream][len(after_previous):]
    assert delta==(b'' if fault=='before' else record[:len(record)//2] if fault in ('partial','short_ack') else record)
    raw=copy.deepcopy(store.raw);tip=snap.reported_stream_tips;seq=snap.sequence;requests=len(store.requests);events=snap.events
    store.cut=None
    for action in (lambda:owner.register_intent(h.intent(completed+1)),lambda:owner.register_intent(h.intent(63)),lambda:owner.confirm_receipt({'operation_id':h.ident(7),'receipt_sha256':'a'*64})):
     try:action();raise AssertionError('Failed owner returned')
     except t.TransactionFailure:pass
    assert store.raw==raw and len(store.requests)==requests and owner.snapshot().sequence==seq and owner.snapshot().reported_stream_tips==tip and owner.snapshot().events==events
    results.append({'plane':plane,'prior_completed':completed,'stream':stream,'fault':fault,'propagated':caught.__name__,'received':attempt['acknowledged_streams'],'attempted':attempt['attempted_streams'],'retained_delta_bytes':len(delta),'sequence':seq,'closed_once':True,'future_calls_make_no_changes':True})
clocks=[]
for mode in ('runtime','keyboard','system','base','epoch','deadline','before_start','shape'):
 for cut in range(1,11):
  store=Store();clock=Clock();clock.cut=cut;clock.mode=mode;owner=t.TransactionCoordinator.__new__(t.TransactionCoordinator);caught=None
  try:
   owner.__init__(h.ident(1),h.run(),storage=store,clock=clock);finish(owner,store,1)
  except BaseException as e:caught=type(e)
  assert caught is {'keyboard':KeyboardInterrupt,'system':SystemExit,'base':BStop}.get(mode,t.TransactionFailure),(mode,cut,caught,store.violations)
  assert owner.snapshot().state=='TERMINAL_UNCERTAIN_PENDING' and store.violations==[]
  if cut<=2:
   assert not owner.snapshot().attempts and store.pending is None if cut==1 else not owner.snapshot().attempts and store.pending is not None
   assert store.closes==(cut==2) and store.requests==[]
  else:
   snap=pending(owner,store);a=json.loads(snap.attempts[0]);count=(cut-2)//2
   assert a['attempted_streams']==a['acknowledged_streams']==list(STREAMS[:count]) and a['receipt_offered']==(cut>=9) and not a['receipt_confirmed']
   assert store.closes==1 and len(store.requests)==count
  clocks.append({'mode':mode,'call':cut,'propagated':caught.__name__,'writes':len(store.requests),'closed':store.closes,'sequence':owner.snapshot().sequence})
positives=[]
for plane in ('local','ci'):
 owner,store,clock=make(plane);max_record=0
 for n in range(1,65):
  receipt,done=finish(owner,store,n);snap=pending(owner,store);assert receipt.sequence==done.sequence==n and receipt.metadata_sha256==digest(receipt.metadata) and snap.state=='READY_FOR_PUBLIC_INTENT'
  assert receipt.pending_ownership and receipt.effect_authority==receipt.admission_authority=='NONE' and done.pending_ownership and done.effect_authority==done.admission_authority=='NONE'
  a=json.loads(snap.attempts[-1]);assert a['receipt_confirmed'] and a['receipt_offered'] and a['attempted_streams']==a['acknowledged_streams']==list(STREAMS)
 max_record=max(len(record) for stream in STREAMS for record in store.records[stream]);assert max_record<=8192 and len(store.requests)==256 and clock.calls==514
 snap=owner.snapshot();assert snap.original_run_metadata==encode(h.run(plane));old_raw=copy.deepcopy(store.raw)
 try:owner.register_intent(h.intent(65));raise AssertionError('65th attempt accepted')
 except t.TransactionFailure:pass
 assert store.raw==old_raw and owner.snapshot().sequence==64 and store.closes==1
 positives.append({'plane':plane,'completed':64,'writes':256,'clock_reports':514,'max_record_bytes':max_record,'snapshot_event_count':len(snap.events),'snapshot_attempt_bytes':sum(map(len,snap.attempts)),'bound_denial_preserves_all_records':True})
assert len(results)==144 and len(clocks)==80
(R/'transaction-cuts-results.json').write_text(json.dumps({'write_cuts':results,'clock_cuts':clocks,'maximum_positive_runs':positives,'separate_backend':True,'scope':'Actual Python coordinator with B owned-memory adapter; no durable storage, physical transaction, global seen history, resource or operational authority.'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'write_cuts':len(results),'clock_cuts':len(clocks),'positive_maxima':positives},indent=2))
