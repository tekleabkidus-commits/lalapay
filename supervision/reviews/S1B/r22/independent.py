from pathlib import Path
import sys,json,threading,stat,copy
from datetime import datetime,timezone,timedelta
from types import SimpleNamespace
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'));import audit_journal as a
RUN='d'*32;HASH='23'*32
def event(**changes):
 d={'run_id':RUN,'consumer':'db.runtime','pid':8001,'uid':1105,'phase':'TEST','reference':f'secret://ci/database-app-rw/{RUN}/password','sequence':1,'correlation_id':'B.journal-1','class':'postgresql-connection-credential','observed_monotonic':100.,'operation':'read','outcome':'METADATA_VALIDATED_NO_STORE_ACCESS'};d.update(changes);return d
class Memory:
 def __init__(self,fault=None):self.lines=[];self.calls=0;self.fault=fault
 def append_and_fsync(self,line):
  self.calls+=1
  if self.fault=='before':raise OSError('B inert error')
  self.lines.append(line if self.fault!='partial' else line[:31])
  if self.fault in ['after','partial']:raise OSError('B inert uncertain write')
def journal(backend=None,on_failure=None,clock=lambda:100.,utc=lambda:datetime(2026,9,9,tzinfo=timezone.utc)):
 return a.AuditJournal(plane='ci',run_id=RUN,contract_sha256=HASH,clock=clock,utc_clock=utc,backend=backend,on_failure=on_failure)
negative=0
for field in a.EVENT_FIELDS:
 d=event();d.pop(field);b=Memory();fail=[];j=journal(b,fail.append)
 try:j.append_and_sync(d)
 except a.AuditFailure:pass
 else:raise AssertionError('Missing field accepted')
 assert b.calls==0 and len(fail)==1
 try:j.append_and_sync(event())
 except a.AuditFailure as e:assert str(e)=='AUDIT_JOURNAL_DISABLED'
 else:raise AssertionError('Invalid event journal reopened')
 negative+=1
for changes in [dict(sequence=True),dict(sequence=65),dict(pid=True),dict(uid=1106),dict(consumer='db.readonly'),dict(phase='ROOT_READY'),dict(operation='write'),dict(outcome='COMPLETED'),dict(observed_monotonic=10**400),dict(observed_monotonic=float('nan')),dict(run_id='e'*32),dict(reference=f'secret://local/database-app-rw/{RUN}/password'),dict(value='B-INERT'),dict(correlation_id='unsafe\n')]:
 b=Memory();j=journal(b)
 try:j.append_and_sync(event(**changes))
 except a.AuditFailure:pass
 else:raise AssertionError(changes)
 assert not b.calls;negative+=1
uncertain=[]
for fault in ['before','after','partial']:
 b=Memory(fault);fail=[];j=journal(b,fail.append)
 try:j.append_and_sync(event(outcome='INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE'))
 except a.AuditFailure:pass
 else:raise AssertionError('Uncertain backend accepted')
 prior=list(b.lines);b.fault=None
 try:j.append_and_sync(event())
 except a.AuditFailure as e:assert str(e)=='AUDIT_JOURNAL_DISABLED'
 else:raise AssertionError('Uncertain append retried')
 assert b.lines==prior and b.calls==1 and j._sequence==0 and len(fail)==1
 uncertain.append({'fault':fault,'retained_lengths':[len(x) for x in prior],'backend_calls':1,'sequence':0,'terminal':True})
b=Memory();j=journal(b);barrier=threading.Barrier(8)
def worker(n):
 barrier.wait(timeout=10)
 for k in range(8):j.append_and_sync(event(sequence=n*8+k+1))
