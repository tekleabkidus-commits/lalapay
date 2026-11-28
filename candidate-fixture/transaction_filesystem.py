"""Proposed public transaction storage; Linux guard and production integration remain disabled by default."""
import hashlib
import json
import os
import stat
import threading

import transaction_coordinator as t
from registry_filesystem import _platform_guard, _disk_filesystem, _identity
from registry_records import _path

LAYOUT=('pending.jsonl','seen-runs.jsonl')+tuple(s+'.jsonl' for s in t.STREAMS)
MAX_FILE=t.MAX_RECORD*t.MAX_OPERATIONS


def _pairs(pairs):
    out={}
    for key,value in pairs:
        if key in out:raise ValueError('DUPLICATE_FIELD')
        out[key]=value
    return out


def _load(raw,limit):
    if type(raw) is not bytes or not 0<len(raw)<=limit:raise ValueError('PUBLIC_BYTES_BOUND')
    return json.loads(raw.decode('ascii'),object_pairs_hook=_pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError()))


def _original(raw):
    value=t._run(_load(raw,t.MAX_RECORD))
    if t._canonical(value)!=raw:raise ValueError('RUN_NOT_CANONICAL')
    return value


class LinuxTransactionStorage:
    """Configuration only. No default selection, existing writer, recovery or cleanup API."""
    def __init__(self,directory,*,owner_uid):self._directory=directory;self._uid=owner_uid

    def open_new(self,namespace_id,run_metadata):
        directory=None
        try:
            t._hex(namespace_id,32);_original(run_metadata)
            directory=_LinuxDirectory(self._directory,self._uid)
            return _PhysicalSession(directory,namespace_id,run_metadata)
        except BaseException as error:
            if directory is not None:
                try:directory.close()
                except BaseException:pass
            if not isinstance(error,Exception):raise
            raise t.TransactionFailure('PHYSICAL_TRANSACTION_OPEN_UNAVAILABLE_OR_UNCERTAIN') from None


