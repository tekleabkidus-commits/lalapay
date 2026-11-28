"""Lossless integration with actual accepted inert producers; memory backend only."""
import base64
import copy
from dataclasses import FrozenInstanceError,replace
from datetime import datetime,timezone
import json
import pickle
import threading
import unittest

from audit_catalog import CatalogContext,CatalogLaunch,CatalogResource
from native_metadata import NativeMetadataController
from producer_events import BEGIN,PENDING,validate_event
from producer_journal import BoundProducerSink,ProducerJournal,ProducerJournalFailure,SCOPE
from precheck import CONTRACT_SHA256,FixtureExecutionDisabled
from protocol import Channel,MessageEvidence,Principal,SOCKET_UIDS
from run_lifecycle import DisabledRunController,RunRegistry
from test_native_metadata import plan,InertAdapter
from test_run_lifecycle import descriptor,raw_record,InertEffects


class MemoryBackend:
    def __init__(self):self.lines=[];self.fail=None;self.hook=None
    def append_and_fsync(self,line):
        if self.fail=='before':raise RuntimeError('INERT-NOT-FOR-OUTPUT')
        self.lines.append(bytes(line))
        if self.hook:self.hook(line)
        if self.fail=='after':raise RuntimeError('INERT-NOT-FOR-OUTPUT')


class CaptureSink:
    def __init__(self,sink,events):self.sink=sink;self.events=events
    def append_and_sync(self,event):
        self.events.append((self.sink._producer_id,dict(event)))
        self.sink.append_and_sync(event)


def catalog_context(p):
    return CatalogContext(p.plane,p.run_id,p.contract_sha256,p.expires_at_unix_ms,p.launcher_pid,p.launcher_start_ticks,
                          tuple(CatalogLaunch(x.consumer,x.launch_id,x.lease.resource_id,x.family.resource_id) for x in p.launches),
                          tuple(CatalogResource(x.resource_id,x.kind,x.owner_uid) for x in p.resources))


def lifecycle_event(**changes):
    e={'scope':'INERT_LIFECYCLE_NO_MATERIAL_ISSUANCE','run_id':'a'*32,'plane':'ci','contract_sha256':CONTRACT_SHA256,
       'phase':'PRECHECK','operation':'phase.leave','outcome':'INERT_ATTEMPT_NO_ISSUANCE','sequence':1,
       'last_valid_monotonic':100.0,'last_valid_unix_ms':1_000_000}
    e.update(changes);return e


