"""Stateless inert audit catalog tests; no journal or material-producing operation."""
from dataclasses import replace
import json
import unittest

from audit_catalog import (CatalogContext,CatalogFailure,CatalogLaunch,CatalogResource,NATIVE,ROOT_CLASS,
                           SCHEMAS,SCOPE,UnavailableCatalogEmitter,encode_event,parse_event)
from object_format import CLASSES
from precheck import CONTRACT_SHA256,FixtureExecutionDisabled
from protocol import SOCKET_GRANTS,SOCKET_UIDS

RUN='a'*32


def context(plane='ci'):
    launches,resources=[],[]
    for i,(consumer,(uid,phase,namespace,item)) in enumerate(NATIVE.items(),1):
        lease,family=f'{i*2:032x}',f'{i*2+1:032x}'
        launches.append(CatalogLaunch(consumer,f'{i+20:032x}',lease,family))
        resources += [CatalogResource(lease,'lease',uid),CatalogResource(family,'native-family',uid)]
    resources += [CatalogResource(f'{i:032x}',kind,1100) for i,kind in enumerate(['network','tmpfs','trust-context'],10)]
    return CatalogContext(plane,RUN,CONTRACT_SHA256,2_800_000,4100,41,tuple(launches),tuple(resources))


def event(operation,c):
    e=dict(operation=operation,phase='INITDB',outcome='INERT_ATTEMPT',correlation_id='inert-catalog-01')
    def object_fields(ns,item):
        return {'reference':c.reference(ns,item),'class':CLASSES[(ns,item)]}
    if operation in {'generate_root','destroy_root'}:
        e.update(consumer='store.crypto',uid=1100,reference=c.reference('fixture-store-root','encryption-key'),
                 **{'class':ROOT_CLASS},phase='ROOT_READY' if operation=='generate_root' else 'TEARDOWN')
    elif operation in {'store.generate.db','store.derive.scram','store.generate.tls','encrypt_object','decrypt_object','object.remove'}:
        ns,item=('database-role-verifier','app_rw') if operation=='store.derive.scram' else ('database-tls-server','private-key') if operation=='store.generate.tls' else ('database-app-rw','password')
        e.update(consumer='store.crypto',uid=1100,nonce_counter=1,object_version=1,expires_at_unix_ms=c.expires_at_unix_ms,**object_fields(ns,item))
        if operation=='store.generate.tls':e['phase']='CERTIFICATE_ISSUE'
        if operation in {'decrypt_object','object.remove'}:e['phase']='TEST'
        if operation=='decrypt_object':e['recipient']='db.runtime'
    elif operation=='read':
        e.update(phase='TEST',consumer='db.runtime',uid=1105,pid=5105,request_seq=1,**object_fields('database-app-rw','password'))
    elif operation in {'lease.publish','native.launch','native.identity','native.retire'}:
        l=c.launches[0];uid,phase,ns,item=NATIVE[l.consumer]
        e.update(phase=phase,consumer=l.consumer,uid=uid,launch_id=l.launch_id,
                 resource_id=l.lease_resource_id if operation=='lease.publish' else l.family_resource_id,**object_fields(ns,item))
        if operation=='native.identity':e.update(pid=5101,start_ticks=61,parent_pid=c.launcher_pid,parent_start_ticks=c.launcher_start_ticks)
    elif operation in {'run.phase','run.revoke','run.cleanup','resource.remove'}:
        e.update(consumer='supervisor',uid=1100,phase='TEARDOWN')
        if operation=='run.phase':e.update(phase='PRECHECK',previous_phase='PRECHECK',next_phase='AUDIT_READY')
        if operation=='resource.remove':e['resource_id']=c.resources[0].resource_id
    else:
        e.update(phase='TEST',outcome='INERT_DENIED',reason='UNREGISTERED_SENDER',channel_id='channel-inert-01',
                 expected_request_seq=1,observed_pid=None,observed_uid=0,observed_gid=None)
    return e


