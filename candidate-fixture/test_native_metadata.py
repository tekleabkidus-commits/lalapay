"""Only inert metadata observations. No files, process launches, cryptography or private material."""
import copy
import json
from dataclasses import replace
import pickle
import threading
import unittest

from object_format import CLASSES, ExpectedBinding
from precheck import CONTRACT_SHA256, FixtureExecutionDisabled
from native_metadata import (NATIVE, SCOPE, LeaseObservation, NativeLaunch, NativeMetadataController,
                             NativeMetadataFailure, NativePlan, NativeProfile, ProcessObservation,
                             RemovalObservation, ResourceIdentity)

RUN = 'a'*32


def plan():
    launches, resources = [], []
    for i,(consumer,(uid,phase,namespace,item,kind)) in enumerate(NATIVE.items(),1):
        lease = ResourceIdentity(f'{i*2:032x}','lease',RUN,uid,f'/inert-fixture/{RUN}/leases/{consumer.replace(".","-")}/private')
        family = ResourceIdentity(f'{i*2+1:032x}','native-family',RUN,uid,None)
        expected = ExpectedBinding('ci',namespace,item,RUN,CLASSES[(namespace,item)],2_800_000,CONTRACT_SHA256)
        profile = NativeProfile(consumer,'b'*64,'c'*64,'d'*64)
        launches.append(NativeLaunch(f'{i+20:032x}',expected,consumer,uid,phase,kind,profile,lease,family))
        resources += [lease,family]
    for i,(kind,path) in enumerate([('network',None),('tmpfs',f'/inert-fixture/{RUN}'),('trust-context',f'/inert-fixture/{RUN}/public-trust')],10):
        resources.append(ResourceIdentity(f'{i:032x}',kind,RUN,1100,path))
    return NativePlan('ci',RUN,CONTRACT_SHA256,'/inert-fixture',100.0,1900.0,1_000_000,2_800_000,
                      4100,41,tuple(launches),tuple(resources))


class InertAudit:
    def __init__(self): self.events=[]; self.hook=None
    def append_and_sync(self,event):
        self.events.append(dict(event))
        if self.hook:self.hook(event)


class InertAdapter:
    def __init__(self, p): self.plan=p; self.calls=[]; self.leases={}; self.hook=None
    def _call(self, operation, value):
        self.calls.append((operation,value))
        if self.hook:self.hook(operation,value)
    def publish_metadata(self, launch):
        self._call('publish',launch)
        obs=LeaseObservation(SCOPE,launch.lease,1,int(launch.lease.resource_id,16)+100,launch.uid,0o400,0o700,1,True,True,True,True)
        self.leases[launch.consumer]=obs
        return obs
    def observe_lease_metadata(self,launch):
        self._call('observe',launch)
        return self.leases[launch.consumer]
    def launch_metadata(self,launch):
        self._call('launch',launch)
        return ProcessObservation(SCOPE,launch.family,5000+int(launch.launch_id,16),60,launch.uid,launch.uid,
                                  self.plan.launcher_pid,self.plan.launcher_start_ticks,launch.profile.executable_sha256,
                                  launch.profile.public_arguments_sha256,launch.profile.native_policy_sha256,True,True,True,True)
    def remove_metadata(self,resource,process,lease):
        self._call('remove',(resource,process,lease))
        return RemovalObservation(SCOPE,resource,True,True)