class ProducerJournalTests(unittest.TestCase):
    def journal(self,**changes):
        self.p=plan()
        if changes.get('plane')=='local':
            self.p=replace(self.p,plane='local',launches=tuple(replace(x,expected=replace(x.expected,plane='local')) for x in self.p.launches))
        self.context=catalog_context(self.p)
        self.principals=tuple(Principal(name,4000+uid,uid,uid,42,'f'*64) for name,uid in SOCKET_UIDS.items())
        self.now=100.0;self.backend=MemoryBackend();self.failures=[]
        self.j=ProducerJournal(self.context,principals=self.principals,clock=lambda:self.now,
                               utc_clock=changes.get('utc_clock',lambda:datetime(2026,9,9,tzinfo=timezone.utc)),
                               backend=changes.get('backend',self.backend),on_failure=changes.get('on_failure',self.failures.append))
        return self.j

    def channel(self,consumer,phase,events=None):
        principal=next(p for p in self.principals if p.consumer==consumer)
        sink=self.j.sink('protocol.'+consumer)
        if events is not None:sink=CaptureSink(sink,events)
        channel=Channel(plane=self.p.plane,run_id=self.p.run_id,principal=principal,started=100.0,deadline=1900.0,
                        clock=lambda:self.now,phase=phase,audit=sink)
        peer=MessageEvidence(principal.pid,principal.uid,principal.gid,principal.start_ticks,principal.executable_sha256,
                             live_pidfd=True,fixed_real_effective_saved_ids=True,no_capabilities_or_elevation=True,custody_profile_verified=True)
        return channel,peer

    def exchange(self,channel,peer,namespace,item='password'):
        request=dict(version=1,run_id=self.p.run_id,request_seq=channel.next_sequence,
                     reference=self.context.reference(namespace,item),operation='read',correlation_id=f'inert-{channel.next_sequence}')
        channel.begin(json.dumps(request).encode(),peer)
        response={k:v for k,v in request.items() if k!='operation'}
        response.update(outcome='OK',value=base64.b64encode(b'INERT').decode())
        self.assertEqual(b'INERT',channel.finish_inert_exchange(json.dumps(response).encode()))

    def integration(self,plane):
        j=self.journal(plane=plane);events=[]
        run=DisabledRunController(descriptor(plane=plane),registry=RunRegistry(),clock=lambda:self.now,wall_clock_ms=lambda:1_000_000,
                                  audit=CaptureSink(j.sink('lifecycle'),events),effects=InertEffects())
        native=NativeMetadataController(self.p,clock=lambda:self.now,wall_clock_ms=lambda:1_000_000,phase=lambda:run.phase,
                                        audit=CaptureSink(j.sink('native'),events),adapter=InertAdapter(self.p))
        tickets={}
        from object_format import CLASSES
        for phase in ['AUDIT_READY','ROOT_READY','CERTIFICATE_ISSUE','INITDB','TLS_START','TLS_VERIFIED','PROVISION']:
            run.advance(phase)
            if phase in ['CERTIFICATE_ISSUE','INITDB']:
                for key in CLASSES:
                    if key[0].startswith('database-tls-')==(phase=='CERTIFICATE_ISSUE'):
                        t=run.reserve_object(*key);run.stage_unverified(t,raw_record(t));tickets[key]=t
            for launch in self.p.launches:
                if launch.phase==phase:
                    run.inspect_unverified(tickets[(launch.expected.namespace,launch.expected.item)],launch.consumer)
                    native.publish(launch);native.launch(launch)
                    if launch.consumer!='tls.server':native.retire(launch)
        admin,admin_peer=self.channel('db.provision',lambda:run.phase,events)
        for ns,item in [('database-bootstrap','password')]+[('database-role-verifier',x) for x in ['app_rw','app_migrate','app_ro']]:
            self.exchange(admin,admin_peer,ns,item)
        migrate,migrate_peer=self.channel('db.migrate',lambda:run.phase,events)
        self.exchange(migrate,migrate_peer,'database-app-migrate')
        run.advance('TEST');native.check_boundary()
        self.exchange(migrate,migrate_peer,'database-app-migrate')
        for consumer,ns in [('db.runtime','database-app-rw'),('db.readonly','database-app-ro')]:
            ch,peer=self.channel(consumer,lambda:run.phase,events)
            self.exchange(ch,peer,ns);self.exchange(ch,peer,ns)
        run.begin_teardown();self.exchange(admin,admin_peer,'database-bootstrap')
        native.retire(self.p.launches[2]);run.revoke();native.revoke();native.cleanup();run.finish_cleanup()
        rows=[json.loads(x) for x in self.backend.lines]
        self.assertEqual(events,[(x['producer_id'],x['original_event']) for x in rows])
        self.assertEqual(list(range(1,len(rows)+1)),[x['journal_global_id'] for x in rows])
        self.assertTrue(all(x['scope']==SCOPE for x in rows));self.assertTrue(all(len(x)<=4096 and x.endswith(b'\n') for x in self.backend.lines))
        self.assertTrue(any(x['original_event']['operation']=='object.inspect' for x in rows))
        self.assertFalse(any(x['original_event']['operation'] in ['decrypt_object','encrypt_object','native.identity'] for x in rows))
        native_rows=[x for x in rows if x['producer_family']=='native']
        self.assertTrue(any(x['original_event'].get('uid')==1101 for x in native_rows))
        self.assertTrue(all(x['meaning']['actor']=='NOT_ADDED' for x in rows))
        self.assertEqual('INERT_NATIVE_CLEANUP_ACKNOWLEDGED',native.status)
        self.assertTrue(any(x['original_event']['outcome']=='INERT_SUBSET_ACKNOWLEDGED_NOT_RUN_DESTROYED' for x in rows))
        for x in rows:
            if x['producer_family']=='protocol':
                self.assertIsNone(x['producer_attempt_id']);self.assertEqual(x['original_event']['sequence'],x['protocol_request_id'])
            else:self.assertIsNone(x['protocol_request_id']);self.assertEqual(x['original_event']['sequence'],x['producer_attempt_id'])
        with self.assertRaises(FixtureExecutionDisabled):j.issue_material()

    def test_actual_three_producer_integration_preserves_every_original_event_losslessly(self):
        for plane in ['local','ci']:
            with self.subTest(plane=plane):self.integration(plane)

    def test_defaults_and_unknown_bindings_never_create_a_backend_or_authority(self):
        j=self.journal(backend=None)
        with self.assertRaises(ProducerJournalFailure):j.sink('unknown')
        with self.assertRaises(ProducerJournalFailure):j.sink('lifecycle').append_and_sync(lifecycle_event())
        self.assertTrue(j.disabled);self.assertEqual([],self.backend.lines)

    def test_extra_fields_wrong_scope_type_and_fake_canonical_operations_fail_before_backend(self):
        for changes in [dict(value='INERT-NO-ECHO'),dict(ciphertext='INERT'),dict(actor='supervisor'),dict(sequence=True),
                        dict(scope='QUALIFIED'),dict(run_id='b'*32),dict(plane='local'),dict(operation='decrypt_object'),
                        dict(outcome='COMPLETED'),dict(last_valid_monotonic=10**400)]:
            j=self.journal()
            with self.subTest(changes=changes),self.assertRaisesRegex(ProducerJournalFailure,'^PRODUCER_JOURNAL_FAILED_OR_UNCERTAIN$'):
                j.sink('lifecycle').append_and_sync(lifecycle_event(**changes))
            self.assertEqual([],self.backend.lines);self.assertTrue(j.disabled)

    def test_attempt_ids_start_fresh_reject_reuse_and_preserve_explicit_gaps(self):
        j=self.journal();sink=j.sink('lifecycle');sink.append_and_sync(lifecycle_event())
        sink.append_and_sync(lifecycle_event(sequence=3))
        rows=[json.loads(x) for x in self.backend.lines]
        self.assertEqual([1,2],[x['journal_global_id'] for x in rows])
        self.assertEqual([1,3],[x['producer_attempt_id'] for x in rows])
        self.assertEqual([0,1],[x['unobserved_producer_attempts_before'] for x in rows])
        with self.assertRaises(ProducerJournalFailure):sink.append_and_sync(lifecycle_event(sequence=3))
        j=self.journal()
        with self.assertRaises(ProducerJournalFailure):j.sink('lifecycle').append_and_sync(lifecycle_event(sequence=2))

    def test_protocol_request_ids_are_distinct_from_global_and_attempt_ids(self):
        j=self.journal();ch,peer=self.channel('db.runtime',lambda:'TEST')
        self.exchange(ch,peer,'database-app-rw');self.exchange(ch,peer,'database-app-rw')
        rows=[json.loads(x) for x in self.backend.lines]
        self.assertEqual([1,1,2,2],[x['protocol_request_id'] for x in rows])
        self.assertEqual([1,2,3,4],[x['journal_global_id'] for x in rows])
        self.assertTrue(all(x['producer_attempt_id'] is None for x in rows))
        self.assertEqual(['METADATA_BEFORE_STORE_ACCESS','RESPONSE_VALIDATED_PENDING_FINAL_CHECKS']*2,[x['request_audit_stage'] for x in rows])

    def test_protocol_replay_wrong_peer_and_mismatched_pending_are_terminal(self):
        for fault in ['duplicate','pending-first','reference','correlation','peer']:
            j=self.journal();principal=next(p for p in self.principals if p.consumer=='db.runtime');sink=j.sink('protocol.db.runtime')
            e=dict(run_id=self.p.run_id,consumer=principal.consumer,pid=principal.pid,uid=principal.uid,phase='TEST',
                   reference=self.context.reference('database-app-rw','password'),sequence=1,correlation_id='inert',
                   **{'class':'postgresql-connection-credential'},observed_monotonic=100.0,operation='read',outcome=BEGIN)
            if fault not in ['pending-first','peer']:sink.append_and_sync(e)
            bad=dict(e,outcome=PENDING if fault!='duplicate' else BEGIN)
            if fault=='reference':bad['reference']=self.context.reference('database-app-ro','password')
            if fault=='correlation':bad['correlation_id']='different'
            if fault=='peer':bad['pid']+=1
            with self.assertRaises(ProducerJournalFailure):sink.append_and_sync(bad)
            self.assertTrue(j.disabled)

    def test_backend_failure_before_after_and_post_clock_failure_never_resume(self):
        for fault in ['before','after','clock']:
            j=self.journal();sink=j.sink('lifecycle')
            if fault=='clock':self.backend.hook=lambda line:setattr(self,'now',float('nan'))
            else:self.backend.fail=fault
            with self.assertRaises(ProducerJournalFailure):sink.append_and_sync(lifecycle_event())
            retained=list(self.backend.lines);self.now=100.0;self.backend.fail=None;self.backend.hook=None
            with self.assertRaisesRegex(ProducerJournalFailure,'^PRODUCER_JOURNAL_DISABLED$'):sink.append_and_sync(lifecycle_event(sequence=2))
            self.assertEqual(retained,self.backend.lines);self.assertEqual(1,len(self.failures))
            self.assertEqual(1,j._global_sequence)

    def test_failure_callback_reentry_returns_disabled_without_deadlock(self):
        j=self.journal();sink=j.sink('lifecycle');self.backend.fail='after';results=[]
        def notify(code):
            results.append(code)
            try:sink.append_and_sync(lifecycle_event(sequence=2))
            except ProducerJournalFailure as exc:results.append(str(exc))
        j._on_failure=notify
        def append():
            try:sink.append_and_sync(lifecycle_event())
            except ProducerJournalFailure as exc:results.append(str(exc))
        worker=threading.Thread(target=append,daemon=True);worker.start();worker.join(timeout=2)
        self.assertFalse(worker.is_alive())
        self.assertEqual(['PRODUCER_JOURNAL_FAILED_OR_UNCERTAIN','PRODUCER_JOURNAL_DISABLED','PRODUCER_JOURNAL_FAILED_OR_UNCERTAIN'],results)
        self.assertEqual(1,len(self.backend.lines))

    def test_backend_reentry_is_rejected_and_uncertainty_preserved(self):
        j=self.journal();sink=j.sink('lifecycle')
        self.backend.hook=lambda line:sink.append_and_sync(lifecycle_event(sequence=2))
        with self.assertRaises(ProducerJournalFailure):sink.append_and_sync(lifecycle_event())
        self.assertTrue(j.disabled);self.assertEqual(1,len(self.backend.lines))

    def test_three_real_channel_threads_share_one_serialized_global_journal(self):
        j=self.journal();errors=[]
        def run(consumer,namespace):
            try:
                ch,peer=self.channel(consumer,lambda:'TEST')
                for _ in range(8):self.exchange(ch,peer,namespace)
            except Exception as exc:errors.append(type(exc).__name__)
        workers=[threading.Thread(target=run,args=pair) for pair in [('db.runtime','database-app-rw'),('db.migrate','database-app-migrate'),('db.readonly','database-app-ro')]]
        for w in workers:w.start()
        for w in workers:w.join(timeout=3);self.assertFalse(w.is_alive())
        self.assertEqual([],errors)
        rows=[json.loads(x) for x in self.backend.lines]
        self.assertEqual(list(range(1,49)),[x['journal_global_id'] for x in rows])
        for consumer in ['db.runtime','db.migrate','db.readonly']:
            self.assertEqual([n for n in range(1,9) for _ in range(2)], [x['protocol_request_id'] for x in rows if x['producer_id']=='protocol.'+consumer])

    def test_clock_and_global_exhaustion_deny_before_backend(self):
        for fault in ['backward','huge','utc','exhaustion']:
            j=self.journal(utc_clock=lambda:'invalid') if fault=='utc' else self.journal()
            if fault=='backward':self.now=99.0
            if fault=='huge':self.now=10**400
            if fault=='exhaustion':j._global_sequence=2**64-1
            with self.assertRaises(ProducerJournalFailure):j.sink('lifecycle').append_and_sync(lifecycle_event())
            self.assertEqual([],self.backend.lines)

    def test_sealed_sink_and_journal_cannot_be_cloned_or_rebound(self):
        j=self.journal();sink=j.sink('lifecycle')
        with self.assertRaises(FrozenInstanceError):sink._family='native'
        for value in [j,sink]:
            for operation in [copy.copy,copy.deepcopy,pickle.dumps]:
                with self.assertRaises(TypeError):operation(value)
        forged=BoundProducerSink(j,'lifecycle','lifecycle',None)
        with self.assertRaises(ProducerJournalFailure):forged.append_and_sync(lifecycle_event())
        self.assertEqual([],self.backend.lines)

    def sample(self,family):
        if family=='lifecycle':return 'lifecycle',lifecycle_event()
        if family=='protocol':
            p=next(x for x in self.principals if x.consumer=='db.runtime')
            return 'protocol.db.runtime',dict(run_id=self.p.run_id,consumer=p.consumer,pid=p.pid,uid=p.uid,phase='TEST',
                   reference=self.context.reference('database-app-rw','password'),sequence=1,correlation_id='inert',
                   **{'class':'postgresql-connection-credential'},observed_monotonic=100.0,operation='read',outcome=BEGIN)
        n=self.p.launches[0]
        return 'native',dict(scope='INERT_NATIVE_METADATA_NO_LEASE_OR_PROCESS',run_id=self.p.run_id,plane='ci',
                            contract_sha256=CONTRACT_SHA256,phase='CERTIFICATE_ISSUE',operation='lease.publish',
                            outcome='INERT_PENDING_BEFORE_ADAPTER_NO_MATERIAL',sequence=1,last_valid_monotonic=100.0,
                            last_valid_unix_ms=1_000_000,launch_id=n.launch_id,consumer=n.consumer,uid=n.uid,
                            reference=n.expected.reference,class_id=n.expected.class_id,resource_id=n.lease.resource_id,
                            resource_kind='lease')

    def test_each_family_rejects_missing_unknown_fields_and_scalar_subclasses(self):
        class Foreign(str):
            calls=0
            def __eq__(self,other):Foreign.calls+=1;return True
            def __ne__(self,other):Foreign.calls+=1;return False
            __hash__=str.__hash__
        for family in ['protocol','lifecycle','native']:
            self.journal();_,sample=self.sample(family)
            cases=[dict(sample,**{key:'INERT-EXTRA'}) for key in ['value','raw_packet','claimed_actor','canonical_operation']]
            cases += [{key:value for key,value in sample.items() if key!=missing} for missing in sample]
            for key,value in sample.items():
                cases.append(dict(sample,**{key:Foreign('INERT-FOREIGN') if type(value)is str else True}))
            for bad in cases:
                j=self.journal();sink_id,_=self.sample(family);Foreign.calls=0
                with self.subTest(family=family),self.assertRaises(ProducerJournalFailure):j.sink(sink_id).append_and_sync(bad)
                self.assertEqual([],self.backend.lines);self.assertEqual(0,Foreign.calls)

    def test_nested_context_and_principal_binding_types_reject_before_comparison(self):
        class Foreign(str):
            calls=0
            def __eq__(self,other):Foreign.calls+=1;return True
            def __ne__(self,other):Foreign.calls+=1;return False
            __hash__=str.__hash__
        self.journal()
        for field in ['resource_id','kind','owner_uid']:
            Foreign.calls=0
            bad=replace(self.context,resources=(replace(self.context.resources[0],**{field:Foreign('INERT-FOREIGN')}),)+self.context.resources[1:])
            with self.assertRaises(ProducerJournalFailure):ProducerJournal(bad,principals=self.principals,clock=lambda:100.0)
            self.assertEqual(0,Foreign.calls)
        for field in ['consumer','pid','uid','gid','start_ticks','executable_sha256']:
            Foreign.calls=0
            bad=(replace(self.principals[0],**{field:Foreign('INERT-FOREIGN')}),)+self.principals[1:]
            with self.assertRaises(ProducerJournalFailure):ProducerJournal(self.context,principals=bad,clock=lambda:100.0)
            self.assertEqual(0,Foreign.calls)

    def test_other_writers_are_disabled_during_failure_callback(self):
        j=self.journal();sink=j.sink('lifecycle');self.backend.fail='after'
        entered,release=threading.Event(),threading.Event();results=[]
        def callback(code):entered.set();release.wait(timeout=2)
        j._on_failure=callback
        def append():
            try:sink.append_and_sync(lifecycle_event())
            except ProducerJournalFailure as exc:results.append(str(exc))
        writer=threading.Thread(target=append,daemon=True);writer.start();self.assertTrue(entered.wait(timeout=2))
        other=threading.Thread(target=append,daemon=True);other.start();other.join(timeout=1)
        release.set();writer.join(timeout=2)
        self.assertFalse(other.is_alive());self.assertFalse(writer.is_alive())
        self.assertEqual(1,results.count('PRODUCER_JOURNAL_DISABLED'))
        self.assertEqual(1,len(self.backend.lines))

    def test_native_cleanup_cannot_bypass_terminal_journal_failure(self):
        j=self.journal()
        native=NativeMetadataController(self.p,clock=lambda:100.0,wall_clock_ms=lambda:1_000_000,phase=lambda:'CERTIFICATE_ISSUE',
                                        audit=j.sink('native'),adapter=InertAdapter(self.p))
        self.backend.fail='after'
        with self.assertRaises(Exception):native.publish(self.p.launches[0])
        retained=list(self.backend.lines);self.backend.fail=None
        with self.assertRaises(Exception):native.cleanup()
        self.assertEqual('CLEANUP_PENDING',native.status)
        self.assertEqual(retained,self.backend.lines)

    def test_wrong_native_resource_and_owner_context_are_not_silently_rewritten(self):
        for changes in [dict(uid=1100),dict(resource_id='f'*32),dict(resource_kind='network'),dict(launch_id='f'*32)]:
            j=self.journal();sink_id,e=self.sample('native');e.update(changes)
            with self.assertRaises(ProducerJournalFailure):j.sink(sink_id).append_and_sync(e)
            self.assertEqual([],self.backend.lines)


if __name__=='__main__':unittest.main(verbosity=2)
