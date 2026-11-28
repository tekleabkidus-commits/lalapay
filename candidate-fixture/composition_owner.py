"""One trusted inert graph. No runtime backend, material or whole-run cleanup implementation."""
from dataclasses import dataclass
import threading

from composition_profile import prepare_composition
from native_metadata import NativeMetadataController, UnavailableNativeAdapter
from precheck import FixtureExecutionDisabled
from producer_journal import ProducerJournal
from protocol import Channel, PHASES, _finite_time
from run_lifecycle import DisabledRunController, RunRegistry, UnavailablePhaseEffects

SCOPE = 'INERT_COMPOSITION_OWNER_NO_RUNTIME_OR_FULL_CLEANUP'
FAILURE = 'COMPOSITION_FAILED_OR_UNCERTAIN'


class CompositionOwnerFailure(RuntimeError):
    pass


@dataclass(frozen=True)
class OwnerSnapshot:
    scope: str
    construction: str
    metadata_sha256: str | None
    phase: str
    failed: bool
    channels: tuple
    native_states: tuple
    native_cleanup: str
    whole_run_cleanup: str = 'UNAVAILABLE_NOT_VERIFIED'


class _BoundBackend:
    def __init__(self, owner, backend):
        self._owner, self._backend = owner, backend

    def append_and_fsync(self, line):
        return self._owner._checked_call(self._backend.append_and_fsync, line)


class _BoundNativeAdapter:
    def __init__(self, owner, adapter):
        self._owner, self._adapter = owner, adapter

    def publish_metadata(self, *args):
        return self._owner._checked_call(self._adapter.publish_metadata, *args)

    def observe_lease_metadata(self, *args):
        return self._owner._checked_call(self._adapter.observe_lease_metadata, *args)

    def launch_metadata(self, *args):
        return self._owner._checked_call(self._adapter.launch_metadata, *args)

    def remove_metadata(self, *args):
        return self._owner._checked_call(self._adapter.remove_metadata, *args)


class _BoundEffects:
    def __init__(self, owner, effects):
        self._owner, self._effects = owner, effects

    def leave_phase(self, descriptor, phase):
        o = self._owner
        o._ensure_active()
        o._native.check_boundary()
        required = {'CERTIFICATE_ISSUE': 'tls.issuer', 'INITDB': 'db.initdb'}.get(phase)
        if required and o._native.state(o._launches[required]) != 'RETIRED':
            raise CompositionOwnerFailure('NATIVE_RETIREMENT_REQUIRED')
        o._checked_call(self._effects.leave_phase, descriptor, phase)
        o._ensure_active()

    def enter_phase(self, descriptor, phase):
        o = self._owner
        o._ensure_active()
        index = PHASES.index(phase)
        for prior, consumer in [('CERTIFICATE_ISSUE', 'tls.issuer'), ('INITDB', 'db.initdb')]:
            if index > PHASES.index(prior) and o._native.state(o._launches[consumer]) != 'RETIRED':
                raise CompositionOwnerFailure('NATIVE_RETIREMENT_REQUIRED')
        if phase in ('TLS_VERIFIED', 'PROVISION', 'TEST', 'TEARDOWN'):
            if o._native.state(o._launches['tls.server']) != 'RUNNING':
                raise CompositionOwnerFailure('SERVER_RUNNING_METADATA_REQUIRED')
        o._checked_call(self._effects.enter_phase, descriptor, phase)
        o._ensure_active()

    def destroy_and_verify(self, descriptor):
        # Native's nine-resource acknowledgment and caller-supplied no-ops cannot
        # complete the missing broker/client/host/persistent cleanup contract.
        raise FixtureExecutionDisabled('Whole-run cleanup is unavailable and unverified.')


