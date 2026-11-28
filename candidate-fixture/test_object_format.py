import base64
from concurrent.futures import ThreadPoolExecutor
import copy
import dataclasses
import json
from pathlib import Path
import pickle
import struct
import unittest

from object_format import (CLASSES, ExpectedBinding, NonceReservation, NonceReservations, ObjectFormatFailure,
                           UnavailableRootCrypto, associated_data, parse_record)
from precheck import FixtureExecutionDisabled

RUN = 'a' * 32
INERT_CIPHERTEXT = b'INERT-FRAME-NOT-ENCRYPTED-MATERIAL'
INERT_TAG = b'not-a-real-tag!!'


def binding(namespace='database-app-rw', item='password', plane='ci'):
    return ExpectedBinding(plane, namespace, item, RUN, CLASSES[(namespace, item)], 1800000, '0' * 64)


def record(expected=None, counter=1, **updates):
    expected = expected or binding()
    value = {'format': 'LPFXENC1', 'reference': expected.reference, 'class': expected.class_id,
             'run_id': expected.run_id, 'object_version': 1, 'expires_at_unix_ms': expected.expires_at_unix_ms,
             'contract_sha256': expected.contract_sha256, 'nonce_b64': base64.b64encode(counter.to_bytes(12, 'big')).decode(),
             'ciphertext_b64': base64.b64encode(INERT_CIPHERTEXT).decode(), 'tag_b64': base64.b64encode(INERT_TAG).decode()}
    value.update(updates)
    return json.dumps(value, separators=(',', ':')).encode()


