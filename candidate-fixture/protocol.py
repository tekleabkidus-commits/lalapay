"""Executable candidate protocol primitives. No socket, store or material producer is present."""
from dataclasses import dataclass
import base64
import binascii
import json
import math
import re
from typing import Callable, Protocol

PHASES = ('PRECHECK', 'AUDIT_READY', 'ROOT_READY', 'CERTIFICATE_ISSUE', 'INITDB',
          'TLS_START', 'TLS_VERIFIED', 'PROVISION', 'TEST', 'TEARDOWN', 'DESTROYED')
SOCKET_UIDS = {'db.provision': 1103, 'db.migrate': 1104, 'db.runtime': 1105, 'db.readonly': 1106}
SOCKET_GRANTS = frozenset({
    ('database-app-rw', 'password', 'db.runtime', 'TEST'),
    ('database-app-migrate', 'password', 'db.migrate', 'PROVISION'),
    ('database-app-migrate', 'password', 'db.migrate', 'TEST'),
    ('database-app-ro', 'password', 'db.readonly', 'TEST'),
    ('database-bootstrap', 'password', 'db.provision', 'PROVISION'),
    ('database-bootstrap', 'password', 'db.provision', 'TEARDOWN'),
    ('database-role-verifier', 'app_rw', 'db.provision', 'PROVISION'),
    ('database-role-verifier', 'app_migrate', 'db.provision', 'PROVISION'),
    ('database-role-verifier', 'app_ro', 'db.provision', 'PROVISION'),
})
REQUEST_FIELDS = {'version', 'run_id', 'request_seq', 'reference', 'operation', 'correlation_id'}
RESPONSE_FIELDS = {'version', 'run_id', 'request_seq', 'reference', 'correlation_id', 'outcome'}
ERROR_CODES = {'INVALID_REQUEST', 'UNAUTHORIZED', 'EXPIRED', 'UNAVAILABLE', 'ISSUANCE_DISABLED'}
SAFE_ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,63}\Z', re.ASCII)
RUN_ID = re.compile(r'[0-9a-f]{32}\Z', re.ASCII)
REFERENCE = re.compile(r'secret://(local|ci)/([a-z][a-z-]*)/([0-9a-f]{32})/([a-z][a-z_-]*)\Z', re.ASCII)
HEX_SHA = re.compile(r'[0-9a-f]{64}\Z', re.ASCII)


class ProtocolFailure(RuntimeError):
    """A fixed code, never a raw packet, secret, parser exception or untrusted reason."""


def _finite_time(value):
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except (OverflowError, TypeError, ValueError):
        return False


def _pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('duplicate field')
        result[key] = value
    return result


def _constant(value):
    raise ValueError('non-JSON constant')


def _object(raw, maximum):
    if type(raw) is not bytes or not 0 < len(raw) <= maximum:
        raise ProtocolFailure('INVALID_FRAME')
    try:
        value = json.loads(raw.decode('utf-8', errors='strict'), object_pairs_hook=_pairs, parse_constant=_constant)
    except (ValueError, UnicodeError, RecursionError):
        raise ProtocolFailure('INVALID_JSON') from None
    if type(value) is not dict:
        raise ProtocolFailure('INVALID_OBJECT')
    return value


@dataclass(frozen=True)
class Request:
    run_id: str
    sequence: int
    reference: str
    correlation_id: str
    plane: str
    namespace: str
    item: str


def parse_request(raw: bytes) -> Request:
    value = _object(raw, 4096)
    if (value.keys() != REQUEST_FIELDS or type(value['version']) is not int or value['version'] != 1
            or type(value['request_seq']) is not int or not 1 <= value['request_seq'] <= 64
            or type(value['run_id']) is not str or not RUN_ID.fullmatch(value['run_id'])
            or type(value['reference']) is not str or type(value['correlation_id']) is not str
            or not SAFE_ID.fullmatch(value['correlation_id']) or value['operation'] != 'read'):
        raise ProtocolFailure('INVALID_REQUEST')
    reference = REFERENCE.fullmatch(value['reference'])
    if not reference or reference.group(3) != value['run_id']:
        raise ProtocolFailure('INVALID_REFERENCE')
    return Request(value['run_id'], value['request_seq'], value['reference'], value['correlation_id'],
                   reference.group(1), reference.group(2), reference.group(4))


