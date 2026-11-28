"""Closed inert audit metadata catalog. No journal I/O, material operation or authorization."""
from dataclasses import dataclass
import json

from object_format import CLASSES
from precheck import CONTRACT_SHA256, FixtureExecutionDisabled
from protocol import PHASES, SAFE_ID, SOCKET_GRANTS, SOCKET_UIDS

SCOPE = 'INERT_AUDIT_CATALOG_NO_ISSUANCE_OR_DURABILITY'
ROOT_CLASS = 'fixture-store-root-encryption-key'
NATIVE = {'tls.issuer':(1101,'CERTIFICATE_ISSUE','database-tls-issuer','private-key'),
          'db.initdb':(1102,'INITDB','database-bootstrap','password'),
          'tls.server':(1102,'TLS_START','database-tls-server','private-key')}
ALL_PHASES = frozenset(PHASES) | {'CLEANUP_PENDING'}
OUTCOMES = frozenset({'INERT_ATTEMPT','INERT_DENIED','INERT_PENDING_FINAL_CHECKS','INERT_UNCERTAIN','INERT_METADATA_ACKNOWLEDGED'})
REASONS = frozenset({'INVALID_FRAME','UNREGISTERED_SENDER','GRANT_SEALED','ROOT_EXTERNAL_DENIED',
                     'AUDIT_UNAVAILABLE','EXPIRED','DEPENDENCY_UNAVAILABLE','CHANNEL_FAILED'})
BASE = frozenset({'operation','phase','outcome','correlation_id'})
ACTOR = frozenset({'consumer','uid'})
OBJECT = ACTOR | {'reference','class'}
CHILD = OBJECT | {'nonce_counter','object_version','expires_at_unix_ms'}
LAUNCH = OBJECT | {'launch_id','resource_id'}
SCHEMAS = {
    'generate_root':OBJECT, 'destroy_root':OBJECT,
    'store.generate.db':CHILD, 'store.derive.scram':CHILD, 'store.generate.tls':CHILD,
    'encrypt_object':CHILD, 'decrypt_object':CHILD | {'recipient'}, 'object.remove':CHILD,
    'read':OBJECT | {'pid','request_seq'},
    'lease.publish':LAUNCH, 'native.launch':LAUNCH, 'native.retire':LAUNCH,
    'native.identity':LAUNCH | {'pid','start_ticks','parent_pid','parent_start_ticks'},
    'run.phase':ACTOR | {'previous_phase','next_phase'}, 'run.revoke':ACTOR, 'run.cleanup':ACTOR,
    'resource.remove':ACTOR | {'resource_id'},
    'request.denied':frozenset({'reason','channel_id','expected_request_seq','observed_pid','observed_uid','observed_gid'}),
}


class CatalogFailure(RuntimeError):
    """Fixed safe error only; never includes supplied fields or parser errors."""


def _hex(value,size=64):
    return type(value) is str and len(value)==size and all(c in '0123456789abcdef' for c in value)


def _integer(value,low,high):
    return type(value) is int and low<=value<=high


@dataclass(frozen=True)
class CatalogResource:
    resource_id: str
    kind: str
    owner_uid: int


@dataclass(frozen=True)
class CatalogLaunch:
    consumer: str
    launch_id: str
    lease_resource_id: str
    family_resource_id: str


@dataclass(frozen=True)
class CatalogContext:
    plane: str
    run_id: str
    contract_sha256: str
    expires_at_unix_ms: int
    launcher_pid: int
    launcher_start_ticks: int
    launches: tuple[CatalogLaunch,...]
    resources: tuple[CatalogResource,...]

    def validate(self):
        if (type(self.plane) is not str or self.plane not in ('local','ci') or not _hex(self.run_id,32)
                or type(self.contract_sha256) is not str or self.contract_sha256!=CONTRACT_SHA256
                or not _integer(self.expires_at_unix_ms,1,2**64-1) or not _integer(self.launcher_pid,1,2**31-1)
                or not _integer(self.launcher_start_ticks,1,2**64-1) or type(self.launches) is not tuple or len(self.launches)!=3
                or type(self.resources) is not tuple or not 6<=len(self.resources)<=64):
            raise CatalogFailure('AUDIT_CATALOG_INVALID')
        resources={}
        for resource in self.resources:
            if (type(resource) is not CatalogResource or not _hex(resource.resource_id,32) or resource.resource_id in resources
                    or type(resource.kind) is not str or resource.kind not in ('lease','native-family','network','tmpfs','trust-context','broker','harness','namespace')
                    or not _integer(resource.owner_uid,1100,1106)):
                raise CatalogFailure('AUDIT_CATALOG_INVALID')
            resources[resource.resource_id]=resource
        consumers,ids,claimed_resources=set(),set(),set()
        for launch in self.launches:
            if (type(launch) is not CatalogLaunch or type(launch.consumer) is not str or launch.consumer not in NATIVE
                    or launch.consumer in consumers or not _hex(launch.launch_id,32) or launch.launch_id in ids
                    or not _hex(launch.lease_resource_id,32) or not _hex(launch.family_resource_id,32)):
                raise CatalogFailure('AUDIT_CATALOG_INVALID')
            for rid,kind in [(launch.lease_resource_id,'lease'),(launch.family_resource_id,'native-family')]:
                r=resources.get(rid)
                if r is None or rid in claimed_resources or r.kind!=kind or r.owner_uid!=NATIVE[launch.consumer][0]:
                    raise CatalogFailure('AUDIT_CATALOG_INVALID')
                claimed_resources.add(rid)
            consumers.add(launch.consumer);ids.add(launch.launch_id)

    def reference(self,namespace,item):
        return f'secret://{self.plane}/{namespace}/{self.run_id}/{item}'