class ObjectFormatTests(unittest.TestCase):
    def parse(self, raw, expected=None, counter=1, now=100):
        return parse_record(raw, expected=expected or binding(), reservation=NonceReservation(counter), now_unix_ms=now)

    def test_all_nine_class_bindings_both_planes_without_authentication_claim(self):
        for plane in ['local', 'ci']:
            for namespace, item in CLASSES:
                expected = binding(namespace, item, plane)
                value = self.parse(record(expected), expected)
                self.assertEqual(INERT_CIPHERTEXT, value.ciphertext)
                self.assertIn('not authenticated', repr(value))
                self.assertNotIn(INERT_CIPHERTEXT.decode(), repr(value))

    def test_binary_aad_matches_exact_field_order_and_lengths(self):
        expected = binding()
        data = associated_data(expected)
        self.assertEqual(b'LPFXENC1', data[:8])
        reference_length = struct.unpack_from('>I', data, 8)[0]
        self.assertEqual(expected.reference.encode(), data[12:12 + reference_length])
        offset = 12 + reference_length
        class_length = struct.unpack_from('>I', data, offset)[0]
        self.assertEqual(expected.class_id.encode(), data[offset + 4:offset + 4 + class_length])
        offset += 4 + class_length
        self.assertEqual(RUN.encode(), data[offset:offset + 32])
        self.assertEqual((1, 1800000), struct.unpack_from('>QQ', data, offset + 32))
        self.assertEqual(bytes(32), data[offset + 48:])
        self.assertEqual(offset + 80, len(data))

    def test_aad_changes_when_each_sealed_binding_changes(self):
        expected = binding()
        for changed in [binding(plane='local'), binding('database-app-ro'),
                        dataclasses.replace(expected, run_id='b' * 32),
                        dataclasses.replace(expected, expires_at_unix_ms=1800001),
                        dataclasses.replace(expected, contract_sha256='1' * 64)]:
            self.assertNotEqual(associated_data(expected), associated_data(changed))

    def test_root_unknown_class_and_unbounded_or_wrong_expected_fields_deny(self):
        for changes in [dict(namespace='fixture-store-root', item='encryption-key', class_id='fixture-store-root-encryption-key'),
                        dict(namespace='unknown', class_id=None), dict(class_id='other'), dict(object_version=True),
                        dict(object_version=2), dict(expires_at_unix_ms=True), dict(expires_at_unix_ms=2**64),
                        dict(expires_at_unix_ms=0), dict(contract_sha256='X' * 64), dict(run_id='A' * 32), dict(plane='production')]:
            with self.subTest(changes=changes), self.assertRaises(ObjectFormatFailure):
                associated_data(dataclasses.replace(binding(), **changes))

    def test_record_binding_tamper_rejects_against_expected_not_relabelled_record(self):
        for key, value in [('format', 'OTHER'), ('reference', binding('database-app-ro').reference),
                           ('class', 'postgresql-fixture-tls-server-key'), ('run_id', 'b' * 32),
                           ('object_version', True), ('object_version', 2), ('expires_at_unix_ms', 1800001),
                           ('contract_sha256', 'f' * 64)]:
            with self.subTest(key=key), self.assertRaises(ObjectFormatFailure):
                self.parse(record(**{key: value}))

    def test_duplicate_unknown_bad_json_and_packet_bounds(self):
        for raw in [record()[:-1] + b',"format":"LPFXENC1"}', record(extra=True), b'[]', b'null', b'{}{}',
                    b'\xff', b'', record(object_version=float('nan')), record() + b' ' * 16384]:
            with self.subTest(raw=raw[:30]), self.assertRaises(ObjectFormatFailure):
                self.parse(raw)
        raw = record()
        self.parse(raw + b' ' * (16384 - len(raw)))

    def test_base64_lengths_and_canonical_padding(self):
        for field, invalid in [('nonce_b64', b'x' * 11), ('nonce_b64', b'x' * 13),
                               ('tag_b64', b'x' * 15), ('tag_b64', b'x' * 17),
                               ('ciphertext_b64', b''), ('ciphertext_b64', b'x' * 8193)]:
            with self.subTest(field=field, length=len(invalid)), self.assertRaises(ObjectFormatFailure):
                self.parse(record(**{field: base64.b64encode(invalid).decode()}))
        for field in ['nonce_b64', 'ciphertext_b64', 'tag_b64']:
            for value in ['QQ===', 'QQ==\n', 'é', None, []]:
                with self.subTest(field=field, value=value), self.assertRaises(ObjectFormatFailure):
                    self.parse(record(**{field: value}))
        self.assertEqual(8192, len(self.parse(record(ciphertext_b64=base64.b64encode(b'x' * 8192).decode())).ciphertext))

    def test_reserved_nonce_identity_is_checked(self):
        self.parse(record(counter=32), counter=32)
        with self.assertRaises(ObjectFormatFailure):
            self.parse(record(counter=2), counter=1)
        for value in [0, 33, True, 1.0]:
            with self.subTest(value=value), self.assertRaises(ObjectFormatFailure):
                self.parse(record(), counter=value)

    def test_expired_or_invalid_clock_rejects(self):
        for now in [1800000, 1800001, -1, True, 100.0]:
            with self.subTest(now=now), self.assertRaises(ObjectFormatFailure):
                self.parse(record(), now=now)

    def test_real_threaded_reservations_are_unique_and_bounded(self):
        counter = NonceReservations()
        with ThreadPoolExecutor(max_workers=8) as workers:
            values = list(workers.map(lambda _: counter.reserve(), range(32)))
        self.assertEqual(list(range(1, 33)), sorted(value.counter for value in values))
        self.assertEqual(32, len({value.bytes() for value in values}))
        self.assertEqual((1).to_bytes(12, 'big'), min(value.bytes() for value in values))
        for _ in range(2):
            with self.assertRaises(ObjectFormatFailure):
                counter.reserve()

    def test_consumed_reservation_never_rolls_back_and_disable_is_terminal(self):
        counter = NonceReservations()
        self.assertEqual(1, counter.reserve().counter)
        # This is allocator-only testing, not a retry permission after an actual crypto error.
        self.assertEqual(2, counter.reserve().counter)
        counter.disable()
        with self.assertRaises(ObjectFormatFailure):
            counter.reserve()
        for serializer in [copy.copy, pickle.dumps]:
            with self.assertRaises(TypeError):
                serializer(counter)

    def test_structurally_valid_tag_is_not_an_authenticated_plaintext_result(self):
        value = self.parse(record(tag_b64=base64.b64encode(b'x' * 16).decode()))
        self.assertEqual(b'x' * 16, value.tag)
        with self.assertRaises(FixtureExecutionDisabled):
            UnavailableRootCrypto().decrypt_object(value, approved=True)
        self.assertFalse(hasattr(value, 'plaintext'))
        with self.assertRaises(TypeError):
            pickle.dumps(value)

    def test_all_root_crypto_operations_are_disabled(self):
        root = UnavailableRootCrypto()
        for operation in ['generate_root', 'encrypt_object', 'decrypt_object', 'destroy_root']:
            with self.subTest(operation=operation), self.assertRaises(FixtureExecutionDisabled):
                getattr(root, operation)(approved=True, phase='ROOT_READY')
        self.assertFalse(hasattr(root, 'get_key'))

    def test_object_inventory_equals_reviewed_r3_projection(self):
        c = json.loads((Path(__file__).resolve().parents[1] / 'candidate-documentation-3.0.0-r3/FIXTURE-CONTRACT.json').read_bytes())
        self.assertEqual({(r['namespace'], r['item']) for r in c['binding_tuples']}, set(CLASSES))
        names = c['encryption']['class_ids']
        for (namespace, item), class_id in CLASSES.items():
            key = 'server_key' if namespace == 'database-tls-server' else 'issuer_key' if namespace == 'database-tls-issuer' else 'passwords_and_verifiers'
            self.assertEqual(names[key], class_id)
        self.assertNotIn(names['internal_root'], CLASSES.values())


if __name__ == '__main__':
    unittest.main(verbosity=2)
