"""Lossless inert producer journal boundary. No runtime/material activation or backend creation."""
from datetime import datetime,timezone
from dataclasses import dataclass
import json
import threading

from audit_catalog import CatalogContext
from audit_journal import UnavailableAppend
from precheck import FixtureExecutionDisabled
from producer_events import BEGIN,PENDING,validate_event,validate_principals
from protocol import _finite_time

SCOPE='INERT_PRODUCER_JOURNAL_NO_ISSUANCE_OR_QUALIFIED_DURABILITY'


class ProducerJournalFailure(RuntimeError):
    pass


@dataclass(frozen=True,repr=False)
class BoundProducerSink:
    """An in-process composition binding, not kernel authentication or an external API."""
    _journal: object
    _producer_id: str
    _family: str
    _principal: object
    def append_and_sync(self,event):
        return self._journal._append(self,event)
    def __reduce__(self):
        raise TypeError('Producer sink bindings cannot be copied or serialized.')


class ProducerJournal:
    def __init__(self,context,*,principals,clock,utc_clock=None,backend=None,on_failure=None):
        if type(context) is not CatalogContext:raise ProducerJournalFailure('JOURNAL_BINDING_INVALID')
        try:context.validate();validate_principals(principals,context)
        except Exception:raise ProducerJournalFailure('JOURNAL_BINDING_INVALID') from None
        self._context=context
        self._clock=clock
        self._utc=utc_clock if utc_clock is not None else lambda:datetime.now(timezone.utc)
        self._backend=backend if backend is not None else UnavailableAppend()
        self._on_failure=on_failure if on_failure is not None else lambda code:None
        self._lock=threading.RLock()
        self._busy=False
        self._disabled=False
        self._global_sequence=0
        self._last_time=None
        self._producer_attempts={'lifecycle':0,'native':0}
        self._requests={p.consumer:{'next':1,'pending':None} for p in principals}
        self._sinks={name:BoundProducerSink(self,name,name,None) for name in ('lifecycle','native')}
        self._sinks.update({'protocol.'+p.consumer:BoundProducerSink(self,'protocol.'+p.consumer,'protocol',p) for p in principals})

    @property
    def disabled(self):
        with self._lock:return self._disabled

    def sink(self,producer_id):
        """Only trusted composition obtains these six fixed bindings; no new/reset binding."""
        if type(producer_id) is not str or producer_id not in self._sinks:
            raise ProducerJournalFailure('UNKNOWN_PRODUCER_BINDING')
        return self._sinks[producer_id]

    def _source_identity(self,sink,event):
        if sink._family in ('lifecycle','native'):
            previous=self._producer_attempts[sink._family]
            if event['sequence']<=previous or (previous==0 and event['sequence']!=1):
                raise ProducerJournalFailure('PRODUCER_ATTEMPT_REUSE_OR_RESUME')
            self._producer_attempts[sink._family]=event['sequence']
            return {'producer_attempt_id':event['sequence'],'unobserved_producer_attempts_before':event['sequence']-previous-1,
                    'protocol_request_id':None,'request_audit_stage':None}
        state=self._requests[sink._principal.consumer]
        signature=(event['reference'],event['correlation_id'])
        if event['sequence']!=state['next'] or state['next']>64:
            raise ProducerJournalFailure('PROTOCOL_REQUEST_SEQUENCE_INVALID')
        if event['outcome']==BEGIN:
            if state['pending'] is not None:raise ProducerJournalFailure('PROTOCOL_REQUEST_ALREADY_PENDING')
            state['pending']=signature
            stage='METADATA_BEFORE_STORE_ACCESS'
        else:
            if event['outcome']!=PENDING or state['pending']!=signature:raise ProducerJournalFailure('PROTOCOL_PENDING_BINDING_MISMATCH')
            state['pending']=None;state['next']+=1
            stage='RESPONSE_VALIDATED_PENDING_FINAL_CHECKS'
        return {'producer_attempt_id':None,'unobserved_producer_attempts_before':None,
                'protocol_request_id':event['sequence'],'request_audit_stage':stage}

    def _append(self,sink,event):
        with self._lock:
            if self._disabled:raise ProducerJournalFailure('PRODUCER_JOURNAL_DISABLED')
            if self._busy:raise ProducerJournalFailure('PRODUCER_JOURNAL_REENTRY_DENIED')
            self._busy=True
            try:
                if (type(sink) is not BoundProducerSink or type(sink._producer_id) is not str
                        or self._sinks.get(sink._producer_id) is not sink or sink._journal is not self):
                    raise ProducerJournalFailure('UNSEALED_PRODUCER_BINDING')
                copied=validate_event(event,context=self._context,family=sink._family,principal=sink._principal)
                observed=copied['observed_monotonic'] if sink._family=='protocol' else copied['last_valid_monotonic']
                now,utc=self._clock(),self._utc()
                if (not _finite_time(now) or now<observed or self._last_time is not None and now<self._last_time
                        or type(utc) is not datetime or utc.tzinfo is None or utc.utcoffset().total_seconds()!=0):
                    raise ProducerJournalFailure('JOURNAL_CLOCK_INVALID')
                if self._global_sequence+1>=2**64:raise ProducerJournalFailure('JOURNAL_SEQUENCE_EXHAUSTED')
                identity=self._source_identity(sink,copied)
                # Reserve before external append. Every uncertain attempt owns its
                # identity; terminal failure never resumes this sink or counter.
                self._global_sequence+=1
                meanings={
                    'protocol':{'consumer_uid':'REGISTERED_CHANNEL_METADATA','actor':'NOT_ADDED','completion':'PENDING_NOT_DELIVERY'},
                    'lifecycle':{'consumer_uid':'NOT_RECORDED','actor':'NOT_ADDED','completion':'INERT_STATE_ONLY'},
                    'native':{'consumer_uid':'NATIVE_RECIPIENT_OR_RESOURCE_OWNER_WHEN_PRESENT','actor':'NOT_ADDED','completion':'INERT_SUBSET_ONLY'},
                }
                envelope={'schema_version':1,'scope':SCOPE,'plane':self._context.plane,'run_id':self._context.run_id,
                          'contract_sha256':self._context.contract_sha256,'journal_global_id':self._global_sequence,
                          'utc':utc.isoformat(),'monotonic':now,'producer_id':sink._producer_id,'producer_family':sink._family,
                          **identity,'meaning':meanings[sink._family],'original_event':copied}
                line=(json.dumps(envelope,sort_keys=True,separators=(',',':'),allow_nan=False,ensure_ascii=True)+'\n').encode('ascii')
                if len(line)>4096:raise ProducerJournalFailure('PRODUCER_JOURNAL_RECORD_TOO_LARGE')
                self._backend.append_and_fsync(line)
                after=self._clock()
                if not _finite_time(after) or after<now:raise ProducerJournalFailure('JOURNAL_POST_APPEND_CLOCK_INVALID')
                self._last_time=after
                return
            except Exception:
                self._disabled=True
            finally:self._busy=False
        # Notify only after publishing terminal state and releasing the lock.
        try:self._on_failure('PRODUCER_JOURNAL_FAILED_OR_UNCERTAIN')
        except Exception:pass
        raise ProducerJournalFailure('PRODUCER_JOURNAL_FAILED_OR_UNCERTAIN') from None

    def issue_material(self,*args,**kwargs):
        raise FixtureExecutionDisabled('Inert producer journaling grants no material or runtime authority.')

    def __reduce__(self):
        raise TypeError('Producer journal cannot be copied or serialized.')
