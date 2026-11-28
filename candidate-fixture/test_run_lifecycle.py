"""Inert lifecycle tests: no keys, encryption, sockets, native processes or DB."""
import base64
import copy
from dataclasses import FrozenInstanceError, replace
import json
import pickle
import threading
import unittest

from object_format import CLASSES, UnverifiedRecord
from precheck import CONTRACT_SHA256, FixtureExecutionDisabled
from protocol import Channel, MessageEvidence, Principal
from run_lifecycle import (DisabledRunController, LaunchIdentity, LifecycleFailure, ObjectTicket,
                           RunDescriptor, RunRegistry, SCOPE, UIDS)

RUN = 'a'*32


class InertAudit:
    def __init__(self):
        self.events = []
        self.hook = None

    def append_and_sync(self, event):
        self.events.append(dict(event))
        if self.hook is not None: self.hook(event)


class InertEffects:
    """Acknowledges test metadata only; does not perform any named runtime action."""
    def __init__(self):
        self.calls = []
        self.hook = None

    def _call(self, action, descriptor, phase):
        self.calls.append((action, descriptor.run_id, phase))
        if self.hook is not None: self.hook(action, phase)

    def enter_phase(self, descriptor, phase): self._call('enter', descriptor, phase)
    def leave_phase(self, descriptor, phase): self._call('leave', descriptor, phase)
    def destroy_and_verify(self, descriptor): self._call('inert-cleanup', descriptor, 'TEARDOWN')


def descriptor(**changes):
    value = RunDescriptor('ci', RUN, CONTRACT_SHA256, 100.0, 1900.0, 1_000_000, 2_800_000,
                          tuple(LaunchIdentity(name, uid, 'b'*64, 'c'*64) for name, uid in UIDS.items()))
    return replace(value, **changes)


def raw_record(ticket, **changes):
    e = ticket.expected
    value = {'format': 'LPFXENC1', 'reference': e.reference, 'class': e.class_id, 'run_id': e.run_id,
             'object_version': e.object_version, 'expires_at_unix_ms': e.expires_at_unix_ms,
             'contract_sha256': e.contract_sha256,
             'nonce_b64': base64.b64encode(ticket.nonce_counter.to_bytes(12, 'big')).decode(),
             'ciphertext_b64': base64.b64encode(b'INERT-NOT-ENCRYPTED').decode(),
             'tag_b64': base64.b64encode(b'INERT-FAKE-TAG!!').decode()}
    value.update(changes)
    return json.dumps(value).encode()