def _pairs(items):
    value={}
    for key,item in items:
        if key in value:raise ValueError('duplicate')
        value[key]=item
    return value


def _constant(value):
    raise ValueError('non-JSON constant')


def _validate(event, context):
    context.validate()
    if type(event) is not dict or any(type(k) is not str for k in event):raise ValueError('event type')
    e=dict(event)
    operation=e.get('operation')
    if type(operation) is not str or operation not in SCHEMAS or e.keys()!=BASE|SCHEMAS[operation]:raise ValueError('schema')
    # Every accepted scalar has its exact built-in type; subclasses/containers cannot smuggle equality or serialization.
    numeric={'uid','pid','request_seq','nonce_counter','object_version','expires_at_unix_ms','start_ticks',
             'parent_pid','parent_start_ticks','expected_request_seq','observed_pid','observed_uid','observed_gid'}
    nullable={'observed_pid','observed_uid','observed_gid'}
    for key,value in e.items():
        if key in nullable and value is None:continue
        if type(value) is not (int if key in numeric else str):raise ValueError('scalar')
    phase=e['phase']
    if (phase not in ALL_PHASES or e['outcome'] not in OUTCOMES or not SAFE_ID.fullmatch(e['correlation_id'])
            or e['outcome']=='INERT_DENIED' and operation!='request.denied'):
        raise ValueError('common binding')
    child_refs={context.reference(ns,item):(ns,item,cls) for (ns,item),cls in CLASSES.items()}
    root_ref=context.reference('fixture-store-root','encryption-key')
    root_ops={'generate_root','destroy_root'}
    child_ops={'store.generate.db','store.derive.scram','store.generate.tls','encrypt_object','decrypt_object','object.remove'}
    if operation in root_ops|child_ops:
        if e['consumer']!='store.crypto' or e['uid']!=1100:raise ValueError('internal actor')
        if operation in root_ops:
            if e['reference']!=root_ref or e['class']!=ROOT_CLASS:raise ValueError('root binding')
            if phase not in ({'ROOT_READY'} if operation=='generate_root' else {'TEARDOWN','CLEANUP_PENDING'}):raise ValueError('root phase')
        else:
            binding=child_refs.get(e['reference'])
            if (binding is None or e['class']!=binding[2] or not _integer(e['nonce_counter'],1,32)
                    or e['object_version']!=1 or e['expires_at_unix_ms']!=context.expires_at_unix_ms):raise ValueError('child binding')
            ns,item,_=binding
            if operation in {'store.generate.db','store.derive.scram','store.generate.tls','encrypt_object'}:
                creation='CERTIFICATE_ISSUE' if ns.startswith('database-tls-') else 'INITDB'
                if phase!=creation:raise ValueError('creation phase')
                if operation=='store.generate.db' and (item!='password' or not ns.startswith('database-')):raise ValueError('password subtype')
                if operation=='store.derive.scram' and ns!='database-role-verifier':raise ValueError('verifier subtype')
                if operation=='store.generate.tls' and not ns.startswith('database-tls-'):raise ValueError('tls subtype')
            elif operation=='decrypt_object':
                recipient=e['recipient']
                native=NATIVE.get(recipient)
                if ((ns,item,recipient,phase) not in SOCKET_GRANTS
                        and not (native is not None and (phase,ns,item)==(native[1],native[2],native[3]))):raise ValueError('decrypt grant')
            elif phase not in {'CERTIFICATE_ISSUE','INITDB','TLS_START','TLS_VERIFIED','PROVISION','TEST','TEARDOWN','CLEANUP_PENDING'}:
                raise ValueError('remove phase')
    elif operation=='read':
        binding=child_refs.get(e['reference'])
        if (binding is None or e['class']!=binding[2] or e['consumer'] not in SOCKET_UIDS or e['uid']!=SOCKET_UIDS[e['consumer']]
                or (*binding[:2],e['consumer'],phase) not in SOCKET_GRANTS or not _integer(e['pid'],1,2**31-1)
                or not _integer(e['request_seq'],1,64)):raise ValueError('socket read binding')
    elif operation in {'lease.publish','native.launch','native.identity','native.retire'}:
        launch=next((x for x in context.launches if x.consumer==e['consumer']),None)
        if launch is None:raise ValueError('native consumer')
        uid,original,ns,item=NATIVE[e['consumer']]
        expected_resource=launch.lease_resource_id if operation=='lease.publish' else launch.family_resource_id
        allowed={original}
        if operation=='native.retire':allowed|={'TEARDOWN','CLEANUP_PENDING'}
        if (e['uid']!=uid or e['launch_id']!=launch.launch_id or e['resource_id']!=expected_resource or phase not in allowed
                or e['reference']!=context.reference(ns,item) or e['class']!=CLASSES[(ns,item)]):raise ValueError('native binding')
        if operation=='native.identity':
            if (not _integer(e['pid'],1,2**31-1) or e['pid']==context.launcher_pid or not _integer(e['start_ticks'],1,2**64-1)
                    or e['parent_pid']!=context.launcher_pid or e['parent_start_ticks']!=context.launcher_start_ticks):raise ValueError('native identity')
    elif operation in {'run.phase','run.revoke','run.cleanup','resource.remove'}:
        if e['consumer']!='supervisor' or e['uid']!=1100:raise ValueError('supervisor actor')
        if operation=='run.phase':
            old,new=e['previous_phase'],e['next_phase']
            if old!=phase or old not in ALL_PHASES or new not in ALL_PHASES or old=='DESTROYED' or old==new:raise ValueError('phase pair')
            ordinary=old in PHASES and new in PHASES and PHASES.index(new)==PHASES.index(old)+1
            emergency=new in {'TEARDOWN','CLEANUP_PENDING'} and old not in {'DESTROYED','CLEANUP_PENDING'}
            recovery=old=='CLEANUP_PENDING' and new=='DESTROYED'
            if not (ordinary or emergency or recovery):raise ValueError('phase order')
        elif operation=='run.cleanup' and phase not in {'TEARDOWN','CLEANUP_PENDING'}:raise ValueError('cleanup phase')
        elif operation=='resource.remove' and e['resource_id'] not in {r.resource_id for r in context.resources}:raise ValueError('unregistered resource')
    elif operation=='request.denied':
        if (e['outcome']!='INERT_DENIED' or e['reason'] not in REASONS or not SAFE_ID.fullmatch(e['channel_id'])
                or not _integer(e['expected_request_seq'],1,65)
                or e['observed_pid'] is not None and not _integer(e['observed_pid'],1,2**31-1)
                or any(e[k] is not None and not _integer(e[k],0,2**32-1) for k in ('observed_uid','observed_gid'))):raise ValueError('denial metadata')
    return {'schema_version':1,'scope':SCOPE,'plane':context.plane,'run_id':context.run_id,
            'contract_sha256':context.contract_sha256,'event':e}


def encode_event(event, *, context):
    """Validate then return immutable canonical metadata bytes. Does not write or authorize anything."""
    try:
        if type(context) is not CatalogContext:raise ValueError('context')
        value=_validate(event,context)
        raw=json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False,ensure_ascii=True).encode('ascii')
        if len(raw)>4096:raise ValueError('size')
        return raw
    except Exception:
        raise CatalogFailure('AUDIT_CATALOG_INVALID') from None


def parse_event(raw, *, context):
    """Accept only a bounded event object, never a caller-supplied trusted envelope."""
    try:
        if type(raw) is not bytes or not 0<len(raw)<=4096:raise ValueError('size')
        event=json.loads(raw.decode('utf-8',errors='strict'),object_pairs_hook=_pairs,parse_constant=_constant)
        return encode_event(event,context=context)
    except Exception:
        raise CatalogFailure('AUDIT_CATALOG_INVALID') from None


class UnavailableCatalogEmitter:
    def emit(self,*args,**kwargs):
        raise FixtureExecutionDisabled('Catalog encoding is not durable audit or permission; integration unavailable.')
