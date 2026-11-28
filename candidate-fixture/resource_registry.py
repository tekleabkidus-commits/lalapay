"""Serialized registration writer and storage interface; effects and default storage unavailable."""
from dataclasses import dataclass
import copy
import hashlib
import threading
from typing import Protocol

from registry_records import (AcquisitionIntent, IdentityObservation, MAX_LOG, MAX_RECORDS, OWNER_SHA256,
    PendingObservation, RegistryFailure, RunRegistration, SCOPE, ZERO, _ReplayModel, _encode_record, _hex,
    replay_records)
from precheck import CONTRACT_SHA256, FixtureExecutionDisabled


class RegistrySession(Protocol):
    """Exclusive storage lease. Implementations must retain uncertain bytes, never truncate/replace."""
    registry_id: str
    created_new: bool
    def read_bounded(self, maximum: int) -> bytes: ...
    def append_and_sync(self, line: bytes, *, expected_size: int) -> None: ...
    def close(self) -> None: ...


class RegistryStorage(Protocol):
    def open_new(self, registry_id: str) -> RegistrySession: ...
    def open_existing(self, registry_id: str) -> RegistrySession: ...


class UnavailableRegistryStorage:
    def open_new(self, registry_id):
        raise RegistryFailure('REGISTRY_STORAGE_UNAVAILABLE')
    def open_existing(self, registry_id):
        raise RegistryFailure('REGISTRY_STORAGE_UNAVAILABLE')


@dataclass(frozen=True)
class RegistrationReceipt:
    registry_id: str
    sequence: int
    public_record_sha256: str
    kind: str
    scope: str = SCOPE
    effect_authority: str = 'NONE'
    resource_existence: str = 'NOT_VERIFIED'


def _session_shape(session, registry_id, created):
    if (type(session.registry_id) is not str or session.registry_id != registry_id
            or type(session.created_new) is not bool or session.created_new is not created
            or any(not callable(getattr(session,name,None)) for name in ('read_bounded','append_and_sync','close'))):
        raise RegistryFailure('REGISTRY_SESSION_BINDING_INVALID')


class RegistrationWriter:
    """A fresh metadata registry can record one pending run; no effect callback exists.

    Closing releases storage ownership, not the recorded pending run. Existing
    registries have read-only replay here; no writer-resume or recovery-append API.
    """
    def __init__(self, registry_id, *, storage=None):
        self._session = None
        self._lock, self._busy = threading.RLock(), False
        self._disabled, self._closed = False, False
        self._registry_id = registry_id
        self._model = _ReplayModel()
        self._sequence, self._size, self._previous = 0, 0, ZERO
        self._receipts = []
        if not _hex(registry_id,32): raise RegistryFailure('REGISTRY_ID_INVALID')
        provider = storage if storage is not None else UnavailableRegistryStorage()
        try:
            self._busy = True
            self._session = provider.open_new(registry_id)
            _session_shape(self._session,registry_id,True)
            raw = self._session.read_bounded(MAX_LOG)
            if type(raw) is not bytes or raw != b'': raise RegistryFailure('NEW_REGISTRY_NOT_EMPTY')
            self._busy = False
            self._append('registry.header',{'scope':SCOPE,'contract_sha256':CONTRACT_SHA256,'owner_sha256':OWNER_SHA256})
        except Exception:
            self._busy = False
            self._disable_and_close()
            raise RegistryFailure('REGISTRY_CREATE_FAILED_OR_UNCERTAIN') from None

    @property
    def disabled(self):
        with self._lock: return self._disabled

    @property
    def receipts(self):
        with self._lock: return tuple(self._receipts)

    def _disable_and_close(self):
        self._disabled = True
        if self._session is not None and not self._closed:
            self._closed = True
            try: self._session.close()
            except Exception: pass

    def _append(self, kind, payload):
        with self._lock:
            if self._disabled or self._closed: raise RegistryFailure('REGISTRY_WRITER_DISABLED')
            if self._busy:
                # Make swallowed storage callback reentry visible to the outer call.
                self._disabled = True
                raise RegistryFailure('REGISTRY_WRITER_REENTRY_DENIED')
            self._busy = True
            try:
                sequence = self._sequence + 1
                if sequence > MAX_RECORDS: raise RegistryFailure('REGISTRY_RECORD_COUNT_EXHAUSTED')
                trial = copy.deepcopy(self._model)
                value = trial.accept(kind,payload,sequence)
                line = _encode_record(self._registry_id,sequence,self._previous,kind,value)
                if self._size + len(line) > MAX_LOG: raise RegistryFailure('REGISTRY_STORAGE_BOUND')
                # Reserve before external storage: a retained/uncertain attempt
                # cannot be assigned again, even when no success receipt returns.
                self._sequence = sequence
                self._session.append_and_sync(line,expected_size=self._size)
                if self._disabled: raise RegistryFailure('REGISTRY_CALLBACK_FAILURE')
                self._previous = hashlib.sha256(line).hexdigest()
                self._size += len(line); self._model = trial
                receipt = RegistrationReceipt(self._registry_id,sequence,self._previous,kind)
                self._receipts.append(receipt)
                return receipt
            except Exception:
                self._disable_and_close()
                raise RegistryFailure('REGISTRY_WRITE_FAILED_OR_UNCERTAIN') from None
            finally:
                self._busy = False

    def register_run(self, run):
        return self._append('run.intent',run)

    def acquisition_intent(self, intent):
        return self._append('resource.intent',intent)

    def observe_identity(self, observation):
        return self._append('identity.observation',observation)

    def record_pending(self, observation):
        return self._append('pending.observation',observation)

    def close(self):
        with self._lock:
            if self._busy:
                self._disabled = True
                raise RegistryFailure('REGISTRY_WRITER_REENTRY_DENIED')
            if self._closed: return
            self._disabled, self._closed = True, True
            try:
                if self._session is not None: self._session.close()
            except Exception:
                raise RegistryFailure('REGISTRY_CLOSE_UNCERTAIN') from None

    def execute_effect(self,*args,**kwargs):
        raise FixtureExecutionDisabled('Registration receipts authorize no acquisition, deletion, resume or operational run.')

    def __reduce__(self):
        raise TypeError('Registration writers and exclusive sessions cannot be copied or serialized.')


def inspect_existing_registry(registry_id, *, storage=None):
    if not _hex(registry_id,32): raise RegistryFailure('REGISTRY_ID_INVALID')
    provider = storage if storage is not None else UnavailableRegistryStorage()
    session = None
    try:
        session = provider.open_existing(registry_id)
        _session_shape(session,registry_id,False)
        raw = session.read_bounded(MAX_LOG)
        result = replay_records(raw,registry_id)
        session.close(); session = None
        return result
    except Exception:
        raise RegistryFailure('REGISTRY_INSPECTION_UNAVAILABLE_OR_UNCERTAIN') from None
    finally:
        if session is not None:
            try: session.close()
            except Exception: pass
