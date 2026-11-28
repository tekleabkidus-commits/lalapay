"""Pure catalog discrepancy tests. Public synthetic identities; no storage or operations."""
import ast
import copy
import hashlib
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import catalog_reconciliation as c


def ident(n):return f'{n:032x}'


def original_time():
    return {'clock_epoch_id':ident(30),'started_monotonic_ns':100_000_000_000,'deadline_monotonic_ns':1_900_000_000_000,
            'started_unix_ms':1_000_000,'expires_at_unix_ms':2_800_000}


def sample(plane='ci'):
    return {'version':1,'catalog_id':ident(1),'plane':plane,'contract_sha256':c.CONTRACT_SHA256,'owner_sha256':c.OWNER_SHA256,
        'catalog_state':'DECLARED','members':[{'registry_id':ident(2),'run_id':ident(3),'journal_id':ident(4),
            'creation_state':'FILE_REPORTED','declared_sequence':5,'declared_tip_sha256':'a'*64,'declared_file_sha256':'b'*64}],
        'retained_runs':[{'run_id':ident(3),'original_time':original_time()}],
        'supplied_journals':[{'registry_id':ident(2),'journal_id':ident(4),'run_id':ident(3),'status':'VALID_PREFIX',
            'sequence':5,'tip_sha256':'a'*64,'public_file_sha256':'b'*64,'original_time':original_time()}],
        'tips':[{'registry_id':ident(2),'declared_tip_id':ident(5),'declared_sequence':5,'declared_sha256':'a'*64,
            'supplied_tip_id':ident(5),'supplied_sequence':5,'supplied_sha256':'a'*64,'independence':'INDEPENDENT_REPORTED','source_report_id':ident(6)}],
        'clock':{'epoch_id':ident(30),'monotonic_ns':200_000_000_000,'status':'SUPPLIED'},
        'recovery':{'original_writer_state':'REPORTED_AVAILABLE','proposed_writer_id':ident(7),'authority_evidence_id':ident(8),
            'authority_status':'SUPPLIED_UNVERIFIED','audit_report_id':ident(9)},'steps':list(c.STEPS)}


def codes(result):return {x.code for x in result.discrepancies}


