from pathlib import Path
import sys,json,threading,base64
from datetime import datetime,timezone,timedelta
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
from audit_journal import AuditJournal,AuditFailure
from protocol import Channel,Principal,MessageEvidence,ProtocolFailure
RUN='d'*32;REF=f'secret://ci/database-app-rw/{RUN}/password'
def event():return dict(run_id=RUN,consumer='db.runtime',pid=8001,uid=1105,phase='TEST',reference=REF,sequence=1,correlation_id='B.reentry',observed_monotonic=100.,operation='read',outcome='METADATA_VALIDATED_NO_STORE_ACCESS',**{'class':'postgresql-connection-credential'})
utc=lambda:datetime(2026,9,9,tzinfo=timezone.utc)
class Backend:
 def __init__(self,fail=False):self.fail=fail;self.lines=[];self.calls=0
 def append_and_fsync(self,line):
  self.calls+=1
  if self.fail:raise OSError('B inert failure')
  self.lines.append(line)
def make_channel(journal,failures):return Channel(plane='ci',run_id=RUN,principal=Principal('db.runtime',8001,1105,1105,77,'e'*64),started=100.,deadline=1900.,clock=lambda:100.,phase=lambda:'TEST',audit=journal,on_failure=failures.append)
peer=MessageEvidence(8001,1105,1105,77,'e'*64,live_pidfd=True,fixed_real_effective_saved_ids=True,no_capabilities_or_elevation=True,custody_profile_verified=True)
raw=json.dumps(dict(version=1,run_id=RUN,request_seq=1,reference=REF,operation='read',correlation_id='B.reentry')).encode()
good=Backend();journal=AuditJournal(plane='ci',run_id=RUN,contract_sha256='23'*32,clock=lambda:100.,utc_clock=utc,backend=good);failures=[];c=make_channel(journal,failures);req=c.begin(raw,peer)
reply=json.dumps(dict(version=1,run_id=RUN,request_seq=1,reference=REF,correlation_id='B.reentry',outcome='OK',value=base64.b64encode(b'B-INERT-CODEC-CONTROL').decode())).encode()
assert c.finish_inert_exchange(reply)==b'B-INERT-CODEC-CONTROL' and len(good.lines)==2 and not failures
good_rows=[json.loads(x) for x in good.lines];assert [x['audit_sequence'] for x in good_rows]==[1,2] and good_rows[1]['event']['outcome']=='INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE'
clockcases=[]
for label,clock,uclock in [('future_observation',lambda:99.,utc),('nonrepresentable',lambda:10**400,utc),('utc_naive',lambda:100.,lambda:datetime(2026,9,9)),('utc_wrong_offset',lambda:100.,lambda:datetime(2026,9,9,tzinfo=timezone(timedelta(hours=3)))),('utc_missing',lambda:100.,lambda:None)]:
 b=Backend();seen=[];j=AuditJournal(plane='ci',run_id=RUN,contract_sha256='23'*32,clock=clock,utc_clock=uclock,backend=b,on_failure=seen.append)
 try:j.append_and_sync(event())
 except AuditFailure as error:assert str(error)=='AUDIT_JOURNAL_FAILED_OR_UNCERTAIN'
 else:raise AssertionError('Bad clock accepted')
 assert j._disabled and b.calls==0 and len(seen)==1;clockcases.append(label)
entered=threading.Event();returned=threading.Event();calls=[];b=Backend(True);holder={}
def callback(reason):calls.append(reason);entered.set();holder['journal'].append_and_sync(event())
holder['journal']=AuditJournal(plane='ci',run_id=RUN,contract_sha256='23'*32,clock=lambda:100.,utc_clock=utc,backend=b,on_failure=callback)
channel_failures=[];bad=make_channel(holder['journal'],channel_failures)
def start():
 try:bad.begin(raw,peer)
 except ProtocolFailure:pass
 finally:returned.set()
t=threading.Thread(target=start,daemon=True);t.start();assert entered.wait(2);t.join(.3)
assert t.is_alive() and not returned.is_set() and not bad.closed and not channel_failures and holder['journal']._disabled
(R/'channel-reentry-results.json').write_text(json.dumps({'scope':'Inert Channel/Journal interface, memory backend and bounded daemon worker only; process exits with no surviving worker','positive_two_record_exchange':good_rows,'clock_negative_cases':clockcases,'reentry':{'journal_disabled':True,'backend_attempts':b.calls,'journal_failure_callback_count':len(calls),'channel_begin_returned':returned.is_set(),'channel_closed':bad.closed,'channel_failure_callbacks':channel_failures,'worker_alive_after_bounded_join':t.is_alive(),'result':'Journal reentry deadlocks; Channel cannot receive AuditFailure and run its terminal close path'}},indent=2)+'\n',encoding='utf-8')
print('Positive Channel/Journal2-record exchange and5clock controls pass; reentry prevents Channel.begin returning/closing',flush=True)
