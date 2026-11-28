from pathlib import Path
import sys,json,base64,dataclasses,copy
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'));import protocol as p
RUN='b'*32;INERT=b'B-INERT-PARSER-CONTROL';EXE='e'*64
def frame(seq=1,ns='database-app-rw',item='password',plane='ci',**changes):
 d={'version':1,'run_id':RUN,'request_seq':seq,'reference':f'secret://{plane}/{ns}/{RUN}/{item}','operation':'read','correlation_id':'B.control-1'};d.update(changes);return json.dumps(d,separators=(',',':')).encode()
def response(r,**changes):
 d={'version':1,'run_id':r.run_id,'request_seq':r.sequence,'reference':r.reference,'correlation_id':r.correlation_id,'outcome':'OK','value':base64.b64encode(INERT).decode()};d.update(changes);return json.dumps(d,separators=(',',':')).encode()
class Audit:
 def __init__(self):self.events=[];self.hook=lambda e:None
 def append_and_sync(self,e):self.events.append(copy.deepcopy(e));self.hook(e)
def channel(consumer='db.runtime',phase='TEST',plane='ci'):
 state={'now':100.,'phase':phase};audit=Audit();failures=[];uid=p.SOCKET_UIDS[consumer];principal=p.Principal(consumer,8001,uid,uid,77,EXE)
 c=p.Channel(plane=plane,run_id=RUN,principal=principal,started=100.,deadline=1900.,clock=lambda:state['now'],phase=lambda:state['phase'],audit=audit,on_failure=failures.append)
 peer=p.MessageEvidence(8001,uid,uid,77,EXE,live_pidfd=True,fixed_real_effective_saved_ids=True,no_capabilities_or_elevation=True,custody_profile_verified=True);return c,peer,state,audit,failures
parsed=0
invalid=[None,True,False,0,1.,[],{},'wrong']
for field in ['version','run_id','request_seq','reference','operation','correlation_id']:
 for val in invalid:
  try:p.parse_request(frame(**{field:val}))
  except p.ProtocolFailure:parsed+=1
  else:raise AssertionError((field,val))
raw=frame();rawcases=[raw[:-1]+b',"\\u0076ersion":1}',raw+b'{}',b'\xef\xbb\xbf'+raw,b'['*2048+b']'*2048,bytearray(raw),raw+b' '*(4097-len(raw))]
for raw in rawcases:
 try:p.parse_request(raw)
 except p.ProtocolFailure:parsed+=1
 else:raise AssertionError('Invalid raw input accepted')
r=p.parse_request(frame())
for changes in [{'outcome':'unknown','reason':'UNAVAILABLE'},{'value':'AB=='},{'value':'QQ==='},{'value':'QQ==\n'},{'value':base64.b64encode(b'x'*8193).decode()},{'request_seq':True},{'run_id':0},{'correlation_id':['B.control-1']},{'outcome':{},'reason':[]},{'value':None}]:
 try:p.parse_response(response(r,**changes),r)
 except p.ProtocolFailure:parsed+=1
 else:raise AssertionError(changes)
grant_cases=0;allowed=0
refs=sorted({(ns,item) for ns,item,_,_ in p.SOCKET_GRANTS})
for plane in ['local','ci']:
 for consumer in p.SOCKET_UIDS:
  for phase in p.PHASES:
   for ns,item in refs:
    c,peer,state,audit,failures=channel(consumer,phase,plane);expected=(ns,item,consumer,phase) in p.SOCKET_GRANTS
    try:req=c.begin(frame(ns=ns,item=item,plane=plane),peer)
    except p.ProtocolFailure:assert not expected and c.closed and not audit.events
    else:assert expected and c.finish_inert_exchange(response(req))==INERT;allowed+=1
    grant_cases+=1
faults=[]
for failure in ['exchange_deadline','run_deadline','phase_sealed','append_then_raise']:
 c,peer,state,audit,failures=channel();req=c.begin(frame(),peer)
 def hook(event):
  if failure=='exchange_deadline':state['now']=105.
  elif failure=='run_deadline':state['now']=1900.
  elif failure=='phase_sealed':state['phase']='TEARDOWN'
  else:raise RuntimeError('B inert sink failure after append')
 audit.hook=hook
 try:c.finish_inert_exchange(response(req))
 except p.ProtocolFailure as error:reason=str(error)
 else:raise AssertionError('Fault did not deny')
 assert c.closed and c.pending is None and c.next_sequence==1 and len(failures)==1
 assert audit.events[-1]['outcome']=='INERT_EXCHANGE_COMPLETED_NO_MATERIAL_ISSUANCE'
 faults.append({'fault':failure,'raised':reason,'closed':c.closed,'next_sequence':c.next_sequence,'returned_value':False,'failure_callbacks':failures,'audit_events':audit.events,'result':'Failed exchange retains an INERT_EXCHANGE_COMPLETED audit outcome'})
clockfaults=[]
for entry in ['begin','finish']:
 c,peer,state,audit,failures=channel();req=c.begin(frame(),peer) if entry=='finish' else None;state['now']=10**400
 try:c.begin(frame(),peer) if entry=='begin' else c.finish_inert_exchange(response(req))
 except Exception as error:kind=type(error).__name__
 else:raise AssertionError('Expected numeric overflow')
 assert kind=='OverflowError' and not c.closed and not failures
 state['now']=100.;recovered=c.begin(frame(),peer) if entry=='begin' else c.finish_inert_exchange(response(req))
 clockfaults.append({'entry':entry,'invalid_clock':'integer10**400','exception':kind,'closed_after_fault':False,'failure_callback_count':0,'continued_after_clock_recovery':True,'returned_inert_value_on_recovery':entry=='finish'})
(R/'independent-results.json').write_text(json.dumps({'scope':'Inert byte/state/audit controls only; no kernel/socket/crypto/store/material/DB actions','parser_negative_cases':parsed,'authorization_matrix_cases':grant_cases,'allowed_grants':allowed,'audit_completion_faults':faults,'nonrepresentable_clock_faults':clockfaults},indent=2)+'\n',encoding='utf-8')
print(f'{parsed} parser negative cases and {grant_cases} grant matrix cases ({allowed} allows) pass;4 audit-completion counterexamples and2 nonclosing clock faults reproduced')
