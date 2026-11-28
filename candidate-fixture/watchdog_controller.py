"""Deterministic watchdog preparation; explicit reports and test-only actions."""
from dataclasses import dataclass
import hashlib
import json
import threading

CONTRACT_SHA256='f14adfb6c3a0786f3c52ff77ba4d30f885254b4ec8cc93384d7bfa29cdc878b5'
OWNER_SHA256='f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e'
FAMILIES=('broker-process','client-processes','native-process-families','private-leases','database-sessions',
    'broker-channels-and-fds','encrypted-object-map','root-custodian','network-namespace',
    'mount-namespace-and-tmpfs','pid-namespace','public-trust-contexts','host-residue')
HEALTH=('supervisor','broker','audit','launcher','host','server')
SCOPE='TEST_ONLY_WATCHDOG_DECISIONS_NO_HOST_AUTHORITY'
MISSING=('INDEPENDENT_HOST_PROCESS_AND_LAUNCHER','TRUSTED_CLOCK_EPOCH_AND_TIMING_POLICY',
    'TRUSTWORTHY_COMPLETE_REGISTRATION_AND_EXPECTED_TIP','ACTUAL_IDENTITY_AND_ABSENCE_OBSERVER',
    'QUALIFIED_EXACT_TARGET_ACTUATOR','DURABLE_CORRECTIVE_EVIDENCE_AND_POST_BROKER_WRITER',
    'EXACT_ADOPTED_SOURCE_AND_QUALIFIED_RUN_AUTHORITY','COMPLETE_VERIFIED_CLEANUP_AND_RESTART_RECONCILIATION')
# Ordered logical obligations, not syscall plans. Per-target identity checks occur
# again for each action. Empty families are missing declarations, never absence.
ACTIONS=(
    ('enter-admin-only-teardown',('broker-process','database-sessions')),
    ('audited-admin-disable-logins-and-terminate-sessions',('broker-process','database-sessions')),
    ('revoke-all-access',('broker-process','client-processes','database-sessions','broker-channels-and-fds')),
    ('terminate-clients-and-sessions',('client-processes','database-sessions','broker-channels-and-fds')),
    ('terminate-native-families',('native-process-families',)),
    ('remove-private-leases',('private-leases',)),
    ('remove-encrypted-object-map',('encrypted-object-map',)),
    ('destroy-accessible-root',('root-custodian',)),
    ('terminate-broker-and-pid-namespace',('broker-process','pid-namespace')),
    ('verify-network-tmpfs-fd-trust-absence',('network-namespace','mount-namespace-and-tmpfs','broker-channels-and-fds','public-trust-contexts')),
    ('verify-host-residue',('host-residue',)))


class WatchdogFailure(RuntimeError):pass
class WatchdogExecutionUnavailable(RuntimeError):pass


def _obj(value,keys):
    if type(value) is not dict or len(value)!=len(keys) or any(type(k) is not str for k in value):raise ValueError()
    p=value.copy()
    if any(type(k) is not str for k in p) or p.keys()!=set(keys):raise ValueError()
    return p


def _enum(value,values):
    if type(value) is not str or value not in values:raise ValueError()
    return value


def _hex(value,n):
    if type(value) is not str or len(value)!=n or any(c not in '0123456789abcdef' for c in value):raise ValueError()
    return value


def _int(value):
    if type(value) is not int or not 0<=value<=2**63-1:raise ValueError()
    return value


