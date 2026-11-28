from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import copy
import json
import os
from pathlib import Path
import pickle
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from audit_journal import AuditFailure, AuditJournal, PosixAppendFile
from protocol import Channel, MessageEvidence, Principal

RUN = 'a' * 32


class InertBackend:
    """Captures bytes without filesystem persistence or fsync."""
    def __init__(self):
        self.lines = []
        self.fail = None

    def append_and_fsync(self, line):
        if self.fail == 'before':
            raise RuntimeError('inert backend failure')
        self.lines.append(line)
        if self.fail == 'after':
            raise RuntimeError('inert partial/uncertain persistence')


def event(**changes):
    value = {'run_id': RUN, 'consumer': 'db.runtime', 'pid': 4105, 'uid': 1105, 'phase': 'TEST',
             'reference': f'secret://ci/database-app-rw/{RUN}/password', 'sequence': 1,
             'correlation_id': 'inert-01', 'class': 'postgresql-connection-credential',
             'observed_monotonic': 100.0, 'operation': 'read', 'outcome': 'METADATA_VALIDATED_NO_STORE_ACCESS'}
    value.update(changes)
    return value


class AuditJournalTests(unittest.TestCase):
    def journal(self, backend=True):
        self.backend = InertBackend()
        self.now = 100.0
        self.failures = []
        return AuditJournal(plane='ci', run_id=RUN, contract_sha256='0' * 64, clock=lambda:self.now,
                            utc_clock=lambda:datetime(2026, 9, 9, tzinfo=timezone.utc),
                            backend=self.backend if backend else None, on_failure=self.failures.append)

    def test_actual_jsonl_envelope_and_global_sequence(self):
        journal = self.journal()
        journal.append_and_sync(event())
        journal.append_and_sync(event(sequence=2))
        rows = [json.loads(line) for line in self.backend.lines]
        self.assertEqual([1, 2], [r['audit_sequence'] for r in rows])
        self.assertTrue(all(line.endswith(b'\n') and line.count(b'\n') == 1 for line in self.backend.lines))
        self.assertEqual('2026-09-09T00:00:00+00:00', rows[0]['utc'])
        self.assertEqual(RUN, rows[0]['run_id'])
        self.assertEqual('INERT_METADATA_NO_MATERIAL_ISSUANCE', rows[0]['scope'])
        self.assertNotIn('value', rows[0]['event'])

    def test_real_threads_serialize_global_audit_sequence(self):
        journal = self.journal()
        with ThreadPoolExecutor(max_workers=8) as workers:
            list(workers.map(lambda i:journal.append_and_sync(event(sequence=i+1)), range(32)))
        self.assertEqual(list(range(1, 33)), [json.loads(line)['audit_sequence'] for line in self.backend.lines])

    def test_unavailable_default_denies(self):
        journal = self.journal(backend=False)
        with self.assertRaises(AuditFailure):
            journal.append_and_sync(event())
        self.assertEqual([], self.backend.lines)
        self.assertEqual(1, len(self.failures))

    def test_unknown_secret_fields_and_invalid_metadata_reject_before_backend(self):
        for changes in [dict(value='INERT-NOT-A-SECRET'), dict(ciphertext='inert'), dict(run_id='b'*32),
                        dict(consumer='tls.server'), dict(uid=1103), dict(pid=True), dict(sequence=True),
                        dict(sequence=65), dict(correlation_id='\n'), dict(outcome='COMPLETED'),
                        dict(operation='generate_root'), dict(observed_monotonic=10**400),
                        dict(reference=f'secret://ci/fixture-store-root/{RUN}/encryption-key'),
                        dict(reference=f'secret://ci/database-app-ro/{RUN}/password')]:
            journal = self.journal()
            with self.subTest(changes=changes), self.assertRaises(AuditFailure):
                journal.append_and_sync(event(**changes))
            self.assertEqual([], self.backend.lines)

    def test_clock_failure_is_terminal_and_never_reopens(self):
        for now in [99.0, 10**400, float('nan')]:
            journal = self.journal()
            journal.append_and_sync(event())
            self.now = now
            with self.assertRaises(AuditFailure):
                journal.append_and_sync(event())
            self.now = 100.0
            with self.assertRaisesRegex(AuditFailure, '^AUDIT_JOURNAL_DISABLED$'):
                journal.append_and_sync(event())
            self.assertEqual(1, len(self.backend.lines))
            self.assertEqual(1, len(self.failures))

    def test_failure_before_or_after_append_preserves_uncertainty_no_retry(self):
        for fault in ['before', 'after']:
            journal = self.journal()
            self.backend.fail = fault
            with self.assertRaises(AuditFailure):
                journal.append_and_sync(event(outcome='INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE'))
            self.backend.fail = None
            with self.assertRaises(AuditFailure):
                journal.append_and_sync(event())
            self.assertEqual(0 if fault == 'before' else 1, len(self.backend.lines))
            self.assertEqual(0, journal._sequence)
            if self.backend.lines:
                self.assertNotIn(b'COMPLETED', self.backend.lines[0])

    def test_channel_uses_journal_interface_and_failed_append_closes_it(self):
        journal = self.journal()
        channel = Channel(plane='ci', run_id=RUN, principal=Principal('db.runtime',4105,1105,1105,42,'f'*64),
                          started=100.0, deadline=1900.0, clock=lambda:100.0, phase=lambda:'TEST', audit=journal)
        peer = MessageEvidence(4105,1105,1105,42,'f'*64,live_pidfd=True,fixed_real_effective_saved_ids=True,
                               no_capabilities_or_elevation=True,custody_profile_verified=True)
        raw = json.dumps(dict(version=1,run_id=RUN,request_seq=1,reference=event()['reference'],operation='read',correlation_id='inert-01')).encode()
        self.backend.fail = 'after'
        with self.assertRaisesRegex(Exception, '^AUDIT_UNAVAILABLE$'):
            channel.begin(raw, peer)
        self.assertTrue(channel.closed)
        self.assertIsNone(channel.pending)
        self.assertEqual(1, len(self.backend.lines))

    def test_serialization_cannot_clone_journal_sequence(self):
        journal = self.journal()
        for operation in [copy.copy, pickle.dumps]:
            with self.assertRaises(TypeError):
                operation(journal)

    def test_failure_callback_reentry_returns_disabled_without_deadlock_or_retry(self):
        for fault in ['before', 'after']:
            journal = self.journal()
            self.backend.fail = fault
            results = []
            def callback(code):
                results.append(code)
                try:
                    journal.append_and_sync(event())
                except AuditFailure as exc:
                    results.append(str(exc))
            journal.on_failure = callback
            def append():
                try:
                    journal.append_and_sync(event())
                except AuditFailure as exc:
                    results.append(str(exc))
            worker = threading.Thread(target=append, daemon=True)
            worker.start(); worker.join(timeout=2)
            self.assertFalse(worker.is_alive(), 'Failure callback deadlocked the journal')
            self.assertEqual(['AUDIT_JOURNAL_FAILED_OR_UNCERTAIN', 'AUDIT_JOURNAL_DISABLED',
                              'AUDIT_JOURNAL_FAILED_OR_UNCERTAIN'], results)
            self.assertEqual(0 if fault == 'before' else 1, len(self.backend.lines))
            self.assertEqual(0, journal._sequence)

    def test_other_writer_denied_while_failure_callback_is_still_running(self):
        journal = self.journal()
        self.backend.fail = 'after'
        entered, release = threading.Event(), threading.Event()
        results = []
        def callback(code):
            results.append(code); entered.set(); release.wait(timeout=2)
            raise RuntimeError('inert callback error')
        journal.on_failure = callback
        def append():
            try:
                journal.append_and_sync(event())
            except AuditFailure as exc:
                results.append(str(exc))
        worker = threading.Thread(target=append, daemon=True)
        worker.start()
        self.assertTrue(entered.wait(timeout=2))
        other = threading.Thread(target=append, daemon=True)
        other.start(); other.join(timeout=1)
        release.set(); worker.join(timeout=2)
        self.assertFalse(other.is_alive(), 'Disabled append waited for callback')
        self.assertFalse(worker.is_alive())
        self.assertEqual(1, results.count('AUDIT_JOURNAL_DISABLED'))
        self.assertEqual(2, results.count('AUDIT_JOURNAL_FAILED_OR_UNCERTAIN'))
        self.assertEqual(1, len(self.backend.lines))
        self.assertEqual(0, journal._sequence)

    def test_channel_closes_when_failure_callback_reenters_journal(self):
        journal = self.journal()
        channel = Channel(plane='ci', run_id=RUN, principal=Principal('db.runtime',4105,1105,1105,42,'f'*64),
                          started=100.0, deadline=1900.0, clock=lambda:100.0, phase=lambda:'TEST', audit=journal)
        peer = MessageEvidence(4105,1105,1105,42,'f'*64,live_pidfd=True,fixed_real_effective_saved_ids=True,
                               no_capabilities_or_elevation=True,custody_profile_verified=True)
        raw = json.dumps(dict(version=1,run_id=RUN,request_seq=1,reference=event()['reference'],operation='read',correlation_id='inert-01')).encode()
        self.backend.fail = 'after'
        results = []
        def callback(code):
            results.append(code)
            journal.append_and_sync(event())
        journal.on_failure = callback
        def begin():
            try:
                channel.begin(raw, peer)
            except Exception as exc:
                results.append(str(exc))
        worker = threading.Thread(target=begin, daemon=True)
        worker.start(); worker.join(timeout=2)
        self.assertFalse(worker.is_alive(), 'Channel failure propagation deadlocked')
        self.assertEqual(['AUDIT_JOURNAL_FAILED_OR_UNCERTAIN', 'AUDIT_UNAVAILABLE'], results)
        self.assertTrue(channel.closed)
        self.assertIsNone(channel.pending)
        self.assertEqual(1, len(self.backend.lines))

    @unittest.skipUnless(os.name != 'posix', 'This control is specifically the unsupported native Windows boundary.')
    def test_native_windows_backend_rejects_before_filesystem_open(self):
        with patch('audit_journal.os.open') as opening, self.assertRaisesRegex(AuditFailure, '^POSIX_AUDIT_BACKEND_UNAVAILABLE$'):
            PosixAppendFile(Path.cwd(), RUN)
        opening.assert_not_called()

    def backend_object(self):
        backend = PosixAppendFile.__new__(PosixAppendFile)
        backend._fd = 71;backend._directory_fd = 72;backend._failed = False
        backend._expected_size = 0;backend._identity = (1,2,1100)
        return backend

    def test_posix_append_short_writes_then_sync_via_inert_os_adapter(self):
        backend = self.backend_object()
        state = {'size':0,'parts':[]}
        def stat_result(fd):
            return SimpleNamespace(st_dev=1,st_ino=2,st_uid=1100,st_nlink=1,st_mode=0o100600,st_size=state['size'])
        def short_write(fd, data):
            part=data[:2];state['size']+=len(part);state['parts'].append(part);return len(part)
        with patch('audit_journal.os.fstat', side_effect=stat_result), patch('audit_journal.os.write', side_effect=short_write), patch('audit_journal.os.fsync') as sync:
            backend.append_and_fsync(b'inert\n')
        self.assertEqual(b'inert\n', b''.join(state['parts']))
        sync.assert_called_once_with(71)
        self.assertEqual(6, backend._expected_size)

    def test_posix_identity_and_fsync_faults_disable_backend(self):
        for fault in ['size','inode','owner','links','mode','zero-write','sync']:
            backend = self.backend_object()
            item = SimpleNamespace(st_dev=1,st_ino=2,st_uid=1100,st_nlink=1,st_mode=0o100600,st_size=0)
            for key,value in {'size':('st_size',1),'inode':('st_ino',3),'owner':('st_uid',1199),'links':('st_nlink',2),'mode':('st_mode',0o100644)}.items():
                if key==fault:setattr(item,value[0],value[1])
            with patch('audit_journal.os.fstat',return_value=item), patch('audit_journal.os.write',return_value=0 if fault=='zero-write' else 6), patch('audit_journal.os.fsync',side_effect=OSError() if fault=='sync' else None):
                with self.subTest(fault=fault), self.assertRaises(AuditFailure):backend.append_and_fsync(b'inert\n')
            self.assertTrue(backend._failed)
            with self.assertRaises(AuditFailure):backend.append_and_fsync(b'inert\n')

    def test_close_attempts_both_descriptors_when_first_close_fails(self):
        backend = self.backend_object()
        with patch('audit_journal.os.close',side_effect=[OSError(),None]) as closing, self.assertRaises(AuditFailure):
            backend.close()
        self.assertEqual([71,72],[call.args[0] for call in closing.call_args_list])
        self.assertIsNone(backend._fd);self.assertIsNone(backend._directory_fd)

    def test_journal_plane_is_sealed_independently_of_caller_event(self):
        journal = self.journal()
        with self.assertRaises(AuditFailure):
            journal.append_and_sync(event(reference=f'secret://local/database-app-rw/{RUN}/password'))
        self.assertEqual([], self.backend.lines)


if __name__ == '__main__':
    unittest.main(verbosity=2)
