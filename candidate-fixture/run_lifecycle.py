"""Disabled candidate lifecycle engine. Stores unverified test records; never issues material."""
from dataclasses import dataclass
import math
import threading
from typing import Protocol

from object_format import CLASSES, ExpectedBinding, NonceReservations, parse_record
from precheck import CONTRACT_SHA256, FixtureExecutionDisabled
from protocol import PHASES, SOCKET_GRANTS

SCOPE = 'INERT_LIFECYCLE_NO_MATERIAL_ISSUANCE'
UIDS = {'broker': 1100, 'tls.issuer': 1101, 'db.initdb': 1102, 'tls.server': 1102,
        'db.provision': 1103, 'db.migrate': 1104, 'db.runtime': 1105, 'db.readonly': 1106}
NATIVE_GRANTS = frozenset({('database-bootstrap', 'password', 'db.initdb', 'INITDB'),
                          ('database-tls-server', 'private-key', 'tls.server', 'TLS_START'),
                          ('database-tls-issuer', 'private-key', 'tls.issuer', 'CERTIFICATE_ISSUE')})
REMOVALS = {'CERTIFICATE_ISSUE': (('database-tls-issuer', 'private-key'),),
            'PROVISION': (('database-role-verifier', 'app_rw'), ('database-role-verifier', 'app_migrate'),
                          ('database-role-verifier', 'app_ro'))}
FAILURE = 'LIFECYCLE_FAILED_OR_UNCERTAIN'


class LifecycleFailure(RuntimeError):
    """Only fixed safe codes are emitted, never arbitrary adapter messages."""


def _finite(value):
    try:
        return type(value) in (int, float) and math.isfinite(value)
    except (ValueError, TypeError, OverflowError):
        return False


def _hex(value, size):
    return type(value) is str and len(value) == size and all(c in '0123456789abcdef' for c in value)


@dataclass(frozen=True)
class LaunchIdentity:
    consumer: str
    uid: int
    executable_sha256: str
    public_arguments_sha256: str


@dataclass(frozen=True)
class RunDescriptor:
    """Trusted construction input; hashes name public profiles, not runtime verification or approval."""
    plane: str
    run_id: str
    contract_sha256: str
    started_monotonic: float
    deadline_monotonic: float
    started_unix_ms: int
    expires_at_unix_ms: int
    launches: tuple[LaunchIdentity, ...]

    def validate(self):
        if (type(self.plane) is not str or self.plane not in ('local', 'ci') or not _hex(self.run_id, 32)
                or self.contract_sha256 != CONTRACT_SHA256 or type(self.contract_sha256) is not str
                or not _finite(self.started_monotonic) or not _finite(self.deadline_monotonic)
                or self.started_monotonic < 0 or not 0 < self.deadline_monotonic-self.started_monotonic <= 1800
                or type(self.started_unix_ms) is not int or self.started_unix_ms < 0
                or type(self.expires_at_unix_ms) is not int or not 0 < self.expires_at_unix_ms < 2**64
                or self.expires_at_unix_ms != self.started_unix_ms + int((self.deadline_monotonic-self.started_monotonic)*1000)
                or type(self.launches) is not tuple or len(self.launches) != len(UIDS)):
            raise LifecycleFailure('INVALID_RUN_DESCRIPTOR')
        seen = set()
        for launch in self.launches:
            if (type(launch) is not LaunchIdentity or type(launch.consumer) is not str or launch.consumer not in UIDS
                    or launch.consumer in seen or type(launch.uid) is not int or launch.uid != UIDS[launch.consumer]
                    or not _hex(launch.executable_sha256, 64) or not _hex(launch.public_arguments_sha256, 64)):
                raise LifecycleFailure('INVALID_LAUNCH_DESCRIPTOR')
            seen.add(launch.consumer)


class LifecycleAudit(Protocol):
    def append_and_sync(self, metadata: dict) -> None: ...


class PhaseEffects(Protocol):
    """Future trusted adapter must verify entry/exit prerequisites; defaults perform nothing."""
    def enter_phase(self, descriptor: RunDescriptor, phase: str) -> None: ...
    def leave_phase(self, descriptor: RunDescriptor, phase: str) -> None: ...
    def destroy_and_verify(self, descriptor: RunDescriptor) -> None: ...


class UnavailableLifecycleAudit:
    def append_and_sync(self, metadata):
        raise FixtureExecutionDisabled('Full lifecycle audit catalog/backend unavailable.')


