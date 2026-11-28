"""Inert native lease/launch/resource metadata engine. No file, process or material operations."""
from dataclasses import dataclass
from pathlib import PurePosixPath
import threading

from object_format import CLASSES, ExpectedBinding
from precheck import CONTRACT_SHA256, FixtureExecutionDisabled
from protocol import PHASES, _finite_time

SCOPE = 'INERT_NATIVE_METADATA_NO_LEASE_OR_PROCESS'
NATIVE = {
    'tls.issuer': (1101, 'CERTIFICATE_ISSUE', 'database-tls-issuer', 'private-key', 'ISSUER_NATIVE'),
    'db.initdb': (1102, 'INITDB', 'database-bootstrap', 'password', 'INITDB_NATIVE'),
    'tls.server': (1102, 'TLS_START', 'database-tls-server', 'private-key', 'SERVER_NATIVE'),
}


class NativeMetadataFailure(RuntimeError):
    """Fixed safe codes only."""


def _hex(value, size=64):
    return type(value) is str and len(value) == size and all(c in '0123456789abcdef' for c in value)


def _positive(value):
    return type(value) is int and value > 0


@dataclass(frozen=True)
class NativeProfile:
    consumer: str
    executable_sha256: str
    public_arguments_sha256: str
    native_policy_sha256: str


@dataclass(frozen=True)
class ResourceIdentity:
    resource_id: str
    kind: str
    run_id: str
    owner_uid: int
    path: str | None


def _resource_shape(resource):
    return (type(resource) is ResourceIdentity and _hex(resource.resource_id,32) and _hex(resource.run_id,32)
            and type(resource.kind) is str and resource.kind in ('lease','native-family','network','tmpfs','trust-context')
            and type(resource.owner_uid) is int and 1100<=resource.owner_uid<=1106
            and (resource.path is None or type(resource.path) is str))


def _same_resource(observed, expected):
    # Do not dispatch custom equality on any nested scalar before validating its
    # exact builtin type. Both observations and sealed plan records are checked.
    return _resource_shape(observed) and _resource_shape(expected) and observed==expected


@dataclass(frozen=True, repr=False)
class NativeLaunch:
    launch_id: str
    expected: ExpectedBinding
    consumer: str
    uid: int
    phase: str
    profile_kind: str
    profile: NativeProfile
    lease: ResourceIdentity
    family: ResourceIdentity

    def __repr__(self):
        return '<NativeLaunch sealed public metadata; no material>'

    def __reduce__(self):
        raise TypeError('Native launch identity cannot be copied or serialized.')