def parse_response(raw: bytes, request: Request) -> bytes:
    """Decode a framed response; unit inputs are inert. This function resolves no stored value."""
    value = _object(raw, 16384)
    outcome = value.get('outcome')
    expected_fields = RESPONSE_FIELDS | ({'value'} if outcome == 'OK' else {'reason'})
    if (value.keys() != expected_fields or type(value.get('version')) is not int or value['version'] != 1
            or type(value.get('request_seq')) is not int or value['request_seq'] != request.sequence
            or value['run_id'] != request.run_id or value['reference'] != request.reference
            or value['correlation_id'] != request.correlation_id):
        raise ProtocolFailure('INVALID_RESPONSE_BINDING')
    if outcome == 'ERROR':
        if type(value['reason']) is not str or value['reason'] not in ERROR_CODES:
            raise ProtocolFailure('INVALID_ERROR_RESPONSE')
        raise ProtocolFailure('ERROR_RESPONSE')
    if outcome != 'OK' or type(value['value']) is not str:
        raise ProtocolFailure('INVALID_RESPONSE')
    try:
        encoded = value['value'].encode('ascii')
        decoded = base64.b64decode(encoded, validate=True)
    except (ValueError, UnicodeError, binascii.Error):
        raise ProtocolFailure('INVALID_VALUE_ENCODING') from None
    if not 0 < len(decoded) <= 8192 or base64.b64encode(decoded) != encoded:
        raise ProtocolFailure('INVALID_VALUE_ENCODING')
    return decoded


@dataclass(frozen=True)
class Principal:
    consumer: str
    pid: int
    uid: int
    gid: int
    start_ticks: int
    executable_sha256: str


@dataclass(frozen=True)
class MessageEvidence:
    """Only a future qualified recvmsg/launcher adapter may supply these observations."""
    pid: int
    uid: int
    gid: int
    start_ticks: int
    executable_sha256: str
    credential_records: int = 1
    ancillary: tuple[str, ...] = ('SCM_CREDENTIALS',)
    flags: tuple[str, ...] = ()
    live_pidfd: bool = False
    fixed_real_effective_saved_ids: bool = False
    no_capabilities_or_elevation: bool = False
    custody_profile_verified: bool = False


class AuditSink(Protocol):
    def append_and_sync(self, event: dict) -> None:
        """Future adapter must fsync before returning. Inert test sinks prove no durability."""
        ...


class UnavailableAudit:
    def append_and_sync(self, event: dict) -> None:
        raise RuntimeError('Audit unavailable')


