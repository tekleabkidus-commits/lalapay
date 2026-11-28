import base64
import dataclasses
import json
from pathlib import Path
import unittest

from protocol import (Channel, MessageEvidence, Principal, ProtocolFailure, SOCKET_GRANTS,
                      parse_request, parse_response)
from precheck import FixtureExecutionDisabled, issue_material

RUN = 'a' * 32
INERT = b'INERT-PROTOCOL-FIXTURE-NOT-A-CREDENTIAL'


class InertAudit:
    """An executable test spy. No fsync or durable-audit guarantee."""
    def __init__(self):
        self.events = []
        self.fail = False

    def append_and_sync(self, event):
        if self.fail:
            raise RuntimeError('UNTRUSTED-SINK-EXCEPTION-SENTINEL')
        self.events.append(event)


def frame(seq=1, namespace='database-app-rw', item='password', plane='ci', **updates):
    value = dict(version=1, run_id=RUN, request_seq=seq,
                 reference=f'secret://{plane}/{namespace}/{RUN}/{item}', operation='read', correlation_id='test-01')
    value.update(updates)
    return json.dumps(value, separators=(',', ':')).encode()


def reply(request, **updates):
    value = dict(version=1, run_id=request.run_id, request_seq=request.sequence, reference=request.reference,
                 correlation_id=request.correlation_id, outcome='OK', value=base64.b64encode(INERT).decode())
    value.update(updates)
    return json.dumps(value, separators=(',', ':')).encode()