@dataclass(frozen=True)
class NativePlan:
    plane: str
    run_id: str
    contract_sha256: str
    approved_root: str
    started_monotonic: float
    deadline_monotonic: float
    started_unix_ms: int
    expires_at_unix_ms: int
    launcher_pid: int
    launcher_start_ticks: int
    launches: tuple[NativeLaunch, ...]
    resources: tuple[ResourceIdentity, ...]

    def validate(self):
        if (type(self.plane) is not str or self.plane not in ('local','ci') or not _hex(self.run_id,32)
                or type(self.contract_sha256) is not str or self.contract_sha256 != CONTRACT_SHA256
                or type(self.approved_root) is not str or not self.approved_root.isascii()
                or '\\' in self.approved_root or any(c not in '/abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-' for c in self.approved_root)
                or str(PurePosixPath(self.approved_root)) != self.approved_root
                or not self.approved_root.startswith('/') or self.approved_root.startswith('//') or self.approved_root == '/'
                or not _finite_time(self.started_monotonic) or not _finite_time(self.deadline_monotonic)
                or self.started_monotonic < 0 or not 0 < self.deadline_monotonic-self.started_monotonic <= 1800
                or type(self.started_unix_ms) is not int or self.started_unix_ms < 0
                or type(self.expires_at_unix_ms) is not int or not 0 < self.expires_at_unix_ms < 2**64
                or self.expires_at_unix_ms != self.started_unix_ms+int((self.deadline_monotonic-self.started_monotonic)*1000)
                or not _positive(self.launcher_pid) or not _positive(self.launcher_start_ticks)
                or type(self.launches) is not tuple or len(self.launches) != 3
                or type(self.resources) is not tuple or len(self.resources) != 9):
            raise NativeMetadataFailure('INVALID_NATIVE_PLAN')
        ids, launch_ids, consumers, expected_resources = set(), set(), set(), []
        base = f'{self.approved_root}/{self.run_id}'
        for resource in self.resources:
            if not _resource_shape(resource) or resource.run_id != self.run_id:
                raise NativeMetadataFailure('RESOURCE_IDENTITY_MISMATCH')
        for launch in self.launches:
            if type(launch) is not NativeLaunch or type(launch.consumer) is not str or launch.consumer not in NATIVE:
                raise NativeMetadataFailure('INVALID_NATIVE_LAUNCH')
            uid, phase, namespace, item, kind = NATIVE[launch.consumer]
            p = launch.profile
            expected = ExpectedBinding(self.plane,namespace,item,self.run_id,CLASSES[(namespace,item)],self.expires_at_unix_ms,self.contract_sha256)
            if (launch.consumer in consumers or not _hex(launch.launch_id,32) or launch.launch_id in launch_ids
                    or type(launch.uid) is not int or launch.uid != uid or type(launch.phase) is not str or launch.phase != phase
                    or type(launch.profile_kind) is not str or launch.profile_kind != kind
                    or type(launch.expected) is not ExpectedBinding
                    or any(type(getattr(launch.expected,name)) is not type(getattr(expected,name)) for name in expected.__dataclass_fields__)
                    or launch.expected != expected
                    or type(p) is not NativeProfile or type(p.consumer) is not str or p.consumer != launch.consumer
                    or not all(_hex(v) for v in (p.executable_sha256,p.public_arguments_sha256,p.native_policy_sha256))
                    or not _resource_shape(launch.lease) or not _resource_shape(launch.family)):
                raise NativeMetadataFailure('NATIVE_BINDING_MISMATCH')
            path = f'{base}/leases/{launch.consumer.replace(".","-")}/private'
            if (launch.lease.kind != 'lease' or launch.lease.owner_uid != uid or launch.lease.path != path
                    or launch.family.kind != 'native-family' or launch.family.owner_uid != uid or launch.family.path is not None):
                raise NativeMetadataFailure('NATIVE_RESOURCE_BINDING_MISMATCH')
            consumers.add(launch.consumer); launch_ids.add(launch.launch_id)
            expected_resources += [launch.lease, launch.family]
        extras = [r for r in self.resources if type(r) is ResourceIdentity and r.kind in ('network','tmpfs','trust-context')]
        if len(extras) != 3 or {r.kind for r in extras} != {'network','tmpfs','trust-context'}:
            raise NativeMetadataFailure('INCOMPLETE_RUN_RESOURCE_METADATA')
        for resource in extras:
            expected_path = {'network':None,'tmpfs':base,'trust-context':base+'/public-trust'}[resource.kind]
            if resource.owner_uid != 1100 or resource.path != expected_path:
                raise NativeMetadataFailure('INVALID_RUN_RESOURCE_METADATA')
        expected_resources += extras
        if set(self.resources) != set(expected_resources):
            raise NativeMetadataFailure('RESOURCE_INVENTORY_MISMATCH')
        for resource in self.resources:
            if (type(resource) is not ResourceIdentity or not _hex(resource.resource_id,32) or resource.resource_id in ids
                    or resource.run_id != self.run_id or type(resource.owner_uid) is not int):
                raise NativeMetadataFailure('RESOURCE_IDENTITY_MISMATCH')
            ids.add(resource.resource_id)


@dataclass(frozen=True)
class LeaseObservation:
    scope: str
    resource: ResourceIdentity
    device: int
    inode: int
    owner_uid: int
    file_mode: int
    directory_mode: int
    links: int
    exclusive: bool
    no_follow: bool
    tmpfs: bool
    no_alias: bool


@dataclass(frozen=True)
class ProcessObservation:
    scope: str
    family: ResourceIdentity
    pid: int
    start_ticks: int
    uid: int
    gid: int
    parent_pid: int
    parent_start_ticks: int
    executable_sha256: str
    public_arguments_sha256: str
    native_policy_sha256: str
    fixed_ids: bool
    capabilities_dropped: bool
    no_broker_descriptors: bool
    lineage_matches: bool


