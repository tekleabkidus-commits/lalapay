"""Strict lossless validation of existing inert producer families; no event relabeling."""
from audit_catalog import CatalogContext, encode_event
from object_format import CLASSES
from precheck import CONTRACT_SHA256
from protocol import PHASES, Principal, SOCKET_GRANTS, SOCKET_UIDS, _finite_time

PROTOCOL_FIELDS = {'run_id','consumer','pid','uid','phase','reference','sequence','correlation_id',
                   'class','observed_monotonic','operation','outcome'}
COMMON = {'scope','run_id','plane','contract_sha256','phase','operation','outcome','sequence',
          'last_valid_monotonic','last_valid_unix_ms'}
OBJECT_FIELDS = {'reference','class_id','nonce_counter'}
NATIVE_FIELDS = {'launch_id','consumer','uid','reference','class_id'}
RESOURCE_FIELDS = {'resource_id','resource_kind'}
BEGIN = 'METADATA_VALIDATED_NO_STORE_ACCESS'
PENDING = 'INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE'
LIFECYCLE_SCOPE = 'INERT_LIFECYCLE_NO_MATERIAL_ISSUANCE'
NATIVE_SCOPE = 'INERT_NATIVE_METADATA_NO_LEASE_OR_PROCESS'
NATIVE = {'tls.issuer':(1101,'CERTIFICATE_ISSUE','database-tls-issuer','private-key'),
          'db.initdb':(1102,'INITDB','database-bootstrap','password'),
          'tls.server':(1102,'TLS_START','database-tls-server','private-key')}


class ProducerEventFailure(RuntimeError):
    pass


def _integer(value,low,high):
    return type(value) is int and low<=value<=high


def _plain(event,fields):
    if type(event) is not dict or any(type(k) is not str for k in event) or event.keys()!=fields:
        raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    for name,value in event.items():
        if name in {'sequence','uid','pid','nonce_counter','last_valid_unix_ms'}:
            if type(value) is not int:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
        elif name in {'observed_monotonic','last_valid_monotonic'}:
            if not _finite_time(value) or value<0:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
        elif type(value) is not str or len(value)>256:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    return dict(event)


def _child(context,reference,class_id):
    for (ns,item),cls in CLASSES.items():
        if reference==context.reference(ns,item) and class_id==cls:return ns,item
    raise ProducerEventFailure('PRODUCER_EVENT_INVALID')


def validate_principals(principals,context):
    if type(principals) is not tuple or len(principals)!=4:raise ProducerEventFailure('PRODUCER_BINDING_INVALID')
    consumers,pids=set(),{context.launcher_pid}
    for p in principals:
        if (type(p) is not Principal or type(p.consumer) is not str or p.consumer not in SOCKET_UIDS or p.consumer in consumers
                or type(p.uid) is not int or p.uid!=SOCKET_UIDS[p.consumer] or type(p.gid) is not int or p.gid!=p.uid
                or not _integer(p.pid,1,2**31-1) or p.pid in pids or not _integer(p.start_ticks,1,2**64-1)
                or type(p.executable_sha256) is not str or len(p.executable_sha256)!=64
                or any(c not in '0123456789abcdef' for c in p.executable_sha256)):
            raise ProducerEventFailure('PRODUCER_BINDING_INVALID')
        consumers.add(p.consumer);pids.add(p.pid)


def _protocol(event,context,principal):
    if (type(principal.consumer) is not str or principal.consumer not in SOCKET_UIDS
            or type(principal.uid) is not int or principal.uid!=SOCKET_UIDS[principal.consumer]
            or type(principal.gid) is not int or principal.gid!=principal.uid or not _integer(principal.pid,1,2**31-1)
            or not _integer(principal.start_ticks,1,2**64-1) or type(principal.executable_sha256) is not str
            or len(principal.executable_sha256)!=64 or any(c not in '0123456789abcdef' for c in principal.executable_sha256)):
        raise ProducerEventFailure('PRODUCER_BINDING_INVALID')
    e=_plain(event,PROTOCOL_FIELDS)
    if (e['run_id']!=context.run_id or e['consumer']!=principal.consumer or e['pid']!=principal.pid or e['uid']!=principal.uid
            or e['operation']!='read' or e['outcome'] not in {BEGIN,PENDING}):raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    # Validate the lossless read-shaped fields with the accepted catalog, but keep
    # the original event/outcome/time. No catalog event is substituted in the log.
    payload={k:e[k] for k in ('operation','phase','correlation_id','consumer','uid','pid','reference','class')}
    payload.update(request_seq=e['sequence'],outcome='INERT_ATTEMPT' if e['outcome']==BEGIN else 'INERT_PENDING_FINAL_CHECKS')
    encode_event(payload,context=context)
    return e


def _common(e,context,scope):
    if (e['scope']!=scope or e['run_id']!=context.run_id or e['plane']!=context.plane
            or e['contract_sha256']!=CONTRACT_SHA256 or e['phase'] not in set(PHASES)|{'CLEANUP_PENDING'}
            or not _integer(e['sequence'],1,2**64-1) or not _integer(e['last_valid_unix_ms'],0,context.expires_at_unix_ms-1)):
        raise ProducerEventFailure('PRODUCER_EVENT_INVALID')


