import copy
import ast
from dataclasses import FrozenInstanceError
import hashlib
import json
from pathlib import Path
import re
import threading
import unittest
from unittest.mock import patch
import watchdog_controller as w


def ident(n):return f'{n:032x}'
def run(plane='local'):
    return dict(run_id=ident(2),plane=plane,clock_epoch_id=ident(3),started_monotonic_ns=100000000000,
        deadline_monotonic_ns=1900000000000,started_unix_ms=1000000,expires_at_unix_ms=2800000,
        public_profile_sha256='a'*64,contract_sha256=w.CONTRACT_SHA256,owner_sha256=w.OWNER_SHA256)


def inventory(count=1):
    return {f:[dict(resource_id=ident(i*64+j+10),public_identity_sha256=f'{i*64+j+10:064x}',
        registration_evidence_id=ident(i*64+j+1000)) for j in range(count)] for i,f in enumerate(w.FAMILIES)}


def observation(r,inv):
    return dict(original_run=copy.deepcopy(r),clock=dict(status='REPORTED',epoch_id=r['clock_epoch_id'],monotonic_ns=200000000000),
        health={k:'OK_REPORTED' for k in w.HEALTH},phase='TEST',
        admin_lease=dict(status='VALID_REPORTED',expires_monotonic_ns=r['deadline_monotonic_ns']),
        resources=[dict(resource_id=v['resource_id'],status='PRESENT_REPORTED',public_identity_sha256=v['public_identity_sha256'],
            identity_evidence_id=ident(i+5000),absence_evidence_id=None) for i,v in enumerate(v for rows in inv.values() for v in rows)])


def data(snapshot):return json.loads(snapshot.metadata)


class Seams:
    def __init__(self,r=None,inv=None):
        self.run=r or run();self.inv=inv or inventory();self.obs=observation(self.run,self.inv)
        self.requests=[];self.produced=[];self.reads=0;self.read_hook=None;self.action_hook=None
    def read(self):
        self.reads+=1
        if self.read_hook:self.read_hook(self)
        return copy.deepcopy(self.obs)
    def act(self,raw):
        self.requests.append(raw)
        if self.action_hook:self.action_hook(self)
        reply=dict(intent_id=hashlib.sha256(raw).hexdigest(),outcome='ACK_REPORTED');self.produced.append(reply)
        return reply
    def controller(self):return w.WatchdogController(self.run,self.inv,observations=self.read,test_actions=self.act)


FAILURE_ACTIONS=['revoke-all-access','terminate-clients-and-sessions','terminate-native-families','remove-private-leases',
    'remove-encrypted-object-map','destroy-accessible-root','terminate-broker-and-pid-namespace',
    'verify-network-tmpfs-fd-trust-absence','verify-host-residue']