with ThreadPoolExecutor(max_workers=8) as pool:list(pool.map(worker,range(8)))
assert [json.loads(line)['audit_sequence'] for line in b.lines]==list(range(1,65)) and all(line.count(b'\n')==1 and len(line)<=4096 for line in b.lines)
near=Memory();j=journal(near);j._sequence=2**64-2;j.append_and_sync(event());assert j._sequence==2**64-1
try:j.append_and_sync(event())
except a.AuditFailure:pass
else:raise AssertionError('Sequence wrapped')
assert len(near.lines)==1
# Constructor/append algorithms with an isolated OS object; no real open/write/fsync occurs.
directory=R/'empty-metadata-directory';directory.mkdir()
class FakeOS:
 name='posix';O_RDONLY=1;O_DIRECTORY=2;O_NOFOLLOW=4;O_WRONLY=8;O_CREAT=16;O_EXCL=32;O_APPEND=64
 def __init__(self,fault=None):self.fault=fault;self.opens=[];self.syncs=[];self.closed=[];self.buffer=b'';self.writes=0
 def getuid(self):return 1100
 def open(self,path,flags,mode=None,dir_fd=None):
  self.opens.append({'path':str(path),'flags':flags,'mode':mode,'dir_fd':dir_fd});return 41 if len(self.opens)==1 else 42
 def fstat(self,fd):
  if fd==41:return SimpleNamespace(st_mode=stat.S_IFDIR|(0o755 if self.fault=='directory_mode' else 0o700),st_uid=1199 if self.fault=='directory_owner' else 1100)
  return SimpleNamespace(st_mode=stat.S_IFREG|(0o644 if self.fault=='file_mode' else 0o600),st_uid=1100,st_nlink=2 if self.fault=='file_links' else 1,st_dev=1,st_ino=2,st_size=len(self.buffer))
 def fsync(self,fd):
  self.syncs.append(fd)
  if self.fault=='file_sync' and fd==42 or self.fault=='directory_sync' and fd==41:raise OSError('B inert sync error')
 def close(self,fd):
  self.closed.append(fd)
  if self.fault=='first_close' and fd==42:raise OSError('B inert close error')
 def write(self,fd,data):
  self.writes+=1
  if self.fault=='partial_write' and self.writes==2:raise OSError('B inert partial write')
  count=min(3,len(data));self.buffer+=data[:count];return count
constructors=[]
for fault in [None,'directory_mode','directory_owner','file_mode','file_links','file_sync','directory_sync']:
 fake=FakeOS(fault)
 with patch.object(a,'os',fake):
  try:backend=a.PosixAppendFile(directory,RUN)
  except a.AuditFailure:assert fault is not None
  else:
   assert fault is None and fake.syncs==[42,41];backend.append_and_fsync(b'B inert\n');assert fake.buffer==b'B inert\n';backend.close();assert fake.closed==[42,41]
 if fault is not None:assert fake.closed==([41] if fault.startswith('directory_') and fault!='directory_sync' else [42,41])
 constructors.append({'fault':fault,'opens':fake.opens,'fsyncs':fake.syncs,'close_attempts':fake.closed})
fake=FakeOS()
with patch.object(a,'os',fake):
 backend=a.PosixAppendFile(directory,RUN);fake.fault='partial_write'
 try:backend.append_and_fsync(b'B inert\n')
 except a.AuditFailure:pass
 else:raise AssertionError('Partial write succeeded')
 assert fake.buffer==b'B i' and backend._failed
 try:backend.append_and_fsync(b'B inert\n')
 except a.AuditFailure:pass
 else:raise AssertionError('Partial backend retried')
 backend.close()
# Bounded daemon-thread reproduction of failure-callback reentry. Process exit removes the inert blocked thread.
entered=threading.Event();finished=threading.Event();calls=[];b=Memory('before');holder={}
def reenter(reason):
 calls.append(reason);entered.set();holder['j'].append_and_sync(event())
holder['j']=journal(b,reenter)
def attempt():
 try:holder['j'].append_and_sync(event())
 except a.AuditFailure:pass
 finally:finished.set()
t=threading.Thread(target=attempt,daemon=True);t.start();assert entered.wait(2);t.join(.3)
deadlock=t.is_alive() and not finished.is_set();assert deadlock and holder['j']._disabled and b.calls==1 and len(calls)==1
(R/'independent-results.json').write_text(json.dumps({'scope':'Inert memory journal and fake POSIX object only; no real operational open/write/fsync/material','negative_event_cases':negative,'uncertain_backend_controls':uncertain,'concurrency':{'threads':8,'records':64,'global_sequences':'1..64','one_bounded_JSONL_line_each':True},'uint64_last_sequence_then_exhaustion':True,'mocked_constructor_cases':constructors,'mocked_partial_write':'3-byte suffix retained; backend terminal; no retry','failure_callback_reentry':{'journal_disabled':True,'backend_calls':1,'callback_calls':1,'callback_entered':True,'original_call_returned':finished.is_set(),'thread_alive_after_bounded_join':t.is_alive(),'result':'Deadlock: callback invoked while non-reentrant journal lock is held'},'finding':'S1B-AUD-022-F01'},indent=2)+'\n',encoding='utf-8')
print(f'{negative} event negatives,3uncertain append controls,64threaded records,sequence/7mockconstructor/partialwrite controls pass; failure callback reentry deadlock reproduced',flush=True)
