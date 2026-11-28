"""Exact unverified object framing/AAD and nonce reservations; no cryptographic implementation."""
from dataclasses import dataclass
import base64
import binascii
import json
import re
import threading
from typing import Protocol

from precheck import FixtureExecutionDisabled

MAGIC = b'LPFXENC1'
FORMAT_FIELDS = {'format', 'reference', 'class', 'run_id', 'object_version', 'expires_at_unix_ms',
                 'contract_sha256', 'nonce_b64', 'ciphertext_b64', 'tag_b64'}
HEX32 = re.compile(r'[0-9a-f]{32}\Z', re.ASCII)
HEX64 = re.compile(r'[0-9a-f]{64}\Z', re.ASCII)
CLASSES = {
    ('database-app-rw', 'password'): 'postgresql-connection-credential',
    ('database-app-migrate', 'password'): 'postgresql-connection-credential',
    ('database-app-ro', 'password'): 'postgresql-connection-credential',
    ('database-bootstrap', 'password'): 'postgresql-connection-credential',
    ('database-role-verifier', 'app_rw'): 'postgresql-connection-credential',
    ('database-role-verifier', 'app_migrate'): 'postgresql-connection-credential',
    ('database-role-verifier', 'app_ro'): 'postgresql-connection-credential',
    ('database-tls-server', 'private-key'): 'postgresql-fixture-tls-server-key',
    ('database-tls-issuer', 'private-key'): 'postgresql-fixture-tls-issuer-key',
}


class ObjectFormatFailure(RuntimeError):
    """Only fixed safe error codes are emitted."""


@dataclass(frozen=True)
class ExpectedBinding:
    """Must come from the future sealed run/registry, never from supplied record metadata."""
    plane: str
    namespace: str
    item: str
    run_id: str
    class_id: str
    expires_at_unix_ms: int
    contract_sha256: str
    object_version: int = 1

    def validate(self):
        if (self.plane not in ('local', 'ci') or type(self.namespace) is not str or type(self.item) is not str
                or type(self.class_id) is not str or (self.namespace, self.item) not in CLASSES
                or CLASSES.get((self.namespace, self.item)) != self.class_id
                or type(self.run_id) is not str or not HEX32.fullmatch(self.run_id)
                or type(self.object_version) is not int or self.object_version != 1
                or type(self.expires_at_unix_ms) is not int or not 0 < self.expires_at_unix_ms < 2**64
                or type(self.contract_sha256) is not str or not HEX64.fullmatch(self.contract_sha256)):
            raise ObjectFormatFailure('INVALID_EXPECTED_BINDING')

    @property
    def reference(self):
        self.validate()
        return f'secret://{self.plane}/{self.namespace}/{self.run_id}/{self.item}'


def associated_data(expected: ExpectedBinding) -> bytes:
    if type(expected) is not ExpectedBinding:
        raise ObjectFormatFailure('INVALID_EXPECTED_BINDING')
    expected.validate()
    reference = expected.reference.encode('ascii')
    class_bytes = expected.class_id.encode('ascii')
    return (MAGIC + len(reference).to_bytes(4, 'big') + reference
            + len(class_bytes).to_bytes(4, 'big') + class_bytes + expected.run_id.encode('ascii')
            + expected.object_version.to_bytes(8, 'big') + expected.expires_at_unix_ms.to_bytes(8, 'big')
            + bytes.fromhex(expected.contract_sha256))


@dataclass(frozen=True)
class NonceReservation:
    counter: int

    def bytes(self):
        if type(self.counter) is not int or not 1 <= self.counter <= 32:
            raise ObjectFormatFailure('INVALID_NONCE_RESERVATION')
        return self.counter.to_bytes(12, 'big')


class NonceReservations:
    """Single-process serialized attempt counter. No root, key, crypto or persistence exists here."""
    def __init__(self):
        self._lock = threading.Lock()
        self._counter = 0
        self._disabled = False

    def reserve(self) -> NonceReservation:
        with self._lock:
            if self._disabled or self._counter >= 32:
                self._disabled = True
                raise ObjectFormatFailure('NONCE_BUDGET_DISABLED_OR_EXHAUSTED')
            self._counter += 1
            return NonceReservation(self._counter)

    def disable(self):
        with self._lock:
            self._disabled = True

    def __reduce__(self):
        raise TypeError('Nonce reservation state cannot be copied or serialized.')