def source_active_phases():
    root=Path(__file__).resolve().parents[1]
    def declared(name):
        tree=ast.parse((root/'candidate-fixture'/name).read_bytes())
        return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
            and any(isinstance(t,ast.Name) and t.id=='PHASES' for t in n.targets))
    owner=(root/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text(encoding='utf-8')
    section=owner.split('## 10. Bootstrap, TLS and role separation\n',1)[1].split('\n## 11.',1)[0]
    line=next(line for line in section.splitlines() if line.startswith('Sequence: '))
    sequence=line.removeprefix('Sequence: ').split('. Any failure transitions',1)[0]
    phases=tuple(re.match(r'[A-Z_]+',part.strip()).group() for part in sequence.split('→'))
    assert phases==declared('protocol.py')
    assert 'Any failure transitions to TEARDOWN or CLEANUP_PENDING and disables consumers.' in line
    active=tuple(p for p in phases if p!='DESTROYED')+('CLEANUP_PENDING',)
    assert active==declared('registry_records.py') and len(active)==11 and 'TLS_VERIFIED' in active
    return active


class WatchdogTests(unittest.TestCase):
    def assertPending(self,s):
        self.assertEqual(data(s)['state'],'CLEANUP_PENDING');self.assertEqual(data(s)['verified_actions'],[])
        self.assertEqual((s.effect_authority,s.admission_authority,s.cleanup_authority,s.assessment041_authority),('NONE',)*4)
        self.assertEqual(s.source_adoption,'NOT_ADOPTED');self.assertEqual(len(s.missing_integrations),8)
        self.assertEqual(hashlib.sha256(s.metadata).hexdigest(),s.metadata_sha256)

    def test_before_at_after_original_deadline_both_planes(self):
        for plane in ('local','ci'):
            for delta in (-1,0,1):
                s=Seams(run(plane));s.obs['clock']['monotonic_ns']=s.run['deadline_monotonic_ns']+delta;c=s.controller();out=c.step()
                self.assertEqual(len(s.requests),0 if delta<0 else 1)
                self.assertEqual(data(out)['mode'],'MONITORING' if delta<0 else 'FAILURE')
                if delta>=0:self.assertPending(out);self.assertIn('ORIGINAL_DEADLINE_REACHED',data(out)['failures'])

    def test_default_dependencies_unavailable(self):
        c=w.WatchdogController(run(),inventory());out=c.step();self.assertPending(out)
        self.assertEqual(data(out)['attempted_actions'],[]);self.assertIn('OBSERVATION_UNAVAILABLE_OR_INVALID',data(out)['failures'])
        s=Seams();s.obs['health']['host']='FAILED';c=w.WatchdogController(s.run,s.inv,observations=s.read)
        out=c.step();self.assertPending(out);self.assertEqual(data(out)['attempted_actions'],['revoke-all-access'])
        self.assertTrue(data(out)['progress_blocked']);self.assertEqual(data(out)['reported_obligations'],[])

    def test_each_health_failure_and_missing_latches(self):
        for name in ('supervisor','broker','audit','launcher','host','server'):
            for status in ('FAILED','MISSING'):
                s=Seams();s.obs['health'][name]=status;c=s.controller();out=c.step(orderly=True)
                self.assertEqual(json.loads(s.requests[0])['action'],'revoke-all-access');self.assertPending(out)
                self.assertIn('HEALTH_'+name.upper()+'_'+status,data(out)['failures'])
                s.obs['health'][name]='OK_REPORTED';out=c.step(orderly=True)
                self.assertEqual(data(out)['mode'],'FAILURE');self.assertEqual(len(s.requests),2)

    def test_failed_missing_clock_still_failure_no_admin(self):
        for status in ('MISSING','FAILED'):
            s=Seams();s.obs['clock']={'status':status,'epoch_id':None,'monotonic_ns':None};c=s.controller()
            out=c.step(orderly=True);self.assertPending(out)
            self.assertIn('CLOCK_'+status,data(out)['failures']);self.assertEqual(json.loads(s.requests[0])['action'],'revoke-all-access')

    def test_epoch_regression_and_before_start(self):
        for variant in ('epoch','regress','before-start'):
            s=Seams();c=s.controller();c.step()
            if variant=='epoch':s.obs['clock']['epoch_id']=ident(55)
            else:s.obs['clock']['monotonic_ns']=199000000000 if variant=='regress' else 99000000000
            out=c.step();self.assertPending(out)
            self.assertIn('CLOCK_EPOCH_CHANGED' if variant=='epoch' else 'CLOCK_REGRESSED',data(out)['failures'])

    def test_every_original_field_substitution_no_renewal(self):
        replacements=dict(run_id=ident(4),plane='ci',clock_epoch_id=ident(4),started_monotonic_ns=101000000000,
            deadline_monotonic_ns=1899000000000,started_unix_ms=1001000,expires_at_unix_ms=2799000,
            public_profile_sha256='b'*64,contract_sha256='b'*64,owner_sha256='b'*64)
        for key,value in replacements.items():
            s=Seams();c=s.controller();s.obs['original_run'][key]=value;out=c.step(orderly=True)
            self.assertPending(out);self.assertTrue(data(out)['progress_blocked']);self.assertEqual(s.requests,[])
            self.assertEqual(data(out)['original_run'],run())
        s=Seams();c=s.controller();s.obs['original_run']['deadline_monotonic_ns']+=1000000
        s.obs['original_run']['expires_at_unix_ms']+=1;out=c.step();self.assertPending(out);self.assertEqual(s.requests,[])

    def test_valid_orderly_sequence_remains_pending(self):
        s=Seams();c=s.controller()
        for _ in range(11):out=c.step(orderly=True)
        self.assertEqual([json.loads(r)['action'] for r in s.requests],
            ['enter-admin-only-teardown','audited-admin-disable-logins-and-terminate-sessions']+FAILURE_ACTIONS)
        self.assertPending(out);self.assertTrue(data(out)['all_obligations_reported']);self.assertFalse(data(out)['progress_blocked'])
        for _ in range(3):c.step()
        self.assertEqual(len(s.requests),11)

    def test_failure_sequence_and_exact_registered_targets(self):
        s=Seams();s.obs['health']['server']='FAILED';c=s.controller()
        for _ in range(9):out=c.step()
        self.assertEqual([json.loads(r)['action'] for r in s.requests],FAILURE_ACTIONS);self.assertPending(out)
        declarations={r['resource_id']:r for rows in s.inv.values() for r in rows}
        for raw in s.requests:
            req=json.loads(raw);self.assertEqual(req['original_run'],run());self.assertEqual(req['mode'],'FAILURE')
            for target in req['present_targets']:
                for key,value in declarations[target['resource_id']].items():self.assertEqual(target[key],value)
        self.assertEqual(len({hashlib.sha256(raw).hexdigest() for raw in s.requests}),9)

    def test_orderly_preconditions_phase_lease_and_expiry(self):
        for kind in ('phase','unavailable','expired','extended'):
            s=Seams()
            if kind=='phase':s.obs['phase']='INITDB'
            elif kind=='unavailable':s.obs['admin_lease']={'status':'UNAVAILABLE','expires_monotonic_ns':None}
            else:s.obs['admin_lease']['expires_monotonic_ns']=200000000000 if kind=='expired' else 1900000000001
            c=s.controller();out=c.step(orderly=True);self.assertPending(out)
            self.assertEqual(json.loads(s.requests[0])['action'],'revoke-all-access')

    def test_critical_failure_or_expiry_after_admin_ack_takes_over(self):
        for kind in ('deadline','audit','broker','lease'):
            s=Seams()
            def after(seams):
                if kind=='deadline':seams.obs['clock']['monotonic_ns']=1900000000000
                elif kind=='lease':seams.obs['admin_lease']['expires_monotonic_ns']=200000000000
                else:seams.obs['health'][kind]='FAILED'
            s.action_hook=after;c=s.controller();out=c.step(orderly=True)
            self.assertPending(out);self.assertEqual(data(out)['mode'],'FAILURE')
            s.action_hook=None;c.step(orderly=True)
            self.assertEqual([json.loads(r)['action'] for r in s.requests],['enter-admin-only-teardown','revoke-all-access'])
            self.assertEqual(len([e for e in data(out)['events'] if e['kind']=='action.reply_reported']),1)

    def test_admin_failure_preserves_intent_and_failure_route(self):
        s=Seams()
        def fail(_):raise RuntimeError('not copied')
        s.action_hook=fail;c=s.controller();out=c.step(orderly=True);self.assertPending(out)
        self.assertFalse(data(out)['progress_blocked']);s.action_hook=None;out=c.step(orderly=True)
        self.assertEqual([json.loads(r)['action'] for r in s.requests],['enter-admin-only-teardown','revoke-all-access'])
        self.assertIn('ACTION_OUTCOME_UNCERTAIN',data(out)['failures']);self.assertNotIn('not copied',out.metadata.decode())

    def test_no_recreate_already_absent_components(self):
        s=Seams();s.obs['health']['broker']='FAILED'
        for i,row in enumerate(s.obs['resources']):row['status']='ABSENT_REPORTED';row['absence_evidence_id']=ident(9000+i)
        c=s.controller()
        for _ in range(9):out=c.step()
        self.assertPending(out);self.assertTrue(data(out)['all_obligations_reported']);self.assertEqual(s.requests,[])
        self.assertEqual(len([e for e in data(out)['events'] if e['kind']=='obligation.absence_reported_unverified']),9)

    def test_absent_admin_component_takes_failure_route(self):
        s=Seams();s.obs['resources'][0]['status']='ABSENT_REPORTED';s.obs['resources'][0]['absence_evidence_id']=ident(9)
        c=s.controller();out=c.step(orderly=True);self.assertPending(out);self.assertEqual(s.requests,[])
        c.step(orderly=True);req=json.loads(s.requests[0]);self.assertEqual(req['action'],'revoke-all-access')
        self.assertEqual(len(req['absence_reports']),1);self.assertNotIn(s.obs['resources'][0]['resource_id'],[r['resource_id'] for r in req['present_targets']])

    def test_missing_changed_ambiguous_mismatched_identities(self):
        for kind in ('omitted','changed','MISSING','MISMATCH','AMBIGUOUS','duplicate','orphan'):
            s=Seams();s.obs['health']['host']='FAILED'
            if kind=='omitted':s.obs['resources'].pop(0)
            elif kind=='changed':s.obs['resources'][0]['public_identity_sha256']='f'*64
            elif kind=='duplicate':s.obs['resources'].append(copy.deepcopy(s.obs['resources'][0]))
            elif kind=='orphan':s.obs['resources'][0]['resource_id']=ident(999999)
            else:s.obs['resources'][0]['status']=kind
            c=s.controller();out=c.step();self.assertPending(out);self.assertTrue(data(out)['progress_blocked']);self.assertEqual(s.requests,[])

    def test_empty_family_is_not_absence(self):
        s=Seams();s.inv['broker-process']=[];s.obs=observation(s.run,s.inv);s.obs['health']['host']='FAILED'
        c=s.controller();out=c.step();self.assertPending(out);self.assertEqual(s.requests,[])
        self.assertIn('REGISTERED_TARGETS_MISSING',data(out)['failures'])

    def test_identity_change_after_ack_is_retained_and_blocks(self):
        s=Seams();s.obs['health']['host']='FAILED'
        s.action_hook=lambda x:x.obs['resources'][0].update(public_identity_sha256='f'*64)
        c=s.controller();out=c.step();self.assertPending(out);self.assertTrue(data(out)['progress_blocked'])
        self.assertEqual(data(out)['reported_obligations'],['revoke-all-access'])
        for _ in range(4):c.step()
        self.assertEqual(len(s.requests),1)

    def test_callback_failure_before_or_after_produced_ack(self):
        for produced in (False,True):
            s=Seams();s.obs['health']['host']='FAILED'
            def lost(raw):
                s.requests.append(raw)
                if produced:s.produced.append(dict(intent_id=hashlib.sha256(raw).hexdigest(),outcome='ACK_REPORTED'))
                raise OSError('lost reply')
            c=w.WatchdogController(s.run,s.inv,observations=s.read,test_actions=lost);out=c.step();self.assertPending(out)
            self.assertEqual(len(s.produced),int(produced));self.assertEqual(data(out)['reported_obligations'],[])
            self.assertEqual([e for e in data(out)['events'] if e['kind']=='action.reply_reported'],[])
            for _ in range(4):c.step()
            self.assertEqual(len(s.requests),1)

    def test_partial_failed_mismatched_and_malformed_replies(self):
        for kind in ('PARTIAL_REPORTED','FAILED_REPORTED','wrong-id','extra','none'):
            s=Seams();s.obs['health']['host']='FAILED'
            def act(raw):
                s.requests.append(raw)
                reply=dict(intent_id=hashlib.sha256(raw).hexdigest(),outcome='ACK_REPORTED')
                if kind in ('PARTIAL_REPORTED','FAILED_REPORTED'):reply['outcome']=kind
                elif kind=='wrong-id':reply['intent_id']='0'*64
                elif kind=='extra':reply['extra']='arbitrary'
                else:return None
                return reply
            c=w.WatchdogController(s.run,s.inv,observations=s.read,test_actions=act);out=c.step();self.assertPending(out)
            self.assertTrue(data(out)['progress_blocked']);self.assertEqual(data(out)['reported_obligations'],[])
            reports=[e for e in data(out)['events'] if e['kind']=='action.reply_reported']
            self.assertEqual(len(reports),1 if kind in ('PARTIAL_REPORTED','FAILED_REPORTED') else 0)

    def test_observer_failure_before_and_after_action(self):
        for when in (1,2):
            s=Seams();s.obs['health']['host']='FAILED'
            def read_hook(x):
                if x.reads==when:raise OSError('sensitive diagnostic')
            s.read_hook=read_hook;c=s.controller();out=c.step();self.assertPending(out)
            self.assertEqual(len(s.requests),when-1);self.assertTrue(data(out)['progress_blocked'])
            self.assertNotIn('sensitive diagnostic',out.metadata.decode())

    def test_process_control_exceptions_retained_before_propagation(self):
        for cls in (KeyboardInterrupt,SystemExit):
            for seam in ('read','act','after'):
                s=Seams();s.obs['health']['host']='FAILED'
                def fail(_):raise cls()
                if seam=='act':s.action_hook=fail
                else:
                    def rh(x):
                        if x.reads==(1 if seam=='read' else 2):raise cls()
                    s.read_hook=rh
                c=s.controller()
                with self.assertRaises(cls):c.step()
                out=c.snapshot();self.assertPending(out);self.assertTrue(data(out)['progress_blocked'])
                n=len(s.requests);c.step();self.assertEqual(len(s.requests),n)

    def test_reentry_from_observer_and_action_is_latched(self):
        for seam in ('read','act'):
            s=Seams();s.obs['health']['host']='FAILED';c=s.controller()
            def reenter(_):c.step()
            if seam=='read':s.read_hook=reenter
            else:s.action_hook=reenter
            out=c.step();self.assertPending(out);self.assertIn('REENTRANT_CALL',data(out)['failures'])
            self.assertTrue(data(out)['progress_blocked']);self.assertEqual(s.reads,1)
            n=len(s.requests);c.step();self.assertEqual(len(s.requests),n)

    def test_blocked_callback_queued_calls_no_progress_until_release(self):
        s=Seams();s.obs['health']['host']='FAILED';entered=threading.Event();release=threading.Event();finished=threading.Event()
        def block(_):
            entered.set()
            if not release.wait(5):raise RuntimeError('test release timeout')
            raise OSError('uncertain action')
        s.action_hook=block;c=s.controller();results=[]
        first=threading.Thread(target=lambda:results.append(c.step()))
        queued=threading.Thread(target=lambda:(results.append(c.step()),finished.set()))
        try:
            first.start();self.assertTrue(entered.wait(2));queued.start()
            self.assertFalse(finished.wait(.05));self.assertEqual(len(s.requests),1)
        finally:
            release.set();first.join(3)
            if queued.ident is not None:queued.join(3)
        self.assertFalse(first.is_alive());self.assertFalse(queued.is_alive());self.assertEqual(len(results),2)
        self.assertEqual(len(s.requests),1)
        for result in results:self.assertPending(result);self.assertTrue(data(result)['progress_blocked'])

    def test_owned_inputs_immutable_snapshots_and_failure_prefixes(self):
        s=Seams();c=s.controller();s.run.clear();s.inv.clear();s.obs['health']['host']='FAILED'
        first=c.step();old=first.metadata;prefix=data(first)['events'];s.obs['health']['audit']='FAILED';second=c.step()
        self.assertEqual(first.metadata,old);self.assertEqual(data(second)['events'][:len(prefix)],prefix)
        self.assertEqual(data(second)['original_run'],run())
        with self.assertRaises(FrozenInstanceError):first.metadata=b'changed'

    def test_exact_primitive_types_and_closed_shapes(self):
        for key in run():
            r=run();r[key]=True
            with self.assertRaisesRegex(w.WatchdogFailure,'^WATCHDOG_INPUT_INVALID$'):w.WatchdogController(r,inventory())
        for value in (None,[],{},dict(run(),unexpected=0)):
            with self.assertRaises(w.WatchdogFailure):w.WatchdogController(value,inventory())
        for kind in ('bool-clock','float-clock','negative-clock','unknown-health','extra-clock','bad-absence','missing-health'):
            s=Seams()
            if kind=='bool-clock':s.obs['clock']['monotonic_ns']=True
            elif kind=='float-clock':s.obs['clock']['monotonic_ns']=2e11
            elif kind=='negative-clock':s.obs['clock']['monotonic_ns']=-1
            elif kind=='unknown-health':s.obs['health']['broker']='HEALTHY'
            elif kind=='extra-clock':s.obs['clock']['extra']=0
            elif kind=='bad-absence':s.obs['resources'][0]['status']='ABSENT_REPORTED'
            else:del s.obs['health']['host']
            c=s.controller();out=c.step();self.assertPending(out);self.assertTrue(data(out)['progress_blocked']);self.assertEqual(s.requests,[])

    def test_foreign_keys_rejected_before_copy_or_equality(self):
        calls=[]
        class Foreign(str):
            __hash__=str.__hash__
            def __eq__(self,other):calls.append('eq');return str.__eq__(self,other)
        for position in ('run','inventory','declaration','obs','clock','health','lease','resource','reply'):
            s=Seams();c=None
            target={'run':s.run,'inventory':s.inv,'declaration':s.inv[w.FAMILIES[0]][0],
                'obs':s.obs,'clock':s.obs['clock'],'health':s.obs['health'],'lease':s.obs['admin_lease'],
                'resource':s.obs['resources'][0]}.get(position)
            if target is not None:
                key=next(iter(target));value=target.pop(key);target[Foreign(key)]=value
                for i in range(80):target['removed'+str(i)]=i
                for i in range(80):del target['removed'+str(i)]
            calls.clear()
            if position in ('run','inventory','declaration'):
                with self.assertRaises(w.WatchdogFailure):c=s.controller()
            else:
                s.obs['health']['host']='FAILED'
                def action(raw):return {Foreign('intent_id'):hashlib.sha256(raw).hexdigest(),'outcome':'ACK_REPORTED'}
                c=w.WatchdogController(s.run,s.inv,observations=lambda:s.obs,test_actions=action if position=='reply' else s.act)
                out=c.step();self.assertPending(out);self.assertTrue(data(out)['progress_blocked'])
            self.assertEqual(calls,[],position)

    def test_inventory_bounds_duplicate_and_maximum_256(self):
        inv=inventory();inv[w.FAMILIES[0]]=inventory(64)[w.FAMILIES[0]]
        inv[w.FAMILIES[1]]=inventory(64)[w.FAMILIES[1]];inv[w.FAMILIES[2]]=inventory(64)[w.FAMILIES[2]]
        inv[w.FAMILIES[3]]=inventory(64)[w.FAMILIES[3]][:54]
        self.assertEqual(sum(map(len,inv.values())),255)
        inv[w.FAMILIES[3]].append(inventory(64)[w.FAMILIES[3]][54])
        s=Seams(inv=inv);s.obs['health']['host']='FAILED';c=s.controller();out=c.step();self.assertPending(out)
        inv[w.FAMILIES[3]].append(inventory(64)[w.FAMILIES[3]][55])
        with self.assertRaises(w.WatchdogFailure):w.WatchdogController(run(),inv)
        inv=inventory();inv[w.FAMILIES[1]].append(copy.deepcopy(inv[w.FAMILIES[0]][0]))
        with self.assertRaises(w.WatchdogFailure):w.WatchdogController(run(),inv)
        inv=inventory();inv[w.FAMILIES[0]]*=65
        with self.assertRaises(w.WatchdogFailure):w.WatchdogController(run(),inv)

    def test_step_bound_and_invalid_request(self):
        s=Seams();c=s.controller()
        for _ in range(128):out=c.step()
        self.assertEqual(data(out)['mode'],'MONITORING');out=c.step();self.assertPending(out)
        self.assertTrue(data(out)['progress_blocked']);self.assertEqual(s.reads,128)
        frozen=out.metadata
        for _ in range(5):self.assertEqual(c.step().metadata,frozen)
        s=Seams();out=s.controller().step(orderly=1);self.assertPending(out);self.assertEqual(s.reads,0)

    def test_no_io_and_execution_always_unavailable(self):
        s=Seams();s.obs['health']['host']='FAILED';c=s.controller()
        with patch('builtins.open',side_effect=AssertionError('no open')):
            for _ in range(9):out=c.step()
        self.assertPending(out)
        for value in (None,out,{'state':'DESTROYED'}):
            with self.assertRaises(w.WatchdogExecutionUnavailable):c.execute(value)

    def test_each_action_reply_failure_boundary(self):
        expected=['enter-admin-only-teardown','audited-admin-disable-logins-and-terminate-sessions']+FAILURE_ACTIONS
        for position in range(11):
            for outcome in ('lost','PARTIAL_REPORTED','FAILED_REPORTED','wrong-id'):
                s=Seams()
                def action(raw):
                    s.requests.append(raw);reply=dict(intent_id=hashlib.sha256(raw).hexdigest(),outcome='ACK_REPORTED')
                    if len(s.requests)==position+1:
                        if outcome=='lost':s.produced.append(reply);raise OSError('lost')
                        if outcome=='wrong-id':reply['intent_id']='0'*64
                        else:reply['outcome']=outcome
                    return reply
                c=w.WatchdogController(s.run,s.inv,observations=s.read,test_actions=action)
                for _ in range(position+1):out=c.step(orderly=True)
                self.assertEqual([json.loads(r)['action'] for r in s.requests],expected[:position+1])
                self.assertPending(out);self.assertEqual(data(out)['progress_blocked'],position>=2)
                self.assertNotIn(expected[position],data(out)['reported_obligations'])
                if position<2:
                    out=c.step(orderly=True);self.assertEqual(json.loads(s.requests[-1])['action'],'revoke-all-access')
                else:
                    original=out.metadata
                    for _ in range(3):self.assertEqual(c.step().metadata,original)
                self.assertEqual(sum(json.loads(r)['action']==expected[position] for r in s.requests),1)

    def test_each_post_ack_observer_failure_boundary(self):
        expected=['enter-admin-only-teardown','audited-admin-disable-logins-and-terminate-sessions']+FAILURE_ACTIONS
        for position in range(11):
            s=Seams()
            def read_hook(x):
                if x.reads==2*(position+1):raise OSError('observer disappeared')
            s.read_hook=read_hook;c=s.controller()
            for _ in range(position+1):out=c.step(orderly=True)
            self.assertPending(out);self.assertTrue(data(out)['progress_blocked'])
            self.assertIn(expected[position],data(out)['reported_obligations'])
            self.assertEqual([json.loads(r)['action'] for r in s.requests],expected[:position+1])
            before=len(s.requests);c.step();self.assertEqual(len(s.requests),before)

    def test_each_family_checked_at_its_actual_action(self):
        first_action=[0,0,2,3,0,0,4,5,7,7,6,7,8]
        for index,position in enumerate(first_action):
            s=Seams();s.obs['health']['host']='FAILED';s.obs['resources'][index]['public_identity_sha256']='f'*64
            c=s.controller()
            for _ in range(position+1):out=c.step()
            self.assertPending(out);self.assertTrue(data(out)['progress_blocked'])
            self.assertEqual([json.loads(r)['action'] for r in s.requests],FAILURE_ACTIONS[:position])
            self.assertIn('TARGET_IDENTITY_UNCERTAIN',data(out)['failures'])

    def test_epoch_or_renewal_after_callback_keeps_original(self):
        for kind in ('epoch','renewal'):
            s=Seams()
            def mutate(x):
                if kind=='epoch':x.obs['clock']['epoch_id']=ident(88)
                else:
                    x.obs['original_run']['started_monotonic_ns']+=1000000
                    x.obs['original_run']['deadline_monotonic_ns']+=1000000
                    x.obs['original_run']['started_unix_ms']+=1;x.obs['original_run']['expires_at_unix_ms']+=1
            s.action_hook=mutate;c=s.controller();out=c.step(orderly=True)
            self.assertPending(out);self.assertEqual(data(out)['original_run'],run())
            self.assertEqual(len(s.requests),1);self.assertIn('enter-admin-only-teardown',data(out)['reported_obligations'])
            self.assertIn('CLOCK_EPOCH_CHANGED' if kind=='epoch' else 'ORIGINAL_RUN_CHANGED',data(out)['failures'])

    def test_lifetime_bounds_and_representation_are_not_renewal(self):
        for duration in (0,-1,1800000000001):
            r=run();r['deadline_monotonic_ns']=r['started_monotonic_ns']+duration
            with self.assertRaises(w.WatchdogFailure):w.WatchdogController(r,inventory())
        for bad in (-1,2**63,True,1.0):
            r=run();r['started_unix_ms']=bad
            with self.assertRaises(w.WatchdogFailure):w.WatchdogController(r,inventory())
        r=run();r['expires_at_unix_ms']-=2
        with self.assertRaises(w.WatchdogFailure):w.WatchdogController(r,inventory())
        r=run();r['expires_at_unix_ms']-=1;s=Seams(r);s.obs['clock']['monotonic_ns']=r['deadline_monotonic_ns']
        out=s.controller().step();self.assertPending(out);self.assertIn('ORIGINAL_DEADLINE_REACHED',data(out)['failures'])

    def test_queued_success_steps_are_serial_without_duplicate_intents(self):
        s=Seams();s.obs['health']['host']='FAILED';c=s.controller();results=[];errors=[];start=threading.Event()
        def worker():
            try:
                if not start.wait(3):raise RuntimeError('test start timeout')
                results.append(c.step())
            except BaseException as exc:errors.append(type(exc).__name__)
        workers=[threading.Thread(target=worker) for _ in range(12)]
        try:
            for worker_thread in workers:worker_thread.start()
            start.set()
        finally:
            start.set()
            for worker_thread in workers:
                if worker_thread.ident is not None:worker_thread.join(3)
        self.assertEqual(errors,[]);self.assertTrue(all(not t.is_alive() for t in workers));self.assertEqual(len(results),12)
        self.assertEqual([json.loads(r)['action'] for r in s.requests],FAILURE_ACTIONS)
        self.assertEqual(len(set(s.requests)),9)
        for out in results:self.assertPending(out)

    def test_source_derived_all_phases_health_deadline_compatibility(self):
        cases=0
        for plane in ('local','ci'):
            for phase in source_active_phases():
                for health in ('OK_REPORTED','FAILED','MISSING'):
                    for delta in (-1,0,1):
                        with self.subTest(plane=plane,phase=phase,health=health,delta=delta):
                            s=Seams(run(plane));s.obs['phase']=phase;s.obs['health']['host']=health
                            s.obs['clock']['monotonic_ns']=s.run['deadline_monotonic_ns']+delta
                            out=s.controller().step();failure=health!='OK_REPORTED' or delta>=0
                            self.assertEqual(data(out)['mode'],'FAILURE' if failure else 'MONITORING')
                            self.assertFalse(data(out)['progress_blocked'])
                            self.assertEqual([json.loads(r)['action'] for r in s.requests],['revoke-all-access'] if failure else [])
                            self.assertEqual(data(out)['verified_actions'],[])
                            if failure:self.assertPending(out)
                            self.assertEqual(out.admission_authority,'NONE');cases+=1
        self.assertEqual(cases,198)

    def test_valid_tls_verified_transition_then_failure_or_deadline(self):
        self.assertIn('TLS_VERIFIED',source_active_phases());cases=0
        for plane in ('local','ci'):
            for trigger in ('critical-in-TLS_VERIFIED','critical-after-TEST','deadline-in-TLS_VERIFIED','deadline-after-TEST'):
                s=Seams(run(plane));s.obs['phase']='TLS_START';c=s.controller()
                first=c.step();self.assertEqual(data(first)['mode'],'MONITORING');self.assertFalse(data(first)['progress_blocked'])
                s.obs['phase']='TLS_VERIFIED';second=c.step()
                self.assertEqual(data(second)['mode'],'MONITORING');self.assertFalse(data(second)['progress_blocked']);self.assertEqual(s.requests,[])
                prefix=data(second)['events']
                if trigger.endswith('after-TEST'):s.obs['phase']='TEST'
                if trigger.startswith('critical'):s.obs['health']['host']='FAILED'
                else:s.obs['clock']['monotonic_ns']=s.run['deadline_monotonic_ns']
                out=c.step();self.assertPending(out);self.assertFalse(data(out)['progress_blocked'])
                self.assertEqual(json.loads(s.requests[0])['action'],'revoke-all-access')
                self.assertEqual(data(out)['events'][:len(prefix)],prefix);self.assertEqual(data(out)['original_run'],run(plane));cases+=1
        self.assertEqual(cases,8)

    def test_real_phase_admission_does_not_expand_orderly_or_output_authority(self):
        for plane in ('local','ci'):
            s=Seams(run(plane));s.obs['phase']='TLS_VERIFIED';out=s.controller().step(orderly=True)
            self.assertPending(out);self.assertEqual(data(out)['mode'],'FAILURE')
            self.assertEqual(json.loads(s.requests[0])['action'],'revoke-all-access')
            for phase in ('DESTROYED','TLS_VERIFIED_OTHER','tls_verified','',None,True):
                s=Seams(run(plane));s.obs['phase']=phase;out=s.controller().step()
                self.assertPending(out);self.assertTrue(data(out)['progress_blocked']);self.assertEqual(s.requests,[])
                self.assertEqual(out.assessment041_authority,'NONE');self.assertEqual(out.source_adoption,'NOT_ADOPTED')


if __name__=='__main__':unittest.main(verbosity=2)
