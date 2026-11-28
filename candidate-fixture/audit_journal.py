"""Metadata journal implementation; no fixture/secret generation or automatic activation."""
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import re
import stat
import threading
from typing import Protocol
from protocol import SOCKET_GRANTS

RUN = re.compile(r'[0-9a-f]{32}\Z', re.ASCII)
SHA = re.compile(r'[0-9a-f]{64}\Z', re.ASCII)
REF = re.compile(r'secret://(local|ci)/([a-z][a-z-]*)/([0-9a-f]{32})/([a-z][a-z_-]*)\Z', re.ASCII)
SAFE_ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,63}\Z', re.ASCII)
UIDS = {'db.provision': 1103, 'db.migrate': 1104, 'db.runtime': 1105, 'db.readonly': 1106}
OUTCOMES = {'METADATA_VALIDATED_NO_STORE_ACCESS', 'INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE'}
EVENT_FIELDS = {'run_id', 'consumer', 'pid', 'uid', 'phase', 'reference', 'sequence', 'correlation_id',
                'class', 'observed_monotonic', 'operation', 'outcome'}


class AuditFailure(RuntimeError):
    pass


def _finite(value):
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except (OverflowError, ValueError, TypeError):
        return False


class AppendBackend(Protocol):
    def append_and_fsync(self, line: bytes) -> None:
        """Return only after the entire append and fsync; failure may leave an uncertain suffix."""
        ...


class UnavailableAppend:
    def append_and_fsync(self, line: bytes) -> None:
        raise AuditFailure('AUDIT_BACKEND_UNAVAILABLE')


