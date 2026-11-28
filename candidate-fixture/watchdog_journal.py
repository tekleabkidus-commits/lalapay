"""Lossless watchdog intent journal preparation; no backend/effect by default."""
from dataclasses import dataclass
import hashlib
import json
import threading
from watchdog_controller import ACTIONS,SCOPE as REQUEST_SCOPE,_run,_inventory,_obj,_hex,_int,_enum,_json

SCOPE='INERT_WATCHDOG_INTENT_JOURNAL_NO_DURABILITY_OR_EFFECT_AUTHORITY'
MAX_REQUEST=131072
MAX_RECORD=135168
MISSING=('AUTHENTIC_HOST_COMPOSITION_AND_LAUNCHER','DURABLE_SINGLE_WRITER_AND_EXPECTED_TIP',
    'AUTHORIZED_POST_BROKER_CORRECTIVE_WRITER','ACTUAL_REGISTERED_IDENTITY_AND_ABSENCE',
    'QUALIFIED_EXACT_ACTUATOR','INDEPENDENT_CLOCK_AND_HOST_DEADLINE_ENFORCEMENT',
    'EXACT_ADOPTED_SOURCE_AND_QUALIFIED_RUN','COMPLETE_CLEANUP_AND_RESTART_ADMISSION')


class WatchdogJournalFailure(RuntimeError):pass
class WatchdogJournalUnavailable(RuntimeError):pass
def _sha(raw):return hashlib.sha256(raw).hexdigest()
def _unavailable(*args):raise WatchdogJournalUnavailable('WATCHDOG_JOURNAL_DEPENDENCY_UNAVAILABLE')


def _pairs(items):
    result={}
    for key,value in items:
        if key in result:raise ValueError()
        result[key]=value
    return result


def _constant(value):raise ValueError()


def _composition(value):
    p=_obj(value,('composition_id','journal_id','controller_code_sha256','composition_profile_sha256'))
    return {**{k:_hex(p[k],32) for k in ('composition_id','journal_id')},
        **{k:_hex(p[k],64) for k in ('controller_code_sha256','composition_profile_sha256')}}


def _request(raw,run,inventory):
    if type(raw) is not bytes or not 0<len(raw)<=MAX_REQUEST:raise ValueError()
    p=_obj(json.loads(raw.decode('ascii'),object_pairs_hook=_pairs,parse_constant=_constant),
        ('scope','original_run','registered_sha256','action','mode','present_targets','absence_reports'))
    _enum(p['scope'],(REQUEST_SCOPE,));original=_run(p['original_run'])
    if _json(original)!=_json(run) or _hex(p['registered_sha256'],64)!=_sha(_json(inventory)):raise ValueError()
    mode=_enum(p['mode'],('ORDERLY','FAILURE'));action=_enum(p['action'],tuple(a for a,_ in ACTIONS))
    if mode=='FAILURE' and action in (a for a,_ in ACTIONS[:2]):raise ValueError()
    families=dict(ACTIONS)[action];required=[]
    for family in families:
        if not inventory[family]:raise ValueError()
        required += [{'family':family,**row} for row in inventory[family]]
    expected={r['resource_id']:r for r in required};seen=set();normalized={}
    for group in ('present_targets','absence_reports'):
        rows=p[group]
        if type(rows) is not list or len(rows)>256 or (group=='present_targets' and not rows):raise ValueError()
        normalized[group]=[]
        for row in rows:
            q=_obj(row,('family','resource_id','public_identity_sha256','registration_evidence_id','identity_evidence_id','absence_evidence_id'))
            item={'family':_enum(q['family'],families),'resource_id':_hex(q['resource_id'],32),
                'public_identity_sha256':_hex(q['public_identity_sha256'],64),
                'registration_evidence_id':_hex(q['registration_evidence_id'],32),'identity_evidence_id':_hex(q['identity_evidence_id'],32),
                'absence_evidence_id':None if q['absence_evidence_id'] is None else _hex(q['absence_evidence_id'],32)}
            rid=item['resource_id']
            if rid in seen or rid not in expected:raise ValueError()
            if any(item[k]!=v for k,v in expected[rid].items()):raise ValueError()
            if (group=='absence_reports')!=(item['absence_evidence_id'] is not None):raise ValueError()
            seen.add(rid);normalized[group].append(item)
        group_ids=[r['resource_id'] for r in normalized[group]]
        if group_ids!=[r['resource_id'] for r in required if r['resource_id'] in group_ids]:raise ValueError()
    if seen!=set(expected) or len(seen)>256:raise ValueError()
    if action in (a for a,_ in ACTIONS[:2]) and normalized['absence_reports']:raise ValueError()
    out={'scope':REQUEST_SCOPE,'original_run':original,'registered_sha256':p['registered_sha256'],
        'action':action,'mode':mode,**normalized}
    if _json(out)!=raw:raise ValueError()
    return out


