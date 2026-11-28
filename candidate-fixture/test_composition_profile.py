"""Pure metadata joins. No controller, journal, registry, lease or runtime is constructed."""
from dataclasses import asdict,replace
import hashlib
import json
import unittest

from audit_catalog import CatalogResource
from composition_profile import BrokerIdentity,CompositionFailure,KINDS,PolicyPin,SCOPE,UnavailableCompositionRuntime,prepare_composition
from precheck import FixtureExecutionDisabled
from protocol import Principal,SOCKET_UIDS
from test_audit_catalog import context
from test_native_metadata import plan
from test_run_lifecycle import descriptor


class CompositionTests(unittest.TestCase):
    def inputs(self,plane='ci'):
        run=descriptor(plane=plane);native=plan()
        if plane=='local':native=replace(native,plane=plane,launches=tuple(replace(x,expected=replace(x.expected,plane=plane)) for x in native.launches))
        catalog=context(plane)
        extras=[CatalogResource(f'{30:032x}','broker',1100)]
        extras += [CatalogResource(f'{i:032x}','harness',uid) for i,uid in enumerate(SOCKET_UIDS.values(),31)]
        catalog=replace(catalog,resources=catalog.resources+tuple(extras))
        broker=BrokerIdentity(4100,41,1100,1100,'b'*64,'c'*64)
        principals=tuple(Principal(name,4000+uid,uid,uid,42,'b'*64) for name,uid in SOCKET_UIDS.items())
        policies=tuple(PolicyPin(name,kind,'d'*64 if name in {'tls.issuer','db.initdb','tls.server'} else 'e'*64) for name,kind in KINDS.items())
        return {'run':run,'native':native,'catalog':catalog,'broker':broker,'principals':principals,'policies':policies}

    def test_exact_join_both_planes_produces_public_fingerprint_not_authority(self):
        for plane in ['local','ci']:
            inputs=self.inputs(plane);result=prepare_composition(**inputs);data=json.loads(result.metadata)
            self.assertEqual(SCOPE,result.scope);self.assertEqual(SCOPE,data['scope'])
            self.assertEqual(plane,data['run']['plane']);self.assertEqual(14,len(data['catalog']['resources']))
            self.assertEqual('NOT_GRANTED',data['qualification_state'])
            self.assertEqual('UNAVAILABLE_NOT_CREATED',data['runtime_state'])
            self.assertEqual(hashlib.sha256(result.metadata).hexdigest(),result.metadata_sha256)
            self.assertLessEqual(len(result.metadata),65536)
            with self.assertRaises(FixtureExecutionDisabled):UnavailableCompositionRuntime().create(result)

    def test_inventory_order_does_not_change_semantic_metadata_identity(self):
        i=self.inputs();expected=prepare_composition(**i)
        i['run']=replace(i['run'],launches=tuple(reversed(i['run'].launches)))
        i['native']=replace(i['native'],launches=tuple(reversed(i['native'].launches)),resources=tuple(reversed(i['native'].resources)))
        i['catalog']=replace(i['catalog'],launches=tuple(reversed(i['catalog'].launches)),resources=tuple(reversed(i['catalog'].resources)))
        i['principals']=tuple(reversed(i['principals']));i['policies']=tuple(reversed(i['policies']))
        self.assertEqual(expected,prepare_composition(**i))

    def test_individually_valid_run_plane_id_and_expiry_mismatches_are_rejected(self):
        for changes in [dict(plane='local'),dict(run_id='f'*32),dict(started_unix_ms=1_000_001,expires_at_unix_ms=2_800_001)]:
            i=self.inputs();i['run']=replace(i['run'],**changes);i['run'].validate()
            with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_individually_valid_monotonic_window_mismatch_is_rejected(self):
        i=self.inputs();i['run']=replace(i['run'],started_monotonic=101.0,deadline_monotonic=1901.0);i['run'].validate()
        with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_broker_launcher_pid_start_uid_and_public_pins_match_all_components(self):
        for change in [dict(pid=4101),dict(start_ticks=42),dict(uid=1101),dict(gid=1101),dict(executable_sha256='f'*64),dict(public_arguments_sha256='f'*64)]:
            i=self.inputs();i['broker']=replace(i['broker'],**change)
            with self.assertRaises(CompositionFailure):prepare_composition(**i)
        for component in ['native','catalog']:
            i=self.inputs();i[component]=replace(i[component],launcher_pid=4200);i[component].validate()
            with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_native_executable_and_arguments_cannot_disagree_with_run_declaration(self):
        for consumer in ['tls.issuer','db.initdb','tls.server']:
            for field in ['executable_sha256','public_arguments_sha256']:
                i=self.inputs();i['run']=replace(i['run'],launches=tuple(replace(x,**{field:'f'*64}) if x.consumer==consumer else x for x in i['run'].launches))
                i['run'].validate()
                with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_each_channel_principal_must_match_its_declared_executable_and_fixed_ids(self):
        for index in range(4):
            for changes in [dict(executable_sha256='f'*64),dict(pid=4100),dict(gid=0),dict(uid=True),dict(start_ticks=0)]:
                i=self.inputs();i['principals']=tuple(replace(x,**changes) if n==index else x for n,x in enumerate(i['principals']))
                with self.assertRaises(CompositionFailure):prepare_composition(**i)
        i=self.inputs();i['principals']=(i['principals'][0],)*4
        with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_native_policy_hash_and_profile_kind_cannot_be_swapped_with_client_policy(self):
        for consumer in ['tls.issuer','db.initdb','tls.server']:
            for changes in [dict(public_policy_sha256='f'*64),dict(profile_kind='BROKER_AWARE_CLIENT')]:
                i=self.inputs();i['policies']=tuple(replace(x,**changes) if x.consumer==consumer else x for x in i['policies'])
                with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_all_eight_policy_identities_are_required_and_unique(self):
        for index in range(8):
            i=self.inputs();i['policies']=i['policies'][:index]+i['policies'][index+1:]
            with self.assertRaises(CompositionFailure):prepare_composition(**i)
        i=self.inputs();i['policies']=(i['policies'][0],)*8
        with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_same_uid_initdb_server_resources_cannot_be_relabelled_across_components(self):
        for field in ['lease_resource_id','family_resource_id']:
            i=self.inputs();catalog=i['catalog'];a=next(x for x in catalog.launches if x.consumer=='db.initdb');b=next(x for x in catalog.launches if x.consumer=='tls.server')
            i['catalog']=replace(catalog,launches=tuple(replace(x,**{field:getattr(b,field)}) if x is a else replace(x,**{field:getattr(a,field)}) if x is b else x for x in catalog.launches))
            i['catalog'].validate()  # Both own UID1102, so the standalone catalog permits this shape.
            with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_catalog_launch_ids_must_match_exact_native_launch_records(self):
        i=self.inputs();c=i['catalog'];i['catalog']=replace(c,launches=(replace(c.launches[0],launch_id='f'*32),)+c.launches[1:]);i['catalog'].validate()
        with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_broker_and_all_four_harness_resource_ids_cannot_be_omitted(self):
        for owner in [1100,1103,1104,1105,1106]:
            i=self.inputs();c=i['catalog'];i['catalog']=replace(c,resources=tuple(x for x in c.resources if not (x.kind in {'broker','harness'} and x.owner_uid==owner)))
            i['catalog'].validate()
            with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_extra_resource_set_rejects_wrong_owner_and_unsupported_namespace_extension(self):
        for change in ['owner','extra']:
            i=self.inputs();c=i['catalog']
            resources=tuple(replace(x,owner_uid=1101) if x.kind=='harness' and x.owner_uid==1103 else x for x in c.resources) if change=='owner' else c.resources+(CatalogResource('f'*32,'namespace',1100),)
            i['catalog']=replace(c,resources=resources);i['catalog'].validate()
            with self.assertRaises(CompositionFailure):prepare_composition(**i)

    def test_exact_builtin_types_precede_broker_policy_and_principal_comparisons(self):
        class Foreign(str):
            calls=0
            def __eq__(self,other):Foreign.calls+=1;return True
            def __ne__(self,other):Foreign.calls+=1;return False
            __hash__=str.__hash__
        for component,field in [('broker','pid'),('broker','executable_sha256'),('policy','consumer'),('policy','profile_kind'),
                                ('policy','public_policy_sha256'),('principal','consumer'),('principal','uid')]:
            i=self.inputs();Foreign.calls=0
            if component=='broker':i['broker']=replace(i['broker'],**{field:Foreign('INERT-FOREIGN')})
            else:
                name='policies' if component=='policy' else 'principals';i[name]=(replace(i[name][0],**{field:Foreign('INERT-FOREIGN')}),)+i[name][1:]
            with self.assertRaisesRegex(CompositionFailure,'^COMPOSITION_METADATA_INVALID$'):prepare_composition(**i)
            self.assertEqual(0,Foreign.calls)

    def test_public_pin_change_changes_fingerprint_without_granting_authority(self):
        i=self.inputs();original=prepare_composition(**i)
        i['policies']=tuple(replace(x,public_policy_sha256='f'*64) if x.consumer=='broker' else x for x in i['policies'])
        changed=prepare_composition(**i)
        self.assertNotEqual(original.metadata_sha256,changed.metadata_sha256)
        self.assertEqual('NOT_GRANTED',json.loads(changed.metadata)['qualification_state'])

    def test_profile_preparation_leaves_every_source_component_unchanged(self):
        i=self.inputs();before=json.dumps({key:asdict(value) if key in {'run','native','catalog','broker'} else [asdict(x) for x in value] for key,value in i.items()},sort_keys=True)
        prepare_composition(**i)
        after=json.dumps({key:asdict(value) if key in {'run','native','catalog','broker'} else [asdict(x) for x in value] for key,value in i.items()},sort_keys=True)
        self.assertEqual(before,after)

    def test_oversized_public_metadata_is_rejected_before_fingerprint_publication(self):
        i=self.inputs();n=i['native'];large_root='/'+'x'*70000
        resources=tuple(replace(r,path=large_root+r.path[len(n.approved_root):]) if r.path is not None else r for r in n.resources)
        by_id={r.resource_id:r for r in resources}
        i['native']=replace(n,approved_root=large_root,resources=resources,
                            launches=tuple(replace(x,lease=by_id[x.lease.resource_id],family=by_id[x.family.resource_id]) for x in n.launches))
        i['native'].validate()  # Lexical metadata is valid; it is not a real usable host path.
        with self.assertRaisesRegex(CompositionFailure,'^COMPOSITION_METADATA_INVALID$'):prepare_composition(**i)


if __name__=='__main__':unittest.main(verbosity=2)