class _LinuxDirectory:
    """Descriptor-bound Linux custody. This class is not a portable fallback."""
    def __init__(self,directory,uid):
        self._dirs=[];self._links=[];self._files={};self._closed=False
        _platform_guard()
        if not _path(directory) or type(uid) is not int or not 0<=uid<=2**32-1 or os.geteuid()!=uid:raise ValueError()
        self._uid=uid;self._pid=os.getpid()
        try:
            import fcntl
            self._fcntl=fcntl
            flags=os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK
            current=os.open('/',flags);self._dirs.append(current)
            self._ancestor=_identity(os.fstat(current));self._directory_type(os.fstat(current),False)
            parts=directory.split('/')[1:]
            for i,name in enumerate(parts):
                child=os.open(name,flags,dir_fd=current);self._dirs.append(child)
                node=os.fstat(child);self._directory_type(node,i==len(parts)-1)
                self._links.append((current,name,child,_identity(node)));current=child
            self._root=current;self._magic=_disk_filesystem(current)
            self.root_identity=self._public_identity(os.fstat(current))
            # Directory type/owner/mode and filesystem are checked before locking.
            fcntl.flock(current,fcntl.LOCK_EX|fcntl.LOCK_NB)
            self.verify({})
        except BaseException:
            try:self.close()
            except BaseException:pass
            raise

    @staticmethod
    def _public_identity(node):
        return {'device':node.st_dev,'inode':node.st_ino,'uid':node.st_uid,'mode':node.st_mode,'links':node.st_nlink}

    def _directory_type(self,node,final):
        if (not stat.S_ISDIR(node.st_mode) or node.st_uid not in (0,self._uid) or stat.S_IMODE(node.st_mode)&0o022
                or final and (node.st_uid!=self._uid or stat.S_IMODE(node.st_mode)!=0o700)):raise ValueError('DIRECTORY_CUSTODY')

    def _custody(self):
        if self._closed or os.getpid()!=self._pid or os.geteuid()!=self._uid:raise ValueError('CLOSED_OR_INHERITED')
        if _identity(os.fstat(self._dirs[0]))!=self._ancestor:raise ValueError('ANCESTOR_CHANGED')
        for parent,name,child,identity in self._links:
            if (_identity(os.fstat(child))!=identity or _identity(os.stat(name,dir_fd=parent,follow_symlinks=False))!=identity):raise ValueError('DIRECTORY_REPLACED')
        if _disk_filesystem(self._root)!=self._magic:raise ValueError('FILESYSTEM_CHANGED')

    def create(self,name):
        if type(name) is not str or name not in LAYOUT or name in self._files:raise ValueError('NAME_INVALID')
        self._custody()
        flags=os.O_RDWR|os.O_CREAT|os.O_EXCL|os.O_APPEND|os.O_NONBLOCK|os.O_NOFOLLOW|os.O_CLOEXEC
        fd=os.open(name,flags,0o600,dir_fd=self._root)
        self._files[name]=(fd,None)
        node=os.fstat(fd)
        if (not stat.S_ISREG(node.st_mode) or node.st_uid!=self._uid or stat.S_IMODE(node.st_mode)!=0o600
                or node.st_nlink!=1 or node.st_size!=0 or node.st_dev!=os.fstat(self._root).st_dev
                or _disk_filesystem(fd)!=self._magic):raise ValueError('FILE_TYPE_CUSTODY_OR_FILESYSTEM')
        # No FIFO/device/symlink or unsupported descriptor reaches flock/read/write.
        self._fcntl.flock(fd,self._fcntl.LOCK_EX|self._fcntl.LOCK_NB)
        self._files[name]=(fd,_identity(node))
        return self._public_identity(node)

    def verify(self,expected):
        self._custody()
        names=[]
        with os.scandir(self._root) as entries:
            for entry in entries:
                names.append(entry.name)
                if len(names)>len(LAYOUT):raise ValueError('UNEXPECTED_DIRECTORY_ENTRIES')
        if set(names)!=set(expected) or set(self._files)!=set(expected):raise ValueError('MISSING_OR_UNBOUND_FILES')
        for name,data in expected.items():
            fd,identity=self._files[name];node=os.fstat(fd);linked=os.stat(name,dir_fd=self._root,follow_symlinks=False)
            if (identity is None or _identity(node)!=identity or _identity(linked)!=identity or node.st_size!=len(data)
                    or linked.st_size!=len(data) or not stat.S_ISREG(node.st_mode) or node.st_nlink!=1
                    or _disk_filesystem(fd)!=self._magic):raise ValueError('FILE_IDENTITY_OR_SIZE_CHANGED')
            if type(data) is not bytes or len(data)>MAX_FILE:raise ValueError('FILE_BOUND')
            offset=0
            while offset<len(data):
                part=os.pread(fd,min(65536,len(data)-offset),offset)
                if not part or part!=data[offset:offset+len(part)]:raise ValueError('RETAINED_CONTENT_CHANGED')
                offset+=len(part)

    def write(self,name,data):return os.write(self._files[name][0],data)
    def sync_file(self,name):os.fsync(self._files[name][0])
    def sync_directory(self):os.fsync(self._root)

    def close(self):
        if self._closed:return
        self._closed=True
        handles=[x[0] for x in self._files.values()]+list(reversed(self._dirs))
        self._files={};self._dirs=[];failure=None
        for fd in handles:
            try:os.close(fd)
            except BaseException as error:
                if failure is None:failure=error
        if failure is not None:raise failure

    def __reduce__(self):raise TypeError('Physical custody handles cannot be copied.')


