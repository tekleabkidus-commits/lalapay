import copy
from dataclasses import FrozenInstanceError
import hashlib
import json
import threading
import unittest
from unittest.mock import patch
import watchdog_controller as w
import watchdog_journal as j
from test_watchdog_controller import Seams,run,inventory,ident,data,FAILURE_ACTIONS


def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii')
def digest(raw):return hashlib.sha256(raw).hexdigest()
def binding():return dict(composition_id=ident(800),journal_id=ident(801),controller_code_sha256='a'*64,composition_profile_sha256='b'*64)


class Memory:
    def __init__(self):self.calls=[];self.retained=[];self.produced=[];self.hook=None;self.after=None;self.trace=[]
    def append(self,raw):
        self.calls.append(raw);self.trace.append('append.invoked')
        if self.hook:self.hook(self,raw)
        self.retained.append(raw);record=json.loads(raw)
        ack=dict(composition_id=record['composition']['composition_id'],journal_id=record['composition']['journal_id'],
            journal_sequence=record['journal_sequence'],record_sha256=digest(raw),outcome='APPEND_ACK_REPORTED')
        self.produced.append(copy.deepcopy(ack))
        if self.after:self.after(self,ack)
        self.trace.append('append.returned');return ack


class Fixture:
    def __init__(self,plane='local',inv=None):
        self.seams=Seams(run(plane),inv);self.memory=Memory();self.time=dict(epoch_id=ident(3),monotonic_ns=200000000000,unix_ms=1100000)
        self.clock_calls=0;self.clock_hook=None;self.action_hook=None;self.actions=[]
        self.journal=j.WatchdogIntentJournal(self.seams.run,self.seams.inv,binding(),test_append=self.memory.append,
            test_action=self.action,clock=self.clock)
        self.controller=w.WatchdogController(self.seams.run,self.seams.inv,observations=self.seams.read,test_actions=self.journal.sink())
    def clock(self):
        self.clock_calls+=1
        if self.clock_hook:self.clock_hook(self)
        return self.time.copy()
    def action(self,raw):
        self.actions.append(raw);self.memory.trace.append('action.invoked')
        if self.action_hook:return self.action_hook(self,raw)
        return dict(intent_id=digest(raw),outcome='ACK_REPORTED')
    def failure(self):self.seams.obs['health']['host']='FAILED';return self


def first_request():
    s=Seams();s.obs['health']['host']='FAILED';s.controller().step();return s.requests[0]


