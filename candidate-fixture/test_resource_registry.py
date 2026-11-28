"""Portable registration/replay tests using exclusive memory storage and public synthetic identities."""
import copy
from dataclasses import asdict, replace
import hashlib
import json
import pickle
import threading
import unittest

from registry_records import (AcquisitionIntent, IdentityObservation, MAX_LOG, MAX_RECORD, MAX_RECORDS,
    PendingObservation, RegistryFailure, RunRegistration, _encode_record, replay_records)
from resource_registry import RegistrationWriter, inspect_existing_registry
from precheck import FixtureExecutionDisabled

REGISTRY = '1'*32
RUN = '2'*32


def run(plane='ci'):
    return RunRegistration(RUN,plane,'3'*32,100_000_000_000,1_900_000_000_000,1_000_000,2_800_000,'4'*64,'/public-fixture')


def intent(rid='5'*32):
    return AcquisitionIntent(RUN,rid,'private-leases',1102,f'/public-fixture/{RUN}/leases/initdb/private','INITDB')


def observation(rid='5'*32):
    return IdentityObservation(RUN,rid,'FILESYSTEM',1102,None,None,10,20,None,f'/public-fixture/{RUN}/leases/initdb/private','INITDB')


class MemorySession:
    def __init__(self,store,rid,created):
        self.store,self.registry_id,self.created_new = store,rid,created
        self.closed=False
    def read_bounded(self,maximum):
        if self.closed or len(self.store.files[self.registry_id])>maximum: raise RuntimeError('public read boundary')
        return self.store.files[self.registry_id]
    def append_and_sync(self,line,*,expected_size):
        if self.closed or not self.created_new: raise RuntimeError('session closed/read-only')
        old=self.store.files[self.registry_id]
        if len(old)!=expected_size: raise RuntimeError('size changed')
        self.store.calls.append(('before',expected_size,line))
        if self.store.fail=='before': raise RuntimeError('INERT-STORAGE-UNCERTAINTY')
        if self.store.fail=='partial':
            self.store.files[self.registry_id]=old+line[:len(line)//2]
            raise RuntimeError('INERT-STORAGE-UNCERTAINTY')
        self.store.files[self.registry_id]=old+line
        if self.store.hook:self.store.hook(line)
        if self.store.fail=='after': raise RuntimeError('INERT-STORAGE-UNCERTAINTY')
        self.store.calls.append(('memory-ack',expected_size,line))
    def close(self):
        with self.store.lock:
            self.closed=True; self.store.active.discard(self.registry_id)
        if self.store.close_fail:raise RuntimeError('INERT-CLOSE-UNCERTAINTY')


class MemoryStorage:
    def __init__(self):
        self.files={}; self.active=set(); self.lock=threading.Lock(); self.calls=[]
        self.fail=None; self.hook=None; self.close_fail=False
    def _open(self,rid,create):
        with self.lock:
            if rid in self.active or (create and rid in self.files) or (not create and rid not in self.files):
                raise RuntimeError('exclusive metadata ownership unavailable')
            if create:self.files[rid]=b''
            self.active.add(rid)
            return MemorySession(self,rid,create)
    def open_new(self,rid):return self._open(rid,True)
    def open_existing(self,rid):return self._open(rid,False)


class RegistryTests(unittest.TestCase):
    def writer(self,plane='ci'):
        self.store=MemoryStorage(); self.w=RegistrationWriter(REGISTRY,storage=self.store); self.w.register_run(run(plane)); return self.w
    def replay(self):return replay_records(self.store.files[REGISTRY],REGISTRY)

    def test_both_planes_intent_identity_partial_observation_retains_original_deadline(self):
        for plane in ('local','ci'):
            self.writer(plane); receipt=self.w.acquisition_intent(intent())
            self.assertEqual('NONE',receipt.effect_authority); self.assertEqual('NOT_VERIFIED',receipt.resource_existence)
            self.w.observe_identity(observation())
            self.w.record_pending(PendingObservation(RUN,'5'*32,'ACQUISITION_FAILED_OR_UNCERTAIN','CLEANUP_PENDING'))
            self.w.close(); result=inspect_existing_registry(REGISTRY,storage=self.store)
            self.assertEqual('VALID_PREFIX_PENDING_UNVERIFIED',result.disposition)
            self.assertEqual((RUN,),result.seen_run_ids); self.assertEqual(('5'*32,),result.registered_resource_ids)
            self.assertEqual(2_800_000,json.loads(result.original_run_json)['expires_at_unix_ms'])
            self.assertEqual('3'*32,json.loads(result.original_run_json)['clock_epoch_id'])
            self.assertTrue(result.pending_ownership); self.assertEqual('NONE_READ_ONLY_PENDING',result.recovery_authority)
            self.assertEqual([],list(result.supplied_identity_conflicts))

    def test_default_storage_and_effects_are_unavailable(self):
        with self.assertRaises(RegistryFailure):RegistrationWriter(REGISTRY)
        with self.assertRaises(RegistryFailure):inspect_existing_registry(REGISTRY)
        self.writer()
        with self.assertRaises(FixtureExecutionDisabled):self.w.execute_effect()

    def test_intent_is_stored_and_acknowledged_before_receipt_without_effect_callback(self):
        self.writer(); receipts=[]
        self.store.hook=lambda line:receipts.append((len(self.w.receipts),json.loads(line)['kind']))
        receipt=self.w.acquisition_intent(intent())
        self.assertEqual([(2,'resource.intent')],receipts)
        self.assertEqual(3,receipt.sequence); self.assertEqual('memory-ack',self.store.calls[-1][0])
        self.assertEqual('resource.intent',self.replay().safe_records[-1].kind)

    def test_observed_identity_cannot_precede_intent_or_reference_another_run(self):
        for value in (observation(),replace(observation(),run_id='9'*32)):
            self.writer()
            with self.assertRaises(RegistryFailure):self.w.observe_identity(value)
            self.assertTrue(self.w.disabled); self.assertEqual(2,len(self.replay().safe_records))

    def test_run_or_resource_reuse_and_deadline_renewal_disable_writer(self):
        for value in (run(),replace(run(),run_id='9'*32),replace(run(),expires_at_unix_ms=2_800_001)):
            self.writer()
            with self.assertRaises(RegistryFailure):self.w.register_run(value)
            self.assertEqual((RUN,),self.replay().seen_run_ids)
        self.writer(); self.w.acquisition_intent(intent())
        with self.assertRaises(RegistryFailure):self.w.acquisition_intent(replace(intent(),expected_owner_uid=1100))
        self.assertEqual(('5'*32,),self.replay().registered_resource_ids)

    def test_identity_conflict_is_retained_separately_without_overwriting_first_observation(self):
        self.writer(); self.w.acquisition_intent(intent()); self.w.observe_identity(observation())
        self.w.observe_identity(replace(observation(),inode=21,phase='CLEANUP_PENDING'))
        self.w.observe_identity(replace(observation(),observed_owner_uid=1100))
        result=self.replay(); self.assertEqual(('5'*32,),result.supplied_identity_conflicts)
        observed=[json.loads(x.payload_json) for x in result.safe_records if x.kind=='identity.observation']
        self.assertEqual([20,21,20],[x['inode'] for x in observed]); self.assertEqual([1102,1102,1100],[x['observed_owner_uid'] for x in observed])
        self.assertEqual('VALID_PREFIX_PENDING_UNVERIFIED',result.disposition)

    def test_phase_change_alone_is_not_a_different_observed_identity(self):
        self.writer(); self.w.acquisition_intent(intent()); self.w.observe_identity(observation())
        self.w.observe_identity(replace(observation(),phase='CLEANUP_PENDING'))
        self.assertEqual((),self.replay().supplied_identity_conflicts)

    def test_write_failure_before_partial_and_after_retention_preserves_bytes_and_no_retry(self):
        for fault in ('before','partial','after'):
            self.writer(); before=self.store.files[REGISTRY]; self.store.fail=fault
            with self.assertRaises(RegistryFailure):self.w.acquisition_intent(intent())
            retained=self.store.files[REGISTRY]; self.assertTrue(retained.startswith(before)); self.assertTrue(self.w.disabled)
            self.store.fail=None
            with self.assertRaises(RegistryFailure):self.w.record_pending(PendingObservation(RUN,None,'INTERRUPTED_RUN','CLEANUP_PENDING'))
            self.assertEqual(retained,self.store.files[REGISTRY])
            result=inspect_existing_registry(REGISTRY,storage=self.store); self.assertTrue(result.pending_ownership)
            self.assertEqual(('5'*32,) if fault=='after' else (),result.registered_resource_ids)
            self.assertEqual('DAMAGED_OR_UNCERTAIN_PENDING' if fault=='partial' else 'VALID_PREFIX_PENDING_UNVERIFIED',result.disposition)
            with self.assertRaises(RegistryFailure):RegistrationWriter(REGISTRY,storage=self.store)

    def test_header_uncertainty_never_recreates_or_truncates_existing_file(self):
        for fault in ('before','partial','after'):
            self.store=MemoryStorage(); self.store.fail=fault
            with self.assertRaises(RegistryFailure):RegistrationWriter(REGISTRY,storage=self.store)
            retained=self.store.files[REGISTRY]; self.store.fail=None
            with self.assertRaises(RegistryFailure):RegistrationWriter(REGISTRY,storage=self.store)
            self.assertEqual(retained,self.store.files[REGISTRY])
            result=inspect_existing_registry(REGISTRY,storage=self.store); self.assertTrue(result.pending_ownership)
            self.assertEqual((),result.seen_run_ids)

    def test_swallowed_reentrant_write_or_close_disables_outer_write(self):
        for close in (False,True):
            self.writer(); observed=[]
            def hook(line):
                try:
                    if close:self.w.close()
                    else:self.w.record_pending(PendingObservation(RUN,None,'INTERRUPTED_RUN','CLEANUP_PENDING'))
                except RegistryFailure as error:observed.append(str(error))
            self.store.hook=hook
            with self.assertRaises(RegistryFailure):self.w.acquisition_intent(intent())
            self.assertEqual(['REGISTRY_WRITER_REENTRY_DENIED'],observed); self.assertTrue(self.w.disabled)
            self.assertEqual(2,len(self.w.receipts)); self.assertEqual(3,len(self.replay().safe_records))

    def test_replay_empty_truncated_noncanonical_duplicate_unknown_and_chain_conflict_preserves_safe_prefix(self):
        self.writer(); self.w.acquisition_intent(intent()); lines=self.store.files[REGISTRY].splitlines(keepends=True)
        original=self.store.files[REGISTRY]
        bad=[]
        row=json.loads(lines[-1]); row['sequence']=99; bad.append(json.dumps(row).encode()+b'\n')
        row=json.loads(lines[-1]); row['previous_record_sha256']='f'*64; bad.append(json.dumps(row).encode()+b'\n')
        bad += [lines[-1][:-3],lines[-1].replace(b'"format":',b'"format":"LPFXREG1","format":',1),
                lines[-1].replace(b'"kind":"resource.intent"',b'"kind":"resource.intent","extra":"UNTRUSTED-NOT-FOR-OUTPUT"'),
                b' '+lines[-1],b'X'*(MAX_RECORD+1),b'\xff\n']
        for tail in bad:
            raw=b''.join(lines[:-1])+tail; result=replay_records(raw,REGISTRY)
            self.assertEqual('DAMAGED_OR_UNCERTAIN_PENDING',result.disposition); self.assertEqual(2,len(result.safe_records))
            self.assertEqual((RUN,),result.seen_run_ids); self.assertEqual((),result.registered_resource_ids)
            self.assertNotIn('UNTRUSTED',repr(result)); self.assertEqual(original,self.store.files[REGISTRY])
        self.assertEqual('DAMAGED_OR_UNCERTAIN_PENDING',replay_records(b'',REGISTRY).disposition)

    def test_complete_record_suffix_loss_never_claims_replay_tail_completeness_or_authority(self):
        self.writer(); self.w.acquisition_intent(intent()); original=self.store.files[REGISTRY]
        prefix=b''.join(original.splitlines(keepends=True)[:-1]); result=replay_records(prefix,REGISTRY)
        self.assertEqual('VALID_PREFIX_PENDING_UNVERIFIED',result.disposition)
        self.assertEqual('NOT_PROVEN_WITHOUT_INDEPENDENT_EXPECTED_TIP',result.tail_completeness)
        self.assertEqual('NONE',result.effect_authority); self.assertTrue(result.pending_ownership)

    def test_semantically_conflicting_validly_chained_record_does_not_pollute_prefix(self):
        self.writer(); self.w.acquisition_intent(intent()); original=self.store.files[REGISTRY]; last=self.replay().safe_records[-1]
        duplicate=json.loads(last.payload_json); duplicate['expected_owner_uid']=1100
        raw=original+_encode_record(REGISTRY,4,last.public_record_sha256,'resource.intent',duplicate)
        result=replay_records(raw,REGISTRY)
        self.assertEqual('DAMAGED_OR_UNCERTAIN_PENDING',result.disposition); self.assertEqual(3,len(result.safe_records))
        self.assertEqual(1102,json.loads(result.safe_records[-1].payload_json)['expected_owner_uid'])

    def test_closed_schema_rejects_foreign_types_without_custom_equality_or_deepcopy(self):
        class Foreign:
            def __eq__(self,other):raise AssertionError('custom equality')
            def __deepcopy__(self,memo):raise AssertionError('custom deepcopy')
        for field in run().__dataclass_fields__:
            store=MemoryStorage(); w=RegistrationWriter(REGISTRY,storage=store)
            with self.assertRaisesRegex(RegistryFailure,'^REGISTRY_WRITE_FAILED_OR_UNCERTAIN$'):w.register_run(replace(run(),**{field:Foreign()}))
        for field in intent().__dataclass_fields__:
            self.writer()
            with self.assertRaisesRegex(RegistryFailure,'^REGISTRY_WRITE_FAILED_OR_UNCERTAIN$'):self.w.acquisition_intent(replace(intent(),**{field:Foreign()}))
        for field in observation().__dataclass_fields__:
            self.writer(); self.w.acquisition_intent(intent())
            with self.assertRaisesRegex(RegistryFailure,'^REGISTRY_WRITE_FAILED_OR_UNCERTAIN$'):self.w.observe_identity(replace(observation(),**{field:Foreign()}))

    def test_every_payload_key_rejects_foreign_string_before_equality_and_storage(self):
        class ForeignKey(str):
            def __new__(cls,expected):
                obj=super().__new__(cls,'FOREIGN-'+expected); obj.expected=expected; obj.calls=0; return obj
            def __hash__(self):return hash(self.expected)
            def __eq__(self,other):self.calls+=1; return other==self.expected or str.__eq__(self,other)
            def __ne__(self,other):return not self.__eq__(other)
            def __deepcopy__(self,memo):return self
        for kind,value in [('run',run()),('intent',intent()),('identity',observation()),
                           ('pending',PendingObservation(RUN,'5'*32,'INTERRUPTED_RUN','CLEANUP_PENDING'))]:
            for field in value.__dataclass_fields__:
                with self.subTest(kind=kind,field=field):
                    store=MemoryStorage(); writer=RegistrationWriter(REGISTRY,storage=store)
                    if kind!='run':writer.register_run(run())
                    if kind in ('identity','pending'):writer.acquisition_intent(intent())
                    before=store.files[REGISTRY]; receipts=writer.receipts; key=ForeignKey(field)
                    payload={key if k==field else k:v for k,v in asdict(value).items()}; key.calls=0
                    method={'run':writer.register_run,'intent':writer.acquisition_intent,'identity':writer.observe_identity,'pending':writer.record_pending}[kind]
                    with self.assertRaises(RegistryFailure):method(payload)
                    self.assertEqual(0,key.calls); self.assertTrue(writer.disabled)
                    self.assertEqual(before,store.files[REGISTRY]); self.assertEqual(receipts,writer.receipts)
                    self.assertEqual('VALID_PREFIX_PENDING_UNVERIFIED',replay_records(before,REGISTRY).disposition)

    def test_plain_dictionary_payloads_roundtrip_all_four_kinds(self):
        store=MemoryStorage(); writer=RegistrationWriter(REGISTRY,storage=store)
        writer.register_run(asdict(run())); writer.acquisition_intent(asdict(intent()))
        writer.observe_identity(asdict(observation()))
        writer.record_pending(asdict(PendingObservation(RUN,'5'*32,'INTERRUPTED_RUN','CLEANUP_PENDING')))
        self.assertEqual(5,len(writer.receipts)); writer.close()
        result=inspect_existing_registry(REGISTRY,storage=store)
        self.assertEqual(5,len(result.safe_records)); self.assertEqual('VALID_PREFIX_PENDING_UNVERIFIED',result.disposition)

    def test_paths_are_lexical_declarations_and_wrong_roots_aliases_are_rejected(self):
        for path in ('/outside/private',f'/public-fixture/{RUN}/../private',f'/public-fixture/{RUN}//private','C:/private'):
            self.writer()
            with self.assertRaises(RegistryFailure):self.w.acquisition_intent(replace(intent(),declared_path=path))
        self.writer(); self.w.acquisition_intent(replace(intent(),family='mount-namespace-and-tmpfs',declared_path=f'/public-fixture/{RUN}'))
        self.assertEqual(('5'*32,),self.replay().registered_resource_ids)

    def test_process_and_logical_observation_shapes_preserve_supplied_metadata_only(self):
        for kind, values in [('PROCESS',dict(pid=42,process_start_ticks=7,device=None,inode=None,resolved_path_report=None)),
                             ('LOGICAL_RESOURCE',dict(pid=None,process_start_ticks=None,device=None,inode=None,resolved_path_report=None,native_resource_id='public-id:1'))]:
            self.writer(); self.w.acquisition_intent(replace(intent(),declared_path=None)); self.w.observe_identity(replace(observation(),kind=kind,**values))
            result=self.replay(); self.assertEqual('NONE',result.effect_authority); self.assertTrue(result.pending_ownership)
        self.writer(); self.w.acquisition_intent(intent())
        with self.assertRaises(RegistryFailure):self.w.observe_identity(replace(observation(),pid=42))

    def test_resource_and_observation_bounds_fail_closed(self):
        self.writer()
        for n in range(256):self.w.acquisition_intent(intent(f'{n:032x}'))
        with self.assertRaises(RegistryFailure):self.w.acquisition_intent(intent(f'{256:032x}'))
        self.assertEqual(256,len(self.replay().registered_resource_ids))
        self.writer(); self.w.acquisition_intent(intent())
        for n in range(8):self.w.observe_identity(observation())
        with self.assertRaises(RegistryFailure):self.w.observe_identity(observation())
        self.assertEqual(8,sum(x.kind=='identity.observation' for x in self.replay().safe_records))
        self.assertEqual('DAMAGED_OR_UNCERTAIN_PENDING',replay_records(b'X'*(MAX_LOG+1),REGISTRY).disposition)

    def test_record_count_exhaustion_preserves_final_receipt_and_pending_state(self):
        self.writer()
        for n in range(MAX_RECORDS-2):self.w.record_pending(PendingObservation(RUN,None,'RECONCILIATION_REQUIRED','CLEANUP_PENDING'))
        self.assertEqual(MAX_RECORDS,self.w.receipts[-1].sequence)
        retained=self.store.files[REGISTRY]
        with self.assertRaises(RegistryFailure):self.w.record_pending(PendingObservation(RUN,None,'RECONCILIATION_REQUIRED','CLEANUP_PENDING'))
        self.assertEqual(retained,self.store.files[REGISTRY]); self.assertTrue(self.replay().pending_ownership)

    def test_thread_contention_has_one_storage_owner_and_serialized_record_ids(self):
        store=MemoryStorage(); barrier=threading.Barrier(2); writers=[]; denied=[]
        def create():
            barrier.wait(timeout=2)
            try:writers.append(RegistrationWriter(REGISTRY,storage=store))
            except RegistryFailure:denied.append(True)
        threads=[threading.Thread(target=create) for _ in range(2)]
        for t in threads:t.start()
        for t in threads:t.join(timeout=4)
        self.assertFalse(any(t.is_alive() for t in threads)); self.assertEqual((1,1),(len(writers),len(denied)))
        writer=writers[0]; writer.register_run(run()); errors=[]
        def append(start):
            try:
                for n in range(start,start+16):writer.acquisition_intent(intent(f'{n:032x}'))
            except Exception as error:errors.append(type(error).__name__)
        threads=[threading.Thread(target=append,args=(i*16,)) for i in range(3)]
        for t in threads:t.start()
        for t in threads:t.join(timeout=4)
        self.assertFalse(any(t.is_alive() for t in threads)); self.assertEqual([],errors)
        result=replay_records(store.files[REGISTRY],REGISTRY); self.assertEqual(48,len(result.registered_resource_ids))
        self.assertEqual(list(range(1,51)),[r.sequence for r in result.safe_records])

    def test_active_reader_contention_closed_writer_and_close_uncertainty_never_clear_ownership(self):
        self.writer()
        with self.assertRaises(RegistryFailure):inspect_existing_registry(REGISTRY,storage=self.store)
        self.store.close_fail=True
        with self.assertRaises(RegistryFailure):self.w.close()
        self.assertTrue(self.w.disabled); self.store.close_fail=False
        result=inspect_existing_registry(REGISTRY,storage=self.store); self.assertTrue(result.pending_ownership)
        with self.assertRaises(RegistryFailure):RegistrationWriter(REGISTRY,storage=self.store)

    def test_writer_and_receipt_state_cannot_be_reset_by_copy_or_serialization(self):
        self.writer()
        for function in (copy.copy,copy.deepcopy,pickle.dumps):
            with self.assertRaises(TypeError):function(self.w)
        with self.assertRaises(Exception):self.w.receipts[-1].effect_authority='APPROVED'


if __name__=='__main__':unittest.main(verbosity=2)