class NativeMetadataTests(unittest.TestCase):
    def controller(self,**kwargs):
        self.p=plan()
        if kwargs.get('plane')=='local':
            self.p=replace(self.p,plane='local',launches=tuple(replace(x,expected=replace(x.expected,plane='local')) for x in self.p.launches))
        self.audit=InertAudit(); self.adapter=InertAdapter(self.p)
        self.now,self.wall,self.phase=100.0,1_000_000,'CERTIFICATE_ISSUE'
        return NativeMetadataController(self.p,clock=lambda:self.now,wall_clock_ms=lambda:self.wall,
                                         phase=kwargs.get('phase',lambda:self.phase),audit=kwargs.get('audit',self.audit),
                                         adapter=kwargs.get('adapter',self.adapter))
    def issue_metadata(self,c,launch):
        self.phase=launch.phase; c.publish(launch); c.launch(launch)
    def through_server(self,c):
        for launch in self.p.launches:
            self.issue_metadata(c,launch)
            if launch.consumer!='tls.server': c.retire(launch)
        self.phase='TEST'; c.check_boundary()

    def test_closed_plan_exact_ids_profiles_reference_paths_and_lifetime(self):
        p=plan(); p.validate()
        bad=[dict(plane='prod'),dict(run_id='A'*32),dict(contract_sha256='0'*64),dict(approved_root='/'),
             dict(approved_root='/inert-fixture/../x'),dict(approved_root='/inert-fixture/'),dict(approved_root='//fixture'),
             dict(approved_root='C:/fixture'),dict(deadline_monotonic=1901),dict(deadline_monotonic=10**400),
             dict(started_unix_ms=True),dict(expires_at_unix_ms=2_800_001),dict(launcher_pid=True),
             dict(launches=list(p.launches)),dict(launches=p.launches[:2]),dict(resources=p.resources[:-1])]
        for changes in bad:
            with self.subTest(changes=changes),self.assertRaises(NativeMetadataFailure):replace(p,**changes).validate()

    def test_launch_metadata_cannot_substitute_uid_profile_binding_or_harness(self):
        p=plan(); launch=p.launches[0]
        mutations=[dict(consumer='db.runtime'),dict(uid=1102),dict(phase='TEST'),dict(profile_kind='BROKER_NO_FORK'),
                   dict(expected=replace(launch.expected,namespace='database-tls-server',class_id='postgresql-fixture-tls-server-key')),
                   dict(profile=replace(launch.profile,consumer='db.initdb')),
                   dict(profile=replace(launch.profile,native_policy_sha256='Z'*64)),dict(launch_id='x'),
                   dict(lease=replace(launch.lease,path=f'/elsewhere/{RUN}/private'))]
        for changes in mutations:
            with self.subTest(changes=changes),self.assertRaises(NativeMetadataFailure):
                replace(p,launches=(replace(launch,**changes),)+p.launches[1:]).validate()

    def test_resource_set_rejects_aliases_duplicates_wrong_owner_run_and_unhashable_data(self):
        p=plan()
        for resource in [replace(p.resources[0],resource_id=p.resources[1].resource_id),
                         replace(p.resources[0],run_id='f'*32),replace(p.resources[0],owner_uid=True),
                         replace(p.resources[0],path=[]),replace(p.resources[0],kind='container-wildcard')]:
            with self.subTest(resource=resource),self.assertRaises(NativeMetadataFailure):
                replace(p,resources=(resource,)+p.resources[1:]).validate()
        for kind in ['network','tmpfs','trust-context']:
            resource=next(r for r in p.resources if r.kind==kind)
            bad=replace(resource,path='/foreign/root')
            with self.assertRaises(NativeMetadataFailure): replace(p,resources=tuple(bad if r is resource else r for r in p.resources)).validate()

    def test_default_audit_adapter_and_phase_are_unavailable_before_effects(self):
        for missing in ['audit','adapter','phase']:
            kwargs={missing:None} if missing!='phase' else {}
            if missing=='phase':
                from native_metadata import unavailable_phase
                kwargs={'phase':unavailable_phase}
            c=self.controller(**kwargs)
            with self.assertRaises(NativeMetadataFailure):c.publish(self.p.launches[0])
            self.assertEqual('CLEANUP_PENDING',c.status)
            self.assertEqual([],self.adapter.calls)
            with self.assertRaises(FixtureExecutionDisabled):c.publish_material()

    def test_fixed_three_native_metadata_lifecycle_and_safe_audit(self):
        c=self.controller();self.through_server(c)
        self.assertEqual(['RETIRED','RETIRED','RUNNING'],[c.state(x) for x in self.p.launches])
        self.assertEqual(3,len([x for x in self.adapter.calls if x[0]=='publish']))
        self.assertEqual(3,len([x for x in self.adapter.calls if x[0]=='launch']))
        self.assertEqual(list(range(1,len(self.audit.events)+1)),[x['sequence'] for x in self.audit.events])
        for event in self.audit.events:
            self.assertEqual(SCOPE,event['scope'])
            self.assertFalse({'value','key','ciphertext','tag','verifier','digest','argv'} & event.keys())
        self.phase='TEARDOWN';c.retire(self.p.launches[2]);c.revoke();c.cleanup()
        self.assertEqual('INERT_NATIVE_CLEANUP_ACKNOWLEDGED',c.status)
        self.assertNotEqual('DESTROYED',c.status)
        with self.assertRaises(FixtureExecutionDisabled):c.publish_material()

    def test_only_exact_launch_token_is_accepted_not_equal_clone(self):
        c=self.controller(); launch=self.p.launches[0]
        with self.assertRaises(NativeMetadataFailure):c.publish(replace(launch))
        self.assertEqual([],self.adapter.calls)

    def test_one_publish_launch_and_retirement_per_native_slot(self):
        for repeated in ['publish','launch','retire']:
            c=self.controller();launch=self.p.launches[0]
            self.issue_metadata(c,launch)
            if repeated=='retire':c.retire(launch)
            counts=len(self.adapter.calls)
            with self.assertRaises(NativeMetadataFailure):getattr(c,repeated)(launch)
            self.assertEqual(counts,len(self.adapter.calls))
            self.assertEqual('CLEANUP_PENDING',c.status)

    def test_initdb_and_server_cannot_bypass_prior_native_retirement(self):
        for target in ['INITDB','TLS_START']:
            c=self.controller();self.issue_metadata(c,self.p.launches[0])
            if target=='TLS_START':
                c.retire(self.p.launches[0]);self.issue_metadata(c,self.p.launches[1])
            self.phase=target
            with self.assertRaises(NativeMetadataFailure):c.check_boundary()
            self.assertEqual('CLEANUP_PENDING',c.status)

    def test_missing_server_cannot_claim_verified_tls_or_test_phase(self):
        c=self.controller()
        for launch in self.p.launches[:2]:self.issue_metadata(c,launch);c.retire(launch)
        self.phase='TLS_VERIFIED'
        with self.assertRaises(NativeMetadataFailure):c.check_boundary()

    def test_lease_observation_enforces_custody_metadata_and_scope(self):
        for changes in [dict(scope='QUALIFIED'),dict(device=True),dict(inode=0),dict(owner_uid=1102),
                        dict(file_mode=0o644),dict(directory_mode=0o755),dict(links=2),dict(exclusive=False),
                        dict(no_follow=False),dict(tmpfs=False),dict(no_alias=False)]:
            c=self.controller(); launch=self.p.launches[0]
            original=self.adapter.publish_metadata
            self.adapter.publish_metadata=lambda launch,original=original,changes=changes:replace(original(launch),**changes)
            with self.subTest(changes=changes),self.assertRaises(NativeMetadataFailure):c.publish(launch)
            self.assertEqual('FAILED_CLEANUP_PENDING',c.state(launch))
            self.assertEqual(['publish'],[x[0] for x in self.adapter.calls])

    def test_lease_replacement_before_launch_is_denied_without_spawning(self):
        c=self.controller();launch=self.p.launches[0];c.publish(launch)
        self.adapter.leases[launch.consumer]=replace(self.adapter.leases[launch.consumer],inode=999)
        with self.assertRaises(NativeMetadataFailure):c.launch(launch)
        self.assertNotIn('launch',[x[0] for x in self.adapter.calls])

    def test_native_process_identity_lineage_and_descriptor_custody_metadata(self):
        changes_list=[dict(scope='QUALIFIED'),dict(pid=True),dict(pid=4100),dict(start_ticks=0),dict(uid=1102),dict(gid=1102),
                      dict(parent_pid=4101),dict(parent_start_ticks=42),dict(executable_sha256='e'*64),
                      dict(public_arguments_sha256='e'*64),dict(native_policy_sha256='e'*64),dict(fixed_ids=False),
                      dict(capabilities_dropped=False),dict(no_broker_descriptors=False),dict(lineage_matches=False)]
        for changes in changes_list:
            c=self.controller();launch=self.p.launches[0];c.publish(launch)
            original=self.adapter.launch_metadata
            self.adapter.launch_metadata=lambda launch,original=original,changes=changes:replace(original(launch),**changes)
            with self.subTest(changes=changes),self.assertRaises(NativeMetadataFailure):c.launch(launch)
            self.assertEqual('FAILED_CLEANUP_PENDING',c.state(launch))

    def test_phase_clock_expiry_and_recovery_never_reenable_consumed_slot(self):
        for now,wall,phase in [(1900.0,2_800_000,'CERTIFICATE_ISSUE'),(10**400,1_000_000,'CERTIFICATE_ISSUE'),
                               (100.0,1_000_002,'CERTIFICATE_ISSUE'),(99.0,1_000_000,'CERTIFICATE_ISSUE'),
                               (100.0,1_000_000,'CLEANUP_PENDING')]:
            c=self.controller();self.now,self.wall,self.phase=now,wall,phase
            with self.assertRaises(NativeMetadataFailure):c.publish(self.p.launches[0])
            self.now,self.wall,self.phase=100.0,1_000_000,'CERTIFICATE_ISSUE'
            with self.assertRaises(NativeMetadataFailure):c.publish(self.p.launches[0])
            self.assertEqual([],self.adapter.calls)

    def test_phase_regression_is_denied_even_when_slot_would_match(self):
        c=self.controller();self.through_server(c);self.phase='TLS_START'
        with self.assertRaises(NativeMetadataFailure):c.check_boundary()

    def test_pre_publication_and_pre_launch_audit_failures_prevent_adapter_action(self):
        for operation in ['lease.publish','native.launch']:
            c=self.controller();launch=self.p.launches[0]
            if operation=='native.launch':c.publish(launch)
            def fail(event):
                if event['operation']==operation:raise RuntimeError('INERT-UNSAFE-DETAIL')
            self.audit.hook=fail
            with self.assertRaisesRegex(NativeMetadataFailure,'^NATIVE_FAILED_OR_UNCERTAIN$'):
                c.publish(launch) if operation=='lease.publish' else c.launch(launch)
            self.assertNotIn('publish' if operation=='lease.publish' else 'launch',[x[0] for x in self.adapter.calls])

    def test_expiry_at_pending_audit_prevents_publication_or_launch(self):
        for operation in ['lease.publish','native.launch']:
            c=self.controller();launch=self.p.launches[0]
            if operation=='native.launch':c.publish(launch)
            def expire(event):
                if event['operation']==operation:self.now,self.wall=1900.0,2_800_000
            self.audit.hook=expire
            with self.assertRaises(NativeMetadataFailure):
                c.publish(launch) if operation=='lease.publish' else c.launch(launch)
            self.assertNotIn('publish' if operation=='lease.publish' else 'launch',[x[0] for x in self.adapter.calls])

    def test_post_publication_and_launch_audit_uncertainty_never_claims_success(self):
        for operation,outcome in [('lease.publish','INERT_METADATA_VALIDATED_PENDING_FINAL_CHECKS'),
                                  ('native.launch','INERT_IDENTITY_VALIDATED_PENDING_FINAL_CHECKS')]:
            c=self.controller();launch=self.p.launches[0]
            if operation=='native.launch':c.publish(launch)
            def fail(event):
                if event['outcome']==outcome:raise RuntimeError('inert retained audit uncertainty')
            self.audit.hook=fail
            with self.assertRaises(NativeMetadataFailure):
                c.publish(launch) if operation=='lease.publish' else c.launch(launch)
            self.assertEqual(outcome,self.audit.events[-1]['outcome'])
            self.assertEqual('CLEANUP_PENDING',c.status)
            with self.assertRaises(NativeMetadataFailure):c.publish(launch)

    def test_partial_adapter_failure_stays_pending_and_uses_registered_cleanup_subset(self):
        c=self.controller();launch=self.p.launches[0]
        self.adapter.hook=lambda operation,value:(_ for _ in ()).throw(RuntimeError('inert partial')) if operation=='publish' else None
        with self.assertRaises(NativeMetadataFailure):c.publish(launch)
        self.adapter.hook=None;c.cleanup()
        removed=[x[1][0] for x in self.adapter.calls if x[0]=='remove']
        self.assertEqual(9,len(removed));self.assertEqual(set(self.p.resources),set(removed))
        self.assertEqual(['native-family']*3+['lease']*3+['network','trust-context','tmpfs'],[r.kind for r in removed])
        self.assertEqual('INERT_NATIVE_CLEANUP_ACKNOWLEDGED',c.status)

    def test_retirement_stops_family_before_removing_lease_and_passes_pinned_observations(self):
        c=self.controller();launch=self.p.launches[0];self.issue_metadata(c,launch);c.retire(launch)
        removed=[x[1] for x in self.adapter.calls if x[0]=='remove']
        self.assertEqual([launch.family,launch.lease],[x[0] for x in removed])
        for _,process,lease in removed:
            self.assertEqual(launch.family,process.family);self.assertEqual(launch.lease,lease.resource)

    def test_wrong_resource_or_unverified_removal_never_completes_cleanup(self):
        for change in ['identity','absent','resource']:
            c=self.controller();c.revoke()
            original=self.adapter.remove_metadata
            def wrong(resource,process,lease):
                result=original(resource,process,lease)
                return replace(result,**({'identity_verified':False} if change=='identity' else {'absent':False} if change=='absent' else {'resource':self.p.resources[-1]}))
            self.adapter.remove_metadata=wrong
            with self.assertRaises(NativeMetadataFailure):c.cleanup()
            self.assertEqual('CLEANUP_PENDING',c.status)
            self.assertEqual(set(),c._removed)

    def test_cleanup_acknowledgment_failure_preserves_uncertainty_and_prior_progress(self):
        c=self.controller();c.revoke()
        def fail(event):
            if event['operation']=='native.cleanup':raise RuntimeError('inert completion uncertainty')
        self.audit.hook=fail
        with self.assertRaises(NativeMetadataFailure):c.cleanup()
        self.assertEqual('CLEANUP_PENDING',c.status);self.assertEqual(9,len(c._removed))
        self.audit.hook=None;c.cleanup()
        self.assertEqual(9,len([x for x in self.adapter.calls if x[0]=='remove']))
        self.assertEqual('INERT_NATIVE_CLEANUP_ACKNOWLEDGED',c.status)

    def test_revoke_required_cleanup_after_expiry_and_no_restart(self):
        c=self.controller()
        with self.assertRaises(NativeMetadataFailure):c.cleanup()
        self.now,self.wall=1900.0,2_800_000;c.revoke();c.cleanup();c.cleanup()
        self.assertEqual(9,len(c._removed))
        with self.assertRaises(NativeMetadataFailure):c.publish(self.p.launches[0])

    def test_concurrent_duplicate_publications_have_one_attempt_and_revoke(self):
        c=self.controller();launch=self.p.launches[0];results=[]
        def publish():
            try:c.publish(launch);results.append('staged')
            except NativeMetadataFailure:results.append('denied')
        workers=[threading.Thread(target=publish) for _ in range(8)]
        for w in workers:w.start()
        for w in workers:w.join(timeout=2);self.assertFalse(w.is_alive())
        self.assertEqual(1,results.count('staged'));self.assertEqual(7,results.count('denied'))
        self.assertEqual(1,len([x for x in self.adapter.calls if x[0]=='publish']))
        self.assertEqual('CLEANUP_PENDING',c.status)

    def test_reentrant_adapter_audit_callback_does_not_deadlock(self):
        c=self.controller();launch=self.p.launches[0];results=[]
        self.audit.hook=lambda event:c.publish(launch)
        def publish():
            try:c.publish(launch)
            except NativeMetadataFailure as exc:results.append(str(exc))
        worker=threading.Thread(target=publish,daemon=True);worker.start();worker.join(timeout=2)
        self.assertFalse(worker.is_alive());self.assertEqual(['NATIVE_FAILED_OR_UNCERTAIN'],results)

    def test_controller_and_launch_tokens_cannot_be_cloned_or_pickled(self):
        c=self.controller()
        for value in [c,self.p.launches[0]]:
            for operation in [copy.copy,copy.deepcopy,pickle.dumps]:
                with self.assertRaises(TypeError):operation(value)

    def test_expiry_after_adapter_return_keeps_slot_unavailable(self):
        for operation in ['publish','launch']:
            c=self.controller();launch=self.p.launches[0]
            if operation=='launch':c.publish(launch)
            def expire(action,value):
                if action==operation:self.now,self.wall=1900.0,2_800_000
            self.adapter.hook=expire
            with self.assertRaises(NativeMetadataFailure):getattr(c,operation)(launch)
            self.assertEqual('FAILED_CLEANUP_PENDING',c.state(launch))
            self.assertTrue(any(x[0]==operation for x in self.adapter.calls))
            self.assertIn('PENDING_BEFORE_ADAPTER',self.audit.events[-1]['outcome'])

    def test_audit_sequence_exhaustion_prevents_adapter_invocation(self):
        c=self.controller();c._sequence=2**64-1
        with self.assertRaises(NativeMetadataFailure):c.publish(self.p.launches[0])
        self.assertEqual([],self.audit.events);self.assertEqual([],self.adapter.calls)

    def test_observation_fields_cannot_use_custom_equality_objects(self):
        class EqualToAnything:
            def __eq__(self,other):return True
            def __ne__(self,other):return False
        for field in ['scope','resource']:
            c=self.controller();launch=self.p.launches[0]
            original=self.adapter.publish_metadata
            self.adapter.publish_metadata=lambda launch,original=original,field=field:replace(original(launch),**{field:EqualToAnything()})
            with self.assertRaises(NativeMetadataFailure):c.publish(launch)
        c=self.controller();launch=self.p.launches[0];c.publish(launch)
        original=self.adapter.launch_metadata
        self.adapter.launch_metadata=lambda launch:replace(original(launch),executable_sha256=EqualToAnything())
        with self.assertRaises(NativeMetadataFailure):c.launch(launch)

    def test_nested_resource_equality_is_never_invoked_on_foreign_observations(self):
        class Foreign(str):
            calls=0
            def __eq__(self,other):Foreign.calls+=1;return True
            def __ne__(self,other):Foreign.calls+=1;return False
            __hash__=str.__hash__
        for surface in ['publish','process','remove','reobserve']:
            for field in ['resource_id','kind','run_id','owner_uid','path']:
                c=self.controller();launch=self.p.launches[0];Foreign.calls=0
                def altered(resource):return replace(resource,**{field:Foreign('INERT-FOREIGN-'+field)})
                if surface=='publish':
                    original=self.adapter.publish_metadata
                    self.adapter.publish_metadata=lambda launch:replace(original(launch),resource=altered(launch.lease))
                    call=lambda:c.publish(launch)
                elif surface in ['process','reobserve']:
                    c.publish(launch)
                    if surface=='process':
                        original=self.adapter.launch_metadata
                        self.adapter.launch_metadata=lambda launch:replace(original(launch),family=altered(launch.family))
                    else:self.adapter.leases[launch.consumer]=replace(self.adapter.leases[launch.consumer],resource=altered(launch.lease))
                    call=lambda:c.launch(launch)
                else:
                    c.revoke();original=self.adapter.remove_metadata
                    self.adapter.remove_metadata=lambda resource,process,lease:replace(original(resource,process,lease),resource=altered(resource))
                    call=c.cleanup
                with self.subTest(surface=surface,field=field),self.assertRaises(NativeMetadataFailure):call()
                self.assertEqual(0,Foreign.calls)
                self.assertEqual('CLEANUP_PENDING',c.status)
                if surface=='remove':self.assertEqual(set(),c._removed)
                if surface=='reobserve':self.assertNotIn('launch',[x[0] for x in self.adapter.calls])

    def test_plan_nested_resources_and_launch_scalars_are_exact_builtin_types(self):
        class Foreign(str):
            calls=0
            def __eq__(self,other):Foreign.calls+=1;return True
            def __ne__(self,other):Foreign.calls+=1;return False
            __hash__=str.__hash__
        p=plan()
        for field in ['resource_id','kind','run_id','owner_uid','path']:
            for location in ['inventory','launch']:
                Foreign.calls=0;fake=replace(p.resources[0],**{field:Foreign('INERT-FOREIGN-'+field)})
                bad=replace(p,resources=(fake,)+p.resources[1:]) if location=='inventory' else replace(p,launches=(replace(p.launches[0],lease=fake),)+p.launches[1:])
                with self.assertRaises(NativeMetadataFailure):bad.validate()
                self.assertEqual(0,Foreign.calls)
        for launch in [replace(p.launches[0],phase=Foreign('INERT-FOREIGN')),
                       replace(p.launches[0],profile_kind=Foreign('INERT-FOREIGN')),
                       replace(p.launches[0],profile=replace(p.launches[0].profile,consumer=Foreign('INERT-FOREIGN'))),
                       replace(p.launches[0],expected=replace(p.launches[0].expected,plane=Foreign('INERT-FOREIGN')))]:
            Foreign.calls=0
            with self.assertRaises(NativeMetadataFailure):replace(p,launches=(launch,)+p.launches[1:]).validate()
            self.assertEqual(0,Foreign.calls)

    def test_uncertain_audit_sequences_never_reuse_ids_at_fourteen_boundaries(self):
        for plane in ['local','ci']:
            for boundary in ['publish_pre','publish_post','launch_pre','launch_post','retire_pre','retire_post','cleanup_ack']:
                c=self.controller(plane=plane);launch=self.p.launches[0]
                if boundary.startswith(('launch','retire')):c.publish(launch)
                if boundary.startswith('retire'):c.launch(launch)
                if boundary=='cleanup_ack':c.revoke()
                def matches(e):
                    if boundary=='cleanup_ack':return e['operation']=='native.cleanup'
                    op='lease.publish' if boundary.startswith('publish') else 'native.launch' if boundary.startswith('launch') else 'resource.remove'
                    if e['operation']!=op:return False
                    return (e['outcome'] in {'INERT_PENDING_BEFORE_ADAPTER_NO_MATERIAL','INERT_PENDING_BEFORE_ADAPTER_NO_PROCESS','INERT_REMOVAL_PENDING'}) == boundary.endswith('pre')
                def fail(e):
                    if matches(e):raise RuntimeError('inert retained audit uncertainty')
                self.audit.hook=fail
                with self.subTest(plane=plane,boundary=boundary),self.assertRaises(NativeMetadataFailure):
                    if boundary.startswith('publish'):c.publish(launch)
                    elif boundary.startswith('launch'):c.launch(launch)
                    elif boundary.startswith('retire'):c.retire(launch)
                    else:c.cleanup()
                count=len(self.audit.events);retained=json.dumps(self.audit.events,sort_keys=True);failed_id=self.audit.events[-1]['sequence']
                self.assertEqual(failed_id,c._sequence)
                self.audit.hook=None;c.cleanup()
                self.assertEqual(retained,json.dumps(self.audit.events[:count],sort_keys=True))
                self.assertTrue(all(e['sequence']>failed_id for e in self.audit.events[count:]))
                ids=[e['sequence'] for e in self.audit.events]
                self.assertEqual(sorted(set(ids)),ids)
                self.assertEqual('INERT_NATIVE_CLEANUP_ACKNOWLEDGED',c.status)

    def test_before_retention_audit_failure_burns_identity_and_leaves_gap(self):
        c=self.controller();original=self.audit.append_and_sync
        self.audit.append_and_sync=lambda e:(_ for _ in ()).throw(RuntimeError('inert before retention'))
        with self.assertRaises(NativeMetadataFailure):c.publish(self.p.launches[0])
        self.assertEqual(1,c._sequence);self.assertEqual([],self.audit.events)
        self.audit.append_and_sync=original;c.cleanup()
        self.assertEqual(2,self.audit.events[0]['sequence'])
        self.assertEqual(list(range(2,c._sequence+1)),[e['sequence'] for e in self.audit.events])


if __name__=='__main__':unittest.main(verbosity=2)
