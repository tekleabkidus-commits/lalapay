"""Owned-memory storage and deterministic public transaction fault injection only."""
import ast
import copy
import hashlib
import json
from pathlib import Path
import pickle
import threading
import unittest

import transaction_coordinator as t


def ident(n):return f'{n:032x}'


def run(plane='ci'):
    return {'run_id':ident(2),'plane':plane,'clock_epoch_id':ident(3),'started_monotonic_ns':100_000_000_000,
        'deadline_monotonic_ns':1_900_000_000_000,'started_unix_ms':1_000_000,'expires_at_unix_ms':2_800_000,
        'public_profile_sha256':'a'*64,'contract_sha256':t.CONTRACT_SHA256,'owner_sha256':t.OWNER_SHA256}


def intent(n=1):return {'operation_id':ident(100+n),'resource_id':ident(200+n),'family':'private-leases','public_intent_sha256':'b'*64}
def confirmation(receipt):return {'operation_id':receipt.operation_id,'receipt_sha256':receipt.metadata_sha256}


class Clock:
    def __init__(self):self.now=200_000_000_000;self.epoch=ident(3);self.calls=0;self.fail_at=None;self.hook=None
    def __call__(self):
        self.calls+=1
        if self.calls==self.fail_at:raise RuntimeError('SYNTHETIC_CLOCK_UNAVAILABLE')
        if self.hook:self.hook()
        return {'clock_epoch_id':self.epoch,'monotonic_ns':self.now}


class OwnedMemoryStorage:
    """One retained pending run per store; no reset/resume/cleanup capability.

    requests, bytes, completed records and produced acknowledgments are separate.
    This models state retention in this Python object, not durable/independent stores.
    """
    def __init__(self):
        self.lock=threading.RLock();self.pending=None;self.seen_runs=set();self.active=False;self.opens=0
        self.records={s:[] for s in t.STREAMS};self.raw={s:b'' for s in t.STREAMS};self.requests=[];self.produced_acks=[]
        self.fail_stream=None;self.fault=None;self.fragment_size=None;self.hook=None;self.ack_hook=None
        self.close_fault=False;self.open_fault=None;self.created_new=True
    def open_new(self,namespace_id,run_metadata):
        with self.lock:
            self.opens+=1
            if self.pending is not None or self.active:raise RuntimeError('PENDING_OWNERSHIP_EXISTS')
            if self.open_fault=='before':raise RuntimeError('PUBLIC_OPEN_UNCERTAIN')
            value=json.loads(run_metadata)
            if value['run_id'] in self.seen_runs:raise RuntimeError('SEEN_RUN_REUSE')
            self.pending={'namespace_id':namespace_id,'original_run_metadata':bytes(run_metadata)}
            self.seen_runs.add(value['run_id']);self.active=True
            if self.open_fault=='after':raise RuntimeError('PUBLIC_OPEN_UNCERTAIN')
            return MemorySession(self,namespace_id,value['run_id'])