class PosixAppendFile:
    """Unused POSIX backend for later qualified Linux tests; no Windows permission equivalence."""
    def __init__(self, directory: Path, run_id: str, owner_uid: int = 1100):
        self._fd = None
        self._directory_fd = None
        self._expected_size = 0
        self._failed = False
        if os.name != 'posix' or not all(hasattr(os, key) for key in ('O_NOFOLLOW', 'O_DIRECTORY', 'getuid')):
            raise AuditFailure('POSIX_AUDIT_BACKEND_UNAVAILABLE')
        if type(run_id) is not str or not RUN.fullmatch(run_id) or owner_uid != 1100 or os.getuid() != owner_uid:
            raise AuditFailure('AUDIT_OWNER_OR_RUN_INVALID')
        try:
            supplied = Path(directory).absolute()
            resolved = supplied.resolve(strict=True)
            if supplied != resolved:
                raise AuditFailure('AUDIT_DIRECTORY_ALIAS_FORBIDDEN')
            self._directory_fd = os.open(resolved, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            parent = os.fstat(self._directory_fd)
            if not stat.S_ISDIR(parent.st_mode) or parent.st_uid != owner_uid or stat.S_IMODE(parent.st_mode) != 0o700:
                raise AuditFailure('AUDIT_DIRECTORY_IDENTITY_INVALID')
            self._fd = os.open('audit-' + run_id + '.jsonl', os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_APPEND | os.O_NOFOLLOW,
                               0o600, dir_fd=self._directory_fd)
            item = os.fstat(self._fd)
            if not stat.S_ISREG(item.st_mode) or item.st_uid != owner_uid or item.st_nlink != 1 or stat.S_IMODE(item.st_mode) != 0o600:
                raise AuditFailure('AUDIT_FILE_IDENTITY_INVALID')
            self._identity = (item.st_dev, item.st_ino, item.st_uid)
            os.fsync(self._fd)
            os.fsync(self._directory_fd)
        except Exception:
            try:
                self.close()
            except AuditFailure:
                pass
            # Any created file remains as failed/uncertain evidence. Never delete or truncate it.
            raise AuditFailure('AUDIT_CREATE_OR_SYNC_FAILED') from None

    def _check_file(self):
        item = os.fstat(self._fd)
        if ((item.st_dev, item.st_ino, item.st_uid) != self._identity or item.st_nlink != 1
                or stat.S_IMODE(item.st_mode) != 0o600 or item.st_size != self._expected_size):
            raise AuditFailure('AUDIT_FILE_CHANGED')

    def append_and_fsync(self, line: bytes):
        if self._failed or self._fd is None:
            raise AuditFailure('AUDIT_BACKEND_DISABLED')
        try:
            self._check_file()
            position = 0
            while position < len(line):
                written = os.write(self._fd, line[position:])
                if written <= 0:
                    raise AuditFailure('AUDIT_SHORT_WRITE')
                position += written
            os.fsync(self._fd)
            self._expected_size += len(line)
            self._check_file()
        except Exception:
            self._failed = True
            raise AuditFailure('AUDIT_APPEND_OR_SYNC_FAILED') from None

    def close(self):
        self._failed = True
        failed = False
        for attribute in ('_fd', '_directory_fd'):
            descriptor = getattr(self, attribute, None)
            if descriptor is not None:
                try:
                    os.close(descriptor)
                except OSError:
                    failed = True
                finally:
                    setattr(self, attribute, None)
        if failed:
            raise AuditFailure('AUDIT_CLOSE_UNCERTAIN')


class AuditJournal:
    """Serialized safe metadata/sequence engine. It authorizes no secret operation."""
    def __init__(self, *, plane: str, run_id: str, contract_sha256: str, clock, utc_clock=None,
                 backend: AppendBackend | None = None, on_failure=None):
        if plane not in ('local','ci') or type(run_id) is not str or not RUN.fullmatch(run_id) or type(contract_sha256) is not str or not SHA.fullmatch(contract_sha256):
            raise AuditFailure('AUDIT_BINDING_INVALID')
        self.plane, self.run_id, self.contract_sha256 = plane, run_id, contract_sha256
        self.clock = clock
        self.utc_clock = utc_clock or (lambda: datetime.now(timezone.utc))
        self.backend = backend or UnavailableAppend()
        self.on_failure = on_failure or (lambda reason: None)
        self._lock = threading.Lock()
        self._sequence = 0
        self._last_time = None
        self._disabled = False

    def _event(self, event):
        if type(event) is not dict:
            raise AuditFailure('AUDIT_EVENT_INVALID')
        copied = dict(event)
        if copied.keys() != EVENT_FIELDS:
            raise AuditFailure('AUDIT_EVENT_FIELDS_INVALID')
        reference = REF.fullmatch(copied['reference']) if type(copied['reference']) is str else None
        if (copied['run_id'] != self.run_id or not reference or reference.group(3) != self.run_id or reference.group(1) != self.plane
                or type(copied['consumer']) is not str or copied['consumer'] not in UIDS
                or type(copied['uid']) is not int or copied['uid'] != UIDS[copied['consumer']]
                or type(copied['pid']) is not int or copied['pid'] <= 0
                or copied['class'] != 'postgresql-connection-credential' or copied['operation'] != 'read'
                or type(copied['phase']) is not str or copied['phase'] not in ('PROVISION', 'TEST', 'TEARDOWN')
                or (reference.group(2), reference.group(4), copied['consumer'], copied['phase']) not in SOCKET_GRANTS
                or type(copied['sequence']) is not int or not 1 <= copied['sequence'] <= 64
                or type(copied['correlation_id']) is not str or not SAFE_ID.fullmatch(copied['correlation_id'])
                or type(copied['outcome']) is not str or copied['outcome'] not in OUTCOMES
                or not _finite(copied['observed_monotonic'])):
            raise AuditFailure('AUDIT_EVENT_VALUE_INVALID')
        return copied

    def append_and_sync(self, event):
        with self._lock:
            if self._disabled:
                raise AuditFailure('AUDIT_JOURNAL_DISABLED')
            try:
                event = self._event(event)
                now, utc = self.clock(), self.utc_clock()
                if (not _finite(now) or (self._last_time is not None and now < self._last_time)
                        or now < event['observed_monotonic'] or type(utc) is not datetime
                        or utc.tzinfo is None or utc.utcoffset().total_seconds() != 0):
                    raise AuditFailure('AUDIT_CLOCK_INVALID')
                next_sequence = self._sequence + 1
                if next_sequence >= 2**64:
                    raise AuditFailure('AUDIT_SEQUENCE_EXHAUSTED')
                envelope = {'schema_version': 1, 'plane': self.plane, 'run_id': self.run_id, 'contract_sha256': self.contract_sha256,
                            'audit_sequence': next_sequence, 'utc': utc.isoformat(), 'monotonic': now,
                            'scope': 'INERT_METADATA_NO_MATERIAL_ISSUANCE', 'event': event}
                line = (json.dumps(envelope, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')
                if len(line) > 4096:
                    raise AuditFailure('AUDIT_RECORD_TOO_LARGE')
                self.backend.append_and_fsync(line)
                self._sequence, self._last_time = next_sequence, now
                return
            except Exception:
                # Publish terminal state under the lock, then notify outside it.
                # Callback reentry must receive DISABLED without retry or deadlock.
                self._disabled = True
        try:
            self.on_failure('AUDIT_JOURNAL_FAILED_OR_UNCERTAIN')
        except Exception:
            pass
        raise AuditFailure('AUDIT_JOURNAL_FAILED_OR_UNCERTAIN') from None

    def __reduce__(self):
        raise TypeError('Audit journal state cannot be copied or serialized.')