def _lifecycle(event,context):
    if type(event) is not dict or type(event.get('operation')) is not str:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    op=event['operation']
    object_op=op in {'object.reserve','object.stage','object.inspect','object.remove'}
    e=_plain(event,COMMON|OBJECT_FIELDS if object_op else COMMON)
    _common(e,context,LIFECYCLE_SCOPE)
    phase,outcome=e['phase'],e['outcome']
    attempt='INERT_ATTEMPT_NO_ISSUANCE'
    if op=='phase.leave':
        valid=phase in PHASES[:PHASES.index('TEST')] and outcome==attempt
    elif op.startswith('phase.enter.'):
        target=op.removeprefix('phase.enter.')
        valid=(outcome==attempt and ((target=='TEARDOWN' and phase=='TEARDOWN') or
               (target in PHASES[1:PHASES.index('TEARDOWN')] and phase in PHASES and PHASES.index(target)==PHASES.index(phase)+1)))
    elif op=='phase.enter':
        valid=phase in PHASES[1:PHASES.index('DESTROYED')] and outcome=='INERT_EFFECT_ACKNOWLEDGED_PENDING_FINAL_CHECKS_NO_ISSUANCE'
    elif object_op:
        ns,item=_child(context,e['reference'],e['class_id'])
        if not _integer(e['nonce_counter'],1,32):raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
        creation='CERTIFICATE_ISSUE' if ns.startswith('database-tls-') else 'INITDB'
        if op=='object.reserve':valid=phase==creation and outcome==attempt
        elif op=='object.stage':valid=phase==creation and outcome=='INERT_UNVERIFIED_PENDING_NO_ISSUANCE'
        elif op=='object.inspect':
            # Original producer does not emit recipient/PID. Do not invent a
            # specific grant or relabel this unverified inspection as decryption.
            permitted=any((ns,item,phase)==(n,i,p) for n,i,c,p in SOCKET_GRANTS)
            permitted=permitted or any((phase,ns,item)==(p,n,i) for u,p,n,i in NATIVE.values())
            valid=permitted and outcome=='INERT_UNVERIFIED_PENDING_NO_ISSUANCE'
        else:valid=phase in PHASES[3:PHASES.index('DESTROYED')] and outcome=='INERT_RECORD_REMOVED_NO_MATERIAL'
    elif op=='run.destroy':valid=phase in {'TEARDOWN','CLEANUP_PENDING'} and outcome in {attempt,'INERT_CLEANUP_ACKNOWLEDGED_NO_MATERIAL'}
    else:valid=False
    if not valid:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    return e


def _native(event,context):
    if type(event) is not dict or type(event.get('operation')) is not str:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    op=event['operation']
    with_launch='launch_id' in event
    if op=='native.cleanup':fields=COMMON
    elif op in {'lease.publish','native.launch'}:fields=COMMON|NATIVE_FIELDS|RESOURCE_FIELDS
    elif op=='resource.remove':fields=COMMON|RESOURCE_FIELDS|(NATIVE_FIELDS if with_launch else set())
    else:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    e=_plain(event,fields);_common(e,context,NATIVE_SCOPE)
    allowed={
        'lease.publish':{'INERT_PENDING_BEFORE_ADAPTER_NO_MATERIAL','INERT_METADATA_VALIDATED_PENDING_FINAL_CHECKS'},
        'native.launch':{'INERT_PENDING_BEFORE_ADAPTER_NO_PROCESS','INERT_IDENTITY_VALIDATED_PENDING_FINAL_CHECKS'},
        'resource.remove':{'INERT_REMOVAL_PENDING','INERT_ABSENCE_ACKNOWLEDGED_NO_ACTUAL_REMOVAL'},
        'native.cleanup':{'INERT_SUBSET_ACKNOWLEDGED_NOT_RUN_DESTROYED'},
    }
    if e['outcome'] not in allowed[op] or e['phase'] in {'CLEANUP_PENDING','DESTROYED'}:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    if op=='native.cleanup':return e
    resource=next((r for r in context.resources if r.resource_id==e['resource_id']),None)
    if resource is None or resource.kind!=e['resource_kind']:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    if with_launch:
        launch=next((x for x in context.launches if x.consumer==e['consumer']),None)
        if launch is None:raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
        uid,phase,ns,item=NATIVE[launch.consumer]
        if (e['uid']!=uid or resource.owner_uid!=uid or e['launch_id']!=launch.launch_id
                or e['reference']!=context.reference(ns,item) or e['class_id']!=CLASSES[(ns,item)]
                or e['resource_id'] not in {launch.lease_resource_id,launch.family_resource_id}):raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
        if op=='lease.publish' and (resource.resource_id!=launch.lease_resource_id or e['phase']!=phase):raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
        if op=='native.launch' and (resource.resource_id!=launch.family_resource_id or e['phase']!=phase):raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    elif resource.kind not in {'network','tmpfs','trust-context'} or resource.owner_uid!=1100:
        raise ProducerEventFailure('PRODUCER_EVENT_INVALID')
    return e


def validate_event(event,*,context,family,principal=None):
    try:
        if type(context) is not CatalogContext:raise ValueError('context')
        context.validate()
        if type(family) is not str or type(event) is not dict or any(type(k) is not str for k in event):raise ValueError('type')
        if family=='protocol' and type(principal) is Principal:return _protocol(event,context,principal)
        if family=='lifecycle' and principal is None:return _lifecycle(event,context)
        if family=='native' and principal is None:return _native(event,context)
        raise ValueError('family')
    except Exception:
        raise ProducerEventFailure('PRODUCER_EVENT_INVALID') from None