@dataclass(frozen=True)
class RemovalObservation:
    scope: str
    resource: ResourceIdentity
    identity_verified: bool
    absent: bool


class UnavailableNativeAdapter:
    def publish_metadata(self, *args):
        raise FixtureExecutionDisabled('Native lease publication unavailable; no material or lease file.')
    def observe_lease_metadata(self, *args):
        raise FixtureExecutionDisabled('Kernel lease identity verification unavailable.')
    def launch_metadata(self, *args):
        raise FixtureExecutionDisabled('Native launcher unavailable; no process started.')
    def remove_metadata(self, *args):
        raise FixtureExecutionDisabled('Exact resource removal verification unavailable.')


class UnavailableNativeAudit:
    def append_and_sync(self, *args):
        raise FixtureExecutionDisabled('Native audit catalog and durable sink unavailable.')


def unavailable_phase():
    raise FixtureExecutionDisabled('Trusted run-controller phase binding unavailable.')


class NativeMetadataController:
    """Closed one-use metadata slots. No API accepts lease bytes, raw keys or executable arguments."""
    def __init__(self, plan, *, clock, wall_clock_ms, phase=unavailable_phase, audit=None, adapter=None):
        if type(plan) is not NativePlan: raise NativeMetadataFailure('INVALID_NATIVE_PLAN')
        plan.validate()
        self._plan = plan
        self._clock, self._wall, self._phase_source = clock, wall_clock_ms, phase
        self._audit = audit if audit is not None else UnavailableNativeAudit()
        self._adapter = adapter if adapter is not None else UnavailableNativeAdapter()
        self._lock, self._busy = threading.RLock(), False
        self._last_time, self._last_wall = plan.started_monotonic, plan.started_unix_ms
        self._phase_index = 0
        self._sequence = 0
        self._revoked = False
        self._status = 'INERT_NATIVE_METADATA_ONLY'
        self._slots = {launch.consumer:{'launch':launch,'state':'UNUSED','lease':None,'process':None} for launch in plan.launches}
        self._removed = set()

    @property
    def status(self):
        with self._lock: return self._status

    def state(self, launch):
        with self._lock: return self._slot(launch)['state']

    def _slot(self, launch):
        if type(launch) is not NativeLaunch or type(launch.consumer) is not str:
            raise NativeMetadataFailure('INVALID_LAUNCH_TOKEN')
        slot = self._slots.get(launch.consumer)
        if slot is None or slot['launch'] is not launch:
            raise NativeMetadataFailure('UNSEALED_LAUNCH_IDENTITY')
        return slot

    def _check(self):
        now, wall, phase = self._clock(), self._wall(), self._phase_source()
        p = self._plan
        if (not _finite_time(now) or now < self._last_time or now >= p.deadline_monotonic
                or type(wall) is not int or wall < self._last_wall or wall >= p.expires_at_unix_ms
                or abs((wall-p.started_unix_ms)-(now-p.started_monotonic)*1000)>1
                or type(phase) is not str or phase not in PHASES or PHASES.index(phase)<self._phase_index
                or phase == 'DESTROYED'):
            raise NativeMetadataFailure('NATIVE_TIME_OR_PHASE_INVALID')
        index = PHASES.index(phase)
        if index > PHASES.index('CERTIFICATE_ISSUE') and self._slots['tls.issuer']['state'] != 'RETIRED':
            raise NativeMetadataFailure('ISSUER_RETIREMENT_UNVERIFIED')
        if index > PHASES.index('INITDB') and self._slots['db.initdb']['state'] != 'RETIRED':
            raise NativeMetadataFailure('INITDB_RETIREMENT_UNVERIFIED')
        if phase in ('TLS_VERIFIED','PROVISION','TEST') and self._slots['tls.server']['state'] != 'RUNNING':
            raise NativeMetadataFailure('SERVER_LIFECYCLE_UNVERIFIED')
        self._last_time, self._last_wall, self._phase_index = now,wall,index
        return phase

    def _event(self, operation, outcome, launch=None, resource=None):
        if self._sequence+1 >= 2**64: raise NativeMetadataFailure('NATIVE_AUDIT_SEQUENCE_EXHAUSTED')
        event = {'scope':SCOPE,'plane':self._plan.plane,'run_id':self._plan.run_id,'contract_sha256':self._plan.contract_sha256,
                 'phase':PHASES[self._phase_index],'operation':operation,'outcome':outcome,'sequence':self._sequence+1,
                 'last_valid_monotonic':self._last_time,'last_valid_unix_ms':self._last_wall}
        if launch is not None:
            event.update(launch_id=launch.launch_id,consumer=launch.consumer,uid=launch.uid,
                         reference=launch.expected.reference,class_id=launch.expected.class_id)
        if resource is not None: event.update(resource_id=resource.resource_id,resource_kind=resource.kind)
        # A failed or retained-then-raising append consumes its identity, including
        # when cleanup later resumes after an inert adapter fault.
        self._sequence += 1
        self._audit.append_and_sync(event)

    def _fail(self):
        self._revoked, self._status = True,'CLEANUP_PENDING'
        for slot in self._slots.values():
            if slot['state'] != 'RETIRED': slot['state'] = 'FAILED_CLEANUP_PENDING'

    def _perform(self, operation):
        with self._lock:
            if self._busy: raise NativeMetadataFailure('NATIVE_REENTRY_DENIED')
            if self._revoked: raise NativeMetadataFailure('NATIVE_RUN_REVOKED')
            self._busy = True
            try:
                self._check()
                result = operation()
                self._check()
                return result
            except Exception:
                self._fail()
                raise NativeMetadataFailure('NATIVE_FAILED_OR_UNCERTAIN') from None
            finally: self._busy = False

    def _lease(self, observed, launch):
        if (type(observed) is not LeaseObservation or type(observed.scope) is not str or observed.scope != SCOPE
                or not _same_resource(observed.resource,launch.lease)
                or not _positive(observed.device) or not _positive(observed.inode)
                or type(observed.owner_uid) is not int or observed.owner_uid != launch.uid
                or type(observed.file_mode) is not int or observed.file_mode != 0o400
                or type(observed.directory_mode) is not int or observed.directory_mode != 0o700
                or type(observed.links) is not int or observed.links != 1
                or any(v is not True for v in (observed.exclusive,observed.no_follow,observed.tmpfs,observed.no_alias))):
            raise NativeMetadataFailure('LEASE_METADATA_MISMATCH')

    def publish(self, launch):
        def operation():
            slot = self._slot(launch)
            if slot['state'] != 'UNUSED' or PHASES[self._phase_index] != launch.phase:
                raise NativeMetadataFailure('LEASE_GRANT_USED_OR_WRONG_PHASE')
            slot['state'] = 'PUBLISH_PENDING'
            self._event('lease.publish','INERT_PENDING_BEFORE_ADAPTER_NO_MATERIAL',launch,launch.lease)
            self._check()
            observed = self._adapter.publish_metadata(launch)
            self._lease(observed,launch)
            self._check()
            slot['lease'] = observed
            self._event('lease.publish','INERT_METADATA_VALIDATED_PENDING_FINAL_CHECKS',launch,launch.lease)
            self._check()
            slot['state'] = 'LEASE_STAGED'
        return self._perform(operation)

    def launch(self, launch):
        def operation():
            slot = self._slot(launch)
            if slot['state'] != 'LEASE_STAGED' or PHASES[self._phase_index] != launch.phase:
                raise NativeMetadataFailure('NATIVE_LAUNCH_USED_OR_WRONG_PHASE')
            observed = self._adapter.observe_lease_metadata(launch)
            self._lease(observed,launch)
            if observed != slot['lease']: raise NativeMetadataFailure('LEASE_IDENTITY_CHANGED')
            self._check()
            slot['state'] = 'LAUNCH_PENDING'
            self._event('native.launch','INERT_PENDING_BEFORE_ADAPTER_NO_PROCESS',launch,launch.family)
            self._check()
            process = self._adapter.launch_metadata(launch)
            p = self._plan
            if (type(process) is not ProcessObservation or type(process.scope) is not str or process.scope != SCOPE
                    or not _same_resource(process.family,launch.family)
                    or not _positive(process.pid) or process.pid == p.launcher_pid or not _positive(process.start_ticks)
                    or type(process.uid) is not int or process.uid != launch.uid or type(process.gid) is not int or process.gid != launch.uid
                    or type(process.parent_pid) is not int or process.parent_pid != p.launcher_pid
                    or type(process.parent_start_ticks) is not int or process.parent_start_ticks != p.launcher_start_ticks
                    or not all(_hex(v) for v in (process.executable_sha256,process.public_arguments_sha256,process.native_policy_sha256))
                    or process.executable_sha256 != launch.profile.executable_sha256
                    or process.public_arguments_sha256 != launch.profile.public_arguments_sha256
                    or process.native_policy_sha256 != launch.profile.native_policy_sha256
                    or any(v is not True for v in (process.fixed_ids,process.capabilities_dropped,process.no_broker_descriptors,process.lineage_matches))):
                raise NativeMetadataFailure('NATIVE_PROCESS_METADATA_MISMATCH')
            self._check()
            slot['process'] = process
            self._event('native.launch','INERT_IDENTITY_VALIDATED_PENDING_FINAL_CHECKS',launch,launch.family)
            self._check()
            slot['state'] = 'RUNNING'
        return self._perform(operation)

    def _remove(self, resource, launch=None):
        if resource.resource_id in self._removed: return
        self._event('resource.remove','INERT_REMOVAL_PENDING',launch,resource)
        observed = self._adapter.remove_metadata(resource, None if launch is None else self._slots[launch.consumer]['process'],
                                                 None if launch is None else self._slots[launch.consumer]['lease'])
        if (type(observed) is not RemovalObservation or type(observed.scope) is not str or observed.scope != SCOPE
                or not _same_resource(observed.resource,resource)
                or observed.identity_verified is not True or observed.absent is not True):
            raise NativeMetadataFailure('RESOURCE_REMOVAL_UNVERIFIED')
        self._event('resource.remove','INERT_ABSENCE_ACKNOWLEDGED_NO_ACTUAL_REMOVAL',launch,resource)
        self._removed.add(resource.resource_id)

    def retire(self, launch):
        def operation():
            slot = self._slot(launch)
            phase = PHASES[self._phase_index]
            if slot['state'] != 'RUNNING' or (launch.consumer != 'tls.server' and phase != launch.phase):
                raise NativeMetadataFailure('INVALID_NATIVE_RETIREMENT')
            self._remove(launch.family, launch)
            self._remove(launch.lease, launch)
            self._check()
            slot['state'] = 'RETIRED'
        return self._perform(operation)

    def check_boundary(self):
        return self._perform(lambda: None)

    def revoke(self):
        with self._lock:
            if self._busy: raise NativeMetadataFailure('NATIVE_REENTRY_DENIED')
            if self._status != 'INERT_NATIVE_CLEANUP_ACKNOWLEDGED': self._fail()

    def cleanup(self):
        """No real deletion. Adapter acknowledgments cover this registered subset only."""
        with self._lock:
            if self._busy: raise NativeMetadataFailure('NATIVE_REENTRY_DENIED')
            if self._status == 'INERT_NATIVE_CLEANUP_ACKNOWLEDGED': return
            if not self._revoked: raise NativeMetadataFailure('REVOKE_BEFORE_NATIVE_CLEANUP')
            self._busy = True
            try:
                for launch in self._plan.launches: self._remove(launch.family,launch)
                for launch in self._plan.launches: self._remove(launch.lease,launch)
                for kind in ('network','trust-context','tmpfs'):
                    self._remove(next(r for r in self._plan.resources if r.kind == kind))
                self._event('native.cleanup','INERT_SUBSET_ACKNOWLEDGED_NOT_RUN_DESTROYED')
                self._status = 'INERT_NATIVE_CLEANUP_ACKNOWLEDGED'
            except Exception:
                self._fail()
                raise NativeMetadataFailure('NATIVE_CLEANUP_FAILED_OR_UNCERTAIN') from None
            finally: self._busy = False

    def publish_material(self, *args, **kwargs):
        raise FixtureExecutionDisabled('Material publication is unavailable; metadata acknowledgments grant no authority.')

    def __reduce__(self):
        raise TypeError('Native controller cannot be copied or serialized.')