class _PhysicalSession:
    """Internal storage engine. Tests may supply explicitly unqualified directory doubles."""
    def __init__(self,directory,namespace_id,run_metadata):
        self._lock=threading.RLock();self._busy=True;self._failed=False;self._closed=False
        self._directory=directory;self._expected={};self._identities={};self._events=[]
        self._tips={s:t.ZERO for s in t.STREAMS};self._sequence=0;self._position=0
        self._ops=set();self._resources=set();self._current=None
        self.created_new=False
        try:
            self.namespace_id=t._hex(namespace_id,32);self._run=_original(run_metadata);self.run_id=self._run['run_id']
            self._original=bytes(run_metadata)
            root=directory.root_identity
            # Internal directory identity is a trusted adapter result; preflight
            # exact builtin fields/scalars before canonical retention nonetheless.
            root=self._identity(root);self._check()
            pending=self._create('pending.jsonl')
            self.store_id=t._sha(t._canonical({'root':root,'pending':pending,'namespace':namespace_id}))[:32]
            self.owner_token=t._sha(t._canonical({'store':self.store_id,'original_run':self._run}))[:32]
            common={'namespace_id':namespace_id,'original_run':self._run,'store_id':self.store_id,'owner_token':self.owner_token}
            claim=t._canonical({'format':'LPFXPHYSICAL1','kind':'pending.claim',**common,'root_identity':root,'pending_identity':pending,
                'pending':True,'effect_authority':'NONE','admission_authority':'NONE'})+b'\n'
            self._append_file('pending.jsonl',claim)
            self._create('seen-runs.jsonl')
            seen=t._canonical({'format':'LPFXPHYSICAL1','kind':'seen.run',**common,'pending_claim_sha256':t._sha(claim),'pending':True})+b'\n'
            self._append_file('seen-runs.jsonl',seen)
            for stream in t.STREAMS:self._create(stream+'.jsonl')
            binding=t._canonical({'format':'LPFXPHYSICAL1','kind':'pending.bindings',**common,'file_identities':self._identities,
                'pending_claim_sha256':t._sha(claim),'seen_record_sha256':t._sha(seen),'tip_independence':'NOT_PROVEN',
                'max_operations':t.MAX_OPERATIONS,'max_record_bytes':t.MAX_RECORD})+b'\n'
            self._append_file('pending.jsonl',binding)
            self._check();self.created_new=True;self._event('session.open.reported',{})
        except BaseException:
            self._failed=True;self._busy=False
            try:self.close()
            except BaseException:pass
            raise
        finally:self._busy=False

    @staticmethod
    def _identity(value):
        p=t._obj(value,('device','inode','uid','mode','links'))
        return {k:t._int(v) for k,v in p.items()}

    def _event(self,kind,value):self._events.append(t._canonical({'kind':kind,'value':value}))

    def _check(self):
        if self._failed or self._closed:raise t.TransactionFailure('PHYSICAL_SESSION_DISABLED')
        self._directory.verify(self._expected)
        if self._failed or self._closed:raise t.TransactionFailure('PHYSICAL_SESSION_DISABLED')

    def _create(self,name):
        self._check();self._event('create.attempted',{'name':name})
        identity=self._identity(self._directory.create(name))
        self._expected[name]=b'';self._identities[name]=identity
        self._check();self._sync(name);self._event('create.reported',{'name':name,'identity':identity})
        return identity

    def _sync(self,name):
        self._check();self._event('file.sync.attempted',{'name':name});self._directory.sync_file(name)
        self._event('file.sync.reported',{'name':name});self._check()
        self._event('directory.sync.attempted',{'name':name});self._directory.sync_directory()
        self._event('directory.sync.reported',{'name':name});self._check()

    def _append_file(self,name,record):
        if type(record) is not bytes or not 0<len(record)<=t.MAX_RECORD or len(self._expected[name])+len(record)>MAX_FILE:raise ValueError('APPEND_BOUND')
        self._check();self._event('append.attempted',{'name':name,'record_sha256':t._sha(record),'bytes':len(record)})
        offset=0
        while offset<len(record):
            self._check();written=self._directory.write(name,record[offset:])
            if type(written) is not int or not 0<written<=len(record)-offset:raise ValueError('SHORT_OR_INVALID_WRITE')
            self._expected[name]+=record[offset:offset+written];offset+=written
            self._event('write.count.reported',{'name':name,'bytes':written});self._check()
        self._sync(name)

    def _record(self,stream,record,expected_sequence,previous):
        t._enum(stream,t.STREAMS);t._int(expected_sequence,t.MAX_OPERATIONS);t._hex(previous,64)
        if stream!=t.STREAMS[self._position]:raise ValueError('STREAM_ORDER')
        wanted=self._sequence+1 if self._position==0 else self._sequence
        if expected_sequence!=wanted or wanted<1 or previous!=self._tips[stream]:raise ValueError('SEQUENCE_OR_TIP')
        p=t._obj(_load(record,t.MAX_RECORD),('format','namespace_id','original_run','owner_token','declared_store_id','stream',
            'sequence','previous_record_sha256','operation_id','resource_id','payload'))
        op=t._hex(p['operation_id'],32);resource=t._hex(p['resource_id'],32)
        if stream=='membership':
            payload=t._obj(p['payload'],('retained_run_id','seen_run_reservation','family','public_intent_sha256','journal_sequence'))
            current={'operation_id':op,'resource_id':resource,'family':t._enum(payload['family'],t.FAMILIES),
                'public_intent_sha256':t._hex(payload['public_intent_sha256'],64)}
            if op in self._ops or resource in self._resources:raise ValueError('IDENTITY_REUSE')
            expected_payload={'retained_run_id':self.run_id,'seen_run_reservation':'PENDING','family':current['family'],
                'public_intent_sha256':current['public_intent_sha256'],'journal_sequence':wanted}
        else:
            current=self._current
            if op!=current['operation_id'] or resource!=current['resource_id']:raise ValueError('OPERATION_CHANGED')
            if stream=='journal':expected_payload={'membership_record_sha256':self._tips['membership'],'family':current['family'],
                'public_intent_sha256':current['public_intent_sha256']}
            elif stream=='expected_tip':expected_payload={'membership_record_sha256':self._tips['membership'],
                'journal_record_sha256':self._tips['journal'],'journal_sequence':wanted,'tip_independence':'NOT_PROVEN'}
            else:
                receipt={'namespace_id':self.namespace_id,'run_id':self.run_id,'operation_id':op,'resource_id':resource,'sequence':wanted,
                    'membership_record_sha256':self._tips['membership'],'journal_record_sha256':self._tips['journal'],
                    'tip_record_sha256':self._tips['expected_tip'],'scope':t.SCOPE,'state':'AWAITING_CALLER_METADATA_CONFIRMATION',
                    'effect_authority':'NONE','admission_authority':'NONE','tip_independence':'NOT_PROVEN','pending_ownership':True}
                expected_payload={'receipt_sha256':t._sha(t._canonical(receipt)),'caller_confirmation':'SUPPLIED_METADATA_ONLY',
                    'journal_record_sha256':self._tips['journal'],'tip_record_sha256':self._tips['expected_tip']}
        expected={'format':'LPFXTXN1','namespace_id':self.namespace_id,'original_run':self._run,'owner_token':self.owner_token,
            'declared_store_id':self.store_id,'stream':stream,'sequence':wanted,'previous_record_sha256':previous,
            'operation_id':op,'resource_id':resource,'payload':expected_payload}
        if record!=t._canonical(expected)+b'\n':raise ValueError('RECORD_BINDING_OR_CANONICAL_BYTES')
        return current

    def append_and_acknowledge(self,stream,record,*,expected_sequence,previous_record_sha256):
        with self._lock:
            if self._failed or self._closed:raise t.TransactionFailure('PHYSICAL_SESSION_DISABLED')
            if self._busy:
                self._failed=True;raise t.TransactionFailure('PHYSICAL_SESSION_REENTRY')
            self._busy=True
            try:
                current=self._record(stream,record,expected_sequence,previous_record_sha256);self._check()
                if self._position==0:
                    self._sequence+=1;self._ops.add(current['operation_id']);self._resources.add(current['resource_id']);self._current=current
                self._append_file(stream+'.jsonl',record);self._check()
                digest=t._sha(record);self._tips[stream]=digest;self._position=(self._position+1)%len(t.STREAMS)
                ack={'namespace_id':self.namespace_id,'run_id':self.run_id,'owner_token':self.owner_token,'store_id':self.store_id,
                    'stream':stream,'sequence':expected_sequence,'previous_record_sha256':previous_record_sha256,
                    'record_sha256':digest,'bytes_appended':len(record),'status':'ACK_REPORTED'}
                self._event('ack.produced',ack);return ack
            except BaseException as error:
                self._failed=True;self._busy=False
                try:self.close()
                except BaseException:pass
                if not isinstance(error,Exception):raise
                raise t.TransactionFailure('PHYSICAL_TRANSACTION_APPEND_FAILED_OR_UNCERTAIN') from None
            finally:self._busy=False

    def snapshot(self):
        with self._lock:
            return t._canonical({'original_run':self._run,'namespace_id':self.namespace_id,'sequence':self._sequence,
                'next_stream':t.STREAMS[self._position],'file_identities':self._identities,'reported_tips':self._tips,
                'reported_expected_bytes':{k:len(v) for k,v in self._expected.items()},'events':[json.loads(x) for x in self._events],
                'pending_ownership':True,'closed':self._closed,'failed':self._failed,'effect_authority':'NONE','admission_authority':'NONE',
                'tip_independence':'NOT_PROVEN','missing_integrations':t.MISSING})

    def close(self):
        with self._lock:
            if self._busy:
                self._failed=True;raise t.TransactionFailure('PHYSICAL_SESSION_REENTRY')
            if self._closed:return
            self._closed=True;self._failed=True;self._event('close.attempted',{})
            try:self._directory.close();self._event('close.reported',{})
            except BaseException as error:
                self._event('close.uncertain',{})
                if not isinstance(error,Exception):raise
                raise t.TransactionFailure('PHYSICAL_TRANSACTION_CLOSE_UNCERTAIN') from None

    def __reduce__(self):raise TypeError('Physical transaction sessions cannot be copied.')
