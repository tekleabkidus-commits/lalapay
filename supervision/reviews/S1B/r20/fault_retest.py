from pathlib import Path
import json,math
from counterexample_helpers import p,channel,frame,response,R,INERT,RUN,EXE
rows=[]
for fault in ['exchange_deadline','run_deadline','phase_sealed','append_then_raise']:
 c,peer,state,audit,failures=channel();request=c.begin(frame(),peer)
 def hook(event):
  if fault=='exchange_deadline':state['now']=105.
  elif fault=='run_deadline':state['now']=1900.
  elif fault=='phase_sealed':state['phase']='TEARDOWN'
  else:raise RuntimeError('B inert sink failure after append')
 audit.hook=hook
 try:c.finish_inert_exchange(response(request))
 except p.ProtocolFailure as error:reason=str(error)
 else:raise AssertionError('Fault did not deny')
 assert c.closed and c.pending is None and c.next_sequence==1 and len(failures)==1
 assert audit.events[-1]['outcome']=='INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE'
 assert all('COMPLETED' not in event['outcome'] for event in audit.events)
 rows.append({'fault':fault,'reason':reason,'closed':True,'no_sequence_advance':True,'audit_events':audit.events})
clockrows=[]
for entry in ['begin','finish']:
 for label,value in [('original_huge',10**400),('negative_huge',-10**400),('infinity',float('inf')),('negative_infinity',float('-inf')),('nan',float('nan')),('bool',True),('none',None),('reversal',99.)]:
  c,peer,state,audit,failures=channel();request=c.begin(frame(),peer) if entry=='finish' else None;state['now']=value
  try:c.begin(frame(),peer) if entry=='begin' else c.finish_inert_exchange(response(request))
  except p.ProtocolFailure as error:assert str(error)=='RUN_EXPIRED_OR_CLOCK_INVALID'
  else:raise AssertionError((entry,label))
  assert c.closed and c.pending is None and len(failures)==1;state['now']=100.
  try:c.begin(frame(),peer)
  except p.ProtocolFailure as error:assert str(error)=='CHANNEL_CLOSED'
  else:raise AssertionError('Clock recovery reopened channel')
  assert len(failures)==1;clockrows.append({'entry':entry,'clock':label,'fixed_error':'RUN_EXPIRED_OR_CLOCK_INVALID','terminal_after_recovery':True,'failure_callbacks':1})
launch=[]
for start,end in [(10**400,10**400+1800),(100.,10**400),(-10**400,100.),(float('nan'),1900.),(100.,float('inf')),(True,100.),(100.,100.)]:
 try:p.Channel(plane='ci',run_id=RUN,principal=p.Principal('db.runtime',8001,1105,1105,77,EXE),started=start,deadline=end,clock=lambda:100.,phase=lambda:'TEST')
 except p.ProtocolFailure as error:assert str(error)=='INVALID_LAUNCH'
 else:raise AssertionError('Invalid launch accepted')
 launch.append('INVALID_LAUNCH')
positive=0
for plane in ['local','ci']:
 c,peer,state,audit,failures=channel(plane=plane)
 for sequence in range(1,65):
  req=c.begin(frame(sequence,plane=plane),peer);assert c.finish_inert_exchange(response(req))==INERT;positive+=1
 assert c.next_sequence==65 and not c.closed and not failures
 c,peer,state,audit,failures=channel('db.provision','PROVISION',plane)
 for sequence,(ns,item) in enumerate([('database-bootstrap','password'),('database-role-verifier','app_rw'),('database-role-verifier','app_migrate'),('database-role-verifier','app_ro')],1):
  req=c.begin(frame(sequence,ns,item,plane),peer);assert c.finish_inert_exchange(response(req))==INERT;positive+=1
 state['phase']='TEARDOWN';req=c.begin(frame(5,'database-bootstrap','password',plane),peer);assert c.finish_inert_exchange(response(req))==INERT;positive+=1
 assert not failures
c,peer,state,audit,failures=channel();req=c.begin(frame(),peer);state['now']=104.999;assert c.finish_inert_exchange(response(req))==INERT;positive+=1
(R/'independent-results.json').write_text(json.dumps({'scope':'Exact original inert counterexample helpers; no socket/store/material/kernel/fsync/runtime evidence','four_retained_event_faults':rows,'clock_faults':clockrows,'invalid_launches':launch,'successful_inert_exchanges':positive,'closure':['S1B-FXP-019-F01','S1B-FXP-019-F02']},indent=2)+'\n',encoding='utf-8')
print(f'4 exact retained-event faults,16 terminal clock cases,7 invalid launches, {positive} positive inert exchanges pass')