class UnavailablePhaseEffects:
    def enter_phase(self, *args):
        raise FixtureExecutionDisabled('Qualified phase implementation and authority unavailable.')

    def leave_phase(self, *args):
        raise FixtureExecutionDisabled('Native phase-boundary cleanup unavailable.')

    def destroy_and_verify(self, *args):
        raise FixtureExecutionDisabled('Exact resource destruction verification unavailable.')


class RunRegistry:
    """One trusted in-process registry. Persistent next-start reconciliation is NOT implemented."""
    def __init__(self):
        self._lock = threading.Lock()
        self._seen = set()
        self._active = None
        self._pending = False

    def claim(self, run_id):
        with self._lock:
            if not _hex(run_id, 32) or run_id in self._seen or self._active is not None or self._pending:
                raise LifecycleFailure('RUN_REUSE_OR_UNRECONCILED_STATE')
            token = object()
            self._seen.add(run_id)
            self._active = token
            return token

    def cleanup_pending(self, token):
        with self._lock:
            if token is not self._active:
                raise LifecycleFailure('RUN_REGISTRY_IDENTITY_MISMATCH')
            self._pending = True

    def destroyed(self, token):
        with self._lock:
            if token is not self._active:
                raise LifecycleFailure('RUN_REGISTRY_IDENTITY_MISMATCH')
            self._active = None
            self._pending = False

    def __reduce__(self):
        raise TypeError('Run registry cannot be copied or serialized.')


@dataclass(frozen=True, repr=False)
class ObjectTicket:
    """Identity token; a field-equivalent reconstruction is not a reservation."""
    expected: ExpectedBinding
    nonce_counter: int

    def __repr__(self):
        return '<ObjectTicket sealed metadata; no material>'

    def __reduce__(self):
        raise TypeError('Object tickets cannot be copied or serialized.')


