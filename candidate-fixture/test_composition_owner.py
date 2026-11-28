"""Inert composed graph tests; no filesystem backend, native process, crypto or DB."""
import base64
import copy
from dataclasses import replace
from datetime import datetime, timezone
import json
import pickle
import threading
import unittest
from unittest.mock import patch

from composition_owner import CompositionOwnerFailure, DisabledCompositionOwner, SCOPE
from composition_profile import prepare_composition
from object_format import CLASSES
from precheck import FixtureExecutionDisabled
from protocol import Channel, MessageEvidence
import test_composition_profile
from test_native_metadata import InertAdapter
from test_producer_journal import MemoryBackend
from test_run_lifecycle import InertEffects, raw_record


class OwnerTests(unittest.TestCase):
    def owner(self, plane='ci', defaults=False, create=True):
        self.inputs = test_composition_profile.CompositionTests().inputs(plane)
        self.now, self.wall = 100.0, 1_000_000
        self.backend, self.effects = MemoryBackend(), InertEffects()
        self.adapter = InertAdapter(self.inputs['native'])
        self.o = DisabledCompositionOwner(clock=lambda: self.now, wall_clock_ms=lambda: self.wall,
            utc_clock=lambda: datetime(2026, 9, 9, tzinfo=timezone.utc),
            **({} if defaults else dict(backend=self.backend, effects=self.effects, native_adapter=self.adapter)))
        if create:
            self.o.create(**self.inputs)
        return self.o

    def through(self, target):
        for phase in ['AUDIT_READY', 'ROOT_READY', 'CERTIFICATE_ISSUE', 'INITDB', 'TLS_START', 'TLS_VERIFIED', 'PROVISION', 'TEST']:
            self.o.advance(phase)
            if phase in ('CERTIFICATE_ISSUE', 'INITDB'):
                for key in CLASSES:
                    if key[0].startswith('database-tls-') == (phase == 'CERTIFICATE_ISSUE'):
                        ticket = self.o.reserve_object(*key)
                        self.o.stage_unverified(ticket, raw_record(ticket))
            for launch in self.inputs['native'].launches:
                if launch.phase == phase:
                    self.o.publish_native_metadata(launch.consumer)
                    self.o.launch_native_metadata(launch.consumer)
                    if launch.consumer != 'tls.server':
                        self.o.retire_native_metadata(launch.consumer)
            if phase == target:
                break

    def frames(self, consumer, namespace, sequence=1, item='password'):
        p = next(p for p in self.inputs['principals'] if p.consumer == consumer)
        peer = MessageEvidence(p.pid, p.uid, p.gid, p.start_ticks, p.executable_sha256,
            live_pidfd=True, fixed_real_effective_saved_ids=True, no_capabilities_or_elevation=True, custody_profile_verified=True)
        request = dict(version=1, run_id=self.inputs['run'].run_id, request_seq=sequence,
            reference=self.inputs['catalog'].reference(namespace, item), operation='read', correlation_id=f'inert-{sequence}')
        response = {k: v for k, v in request.items() if k != 'operation'}
        response.update(outcome='OK', value=base64.b64encode(b'INERT').decode())
        return json.dumps(request).encode(), peer, json.dumps(response).encode()

    def exchange(self, consumer, namespace, sequence=1, item='password'):
        raw, peer, response = self.frames(consumer, namespace, sequence, item)
        self.o.begin_request(consumer, raw, peer)
        self.assertEqual(b'INERT', self.o.finish_inert_exchange(consumer, response))

    def assert_revoked(self):
        state = self.o.snapshot()
        self.assertTrue(state.failed)
        self.assertEqual('CLEANUP_PENDING', state.phase)
        self.assertTrue(all(closed and not pending for _, closed, _, pending in state.channels))
        self.assertEqual('UNAVAILABLE_NOT_VERIFIED', state.whole_run_cleanup)

    def test_both_planes_one_graph_all_four_channels_and_subset_never_destroyed(self):
        for plane in ('local', 'ci'):
            with self.subTest(plane=plane):
                self.owner(plane); self.through('PROVISION')
                for sequence, (namespace, item) in enumerate([('database-bootstrap', 'password')]
                        + [('database-role-verifier', name) for name in ('app_rw', 'app_migrate', 'app_ro')], 1):
                    self.exchange('db.provision', namespace, sequence, item)
                self.o.advance('TEST')
                for consumer, ns in [('db.runtime', 'database-app-rw'), ('db.migrate', 'database-app-migrate'), ('db.readonly', 'database-app-ro')]:
                    self.exchange(consumer, ns); self.exchange(consumer, ns, 2)
                self.o.begin_teardown(); self.exchange('db.provision', 'database-bootstrap', 5)
                self.o.retire_native_metadata('tls.server')
                self.o.revoke(); self.assert_revoked()
                self.assertEqual('INERT_NATIVE_CLEANUP_ACKNOWLEDGED', self.o.cleanup_native_subset())
                self.assert_revoked()
                with self.assertRaises(FixtureExecutionDisabled): self.o.finish_cleanup()
                rows = [json.loads(line) for line in self.backend.lines]
                self.assertEqual(list(range(1, len(rows) + 1)), [r['journal_global_id'] for r in rows])
                self.assertEqual({'lifecycle', 'native'} | {'protocol.' + p.consumer for p in self.inputs['principals']}, {r['producer_id'] for r in rows})
                self.assertFalse(any(r['original_event']['operation'] == 'run.destroy' for r in rows))
                self.assertTrue(any(r['original_event']['outcome'] == 'INERT_SUBSET_ACKNOWLEDGED_NOT_RUN_DESTROYED' for r in rows))
                self.assertTrue(all(len(line) <= 4096 for line in self.backend.lines))

    def test_default_graph_never_acknowledges_first_phase_or_material(self):
        self.owner(defaults=True)
        self.assertEqual('INERT_GRAPH_CREATED', self.o.snapshot().construction)
        with self.assertRaises(CompositionOwnerFailure): self.o.advance('AUDIT_READY')
        self.assert_revoked(); self.assertEqual([], self.backend.lines)
        for operation in (self.o.resolve, self.o.publish_material, self.o.finish_cleanup):
            with self.assertRaises(FixtureExecutionDisabled): operation()
        with self.assertRaises(CompositionOwnerFailure): self.o.cleanup_native_subset()

    def test_each_missing_effect_backend_or_native_adapter_remains_unavailable(self):
        for missing in ('effects', 'backend', 'native_adapter'):
            self.owner(create=False)
            deps = dict(effects=self.effects, backend=self.backend, native_adapter=self.adapter); deps[missing] = None
            self.o = DisabledCompositionOwner(clock=lambda: self.now, wall_clock_ms=lambda: self.wall, **deps)
            self.o.create(**self.inputs)
            if missing == 'native_adapter':
                self.o.advance('AUDIT_READY'); self.o.advance('ROOT_READY'); self.o.advance('CERTIFICATE_ISSUE')
                t = self.o.reserve_object('database-tls-issuer', 'private-key'); self.o.stage_unverified(t, raw_record(t))
                with self.assertRaises(CompositionOwnerFailure): self.o.publish_native_metadata('tls.issuer')
            else:
                with self.assertRaises(CompositionOwnerFailure): self.o.advance('AUDIT_READY')
            self.assert_revoked()

    def test_invalid_declarations_and_expected_fingerprint_reject_before_claim(self):
        self.owner(create=False)
        with self.assertRaises(CompositionOwnerFailure): self.o.create(**self.inputs, expected_metadata_sha256='0' * 64)
        self.assertIsNone(self.o._registry._active)
        bad = dict(self.inputs, broker=replace(self.inputs['broker'], uid=True))
        with self.assertRaises(CompositionOwnerFailure): self.o.create(**bad)
        self.assertIsNone(self.o._registry._active)
        prepared = prepare_composition(**self.inputs)
        self.assertEqual(prepared, self.o.create(**self.inputs, expected_metadata_sha256=prepared.metadata_sha256))

    def test_duplicate_create_cannot_replace_graph_journal_sinks_channels_or_registry(self):
        self.owner()
        identity = (self.o._registry, self.o._run, self.o._native, self.o._journal,
                    tuple(self.o._channels.values()), tuple(self.o._journal._sinks.values()))
        with self.assertRaises(CompositionOwnerFailure): self.o.create(**self.inputs)
        self.assertEqual(identity, (self.o._registry, self.o._run, self.o._native, self.o._journal,
                    tuple(self.o._channels.values()), tuple(self.o._journal._sinks.values())))
        self.o.revoke()
        with self.assertRaises(CompositionOwnerFailure): self.o.create(**self.inputs)
        self.assertTrue(self.o._registry._pending)

    def test_partial_constructor_failure_revokes_created_objects_and_retains_claim(self):
        self.owner(create=False)
        calls = []
        def failing_channel(**kwargs):
            if len(calls) == 2: raise RuntimeError('INERT-NOT-FOR-OUTPUT')
            result = Channel(**kwargs); calls.append(result); return result
        with patch('composition_owner.Channel', side_effect=failing_channel):
            with self.assertRaisesRegex(CompositionOwnerFailure, '^COMPOSITION_CONSTRUCTION_REJECTED$'):
                self.o.create(**self.inputs)
        self.assertEqual('PARTIAL_CONSTRUCTION_FAILED', self.o.snapshot().construction)
        self.assertTrue(self.o._registry._pending); self.assertIsNotNone(self.o._registry._active)
        self.assertTrue(all(c.closed for c in calls)); self.assert_revoked()
        with self.assertRaises(CompositionOwnerFailure): self.o.create(**self.inputs)

    def test_teardown_queued_during_create_resolves_actual_state_under_dispatch_lock(self):
        for plane in ('local', 'ci'):
            for constructor_fails in (False, True):
                with self.subTest(plane=plane, constructor_fails=constructor_fails):
                    inputs = test_composition_profile.CompositionTests().inputs(plane)
                    clock_entered, clock_release, dispatch_entered = (threading.Event() for _ in range(3))
                    clock_calls = 0; results = {}; observations = []
                    def clock():
                        nonlocal clock_calls
                        clock_calls += 1
                        if clock_calls == 1:
                            clock_entered.set()
                            if not clock_release.wait(timeout=3): raise RuntimeError('INERT-TEST-GATE-TIMEOUT')
                            if constructor_fails: raise RuntimeError('INERT-CONSTRUCTOR-FAULT')
                        return 100.0
                    class ObservedOwner(DisabledCompositionOwner):
                        def _dispatch(self, operation, *, cleanup=False):
                            observations.append((self._run is None, self._busy))
                            dispatch_entered.set()
                            return super()._dispatch(operation, cleanup=cleanup)
                    backend = MemoryBackend()
                    owner = ObservedOwner(clock=clock, wall_clock_ms=lambda: 1_000_000, backend=backend,
                                          effects=InertEffects(), native_adapter=InertAdapter(inputs['native']))
                    def create():
                        try: owner.create(**inputs); results['create'] = 'returned'
                        except CompositionOwnerFailure: results['create'] = 'denied'
                    def teardown():
                        try: owner.begin_teardown(); results['teardown'] = 'returned'
                        except CompositionOwnerFailure: results['teardown'] = 'denied'
                    creator = threading.Thread(target=create); caller = threading.Thread(target=teardown)
                    creator.start()
                    try:
                        self.assertTrue(clock_entered.wait(timeout=2))
                        caller.start(); self.assertTrue(dispatch_entered.wait(timeout=2))
                        self.assertEqual([(True, True)], observations)
                    finally:
                        clock_release.set(); creator.join(timeout=3)
                        if caller.ident is not None: caller.join(timeout=3)
                    self.assertFalse(creator.is_alive() or caller.is_alive())
                    self.assertEqual({'create': 'denied' if constructor_fails else 'returned', 'teardown': 'denied'}, results)
                    state = owner.snapshot()
                    if constructor_fails:
                        self.assertEqual('NOT_CREATED', state.construction); self.assertEqual((), state.channels)
                        self.assertIsNone(owner._registry._active)
                    else:
                        self.assertEqual('CLEANUP_PENDING', state.phase); self.assertTrue(state.failed)
                        self.assertTrue(all(closed and not pending for _, closed, _, pending in state.channels))
                        self.assertTrue(owner._registry._pending)
                    self.assertEqual([], backend.lines)

    def test_uncreated_and_genuine_orderly_teardown_states_remain_distinct(self):
        for plane in ('local', 'ci'):
            for phase in ('PROVISION', 'TEST'):
                self.owner(plane, create=False)
                with self.assertRaisesRegex(CompositionOwnerFailure, '^COMPOSITION_GRAPH_UNAVAILABLE$'):
                    self.o.begin_teardown()
                self.assertEqual('NOT_CREATED', self.o.snapshot().construction)
                self.assertIsNone(self.o._registry._active)
                self.o.create(**self.inputs); self.through(phase)
                self.o.begin_teardown(); self.assertEqual('TEARDOWN', self.o.snapshot().phase)
                self.assertFalse(self.o.snapshot().failed)
                self.exchange('db.provision', 'database-bootstrap')
                self.o.revoke(); self.assert_revoked()

    def test_dependency_shapes_reject_without_run_claim_or_adapter_calls(self):
        for changes in [dict(clock=None), dict(wall_clock_ms=0), dict(utc_clock=False), dict(backend=object()),
                        dict(effects=object()), dict(native_adapter=object())]:
            args = dict(clock=lambda: 100.0, wall_clock_ms=lambda: 1_000_000); args.update(changes)
            with self.assertRaisesRegex(CompositionOwnerFailure, '^COMPOSITION_DEPENDENCY_INVALID$'):
                DisabledCompositionOwner(**args)

    def test_issuer_initdb_retirement_and_running_server_required_before_transition(self):
        for consumer, previous, target in [('tls.issuer', 'CERTIFICATE_ISSUE', 'INITDB'),
                ('db.initdb', 'INITDB', 'TLS_START'), ('tls.server', 'TLS_START', 'TLS_VERIFIED')]:
            self.owner()
            # Suppress only the selected inert operation, leaving a real missing state.
            method = 'launch_native_metadata' if consumer == 'tls.server' else 'retire_native_metadata'
            original = getattr(self.o, method)
            with patch.object(self.o, method, side_effect=lambda name: None if name == consumer else original(name)):
                self.through(previous)
            with self.assertRaises(CompositionOwnerFailure): self.o.advance(target)
            self.assert_revoked()

    def test_native_publication_requires_same_controller_staged_inventory(self):
        self.owner(); self.o.advance('AUDIT_READY'); self.o.advance('ROOT_READY'); self.o.advance('CERTIFICATE_ISSUE')
        with self.assertRaises(CompositionOwnerFailure): self.o.publish_native_metadata('tls.issuer')
        self.assertEqual([], self.adapter.calls); self.assert_revoked()

    def test_immediate_revoke_clears_pending_admin_and_all_other_channels(self):
        for plane in ('local', 'ci'):
            self.owner(plane); self.through('PROVISION')
            raw, peer, response = self.frames('db.provision', 'database-bootstrap')
            self.o.begin_request('db.provision', raw, peer)
            self.o.revoke(); self.assert_revoked()
            with self.assertRaises(CompositionOwnerFailure): self.o.finish_inert_exchange('db.provision', response)
            with self.assertRaises(CompositionOwnerFailure): self.o.begin_request('db.provision', raw, peer)

    def test_channel_failure_revokes_every_component_without_native_failure_callback(self):
        self.owner(); self.through('TEST')
        raw, peer, _ = self.frames('db.runtime', 'database-app-rw')
        with self.assertRaises(CompositionOwnerFailure): self.o.begin_request('db.runtime', raw, replace(peer, pid=1))
        self.assert_revoked(); self.assertEqual('CLEANUP_PENDING', self.o.snapshot().native_cleanup)

    def test_one_client_fault_denies_another_clients_pending_response(self):
        self.owner(); self.through('TEST')
        raw, peer, response = self.frames('db.runtime', 'database-app-rw')
        self.o.begin_request('db.runtime', raw, peer)
        bad_raw, bad_peer, _ = self.frames('db.readonly', 'database-app-ro')
        with self.assertRaises(CompositionOwnerFailure): self.o.begin_request('db.readonly', bad_raw, replace(bad_peer, uid=1105))
        with self.assertRaises(CompositionOwnerFailure): self.o.finish_inert_exchange('db.runtime', response)
        self.assert_revoked()

    def test_native_adapter_failure_revokes_all_channels_and_stays_pending(self):
        self.owner(); self.o.advance('AUDIT_READY'); self.o.advance('ROOT_READY'); self.o.advance('CERTIFICATE_ISSUE')
        t = self.o.reserve_object('database-tls-issuer', 'private-key'); self.o.stage_unverified(t, raw_record(t))
        self.adapter.hook = lambda *args: (_ for _ in ()).throw(RuntimeError('INERT-NOT-FOR-OUTPUT'))
        with self.assertRaises(CompositionOwnerFailure): self.o.publish_native_metadata('tls.issuer')
        self.assert_revoked()

    def test_audit_failure_before_or_after_retention_never_replaces_sink_for_cleanup(self):
        for fault in ('before', 'after'):
            self.owner(); self.backend.fail = fault
            with self.assertRaises(CompositionOwnerFailure): self.o.advance('AUDIT_READY')
            self.assert_revoked(); retained = list(self.backend.lines); journal = self.o._journal
            self.assertEqual(0 if fault == 'before' else 1, len(retained))
            self.backend.fail = None
            with self.assertRaises(CompositionOwnerFailure): self.o.cleanup_native_subset()
            self.assertIs(journal, self.o._journal); self.assertEqual(retained, self.backend.lines)
            self.assertTrue(journal.disabled); self.assertEqual('CLEANUP_PENDING', self.o.snapshot().native_cleanup)

    def test_expiry_and_wall_change_after_response_audit_never_return_inert_value(self):
        for fault in ('deadline', 'wall'):
            self.owner(); self.through('TEST')
            raw, peer, response = self.frames('db.runtime', 'database-app-rw')
            self.o.begin_request('db.runtime', raw, peer)
            self.backend.hook = lambda line: setattr(self, 'now' if fault == 'deadline' else 'wall', 1900.0 if fault == 'deadline' else 1_000_002)
            with self.assertRaises(CompositionOwnerFailure): self.o.finish_inert_exchange('db.runtime', response)
            self.assert_revoked()

    def test_swallowed_backend_or_effect_reentry_is_terminal_without_deadlock(self):
        for dependency in ('backend', 'effects'):
            self.owner(); observed = []
            def reenter(*args):
                try: self.o.revoke()
                except CompositionOwnerFailure as error: observed.append(str(error))
            if dependency == 'backend': self.backend.hook = reenter
            else: self.effects.hook = reenter
            with self.assertRaises(CompositionOwnerFailure): self.o.advance('AUDIT_READY')
            self.assertEqual(['COMPOSITION_REENTRY_DENIED'], observed); self.assert_revoked()

    def test_swallowed_cleanup_reentry_does_not_acknowledge_subset_after_old_failure_latch(self):
        self.owner(); self.o.revoke(); observed = []
        def reenter(*args):
            try: self.o.cleanup_native_subset()
            except CompositionOwnerFailure as error: observed.append(str(error))
        self.adapter.hook = reenter
        with self.assertRaises(CompositionOwnerFailure): self.o.cleanup_native_subset()
        self.assertEqual(['COMPOSITION_REENTRY_DENIED'], observed)
        self.assertEqual('CLEANUP_PENDING', self.o.snapshot().native_cleanup); self.assert_revoked()
        self.assertFalse(any(json.loads(line)['original_event']['operation'] == 'native.cleanup' for line in self.backend.lines))

    def test_partial_native_cleanup_preserves_prior_subset_receipts_on_inert_retry(self):
        self.owner(); self.o.revoke(); removes = []
        def fail_third(operation, value):
            if operation == 'remove':
                removes.append(value[0].resource_id)
                if len(removes) == 3: raise RuntimeError('INERT-NOT-FOR-OUTPUT')
        self.adapter.hook = fail_third
        with self.assertRaises(CompositionOwnerFailure): self.o.cleanup_native_subset()
        retained = list(self.backend.lines)
        self.assertEqual(2, len(self.o._native._removed)); self.assert_revoked()
        self.adapter.hook = None
        self.assertEqual('INERT_NATIVE_CLEANUP_ACKNOWLEDGED', self.o.cleanup_native_subset())
        self.assertEqual(retained, self.backend.lines[:len(retained)])
        calls = [value[0].resource_id for operation, value in self.adapter.calls if operation == 'remove']
        self.assertEqual(1, calls.count(removes[0])); self.assertEqual(1, calls.count(removes[1]))
        rows = [json.loads(line) for line in self.backend.lines]
        self.assertEqual(list(range(1, len(rows) + 1)), [r['journal_global_id'] for r in rows]); self.assert_revoked()

    def test_three_threads_use_stable_channels_and_one_ordered_journal(self):
        self.owner(); self.through('TEST'); barrier = threading.Barrier(3); errors = []
        def worker(consumer, namespace):
            try:
                barrier.wait(timeout=2)
                for seq in range(1, 9): self.exchange(consumer, namespace, seq)
            except Exception as error: errors.append(type(error).__name__)
        threads = [threading.Thread(target=worker, args=pair) for pair in [('db.runtime', 'database-app-rw'),
            ('db.migrate', 'database-app-migrate'), ('db.readonly', 'database-app-ro')]]
        for thread in threads: thread.start()
        for thread in threads: thread.join(timeout=5)
        self.assertFalse(any(t.is_alive() for t in threads)); self.assertEqual([], errors)
        rows = [json.loads(line) for line in self.backend.lines]
        self.assertEqual(48, sum(r['producer_family'] == 'protocol' for r in rows))
        self.assertEqual(list(range(1, len(rows) + 1)), [r['journal_global_id'] for r in rows])
        self.assertFalse(self.o.snapshot().failed)

    def test_two_concurrent_begins_on_same_channel_cannot_pipeline(self):
        self.owner(); self.through('TEST'); raw, peer, _ = self.frames('db.runtime', 'database-app-rw')
        barrier = threading.Barrier(2); results = []
        def begin():
            barrier.wait(timeout=2)
            try: self.o.begin_request('db.runtime', raw, peer); results.append('metadata')
            except CompositionOwnerFailure: results.append('denied')
        threads = [threading.Thread(target=begin) for _ in range(2)]
        for thread in threads: thread.start()
        for thread in threads: thread.join(timeout=5)
        self.assertFalse(any(t.is_alive() for t in threads)); self.assertCountEqual(['metadata', 'denied'], results)
        self.assert_revoked()

    def test_expired_subset_cleanup_retains_pending_run_and_noop_effect_cannot_destroy(self):
        self.owner(); self.o.revoke(); self.now, self.wall = 1901.0, 2_801_000
        self.assertEqual('INERT_NATIVE_CLEANUP_ACKNOWLEDGED', self.o.cleanup_native_subset())
        self.assert_revoked()
        with self.assertRaises(FixtureExecutionDisabled): self.o.finish_cleanup()
        with self.assertRaises(Exception): self.o._run.finish_cleanup()
        self.assertFalse(any(action == 'inert-cleanup' for action, _, _ in self.effects.calls))
        self.assertEqual('CLEANUP_PENDING', self.o._run.phase); self.assertTrue(self.o._registry._pending)

    def test_snapshot_is_metadata_only_and_owner_cannot_be_copied_or_pickled(self):
        self.owner(); state = self.o.snapshot()
        self.assertEqual(SCOPE, state.scope); self.assertEqual(4, len(state.channels)); self.assertEqual(3, len(state.native_states))
        for operation in (copy.copy, copy.deepcopy, pickle.dumps):
            with self.assertRaises(TypeError): operation(self.o)
        with self.assertRaises(Exception): state.phase = 'DESTROYED'


if __name__ == '__main__':
    unittest.main(verbosity=2)
