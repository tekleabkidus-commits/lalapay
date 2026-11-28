"""Proposed public metadata transaction coordinator. Storage/clock deny by default."""
from dataclasses import dataclass
import hashlib
import json
import threading
from typing import Protocol

CONTRACT_SHA256='f14adfb6c3a0786f3c52ff77ba4d30f885254b4ec8cc93384d7bfa29cdc878b5'
OWNER_SHA256='f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e'
ZERO='0'*64
STREAMS=('membership','journal','expected_tip','receipt_ack')
FAMILIES=('broker-process','client-processes','native-process-families','private-leases','database-sessions',
    'broker-channels-and-fds','encrypted-object-map','root-custodian','network-namespace',
    'mount-namespace-and-tmpfs','pid-namespace','public-trust-contexts','host-residue')
MAX_OPERATIONS=64
MAX_RECORD=8192
SCOPE='PUBLIC_TRANSACTION_BOOKKEEPING_ONLY_NO_OPERATIONAL_AUTHORITY'
MISSING=('TRUSTWORTHY_DURABLE_MEMBERSHIP_AND_SEEN_RUN_STORAGE','INDEPENDENT_EXPECTED_TIP_AUTHORITY',
    'ACTUAL_LINUX_AND_CRASH_TRANSACTION_QUALIFICATION','AUTHORIZED_POST_BROKER_RECOVERY_WRITER',
    'ORIGINAL_DEADLINE_INDEPENDENT_WATCHDOG','ACTUAL_RESOURCE_IDENTITY_AND_ABSENCE',
    'EXACT_ADOPTED_SOURCE_AND_QUALIFIED_RUN_AUTHORITY','COMPLETE_VERIFIED_CLEANUP')


class TransactionFailure(RuntimeError):pass
class TransactionExecutionUnavailable(RuntimeError):pass


def _obj(value,keys):
    if type(value) is not dict or len(value)!=len(keys) or any(type(k) is not str for k in value):raise ValueError()
    p=value.copy()
    if any(type(k) is not str for k in p) or p.keys()!=set(keys):raise ValueError()
    return p


def _hex(value,n):
    if type(value) is not str or len(value)!=n or any(c not in '0123456789abcdef' for c in value):raise ValueError()
    return value


def _int(value,maximum=2**63-1):
    if type(value) is not int or not 0<=value<=maximum:raise ValueError()
    return value


def _enum(value,allowed):
    if type(value) is not str or value not in allowed:raise ValueError()
    return value


def _canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
def _sha(value):return hashlib.sha256(value).hexdigest()


def _run(value):
    p=_obj(value,('run_id','plane','clock_epoch_id','started_monotonic_ns','deadline_monotonic_ns','started_unix_ms',
                  'expires_at_unix_ms','public_profile_sha256','contract_sha256','owner_sha256'))
    out={**{k:_hex(p[k],32) for k in ('run_id','clock_epoch_id')},'plane':_enum(p['plane'],('local','ci')),
        **{k:_int(p[k]) for k in ('started_monotonic_ns','deadline_monotonic_ns','started_unix_ms','expires_at_unix_ms')},
        **{k:_hex(p[k],64) for k in ('public_profile_sha256','contract_sha256','owner_sha256')}}
    duration=out['deadline_monotonic_ns']-out['started_monotonic_ns'];wall=out['expires_at_unix_ms']-out['started_unix_ms']
    if (out['contract_sha256']!=CONTRACT_SHA256 or out['owner_sha256']!=OWNER_SHA256 or not 0<duration<=1800000000000
            or not 0<wall<=1800000 or abs(duration-wall*1000000)>1000000):raise ValueError()
    return out


def _intent(value):
    p=_obj(value,('operation_id','resource_id','family','public_intent_sha256'))
    return {'operation_id':_hex(p['operation_id'],32),'resource_id':_hex(p['resource_id'],32),
        'family':_enum(p['family'],FAMILIES),'public_intent_sha256':_hex(p['public_intent_sha256'],64)}


class TransactionSession(Protocol):
    namespace_id:str
    run_id:str
    owner_token:str
    store_id:str
    created_new:bool
    def append_and_acknowledge(self,stream:str,record:bytes,*,expected_sequence:int,previous_record_sha256:str)->dict:...
    def close(self)->None:...