class ProtocolTests(unittest.TestCase):
    def channel(self, consumer='db.runtime', uid=1105, phase='TEST', plane='ci', audit=True):
        self.now = 100.0
        self.phase = phase
        self.audit = InertAudit()
        self.failures = []
        principal = Principal(consumer, 4105, uid, uid, 42, 'f' * 64)
        self.peer = MessageEvidence(principal.pid, uid, uid, 42, 'f' * 64, live_pidfd=True,
                                    fixed_real_effective_saved_ids=True, no_capabilities_or_elevation=True,
                                    custody_profile_verified=True)
        return Channel(plane=plane, run_id=RUN, principal=principal, started=100.0, deadline=1900.0,
                       clock=lambda: self.now, phase=lambda: self.phase,
                       audit=self.audit if audit else None, on_failure=self.failures.append)

    def test_actual_request_and_response_bytes(self):
        request = parse_request(frame())
        self.assertEqual(INERT, parse_response(reply(request), request))

    def test_duplicate_unknown_nonobject_nonjson_and_bad_utf8_reject(self):
        for raw in [frame()[:-1] + b',"version":1}', frame(extra=True), b'[]', b'null', b'{}{}', b'\xff',
                    frame(version=float('nan')), b'[[[[', b'']:
            with self.subTest(raw=raw[:30]), self.assertRaises(ProtocolFailure):
                parse_request(raw)

    def test_exact_scalar_types_and_correlation_and_operation(self):
        for changes in [dict(version=True), dict(request_seq=True), dict(request_seq=0), dict(request_seq=65),
                        dict(request_seq=1.0), dict(run_id='A' * 32), dict(correlation_id='../unsafe'),
                        dict(correlation_id='x' * 65), dict(correlation_id='\n'), dict(operation='write'),
                        dict(operation={'read': True}), dict(reference=None)]:
            with self.subTest(changes=changes), self.assertRaises(ProtocolFailure):
                parse_request(frame(**changes))

    def test_reference_shape_plane_and_run_mismatch(self):
        for reference in [f'secret://ci/database-app-rw/{RUN}/%70assword', f'secret://ci@host/database-app-rw/{RUN}/password',
                          f'secret://ci/database-app-rw/{RUN}/password?x=1', f'secret://ci/database-app-rw/{RUN}/../password',
                          f'secret://production/database-app-rw/{RUN}/password', f'secret://ci/database-app-rw/{"b"*32}/password']:
            with self.subTest(reference=reference), self.assertRaises(ProtocolFailure):
                parse_request(frame(reference=reference))

    def test_request_packet_bounds(self):
        raw = frame()
        self.assertEqual(1, parse_request(raw + b' ' * (4096 - len(raw))).sequence)
        with self.assertRaises(ProtocolFailure):
            parse_request(raw + b' ' * (4097 - len(raw)))

    def test_response_bounds_types_matching_and_canonical_base64(self):
        request = parse_request(frame())
        for changes in [dict(version=True), dict(request_seq=True), dict(request_seq=2), dict(run_id='b' * 32),
                        dict(reference='wrong'), dict(correlation_id='other'), dict(extra=0),
                        dict(value=''), dict(value='QQ==='), dict(value='QQ==\n'), dict(value='é'),
                        dict(value=base64.b64encode(b'x' * 8193).decode())]:
            with self.subTest(changes=changes), self.assertRaises(ProtocolFailure):
                parse_response(reply(request, **changes), request)
        self.assertEqual(b'x' * 8192, parse_response(reply(request, value=base64.b64encode(b'x' * 8192).decode()), request))
        with self.assertRaises(ProtocolFailure):
            parse_response(reply(request) + b' ' * 16384, request)

    def test_complete_four_reads_and_sealed_teardown_grant_both_planes(self):
        for plane in ['local', 'ci']:
            c = self.channel('db.provision', 1103, 'PROVISION', plane)
            for seq, (namespace, item) in enumerate([('database-bootstrap', 'password'), ('database-role-verifier', 'app_rw'),
                                                   ('database-role-verifier', 'app_migrate'), ('database-role-verifier', 'app_ro')], 1):
                request = c.begin(frame(seq, namespace, item, plane), self.peer)
                self.assertEqual(INERT, c.finish_inert_exchange(reply(request)))
            self.phase = 'TEARDOWN'
            request = c.begin(frame(5, 'database-bootstrap', 'password', plane), self.peer)
            c.finish_inert_exchange(reply(request))
            with self.assertRaises(ProtocolFailure):
                c.begin(frame(6, 'database-role-verifier', 'app_rw', plane), self.peer)
            self.assertTrue(c.closed)

    def test_repeat_64_exchanges_and_exhaustion(self):
        c = self.channel()
        for seq in range(1, 65):
            request = c.begin(frame(seq), self.peer)
            c.finish_inert_exchange(reply(request))
        self.assertEqual(65, c.next_sequence)
        with self.assertRaises(ProtocolFailure):
            c.begin(frame(65), self.peer)
        self.assertTrue(c.closed)

    def test_replay_skip_pipeline_and_closed_channel(self):
        for kind in ['replay', 'skip', 'pipeline']:
            c = self.channel()
            request = c.begin(frame(), self.peer)
            if kind != 'pipeline':
                c.finish_inert_exchange(reply(request))
            with self.assertRaises(ProtocolFailure):
                c.begin(frame(1 if kind == 'replay' else 3 if kind == 'skip' else 2), self.peer)
            with self.assertRaises(ProtocolFailure):
                c.begin(frame(2), self.peer)
            self.assertEqual(1, len(self.failures))

    def test_every_sender_ancillary_and_custody_control_rejects(self):
        changes = {'pid': 9999, 'uid': 1199, 'gid': 1199, 'start_ticks': 43, 'executable_sha256': 'e' * 64,
                   'credential_records': 2, 'ancillary': ('SCM_CREDENTIALS', 'SCM_RIGHTS'), 'flags': ('MSG_TRUNC',),
                   'live_pidfd': False, 'fixed_real_effective_saved_ids': False,
                   'no_capabilities_or_elevation': False, 'custody_profile_verified': False}
        for key, value in changes.items():
            c = self.channel()
            with self.subTest(key=key), self.assertRaises(ProtocolFailure):
                c.begin(frame(), dataclasses.replace(self.peer, **{key: value}))
            self.assertTrue(c.closed)
            self.assertEqual([], self.audit.events)
        for changes in [dict(flags=('MSG_CTRUNC',)), dict(flags=None), dict(flags=([],)), dict(credential_records=True),
                        dict(ancillary=()), dict(ancillary=('SCM_CREDENTIALS', 'SCM_CREDENTIALS'))]:
            c = self.channel()
            with self.subTest(changes=changes), self.assertRaises(ProtocolFailure):
                c.begin(frame(), dataclasses.replace(self.peer, **changes))

    def test_cross_consumer_root_native_and_wrong_plane_denial(self):
        for raw in [frame(namespace='fixture-store-root', item='encryption-key'),
                    frame(namespace='database-tls-server', item='private-key'),
                    frame(namespace='database-app-ro'), frame(plane='local')]:
            c = self.channel()
            with self.assertRaises(ProtocolFailure):
                c.begin(raw, self.peer)
        for consumer, uid in [('tls.server', 1102), ('db.initdb', 1102), ('tls.issuer', 1101)]:
            with self.assertRaises(ProtocolFailure):
                self.channel(consumer, uid)

    def test_run_and_exchange_timeouts_and_clock_regression(self):
        for now in [1900.0, 99.0, float('nan')]:
            c = self.channel()
            self.now = now
            with self.assertRaises(ProtocolFailure):
                c.begin(frame(), self.peer)
        c = self.channel()
        request = c.begin(frame(), self.peer)
        self.now = 105.0
        with self.assertRaises(ProtocolFailure):
            c.finish_inert_exchange(reply(request))

    def test_phase_reversal_or_sealing_during_exchange_denies(self):
        for phase in ['PROVISION', 'TEARDOWN', 'DESTROYED', 'unknown']:
            c = self.channel()
            request = c.begin(frame(), self.peer)
            self.phase = phase
            with self.subTest(phase=phase), self.assertRaises(ProtocolFailure):
                c.finish_inert_exchange(reply(request))

    def test_audit_before_acceptance_and_failure_without_sensitive_exception(self):
        c = self.channel(audit=False)
        with self.assertRaisesRegex(ProtocolFailure, '^AUDIT_UNAVAILABLE$'):
            c.begin(frame(), self.peer)
        c = self.channel()
        request = c.begin(frame(), self.peer)
        self.assertEqual('METADATA_VALIDATED_NO_STORE_ACCESS', self.audit.events[0]['outcome'])
        self.audit.fail = True
        with self.assertRaisesRegex(ProtocolFailure, '^AUDIT_UNAVAILABLE$'):
            c.finish_inert_exchange(reply(request))
        self.assertNotIn(INERT.decode(), json.dumps(self.audit.events))
        self.assertNotIn('value', self.audit.events[0])

    def test_error_and_truncated_response_close_channel(self):
        for mode in ['error', 'truncated', 'bad-flags']:
            c = self.channel()
            request = c.begin(frame(), self.peer)
            raw = reply(request)
            flags = ()
            if mode == 'error':
                value = json.loads(raw);value.pop('value');value.update(outcome='ERROR', reason='ISSUANCE_DISABLED')
                raw = json.dumps(value).encode()
            elif mode == 'truncated':
                raw = raw[:-1]
            else:
                flags = ('MSG_TRUNC',)
            with self.assertRaises(ProtocolFailure):
                c.finish_inert_exchange(raw, flags=flags)
            self.assertTrue(c.closed)

    def test_implementation_grants_equal_reviewed_candidate_socket_projection(self):
        c = json.loads((Path(__file__).resolve().parents[1] / 'candidate-documentation-3.0.0-r3/FIXTURE-CONTRACT.json').read_bytes())
        expected = {(r['namespace'], r['item'], r['consumer'], r['phase']) for r in c['binding_tuples']
                    if r['consumer'] in c['consumer_profiles']['socket_consumers']}
        self.assertEqual(expected, SOCKET_GRANTS)
        self.assertEqual(9, len(SOCKET_GRANTS))

    def test_material_issuance_stays_disabled_after_inert_exchange(self):
        c = self.channel()
        request = c.begin(frame(), self.peer)
        c.finish_inert_exchange(reply(request))
        with self.assertRaises(FixtureExecutionDisabled):
            issue_material(protocol_validated=True, approved=True)

    def test_audit_delay_cannot_outlive_request_or_run_deadline(self):
        for finish, delayed_time in [(False, 105.0), (False, 1900.0), (True, 105.0), (True, 1900.0)]:
            c = self.channel()
            request = c.begin(frame(), self.peer) if finish else None
            def delayed(event):
                self.now = delayed_time
            self.audit.append_and_sync = delayed
            with self.subTest(finish=finish, time=delayed_time), self.assertRaises(ProtocolFailure):
                c.finish_inert_exchange(reply(request)) if finish else c.begin(frame(), self.peer)
            self.assertTrue(c.closed)

    def test_phase_change_during_audit_denies_before_return(self):
        for finish in [False, True]:
            c = self.channel()
            request = c.begin(frame(), self.peer) if finish else None
            def sealed(event):
                self.phase = 'TEARDOWN'
            self.audit.append_and_sync = sealed
            with self.assertRaises(ProtocolFailure):
                c.finish_inert_exchange(reply(request)) if finish else c.begin(frame(), self.peer)

    def test_retained_audit_attempt_does_not_claim_failed_exchange_completed(self):
        for fault in ['exchange-expiry', 'run-expiry', 'phase-sealing', 'append-then-error']:
            c = self.channel()
            request = c.begin(frame(), self.peer)
            def retained(event):
                self.audit.events.append(event)
                if fault == 'exchange-expiry':
                    self.now = 105.0
                elif fault == 'run-expiry':
                    self.now = 1900.0
                elif fault == 'phase-sealing':
                    self.phase = 'TEARDOWN'
                else:
                    raise RuntimeError('inert append succeeded then sink failed')
            self.audit.append_and_sync = retained
            with self.subTest(fault=fault), self.assertRaises(ProtocolFailure):
                c.finish_inert_exchange(reply(request))
            self.assertEqual('INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE', self.audit.events[-1]['outcome'])
            self.assertFalse(any('COMPLETED' in event['outcome'] for event in self.audit.events))
            self.assertEqual(1, c.next_sequence)
            self.assertTrue(c.closed)

    def test_nonrepresentable_clock_closes_begin_finish_and_rejects_launch(self):
        for finish in [False, True]:
            c = self.channel()
            request = c.begin(frame(), self.peer) if finish else None
            self.now = 10**400
            with self.assertRaisesRegex(ProtocolFailure, '^RUN_EXPIRED_OR_CLOCK_INVALID$'):
                c.finish_inert_exchange(reply(request)) if finish else c.begin(frame(), self.peer)
            self.assertTrue(c.closed)
            self.now = 100.0
            with self.assertRaisesRegex(ProtocolFailure, '^CHANNEL_CLOSED$'):
                c.begin(frame(), self.peer)
            self.assertEqual(1, len(self.failures))
        for started, deadline in [(10**400, 10**400+1800), (100.0, 10**400), (-10**400, 100.0)]:
            with self.assertRaisesRegex(ProtocolFailure, '^INVALID_LAUNCH$'):
                Channel(plane='ci', run_id=RUN, principal=Principal('db.runtime',4105,1105,1105,42,'f'*64),
                        started=started, deadline=deadline, clock=lambda:100.0, phase=lambda:'TEST')


if __name__ == '__main__':
    unittest.main(verbosity=2)