class MemorySession:
    def __init__(self,store,namespace_id,run_id):
        self.store=store;self.namespace_id=namespace_id;self.run_id=run_id
        self.owner_token=ident(900);self.store_id=ident(901);self.created_new=store.created_new;self.closed=False
    def append_and_acknowledge(self,stream,record,*,expected_sequence,previous_record_sha256):
        s=self.store
        with s.lock:
            if self.closed or not s.active or stream not in t.STREAMS:raise RuntimeError('NO_MEMORY_LEASE')
            p=json.loads(record)
            old=s.records[stream];previous=hashlib.sha256(old[-1]).hexdigest() if old else t.ZERO
            if (type(record) is not bytes or len(record)>t.MAX_RECORD or not record.endswith(b'\n')
                    or p['namespace_id']!=self.namespace_id or p['original_run']!=json.loads(s.pending['original_run_metadata'])
                    or p['stream']!=stream or expected_sequence!=len(old)+1 or p['sequence']!=expected_sequence
                    or previous_record_sha256!=previous or p['previous_record_sha256']!=previous):raise RuntimeError('MEMORY_RECORD_BINDING_INVALID')
            earlier={'journal':'membership','expected_tip':'journal','receipt_ack':'expected_tip'}.get(stream)
            if earlier and len(s.records[earlier])!=expected_sequence:raise RuntimeError('MEMORY_PREDECESSOR_MISSING')
            if stream in ('journal','expected_tip'):
                field='membership_record_sha256' if stream=='journal' else 'journal_record_sha256'
                if p['payload'][field]!=hashlib.sha256(s.records[earlier][-1]).hexdigest():raise RuntimeError('MEMORY_PREDECESSOR_HASH_INVALID')
            s.requests.append({'stream':stream,'record':record,'sequence':expected_sequence})
            fault=s.fault if s.fail_stream==stream else None
            if fault=='before':raise RuntimeError('PUBLIC_WRITE_UNCERTAIN')
            if fault in ('partial','short_ack'):
                count=max(1,len(record)//2);s.raw[stream]+=record[:count]
                if fault=='partial':raise RuntimeError('PUBLIC_PARTIAL_WRITE')
            else:
                count=len(record);fragment=s.fragment_size or count
                for offset in range(0,count,fragment):s.raw[stream]+=record[offset:offset+fragment]
                s.records[stream].append(record)
            if s.hook:s.hook(stream)
            if fault=='after_append':raise RuntimeError('PUBLIC_SYNC_OR_APPEND_UNCERTAIN')
            ack={'namespace_id':self.namespace_id,'run_id':self.run_id,'owner_token':self.owner_token,'store_id':self.store_id,
                'stream':stream,'sequence':expected_sequence,'previous_record_sha256':previous,
                'record_sha256':hashlib.sha256(record).hexdigest(),'bytes_appended':count,'status':'ACK_REPORTED'}
            s.produced_acks.append(ack.copy())
            if fault=='ack_lost':raise RuntimeError('PUBLIC_ACKNOWLEDGMENT_LOST')
            if fault=='wrong_ack':ack['record_sha256']='f'*64
            if s.ack_hook:ack=s.ack_hook(ack)
            return ack
    def close(self):
        with self.store.lock:
            if self.store.close_fault:raise RuntimeError('PUBLIC_CLOSE_UNCERTAIN')
            self.closed=True;self.store.active=False


class TransactionTests(unittest.TestCase):
    def create_owner(self,plane='ci'):
        self.store=OwnedMemoryStorage();self.clock=Clock()
        self.owner=t.TransactionCoordinator(ident(1),run(plane),storage=self.store,clock=self.clock)
        return self.owner
    def attempts(self):return [json.loads(x) for x in self.owner.snapshot().attempts]
    def assert_pending(self):
        p=self.owner.snapshot();self.assertTrue(p.pending_ownership);self.assertEqual('NONE',p.effect_authority)
        self.assertEqual('NONE',p.admission_authority);self.assertEqual('NOT_PROVEN',p.tip_independence)
        self.assertEqual(t.MISSING,p.missing_integrations);self.assertEqual('NOT_ADOPTED',p.source_adoption)
    def finish(self,n=1):
        receipt=self.owner.register_intent(intent(n));done=self.owner.confirm_receipt(confirmation(receipt));return receipt,done

    def test_both_planes_positive_order_hash_links_confirmation_and_original_deadline(self):
        for plane in ('local','ci'):
            self.create_owner(plane);receipt,done=self.finish()
            self.assertEqual(list(t.STREAMS),[r['stream'] for r in self.store.requests])
            a=self.attempts()[0];self.assertEqual(list(t.STREAMS),a['attempted_streams']);self.assertEqual(list(t.STREAMS),a['acknowledged_streams'])
            self.assertTrue(a['receipt_offered']);self.assertTrue(a['receipt_confirmed'])
            self.assertEqual(run(plane),json.loads(self.owner.snapshot().original_run_metadata));self.assertEqual({ident(2)},self.store.seen_runs)
            for stream in t.STREAMS:
                record=json.loads(self.store.records[stream][0]);self.assertEqual(run(plane),record['original_run'])
                self.assertEqual(1,record['sequence']);self.assertEqual(t.ZERO,record['previous_record_sha256'])
            self.assertEqual(hashlib.sha256(receipt.metadata).hexdigest(),receipt.metadata_sha256)
            self.assertEqual('NONE',done.effect_authority);self.assert_pending()

    def test_membership_and_seen_reservation_precede_journal_and_tip_acknowledgment(self):
        self.create_owner();observed=[]
        def inspect(stream):
            attempt=self.attempts()[0]
            observed.append((stream,list(attempt['attempted_streams']),list(attempt['acknowledged_streams']),set(self.store.seen_runs)))
        self.store.hook=inspect;self.finish()
        for i,(stream,attempted,acknowledged,seen) in enumerate(observed):
            self.assertEqual(list(t.STREAMS[:i+1]),attempted);self.assertEqual(list(t.STREAMS[:i]),acknowledged)
            self.assertEqual({ident(2)},seen)

    def test_short_internal_chunks_can_complete_but_short_reported_append_is_terminal(self):
        self.create_owner();self.store.fragment_size=3;self.finish()
        for stream in t.STREAMS:self.assertEqual(self.store.records[stream][0],self.store.raw[stream])
        self.create_owner();self.store.fail_stream='membership';self.store.fault='short_ack'
        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent())
        self.assertEqual([],self.attempts()[0]['acknowledged_streams']);self.assertGreater(len(self.store.raw['membership']),0)
        self.assertEqual([],self.store.records['membership']);self.assert_pending()

    def test_every_stream_write_cut_retains_attempted_and_acknowledged_facts_separately(self):
        for stream_index,stream in enumerate(t.STREAMS):
            for fault in ('before','partial','short_ack','after_append','ack_lost','wrong_ack'):
                with self.subTest(stream=stream,fault=fault):
                    self.create_owner();self.store.fail_stream=stream;self.store.fault=fault
                    with self.assertRaises(t.TransactionFailure):
                        receipt=self.owner.register_intent(intent())
                        self.owner.confirm_receipt(confirmation(receipt))
                    attempt=self.attempts()[0]
                    self.assertEqual(list(t.STREAMS[:stream_index+1]),attempt['attempted_streams'])
                    self.assertEqual(list(t.STREAMS[:stream_index]),attempt['acknowledged_streams'])
                    self.assertEqual(intent(),attempt['intent']);self.assertEqual(1,attempt['sequence'])
                    self.assertFalse(attempt['receipt_confirmed']);self.assertEqual('TERMINAL_UNCERTAIN_PENDING',self.owner.snapshot().state)
                    if fault=='before':self.assertEqual(b'',self.store.raw[stream])
                    elif fault in ('partial','short_ack'):
                        self.assertGreater(len(self.store.raw[stream]),0);self.assertLess(len(self.store.raw[stream]),len(attempt['attempted_records'][stream]))
                    else:self.assertEqual(attempt['attempted_records'][stream].encode(),self.store.raw[stream])
                    retained=copy.deepcopy(self.store.raw);requests=len(self.store.requests)
                    self.store.fault=None
                    for value in (intent(),dict(intent(),operation_id=ident(999)),intent(2)):
                        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(value)
                    self.assertEqual(retained,self.store.raw);self.assertEqual(requests,len(self.store.requests));self.assertEqual(1,self.owner.snapshot().sequence)
                    self.assert_pending()

    def test_lost_backend_ack_is_distinct_from_received_ack_and_tips_never_roll_back(self):
        self.create_owner();self.finish();before=dict(self.owner.snapshot().reported_stream_tips)
        self.store.fail_stream='expected_tip';self.store.fault='ack_lost'
        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent(2))
        a=self.attempts()[1];self.assertEqual(['membership','journal'],a['acknowledged_streams'])
        self.assertEqual(2,len(self.store.records['expected_tip']));self.assertEqual('expected_tip',self.store.produced_acks[-1]['stream'])
        after=dict(self.owner.snapshot().reported_stream_tips)
        self.assertEqual(before['expected_tip'],after['expected_tip']);self.assertNotEqual(before['journal'],after['journal'])
        self.assertEqual(before['receipt_ack'],after['receipt_ack']);self.assert_pending()

    def test_lost_caller_receipt_blocks_new_identity_and_preserves_original_offer(self):
        self.create_owner();receipt=self.owner.register_intent(intent());before=self.owner.snapshot()
        self.assertEqual('AWAITING_RECEIPT_CONFIRMATION',before.state)
        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent(2))
        a=self.attempts()[0];self.assertTrue(a['receipt_offered']);self.assertFalse(a['receipt_confirmed'])
        self.assertEqual(receipt.metadata_sha256,a['offered_receipt_sha256']);self.assertEqual(1,self.owner.snapshot().sequence)
        self.assertEqual(3,len(self.store.requests));self.assert_pending()

    def test_exact_confirmation_unblocks_only_next_metadata_intent_not_pending_run(self):
        self.create_owner();first,done=self.finish();second,done2=self.finish(2)
        self.assertEqual((1,2),(first.sequence,second.sequence));self.assertEqual('READY_FOR_PUBLIC_INTENT',self.owner.snapshot().state)
        for stream in t.STREAMS:
            self.assertEqual(hashlib.sha256(self.store.records[stream][0]).hexdigest(),json.loads(self.store.records[stream][1])['previous_record_sha256'])
        self.assertEqual('NONE',done2.admission_authority);self.assertTrue(self.store.pending);self.assert_pending()

    def test_duplicate_operation_resource_and_confirmation_are_not_retries(self):
        for value in (intent(),dict(intent(2),operation_id=intent()['operation_id']),dict(intent(2),resource_id=intent()['resource_id'])):
            self.create_owner();self.finish();before=copy.deepcopy(self.store.raw)
            with self.assertRaises(t.TransactionFailure):self.owner.register_intent(value)
            self.assertEqual(before,self.store.raw);self.assertEqual(1,self.owner.snapshot().sequence)
        self.create_owner();receipt,_=self.finish()
        with self.assertRaises(t.TransactionFailure):self.owner.confirm_receipt(confirmation(receipt))
        self.assertEqual(4,len(self.store.requests));self.assert_pending()

    def test_mismatched_confirmation_cannot_lower_or_replace_a_tip(self):
        for field,value in [('operation_id',ident(999)),('receipt_sha256','f'*64)]:
            self.create_owner();receipt=self.owner.register_intent(intent());p=confirmation(receipt);p[field]=value;before=copy.deepcopy(self.store.raw)
            with self.assertRaises(t.TransactionFailure):self.owner.confirm_receipt(p)
            self.assertEqual(before,self.store.raw);self.assertEqual([],self.store.records['receipt_ack']);self.assert_pending()

    def test_pending_store_rejects_reopen_new_namespace_or_new_run_after_close(self):
        self.create_owner();self.finish();self.owner.close();before=copy.deepcopy(self.store.raw)
        for namespace,value in [(ident(1),run()),(ident(9),run()),(ident(9),dict(run(),run_id=ident(99)))]:
            with self.assertRaises(t.TransactionFailure):t.TransactionCoordinator(namespace,value,storage=self.store,clock=Clock())
            self.assertEqual(before,self.store.raw);self.assertEqual({ident(2)},self.store.seen_runs)
        self.assertEqual('CLOSED_PENDING',self.owner.snapshot().state);self.assert_pending()


    def test_every_clock_cut_retains_only_preceding_received_acknowledgments(self):
        for cut in range(1,11):
            with self.subTest(cut=cut):
                store=OwnedMemoryStorage();clock=Clock();clock.fail_at=cut
                if cut<=2:
                    with self.assertRaises(t.TransactionFailure):t.TransactionCoordinator(ident(1),run(),storage=store,clock=clock)
                    self.assertEqual(cut==2,store.pending is not None);self.assertEqual([],store.requests)
                    continue
                self.store=store;self.clock=clock;self.owner=t.TransactionCoordinator(ident(1),run(),storage=store,clock=clock)
                with self.assertRaises(t.TransactionFailure):self.finish()
                count=(cut-2)//2
                a=self.attempts()[0];self.assertEqual(list(t.STREAMS[:count]),a['acknowledged_streams'])
                self.assertEqual(list(t.STREAMS[:count]),a['attempted_streams'])
                self.assertEqual(cut>=9,a['receipt_offered']);self.assertFalse(a['receipt_confirmed'])
                self.assertEqual(run(),json.loads(self.owner.snapshot().original_run_metadata));self.assert_pending()

    def test_epoch_expiry_backwards_clock_and_default_adapters_deny(self):
        for mode in ('epoch','deadline','backwards','before_start'):
            self.create_owner()
            if mode=='epoch':self.clock.epoch=ident(4)
            elif mode=='deadline':self.clock.now=run()['deadline_monotonic_ns']
            elif mode=='backwards':self.clock.now-=1
            else:self.clock.now=run()['started_monotonic_ns']-1
            with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent())
            self.assertEqual([],self.store.requests);self.assertEqual(1,self.owner.snapshot().sequence);self.assert_pending()
        for kwargs in ({},{'clock':Clock()},{'storage':OwnedMemoryStorage()}):
            with self.assertRaises(t.TransactionFailure):t.TransactionCoordinator(ident(1),run(),**kwargs)

    def test_open_and_close_uncertainty_never_clear_claim_or_enable_reopen(self):
        for cut in ('before','after','invalid_session'):
            store=OwnedMemoryStorage();store.open_fault=cut
            if cut=='invalid_session':store.created_new=False
            with self.assertRaises(t.TransactionFailure):t.TransactionCoordinator(ident(1),run(),storage=store,clock=Clock())
            self.assertEqual(cut!='before',store.pending is not None);self.assertEqual([],store.requests)
            if cut!='before':
                store.open_fault=None;store.created_new=True
                with self.assertRaises(t.TransactionFailure):t.TransactionCoordinator(ident(9),dict(run(),run_id=ident(8)),storage=store,clock=Clock())
        self.create_owner();self.finish();self.store.close_fault=True;self.owner.close()
        self.assertTrue(self.store.active);self.assertTrue(self.store.pending);self.assert_pending()
        kinds=[json.loads(x)['kind'] for x in self.owner.snapshot().events]
        self.assertIn('owner.close.uncertain',kinds);self.assertNotIn('owner.close.reported',kinds)
        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent(2))

    def test_queued_calls_after_failed_writer_never_acquire_new_id_or_append(self):
        self.create_owner();entered=threading.Event();release=threading.Event();outcomes=[]
        def fail(stream):
            entered.set()
            if not release.wait(3):raise RuntimeError('TEST_BARRIER_TIMEOUT')
            raise RuntimeError('PUBLIC_WRITER_FAILED')
        def call(n):
            try:self.owner.register_intent(intent(n));outcomes.append('unexpected_success')
            except t.TransactionFailure:outcomes.append('denied')
        self.store.hook=fail;first=threading.Thread(target=call,args=(1,));first.start()
        queued=[]
        try:
            self.assertTrue(entered.wait(3))
            queued=[threading.Thread(target=call,args=(n,)) for n in range(2,10)]
            for thread in queued:thread.start()
        finally:
            release.set()
            for thread in [first,*queued]:thread.join(3)
        self.assertTrue(all(not thread.is_alive() for thread in [first,*queued]))
        self.assertEqual(['denied']*9,outcomes);self.assertEqual(1,self.owner.snapshot().sequence)
        self.assertEqual(['membership'],[x['stream'] for x in self.store.requests]);self.assert_pending()

    def test_swallowed_reentry_latches_terminal_and_defers_close_until_hook_returns(self):
        for seam in ('storage','clock'):
            for operation in ('register','confirm','close'):
                self.create_owner();observed=[]
                def hook(*args):
                    try:
                        if operation=='register':self.owner.register_intent(intent(2))
                        elif operation=='confirm':self.owner.confirm_receipt({'operation_id':ident(1),'receipt_sha256':'a'*64})
                        else:self.owner.close()
                    except t.TransactionFailure:observed.append(self.store.active)
                if seam=='storage':self.store.hook=hook
                else:self.clock.hook=hook
                with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent())
                self.assertEqual([True],observed);self.assertFalse(self.store.active)
                self.assertEqual(['membership'] if seam=='storage' else [],self.attempts()[0]['acknowledged_streams'])
                self.assertEqual('TERMINAL_UNCERTAIN_PENDING',self.owner.snapshot().state);self.assert_pending()

    def test_sparse_foreign_keys_preflight_before_copy_equality_or_payload_hooks(self):
        callbacks=[]
        class Foreign:
            def __hash__(self):callbacks.append('hash');return 1
            def __eq__(self,other):callbacks.append('eq');return self is other
        def poison(valid):
            # Two colliding foreign keys plus deleted spare entries force sparse dict.copy paths.
            p={};keys=[Foreign(),Foreign()]
            for key in keys:p[key]=None
            for n in range(20):p['deleted'+str(n)]=None
            for n in range(20):del p['deleted'+str(n)]
            for k,v in list(valid.items())[2:]:p[k]=v
            callbacks.clear();return p
        for boundary in ('run','intent','confirmation','clock','ack'):
            for plane in ('local','ci'):
                with self.subTest(boundary=boundary,plane=plane):
                    self.create_owner(plane)
                    if boundary=='run':
                        store=OwnedMemoryStorage();clock=Clock();p=poison(run(plane))
                        with self.assertRaises(t.TransactionFailure):t.TransactionCoordinator(ident(1),p,storage=store,clock=clock)
                        self.assertEqual(0,clock.calls);self.assertEqual(0,store.opens)
                    elif boundary=='intent':
                        p=poison(intent());count=self.clock.calls
                        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(p)
                        self.assertEqual(count,self.clock.calls);self.assertEqual([],self.store.requests)
                    elif boundary=='confirmation':
                        receipt=self.owner.register_intent(intent());p=poison(confirmation(receipt));count=self.clock.calls
                        with self.assertRaises(t.TransactionFailure):self.owner.confirm_receipt(p)
                        self.assertEqual(count,self.clock.calls);self.assertEqual(3,len(self.store.requests))
                    elif boundary=='clock':
                        p=poison({'clock_epoch_id':ident(3),'monotonic_ns':200_000_000_000});self.owner._clock=lambda:p
                        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent())
                        self.assertEqual([],self.store.requests)
                    else:
                        self.store.ack_hook=poison
                        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent())
                        self.assertEqual([],self.attempts()[0]['acknowledged_streams'])
                    self.assertEqual([],callbacks)

    def test_wrong_types_and_fields_rejected_before_input_equality_or_storage_append(self):
        callbacks=[]
        class Foreign:
            def __eq__(self,other):callbacks.append('eq');raise AssertionError('FOREIGN_COMPARISON')
            def __str__(self):callbacks.append('str');raise AssertionError('FOREIGN_STRING')
        class Text(str):pass
        class Mapping(dict):pass
        for boundary,valid in [('run',run()),('intent',intent())]:
            for key in valid:
                for replacement in (Foreign(),True,None,Text(str(valid[key]))):
                    p=dict(valid);p[key]=replacement;self.create_owner();count=self.clock.calls
                    if boundary=='run':
                        store=OwnedMemoryStorage();clock=Clock()
                        with self.assertRaises(t.TransactionFailure):t.TransactionCoordinator(ident(1),p,storage=store,clock=clock)
                        self.assertEqual((0,0),(clock.calls,store.opens))
                    else:
                        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(p)
                        self.assertEqual(count,self.clock.calls);self.assertEqual([],self.store.requests)
                    self.assertEqual([],callbacks)
            for p in (Mapping(valid),dict(valid,extra=1),{k:v for k,v in valid.items() if k!=next(iter(valid))}):
                with self.assertRaises((ValueError,t.TransactionFailure)):
                    if boundary=='run':t.TransactionCoordinator(ident(1),p,storage=OwnedMemoryStorage(),clock=Clock())
                    else:t._intent(p)

    def test_every_ack_field_mismatch_and_foreign_value_cannot_become_received_fact(self):
        keys=('namespace_id','run_id','owner_token','store_id','stream','sequence','previous_record_sha256','record_sha256','bytes_appended','status')
        class Foreign:
            def __eq__(self,other):raise AssertionError('FOREIGN_COMPARISON')
        for key in keys:
            for mode in ('wrong_builtin','foreign','bool'):
                self.create_owner()
                def alter(ack):
                    p=dict(ack);p[key]=(ack[key]+1 if type(ack[key]) is int else 'invalid') if mode=='wrong_builtin' else Foreign() if mode=='foreign' else True
                    return p
                self.store.ack_hook=alter
                with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent())
                a=self.attempts()[0];self.assertEqual([],a['acknowledged_streams']);self.assertEqual({},a['reported_acknowledgments'])
                self.assertEqual(1,len(self.store.records['membership']));self.assert_pending()

    def test_retained_inputs_and_receipts_are_owned_and_cannot_authorize_effects(self):
        r=run();i=intent();store=OwnedMemoryStorage();owner=t.TransactionCoordinator(ident(1),r,storage=store,clock=Clock())
        receipt=owner.register_intent(i);before=owner.snapshot();r.clear();i.clear()
        self.assertEqual(before,owner.snapshot());self.assertEqual(run(),json.loads(before.original_run_metadata))
        for action in (lambda:copy.copy(owner),lambda:copy.deepcopy(owner),lambda:pickle.dumps(owner)):
            with self.assertRaises(TypeError):action()
        with self.assertRaises(AttributeError):receipt.sequence=99
        with self.assertRaises(t.TransactionExecutionUnavailable):owner.execute_effect(receipt)
        self.assertEqual('NOT_PROVEN',receipt.tip_independence);self.assertEqual('NONE',receipt.effect_authority)
        # Dropping the confirmation response cannot be observed after Python return.
        owner.confirm_receipt(confirmation(receipt))
        with self.assertRaises(t.TransactionFailure):owner.confirm_receipt(confirmation(receipt))
        self.assertEqual(4,len(store.requests));self.assertTrue(store.pending)

    def test_operation_bound_does_not_truncate_or_reset_prior_records(self):
        self.create_owner()
        for n in range(1,t.MAX_OPERATIONS+1):self.finish(n)
        before=copy.deepcopy(self.store.raw)
        with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent(t.MAX_OPERATIONS+1))
        self.assertEqual(before,self.store.raw);self.assertEqual(t.MAX_OPERATIONS,self.owner.snapshot().sequence)
        self.assertEqual(4*t.MAX_OPERATIONS,len(self.store.requests));self.assert_pending()

    def test_two_contenders_cannot_claim_same_owned_memory_pending_store(self):
        store=OwnedMemoryStorage();barrier=threading.Barrier(2);results=[]
        def create():
            barrier.wait(3)
            try:results.append(t.TransactionCoordinator(ident(1),run(),storage=store,clock=Clock()))
            except t.TransactionFailure:results.append(None)
        threads=[threading.Thread(target=create) for _ in range(2)]
        for thread in threads:thread.start()
        for thread in threads:thread.join(3)
        self.assertTrue(all(not thread.is_alive() for thread in threads))
        self.assertEqual(1,sum(x is not None for x in results));self.assertEqual(2,store.opens)
        self.assertEqual({ident(2)},store.seen_runs);self.assertTrue(store.pending)

    def test_candidate_has_only_declared_standard_library_imports(self):
        tree=ast.parse(Path(t.__file__).read_text(encoding='utf-8'))
        imports=set()
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):imports.update(x.name for x in node.names)
            elif isinstance(node,ast.ImportFrom):imports.add(node.module)
        self.assertEqual({'dataclasses','hashlib','json','threading','typing'},imports)

    def test_process_control_interruptions_latch_terminal_before_propagation(self):
        for error in (KeyboardInterrupt,SystemExit):
            for seam in ('storage','clock'):
                with self.subTest(error=error.__name__,seam=seam):
                    self.create_owner()
                    def interrupt(*args):raise error()
                    if seam=='storage':self.store.hook=interrupt
                    else:self.clock.hook=interrupt
                    with self.assertRaises(error):self.owner.register_intent(intent())
                    self.assertEqual('TERMINAL_UNCERTAIN_PENDING',self.owner.snapshot().state)
                    self.assertFalse(self.store.active);self.assert_pending()
                    self.store.hook=None;self.clock.hook=None;count=len(self.store.requests)
                    with self.assertRaises(t.TransactionFailure):self.owner.register_intent(intent(2))
                    self.assertEqual(count,len(self.store.requests));self.assertEqual(1,self.owner.snapshot().sequence)

    def test_constructor_and_close_interruptions_retain_pending_ownership(self):
        for error in (KeyboardInterrupt,SystemExit):
            store=OwnedMemoryStorage();clock=Clock()
            def interrupt_second():
                if clock.calls==2:raise error()
            clock.hook=interrupt_second
            with self.assertRaises(error):t.TransactionCoordinator(ident(1),run(),storage=store,clock=clock)
            self.assertTrue(store.pending);self.assertFalse(store.active);self.assertEqual({ident(2)},store.seen_runs)
            self.create_owner()
            def close_interrupt():raise error()
            self.owner._session.close=close_interrupt
            with self.assertRaises(error):self.owner.close()
            kinds=[json.loads(x)['kind'] for x in self.owner.snapshot().events]
            self.assertIn('owner.close.uncertain',kinds);self.assertEqual('CLOSED_PENDING',self.owner.snapshot().state)
            self.assert_pending()


if __name__=='__main__':unittest.main(verbosity=2)
