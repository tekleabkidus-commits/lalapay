"""Actual Windows public byte I/O via a separately identified unqualified test directory backend.

No Linux UID/nofollow/dirfd/flock/filesystem or directory-fsync qualification.
Every created directory/file is retained; this script never deletes or reuses scratch.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,sys,threading
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'candidate-fixture'))
import transaction_coordinator as t
import transaction_filesystem as f
from test_transaction_coordinator import ident,run,intent,confirmation,Clock

AREA=(ROOT/'work/transaction040').resolve()
stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
SCRATCH=AREA/('public-scratch-'+stamp)
assert SCRATCH.parent==AREA and ROOT in SCRATCH.parents
SCRATCH.mkdir(exist_ok=False)


class ScratchDirectory:
    locks={};guard=threading.Lock()
    def __init__(self,path):
        self.path=path.resolve();assert SCRATCH in self.path.parents
        with self.guard:self.lease=self.locks.setdefault(str(self.path),threading.Lock())
        if not self.lease.acquire(blocking=False):raise OSError('TEST_PROCESS_LOCAL_LOCK_BUSY')
        self.fds={};self.closed=False;self.events=[];self.limit=4096;self.fault=None;self.hook=None
        self.root_identity=self.identity(self.path.stat())
        try:self.verify({})
        except BaseException:self.close();raise
    @staticmethod
    def identity(node):return {'device':node.st_dev,'inode':node.st_ino,'uid':node.st_uid,'mode':node.st_mode,'links':node.st_nlink}
    def create(self,name):
        assert name in f.LAYOUT and name not in self.fds
        fd=os.open(self.path/name,os.O_RDWR|os.O_CREAT|os.O_EXCL|os.O_APPEND|os.O_BINARY,0o600)
        self.fds[name]=fd;self.events.append(('exclusive_create',name))
        return self.identity(os.fstat(fd))
    def verify(self,expected):
        if self.closed or set(x.name for x in self.path.iterdir())!=set(expected):raise OSError('TEST_DIRECTORY_MISMATCH')
        if self.identity(self.path.stat())!=self.root_identity:raise OSError('TEST_DIRECTORY_ID_CHANGED')
        for name,data in expected.items():
            node=os.fstat(self.fds[name]);linked=(self.path/name).stat()
            if self.identity(node)!=self.identity(linked) or node.st_size!=len(data) or (self.path/name).read_bytes()!=data:raise OSError('TEST_RETAINED_BYTES_CHANGED')
    def write(self,name,data):
        n=os.write(self.fds[name],data[:self.limit]);self.events.append(('actual_write',name,n))
        if self.hook:self.hook(name)
        if self.fault==('partial',name):raise OSError('SYNTHETIC_AFTER_RETAINED_BYTES')
        return n
    def sync_file(self,name):
        if self.fault==('file_sync',name):raise OSError('SYNTHETIC_FILE_SYNC_FAILURE')
        os.fsync(self.fds[name]);self.events.append(('actual_file_fsync_returned',name))
    def sync_directory(self):
        # Deliberately simulated seam. Windows cannot validate Linux directory fsync.
        self.events.append(('DIRECTORY_SYNC_SIMULATED_NOT_EXECUTED',))
        if self.fault==('directory_sync','membership.jsonl'):raise OSError('SYNTHETIC_DIRECTORY_SYNC_FAILURE')
    def close(self):
        if self.closed:return
        self.closed=True;fds=list(self.fds.values());self.fds={};errors=[]
        for fd in fds:
            try:os.close(fd)
            except BaseException as error:errors.append(type(error).__name__)
        self.lease.release();self.events.append(('actual_handles_close_attempted',len(fds),errors))
        if errors:raise OSError('TEST_CLOSE_UNCERTAIN')


class ScratchStorage:
    def __init__(self,path):self.path=path;self.directory=None;self.session=None
    def open_new(self,ns,raw):
        self.directory=ScratchDirectory(self.path)
        self.session=f._PhysicalSession(self.directory,ns,raw)
        return self.session


results=[]
def case(name,plane='ci'):
    path=SCRATCH/name;path.mkdir(exist_ok=False);storage=ScratchStorage(path)
    owner=t.TransactionCoordinator(ident(1),run(plane),storage=storage,clock=Clock())
    return path,storage,owner
def finish(owner,n=1):
    receipt=owner.register_intent(intent(n));owner.confirm_receipt(confirmation(receipt));return receipt
def expect_failure(action):
    try:action()
    except t.TransactionFailure:return
    raise AssertionError('EXPECTED_DENIAL')
def retain(name,path,storage,owner,outcome):
    data={x.name:x.read_bytes() for x in path.iterdir()}
    for key in data:assert key in f.LAYOUT
    result={'name':name,'outcome':outcome,'directory':str(path.relative_to(ROOT)).replace('\\','/'),
        'backend':'WINDOWS_PUBLIC_SCRATCH_TEST_ONLY','directory_sync':'SIMULATED_NOT_EXECUTED','locking':'PROCESS_LOCAL_TEST_ONLY',
        'files':[{'name':key,'bytes':len(value),'sha256':hashlib.sha256(value).hexdigest()} for key,value in sorted(data.items())],
        'coordinator_state':owner.snapshot().state,'pending_ownership':owner.snapshot().pending_ownership,
        'effect_authority':owner.snapshot().effect_authority,'admission_authority':owner.snapshot().admission_authority,
        'events':storage.directory.events,'storage_snapshot':json.loads(storage.session.snapshot())}
    assert result['pending_ownership'] and result['effect_authority']=='NONE' and result['admission_authority']=='NONE'
    results.append(result)

try:
    for plane in ('local','ci'):
        name='positive-'+plane;path,storage,owner=case(name,plane);storage.directory.limit=11
        finish(owner);finish(owner,2);data={p.name:p.read_bytes() for p in path.iterdir()};owner.close()
        for ns,meta in ((ident(1),run(plane)),(ident(9),dict(run(plane),run_id=ident(99)))):
            expect_failure(lambda:t.TransactionCoordinator(ns,meta,storage=ScratchStorage(path),clock=Clock()))
        assert data=={p.name:p.read_bytes() for p in path.iterdir()}
        retain(name,path,storage,owner,'PASS_TWO_CONFIRMED_OPERATIONS_REOPEN_DENIED')
    for fault in ('partial','file_sync','directory_sync'):
        path,storage,owner=case(fault);storage.directory.fault=(fault,'membership.jsonl')
        if fault=='partial':storage.directory.limit=7
        expect_failure(lambda:owner.register_intent(intent()))
        member=(path/'membership.jsonl').read_bytes()
        assert len(member)==7 if fault=='partial' else member.endswith(b'\n')
        before={p.name:p.read_bytes() for p in path.iterdir()};expect_failure(lambda:owner.register_intent(intent(2)))
        assert before=={p.name:p.read_bytes() for p in path.iterdir()};retain(fault,path,storage,owner,'PASS_FAILURE_BYTES_RETAINED')
    path,storage,owner=case('lost-tip-ack');original=storage.session.append_and_acknowledge
    def lose(stream,*args,**kwargs):
        value=original(stream,*args,**kwargs)
        if stream=='expected_tip':raise OSError('SYNTHETIC_LOST_ACK')
        return value
    storage.session.append_and_acknowledge=lose;expect_failure(lambda:owner.register_intent(intent()))
    assert (path/'expected_tip.jsonl').read_bytes().endswith(b'\n')
    assert json.loads(owner.snapshot().attempts[0])['acknowledged_streams']==['membership','journal']
    retain('lost-tip-ack',path,storage,owner,'PASS_FULL_TIP_RETAINED_ACK_NOT_RECEIVED')
    path,storage,owner=case('queued-failed-writer');entered=threading.Event();release=threading.Event();out=[]
    def fail(name):
        if name=='membership.jsonl':entered.set();release.wait(3);raise OSError('SYNTHETIC_WRITER_FAILURE')
    storage.directory.hook=fail
    def call(n):
        try:owner.register_intent(intent(n));out.append('UNEXPECTED_SUCCESS')
        except t.TransactionFailure:out.append('DENIED')
    first=threading.Thread(target=call,args=(1,));first.start();threads=[]
    try:
        assert entered.wait(3);threads=[threading.Thread(target=call,args=(n,)) for n in range(2,10)]
        for thread in threads:thread.start()
    finally:
        release.set()
        for thread in [first,*threads]:thread.join(3)
    assert all(not x.is_alive() for x in [first,*threads]) and out==['DENIED']*9
    assert owner.snapshot().sequence==1 and (path/'journal.jsonl').read_bytes()==b''
    retain('queued-failed-writer',path,storage,owner,'PASS_NINE_WORKERS_DENIED_ONE_ATTEMPT')
    output={'status':'PASS','at_utc':datetime.now(timezone.utc).isoformat(),'scratch_root':str(SCRATCH.relative_to(ROOT)).replace('\\','/'),
        'cases':results,'scope':'Actual synthetic public Windows bytes/file-fsync/close only; directory sync and locks explicitly simulated/test-local. No actual Linux/crash/fixture or operational authority.'}
except BaseException as error:
    output={'status':'FAIL','error_type':type(error).__name__,'cases':results,'scratch_root':str(SCRATCH.relative_to(ROOT)).replace('\\','/'),
        'scope':'All partial artifacts retained. No delete or rerun into this directory.'}
    (SCRATCH/'RESULTS.json').write_bytes((json.dumps(output,indent=2)+'\n').encode());raise
(SCRATCH/'RESULTS.json').write_bytes((json.dumps(output,indent=2)+'\n').encode())
print(json.dumps({'status':'PASS','cases':len(results),'public_files':sum(len(x['files']) for x in results),
    'receipt':str((SCRATCH/'RESULTS.json').relative_to(ROOT)).replace('\\','/'),'directory_sync':'SIMULATED_NOT_EXECUTED'}))