class CatalogTests(unittest.TestCase):
    def assess(self,p):
        result=c.assess_catalog(p)
        self.assertEqual(p,json.loads(result.metadata_json)); self.assertEqual(hashlib.sha256(result.metadata_json).hexdigest(),result.metadata_sha256)
        self.assertEqual('CLEANUP_PENDING',result.status); self.assertEqual('NONE',result.effect_authority)
        self.assertEqual('NONE',result.admission_authority); self.assertEqual('NOT_PROVEN',result.tail_completeness)
        self.assertEqual(c.OPEN_REQUIREMENTS,result.open_requirements)
        return result

    def test_complete_looking_both_planes_are_faithful_and_still_unverified(self):
        for plane in ('local','ci'):
            result=self.assess(sample(plane))
            self.assertEqual({'MATCHING_TIP_UNVERIFIED','RECOVERY_WRITER_AUTHORITY_UNVERIFIED'},codes(result))
            self.assertEqual('SUPPLIED_NOT_OPENED_OR_VERIFIED',result.reference_status)
            self.assertEqual('NOT_ADOPTED',result.source_adoption)

    def test_determinism_dictionary_order_and_immutable_owned_result(self):
        p=sample(); original=copy.deepcopy(p); first=self.assess(p)
        def reverse(v):
            if type(v) is dict:return {k:reverse(v[k]) for k in reversed(v)}
            if type(v) is list:return [reverse(x) for x in v]
            return v
        self.assertEqual(first,self.assess(reverse(p))); self.assertEqual(first,self.assess(p))
        p['retained_runs'][0]['original_time']['deadline_monotonic_ns']=999
        self.assertEqual(original,json.loads(first.metadata_json))
        with self.assertRaises(Exception):first.status='DESTROYED'

    def test_complete_suffix_loss_valid_prefix_is_reported_without_repair(self):
        p=sample(); p['supplied_journals'][0].update(sequence=4,tip_sha256='c'*64,public_file_sha256='d'*64)
        result=self.assess(p)
        self.assertTrue({'SUPPLIED_PREFIX_BEHIND_DECLARATION','JOURNAL_TIP_CONFLICT','JOURNAL_FILE_HASH_CONFLICT','TIP_JOURNAL_REPORT_CONFLICT'}<=codes(result))
        self.assertEqual('VALID_PREFIX',json.loads(result.metadata_json)['supplied_journals'][0]['status'])

    def test_matching_truncated_declarations_cannot_establish_tail_completeness(self):
        p=sample();p['members'][0].update(declared_sequence=4,declared_tip_sha256='c'*64,declared_file_sha256='d'*64)
        p['supplied_journals'][0].update(sequence=4,tip_sha256='c'*64,public_file_sha256='d'*64)
        p['tips'][0].update(declared_sequence=4,declared_sha256='c'*64,supplied_sequence=4,supplied_sha256='c'*64)
        result=self.assess(p); self.assertIn('MATCHING_TIP_UNVERIFIED',codes(result))
        self.assertNotIn('SUPPLIED_PREFIX_BEHIND_DECLARATION',codes(result))
        self.assertIn('INDEPENDENT_TRUSTED_TIP_AND_CRASH_TRANSACTION',result.open_requirements)

    def test_duplicate_members_and_conflicts_keep_every_original_row(self):
        p=sample();p['members']*=2
        result=self.assess(p);self.assertIn('DUPLICATE_REGISTRY_MEMBERSHIP',codes(result));self.assertNotIn('CONFLICTING_REGISTRY_MEMBERSHIP',codes(result))
        p=copy.deepcopy(p);p['members'][1]=dict(p['members'][1],journal_id=ident(99))
        result=self.assess(p);self.assertIn('CONFLICTING_REGISTRY_MEMBERSHIP',codes(result));self.assertIn('AMBIGUOUS_MEMBERSHIP_BINDING',codes(result))
        issue=next(x for x in result.discrepancies if x.code=='CONFLICTING_REGISTRY_MEMBERSHIP')
        self.assertEqual(('members[0]','members[1]'),issue.locations)

    def test_cross_registry_run_and_journal_reuse_is_not_hidden_by_new_catalog_id(self):
        p=sample();p['catalog_id']=ident(100);p['members'].append(dict(p['members'][0],registry_id=ident(20)))
        result=self.assess(p)
        self.assertIn('RUN_REUSED_ACROSS_REGISTRIES',codes(result));self.assertIn('JOURNAL_ID_REUSED_ACROSS_REGISTRIES',codes(result))

    def test_retained_history_duplicate_conflict_unbound_and_unretained_runs(self):
        p=sample();p['retained_runs'].append(copy.deepcopy(p['retained_runs'][0]))
        result=self.assess(p);self.assertIn('DUPLICATE_RETAINED_RUN',codes(result));self.assertIn('JOURNAL_ORIGINAL_RUN_AMBIGUOUS_OR_MISSING',codes(result))
        p['retained_runs'][1]['original_time']['deadline_monotonic_ns']+=1
        self.assertIn('CONFLICTING_RETAINED_RUN',codes(self.assess(p)))
        p=sample();p['retained_runs'][0]['run_id']=ident(99)
        result=self.assess(p);self.assertTrue({'RUN_NOT_RETAINED','RETAINED_RUN_WITHOUT_MEMBER'}<=codes(result))

    def test_extra_missing_duplicate_and_conflicting_reports_are_lossless(self):
        for key,prefix in [('supplied_journals','JOURNAL'),('tips','TIP')]:
            p=sample();p[key]=[]
            self.assertIn(prefix+'_REPORT_MISSING',codes(self.assess(p)))
            p=sample();p[key].append(dict(p[key][0],registry_id=ident(99)))
            self.assertIn('EXTRA_'+prefix+'_REPORT',codes(self.assess(p)))
            p=sample();p[key].append(copy.deepcopy(p[key][0]))
            self.assertIn('DUPLICATE_'+prefix+'_REPORT',codes(self.assess(p)))
            p[key][1]['sequence' if key=='supplied_journals' else 'supplied_sequence']=6
            self.assertIn('CONFLICTING_'+prefix+'_REPORT',codes(self.assess(p)))

    def test_catalog_and_file_partial_creation_never_drops_intent(self):
        for catalog in ('CREATION_UNCERTAIN','MISSING','UNREADABLE'):
            for creation in ('INTENT_ONLY','UNCERTAIN'):
                p=sample();p['catalog_state']=catalog;p['members'][0]['creation_state']=creation
                p['supplied_journals']=[]
                result=self.assess(p);self.assertTrue({'CATALOG_'+catalog,'MEMBER_'+creation,'JOURNAL_REPORT_MISSING'}<=codes(result))
        p=sample();p['members']=[];p['supplied_journals']=[];p['tips']=[]
        result=self.assess(p);self.assertIn('NO_DECLARED_MEMBERS',codes(result));self.assertIn('RETAINED_RUN_WITHOUT_MEMBER',codes(result))

    def test_all_unavailable_damaged_empty_conflicting_member_states_stay_explicit(self):
        for status in ('NOT_OBSERVED','MISSING','EMPTY','DAMAGED','CONFLICTING','UNREADABLE','CREATION_UNCERTAIN'):
            p=sample();p['supplied_journals'][0]['status']=status
            result=self.assess(p);self.assertIn('JOURNAL_'+status,codes(result))
            if status in ('NOT_OBSERVED','MISSING','UNREADABLE'):self.assertIn('JOURNAL_STATUS_METADATA_CONFLICT',codes(result))
        p=sample();p['supplied_journals'][0]={k:(ident(2) if k=='registry_id' else 'MISSING' if k=='status' else None) for k in p['supplied_journals'][0]}
        result=self.assess(p);self.assertIn('JOURNAL_MISSING',codes(result));self.assertNotIn('JOURNAL_STATUS_METADATA_CONFLICT',codes(result))

    def test_journal_binding_ahead_missing_hash_and_original_time_discrepancies(self):
        changes=[('journal_id',ident(99),'JOURNAL_JOURNAL_ID_CONFLICT'),('run_id',ident(99),'JOURNAL_RUN_ID_CONFLICT'),
            ('sequence',6,'SUPPLIED_PREFIX_AHEAD_OF_DECLARATION'),('sequence',None,'JOURNAL_SEQUENCE_MISSING'),
            ('tip_sha256',None,'JOURNAL_TIP_MISSING'),('public_file_sha256',None,'JOURNAL_FILE_HASH_MISSING'),
            ('original_time',None,'JOURNAL_ORIGINAL_TIME_CONFLICT')]
        for field,value,code in changes:
            p=sample();p['supplied_journals'][0][field]=value;self.assertIn(code,codes(self.assess(p)))

    def test_missing_declared_identity_and_untrusted_matching_tips_are_not_verified(self):
        for independence in ('UNKNOWN','SAME_STORE_REPORTED','INDEPENDENT_REPORTED'):
            p=sample();p['tips'][0]['independence']=independence
            result=self.assess(p);self.assertIn('MATCHING_TIP_UNVERIFIED',codes(result))
            if independence!='INDEPENDENT_REPORTED':self.assertIn('TIP_INDEPENDENCE_'+independence,codes(result))
        p=sample();p['members'][0].update(declared_sequence=None,declared_tip_sha256=None,declared_file_sha256=None)
        result=self.assess(p);self.assertTrue({'DECLARED_TIP_MISSING','DECLARED_FILE_HASH_MISSING','TIP_MEMBER_DECLARATION_CONFLICT'}<=codes(result))

    def test_tip_identity_sequence_hash_missing_and_mismatch_are_separate_from_journal(self):
        for field in ('supplied_tip_id','supplied_sequence','supplied_sha256'):
            p=sample();p['tips'][0][field]=None
            result=self.assess(p);self.assertIn('TIP_DECLARATION_OR_REPORT_INCOMPLETE',codes(result));self.assertNotIn('MATCHING_TIP_UNVERIFIED',codes(result))
            p=sample();p['tips'][0][field]=6 if field=='supplied_sequence' else 'f'*(32 if field.endswith('_id') else 64)
            self.assertIn('TIP_DECLARATION_REPORT_CONFLICT',codes(self.assess(p)))
        p=sample();p['tips'][0]['source_report_id']=None
        self.assertIn('TIP_SOURCE_REPORT_MISSING',codes(self.assess(p)))

    def test_clock_epoch_loss_missing_original_and_renewed_deadline_stay_pending(self):
        for status,epoch in [('EPOCH_LOST',None),('UNAVAILABLE',None),('SUPPLIED',ident(99))]:
            p=sample();p['clock'].update(status=status,epoch_id=epoch)
            result=self.assess(p)
            self.assertIn('ORIGINAL_CLOCK_EPOCH_UNRESOLVED' if status=='SUPPLIED' else 'CURRENT_CLOCK_UNAVAILABLE_OR_EPOCH_LOST',codes(result))
        for field in c.TIME_KEYS:
            p=sample();p['retained_runs'][0]['original_time'][field]=None
            self.assertIn('ORIGINAL_TIME_INCOMPLETE',codes(self.assess(p)))
        p=sample();p['retained_runs'][0]['original_time']['deadline_monotonic_ns']+=1
        result=self.assess(p);self.assertTrue({'ORIGINAL_TIME_BOUND_CONFLICT','JOURNAL_ORIGINAL_TIME_CONFLICT'}<=codes(result))

    def test_deadline_exact_boundary_predating_start_and_wall_mismatch(self):
        for now,code in [(1_900_000_000_000,'ORIGINAL_DEADLINE_REACHED_REPORTED'),(99_999_999_999,'CLOCK_PREDATES_ORIGINAL_START')]:
            p=sample();p['clock']['monotonic_ns']=now;self.assertIn(code,codes(self.assess(p)))
        p=sample();p['retained_runs'][0]['original_time']['expires_at_unix_ms']-=100
        self.assertIn('ORIGINAL_TIME_BOUND_CONFLICT',codes(self.assess(p)))

    def test_failed_exited_or_missing_writer_never_invents_recovery_authority(self):
        for state in ('FAILED','EXITED','UNKNOWN'):
            p=sample();p['recovery']['original_writer_state']=state
            result=self.assess(p);self.assertIn('ORIGINAL_WRITER_'+state,codes(result));self.assertIn('RECOVERY_WRITER_AUTHORITY_UNVERIFIED',codes(result))
        p=sample();p['recovery'].update(proposed_writer_id=None,authority_evidence_id=None,authority_status='MISSING',audit_report_id=None)
        result=self.assess(p);self.assertTrue({'RECOVERY_WRITER_AUTHORITY_MISSING','RECOVERY_AUDIT_REPORT_MISSING'}<=codes(result))

    def test_order_missing_duplicate_and_every_required_edge(self):
        for step in c.STEPS:
            p=sample();p['steps'].remove(step);self.assertIn('STEP_MISSING_'+step,codes(self.assess(p)))
            p=sample();p['steps'].append(step);self.assertIn('STEP_DUPLICATED_'+step,codes(self.assess(p)))
        for first,second in c.EDGES:
            p=sample();a,b=p['steps'].index(first),p['steps'].index(second);p['steps'][a],p['steps'][b]=p['steps'][b],p['steps'][a]
            self.assertIn('STEP_ORDER_CONFLICT',codes(self.assess(p)))
        p=sample();p['steps']=[c.STEPS[i] for i in (0,1,5,6,2,3,4,7)]
        self.assertNotIn('STEP_ORDER_CONFLICT',codes(self.assess(p)))

    def test_forbidden_actions_authority_flags_wrong_source_and_versions_reject(self):
        for action in ('DELETE','DESTROYED','ADMIT_NEW_RUN','RESUME_ROOT','RENEW','REPLACE_AUDIT_WRITER'):
            p=sample();p['steps'].append(action)
            with self.assertRaisesRegex(c.CatalogValidationFailure,'^CATALOG_PUBLIC_SCHEMA_INVALID$'):c.assess_catalog(p)
        for field,value in [('contract_sha256','f'*64),('owner_sha256','e'*64),('version',0),('version',True),('plane','production')]:
            p=sample();p[field]=value
            with self.assertRaises(c.CatalogValidationFailure):c.assess_catalog(p)
        p=sample();p['admission_authority']='APPROVED'
        with self.assertRaises(c.CatalogValidationFailure):c.assess_catalog(p)
        with self.assertRaises(c.CatalogExecutionUnavailable):c.execute_catalog_recovery(self.assess(sample()))

    def test_exact_key_types_checked_at_every_dictionary_boundary_before_equality(self):
        class ForeignKey(str):
            def __new__(cls,expected):
                value=super().__new__(cls,'FOREIGN-'+expected);value.expected=expected;value.calls=0;return value
            def __hash__(self):return hash(self.expected)
            def __eq__(self,other):self.calls+=1;return other==self.expected
            def __ne__(self,other):return not self.__eq__(other)
        def dictionaries(value,path=()):
            if type(value) is dict:
                yield path,value
                for key,item in value.items():yield from dictionaries(item,path+(key,))
            elif type(value) is list:
                for i,item in enumerate(value):yield from dictionaries(item,path+(i,))
        cases=0
        for path,node in dictionaries(sample()):
            for field in node:
                p=sample();parent=p
                for part in path:parent=parent[part]
                key=ForeignKey(field);value=parent.pop(field);parent[key]=value;key.calls=0
                with self.assertRaises(c.CatalogValidationFailure):c.assess_catalog(p)
                self.assertEqual(0,key.calls);cases+=1
        self.assertGreater(cases,50)

    def test_sparse_colliding_foreign_keys_reject_before_dictionary_copy_equality(self):
        class Key(str):
            def __new__(cls,collision):
                obj=super().__new__(cls,'FOREIGN-SPARSE-KEY');obj.collision=collision;obj.calls=0;return obj
            def __hash__(self):return hash(self.collision)
            def __eq__(self,other):self.calls+=1;return False
            def __ne__(self,other):self.calls+=1;return True
        def dictionaries(value,path=()):
            if type(value) is dict:
                yield path,value
                for key,item in value.items():yield from dictionaries(item,path+(key,))
            elif type(value) is list:
                for i,item in enumerate(value):yield from dictionaries(item,path+(i,))
        cases=0
        for path,source in dictionaries(sample()):
            for deleted in (0,16,64,256):
                with self.subTest(path=path,deleted=deleted):
                    cases+=1
                    p=sample();node=p
                    for part in path:node=node[part]
                    fields=list(source);value=node.pop(fields[0]);key=Key(fields[-1]);replacement={key:value,**node}
                    for i in range(deleted):replacement['DELETED-'+str(i)]=None
                    for i in range(deleted):del replacement['DELETED-'+str(i)]
                    if path:
                        parent=p
                        for part in path[:-1]:parent=parent[part]
                        parent[path[-1]]=replacement
                    else:p=replacement
                    key.calls=0
                    with self.assertRaisesRegex(c.CatalogValidationFailure,'^CATALOG_PUBLIC_SCHEMA_INVALID$'):c.assess_catalog(p)
                    self.assertEqual(0,key.calls)
        self.assertEqual(36,cases)

    def test_sparse_builtin_key_controls_remain_faithful_at_every_boundary(self):
        def dictionaries(value):
            if type(value) is dict:
                yield value
                for item in list(value.values()):yield from dictionaries(item)
            elif type(value) is list:
                for item in value:yield from dictionaries(item)
        for deleted in (0,16,64,256):
            p=sample();original=copy.deepcopy(p);nodes=list(dictionaries(p))
            self.assertEqual(9,len(nodes))
            for node in nodes:
                for i in range(deleted):node['DELETED-'+str(i)]=None
                for i in range(deleted):del node['DELETED-'+str(i)]
            result=self.assess(p);self.assertEqual(original,json.loads(result.metadata_json))

    def test_foreign_values_collections_bool_and_unknown_nested_keys_fail_without_hooks(self):
        class Foreign:
            def __eq__(self,other):raise AssertionError('foreign equality')
            def __deepcopy__(self,memo):raise AssertionError('foreign deepcopy')
        for path in [('catalog_id',),('members',),('members',0),('members',0,'run_id'),('clock','monotonic_ns'),
                     ('retained_runs',0,'original_time'),('supplied_journals',0,'status'),('tips',0,'supplied_sequence'),('recovery','authority_status'),('steps',0)]:
            p=sample();parent=p
            for part in path[:-1]:parent=parent[part]
            parent[path[-1]]=Foreign()
            with self.assertRaises(c.CatalogValidationFailure):c.assess_catalog(p)
        p=sample();p['members'][0]['declared_sequence']=True
        with self.assertRaises(c.CatalogValidationFailure):c.assess_catalog(p)
        p=sample();p['clock']['extra']='UNTRUSTED-NOT-FOR-OUTPUT'
        with self.assertRaisesRegex(c.CatalogValidationFailure,'^CATALOG_PUBLIC_SCHEMA_INVALID$'):c.assess_catalog(p)

    def test_dictionary_and_list_subclasses_are_rejected_without_copy_callbacks(self):
        class ForeignDict(dict):
            def copy(self):raise AssertionError('foreign copy')
        class ForeignList(list):
            def copy(self):raise AssertionError('foreign copy')
        for p in (ForeignDict(sample()),dict(sample(),members=ForeignList(sample()['members'])),
                  dict(sample(),clock=ForeignDict(sample()['clock'])),dict(sample(),steps=tuple(c.STEPS))):
            with self.assertRaisesRegex(c.CatalogValidationFailure,'^CATALOG_PUBLIC_SCHEMA_INVALID$'):c.assess_catalog(p)

    def test_collection_and_scalar_bounds_accept_exact_limit_then_reject_excess(self):
        for name,maximum in [('members',64),('retained_runs',128),('supplied_journals',128),('tips',128),('steps',16)]:
            p=sample();p[name]=[copy.deepcopy(p[name][0]) for _ in range(maximum)]
            self.assess(p);p[name].append(copy.deepcopy(p[name][0]))
            with self.assertRaises(c.CatalogValidationFailure):c.assess_catalog(p)
        for value in (-1,4097,2**100):
            p=sample();p['tips'][0]['supplied_sequence']=value
            with self.assertRaises(c.CatalogValidationFailure):c.assess_catalog(p)
        p=sample();p['tips'][0]['supplied_sequence']=4096;self.assess(p)

    def test_reordered_rows_keep_their_identity_positions_and_no_input_is_mutated(self):
        p=sample();p['supplied_journals'].insert(0,dict(p['supplied_journals'][0],registry_id=ident(99)))
        before=copy.deepcopy(p);result=self.assess(p);self.assertEqual(before,p)
        issue=next(x for x in result.discrepancies if x.code=='EXTRA_JOURNAL_REPORT')
        self.assertEqual(('supplied_journals[0]',),issue.locations)
        self.assertEqual(tuple(sorted((x.code,x.locations) for x in result.discrepancies)),tuple((x.code,x.locations) for x in result.discrepancies))

    def test_no_supplied_reference_is_opened_and_no_pending_registry_module_import(self):
        tree=ast.parse(Path(c.__file__).read_text(encoding='utf-8'))
        modules={node.module for node in ast.walk(tree) if isinstance(node,ast.ImportFrom)}
        modules|={alias.name for node in ast.walk(tree) if isinstance(node,ast.Import) for alias in node.names}
        self.assertEqual({'dataclasses','hashlib','json'},modules)
        with patch('builtins.open',side_effect=AssertionError('No reference reads')):self.assess(sample())


if __name__=='__main__':unittest.main(verbosity=2)
