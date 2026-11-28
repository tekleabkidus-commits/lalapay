from memory_oracle import *
queued_results=[]
for stream_index,stream in enumerate(STREAMS):
 for failure in (RuntimeError,KeyboardInterrupt,SystemExit):
  owner,store,clock=make();entered=threading.Event();release=threading.Event();ready=[threading.Event() for _ in range(8)];outcomes=[]
  if stream=='receipt_ack':receipt=register(owner,store,1)
  def block(s,n):
   if s==stream:
    entered.set()
    if not release.wait(3):raise RuntimeError('B barrier timeout')
    raise failure()
  store.after_record=block
  def primary():
   try:
    if stream=='receipt_ack':owner.confirm_receipt(h.confirmation(receipt))
    else:register(owner,store,1)
    outcomes.append(('primary','RETURNED'))
   except BaseException as e:outcomes.append(('primary',type(e).__name__))
  def queued(n):
   ready[n].set()
   try:
    if n<6:owner.register_intent(h.intent(2+n))
    else:owner.confirm_receipt({'operation_id':h.ident(800+n),'receipt_sha256':'f'*64})
    outcomes.append((n,'RETURNED'))
   except BaseException as e:outcomes.append((n,type(e).__name__))
  first=threading.Thread(target=primary);threads=[];first.start()
  try:
   assert entered.wait(1)
   threads=[threading.Thread(target=queued,args=(n,)) for n in range(8)]
   for thread in threads:thread.start()
   assert all(event.wait(1) for event in ready);assert store.active and store.closes==0
  finally:
   release.set()
   for thread in [first,*threads]:thread.join(3)
  assert all(not thread.is_alive() for thread in [first,*threads]);assert len(outcomes)==9
  assert dict(outcomes)['primary']==('TransactionFailure' if failure is RuntimeError else failure.__name__)
  assert all(dict(outcomes)[n]=='TransactionFailure' for n in range(8))
  snap=pending(owner,store);attempt=json.loads(snap.attempts[-1]);assert snap.state=='TERMINAL_UNCERTAIN_PENDING' and snap.sequence==1 and store.closes==1 and not store.active
  assert len(store.requests)==stream_index+1 and attempt['attempted_streams']==list(STREAMS[:stream_index+1]) and attempt['acknowledged_streams']==list(STREAMS[:stream_index])
  queued_results.append({'stream':stream,'failure':failure.__name__,'queued_denials':8,'primary_outcome':dict(outcomes)['primary'],'close_after_barrier':True,'sequence':1,'writes':len(store.requests),'all9_workers_finished':True})
reentry=[]
for stream_index,stream in enumerate(STREAMS):
 for action in ('register','confirm','close'):
  owner,store,clock=make();seen=[]
  if stream=='receipt_ack':receipt=register(owner,store,1)
  def reenter(s,n):
   if s!=stream:return
   try:
    if action=='register':owner.register_intent(h.intent(2))
    elif action=='confirm':owner.confirm_receipt({'operation_id':h.ident(888),'receipt_sha256':'f'*64})
    else:owner.close()
    seen.append('RETURNED')
   except t.TransactionFailure:seen.append({'active_during_callback':store.active,'closes_during_callback':store.closes,'snapshot_pending':owner.snapshot().pending_ownership})
  store.after_record=reenter
  try:
   if stream=='receipt_ack':owner.confirm_receipt(h.confirmation(receipt))
   else:register(owner,store,1)
   raise AssertionError('Swallowed reentry returned')
  except t.TransactionFailure:pass
  snap=pending(owner,store);a=json.loads(snap.attempts[-1]);assert seen==[{'active_during_callback':True,'closes_during_callback':0,'snapshot_pending':True}] and store.closes==1
  assert a['acknowledged_streams']==list(STREAMS[:stream_index+1]) and not a['receipt_confirmed'] and snap.state=='TERMINAL_UNCERTAIN_PENDING'
  reentry.append({'stream':stream,'action':action,'reported_ack_retained_after_swallowed_reentry':a['acknowledged_streams'],'deferred_close_once':True})
construction=[]
for seam in ('clock1','open','clock2'):
 for action in ('register','confirm','close'):
  owner=t.TransactionCoordinator.__new__(t.TransactionCoordinator);store=Store();clock=Clock();seen=[]
  def hook(*args):
   if seam.startswith('clock') and clock.calls!=int(seam[-1]):return
   try:
    if action=='register':owner.register_intent(h.intent())
    elif action=='confirm':owner.confirm_receipt({'operation_id':h.ident(8),'receipt_sha256':'f'*64})
    else:owner.close()
    seen.append('RETURNED')
   except t.TransactionFailure:seen.append((store.active,store.closes,owner.snapshot().pending_ownership))
  if seam=='open':store.open_hook=hook
  else:clock.hook=hook
  try:owner.__init__(h.ident(1),h.run(),storage=store,clock=clock);raise AssertionError('Construction reentry returned')
  except t.TransactionFailure:pass
  assert seen==[(seam!='clock1',0,True)] and store.closes==(seam!='clock1') and store.requests==[] and owner.snapshot().sequence==0 and owner.snapshot().state=='TERMINAL_UNCERTAIN_PENDING'
  assert store.violations==[];construction.append({'seam':seam,'action':action,'opens':store.opens,'closes':store.closes,'no_operation_identity':True})
(R/'concurrency-controls-results.json').write_text(json.dumps({'queued_writer_failures':queued_results,'swallowed_post_record_reentries':reentry,'construction_reentries':construction,'all_workers_finished':True,'scope':'Bounded actual Python thread/interruption behavior with public owned memory only; no host or instruction-crash qualification.'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'queued_writer_failures':len(queued_results),'completed_workers':len(queued_results)*9,'swallowed_post_record_reentries':len(reentry),'construction_reentries':len(construction)},indent=2))
