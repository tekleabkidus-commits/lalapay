"""Bounded secret-free registration records and read-only crash replay. No resource operations."""
from dataclasses import dataclass, fields
import hashlib
import json
from pathlib import PurePosixPath
import re

from cleanup_contract import FAMILIES
from precheck import CONTRACT_SHA256, OWNER_SHA256, FixtureExecutionDisabled

FORMAT = 'LPFXREG1'
SCOPE = 'REGISTRATION_METADATA_ONLY_NO_EFFECT_OR_RECOVERY_AUTHORITY'
MAX_RECORD = 8192
MAX_LOG = 16 * 1024 * 1024
MAX_RECORDS = 4096
ZERO = '0' * 64
PHASES = ('PRECHECK','AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE','INITDB','TLS_START','TLS_VERIFIED','PROVISION','TEST','TEARDOWN','CLEANUP_PENDING')
REASONS = ('ACQUISITION_FAILED_OR_UNCERTAIN','IDENTITY_UNRESOLVED','IDENTITY_CONFLICT',
           'ABSENCE_REPORTED_UNVERIFIED','AUDIT_OR_STORAGE_UNAVAILABLE','INTERRUPTED_RUN','RECONCILIATION_REQUIRED')


class RegistryFailure(RuntimeError):
    pass


def _hex(value, size):
    return type(value) is str and len(value) == size and all(c in '0123456789abcdef' for c in value)


def _integer(value, low=0, high=2**63-1):
    return type(value) is int and low <= value <= high


def _path(value):
    return (type(value) is str and 1 < len(value) <= 1024 and value.startswith('/')
            and all(32 < ord(c) < 127 for c in value) and '\\' not in value and ':' not in value
            and str(PurePosixPath(value)) == value and all(part not in ('','.', '..') for part in value.split('/')[1:]))


@dataclass(frozen=True)
class RunRegistration:
    run_id: str
    plane: str
    clock_epoch_id: str
    started_monotonic_ns: int
    deadline_monotonic_ns: int
    started_unix_ms: int
    expires_at_unix_ms: int
    public_profile_sha256: str
    approved_root: str


@dataclass(frozen=True)
class AcquisitionIntent:
    run_id: str
    resource_id: str
    family: str
    expected_owner_uid: int
    declared_path: str | None
    phase: str


@dataclass(frozen=True)
class IdentityObservation:
    run_id: str
    resource_id: str
    kind: str
    observed_owner_uid: int
    pid: int | None
    process_start_ticks: int | None
    device: int | None
    inode: int | None
    native_resource_id: str | None
    resolved_path_report: str | None
    phase: str


@dataclass(frozen=True)
class PendingObservation:
    run_id: str
    resource_id: str | None
    reason: str
    phase: str


def _typed_payload(value, cls):
    if type(value) is cls:
        # Preserve values for exact validation without invoking custom deepcopy.
        return {field.name:getattr(value,field.name) for field in fields(cls)}
    if (type(value) is not dict or any(type(key) is not str for key in value)
            or value.keys() != {f.name for f in fields(cls)}):
        raise RegistryFailure('REGISTRY_PAYLOAD_FIELDS_INVALID')
    return dict(value)


def validate_run(value):
    p = _typed_payload(value, RunRegistration)
    if (not _hex(p['run_id'],32) or type(p['plane']) is not str or p['plane'] not in ('local','ci')
            or not _hex(p['clock_epoch_id'],32) or not _hex(p['public_profile_sha256'],64) or not _path(p['approved_root'])
            or any(not _integer(p[k]) for k in ('started_monotonic_ns','deadline_monotonic_ns','started_unix_ms','expires_at_unix_ms'))
            or not 0 < p['deadline_monotonic_ns']-p['started_monotonic_ns'] <= 1_800_000_000_000
            or not 0 < p['expires_at_unix_ms']-p['started_unix_ms'] <= 1_800_000
            or abs((p['expires_at_unix_ms']-p['started_unix_ms'])*1_000_000
                   -(p['deadline_monotonic_ns']-p['started_monotonic_ns'])) > 1_000_000):
        raise RegistryFailure('REGISTRY_RUN_INVALID')
    return p


def validate_intent(value, run):
    p = _typed_payload(value, AcquisitionIntent)
    if (not _hex(p['run_id'],32) or p['run_id'] != run['run_id'] or not _hex(p['resource_id'],32)
            or type(p['family']) is not str or p['family'] not in FAMILIES or not _integer(p['expected_owner_uid'],0,2**32-1)
            or type(p['phase']) is not str or p['phase'] not in PHASES or p['phase'] == 'CLEANUP_PENDING'):
        raise RegistryFailure('REGISTRY_INTENT_INVALID')
    path = p['declared_path']
    base = run['approved_root']+'/'+run['run_id']
    if path is not None and (not _path(path) or path != base and not path.startswith(base+'/')):
        raise RegistryFailure('REGISTRY_DECLARED_PATH_INVALID')
    return p