def _pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('duplicate field')
        result[key] = value
    return result


def _constant(value):
    raise ValueError('invalid JSON constant')


def _binary(value, minimum, maximum):
    if type(value) is not str:
        raise ObjectFormatFailure('INVALID_BINARY_FIELD')
    try:
        encoded = value.encode('ascii')
        raw = base64.b64decode(encoded, validate=True)
    except (ValueError, UnicodeError, binascii.Error):
        raise ObjectFormatFailure('INVALID_BINARY_FIELD') from None
    if not minimum <= len(raw) <= maximum or base64.b64encode(raw) != encoded:
        raise ObjectFormatFailure('INVALID_BINARY_FIELD')
    return raw


@dataclass(frozen=True, repr=False)
class UnverifiedRecord:
    """Parsing is not authentication. This contains no decrypted value or verified-tag result."""
    expected: ExpectedBinding
    nonce: bytes
    ciphertext: bytes
    tag: bytes
    aad: bytes

    def __repr__(self):
        return '<UnverifiedRecord contents redacted; not authenticated>'

    def __reduce__(self):
        raise TypeError('Unverified record serialization is disabled.')


def parse_record(raw: bytes, *, expected: ExpectedBinding, reservation: NonceReservation,
                 now_unix_ms: int) -> UnverifiedRecord:
    if type(expected) is not ExpectedBinding or type(reservation) is not NonceReservation:
        raise ObjectFormatFailure('INVALID_SEALED_INPUT_TYPE')
    expected.validate()
    nonce = reservation.bytes()
    if type(now_unix_ms) is not int or not 0 <= now_unix_ms < expected.expires_at_unix_ms:
        raise ObjectFormatFailure('OBJECT_EXPIRED_OR_CLOCK_INVALID')
    if type(raw) is not bytes or not 0 < len(raw) <= 16384:
        raise ObjectFormatFailure('INVALID_RECORD_SIZE')
    try:
        value = json.loads(raw.decode('utf-8', errors='strict'), object_pairs_hook=_pairs, parse_constant=_constant)
    except (ValueError, UnicodeError, RecursionError):
        raise ObjectFormatFailure('INVALID_RECORD_JSON') from None
    if type(value) is not dict or value.keys() != FORMAT_FIELDS:
        raise ObjectFormatFailure('INVALID_RECORD_FIELDS')
    expected_fields = {'format': 'LPFXENC1', 'reference': expected.reference, 'class': expected.class_id,
                       'run_id': expected.run_id, 'object_version': expected.object_version,
                       'expires_at_unix_ms': expected.expires_at_unix_ms, 'contract_sha256': expected.contract_sha256}
    if any(type(value[k]) is not type(v) or value[k] != v for k, v in expected_fields.items()):
        raise ObjectFormatFailure('RECORD_BINDING_MISMATCH')
    actual_nonce = _binary(value['nonce_b64'], 12, 12)
    if actual_nonce != nonce:
        raise ObjectFormatFailure('RESERVED_NONCE_MISMATCH')
    ciphertext = _binary(value['ciphertext_b64'], 1, 8192)
    tag = _binary(value['tag_b64'], 16, 16)
    return UnverifiedRecord(expected, actual_nonce, ciphertext, tag, associated_data(expected))


class RootCrypto(Protocol):
    """Future custodian operations only; no root getter or raw-key API."""
    def generate_root(self) -> None: ...
    def encrypt_object(self, plaintext: bytes, nonce: bytes, aad: bytes) -> tuple[bytes, bytes]: ...
    def decrypt_object(self, record: UnverifiedRecord) -> bytes: ...
    def destroy_root(self) -> None: ...


class UnavailableRootCrypto:
    def generate_root(self, *args, **kwargs):
        raise FixtureExecutionDisabled('Root creation disabled; no qualified custodian or run authority.')

    def encrypt_object(self, *args, **kwargs):
        raise FixtureExecutionDisabled('Encryption disabled; no root or cryptographic implementation.')

    def decrypt_object(self, *args, **kwargs):
        raise FixtureExecutionDisabled('Decryption disabled; framing never establishes authenticated plaintext.')

    def destroy_root(self, *args, **kwargs):
        raise FixtureExecutionDisabled('No root exists; actual custodian destruction is not implemented.')