def _json(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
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


def _inventory(value):
    p=_obj(value,FAMILIES);out={};seen=set()
    for family in FAMILIES:
        rows=p[family]
        if type(rows) is not list or len(rows)>64:raise ValueError()
        out[family]=[]
        for row in rows:
            q=_obj(row,('resource_id','public_identity_sha256','registration_evidence_id'))
            item={'resource_id':_hex(q['resource_id'],32),'public_identity_sha256':_hex(q['public_identity_sha256'],64),
                'registration_evidence_id':_hex(q['registration_evidence_id'],32)}
            if item['resource_id'] in seen:raise ValueError()
            seen.add(item['resource_id']);out[family].append(item)
    if len(seen)>256:raise ValueError()
    return out


def _observation(value,ids):
    p=_obj(value,('original_run','clock','health','phase','admin_lease','resources'))
    run=_run(p['original_run']);q=_obj(p['clock'],('status','epoch_id','monotonic_ns'))
    clock={'status':_enum(q['status'],('REPORTED','MISSING','FAILED')),
        'epoch_id':None if q['epoch_id'] is None else _hex(q['epoch_id'],32),
        'monotonic_ns':None if q['monotonic_ns'] is None else _int(q['monotonic_ns'])}
    if (clock['status']=='REPORTED')!=(clock['epoch_id'] is not None and clock['monotonic_ns'] is not None):raise ValueError()
    if clock['status']!='REPORTED' and (clock['epoch_id'] is not None or clock['monotonic_ns'] is not None):raise ValueError()
    h=_obj(p['health'],HEALTH);health={k:_enum(h[k],('OK_REPORTED','FAILED','MISSING')) for k in HEALTH}
    phase=_enum(p['phase'],('PRECHECK','AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE','INITDB','TLS_START','TLS_VERIFIED','PROVISION','TEST','TEARDOWN','CLEANUP_PENDING'))
    q=_obj(p['admin_lease'],('status','expires_monotonic_ns'))
    lease={'status':_enum(q['status'],('VALID_REPORTED','UNAVAILABLE')),
        'expires_monotonic_ns':None if q['expires_monotonic_ns'] is None else _int(q['expires_monotonic_ns'])}
    if (lease['status']=='VALID_REPORTED')!=(lease['expires_monotonic_ns'] is not None):raise ValueError()
    if type(p['resources']) is not list or len(p['resources'])>256:raise ValueError()
    resources=[];seen=set()
    for row in p['resources']:
        q=_obj(row,('resource_id','status','public_identity_sha256','identity_evidence_id','absence_evidence_id'))
        item={'resource_id':_hex(q['resource_id'],32),'status':_enum(q['status'],('PRESENT_REPORTED','ABSENT_REPORTED','MISSING','MISMATCH','AMBIGUOUS')),
            **{k:None if q[k] is None else _hex(q[k],64 if k=='public_identity_sha256' else 32)
               for k in ('public_identity_sha256','identity_evidence_id','absence_evidence_id')}}
        if item['resource_id'] in seen or item['resource_id'] not in ids:raise ValueError()
        if item['status'] in ('PRESENT_REPORTED','ABSENT_REPORTED') and (item['public_identity_sha256'] is None or item['identity_evidence_id'] is None):raise ValueError()
        if (item['status']=='ABSENT_REPORTED')!=(item['absence_evidence_id'] is not None):raise ValueError()
        seen.add(item['resource_id']);resources.append(item)
    return {'original_run':run,'clock':clock,'health':health,'phase':phase,'admin_lease':lease,'resources':resources}


def _unavailable_observer():raise WatchdogFailure('WATCHDOG_OBSERVER_UNAVAILABLE')
def _unavailable_action(request):raise WatchdogExecutionUnavailable('WATCHDOG_ACTION_UNAVAILABLE')


@dataclass(frozen=True)
class WatchdogSnapshot:
    metadata:bytes
    metadata_sha256:str
    scope:str=SCOPE
    effect_authority:str='NONE'
    admission_authority:str='NONE'
    cleanup_authority:str='NONE'
    assessment041_authority:str='NONE'
    source_adoption:str='NOT_ADOPTED'
    missing_integrations:tuple=MISSING


class WatchdogController:
    """One original run, at most128 serialized steps; actions never verified.

    Observers/actions are trusted injected TEST seams. A blocking callback holds
    the lock and prevents progress. This object is not an independent watchdog.
    """
    def __init__(self,original_run,registered,*,observations=None,test_actions=None):
        try:
            self._run=_run(original_run);self._registered=_inventory(registered)
            if observations is not None and not callable(observations):raise ValueError()
            if test_actions is not None and not callable(test_actions):raise ValueError()
        except Exception:raise WatchdogFailure('WATCHDOG_INPUT_INVALID') from None
        self._original=_json(self._run);self._inventory_bytes=_json(self._registered)
        self._ids={r['resource_id'] for rows in self._registered.values() for r in rows}
        self._observe=observations if observations is not None else _unavailable_observer
        self._act=test_actions if test_actions is not None else _unavailable_action
        self._lock=threading.RLock();self._busy=False;self._blocked=False;self._calls=0;self._last_clock=None
        self._mode='MONITORING';self._denied=False;self._events=[];self._failures=[];self._done=set();self._attempted=set()

    def _event(self,kind,data):self._events.append(_json({'kind':kind,'data':data}))

    def _fail(self,reason,*,block=False):
        if reason not in self._failures:
            self._failures.append(reason);self._event('failure',{'reason':reason})
        self._mode='FAILURE';self._denied=True;self._blocked|=block

    def snapshot(self):
        with self._lock:
            raw=_json({'original_run':self._run,'registered':self._registered,'mode':self._mode,
                'state':'MONITORING_REPORTS_UNVERIFIED' if self._mode=='MONITORING' else 'CLEANUP_PENDING',
                'denied_access_decision_only':self._denied,'progress_blocked':self._blocked,'calls':self._calls,
                'failures':self._failures,'events':[json.loads(e) for e in self._events],
                'attempted_actions':sorted(self._attempted),'reported_obligations':sorted(self._done),
                'verified_actions':[],'all_obligations_reported':all(a in self._done for a,_ in ACTIONS[2:]),
                'durability':'IN_MEMORY_ONLY','independent_observation':'NOT_ESTABLISHED','scope':SCOPE})
            return WatchdogSnapshot(raw,_sha(raw))

    def _collect(self):
        try:obs=_observation(self._observe(),self._ids)
        except BaseException as exc:
            self._fail('OBSERVATION_UNAVAILABLE_OR_INVALID',block=True)
            if not isinstance(exc,Exception):raise
            return None
        self._event('observation.reported',obs)
        if _json(obs['original_run'])!=self._original:
            self._fail('ORIGINAL_RUN_CHANGED',block=True);return None
        clock=obs['clock'];now=clock['monotonic_ns']
        if clock['status']!='REPORTED':self._fail('CLOCK_'+clock['status'])
        elif clock['epoch_id']!=self._run['clock_epoch_id']:self._fail('CLOCK_EPOCH_CHANGED')
        elif now<self._run['started_monotonic_ns'] or (self._last_clock is not None and now<self._last_clock):self._fail('CLOCK_REGRESSED')
        else:
            self._last_clock=now
            if now>=self._run['deadline_monotonic_ns']:self._fail('ORIGINAL_DEADLINE_REACHED')
        for name,status in obs['health'].items():
            if status!='OK_REPORTED':self._fail('HEALTH_'+name.upper()+'_'+status)
        return obs

    def _admin_valid(self,obs,entering):
        lease=obs['admin_lease'];now=obs['clock']['monotonic_ns']
        return (self._mode!='FAILURE' and obs['phase'] in (('PROVISION','TEST') if entering else ('PROVISION','TEST','TEARDOWN'))
            and lease['status']=='VALID_REPORTED' and now is not None
            and now<lease['expires_monotonic_ns']<=self._run['deadline_monotonic_ns'])

    def _targets(self,obs,families):
        found={r['resource_id']:r for r in obs['resources']};present=[];absent=[]
        for family in families:
            if not self._registered[family]:self._fail('REGISTERED_TARGETS_MISSING',block=True);return None
            for declaration in self._registered[family]:
                report=found.get(declaration['resource_id'])
                if report is None or report['status'] not in ('PRESENT_REPORTED','ABSENT_REPORTED') or report['public_identity_sha256']!=declaration['public_identity_sha256']:
                    self._fail('TARGET_IDENTITY_UNCERTAIN',block=True);return None
                item={'family':family,**declaration,'identity_evidence_id':report['identity_evidence_id'],
                    'absence_evidence_id':report['absence_evidence_id']}
                (absent if report['status']=='ABSENT_REPORTED' else present).append(item)
        return present,absent

    def step(self,*,orderly=False):
        with self._lock:
            if self._busy:
                self._fail('REENTRANT_CALL',block=True);return self.snapshot()
            if self._blocked:return self.snapshot()
            if self._calls>=128:
                self._fail('STEP_BOUND_REACHED',block=True);return self.snapshot()
            self._calls+=1;self._busy=True
            try:
                if type(orderly) is not bool:
                    self._fail('INVALID_STEP_REQUEST',block=True);return self.snapshot()
                obs=self._collect()
                if obs is None or self._blocked:return self.snapshot()
                if orderly and self._mode=='MONITORING':
                    if self._admin_valid(obs,True):self._mode='ORDERLY';self._denied=True
                    else:self._fail('ORDERLY_PRECONDITIONS_UNAVAILABLE')
                if self._mode=='MONITORING':return self.snapshot()
                if self._mode=='ORDERLY' and not self._admin_valid(obs,False):self._fail('ORDERLY_PRECONDITIONS_UNAVAILABLE')
                actions=ACTIONS if self._mode=='ORDERLY' else ACTIONS[2:]
                remaining=[(a,f) for a,f in actions if a not in self._done]
                if not remaining:return self.snapshot()
                action,families=remaining[0]
                if action in self._attempted:
                    self._fail('UNCERTAIN_INTENT_NO_RETRY',block=True);return self.snapshot()
                targets=self._targets(obs,families)
                if targets is None:return self.snapshot()
                present,absent=targets
                if action in (a for a,_ in ACTIONS[:2]) and absent:
                    self._fail('ORDERLY_COMPONENT_ABSENT');return self.snapshot()
                if not present:
                    self._event('obligation.absence_reported_unverified',{'action':action,'targets':absent})
                    self._done.add(action);return self.snapshot()
                request=_json({'scope':SCOPE,'original_run':self._run,'registered_sha256':_sha(self._inventory_bytes),
                    'action':action,'mode':self._mode,'present_targets':present,'absence_reports':absent})
                intent_id=_sha(request);self._attempted.add(action)
                self._event('action.attempted',{'intent_id':intent_id,'request':json.loads(request)})
                try:
                    reply=_obj(self._act(request),('intent_id','outcome'))
                    ack={'intent_id':_hex(reply['intent_id'],64),'outcome':_enum(reply['outcome'],('ACK_REPORTED','PARTIAL_REPORTED','FAILED_REPORTED'))}
                    if ack['intent_id']!=intent_id:raise ValueError()
                    self._event('action.reply_reported',ack)
                    if ack['outcome']!='ACK_REPORTED':raise ValueError()
                    self._done.add(action)
                except BaseException as exc:
                    self._fail('ACTION_OUTCOME_UNCERTAIN',block=action not in (a for a,_ in ACTIONS[:2]))
                    if not isinstance(exc,Exception):raise
                    return self.snapshot()
                after=None if self._blocked else self._collect()
                if after is not None and not self._blocked:
                    self._targets(after,families)
                    if self._mode=='ORDERLY' and not self._admin_valid(after,False):self._fail('ORDERLY_PRECONDITIONS_UNAVAILABLE')
                return self.snapshot()
            finally:self._busy=False

    def execute(self,*args,**kwargs):raise WatchdogExecutionUnavailable('WATCHDOG_EXECUTION_UNAVAILABLE')