def validate_identity(value, run, intent):
    p = _typed_payload(value, IdentityObservation)
    if (not _hex(p['run_id'],32) or p['run_id'] != run['run_id'] or not _hex(p['resource_id'],32) or p['resource_id'] != intent['resource_id']
            or type(p['kind']) is not str or p['kind'] not in ('PROCESS','FILESYSTEM','LOGICAL_RESOURCE')
            or not _integer(p['observed_owner_uid'],0,2**32-1) or type(p['phase']) is not str or p['phase'] not in PHASES):
        raise RegistryFailure('REGISTRY_OBSERVATION_INVALID')
    numbers = ('pid','process_start_ticks','device','inode')
    if any(p[k] is not None and not _integer(p[k],1) for k in numbers):
        raise RegistryFailure('REGISTRY_OBSERVATION_INVALID')
    rid, path = p['native_resource_id'], p['resolved_path_report']
    if rid is not None and (type(rid) is not str or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}',rid,re.ASCII)):
        raise RegistryFailure('REGISTRY_NATIVE_ID_INVALID')
    base = run['approved_root']+'/'+run['run_id']
    if path is not None and (not _path(path) or path != base and not path.startswith(base+'/')):
        raise RegistryFailure('REGISTRY_OBSERVED_PATH_INVALID')
    present = {k for k in numbers if p[k] is not None}
    if (p['kind'] == 'PROCESS' and (present != {'pid','process_start_ticks'} or rid is not None or path is not None)
            or p['kind'] == 'FILESYSTEM' and (present != {'device','inode'} or path is None or rid is not None)
            or p['kind'] == 'LOGICAL_RESOURCE' and (present or rid is None or path is not None)):
        raise RegistryFailure('REGISTRY_IDENTITY_SHAPE_INVALID')
    return p


def validate_pending(value, run, intents):
    p = _typed_payload(value, PendingObservation)
    if (not _hex(p['run_id'],32) or p['run_id'] != run['run_id']
            or p['resource_id'] is not None and (not _hex(p['resource_id'],32) or p['resource_id'] not in intents)
            or type(p['reason']) is not str or p['reason'] not in REASONS
            or type(p['phase']) is not str or p['phase'] not in PHASES):
        raise RegistryFailure('REGISTRY_PENDING_OBSERVATION_INVALID')
    return p


def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')


def _encode_record(registry_id, sequence, previous_sha256, kind, payload):
    if not _hex(registry_id,32) or not _integer(sequence,1,MAX_RECORDS) or not _hex(previous_sha256,64):
        raise RegistryFailure('REGISTRY_RECORD_ID_INVALID')
    raw = canonical({'format':FORMAT,'registry_id':registry_id,'sequence':sequence,'previous_record_sha256':previous_sha256,
                     'kind':kind,'payload':payload}) + b'\n'
    if len(raw)>MAX_RECORD:
        raise RegistryFailure('REGISTRY_RECORD_TOO_LARGE')
    return raw


def _pairs(pairs):
    data = {}
    for key, value in pairs:
        if key in data: raise RegistryFailure('REGISTRY_DUPLICATE_FIELD')
        data[key] = value
    return data