class TransactionStorage(Protocol):
    # Must atomically claim exclusive fresh namespace and retain pending run/seen
    # ownership before returning. Close never clears that retained ownership.
    def open_new(self,namespace_id:str,run_metadata:bytes)->TransactionSession:...


class UnavailableTransactionStorage:
    def open_new(self,*args,**kwargs):raise TransactionFailure('TRANSACTION_STORAGE_UNAVAILABLE')


def _unavailable_clock():raise TransactionFailure('TRANSACTION_CLOCK_UNAVAILABLE')


@dataclass(frozen=True)
class BookkeepingReceipt:
    metadata:bytes
    metadata_sha256:str
    operation_id:str
    sequence:int
    scope:str=SCOPE
    effect_authority:str='NONE'
    admission_authority:str='NONE'
    tip_independence:str='NOT_PROVEN'
    pending_ownership:bool=True


@dataclass(frozen=True)
class Confirmation:
    operation_id:str
    sequence:int
    status:str='CALLER_AND_STORAGE_ACKNOWLEDGMENTS_REPORTED_ONLY'
    effect_authority:str='NONE'
    admission_authority:str='NONE'
    pending_ownership:bool=True


@dataclass(frozen=True)
class TransactionSnapshot:
    original_run_metadata:bytes
    state:str
    attempts:tuple
    events:tuple
    reported_stream_tips:tuple
    sequence:int
    scope:str=SCOPE
    pending_ownership:bool=True
    effect_authority:str='NONE'
    admission_authority:str='NONE'
    tip_independence:str='NOT_PROVEN'
    source_adoption:str='NOT_ADOPTED'
    missing_integrations:tuple=MISSING