class DisabledRunController:
    """Serialized lifecycle and unverified-record registry with no issue/enable path.

    Test adapters can acknowledge metadata transitions. They cannot enable material
    issuance: inspect_unverified returns only framing data, and resolve always denies.
    """
    def __init__(self, descriptor, *, registry, clock, wall_clock_ms, audit=None, effects=None):
        if type(descriptor) is not RunDescriptor or type(registry) is not RunRegistry:
            raise LifecycleFailure('INVALID_CONTROLLER_INPUT')
        descriptor.validate()
        self._descriptor = descriptor
        self._registry = registry
        self._clock, self._wall_clock = clock, wall_clock_ms
        self._audit = audit if audit is not None else UnavailableLifecycleAudit()
        self._effects = effects if effects is not None else UnavailablePhaseEffects()
        self._lock = threading.RLock()
        self._busy = False
        self._phase = 'PRECHECK'
        self._revoked = False
        self._last_time = descriptor.started_monotonic
        self._last_wall = descriptor.started_unix_ms
        self._nonces = NonceReservations()
        self._entries = {}
        self._audit_sequence = 0
        self._token = registry.claim(descriptor.run_id)

    @property
    def descriptor(self):
        return self._descriptor

    @property
    def phase(self):
        with self._lock:
            return self._phase

    @property
    def revoked(self):
        with self._lock:
            return self._revoked

    def _check_time(self):
        now, wall = self._clock(), self._wall_clock()
        d = self._descriptor
        if (not _finite(now) or now < self._last_time or now >= d.deadline_monotonic
                or type(wall) is not int or wall < self._last_wall or wall >= d.expires_at_unix_ms
                or abs((wall-d.started_unix_ms)-(now-d.started_monotonic)*1000) > 1):
            raise LifecycleFailure('RUN_EXPIRED_OR_CLOCK_INVALID')
        self._last_time, self._last_wall = now, wall
        return wall

    def _record(self, operation, outcome, entry=None):
        # Metadata is built internally; no caller-supplied arbitrary event or data field.
        d = self._descriptor
        if self._audit_sequence+1 >= 2**64:
            raise LifecycleFailure('LIFECYCLE_AUDIT_SEQUENCE_EXHAUSTED')
        metadata = {'scope': SCOPE, 'run_id': d.run_id, 'plane': d.plane, 'contract_sha256': d.contract_sha256,
                    'phase': self._phase, 'operation': operation, 'outcome': outcome,
                    'last_valid_monotonic': self._last_time, 'last_valid_unix_ms': self._last_wall,
                    'sequence': self._audit_sequence+1}
        if entry is not None:
            metadata.update(reference=entry['ticket'].expected.reference, class_id=entry['ticket'].expected.class_id,
                            nonce_counter=entry['ticket'].nonce_counter)
        # Reserve before calling the adapter: even an uncertain/retained append
        # consumes this identity. Cleanup must never reuse it for another event.
        self._audit_sequence += 1
        self._audit.append_and_sync(metadata)

    def _fail(self):
        self._revoked = True
        self._nonces.disable()
        for entry in self._entries.values():
            entry['record'] = None
            entry['state'] = 'REMOVED'
        self._phase = 'CLEANUP_PENDING'
        self._registry.cleanup_pending(self._token)

    def _perform(self, operation, *, allow_teardown=False):
        with self._lock:
            if self._busy:
                raise LifecycleFailure('LIFECYCLE_REENTRY_DENIED')
            if self._revoked or self._phase in ('DESTROYED', 'CLEANUP_PENDING') or (self._phase == 'TEARDOWN' and not allow_teardown):
                raise LifecycleFailure('RUN_REVOKED_OR_TERMINAL')
            self._busy = True
            try:
                self._check_time()
                result = operation()
                self._check_time()
                return result
            except Exception:
                self._fail()
                raise LifecycleFailure(FAILURE) from None
            finally:
                self._busy = False

    def advance(self, target):
        def operation():
            if type(target) is not str or target not in PHASES or target in ('TEARDOWN', 'DESTROYED'):
                raise LifecycleFailure('INVALID_PHASE_TRANSITION')
            if PHASES.index(target) != PHASES.index(self._phase)+1:
                raise LifecycleFailure('INVALID_PHASE_TRANSITION')
            previous = self._phase
            if previous in ('CERTIFICATE_ISSUE', 'INITDB'):
                required = [key for key in CLASSES if key[0].startswith('database-tls-') == (previous == 'CERTIFICATE_ISSUE')]
                if any(key not in self._entries or self._entries[key]['state'] != 'UNVERIFIED' for key in required):
                    raise LifecycleFailure('PHASE_OBJECT_INVENTORY_INCOMPLETE')
            self._record('phase.leave', 'INERT_ATTEMPT_NO_ISSUANCE')
            self._check_time()
            self._effects.leave_phase(self._descriptor, previous)
            self._check_time()
            for key in REMOVALS.get(previous, ()):
                self._remove(key)
            self._record('phase.enter.'+target, 'INERT_ATTEMPT_NO_ISSUANCE')
            self._check_time()
            self._effects.enter_phase(self._descriptor, target)
            self._check_time()
            self._phase = target
            self._record('phase.enter', 'INERT_EFFECT_ACKNOWLEDGED_PENDING_FINAL_CHECKS_NO_ISSUANCE')
        return self._perform(operation)

    def reserve_object(self, namespace, item):
        def operation():
            if type(namespace) is not str or type(item) is not str or (namespace, item) not in CLASSES:
                raise LifecycleFailure('UNKNOWN_OBJECT')
            key = (namespace, item)
            creation_phase = 'CERTIFICATE_ISSUE' if namespace.startswith('database-tls-') else 'INITDB'
            if self._phase != creation_phase or key in self._entries:
                raise LifecycleFailure('OBJECT_PHASE_OR_REUSE_DENIED')
            d = self._descriptor
            expected = ExpectedBinding(d.plane, namespace, item, d.run_id, CLASSES[key], d.expires_at_unix_ms, d.contract_sha256)
            reservation = self._nonces.reserve()
            ticket = ObjectTicket(expected, reservation.counter)
            entry = {'ticket': ticket, 'reservation': reservation, 'record': None, 'state': 'RESERVED'}
            self._entries[key] = entry
            self._record('object.reserve', 'INERT_ATTEMPT_NO_ISSUANCE', entry)
            return ticket
        return self._perform(operation)

    def stage_unverified(self, ticket, raw):
        def operation():
            if type(ticket) is not ObjectTicket:
                raise LifecycleFailure('INVALID_OBJECT_TICKET')
            key = (ticket.expected.namespace, ticket.expected.item)
            entry = self._entries.get(key)
            creation_phase = 'CERTIFICATE_ISSUE' if key[0].startswith('database-tls-') else 'INITDB'
            if (entry is None or entry['ticket'] is not ticket or entry['state'] != 'RESERVED'
                    or self._phase != creation_phase):
                raise LifecycleFailure('OBJECT_TICKET_PHASE_OR_REPLAY_DENIED')
            record = parse_record(raw, expected=entry['ticket'].expected, reservation=entry['reservation'],
                                  now_unix_ms=self._check_time())
            self._record('object.stage', 'INERT_UNVERIFIED_PENDING_NO_ISSUANCE', entry)
            self._check_time()
            entry['record'], entry['state'] = record, 'UNVERIFIED'
        return self._perform(operation)

    def inspect_unverified(self, ticket, consumer):
        """Internal metadata grant check only. Consumer string is NOT sender authentication."""
        def operation():
            if type(ticket) is not ObjectTicket or type(consumer) is not str or consumer not in UIDS:
                raise LifecycleFailure('INVALID_OBJECT_INSPECTION')
            key = (ticket.expected.namespace, ticket.expected.item)
            entry = self._entries.get(key)
            if (entry is None or entry['ticket'] is not ticket or entry['state'] != 'UNVERIFIED'
                    or (*key, consumer, self._phase) not in SOCKET_GRANTS | NATIVE_GRANTS):
                raise LifecycleFailure('OBJECT_MISSING_REMOVED_OR_GRANT_SEALED')
            self._record('object.inspect', 'INERT_UNVERIFIED_PENDING_NO_ISSUANCE', entry)
            self._check_time()
            return entry['record']
        return self._perform(operation, allow_teardown=True)

    def _remove(self, key):
        entry = self._entries.get(key)
        if entry is not None and entry['state'] != 'REMOVED':
            # Revoke before audit, so an audit error cannot leave a readable entry.
            entry['state'], entry['record'] = 'REMOVED', None
            self._record('object.remove', 'INERT_RECORD_REMOVED_NO_MATERIAL', entry)

    def remove_object(self, ticket):
        def operation():
            if type(ticket) is not ObjectTicket:
                raise LifecycleFailure('INVALID_OBJECT_TICKET')
            key = (ticket.expected.namespace, ticket.expected.item)
            entry = self._entries.get(key)
            if entry is None or entry['ticket'] is not ticket:
                raise LifecycleFailure('OBJECT_TICKET_IDENTITY_MISMATCH')
            self._remove(key)
        return self._perform(operation)

    def revoke(self):
        """Idempotent local revocation; actual resource cleanup remains separately unavailable."""
        with self._lock:
            if self._busy:
                raise LifecycleFailure('LIFECYCLE_REENTRY_DENIED')
            if self._phase == 'DESTROYED':
                return
            self._revoked = True
            self._nonces.disable()
            for entry in self._entries.values():
                entry['record'], entry['state'] = None, 'REMOVED'
            # Channel consumes phase directly. TEARDOWN retains a live admin grant
            # only for begin_teardown; immediate revocation must expose no grant.
            self._phase = 'CLEANUP_PENDING'
            self._registry.cleanup_pending(self._token)

    def begin_teardown(self):
        """Early orderly metadata path: only prior TLS/provisioned admin grant can remain."""
        def operation():
            if self._phase not in ('PROVISION', 'TEST'):
                raise LifecycleFailure('ORDERLY_TEARDOWN_REQUIRES_PRIOR_TLS_PROVISION')
            self._phase = 'TEARDOWN'
            self._nonces.disable()
            self._registry.cleanup_pending(self._token)
            for key in self._entries:
                if key != ('database-bootstrap', 'password'):
                    self._remove(key)
            self._record('phase.enter.TEARDOWN', 'INERT_ATTEMPT_NO_ISSUANCE')
            self._check_time()
            self._effects.enter_phase(self._descriptor, 'TEARDOWN')
            self._check_time()
            self._record('phase.enter', 'INERT_EFFECT_ACKNOWLEDGED_PENDING_FINAL_CHECKS_NO_ISSUANCE')
        return self._perform(operation)

    def finish_cleanup(self):
        # Expired/invalid clocks must never prevent revocation or cleanup attempts.
        with self._lock:
            if self._busy:
                raise LifecycleFailure('LIFECYCLE_REENTRY_DENIED')
            if self._phase == 'DESTROYED':
                return
            if not self._revoked:
                raise LifecycleFailure('REVOKE_BEFORE_CLEANUP')
            self._busy = True
            try:
                self._record('run.destroy', 'INERT_ATTEMPT_NO_ISSUANCE')
                self._effects.destroy_and_verify(self._descriptor)
                self._record('run.destroy', 'INERT_CLEANUP_ACKNOWLEDGED_NO_MATERIAL')
                self._registry.destroyed(self._token)
                self._phase = 'DESTROYED'
            except Exception:
                self._fail()
                raise LifecycleFailure(FAILURE) from None
            finally:
                self._busy = False

    def resolve(self, *args, **kwargs):
        raise FixtureExecutionDisabled('Material issuance disabled; metadata and unverified records grant no access.')

    def __reduce__(self):
        raise TypeError('Run controller cannot be copied or serialized.')