class _ReplayModel:
    def __init__(self):
        self.run = None; self.intents = {}; self.observations = {}; self.conflicts = set(); self.pending_notes = 0

    def accept(self, kind, value, sequence):
        if type(kind) is not str: raise RegistryFailure('REGISTRY_KIND_INVALID')
        if sequence == 1:
            expected = {'scope':SCOPE,'contract_sha256':CONTRACT_SHA256,'owner_sha256':OWNER_SHA256}
            if (type(value) is not dict or any(type(key) is not str for key in value) or value.keys()!=expected.keys()
                    or any(type(value[k]) is not str or value[k]!=v for k,v in expected.items()) or kind!='registry.header'):
                raise RegistryFailure('REGISTRY_HEADER_INVALID')
            return dict(value)
        if kind == 'run.intent':
            if self.run is not None: raise RegistryFailure('REGISTRY_RUN_REUSE_OR_PENDING')
            self.run = validate_run(value); return self.run
        if self.run is None: raise RegistryFailure('REGISTRY_RUN_INTENT_REQUIRED')
        if kind == 'resource.intent':
            p = validate_intent(value,self.run)
            if p['resource_id'] in self.intents or len(self.intents)>=256: raise RegistryFailure('REGISTRY_RESOURCE_REUSE_OR_BOUND')
            self.intents[p['resource_id']] = p; return p
        if kind == 'identity.observation':
            # Validate every key before even looking up resource_id: dict lookup
            # can invoke a foreign key's custom equality, too.
            value = _typed_payload(value,IdentityObservation)
            rid = value['resource_id']
            if not _hex(rid,32) or rid not in self.intents: raise RegistryFailure('REGISTRY_INTENT_REQUIRED')
            p = validate_identity(value,self.run,self.intents[rid]); previous = self.observations.setdefault(rid,[])
            if len(previous)>=8: raise RegistryFailure('REGISTRY_OBSERVATION_BOUND')
            if (p['observed_owner_uid']!=self.intents[rid]['expected_owner_uid']
                    or p['resolved_path_report'] is not None and p['resolved_path_report']!=self.intents[rid]['declared_path']
                    or previous and any(p[k]!=previous[0][k] for k in p if k!='phase')): self.conflicts.add(rid)
            previous.append(p); return p
        if kind == 'pending.observation':
            p = validate_pending(value,self.run,self.intents); self.pending_notes += 1; return p
        raise RegistryFailure('REGISTRY_KIND_INVALID')


@dataclass(frozen=True)
class SafeRecord:
    sequence: int
    kind: str
    payload_json: bytes
    public_record_sha256: str


@dataclass(frozen=True)
class RegistryReplay:
    registry_id: str
    disposition: str
    safe_records: tuple
    seen_run_ids: tuple
    registered_resource_ids: tuple
    supplied_identity_conflicts: tuple
    original_run_json: bytes | None
    fault_record: int | None
    total_bytes: int
    pending_ownership: bool = True
    recovery_authority: str = 'NONE_READ_ONLY_PENDING'
    effect_authority: str = 'NONE'
    tail_completeness: str = 'NOT_PROVEN_WITHOUT_INDEPENDENT_EXPECTED_TIP'


def replay_records(raw, registry_id):
    if type(raw) is not bytes or not _hex(registry_id,32): raise RegistryFailure('REGISTRY_REPLAY_INPUT_INVALID')
    model = _ReplayModel(); records = []; previous = ZERO; fault = None
    if len(raw)>MAX_LOG:
        return RegistryReplay(registry_id,'DAMAGED_OR_UNCERTAIN_PENDING',(),(),(),(),None,1,len(raw))
    lines = raw.splitlines(keepends=True)
    if not lines: fault = 1
    for sequence, line in enumerate(lines,1):
        try:
            if sequence>MAX_RECORDS or len(line)>MAX_RECORD or not line.endswith(b'\n'): raise RegistryFailure('REGISTRY_RECORD_BOUND_OR_TRUNCATED')
            envelope = json.loads(line,object_pairs_hook=_pairs,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('constant')))
            keys = {'format','registry_id','sequence','previous_record_sha256','kind','payload'}
            if (type(envelope) is not dict or envelope.keys()!=keys or type(envelope['format']) is not str or envelope['format']!=FORMAT
                    or not _hex(envelope['registry_id'],32) or envelope['registry_id']!=registry_id
                    or not _integer(envelope['sequence'],1,MAX_RECORDS) or envelope['sequence']!=sequence
                    or not _hex(envelope['previous_record_sha256'],64) or envelope['previous_record_sha256']!=previous):
                raise RegistryFailure('REGISTRY_CHAIN_OR_FIELDS_INVALID')
            # Validate on a copy: a bad record must not mutate the retained prefix.
            import copy
            trial = copy.deepcopy(model)
            payload = trial.accept(envelope['kind'],envelope['payload'],sequence)
            expected = _encode_record(registry_id,sequence,previous,envelope['kind'],payload)
            if expected!=line: raise RegistryFailure('REGISTRY_NONCANONICAL_RECORD')
            previous = hashlib.sha256(expected).hexdigest(); model = trial
            records.append(SafeRecord(sequence,envelope['kind'],canonical(payload),previous))
        except Exception:
            fault = sequence; break
    return RegistryReplay(registry_id,'DAMAGED_OR_UNCERTAIN_PENDING' if fault else 'VALID_PREFIX_PENDING_UNVERIFIED',tuple(records),
        (model.run['run_id'],) if model.run else (),tuple(model.intents),tuple(sorted(model.conflicts)),
        canonical(model.run) if model.run else None,fault,len(raw))


def execute_registered_effect(*args, **kwargs):
    raise FixtureExecutionDisabled('Registration and supplied observations grant no effect, deletion, resume or runtime authority.')