@dataclass(frozen=True)
class JournalSnapshot:
    metadata:bytes
    metadata_sha256:str
    scope:str=SCOPE
    effect_authority:str='NONE'
    admission_authority:str='NONE'
    cleanup_authority:str='NONE'
    assessment041_authority:str='NONE'
    source_adoption:str='NOT_ADOPTED'
    missing_integrations:tuple=MISSING


@dataclass(frozen=True,repr=False)
class BoundWatchdogAction:
    _journal:object
    def __call__(self,request):return self._journal._invoke(self,request)
    def __reduce__(self):raise TypeError('Watchdog journal binding cannot be copied.')


class WatchdogIntentJournal:
    """One in-process composition/run; one intent/outcome pair per action at most.

    Injected backend, clock and action are TEST seams. No persistence, producer
    catalog translation, host identity verification or operational effect exists.
    """
    def __init__(self,original_run,registered,composition,*,test_append=None,test_action=None,clock=None):
        try:
            self._run=_run(original_run);self._inventory=_inventory(registered);self._composition=_composition(composition)
            for dependency in (test_append,test_action,clock):
                if dependency is not None and not callable(dependency):raise ValueError()
        except Exception:raise WatchdogJournalFailure('WATCHDOG_JOURNAL_BINDING_INVALID') from None
        self._append_callback=test_append if test_append is not None else _unavailable
        self._action=test_action if test_action is not None else _unavailable
        self._clock_callback=clock if clock is not None else _unavailable
        self._lock=threading.RLock();self._busy=False;self._disabled=False;self._sequence=0;self._last_clock=None
        self._intents=set();self._actions=set();self._events=[];self._failures=[];self._records=[]
        self._sink=BoundWatchdogAction(self)

    def sink(self):return self._sink
    def _event(self,kind,data):self._events.append(_json({'kind':kind,'data':data}))
    def _fail(self,reason):
        self._disabled=True
        if reason not in self._failures:self._failures.append(reason);self._event('failure',{'reason':reason})
    def _available(self):
        if self._disabled:raise WatchdogJournalFailure('WATCHDOG_JOURNAL_DISABLED')

    def snapshot(self):
        with self._lock:
            raw=_json({'scope':SCOPE,'original_run':self._run,'registered_sha256':_sha(_json(self._inventory)),
                'composition':self._composition,'disabled':self._disabled,'state':'CLEANUP_PENDING',
                'journal_sequence':self._sequence,'intent_ids':sorted(self._intents),'actions':sorted(self._actions),
                'events':[json.loads(e) for e in self._events],'records':[json.loads(r) for r in self._records],
                'failures':self._failures,'verified_actions':[],'durability':'NOT_ESTABLISHED_IN_MEMORY_ONLY',
                'actor_authority':'UNAVAILABLE','host_independence':'NOT_ESTABLISHED'})
            return JournalSnapshot(raw,_sha(raw))

    def _clock(self):
        p=_obj(self._clock_callback(),('epoch_id','monotonic_ns','unix_ms'))
        clock={'epoch_id':_hex(p['epoch_id'],32),'monotonic_ns':_int(p['monotonic_ns']),'unix_ms':_int(p['unix_ms'])}
        if (clock['epoch_id']!=self._run['clock_epoch_id'] or clock['monotonic_ns']<self._run['started_monotonic_ns']
            or clock['unix_ms']<self._run['started_unix_ms']):raise ValueError()
        if self._last_clock is not None and (clock['monotonic_ns']<self._last_clock['monotonic_ns'] or clock['unix_ms']<self._last_clock['unix_ms']):raise ValueError()
        self._last_clock=clock;self._event('clock.reported',clock);self._available()
        return clock

    def _append_record(self,kind,request,intent_id,outcome):
        self._available()
        if self._sequence>=22:raise ValueError()
        self._sequence+=1;sequence=self._sequence
        self._event('append.preparation_attempted',{'journal_sequence':sequence,'kind':kind,'intent_id':intent_id})
        clock=self._clock()
        record={'schema_version':1,'scope':SCOPE,'composition':self._composition,'journal_sequence':sequence,
            'producer_intent_id':intent_id,'original_request_bytes':len(_json(request)),
            'original_request':request,'record_kind':kind,'action_outcome':outcome,'reported_clock':clock,
            'deadline_relation':'AT_OR_AFTER_ORIGINAL_DEADLINE' if clock['monotonic_ns']>=self._run['deadline_monotonic_ns'] else 'BEFORE_ORIGINAL_DEADLINE',
            'actor_authority':'UNAVAILABLE','durability':'NOT_ESTABLISHED','effect_authority':'NONE'}
        raw=_json(record)+b'\n'
        if len(raw)>MAX_RECORD:raise ValueError()
        self._records.append(raw)
        digest=_sha(raw);self._event('append.invoked',{'journal_sequence':sequence,'record_sha256':digest,'record_bytes':len(raw)})
        reply=_obj(self._append_callback(raw),('composition_id','journal_id','journal_sequence','record_sha256','outcome'))
        ack={**{k:_hex(reply[k],32) for k in ('composition_id','journal_id')},'journal_sequence':_int(reply['journal_sequence']),
            'record_sha256':_hex(reply['record_sha256'],64),'outcome':_enum(reply['outcome'],('APPEND_ACK_REPORTED','PARTIAL_REPORTED','FAILED_REPORTED'))}
        if (ack['composition_id']!=self._composition['composition_id'] or ack['journal_id']!=self._composition['journal_id']
            or ack['journal_sequence']!=sequence or ack['record_sha256']!=digest):raise ValueError()
        self._event('append.reply_received',ack);self._available()
        if ack['outcome']!='APPEND_ACK_REPORTED':raise ValueError()
        self._clock()

    def _invoke(self,sink,raw):
        with self._lock:
            if self._busy:
                self._fail('REENTRANT_CALL');raise WatchdogJournalFailure('WATCHDOG_JOURNAL_REENTRY')
            self._available();self._busy=True
            try:
                if type(sink) is not BoundWatchdogAction or sink is not self._sink or sink._journal is not self:raise ValueError()
                request=_request(raw,self._run,self._inventory);intent_id=_sha(raw);action=request['action']
                if intent_id in self._intents or action in self._actions or len(self._actions)>=11:raise ValueError()
                self._intents.add(intent_id);self._actions.add(action)
                self._event('intent.reserved',{'producer_intent_id':intent_id,'original_request':request})
                try:self._append_record('BEFORE_ACTION_INTENT',request,intent_id,None)
                except BaseException:
                    self._fail('BEFORE_INTENT_RECORD_UNCERTAIN');raise
                self._available()
                if action in (a for a,_ in ACTIONS[:2]) and self._last_clock['monotonic_ns']>=self._run['deadline_monotonic_ns']:
                    self._fail('ADMIN_ORIGINAL_DEADLINE_REACHED');raise WatchdogJournalFailure('WATCHDOG_ADMIN_EXPIRED')
                self._event('action.invoked',{'producer_intent_id':intent_id})
                error=None;reply=None
                try:
                    value=self._action(raw)
                except BaseException as exc:
                    error=exc;outcome={'status':'CALLBACK_EXCEPTION_UNCERTAIN','reply':None,
                        'exception_class':'ORDINARY_EXCEPTION' if isinstance(exc,Exception) else 'PROCESS_CONTROL_EXCEPTION'}
                    self._event('action.exception_observed',{'producer_intent_id':intent_id,**outcome})
                else:
                    try:
                        p=_obj(value,('intent_id','outcome'))
                        reply={'intent_id':_hex(p['intent_id'],64),'outcome':_enum(p['outcome'],('ACK_REPORTED','PARTIAL_REPORTED','FAILED_REPORTED'))}
                        if reply['intent_id']!=intent_id:raise ValueError()
                        outcome={'status':'CALLBACK_REPLY_RECEIVED','reply':reply,'exception_class':None}
                        self._event('action.reply_received',reply)
                    except Exception as exc:
                        error=exc;reply=None;outcome={'status':'CALLBACK_REPLY_INVALID_UNCERTAIN','reply':None,'exception_class':None}
                        self._event('action.invalid_reply',{'producer_intent_id':intent_id})
                try:self._append_record('ACTION_OUTCOME_REPORTED',request,intent_id,outcome)
                except BaseException as exc:
                    self._fail('OUTCOME_RECORD_UNCERTAIN')
                    if error is not None and not isinstance(error,Exception):raise error
                    raise exc
                if error is not None:
                    self._fail('ACTION_OUTCOME_UNCERTAIN');raise error
                self._available()
                if reply['outcome']!='ACK_REPORTED':self._fail('ACTION_REPORTED_NON_ACK')
                self._event('controller.reply_prepared_not_delivery',reply)
                return reply.copy()
            except BaseException as exc:
                self._fail('JOURNAL_FAILED_OR_UNCERTAIN')
                if not isinstance(exc,Exception):raise
                raise WatchdogJournalFailure('WATCHDOG_JOURNAL_FAILED_OR_UNCERTAIN') from None
            finally:self._busy=False

    def execute(self,*args,**kwargs):raise WatchdogJournalUnavailable('WATCHDOG_JOURNAL_EXECUTION_UNAVAILABLE')
    def __reduce__(self):raise TypeError('Watchdog journal cannot be copied.')