class AuditCatalogTests(unittest.TestCase):
    def test_all_eighteen_operation_schemas_encode_immutable_safe_envelopes(self):
        for plane in ['local','ci']:
            c=context(plane)
            for op in SCHEMAS:
                with self.subTest(plane=plane,operation=op):
                    e=event(op,c);raw=encode_event(e,context=c);payload=json.loads(raw)
                    self.assertIs(type(raw),bytes);self.assertLessEqual(len(raw),4096)
                    self.assertEqual(SCOPE,payload['scope']);self.assertEqual(plane,payload['plane'])
                    self.assertEqual(RUN,payload['run_id']);self.assertEqual(e,payload['event'])
                    self.assertEqual(raw,parse_event(json.dumps(e).encode(),context=c))
                    e['correlation_id']='later-mutation'
                    self.assertNotIn(b'later-mutation',raw)
        self.assertEqual(18,len(SCHEMAS))

    def test_context_and_registered_resources_cannot_change_identity(self):
        c=context()
        for changes in [dict(plane='production'),dict(run_id='A'*32),dict(contract_sha256='0'*64),dict(expires_at_unix_ms=True),
                        dict(launcher_pid=True),dict(launcher_start_ticks=0),dict(launches=list(c.launches)),
                        dict(launches=c.launches[:-1]),dict(resources=c.resources[:-4])]:
            with self.subTest(changes=changes),self.assertRaises(CatalogFailure):encode_event(event('read',c),context=replace(c,**changes))
        for resource in [replace(c.resources[0],owner_uid=1100),replace(c.resources[0],kind='harness'),replace(c.resources[0],resource_id=c.resources[1].resource_id)]:
            bad=replace(c,resources=(resource,)+c.resources[1:])
            with self.assertRaises(CatalogFailure):encode_event(event('read',c),context=bad)

    def test_every_schema_rejects_extra_material_and_untrusted_envelope_fields(self):
        c=context()
        fields=['value','plaintext','ciphertext','tag','key','password','verifier','digest','argv','run_id','plane','scope','contract_sha256']
        for op in SCHEMAS:
            for field in fields:
                e=event(op,c);e[field]='INERT-DO-NOT-ECHO'
                with self.subTest(operation=op,field=field),self.assertRaisesRegex(CatalogFailure,'^AUDIT_CATALOG_INVALID$'):
                    encode_event(e,context=c)

    def test_required_fields_are_not_optional(self):
        c=context()
        for op in SCHEMAS:
            e=event(op,c)
            for key in e:
                changed=dict(e);del changed[key]
                with self.subTest(operation=op,missing=key),self.assertRaises(CatalogFailure):encode_event(changed,context=c)

    def test_root_operations_are_internal_only_and_not_ordinary_reads(self):
        c=context()
        for op in ['generate_root','destroy_root']:
            for changes in [dict(consumer='db.provision',uid=1103),dict(phase='TEST'),dict(reference=c.reference('database-app-rw','password'))]:
                e=event(op,c);e.update(changes)
                with self.assertRaises(CatalogFailure):encode_event(e,context=c)
        e=event('read',c);e.update(reference=c.reference('fixture-store-root','encryption-key'),**{'class':ROOT_CLASS})
        with self.assertRaises(CatalogFailure):encode_event(e,context=c)

    def test_all_nine_socket_grants_and_twelve_decrypt_recipient_grants(self):
        c=context()
        grants=list(SOCKET_GRANTS)+[(ns,item,consumer,phase) for consumer,(uid,phase,ns,item) in NATIVE.items()]
        for ns,item,consumer,phase in grants:
            e=event('decrypt_object',c);e.update(reference=c.reference(ns,item),**{'class':CLASSES[(ns,item)]},recipient=consumer,phase=phase)
            encode_event(e,context=c)
            if (ns,item,consumer,phase) in SOCKET_GRANTS:
                r=event('read',c);r.update(reference=e['reference'],**{'class':e['class']},consumer=consumer,uid=SOCKET_UIDS[consumer],phase=phase)
                encode_event(r,context=c)
            e['recipient']='store.crypto'
            with self.assertRaises(CatalogFailure):encode_event(e,context=c)
        self.assertEqual(12,len(grants))

    def test_generation_subtypes_phase_version_nonce_and_expiry_are_exact(self):
        c=context()
        for op in ['store.generate.db','store.derive.scram','store.generate.tls','encrypt_object']:
            for changes in [dict(phase='TEST'),dict(nonce_counter=0),dict(nonce_counter=33),dict(nonce_counter=True),
                            dict(object_version=True),dict(object_version=2),dict(expires_at_unix_ms=2_800_001)]:
                e=event(op,c);e.update(changes)
                with self.assertRaises(CatalogFailure):encode_event(e,context=c)
        for op in ['store.generate.db','store.derive.scram']:
            e=event('store.generate.tls',c);e['operation']=op
            with self.assertRaises(CatalogFailure):encode_event(e,context=c)

    def test_reference_binding_rejects_wrong_plane_run_class_case_or_alias(self):
        c=context();e=event('read',c)
        for reference in [e['reference'].replace('ci','local',1),e['reference'].replace(RUN,'b'*32),
                          e['reference']+'?x=1',e['reference'].upper(),e['reference'].replace('password','%70assword')]:
            with self.assertRaises(CatalogFailure):encode_event(dict(e,reference=reference),context=c)
        with self.assertRaises(CatalogFailure):encode_event(dict(e,**{'class':'fixture-store-root-encryption-key'}),context=c)

    def test_native_records_bind_exact_launch_resource_principal_and_parent(self):
        c=context()
        for op in ['lease.publish','native.launch','native.identity','native.retire']:
            for changes in [dict(consumer='db.runtime'),dict(uid=1102),dict(launch_id='f'*32),dict(resource_id=c.resources[-1].resource_id),dict(phase='TEST')]:
                e=event(op,c);e.update(changes)
                with self.assertRaises(CatalogFailure):encode_event(e,context=c)
        for changes in [dict(pid=4100),dict(pid=True),dict(start_ticks=0),dict(parent_pid=4200),dict(parent_start_ticks=42)]:
            e=event('native.identity',c);e.update(changes)
            with self.assertRaises(CatalogFailure):encode_event(e,context=c)

    def test_denials_allow_unknown_observations_but_never_raw_requested_material(self):
        c=context();e=event('request.denied',c);encode_event(e,context=c)
        for changes in [dict(reason='RAW-EXCEPTION-TEXT'),dict(outcome='INERT_ATTEMPT'),dict(expected_request_seq=66),
                        dict(observed_pid=True),dict(observed_uid=-1),dict(observed_gid=2**32),dict(channel_id='x\n')]:
            with self.assertRaises(CatalogFailure):encode_event(dict(e,**changes),context=c)
        e['reference']='invalid-request-bytes'
        with self.assertRaises(CatalogFailure):encode_event(e,context=c)

    def test_lifecycle_transitions_cleanup_and_registered_resources(self):
        c=context()
        for old,new in [('PRECHECK','AUDIT_READY'),('TEST','TEARDOWN'),('PROVISION','CLEANUP_PENDING'),('CLEANUP_PENDING','DESTROYED')]:
            e=event('run.phase',c);e.update(phase=old,previous_phase=old,next_phase=new);encode_event(e,context=c)
        for old,new in [('TEST','INITDB'),('PRECHECK','TEST'),('DESTROYED','PRECHECK'),('TEST','TEST')]:
            e=event('run.phase',c);e.update(phase=old,previous_phase=old,next_phase=new)
            with self.assertRaises(CatalogFailure):encode_event(e,context=c)
        with self.assertRaises(CatalogFailure):encode_event(dict(event('run.cleanup',c),phase='TEST'),context=c)
        with self.assertRaises(CatalogFailure):encode_event(dict(event('resource.remove',c),resource_id='f'*32),context=c)

    def test_no_operational_success_or_qualification_outcome_can_be_encoded(self):
        c=context()
        for op in SCHEMAS:
            for outcome in ['COMPLETED','DELIVERED','SUCCESS','QUALIFIED','ROOT_CREATED']:
                with self.assertRaises(CatalogFailure):encode_event(dict(event(op,c),outcome=outcome),context=c)

    def test_strict_scalar_types_reject_custom_equality_and_bool_integers(self):
        c=context()
        class EqualsAnything:
            def __eq__(self,other):return True
            def __ne__(self,other):return False
        for op in SCHEMAS:
            e=event(op,c)
            for key,value in e.items():
                if value is None:continue
                bad=dict(e);bad[key]=True if type(value)is int else EqualsAnything()
                with self.subTest(operation=op,key=key),self.assertRaises(CatalogFailure):encode_event(bad,context=c)

    def test_strict_bounded_json_rejects_duplicates_constants_invalid_utf8_and_envelope_input(self):
        c=context();good=json.dumps(event('read',c)).encode()
        bad=[b'',b' '*4097,b'\xff',good+b'{}',good+b'\0',b'[]',b'{"operation":"read","operation":"read"}',
             b'{"operation":NaN}',b'['*1000+b']'*1000,encode_event(event('read',c),context=c)]
        for raw in bad:
            with self.subTest(raw=raw[:30]),self.assertRaisesRegex(CatalogFailure,'^AUDIT_CATALOG_INVALID$'):parse_event(raw,context=c)
        self.assertEqual(encode_event(event('read',c),context=c),parse_event(good,context=c))

    def test_deterministic_encoding_is_not_stateful_permission_or_durable_emission(self):
        c=context();e=event('generate_root',c)
        self.assertEqual(encode_event(e,context=c),encode_event(dict(reversed(list(e.items()))),context=c))
        with self.assertRaises(FixtureExecutionDisabled):UnavailableCatalogEmitter().emit(encode_event(e,context=c))

    def test_each_native_principal_has_all_four_exact_event_bindings(self):
        count=0
        for plane in ['local','ci']:
            c=context(plane)
            for launch in c.launches:
                uid,phase,ns,item=NATIVE[launch.consumer]
                for op in ['lease.publish','native.launch','native.identity','native.retire']:
                    e=event(op,c)
                    e.update(consumer=launch.consumer,uid=uid,phase=phase,reference=c.reference(ns,item),
                             **{'class':CLASSES[(ns,item)]},launch_id=launch.launch_id,
                             resource_id=launch.lease_resource_id if op=='lease.publish' else launch.family_resource_id)
                    encode_event(e,context=c);count+=1
                    if op=='native.retire':
                        for cleanup_phase in ['TEARDOWN','CLEANUP_PENDING']:
                            encode_event(dict(e,phase=cleanup_phase),context=c)
        self.assertEqual(24,count)

    def test_all_nine_child_generation_and_encryption_bindings(self):
        c=context()
        for (ns,item),class_id in CLASSES.items():
            phase='CERTIFICATE_ISSUE' if ns.startswith('database-tls-') else 'INITDB'
            gen='store.generate.tls' if ns.startswith('database-tls-') else 'store.derive.scram' if ns=='database-role-verifier' else 'store.generate.db'
            for op in [gen,'encrypt_object']:
                e=event(op,c);e.update(reference=c.reference(ns,item),**{'class':class_id},phase=phase)
                encode_event(e,context=c)
                e['phase']='ROOT_READY'
                with self.assertRaises(CatalogFailure):encode_event(e,context=c)


if __name__=='__main__':unittest.main(verbosity=2)