class Channel:
    """Actual parsing/authorization/lifecycle implementation; transport and value production disabled."""
    def __init__(self, *, plane: str, run_id: str, principal: Principal, started: float,
                 deadline: float, clock: Callable[[], float], phase: Callable[[], str],
                 audit: AuditSink | None = None, on_failure: Callable[[str], None] | None = None):
        if (plane not in ('local', 'ci') or type(run_id) is not str or not RUN_ID.fullmatch(run_id)
                or type(principal) is not Principal
                or principal.consumer not in SOCKET_UIDS or principal.uid != SOCKET_UIDS[principal.consumer]
                or any(type(n) is not int or n <= 0 for n in (principal.pid, principal.uid, principal.gid, principal.start_ticks))
                or type(principal.executable_sha256) is not str or not HEX_SHA.fullmatch(principal.executable_sha256)
                or any(not _finite_time(n) for n in (started, deadline))
                or not 0 < deadline - started <= 1800):
            raise ProtocolFailure('INVALID_LAUNCH')
        self.plane, self.run_id, self.principal = plane, run_id, principal
        self.started, self.deadline, self.clock, self.phase = started, deadline, clock, phase
        self.audit, self.on_failure = audit or UnavailableAudit(), on_failure or (lambda reason: None)
        self.closed = False
        self.next_sequence = 1
        self.pending: Request | None = None
        self.pending_since = None
        self.last_time = started
        self.last_phase_index = -1

    def _fail(self, reason):
        first_failure = not self.closed
        self.closed = True
        self.pending = None
        self.pending_since = None
        if first_failure:
            try:
                self.on_failure(reason)
            except Exception:
                # This does not establish actual process/resource cleanup.
                pass
        raise ProtocolFailure(reason) from None

    def _state(self):
        if self.closed:
            self._fail('CHANNEL_CLOSED')
        try:
            now, phase = self.clock(), self.phase()
        except Exception:
            self._fail('STATE_UNAVAILABLE')
        if not _finite_time(now) or now < self.last_time or now >= self.deadline:
            self._fail('RUN_EXPIRED_OR_CLOCK_INVALID')
        if phase not in PHASES or PHASES.index(phase) < self.last_phase_index or phase == 'DESTROYED':
            self._fail('PHASE_INVALID_OR_SEALED')
        self.last_time, self.last_phase_index = now, PHASES.index(phase)
        return now, phase

    def _audit(self, request, phase, outcome):
        event = {'run_id': self.run_id, 'consumer': self.principal.consumer, 'pid': self.principal.pid,
                 'uid': self.principal.uid, 'phase': phase, 'reference': request.reference,
                 'sequence': request.sequence, 'correlation_id': request.correlation_id,
                 'class': 'postgresql-connection-credential', 'observed_monotonic': self.last_time,
                 'operation': 'read', 'outcome': outcome}
        try:
            self.audit.append_and_sync(event)
        except Exception:
            self._fail('AUDIT_UNAVAILABLE')

    def begin(self, raw: bytes, evidence: MessageEvidence) -> Request:
        now, phase = self._state()
        if self.pending is not None:
            self._fail('PIPELINING_FORBIDDEN')
        p = self.principal
        if (type(evidence) is not MessageEvidence
                or any(type(n) is not int for n in (evidence.pid, evidence.uid, evidence.gid, evidence.start_ticks))
                or (evidence.pid, evidence.uid, evidence.gid, evidence.start_ticks, evidence.executable_sha256)
                != (p.pid, p.uid, p.gid, p.start_ticks, p.executable_sha256)
                or type(evidence.credential_records) is not int or evidence.credential_records != 1
                or evidence.ancillary != ('SCM_CREDENTIALS',) or type(evidence.flags) is not tuple
                or any(type(flag) is not str for flag in evidence.flags) or set(evidence.flags) - {'MSG_EOR'}
                or any(flag is not True for flag in (evidence.live_pidfd, evidence.fixed_real_effective_saved_ids,
                                                     evidence.no_capabilities_or_elevation, evidence.custody_profile_verified))):
            self._fail('SENDER_OR_CUSTODY_DENIED')
        try:
            request = parse_request(raw)
        except ProtocolFailure as error:
            self._fail(str(error))
        if (request.run_id != self.run_id or request.plane != self.plane or request.sequence != self.next_sequence
                or (request.namespace, request.item, p.consumer, phase) not in SOCKET_GRANTS):
            self._fail('REQUEST_NOT_AUTHORIZED')
        self._audit(request, phase, 'METADATA_VALIDATED_NO_STORE_ACCESS')
        after_audit, current_phase = self._state()
        if (after_audit - now >= 5
                or (request.namespace, request.item, p.consumer, current_phase) not in SOCKET_GRANTS):
            self._fail('AUDIT_DELAY_OR_PHASE_SEALED')
        self.pending, self.pending_since = request, now
        return request

    def finish_inert_exchange(self, response: bytes, *, flags: tuple[str, ...] = ()) -> bytes:
        """Exercise actual reply validation/lifecycle with externally supplied inert test frames only.

        No transport, store or material producer calls this interface. Enabling a material handler
        requires a separate reviewed implementation and authority; precheck.issue_material stays disabled.
        """
        now, phase = self._state()
        if type(flags) is not tuple or any(type(flag) is not str for flag in flags) or set(flags) - {'MSG_EOR'}:
            self._fail('RESPONSE_FRAME_FLAGS_DENIED')
        request = self.pending
        if request is None or now - self.pending_since >= 5:
            self._fail('NO_PENDING_OR_EXCHANGE_TIMEOUT')
        if (request.namespace, request.item, self.principal.consumer, phase) not in SOCKET_GRANTS:
            self._fail('PHASE_GRANT_SEALED')
        try:
            value = parse_response(response, request)
        except ProtocolFailure as error:
            self._fail(str(error))
        self._audit(request, phase, 'INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE')
        after_audit, current_phase = self._state()
        if (after_audit - self.pending_since >= 5
                or (request.namespace, request.item, self.principal.consumer, current_phase) not in SOCKET_GRANTS):
            self._fail('AUDIT_DELAY_OR_PHASE_SEALED')
        self.next_sequence += 1
        self.pending, self.pending_since = None, None
        return value