class JournalTests(unittest.TestCase):
    def pending(self,f):
        snapshot=f.journal.snapshot();value=data(snapshot)
        self.assertEqual(snapshot.metadata_sha256,digest(snapshot.metadata));self.assertEqual(value['verified_actions'],[])
        self.assertEqual(value['state'],'CLEANUP_PENDING');self.assertEqual(snapshot.source_adoption,'NOT_ADOPTED')
        self.assertEqual((snapshot.effect_authority,snapshot.admission_authority,snapshot.cleanup_authority,snapshot.assessment041_authority),('NONE',)*4)
        self.assertEqual(len(snapshot.missing_integrations),8);return value

    def test_actual_controller_both_planes_orderly_and_failure_complete_requests(self):
        for plane in ('local','ci'):
            for orderly in (False,True):
                f=Fixture(plane)
                if not orderly:f.failure()
                expected=(['enter-admin-only-teardown','audited-admin-disable-logins-and-terminate-sessions'] if orderly else [])+FAILURE_ACTIONS
                for _ in expected:f.controller.step(orderly=orderly)
                self.assertEqual([json.loads(r)['action'] for r in f.actions],expected)
                self.assertEqual(len(f.memory.retained),2*len(expected));records=[json.loads(r) for r in f.memory.retained]
                self.assertEqual([r['journal_sequence'] for r in records],list(range(1,2*len(expected)+1)))
                for index,request in enumerate(f.actions):
                    before,after=records[2*index:2*index+2]
                    self.assertEqual(before['record_kind'],'BEFORE_ACTION_INTENT');self.assertIsNone(before['action_outcome'])
                    self.assertEqual(after['record_kind'],'ACTION_OUTCOME_REPORTED')
                    for record in (before,after):
                        self.assertEqual(canonical(record['original_request']),request)
                        self.assertEqual(record['producer_intent_id'],digest(request));self.assertEqual(record['original_request_bytes'],len(request))
                        self.assertEqual(record['composition'],binding());self.assertEqual(record['actor_authority'],'UNAVAILABLE')
                    self.assertEqual(after['action_outcome'],dict(status='CALLBACK_REPLY_RECEIVED',reply=dict(intent_id=digest(request),outcome='ACK_REPORTED'),exception_class=None))
                self.assertEqual(f.memory.trace,['append.invoked','append.returned','action.invoked','append.invoked','append.returned']*len(expected))
                self.assertFalse(self.pending(f)['disabled']);self.assertTrue(data(f.controller.snapshot())['all_obligations_reported'])

    def test_deadline_takeover_and_cleanup_records_after_expiry_do_not_renew(self):
        f=Fixture();f.controller.step(orderly=True)
        f.seams.obs['clock']['monotonic_ns']=1900000000000;f.time['monotonic_ns']=1900000000000
        f.controller.step(orderly=True)
        self.assertEqual([json.loads(r)['action'] for r in f.actions],['enter-admin-only-teardown','revoke-all-access'])
        self.assertEqual(json.loads(f.memory.retained[-1])['deadline_relation'],'AT_OR_AFTER_ORIGINAL_DEADLINE')
        self.assertEqual(self.pending(f)['original_run'],run())

    def test_admin_clock_crosses_deadline_during_intent_record_no_action(self):
        f=Fixture()
        def advance(x):
            if x.clock_calls==2:x.time['monotonic_ns']=1900000000000
        f.clock_hook=advance;f.controller.step(orderly=True)
        self.assertEqual(f.actions,[]);self.assertEqual(len(f.memory.retained),1)
        self.assertIn('ADMIN_ORIGINAL_DEADLINE_REACHED',self.pending(f)['failures'])
        f.controller.step(orderly=True);self.assertEqual(len(f.memory.calls),1)
        self.assertTrue(data(f.controller.snapshot())['progress_blocked'])

    def test_present_and_absent_reports_are_preserved_without_recreation(self):
        f=Fixture().failure();row=f.seams.obs['resources'][0];row['status']='ABSENT_REPORTED';row['absence_evidence_id']=ident(9)
        f.controller.step();req=json.loads(f.actions[0]);self.assertEqual(len(req['absence_reports']),1)
        self.assertEqual(req['absence_reports'][0]['absence_evidence_id'],ident(9))
        self.assertNotIn(row['resource_id'],[r['resource_id'] for r in req['present_targets']])
        self.assertEqual(json.loads(f.memory.retained[0])['original_request'],req)
        f=Fixture().failure()
        for row in f.seams.obs['resources']:row['status']='ABSENT_REPORTED';row['absence_evidence_id']=ident(9)
        for _ in range(9):f.controller.step()
        self.assertEqual(f.memory.calls,[]);self.assertEqual(f.actions,[])
        self.assertTrue(data(f.controller.snapshot())['all_obligations_reported']);self.pending(f)

    def test_maximum_256_target_request_exceeds_legacy_size_without_loss(self):
        inv={name:[] for name in w.FAMILIES};many=inventory(64)
        for family in ('broker-process','client-processes','database-sessions','broker-channels-and-fds'):inv[family]=many[family]
        f=Fixture(inv=inv).failure();f.controller.step();self.assertEqual(len(f.actions),1)
        raw=f.actions[0];self.assertGreater(len(raw),4096);self.assertLessEqual(len(raw),j.MAX_REQUEST)
        self.assertEqual(len(json.loads(raw)['present_targets']),256)
        for record in f.memory.retained:self.assertEqual(canonical(json.loads(record)['original_request']),raw);self.assertLessEqual(len(record),j.MAX_RECORD)

    def test_defaults_remain_unavailable(self):
        raw=first_request()
        for enabled in ('none','clock','backend'):
            f=Fixture()
            journal=j.WatchdogIntentJournal(run(),inventory(),binding(),clock=f.clock if enabled!='none' else None,
                test_append=f.memory.append if enabled=='backend' else None)
            with self.assertRaises(j.WatchdogJournalFailure):journal.sink()(raw)
            self.assertEqual(f.actions,[]);self.assertTrue(data(journal.snapshot())['disabled'])
        f=Fixture()
        for value in (None,{},f.journal.snapshot()):
            with self.assertRaises(j.WatchdogJournalUnavailable):f.journal.execute(value)

    def test_backend_failure_before_or_after_retention_at_each_record(self):
        for position in range(1,19):
            for after in (False,True):
                f=Fixture().failure()
                def fail(mem,value):
                    if len(mem.calls)==position:raise OSError('backend diagnostic must not leak')
                if after:f.memory.after=fail
                else:f.memory.hook=fail
                for _ in range((position+1)//2):f.controller.step()
                self.assertEqual(len(f.actions),position//2)
                self.assertEqual(len(f.memory.retained),position if after else position-1)
                value=self.pending(f);self.assertTrue(value['disabled']);self.assertEqual(value['journal_sequence'],position)
                received=[e for e in value['events'] if e['kind']=='append.reply_received']
                self.assertEqual(len(received),position-1);self.assertNotIn('backend diagnostic',json.dumps(value))
                count=len(f.memory.calls);f.controller.step();self.assertEqual(len(f.memory.calls),count)
                self.assertEqual(len(data(f.controller.snapshot())['reported_obligations']),(position-1)//2)

    def test_wrong_partial_missing_backend_ack_before_and_after_action(self):
        for position in (1,2):
            for kind in ('wrong-id','wrong-sequence','wrong-hash','partial','failed','extra','foreign'):
                f=Fixture().failure()
                def alter(mem,ack):
                    if len(mem.calls)!=position:return
                    if kind=='wrong-id':ack['journal_id']=ident(999)
                    elif kind=='wrong-sequence':ack['journal_sequence']=99
                    elif kind=='wrong-hash':ack['record_sha256']='f'*64
                    elif kind=='partial':ack['outcome']='PARTIAL_REPORTED'
                    elif kind=='failed':ack['outcome']='FAILED_REPORTED'
                    elif kind=='extra':ack['unrecognized']='sentinel'
                    else:ack['journal_sequence']=True
                f.memory.after=alter;f.controller.step();self.assertTrue(self.pending(f)['disabled'])
                self.assertEqual(len(f.actions),position-1);self.assertEqual(data(f.controller.snapshot())['reported_obligations'],[])

    def test_action_exception_and_lost_produced_reply_outcome_recorded(self):
        for exception in (OSError,KeyboardInterrupt,SystemExit):
            for produced in (False,True):
                f=Fixture().failure();internal=[]
                def fail(x,raw):
                    if produced:internal.append(dict(intent_id=digest(raw),outcome='ACK_REPORTED'))
                    raise exception('private exception message')
                f.action_hook=fail
                if exception is OSError:f.controller.step()
                else:
                    with self.assertRaises(exception):f.controller.step()
                self.assertEqual(len(internal),int(produced));self.assertEqual(len(f.memory.retained),2)
                outcome=json.loads(f.memory.retained[1])['action_outcome']
                self.assertEqual(outcome['status'],'CALLBACK_EXCEPTION_UNCERTAIN');self.assertIsNone(outcome['reply'])
                self.assertTrue(self.pending(f)['disabled']);self.assertEqual(data(f.controller.snapshot())['reported_obligations'],[])
                self.assertNotIn('private exception',json.dumps(self.pending(f)))
                f.controller.step();self.assertEqual(len(f.actions),1)

    def test_action_partial_failed_invalid_outcomes_do_not_become_ack(self):
        for outcome in ('PARTIAL_REPORTED','FAILED_REPORTED','INVALID','wrong-id','none'):
            f=Fixture().failure()
            def reply(x,raw):
                if outcome=='none':return None
                return dict(intent_id='f'*64 if outcome=='wrong-id' else digest(raw),outcome='ACK_REPORTED' if outcome=='wrong-id' else outcome)
            f.action_hook=reply;f.controller.step();self.assertEqual(len(f.memory.retained),2)
            value=self.pending(f);self.assertTrue(value['disabled']);self.assertEqual(data(f.controller.snapshot())['reported_obligations'],[])
            records=json.loads(f.memory.retained[-1])
            self.assertEqual(records['action_outcome']['status'],'CALLBACK_REPLY_RECEIVED' if outcome in ('PARTIAL_REPORTED','FAILED_REPORTED') else 'CALLBACK_REPLY_INVALID_UNCERTAIN')

    def test_original_control_exception_survives_outcome_record_failure(self):
        for control in (KeyboardInterrupt,SystemExit):
            f=Fixture().failure()
            def fail_action(x,raw):raise control('original')
            def fail_record(mem,raw):
                if len(mem.calls)==2:raise OSError('secondary')
            f.action_hook=fail_action;f.memory.hook=fail_record
            with self.assertRaises(control):f.controller.step()
            self.assertIn('OUTCOME_RECORD_UNCERTAIN',self.pending(f)['failures']);self.assertEqual(len(f.actions),1)

    def test_clock_failures_at_all_four_boundaries(self):
        for position in (1,2,3,4):
            for kind in ('exception','epoch','regress','wall-regress','foreign'):
                f=Fixture().failure()
                def change(x):
                    if x.clock_calls!=position:return
                    if kind=='exception':raise OSError('clock failed')
                    if kind=='epoch':x.time['epoch_id']=ident(99)
                    elif kind=='regress':x.time['monotonic_ns']=1
                    elif kind=='wall-regress':x.time['unix_ms']=-1 if position==1 else 0
                    else:x.time['monotonic_ns']=True
                f.clock_hook=change;f.controller.step();self.assertTrue(self.pending(f)['disabled'])
                self.assertEqual(len(f.actions),0 if position<=2 else 1)
                self.assertEqual(data(f.controller.snapshot())['reported_obligations'],[])

    def test_malformed_noncanonical_oversize_request_rejects_before_backend(self):
        raw=first_request();value=json.loads(raw)
        cases=[None,bytearray(raw),b'',raw+b'\n',b' '* (j.MAX_REQUEST+1),raw.replace(b'"action":',b'"action":"revoke-all-access","action":',1)]
        for mutator in (lambda p:p.update(extra='x'),lambda p:p.update(mode='MONITORING'),lambda p:p.update(registered_sha256='f'*64),
            lambda p:p['original_run'].update(run_id=ident(88)),lambda p:p['present_targets'][0].update(resource_id=ident(88)),
            lambda p:p['present_targets'][0].update(identity_evidence_id=None),lambda p:p['present_targets'].pop(),
            lambda p:p['present_targets'].append(copy.deepcopy(p['present_targets'][0])),lambda p:p.update(present_targets=p['present_targets']*65)):
            p=copy.deepcopy(value);mutator(p);cases.append(canonical(p))
        for invalid in cases:
            f=Fixture()
            with self.assertRaises(j.WatchdogJournalFailure):f.journal.sink()(invalid)
            self.assertEqual(f.memory.calls,[]);self.assertEqual(f.actions,[]);self.assertTrue(self.pending(f)['disabled'])

    def test_duplicate_intent_changed_id_or_fresh_sink_cannot_retry(self):
        f=Fixture();raw=first_request();f.journal.sink()(raw);first=f.journal.snapshot()
        self.assertIs(f.journal.sink(),f.journal.sink())
        p=json.loads(raw);p['present_targets'][0]['identity_evidence_id']=ident(99)
        with self.assertRaises(j.WatchdogJournalFailure):f.journal.sink()(canonical(p))
        self.assertEqual(len(f.actions),1);self.assertEqual(len(f.memory.calls),2)
        self.assertEqual(data(f.journal.snapshot())['events'][:len(data(first)['events'])],data(first)['events'])
        with self.assertRaises(j.WatchdogJournalFailure):f.journal.sink()(raw)
        self.assertEqual(len(f.actions),1)

    def test_failed_shared_journal_blocks_later_emergency_without_bypass(self):
        f=Fixture()
        def fail(mem,raw):raise OSError()
        f.memory.hook=fail;f.controller.step(orderly=True)
        self.assertEqual(data(f.controller.snapshot())['mode'],'FAILURE');self.assertEqual(f.actions,[])
        f.controller.step(orderly=True);self.assertTrue(data(f.controller.snapshot())['progress_blocked'])
        self.assertEqual(len(f.memory.calls),1);self.assertEqual(self.pending(f)['journal_sequence'],1)

    def test_foreign_binding_clock_ack_and_bytes_rejected_without_hooks(self):
        hooks=[]
        class Foreign(str):
            __hash__=str.__hash__
            def __eq__(self,other):hooks.append('eq');return str.__eq__(self,other)
        for position in ('run','inventory','declaration','composition','clock','ack'):
            r=run();inv=inventory();comp=binding();f=Fixture()
            target={'run':r,'inventory':inv,'declaration':inv[w.FAMILIES[0]][0],'composition':comp,'clock':f.time}.get(position)
            if target is not None:
                key=next(iter(target));value=target.pop(key);target[Foreign(key)]=value
                for i in range(64):target['discard'+str(i)]=i
                for i in range(64):del target['discard'+str(i)]
            if position=='ack':
                def alter(mem,ack):
                    value=ack.pop('journal_id');ack[Foreign('journal_id')]=value
                f.memory.after=alter
            hooks.clear()
            if position in ('run','inventory','declaration','composition'):
                with self.assertRaises(j.WatchdogJournalFailure):j.WatchdogIntentJournal(r,inv,comp)
            else:
                if position=='clock':f.journal._clock_callback=lambda:f.time
                f.failure();f.controller.step();self.assertTrue(self.pending(f)['disabled'])
            self.assertEqual(hooks,[],position)
        class ForeignBytes(bytes):
            def decode(self,*args):hooks.append('decode');return bytes.decode(self,*args)
        f=Fixture();hooks.clear()
        with self.assertRaises(j.WatchdogJournalFailure):f.journal.sink()(ForeignBytes(first_request()))
        self.assertEqual(hooks,[])

    def test_owned_composition_and_run_and_immutable_snapshot(self):
        r=run();inv=inventory();comp=binding();f=Fixture()
        journal=j.WatchdogIntentJournal(r,inv,comp,clock=f.clock,test_append=f.memory.append,test_action=f.action)
        r.clear();inv.clear();comp.clear();journal.sink()(first_request());out=journal.snapshot()
        self.assertEqual(data(out)['original_run'],run());self.assertEqual(data(out)['composition'],binding())
        with self.assertRaises(FrozenInstanceError):out.metadata=b'replaced'
        with self.assertRaises(TypeError):copy.copy(journal.sink())
        forged=j.BoundWatchdogAction(journal)
        with self.assertRaises(j.WatchdogJournalFailure):forged(first_request())
        self.assertEqual(len(f.actions),1)

    def test_swallowed_journal_reentry_at_clock_append_action_and_outcome(self):
        for position in ('clock','intent','action','outcome'):
            f=Fixture().failure();raw=first_request()
            def reenter():
                try:f.journal.sink()(raw)
                except j.WatchdogJournalFailure:pass
            if position=='clock':f.clock_hook=lambda x:reenter()
            elif position=='action':f.action_hook=lambda x,r:(reenter(),dict(intent_id=digest(r),outcome='ACK_REPORTED'))[1]
            else:
                def hook(mem,record):
                    if len(mem.calls)==(1 if position=='intent' else 2):reenter()
                f.memory.hook=hook
            f.controller.step();value=self.pending(f);self.assertIn('REENTRANT_CALL',value['failures'])
            self.assertEqual(len(f.actions),0 if position in ('clock','intent') else 1)
            self.assertEqual(data(f.controller.snapshot())['reported_obligations'],[])

    def test_controller_reentry_stays_blocked_even_if_journal_records_reply(self):
        f=Fixture().failure()
        def reenter(x,raw):x.controller.step();return dict(intent_id=digest(raw),outcome='ACK_REPORTED')
        f.action_hook=reenter;f.controller.step();self.assertTrue(data(f.controller.snapshot())['progress_blocked'])
        self.assertEqual(len(f.memory.retained),2);self.assertEqual(len(f.actions),1);self.pending(f)

    def test_actual_controller_concurrent_steps_serialize_records(self):
        f=Fixture().failure();start=threading.Event();results=[];errors=[]
        def worker():
            try:
                if not start.wait(3):raise RuntimeError('start timeout')
                results.append(f.controller.step())
            except BaseException as exc:errors.append(type(exc).__name__)
        threads=[threading.Thread(target=worker) for _ in range(12)]
        try:
            for t in threads:t.start()
            start.set()
        finally:
            start.set()
            for t in threads:
                if t.ident is not None:t.join(3)
        self.assertEqual(errors,[]);self.assertTrue(all(not t.is_alive() for t in threads));self.assertEqual(len(results),12)
        self.assertEqual([json.loads(r)['action'] for r in f.actions],FAILURE_ACTIONS)
        self.assertEqual([json.loads(r)['journal_sequence'] for r in f.memory.retained],list(range(1,19)))

    def test_blocked_preintent_and_queued_call_require_release_then_no_action(self):
        f=Fixture().failure();entered=threading.Event();release=threading.Event();finished=threading.Event();results=[]
        def blocked(mem,raw):
            entered.set()
            if not release.wait(5):raise RuntimeError('test release timeout')
            raise OSError('uncertain before action')
        f.memory.hook=blocked
        first=threading.Thread(target=lambda:results.append(f.controller.step()))
        queued=threading.Thread(target=lambda:(results.append(f.controller.step()),finished.set()))
        try:
            first.start();self.assertTrue(entered.wait(2));queued.start();self.assertFalse(finished.wait(.05));self.assertEqual(f.actions,[])
        finally:
            release.set();first.join(3)
            if queued.ident is not None:queued.join(3)
        self.assertFalse(first.is_alive());self.assertFalse(queued.is_alive());self.assertEqual(len(results),2)
        self.assertEqual(f.actions,[]);self.assertEqual(len(f.memory.calls),1);self.assertTrue(self.pending(f)['disabled'])

    def test_step_integration_opens_no_files(self):
        f=Fixture().failure()
        with patch('builtins.open',side_effect=AssertionError('forbidden open')):
            for _ in range(9):f.controller.step()
        self.assertEqual(len(f.actions),9);self.pending(f)

    def test_first_journal_wall_report_before_original_start_rejects(self):
        f=Fixture().failure();f.time['unix_ms']=f.seams.run['started_unix_ms']-1
        f.controller.step();self.assertEqual(f.memory.calls,[]);self.assertEqual(f.actions,[])
        self.assertTrue(self.pending(f)['disabled'])

    def test_backend_process_control_cuts_all_orderly_records(self):
        for control in (KeyboardInterrupt,SystemExit):
            for position in range(1,23):
                f=Fixture()
                def fail(mem,ack):
                    if len(mem.calls)==position:raise control()
                f.memory.after=fail
                for _ in range((position-1)//2):f.controller.step(orderly=True)
                with self.assertRaises(control):f.controller.step(orderly=True)
                self.assertEqual(len(f.actions),position//2)
                self.assertEqual(len(f.memory.produced),position)
                value=self.pending(f);self.assertTrue(value['disabled']);self.assertEqual(value['journal_sequence'],position)
                self.assertEqual(len([e for e in value['events'] if e['kind']=='append.reply_received']),position-1)
                count=len(f.memory.calls);f.controller.step();self.assertEqual(len(f.memory.calls),count)

    def test_clock_process_control_cuts_and_post_ack_swallowed_reentry(self):
        for control in (KeyboardInterrupt,SystemExit):
            for position in (1,2,3,4):
                f=Fixture().failure()
                def fail(x):
                    if x.clock_calls==position:raise control()
                f.clock_hook=fail
                with self.assertRaises(control):f.controller.step()
                self.assertEqual(len(f.actions),0 if position<=2 else 1)
                self.assertTrue(self.pending(f)['disabled']);self.assertEqual(data(f.controller.snapshot())['reported_obligations'],[])
        f=Fixture().failure()
        def reenter(mem,ack):
            try:f.journal.sink()(first_request())
            except j.WatchdogJournalFailure:pass
        f.memory.after=reenter;f.controller.step();value=self.pending(f)
        self.assertEqual(f.actions,[]);self.assertEqual(len([e for e in value['events'] if e['kind']=='append.reply_received']),1)
        self.assertTrue(value['disabled'])

    def test_missing_backend_reply_and_exact_duplicate_request(self):
        f=Fixture().failure();f.journal._append_callback=lambda raw:None;f.controller.step()
        self.assertEqual(f.actions,[]);self.assertTrue(self.pending(f)['disabled'])
        f=Fixture();raw=first_request();f.journal.sink()(raw)
        with self.assertRaises(j.WatchdogJournalFailure):f.journal.sink()(raw)
        self.assertEqual(len(f.actions),1);self.assertEqual(len(f.memory.calls),2)


if __name__=='__main__':unittest.main(verbosity=2)
