"""Cross-component inert profile validation. No runtime construction, approvals or material."""
from dataclasses import asdict,dataclass
import hashlib
import json

from audit_catalog import CatalogContext,CatalogResource
from native_metadata import NativePlan
from precheck import FixtureExecutionDisabled
from protocol import Principal,SOCKET_UIDS
from run_lifecycle import RunDescriptor

SCOPE='INERT_COMPOSITION_PROFILE_NOT_RUNTIME_APPROVAL'
KINDS={'broker':'TRUSTED_BROKER_LAUNCHER','tls.issuer':'ISSUER_NATIVE','db.initdb':'INITDB_NATIVE','tls.server':'SERVER_NATIVE',
       **{name:'BROKER_AWARE_CLIENT' for name in SOCKET_UIDS}}


class CompositionFailure(RuntimeError):
    pass


def _sha(value):
    return type(value) is str and len(value)==64 and all(c in '0123456789abcdef' for c in value)


def _integer(value,low,high):
    return type(value) is int and low<=value<=high


@dataclass(frozen=True)
class BrokerIdentity:
    pid: int
    start_ticks: int
    uid: int
    gid: int
    executable_sha256: str
    public_arguments_sha256: str


@dataclass(frozen=True)
class PolicyPin:
    consumer: str
    profile_kind: str
    public_policy_sha256: str


@dataclass(frozen=True)
class PreparedComposition:
    """Deterministic public metadata only; this type is not an authorization token."""
    metadata: bytes
    metadata_sha256: str
    scope: str=SCOPE


def prepare_composition(run,native,catalog,*,broker,principals,policies):
    try:
        if (type(run) is not RunDescriptor or type(native) is not NativePlan or type(catalog) is not CatalogContext
                or type(broker) is not BrokerIdentity or type(principals) is not tuple or len(principals)!=4
                or type(policies) is not tuple or len(policies)!=8):raise ValueError('types')
        run.validate();native.validate();catalog.validate()
        if (not _integer(broker.pid,1,2**31-1) or not _integer(broker.start_ticks,1,2**64-1)
                or type(broker.uid) is not int or broker.uid!=1100 or type(broker.gid) is not int or broker.gid!=1100
                or not _sha(broker.executable_sha256) or not _sha(broker.public_arguments_sha256)):
            raise ValueError('broker')
        common=('plane','run_id','contract_sha256','expires_at_unix_ms')
        if any(getattr(run,k)!=getattr(native,k) or getattr(run,k)!=getattr(catalog,k) for k in common):raise ValueError('run identity')
        if any(getattr(run,k)!=getattr(native,k) for k in ('started_monotonic','deadline_monotonic','started_unix_ms')):
            raise ValueError('run lifetime')
        if (native.launcher_pid!=broker.pid or native.launcher_start_ticks!=broker.start_ticks
                or catalog.launcher_pid!=broker.pid or catalog.launcher_start_ticks!=broker.start_ticks):raise ValueError('launcher')
        launches={x.consumer:x for x in run.launches}
        if (launches['broker'].uid!=broker.uid or launches['broker'].executable_sha256!=broker.executable_sha256
                or launches['broker'].public_arguments_sha256!=broker.public_arguments_sha256):raise ValueError('broker pin')
        policy_map={}
        for pin in policies:
            if (type(pin) is not PolicyPin or type(pin.consumer) is not str or pin.consumer not in KINDS or pin.consumer in policy_map
                    or type(pin.profile_kind) is not str or pin.profile_kind!=KINDS[pin.consumer] or not _sha(pin.public_policy_sha256)):
                raise ValueError('policy inventory')
            policy_map[pin.consumer]=pin
        principal_map={};pids={broker.pid}
        for p in principals:
            if (type(p) is not Principal or type(p.consumer) is not str or p.consumer not in SOCKET_UIDS or p.consumer in principal_map
                    or type(p.uid) is not int or p.uid!=SOCKET_UIDS[p.consumer] or type(p.gid) is not int or p.gid!=p.uid
                    or not _integer(p.pid,1,2**31-1) or p.pid in pids or not _integer(p.start_ticks,1,2**64-1)
                    or not _sha(p.executable_sha256) or p.executable_sha256!=launches[p.consumer].executable_sha256):raise ValueError('principal')
            principal_map[p.consumer]=p;pids.add(p.pid)
        catalog_launches={x.consumer:x for x in catalog.launches}
        for n in native.launches:
            declared=launches[n.consumer];c=catalog_launches[n.consumer]
            if (declared.uid!=n.uid or declared.executable_sha256!=n.profile.executable_sha256
                    or declared.public_arguments_sha256!=n.profile.public_arguments_sha256
                    or n.profile_kind!=policy_map[n.consumer].profile_kind
                    or n.profile.native_policy_sha256!=policy_map[n.consumer].public_policy_sha256
                    or c.launch_id!=n.launch_id or c.lease_resource_id!=n.lease.resource_id or c.family_resource_id!=n.family.resource_id):
                raise ValueError('native profile')
        native_resources={r.resource_id:CatalogResource(r.resource_id,r.kind,r.owner_uid) for r in native.resources}
        resources={r.resource_id:r for r in catalog.resources}
        if any(resources.get(rid)!=r for rid,r in native_resources.items()):raise ValueError('native resource subset')
        extras=[r for rid,r in resources.items() if rid not in native_resources]
        required={('broker',1100)}|{('harness',uid) for uid in SOCKET_UIDS.values()}
        if len(extras)!=5 or {(r.kind,r.owner_uid) for r in extras}!=required:
            raise ValueError('broker and harness resource identities absent or ambiguous')
        # The additional five IDs close a metadata omission in this component
        # model. They are not proof that every host/namespace/FD residue is known.
        data={'schema_version':1,'scope':SCOPE,'run':asdict(run),'native':asdict(native),'catalog':asdict(catalog),
              'broker':asdict(broker),'principals':[asdict(principal_map[k]) for k in sorted(principal_map)],
              'policies':[asdict(policy_map[k]) for k in sorted(policy_map)],
              'resource_coverage':'NATIVE_NINE_PLUS_BROKER_AND_FOUR_HARNESS_METADATA_ONLY',
              'runtime_state':'UNAVAILABLE_NOT_CREATED','qualification_state':'NOT_GRANTED'}
        # Normalize unordered declared inventories without losing any field.
        data['run']['launches']=sorted(data['run']['launches'],key=lambda x:x['consumer'])
        data['native']['launches']=sorted(data['native']['launches'],key=lambda x:x['consumer'])
        data['native']['resources']=sorted(data['native']['resources'],key=lambda x:x['resource_id'])
        data['catalog']['launches']=sorted(data['catalog']['launches'],key=lambda x:x['consumer'])
        data['catalog']['resources']=sorted(data['catalog']['resources'],key=lambda x:x['resource_id'])
        encoded=json.dumps(data,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
        if len(encoded)>65536:raise ValueError('profile bound')
        return PreparedComposition(encoded,hashlib.sha256(encoded).hexdigest())
    except Exception:
        raise CompositionFailure('COMPOSITION_METADATA_INVALID') from None


class UnavailableCompositionRuntime:
    def create(self,*args,**kwargs):
        raise FixtureExecutionDisabled('Prepared public metadata is not source/run authority; runtime remains unavailable.')
