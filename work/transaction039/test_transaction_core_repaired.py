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


if __name__=='__main__':unittest.main(verbosity=2)
