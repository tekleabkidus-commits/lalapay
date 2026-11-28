from counterexample_helpers import a,Memory,journal,event,R,RUN,HASH
from protocol import Channel,Principal,MessageEvidence,ProtocolFailure
import threading,json,base64
from concurrent.futures import ThreadPoolExecutor
rows=[]
for fault in ['before','after','partial']:
 b=Memory(fault);holder={};notified=[];reentry=[];outer=[]
 def callback(reason):
  notified.append(reason)
  try:holder['j'].append_and_sync(event())
  except a.AuditFailure as e:reentry.append(str(e));raise
 holder['j']=journal(b,callback)
 def run():
  try:holder['j'].append_and_sync(event())
  except a.AuditFailure as e:outer.append(str(e))
 t=threading.Thread(target=run,daemon=True);t.start();t.join(2);assert not t.is_alive()
 assert notified==['AUDIT_JOURNAL_FAILED_OR_UNCERTAIN'] and reentry==['AUDIT_JOURNAL_DISABLED'] and outer==['AUDIT_JOURNAL_FAILED_OR_UNCERTAIN']
 preserved=list(b.lines);b.fault=None
 try:holder['j'].append_and_sync(event())
 except a.AuditFailure as e:assert str(e)=='AUDIT_JOURNAL_DISABLED'
 else:raise AssertionError('Journal reopened')
 assert b.lines==preserved and b.calls==1 and holder['j']._sequence==0
 rows.append({'case':'direct_'+fault,'thread_completed':True,'backend_attempts':1,'sequence':0,'callback_count':1,'reentry':reentry,'outer':outer,'retained_lengths':[len(x) for x in preserved]})
# Writers must be rejected while the first failure callback is still actively waiting.
b=Memory('partial');entered=threading.Event();release=threading.Event();notified=[];outer=[];others=[]
def waiting(reason):notified.append(reason);entered.set();assert release.wait(3);raise RuntimeError('B inert callback error')
j=journal(b,waiting)
def first():
 try:j.append_and_sync(event())
 except a.AuditFailure as e:outer.append(str(e))
t=threading.Thread(target=first,daemon=True);t.start();assert entered.wait(2)
def denied():
 try:j.append_and_sync(event())
 except a.AuditFailure as e:others.append(str(e))
workers=[threading.Thread(target=denied,daemon=True) for _ in range(8)]
for w in workers:w.start()
for w in workers:w.join(1)
before_release=all(not w.is_alive() for w in workers);callback_still_active=t.is_alive();release.set();t.join(2)
assert before_release and callback_still_active and not t.is_alive() and others==['AUDIT_JOURNAL_DISABLED']*8 and len(notified)==1 and outer==['AUDIT_JOURNAL_FAILED_OR_UNCERTAIN'] and b.calls==1 and j._sequence==0 and [len(x) for x in b.lines]==[31]
rows.append({'case':'eight_writers_during_notification','all_finished_before_callback_released':True,'callback_was_still_active':True,'denied':8,'backend_attempts':1,'callback_count':1,'retained_lengths':[31],'sequence':0,'callback_error_contained':True})
# Exact Channel identity/frame from the original r22 integration counterexample, plus pending finish.
REF=f'secret://ci/database-app-rw/{RUN}/password';raw=json.dumps(dict(version=1,run_id=RUN,request_seq=1,reference=REF,operation='read',correlation_id='B.reentry')).encode()
peer=MessageEvidence(8001,1105,1105,77,'e'*64,live_pidfd=True,fixed_real_effective_saved_ids=True,no_capabilities_or_elevation=True,custody_profile_verified=True)
for entry in ['begin','finish']:
 b=Memory();holder={};notified=[];failures=[];result=[]
 def callback(reason):notified.append(reason);holder['j'].append_and_sync(event())
 holder['j']=journal(b,callback)
 c=Channel(plane='ci',run_id=RUN,principal=Principal('db.runtime',8001,1105,1105,77,'e'*64),started=100.,deadline=1900.,clock=lambda:100.,phase=lambda:'TEST',audit=holder['j'],on_failure=failures.append)
 if entry=='finish':c.begin(raw,peer)
 reply=json.dumps(dict(version=1,run_id=RUN,request_seq=1,reference=REF,correlation_id='B.reentry',outcome='OK',value=base64.b64encode(b'B-INERT-CODEC-CONTROL').decode())).encode();b.fault='after'
 def invoke():
  try:c.begin(raw,peer) if entry=='begin' else c.finish_inert_exchange(reply)
  except ProtocolFailure as e:result.append(str(e))
 t=threading.Thread(target=invoke,daemon=True);t.start();t.join(2);assert not t.is_alive() and result==['AUDIT_UNAVAILABLE'] and c.closed and c.pending is None and c.next_sequence==1 and failures==['AUDIT_UNAVAILABLE'] and len(notified)==1
 expected=1 if entry=='begin' else 2;assert b.calls==len(b.lines)==expected and holder['j']._sequence==expected-1
 assert all(b'COMPLETED' not in line for line in b.lines)
 rows.append({'case':'channel_'+entry,'thread_completed':True,'channel_closed':True,'channel_failure_callbacks':failures,'journal_callbacks':1,'backend_calls':b.calls,'retained_records':len(b.lines),'journal_sequence':holder['j']._sequence,'channel_next_sequence':1})
# Normal concurrent acknowledgment remains serialized and produces no failure notification.
b=Memory();fail=[];j=journal(b,fail.append)
with ThreadPoolExecutor(max_workers=8) as pool:list(pool.map(lambda n:j.append_and_sync(event(sequence=n+1)),range(64)))
assert [json.loads(x)['audit_sequence'] for x in b.lines]==list(range(1,65)) and not fail
rows.append({'case':'positive_concurrent_append','threads':8,'records':64,'global_sequence':'1..64','failure_callbacks':0})
(R/'independent-results.json').write_text(json.dumps({'scope':'Original inert memory/event helpers, bounded threads and Channel codec only; no POSIX journal/fsync/material/runtime operation','cases':rows,'closure':'S1B-AUD-022-F01'},indent=2)+'\n',encoding='utf-8')
print('3 direct reentry faults,8 waiting-writer denials,Channel begin/finish closure and64positive threaded records pass; no surviving worker')
