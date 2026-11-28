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