class TransactionCoordinator:
    """One pending run, serialized single-attempt identities, no resume or effects.

    Storage and clock adapters are explicit trusted integration/test seams. Their
    returned acknowledgments are checked reports, not independent trust proofs.
    """
    def __init__(self,namespace_id,run,*,storage=None,clock=None):
        self._lock=threading.RLock();self._busy=True;self._terminal=False;self._closed=False
        self._session=None;self._session_closed=False;self._events=[];self._attempts=[]
        self._operation_ids=set();self._resource_ids=set();self._sequence=0;self._awaiting=None
        self._tips={stream:ZERO for stream in STREAMS};self._last_clock=None
        try:
            self._namespace=_hex(namespace_id,32);self._run=_run(run);self._run_metadata=_canonical(self._run)
            self._clock=clock if clock is not None else _unavailable_clock
            if not callable(self._clock):raise ValueError()
            self._check_clock()
            self._event('owner.open.attempted',{'namespace_id':self._namespace,'original_run':self._run})
            provider=storage if storage is not None else UnavailableTransactionStorage()
            self._session=provider.open_new(self._namespace,self._run_metadata)
            # Adapter object properties are trusted seam calls; values still
            # require exact builtin types before comparison or record retention.
            ns=_hex(self._session.namespace_id,32);rid=_hex(self._session.run_id,32)
            self._owner_token=_hex(self._session.owner_token,32);self._store_id=_hex(self._session.store_id,32)
            if ns!=self._namespace or rid!=self._run['run_id'] or type(self._session.created_new) is not bool or self._session.created_new is not True:raise ValueError()
            if not callable(self._session.append_and_acknowledge) or not callable(self._session.close):raise ValueError()
            self._event('owner.open.acknowledged',{'owner_token':self._owner_token,'reported_store_id':self._store_id})
            self._alive();self._check_clock()
        except BaseException as error:
            self._fail('CONSTRUCTION_FAILED_OR_UNCERTAIN')
            if not isinstance(error,Exception):raise
            raise TransactionFailure('TRANSACTION_CONSTRUCTION_FAILED_OR_UNCERTAIN') from None
        finally:self._busy=False

    def _event(self,kind,payload):
        self._events.append(_canonical({'kind':kind,'payload':payload}))

    def _alive(self):
        if self._terminal or self._closed:raise TransactionFailure('TRANSACTION_DISABLED')

    def _check_clock(self):
        self._alive()
        sample=_obj(self._clock(),('clock_epoch_id','monotonic_ns'))
        epoch=_hex(sample['clock_epoch_id'],32);now=_int(sample['monotonic_ns'])
        self._event('clock.reported',{'clock_epoch_id':epoch,'monotonic_ns':now})
        self._alive()
        if (epoch!=self._run['clock_epoch_id'] or not self._run['started_monotonic_ns']<=now<self._run['deadline_monotonic_ns']
                or self._last_clock is not None and now<self._last_clock):raise TransactionFailure('ORIGINAL_CLOCK_OR_DEADLINE_UNAVAILABLE')
        self._last_clock=now

    def _close_session(self):
        if self._session is not None and not self._session_closed:
            self._session_closed=True;self._event('owner.close.attempted',{})
            try:self._session.close();self._event('owner.close.reported',{})
            except BaseException as error:
                self._event('owner.close.uncertain',{})
                if not isinstance(error,Exception):raise

    def _fail(self,reason):
        self._terminal=True;self._event('transaction.terminal_uncertainty',{'reason':reason})
        self._close_session()

    def _dispatch(self,action):
        with self._lock:
            self._alive()
            if self._busy:
                self._terminal=True;self._event('transaction.reentry.denied',{})
                raise TransactionFailure('TRANSACTION_REENTRY_DENIED')
            self._busy=True
            try:
                result=action();self._alive();return result
            except BaseException as error:
                self._fail('OPERATION_FAILED_OR_UNCERTAIN')
                if not isinstance(error,Exception):raise
                raise TransactionFailure('TRANSACTION_FAILED_OR_UNCERTAIN') from None
            finally:self._busy=False

    def _record(self,stream,attempt,payload):
        raw=_canonical({'format':'LPFXTXN1','namespace_id':self._namespace,'original_run':self._run,
            'owner_token':self._owner_token,'declared_store_id':self._store_id,'stream':stream,'sequence':attempt['sequence'],
            'previous_record_sha256':self._tips[stream],'operation_id':attempt['intent']['operation_id'],
            'resource_id':attempt['intent']['resource_id'],'payload':payload})+b'\n'
        if len(raw)>MAX_RECORD:raise ValueError()
        return raw

    def _append(self,stream,attempt,payload):
        self._alive();self._check_clock()
        record=self._record(stream,attempt,payload);digest=_sha(record);previous=self._tips[stream]
        attempt['attempted_streams'].append(stream);attempt['attempted_records'][stream]=record.decode('ascii')
        self._event('storage.append.attempted',{'stream':stream,'sequence':attempt['sequence'],'operation_id':attempt['intent']['operation_id'],'record_sha256':digest})
        ack=self._session.append_and_acknowledge(stream,record,expected_sequence=attempt['sequence'],previous_record_sha256=previous)
        expected={'namespace_id':self._namespace,'run_id':self._run['run_id'],'owner_token':self._owner_token,'store_id':self._store_id,
            'stream':stream,'sequence':attempt['sequence'],'previous_record_sha256':previous,'record_sha256':digest,
            'bytes_appended':len(record),'status':'ACK_REPORTED'}
        value=_obj(ack,tuple(expected))
        # Type validation precedes equality for each field; no subclass/foreign
        # value can reach comparison or the owned acknowledgment history.
        if any(type(value[k]) is not type(v) for k,v in expected.items()) or value!=expected:raise ValueError()
        attempt['acknowledged_streams'].append(stream);attempt['reported_acknowledgments'][stream]=value
        self._tips[stream]=digest
        self._event('storage.ack.reported',value)
        self._alive();self._check_clock()
        return digest

    def register_intent(self,intent):
        def action():
            value=_intent(intent)
            if self._awaiting is not None:raise TransactionFailure('PRIOR_RECEIPT_CONFIRMATION_REQUIRED')
            if (value['operation_id'] in self._operation_ids or value['resource_id'] in self._resource_ids
                    or self._sequence>=MAX_OPERATIONS):raise TransactionFailure('ATTEMPT_REUSE_OR_BOUND')
            self._sequence+=1;self._operation_ids.add(value['operation_id']);self._resource_ids.add(value['resource_id'])
            attempt={'sequence':self._sequence,'intent':value,'attempted_streams':[],'acknowledged_streams':[],
                'attempted_records':{},'reported_acknowledgments':{},'receipt_offered':False,'receipt_confirmed':False}
            self._attempts.append(attempt);self._event('transaction.identity.reserved',{'sequence':self._sequence,'intent':value})
            member=self._append('membership',attempt,{'retained_run_id':self._run['run_id'],'seen_run_reservation':'PENDING',
                'family':value['family'],'public_intent_sha256':value['public_intent_sha256'],'journal_sequence':self._sequence})
            journal=self._append('journal',attempt,{'membership_record_sha256':member,'family':value['family'],
                'public_intent_sha256':value['public_intent_sha256']})
            tip=self._append('expected_tip',attempt,{'membership_record_sha256':member,'journal_record_sha256':journal,
                'journal_sequence':self._sequence,'tip_independence':'NOT_PROVEN'})
            data=_canonical({'namespace_id':self._namespace,'run_id':self._run['run_id'],'operation_id':value['operation_id'],
                'resource_id':value['resource_id'],'sequence':self._sequence,'membership_record_sha256':member,
                'journal_record_sha256':journal,'tip_record_sha256':tip,'scope':SCOPE,'state':'AWAITING_CALLER_METADATA_CONFIRMATION',
                'effect_authority':'NONE','admission_authority':'NONE','tip_independence':'NOT_PROVEN','pending_ownership':True})
            receipt=BookkeepingReceipt(data,_sha(data),value['operation_id'],self._sequence)
            self._awaiting=(receipt,attempt);attempt['receipt_offered']=True
            attempt['offered_receipt_metadata']=data.decode('ascii');attempt['offered_receipt_sha256']=receipt.metadata_sha256
            self._event('receipt.offered',{'operation_id':receipt.operation_id,'receipt_sha256':receipt.metadata_sha256})
            return receipt
        return self._dispatch(action)

    def confirm_receipt(self,confirmation):
        def action():
            p=_obj(confirmation,('operation_id','receipt_sha256'))
            value={'operation_id':_hex(p['operation_id'],32),'receipt_sha256':_hex(p['receipt_sha256'],64)}
            if self._awaiting is None:raise TransactionFailure('NO_PENDING_RECEIPT')
            receipt,attempt=self._awaiting
            if value['operation_id']!=receipt.operation_id or value['receipt_sha256']!=receipt.metadata_sha256:raise TransactionFailure('RECEIPT_BINDING_INVALID')
            self._event('receipt.caller_confirmation.reported',value)
            self._append('receipt_ack',attempt,{'receipt_sha256':receipt.metadata_sha256,'caller_confirmation':'SUPPLIED_METADATA_ONLY',
                'journal_record_sha256':self._tips['journal'],'tip_record_sha256':self._tips['expected_tip']})
            attempt['receipt_confirmed']=True;self._awaiting=None
            self._event('receipt.confirmation.acknowledged',value)
            return Confirmation(receipt.operation_id,receipt.sequence)
        return self._dispatch(action)

    def snapshot(self):
        with self._lock:
            state='CLOSED_PENDING' if self._closed else 'TERMINAL_UNCERTAIN_PENDING' if self._terminal else 'AWAITING_RECEIPT_CONFIRMATION' if self._awaiting else 'READY_FOR_PUBLIC_INTENT'
            return TransactionSnapshot(self._run_metadata,state,tuple(_canonical(x) for x in self._attempts),tuple(self._events),
                tuple(sorted(self._tips.items())),self._sequence)

    def close(self):
        with self._lock:
            if self._busy:
                self._terminal=True;self._event('transaction.reentry.denied',{})
                raise TransactionFailure('TRANSACTION_REENTRY_DENIED')
            if self._closed:return
            self._closed=True;self._terminal=True;self._close_session()

    def execute_effect(self,*args,**kwargs):
        raise TransactionExecutionUnavailable('Bookkeeping receipts authorize no resource, admission, cleanup, resume, renewal or writer operation.')

    def __reduce__(self):raise TypeError('Transaction owners cannot be copied or serialized.')