class LifecycleTests(unittest.TestCase):
    def controller(self, **kwargs):
        self.now, self.wall = 100.0, 1_000_000
        self.audit, self.effects, self.registry = InertAudit(), InertEffects(), RunRegistry()
        return DisabledRunController(descriptor(plane=kwargs.get('plane','ci')), registry=self.registry, clock=lambda:self.now,
                                     wall_clock_ms=lambda:self.wall, audit=kwargs.get('audit', self.audit),
                                     effects=kwargs.get('effects', self.effects))

    def generate_group(self, run, tls):
        tickets = {}
        for key in CLASSES:
            if key[0].startswith('database-tls-') == tls:
                ticket = run.reserve_object(*key)
                run.stage_unverified(ticket, raw_record(ticket))
                tickets[key] = ticket
        return tickets

    def through(self, run, target):
        tickets = {}
        for phase in ('AUDIT_READY', 'ROOT_READY', 'CERTIFICATE_ISSUE', 'INITDB', 'TLS_START',
                      'TLS_VERIFIED', 'PROVISION', 'TEST'):
            run.advance(phase)
            if phase in ('CERTIFICATE_ISSUE', 'INITDB'):
                tickets.update(self.generate_group(run, phase == 'CERTIFICATE_ISSUE'))
            if phase == target: break
        return tickets

    def test_descriptor_pins_exact_run_contract_clock_and_closed_launch_inventory(self):
        bad = [dict(plane='production'), dict(run_id='A'*32), dict(contract_sha256='0'*64),
               dict(started_monotonic=True), dict(started_monotonic=-1), dict(deadline_monotonic=1901),
               dict(deadline_monotonic=10**400), dict(started_unix_ms=True), dict(expires_at_unix_ms=2_800_001),
               dict(launches=list(descriptor().launches)), dict(launches=descriptor().launches[:-1]),
               dict(launches=(descriptor().launches[0],)*8),
               dict(launches=(replace(descriptor().launches[0], uid=True),)+descriptor().launches[1:]),
               dict(launches=(replace(descriptor().launches[0], executable_sha256='Z'*64),)+descriptor().launches[1:])]
        for changes in bad:
            with self.subTest(changes=changes), self.assertRaises(LifecycleFailure): descriptor(**changes).validate()
        descriptor().validate()
        with self.assertRaises(FrozenInstanceError): descriptor().plane = 'local'

    def test_defaults_cannot_acknowledge_first_phase_or_issue_material(self):
        for missing in ('audit', 'effects'):
            run = self.controller(**{missing: None})
            with self.assertRaises(LifecycleFailure): run.advance('AUDIT_READY')
            self.assertEqual('CLEANUP_PENDING', run.phase)
            self.assertTrue(run.revoked)
            with self.assertRaises(FixtureExecutionDisabled): run.resolve()
            if missing == 'audit': self.assertEqual([], self.effects.calls)

    def test_only_adjacent_forward_phase_allowed(self):
        for phase in ['PRECHECK', 'ROOT_READY', 'TEST', 'TEARDOWN', 'DESTROYED', 'CLEANUP_PENDING', None, True]:
            run = self.controller()
            with self.subTest(phase=phase), self.assertRaises(LifecycleFailure): run.advance(phase)
            self.assertTrue(run.revoked)
            self.assertEqual([], self.effects.calls)
        run = self.controller(); run.advance('AUDIT_READY')
        with self.assertRaises(LifecycleFailure): run.advance('PRECHECK')

    def test_phase_cannot_skip_complete_object_inventory(self):
        run = self.controller()
        for phase in ['AUDIT_READY', 'ROOT_READY', 'CERTIFICATE_ISSUE']: run.advance(phase)
        with self.assertRaises(LifecycleFailure): run.advance('INITDB')
        self.assertEqual('CLEANUP_PENDING', run.phase)
        run = self.controller(); self.through(run, 'CERTIFICATE_ISSUE'); run.advance('INITDB')
        with self.assertRaises(LifecycleFailure): run.advance('TLS_START')

    def test_full_inert_sequence_reserves_nine_distinct_objects_and_never_issues(self):
        run = self.controller(); tickets = self.through(run, 'TEST')
        self.assertEqual(list(range(1, 10)), [t.nonce_counter for t in tickets.values()])
        self.assertEqual('TEST', run.phase)
        self.assertEqual(list(range(1, len(self.audit.events)+1)), [e['sequence'] for e in self.audit.events])
        self.assertTrue(all(e['scope'] == SCOPE for e in self.audit.events))
        for e in self.audit.events:
            self.assertFalse({'value', 'plaintext', 'ciphertext', 'tag', 'key', 'digest'} & e.keys())
        for consumer, key in [('db.runtime', ('database-app-rw','password')),
                              ('db.migrate', ('database-app-migrate','password')),
                              ('db.readonly', ('database-app-ro','password'))]:
            record = run.inspect_unverified(tickets[key], consumer)
            self.assertIs(type(record), UnverifiedRecord)
            self.assertNotIn('INERT-NOT-ENCRYPTED', repr(record))
        with self.assertRaises(FixtureExecutionDisabled): run.resolve(tickets[('database-app-rw','password')])

    def test_native_metadata_bindings_and_phase_sealing(self):
        run = self.controller(); tickets = self.through(run, 'CERTIFICATE_ISSUE')
        self.assertIsInstance(run.inspect_unverified(tickets[('database-tls-issuer','private-key')], 'tls.issuer'), UnverifiedRecord)
        run.advance('INITDB'); tickets.update(self.generate_group(run, False))
        self.assertEqual('REMOVED', run._entries[('database-tls-issuer','private-key')]['state'])
        self.assertIsInstance(run.inspect_unverified(tickets[('database-bootstrap','password')], 'db.initdb'), UnverifiedRecord)
        run.advance('TLS_START')
        self.assertIsInstance(run.inspect_unverified(tickets[('database-tls-server','private-key')], 'tls.server'), UnverifiedRecord)
        with self.assertRaises(LifecycleFailure): run.inspect_unverified(tickets[('database-bootstrap','password')], 'db.initdb')

    def test_provision_four_reads_and_verifier_removal_before_test(self):
        run = self.controller(); tickets = self.through(run, 'PROVISION')
        keys = [('database-bootstrap','password')] + [('database-role-verifier', item) for item in ['app_rw','app_migrate','app_ro']]
        for key in keys: self.assertIsInstance(run.inspect_unverified(tickets[key], 'db.provision'), UnverifiedRecord)
        self.assertIsInstance(run.inspect_unverified(tickets[('database-app-migrate','password')], 'db.migrate'), UnverifiedRecord)
        run.advance('TEST')
        for key in keys[1:]:
            self.assertEqual('REMOVED', run._entries[key]['state'])
            self.assertIsNone(run._entries[key]['record'])
        with self.assertRaises(LifecycleFailure): run.inspect_unverified(tickets[keys[0]], 'db.provision')

    def test_root_unknown_objects_wrong_phase_and_overwrite_are_terminal(self):
        for key in [('fixture-store-root','encryption-key'), ('database-app-rw','password'), ('unknown','password')]:
            run = self.controller()
            with self.subTest(key=key), self.assertRaises(LifecycleFailure): run.reserve_object(*key)
        run = self.controller(); self.through(run, 'CERTIFICATE_ISSUE')
        with self.assertRaises(LifecycleFailure): run.reserve_object('database-tls-server','private-key')
        self.assertTrue(run.revoked)

    def test_ticket_identity_not_field_equality_and_single_publication(self):
        for forged in [True, False]:
            run = self.controller(); tickets = self.through(run, 'CERTIFICATE_ISSUE')
            ticket = tickets[('database-tls-server','private-key')]
            if forged: ticket = ObjectTicket(ticket.expected, ticket.nonce_counter)
            with self.assertRaises(LifecycleFailure): run.stage_unverified(ticket, raw_record(ticket))
            self.assertTrue(run.revoked)
        run = self.controller(); ticket = self.through(run, 'CERTIFICATE_ISSUE')[('database-tls-server','private-key')]
        foreign = DisabledRunController(descriptor(run_id='d'*32), registry=RunRegistry(), clock=lambda:100.0,
                                         wall_clock_ms=lambda:1_000_000, audit=InertAudit(), effects=InertEffects())
        with self.assertRaises(LifecycleFailure): foreign.stage_unverified(ticket, raw_record(ticket))

    def test_removed_object_is_tombstoned_and_cannot_be_reinserted(self):
        run = self.controller(); tickets = self.through(run, 'TEST')
        ticket = tickets[('database-app-rw','password')]
        run.remove_object(ticket); run.remove_object(ticket)
        self.assertEqual('REMOVED', run._entries[('database-app-rw','password')]['state'])
        with self.assertRaises(LifecycleFailure): run.stage_unverified(ticket, raw_record(ticket))

    def test_record_cannot_supply_replacement_expected_metadata_or_nonce(self):
        for changes in [dict(run_id='f'*32), dict(contract_sha256='0'*64), dict(object_version=True),
                        dict(expires_at_unix_ms=2_900_000), dict(nonce_b64=base64.b64encode(b'\0'*12).decode())]:
            run = self.controller()
            for phase in ['AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE']: run.advance(phase)
            ticket = run.reserve_object('database-tls-server', 'private-key')
            with self.subTest(changes=changes), self.assertRaises(LifecycleFailure): run.stage_unverified(ticket, raw_record(ticket, **changes))
            self.assertTrue(run.revoked)
            self.assertIsNone(run._entries[('database-tls-server','private-key')]['record'])

    def test_clock_fault_expiry_and_recovery_never_reopen_run(self):
        for now, wall in [(99.0,1_000_000), (1900.0,2_800_000), (10**400,1_000_000),
                          (float('nan'),1_000_000), (100.0,True), (100.0,1_000_002), (100.0,999_999)]:
            run = self.controller(); self.now, self.wall = now, wall
            with self.subTest(now=str(now)[:20],wall=wall), self.assertRaises(LifecycleFailure): run.advance('AUDIT_READY')
            self.now, self.wall = 100.0,1_000_000
            with self.assertRaises(LifecycleFailure): run.advance('AUDIT_READY')
            self.assertTrue(run.revoked)
            run.finish_cleanup()
            self.assertEqual('DESTROYED', run.phase)  # Inert adapter acknowledgment only.

    def test_expiry_during_effect_or_audit_revokes_before_return(self):
        for boundary in ['audit','effect']:
            run = self.controller()
            def expire(*args): self.now, self.wall = 1900.0, 2_800_000
            if boundary == 'audit': self.audit.hook = expire
            else: self.effects.hook = expire
            with self.assertRaises(LifecycleFailure): run.advance('AUDIT_READY')
            self.assertEqual('CLEANUP_PENDING', run.phase)
            self.assertFalse(any(e['outcome'] == 'INERT_EFFECT_ACKNOWLEDGED_PENDING_FINAL_CHECKS_NO_ISSUANCE' for e in self.audit.events))
            if boundary == 'audit': self.assertEqual([], self.effects.calls)

    def test_orderly_teardown_only_retains_admin_until_revocation(self):
        run = self.controller(); tickets = self.through(run, 'TEST')
        run.begin_teardown()
        self.assertEqual('TEARDOWN', run.phase)
        self.assertFalse(run.revoked)
        admin = tickets[('database-bootstrap','password')]
        self.assertIsInstance(run.inspect_unverified(admin, 'db.provision'), UnverifiedRecord)
        self.assertEqual(1, sum(e['state'] == 'UNVERIFIED' for e in run._entries.values()))
        with self.assertRaises(LifecycleFailure): self.registry.claim('d'*32)
        run.revoke()
        with self.assertRaises(LifecycleFailure): run.inspect_unverified(admin, 'db.provision')
        run.finish_cleanup()
        self.assertEqual('DESTROYED', run.phase)

    def test_orderly_teardown_cannot_release_admin_before_tls_or_after_expiry(self):
        run = self.controller()
        with self.assertRaises(LifecycleFailure): run.begin_teardown()
        run = self.controller(); self.through(run, 'TEST')
        self.now, self.wall = 1900.0, 2_800_000
        with self.assertRaises(LifecycleFailure): run.begin_teardown()
        self.assertTrue(run.revoked)
        run.finish_cleanup()

    def test_stage_audit_failure_burns_nonce_and_never_exposes_record(self):
        for fail in ['raise', 'expire']:
            run = self.controller()
            for phase in ['AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE']: run.advance(phase)
            ticket = run.reserve_object('database-tls-server','private-key')
            def failure(event):
                if fail == 'raise': raise RuntimeError('INERT-DATA-MUST-NOT-ESCAPE')
                self.now, self.wall = 1900.0,2_800_000
            self.audit.hook = failure
            with self.assertRaisesRegex(LifecycleFailure, '^LIFECYCLE_FAILED_OR_UNCERTAIN$'):
                run.stage_unverified(ticket, raw_record(ticket))
            self.assertIsNone(run._entries[('database-tls-server','private-key')]['record'])
            self.assertEqual(1, run._nonces._counter)
            self.assertEqual('object.stage', self.audit.events[-1]['operation'])
            with self.assertRaises(Exception): run._nonces.reserve()

    def test_concurrent_duplicate_reservations_revoke_all_without_nonce_reuse(self):
        run = self.controller()
        for phase in ['AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE']: run.advance(phase)
        results = []
        def reserve():
            try: results.append(run.reserve_object('database-tls-server','private-key'))
            except LifecycleFailure: results.append(None)
        workers = [threading.Thread(target=reserve) for _ in range(8)]
        for worker in workers: worker.start()
        for worker in workers: worker.join(timeout=2); self.assertFalse(worker.is_alive())
        self.assertEqual(1, sum(type(v) is ObjectTicket for v in results))
        self.assertEqual(1, run._nonces._counter)
        self.assertTrue(run.revoked)

    def test_cleanup_pending_blocks_new_runs_and_requires_exact_controller_token(self):
        run = self.controller()
        with self.assertRaises(LifecycleFailure): run.finish_cleanup()
        run.revoke(); run.revoke()
        with self.assertRaises(LifecycleFailure): self.registry.claim('d'*32)
        with self.assertRaises(LifecycleFailure): self.registry.destroyed(object())
        self.effects.hook = lambda *args: (_ for _ in ()).throw(RuntimeError('inert cleanup failed'))
        with self.assertRaises(LifecycleFailure): run.finish_cleanup()
        self.assertEqual('CLEANUP_PENDING', run.phase)
        with self.assertRaises(LifecycleFailure): self.registry.claim('d'*32)
        self.effects.hook = None
        run.finish_cleanup(); run.finish_cleanup()
        self.assertEqual('DESTROYED', run.phase)
        with self.assertRaises(LifecycleFailure): self.registry.claim(RUN)
        self.registry.claim('d'*32)

    def test_cleanup_audit_uncertainty_never_marks_destroyed(self):
        run = self.controller(); run.revoke()
        def fail_completion(event):
            if event['outcome'] == 'INERT_CLEANUP_ACKNOWLEDGED_NO_MATERIAL': raise RuntimeError('inert audit failed')
        self.audit.hook = fail_completion
        with self.assertRaises(LifecycleFailure): run.finish_cleanup()
        self.assertEqual('CLEANUP_PENDING', run.phase)
        with self.assertRaises(LifecycleFailure): self.registry.claim('e'*32)

    def test_adapter_reentry_is_bounded_and_fails_outer_operation(self):
        run = self.controller()
        self.audit.hook = lambda event: run.advance('AUDIT_READY')
        results = []
        def advance():
            try: run.advance('AUDIT_READY')
            except LifecycleFailure as exc: results.append(str(exc))
        worker = threading.Thread(target=advance,daemon=True); worker.start(); worker.join(timeout=2)
        self.assertFalse(worker.is_alive())
        self.assertEqual(['LIFECYCLE_FAILED_OR_UNCERTAIN'], results)
        self.assertEqual('CLEANUP_PENDING', run.phase)

    def test_post_effect_audit_retains_pending_outcome_on_expiry(self):
        run = self.controller()
        def expire_pending(event):
            if event['outcome'] == 'INERT_EFFECT_ACKNOWLEDGED_PENDING_FINAL_CHECKS_NO_ISSUANCE':
                self.now, self.wall = 1900.0,2_800_000
        self.audit.hook = expire_pending
        with self.assertRaises(LifecycleFailure): run.advance('AUDIT_READY')
        self.assertEqual('CLEANUP_PENDING', run.phase)
        self.assertIn('PENDING_FINAL_CHECKS', self.audit.events[-1]['outcome'])
        self.assertTrue(run.revoked)

    def test_audit_sequence_exhaustion_denies_before_effects_or_append(self):
        run = self.controller(); run._audit_sequence = 2**64-1
        with self.assertRaises(LifecycleFailure): run.advance('AUDIT_READY')
        self.assertEqual([], self.audit.events)
        self.assertEqual([], self.effects.calls)
        self.assertEqual('CLEANUP_PENDING', run.phase)

    def test_serialization_cannot_clone_controller_registry_or_ticket(self):
        run = self.controller(); tickets = self.through(run, 'CERTIFICATE_ISSUE')
        for value in [run, self.registry, next(iter(tickets.values()))]:
            for operation in [copy.copy, copy.deepcopy, pickle.dumps]:
                with self.assertRaises(TypeError): operation(value)

    def test_channel_observes_controller_revocation_before_finishing_inert_response(self):
        run = self.controller(); tickets = self.through(run,'TEST')
        ticket = tickets[('database-app-rw','password')]
        channel = Channel(plane='ci', run_id=RUN, principal=Principal('db.runtime',4105,1105,1105,42,'f'*64),
                          started=100.0, deadline=1900.0, clock=lambda:self.now, phase=lambda:run.phase, audit=InertAudit())
        peer = MessageEvidence(4105,1105,1105,42,'f'*64,live_pidfd=True,fixed_real_effective_saved_ids=True,
                               no_capabilities_or_elevation=True,custody_profile_verified=True)
        request = dict(version=1,run_id=RUN,request_seq=1,reference=ticket.expected.reference,operation='read',correlation_id='inert-01')
        channel.begin(json.dumps(request).encode(), peer)
        run.revoke()
        response = {k:v for k,v in request.items() if k != 'operation'}
        response.update(outcome='OK', value=base64.b64encode(b'INERT').decode())
        with self.assertRaises(Exception): channel.finish_inert_exchange(json.dumps(response).encode())
        self.assertTrue(channel.closed)
        self.assertIsNone(channel.pending)

    def admin_channel(self, run, ticket, plane):
        channel = Channel(plane=plane, run_id=RUN, principal=Principal('db.provision',4103,1103,1103,42,'f'*64),
                          started=100.0, deadline=1900.0, clock=lambda:self.now, phase=lambda:run.phase, audit=InertAudit())
        peer = MessageEvidence(4103,1103,1103,42,'f'*64,live_pidfd=True,fixed_real_effective_saved_ids=True,
                               no_capabilities_or_elevation=True,custody_profile_verified=True)
        request = dict(version=1,run_id=RUN,request_seq=1,reference=ticket.expected.reference,operation='read',correlation_id='inert-admin')
        response = {k:v for k,v in request.items() if k!='operation'}
        response.update(outcome='OK',value=base64.b64encode(b'INERT').decode())
        return channel,peer,json.dumps(request).encode(),json.dumps(response).encode()

    def test_admin_pending_response_is_denied_after_immediate_revocation(self):
        for plane in ['local','ci']:
            for prior in ['PROVISION','TEARDOWN']:
                run=self.controller(plane=plane);tickets=self.through(run,'PROVISION')
                if prior=='TEARDOWN':run.begin_teardown()
                channel,peer,raw,response=self.admin_channel(run,tickets[('database-bootstrap','password')],plane)
                channel.begin(raw,peer);run.revoke()
                with self.subTest(plane=plane,prior=prior),self.assertRaises(Exception):channel.finish_inert_exchange(response)
                self.assertEqual('CLEANUP_PENDING',run.phase)
                self.assertTrue(channel.closed);self.assertIsNone(channel.pending)

    def test_admin_new_request_is_denied_after_revocation_from_every_live_phase(self):
        for plane in ['local','ci']:
            for prior in ['PROVISION','TEST','TEARDOWN']:
                run=self.controller(plane=plane);tickets=self.through(run,'TEST' if prior=='TEST' else 'PROVISION')
                if prior=='TEARDOWN':run.begin_teardown()
                channel,peer,raw,response=self.admin_channel(run,tickets[('database-bootstrap','password')],plane)
                run.revoke()
                with self.subTest(plane=plane,prior=prior),self.assertRaises(Exception):channel.begin(raw,peer)
                self.assertTrue(channel.closed);self.assertIsNone(channel.pending)
                with self.assertRaises(LifecycleFailure):run.inspect_unverified(tickets[('database-bootstrap','password')],'db.provision')

    def test_live_orderly_admin_channel_remains_valid_before_explicit_revocation(self):
        for plane in ['local','ci']:
            run=self.controller(plane=plane);tickets=self.through(run,'PROVISION')
            channel,peer,raw,response=self.admin_channel(run,tickets[('database-bootstrap','password')],plane)
            channel.begin(raw,peer);run.begin_teardown()
            self.assertEqual(b'INERT',channel.finish_inert_exchange(response))
            self.assertFalse(channel.closed);self.assertFalse(run.revoked)
            self.assertEqual('TEARDOWN',run.phase)

    def test_uncertain_audit_ids_are_burned_across_eight_cleanup_boundaries(self):
        boundaries=['advance_attempt','advance_ack','reserve','stage','inspect','remove','cleanup_attempt','cleanup_ack']
        for boundary in boundaries:
            run=self.controller()
            if boundary in ['reserve','stage']:
                for phase in ['AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE']:run.advance(phase)
                if boundary=='stage':ticket=run.reserve_object('database-tls-server','private-key')
            if boundary in ['inspect','remove']:
                ticket=self.through(run,'TEST')[('database-app-rw','password')]
            if boundary.startswith('cleanup'):run.revoke()
            def matches(event):
                if boundary=='advance_attempt':return event['operation']=='phase.leave'
                if boundary=='advance_ack':return event['operation']=='phase.enter'
                if boundary=='cleanup_attempt':return event['operation']=='run.destroy' and event['outcome']=='INERT_ATTEMPT_NO_ISSUANCE'
                if boundary=='cleanup_ack':return event['operation']=='run.destroy' and event['outcome']=='INERT_CLEANUP_ACKNOWLEDGED_NO_MATERIAL'
                return event['operation']=='object.'+boundary
            def fail(event):
                if matches(event):raise RuntimeError('inert retained append uncertainty')
            self.audit.hook=fail
            with self.subTest(boundary=boundary),self.assertRaises(LifecycleFailure):
                if boundary.startswith('advance'):run.advance('AUDIT_READY')
                elif boundary=='reserve':run.reserve_object('database-tls-server','private-key')
                elif boundary=='stage':run.stage_unverified(ticket,raw_record(ticket))
                elif boundary=='inspect':run.inspect_unverified(ticket,'db.runtime')
                elif boundary=='remove':run.remove_object(ticket)
                else:run.finish_cleanup()
            retained=json.dumps(self.audit.events,sort_keys=True)
            count=len(self.audit.events);failed_id=self.audit.events[-1]['sequence']
            self.assertEqual(failed_id,run._audit_sequence)
            self.audit.hook=None;run.finish_cleanup()
            self.assertEqual(retained,json.dumps(self.audit.events[:count],sort_keys=True))
            self.assertTrue(all(e['sequence']>failed_id for e in self.audit.events[count:]))
            ids=[e['sequence'] for e in self.audit.events]
            self.assertEqual(sorted(set(ids)),ids)
            self.assertEqual('DESTROYED',run.phase)  # Inert cleanup acknowledgment only.

    def test_failed_append_before_retention_leaves_a_sequence_gap_not_reuse(self):
        run=self.controller();original=self.audit.append_and_sync
        def fail_before(event):raise RuntimeError('inert failure before retention')
        self.audit.append_and_sync=fail_before
        with self.assertRaises(LifecycleFailure):run.advance('AUDIT_READY')
        self.assertEqual(1,run._audit_sequence);self.assertEqual([],self.audit.events)
        self.audit.append_and_sync=original;run.finish_cleanup()
        self.assertEqual([2,3],[e['sequence'] for e in self.audit.events])


if __name__ == '__main__': unittest.main(verbosity=2)