class DisabledCompositionOwner:
    """Serializes one in-process graph, retaining its pending claim for this owner's lifetime.

    Dependencies are trusted test seams, not a Python sandbox. New owners/processes
    are outside this in-process exclusivity claim. No persistent registry is created.
    """
    def __init__(self, *, clock, wall_clock_ms, utc_clock=None, backend=None, effects=None, native_adapter=None):
        # Validate dependency shape before constructing/claiming any run.
        if not callable(clock) or not callable(wall_clock_ms) or utc_clock is not None and not callable(utc_clock):
            raise CompositionOwnerFailure('COMPOSITION_DEPENDENCY_INVALID')
        for value, methods in [(backend, ('append_and_fsync',)),
                               (effects, ('enter_phase', 'leave_phase')),
                               (native_adapter, ('publish_metadata', 'observe_lease_metadata', 'launch_metadata', 'remove_metadata'))]:
            if value is not None and any(not callable(getattr(value, name, None)) for name in methods):
                raise CompositionOwnerFailure('COMPOSITION_DEPENDENCY_INVALID')
        self._lock, self._failed = threading.RLock(), threading.Event()
        self._fault_lock, self._fault_count = threading.Lock(), 0
        self._clock = lambda: self._checked_call(clock)
        self._wall = lambda: self._checked_call(wall_clock_ms)
        self._utc = (lambda: self._checked_call(utc_clock)) if utc_clock is not None else None
        self._backend = _BoundBackend(self, backend) if backend is not None else None
        self._effects = effects if effects is not None else UnavailablePhaseEffects()
        self._adapter = _BoundNativeAdapter(self, native_adapter if native_adapter is not None else UnavailableNativeAdapter())
        self._busy, self._sealed = False, False
        self._construction = 'NOT_CREATED'
        self._registry = RunRegistry()
        self._run = self._native = self._journal = self._prepared = self._descriptor = None
        self._channels, self._launches, self._tickets = {}, {}, {}

    def create(self, *, run, native, catalog, broker, principals, policies, expected_metadata_sha256=None):
        with self._lock:
            if self._busy:
                self._latch()
                raise CompositionOwnerFailure('COMPOSITION_REENTRY_DENIED')
            if self._sealed or self._failed.is_set():
                raise CompositionOwnerFailure('COMPOSITION_ALREADY_CLAIMED_OR_FAILED')
            self._busy = True
            try:
                prepared = prepare_composition(run, native, catalog, broker=broker, principals=principals, policies=policies)
                if expected_metadata_sha256 is not None and (type(expected_metadata_sha256) is not str
                        or expected_metadata_sha256 != prepared.metadata_sha256):
                    raise CompositionOwnerFailure('COMPOSITION_PROFILE_MISMATCH')
                self._ensure_active()
                # No prepared object is trusted as a capability. All declarations
                # have just been validated, and the graph is never replaced.
                self._prepared, self._descriptor = prepared, run
                self._last_time, self._last_wall = run.started_monotonic, run.started_unix_ms
                self._check_time()
                self._ensure_active()
                self._sealed, self._construction = True, 'CONSTRUCTING'
                self._journal = ProducerJournal(catalog, principals=principals, clock=self._clock,
                                                utc_clock=self._utc, backend=self._backend, on_failure=self._latch)
                self._run = DisabledRunController(run, registry=self._registry, clock=self._clock, wall_clock_ms=self._wall,
                                                  audit=self._journal.sink('lifecycle'), effects=_BoundEffects(self, self._effects))
                self._native = NativeMetadataController(native, clock=self._clock, wall_clock_ms=self._wall,
                                                        phase=self._phase, audit=self._journal.sink('native'), adapter=self._adapter)
                self._launches = {launch.consumer: launch for launch in native.launches}
                for p in principals:
                    self._channels[p.consumer] = Channel(plane=run.plane, run_id=run.run_id, principal=p,
                        started=run.started_monotonic, deadline=run.deadline_monotonic, clock=self._clock, phase=self._phase,
                        audit=self._journal.sink('protocol.' + p.consumer), on_failure=self._latch)
                self._check_time()
                self._ensure_active()
                self._construction = 'INERT_GRAPH_CREATED'
                return prepared
            except Exception:
                if self._sealed or self._failed.is_set():
                    self._latch()
                    self._construction = 'PARTIAL_CONSTRUCTION_FAILED'
                    self._drain_failure()
                # Invalid declarations do not consume a run or echo input data.
                raise CompositionOwnerFailure('COMPOSITION_CONSTRUCTION_REJECTED') from None
            finally:
                self._busy = False

    def _latch(self, *ignored):
        # No cross-component calls while a producer may hold its own lock.
        with self._fault_lock:
            self._fault_count += 1
            self._failed.set()

    def _checked_call(self, operation, *args):
        with self._fault_lock:
            before = self._fault_count
        result = operation(*args)
        with self._fault_lock:
            if before != self._fault_count:
                raise CompositionOwnerFailure(FAILURE)
        return result

    def _ensure_active(self):
        if self._failed.is_set():
            raise CompositionOwnerFailure(FAILURE)

    def _phase(self):
        return 'CLEANUP_PENDING' if self._failed.is_set() else self._run.phase

    def _check_time(self):
        now, wall = self._clock(), self._wall()
        d = self._descriptor
        if (not _finite_time(now) or now < self._last_time or now >= d.deadline_monotonic
                or type(wall) is not int or wall < self._last_wall or wall >= d.expires_at_unix_ms
                or abs((wall - d.started_unix_ms) - (now - d.started_monotonic) * 1000) > 1):
            raise CompositionOwnerFailure('COMPOSITION_CLOCK_INVALID')
        self._last_time, self._last_wall = now, wall

    def _drain_failure(self):
        if not self._failed.is_set():
            return
        # This runs only after the invoking producer unwinds under owner dispatch.
        for channel in self._channels.values():
            channel.closed, channel.pending, channel.pending_since = True, None, None
        for component in (self._run, self._native):
            if component is not None:
                try:
                    component.revoke()
                except Exception:
                    # Keep the latch and claim; absence/cleanup is never inferred.
                    pass

    def _dispatch(self, operation, *, cleanup=False):
        with self._lock:
            if self._busy:
                self._latch()
                raise CompositionOwnerFailure('COMPOSITION_REENTRY_DENIED')
            if self._construction != 'INERT_GRAPH_CREATED':
                raise CompositionOwnerFailure('COMPOSITION_GRAPH_UNAVAILABLE')
            self._busy = True
            try:
                if cleanup:
                    self._drain_failure()
                else:
                    self._ensure_active()
                    self._check_time()
                    self._ensure_active()
                result = operation()
                if not cleanup:
                    self._check_time()
                    self._ensure_active()
                return result
            except Exception:
                self._latch()
                raise CompositionOwnerFailure(FAILURE) from None
            finally:
                self._busy = False
                self._drain_failure()

    def advance(self, phase):
        return self._dispatch(lambda: self._run.advance(phase))

    def reserve_object(self, namespace, item):
        def operation():
            ticket = self._run.reserve_object(namespace, item)
            self._tickets[(ticket.expected.namespace, ticket.expected.item)] = ticket
            return ticket
        return self._dispatch(operation)

    def stage_unverified(self, ticket, record):
        return self._dispatch(lambda: self._run.stage_unverified(ticket, record))

    def inspect_unverified(self, ticket, consumer):
        return self._dispatch(lambda: self._run.inspect_unverified(ticket, consumer))

    def _launch(self, consumer):
        if type(consumer) is not str or consumer not in self._launches:
            raise CompositionOwnerFailure('COMPOSITION_NATIVE_IDENTITY_INVALID')
        return self._launches[consumer]

    def publish_native_metadata(self, consumer):
        def operation():
            launch = self._launch(consumer)
            ticket = self._tickets[(launch.expected.namespace, launch.expected.item)]
            self._run.inspect_unverified(ticket, consumer)
            self._ensure_active()
            return self._native.publish(launch)
        return self._dispatch(operation)

    def launch_native_metadata(self, consumer):
        return self._dispatch(lambda: self._native.launch(self._launch(consumer)))

    def retire_native_metadata(self, consumer):
        return self._dispatch(lambda: self._native.retire(self._launch(consumer)))

    def _channel(self, consumer):
        if type(consumer) is not str or consumer not in self._channels:
            raise CompositionOwnerFailure('COMPOSITION_CHANNEL_IDENTITY_INVALID')
        return self._channels[consumer]

    def begin_request(self, consumer, raw, evidence):
        return self._dispatch(lambda: self._channel(consumer).begin(raw, evidence))

    def finish_inert_exchange(self, consumer, response, *, flags=()):
        return self._dispatch(lambda: self._channel(consumer).finish_inert_exchange(response, flags=flags))

    def begin_teardown(self):
        # Resolve the component only after dispatch acquires the owner lock.
        # A call queued during create must evaluate the resulting graph state.
        return self._dispatch(lambda: self._run.begin_teardown())

    def revoke(self):
        return self._dispatch(self._latch, cleanup=True)

    def cleanup_native_subset(self):
        def operation():
            if not self._failed.is_set():
                raise CompositionOwnerFailure('REVOKE_BEFORE_SUBSET_CLEANUP')
            self._native.cleanup()
            return self._native.status
        return self._dispatch(operation, cleanup=True)

    def snapshot(self):
        with self._lock:
            return OwnerSnapshot(SCOPE, self._construction, self._prepared.metadata_sha256 if self._prepared else None,
                self._phase() if self._run else 'NOT_CREATED', self._failed.is_set(),
                tuple((name, c.closed, c.next_sequence, c.pending is not None) for name, c in sorted(self._channels.items())),
                tuple((name, self._native.state(launch)) for name, launch in sorted(self._launches.items())),
                self._native.status if self._native else 'NOT_CREATED')

    def finish_cleanup(self):
        raise FixtureExecutionDisabled('Whole-run cleanup remains unavailable; native subset metadata is insufficient.')

    def resolve(self, *args, **kwargs):
        raise FixtureExecutionDisabled('Inert composition cannot resolve or issue material.')

    def publish_material(self, *args, **kwargs):
        raise FixtureExecutionDisabled('Inert composition cannot publish material or launch a runtime.')

    def __reduce__(self):
        raise TypeError('Composition owners cannot be copied or serialized.')
