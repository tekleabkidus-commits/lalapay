"""Pure decoder tests with exact accepted producer bytes; independent expectations outside handlers."""
import ast
import copy
import hashlib
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import retained_transaction as d
import transaction_coordinator as t
from test_transaction_coordinator import ident,run,intent,confirmation,Clock
from test_transaction_filesystem import Kernel


def empty_observations():return {'producer_acknowledgments':[],'coordinator_acknowledgments':[],'caller_returns':[],'file_observations':[]}
def payload(files):return {'version':1,'files':files,'observations':empty_observations(),'expectations':[],
    'clock':{'status':'UNAVAILABLE','clock_epoch_id':None,'monotonic_ns':None}}
def produced(plane='ci',count=2,reports=False):
    kernel=Kernel()
    with kernel.install():
        owner=t.TransactionCoordinator(ident(1),run(plane),storage=kernel.storage(),clock=Clock())
        receipts=[]
        for n in range(1,count+1):
            receipt=owner.register_intent(intent(n));owner.confirm_receipt(confirmation(receipt));receipts.append(receipt)
        value=payload(kernel.bytes())
        if reports:
            session=json.loads(owner._session.snapshot())
            value['observations']['producer_acknowledgments']=[{'report_id':ident(1000+i),'ack':event['value']} for i,event in
                enumerate(x for x in session['events'] if x['kind']=='ack.produced')]
            value['observations']['coordinator_acknowledgments']=[{'report_id':ident(2000+i*4+j),'ack':json.loads(raw)['reported_acknowledgments'][stream]}
                for i,raw in enumerate(owner.snapshot().attempts) for j,stream in enumerate(t.STREAMS)]
            value['observations']['caller_returns']=[{'report_id':ident(3000+i),'stage':'FINAL_CONFIRMATION_RETURN',
                'operation_id':receipt.operation_id,'sequence':receipt.sequence,'receipt_sha256':receipt.metadata_sha256,'outcome':'RECEIVED_REPORTED'}
                for i,receipt in enumerate(receipts)]
        owner.close()
    return value
def metadata(value):return json.loads(d.assess_retained(value).metadata_json)
def codes(meta):return {row['code'] for row in meta['discrepancies']}
def file_result(meta,name):return next(row for row in meta['files'] if row['file']==name)
def change_line(value,name,index,transform):
    lines=value['files'][name].splitlines(True);p=json.loads(lines[index]);transform(p);lines[index]=t._canonical(p)+b'\n';value['files'][name]=b''.join(lines)


class RetainedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.references={plane:produced(plane) for plane in ('local','ci')}
        cls.reported=produced(reports=True)
    def sample(self,plane='ci'):return copy.deepcopy(self.references[plane])
    def assert_pending(self,value):
        result=d.assess_retained(value);meta=json.loads(result.metadata_json)
        self.assertEqual('CLEANUP_PENDING',result.status);self.assertEqual(d.MISSING,result.missing_integrations)
        for key in ('effect_authority','admission_authority','cleanup_authority','recovery_authority'):self.assertEqual('NONE',getattr(result,key));self.assertEqual('NONE',meta[key])
        self.assertEqual('NOT_ADOPTED',result.source_adoption);self.assertIn('COHERENT_ROLLBACK',result.completeness)
        self.assertEqual(hashlib.sha256(result.metadata_json).hexdigest(),result.metadata_sha256)
        return meta

    def test_both_planes_exact_producer_bytes_are_consistent_without_delivery_or_trust(self):
        for plane in ('local','ci'):
            value=self.sample(plane);meta=self.assert_pending(value)
            self.assertEqual('STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES',meta['byte_structure'])
            self.assertEqual({'ORIGINAL_CLOCK_UNAVAILABLE'},codes(meta))
            for name,raw in value['files'].items():
                output=file_result(meta,name);self.assertEqual(hashlib.sha256(raw).hexdigest(),output['sha256'])
                self.assertEqual(len(raw),output['byte_count']);self.assertEqual(0,output['unconsumed_bytes'])
                for source,row in zip(raw.splitlines(True),output['records']):
                    self.assertEqual(json.loads(source),row['value']);self.assertEqual(hashlib.sha256(source).hexdigest(),row['sha256'])
                    self.assertEqual('STRUCTURALLY_VALID_RECORD',row['status'])
            for row in meta['fact_rows']:
                self.assertEqual([],row['producer_acknowledgment_report_indices']);self.assertEqual([],row['coordinator_acknowledgment_report_indices'])
                self.assertEqual([],row['caller_return_report_indices']);self.assertEqual('NEVER_INFERRED',row['delivery'])

    def test_completed_setup_with_no_operations_is_retained_not_authority(self):
        value=produced(count=0);meta=self.assert_pending(value)
        self.assertEqual('STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES',meta['byte_structure']);self.assertEqual([],meta['fact_rows'])
        for name in d.FILES[2:]:self.assertEqual(['EMPTY'],file_result(meta,name)['dispositions'])

    def test_missing_and_empty_are_distinct_and_never_observed_absence(self):
        for name in d.FILES:
            for raw,expected in ((None,'NOT_SUPPLIED'),(b'','EMPTY')):
                value=self.sample();value['files'][name]=raw;meta=self.assert_pending(value);out=file_result(meta,name)
                self.assertIn(expected,out['dispositions']);self.assertEqual(raw is not None,out['supplied'])
                self.assertEqual(None if raw is None else hashlib.sha256(b'').hexdigest(),out['sha256'])
                self.assertNotIn('OBSERVED_ABSENCE',json.dumps(meta))

    def test_pending_claim_binding_and_seen_cuts_keep_offsets_and_unconsumed_hashes(self):
        for name,index in [('pending.jsonl',0),('pending.jsonl',1),('seen-runs.jsonl',0)]:
            for length in (1,7,31):
                value=self.sample();lines=value['files'][name].splitlines(True);prefix=b''.join(lines[:index]);tail=lines[index][:length]
                value['files'][name]=prefix+tail;meta=self.assert_pending(value);out=file_result(meta,name)
                self.assertIn('PARTIAL_TRAILING_RECORD',out['dispositions']);self.assertEqual(len(prefix),out['unconsumed_offset'])
                self.assertEqual(length,out['unconsumed_bytes']);self.assertEqual(hashlib.sha256(tail).hexdigest(),out['unconsumed_sha256'])
        value=self.sample();value['files']['pending.jsonl']=value['files']['pending.jsonl'].splitlines(True)[0]
        meta=metadata(value);self.assertEqual('STRUCTURALLY_VALID_RECORD',meta['setup_components']['pending_claim']['status'])
        self.assertEqual('NOT_RETAINED_IN_SUPPLIED_BYTES',meta['setup_components']['pending_bindings']['status'])
        self.assertIn('SETUP_LINK_UNAVAILABLE_FOR_RETAINED_RECORDS',codes(meta))

    def test_every_valid_cross_stream_cut_and_partial_current_record_preserve_prior_operation(self):
        for complete in (0,1):
            for cut in range(5):
                value=self.sample()
                for i,stream in enumerate(d.STREAMS):
                    name=stream+'.jsonl';value['files'][name]=b''.join(value['files'][name].splitlines(True)[:complete+(i<cut)])
                meta=self.assert_pending(value);self.assertEqual('STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES',meta['byte_structure'])
            for cut in range(4):
                value=self.sample()
                for i,stream in enumerate(d.STREAMS):
                    name=stream+'.jsonl';lines=value['files'][name].splitlines(True)
                    value['files'][name]=b''.join(lines[:complete+(i<cut)])+(lines[complete][:7] if i==cut else b'')
                meta=self.assert_pending(value);out=file_result(meta,d.STREAMS[cut]+'.jsonl')
                self.assertIn('PARTIAL_TRAILING_RECORD',out['dispositions']);self.assertEqual(complete,len(out['records']))

    def test_malformed_duplicate_noncanonical_and_extra_setup_records_are_not_discarded(self):
        for name in d.FILES:
            for mode in ('duplicate','space','blank','unknown','non_ascii','malformed'):
                value=self.sample();lines=value['files'][name].splitlines(True);line=lines[0]
                if mode=='duplicate':line=line.replace(b'{',b'{"namespace_id":"'+ident(1).encode()+b'",',1)
                elif mode=='space':line=b' '+line
                elif mode=='blank':line=b'\n'
                elif mode=='unknown':p=json.loads(line);p['SENTINEL_PRIVATE_RAW_DIAGNOSTIC']='DO_NOT_ECHO';line=t._canonical(p)+b'\n'
                elif mode=='non_ascii':line=b'\xff\n'
                else:line=b'not-json\n'
                lines[0]=line;value['files'][name]=b''.join(lines);meta=self.assert_pending(value);out=file_result(meta,name)
                self.assertIn('MALFORMED_RECORDS',out['dispositions']);self.assertIsNone(out['records'][0]['value'])
                self.assertNotIn('DO_NOT_ECHO',json.dumps(meta));self.assertNotIn('SENTINEL_PRIVATE_RAW_DIAGNOSTIC',json.dumps(meta))
                self.assertEqual(len(lines),len(out['records']))
        value=self.sample();raw=value['files']['pending.jsonl'];value['files']['pending.jsonl']=raw+raw.splitlines(True)[0]
        out=file_result(metadata(value),'pending.jsonl');self.assertIn('RECORD_COUNT_BOUND',out['dispositions'])
        self.assertEqual(2,len(out['records']));self.assertEqual(len(raw),out['unconsumed_offset'])

    def test_original_run_namespace_owner_and_setup_identity_conflicts_remain_explicit(self):
        for name in d.FILES:
            for field in ('namespace_id','owner_token','original_run'):
                value=self.sample()
                def alter(p):
                    if field=='original_run':p[field]['run_id']=ident(900)
                    else:p[field]=ident(901)
                change_line(value,name,0,alter);meta=self.assert_pending(value)
                self.assertIn('ORIGINAL_BINDING_CONFLICT',codes(meta))
                self.assertEqual('INCOMPLETE_OR_CONFLICTING_SUPPLIED_BYTES',meta['byte_structure'])
        for field in ('pending_claim_sha256','seen_record_sha256'):
            value=self.sample();change_line(value,'pending.jsonl',1,lambda p:p.update({field:'f'*64}))
            self.assertTrue({'CLAIM_HASH_CONFLICT','SEEN_HASH_CONFLICT'} & codes(metadata(value)))
        value=self.sample();change_line(value,'pending.jsonl',1,lambda p:p['file_identities']['pending.jsonl'].update({'inode':999}))
        self.assertIn('PENDING_IDENTITY_CONFLICT',codes(metadata(value)))
        value=self.sample();change_line(value,'pending.jsonl',1,lambda p:p['file_identities'].update({'journal.jsonl':p['file_identities']['membership.jsonl']}))
        self.assertIn('ALIASED_FILE_IDENTITY_DECLARATIONS',codes(metadata(value)))

    def test_reordered_duplicate_missing_sequences_and_conflicting_payloads_preserve_rows(self):
        for name in d.FILES[2:]:
            for mode in ('reorder','duplicate','missing'):
                value=self.sample();lines=value['files'][name].splitlines(True)
                value['files'][name]=b''.join(reversed(lines)) if mode=='reorder' else lines[0]+lines[0] if mode=='duplicate' else lines[1]
                meta=self.assert_pending(value);self.assertIn('SEQUENCE_ORDER_OR_GAP',codes(meta))
                self.assertEqual(1 if mode=='missing' else 2,len(file_result(meta,name)['records']))
        for name,field in [('journal.jsonl','membership_record_sha256'),('expected_tip.jsonl','journal_record_sha256'),('receipt_ack.jsonl','tip_record_sha256')]:
            value=self.sample();change_line(value,name,0,lambda p:p['payload'].update({field:'f'*64}))
            self.assertIn('CROSS_STREAM_HASH_CONFLICT',codes(metadata(value)))
        value=self.sample();change_line(value,'membership.jsonl',1,lambda p:p.update({'operation_id':intent(1)['operation_id'],'resource_id':intent(1)['resource_id']}))
        self.assertIn('REUSED_OPERATION_ID',codes(metadata(value)));self.assertIn('REUSED_RESOURCE_ID',codes(metadata(value)))

    def test_full_record_loss_and_coherent_suffix_loss_never_lower_expectations_or_prove_completeness(self):
        value=self.sample();expectations=[]
        for i,name in enumerate(d.FILES):
            raw=value['files'][name];expectations.append({'report_id':ident(4000+i),'file':name,'record_count':len(raw.splitlines()),
                'tip_sha256':hashlib.sha256(raw.splitlines(True)[-1]).hexdigest(),'public_file_sha256':hashlib.sha256(raw).hexdigest(),
                'independence':'INDEPENDENT_REPORTED'})
        value['expectations']=expectations
        for name in d.FILES[2:]:value['files'][name]=value['files'][name].splitlines(True)[0]
        meta=self.assert_pending(value);self.assertEqual(expectations,meta['supplied_expectations'])
        self.assertIn('EXPECTED_RECORD_COUNT_DISAGREEMENT',codes(meta));self.assertIn('EXPECTED_TIP_DISAGREEMENT',codes(meta))
        self.assertEqual('STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES',meta['byte_structure'])
        value['expectations']=[];meta=self.assert_pending(value)
        self.assertEqual('STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES',meta['byte_structure']);self.assertIn('COHERENT_ROLLBACK',meta['completeness'])
        value['files']['journal.jsonl']=None
        meta=metadata(value);self.assertIn('RETAINED_CUT_UNDETERMINED_NOT_SUPPLIED',codes(meta))
        self.assertNotIn('INCONSISTENT_RETAINED_CROSS_STREAM_CUT',codes(meta))

    def test_acknowledgments_confirmation_bytes_and_return_reports_are_separate_unverified_facts(self):
        value=copy.deepcopy(self.reported);meta=self.assert_pending(value)
        self.assertEqual({'ORIGINAL_CLOCK_UNAVAILABLE'},codes(meta))
        self.assertEqual(value['observations'],meta['supplied_observations'])
        for row in meta['fact_rows']:
            self.assertEqual(4,len(row['producer_acknowledgment_report_indices']));self.assertEqual(4,len(row['coordinator_acknowledgment_report_indices']))
            self.assertEqual(1,len(row['retained_caller_confirmation_locations']));self.assertEqual(1,len(row['caller_return_report_indices']))
            self.assertEqual('NEVER_INFERRED',row['delivery'])
        value['observations']['coordinator_acknowledgments']=[];value['observations']['caller_returns']=[]
        meta=metadata(value)
        for row in meta['fact_rows']:self.assertEqual([],row['coordinator_acknowledgment_report_indices']);self.assertEqual([],row['caller_return_report_indices'])
        value=copy.deepcopy(self.reported);value['files']['receipt_ack.jsonl']=b''
        meta=metadata(value);self.assertIn('FINAL_RETURN_WITHOUT_RETAINED_CONFIRMATION',codes(meta));self.assertIn('ACK_RETAINED_RECORD_UNAVAILABLE',codes(meta))

    def test_conflicting_reports_duplicates_file_observations_and_receipt_hashes_preserve_all_input(self):
        value=copy.deepcopy(self.reported);row=copy.deepcopy(value['observations']['caller_returns'][0]);row['report_id']=ident(9999);row['outcome']='LOST_REPORTED'
        value['observations']['caller_returns'].append(row)
        ack=copy.deepcopy(value['observations']['producer_acknowledgments'][0]);ack['ack']['record_sha256']='f'*64
        value['observations']['producer_acknowledgments'].append(ack)
        value['observations']['file_observations']=[{'report_id':ident(9000),'file':'membership.jsonl','status':'MISSING_REPORTED',
            'identity':None,'public_file_sha256':'f'*64}]
        meta=metadata(value);self.assertEqual(value['observations'],meta['supplied_observations'])
        self.assertTrue({'CONFLICTING_SUPPLIED_REPORTS','CONFLICTING_REPORT_ID','ACK_RETAINED_RECORD_DISAGREEMENT',
            'MISSING_REPORT_WITH_SUPPLIED_BYTES','FILE_REPORT_HASH_DISAGREEMENT'}<=codes(meta))

    def test_original_clock_is_reported_not_executed_or_renewed(self):
        for epoch,now,expected in [(ident(3),200_000_000_000,None),(ident(4),200_000_000_000,'ORIGINAL_EPOCH_DISAGREEMENT'),
            (ident(3),run()['deadline_monotonic_ns'],'ORIGINAL_LIFETIME_NOT_CURRENT'),(ident(3),0,'ORIGINAL_LIFETIME_NOT_CURRENT')]:
            value=self.sample();value['clock']={'status':'SUPPLIED','clock_epoch_id':epoch,'monotonic_ns':now};meta=self.assert_pending(value)
            self.assertEqual(value['clock'],meta['supplied_clock'])
            if expected:self.assertIn(expected,codes(meta))
            else:self.assertNotIn('ORIGINAL_CLOCK_UNAVAILABLE',codes(meta))
            self.assertEqual(run(),file_result(meta,'pending.jsonl')['records'][0]['value']['original_run'])

    def test_foreign_sparse_input_keys_deny_before_copy_callbacks_or_byte_decoder(self):
        callbacks=[]
        class Key:
            def __hash__(self):callbacks.append('hash');return 1
            def __eq__(self,other):callbacks.append('eq');return self is other
        def poison(p):
            out={Key():None,Key():None}
            for i in range(64):out['deleted'+str(i)]=None
            for i in range(64):del out['deleted'+str(i)]
            for k,v in list(p.items())[2:]:out[k]=v
            callbacks.clear();return out
        paths=[(),('files',),('observations',),('clock',),('observations','producer_acknowledgments',0),
            ('observations','producer_acknowledgments',0,'ack'),('observations','caller_returns',0)]
        for path in paths:
            value=copy.deepcopy(self.reported)
            if not path:value=poison(value)
            else:
                parent=value
                for key in path[:-1]:parent=parent[key]
                parent[path[-1]]=poison(parent[path[-1]])
            decoded=[]
            with patch.object(d,'_decode',side_effect=lambda *args:decoded.append(args)):
                with self.assertRaises(d.RetainedInputInvalid):d.assess_retained(value)
            self.assertEqual([],callbacks);self.assertEqual([],decoded)

    def test_oversized_and_foreign_containers_reject_before_any_decoding(self):
        class Bytes(bytes):pass
        class Mapping(dict):pass
        for name in d.FILES:
            for raw in (b'X'*(d.LIMITS[name]*d.MAX_RECORD+1),Bytes(b'x'),bytearray(b'x')):
                value=self.sample();value['files'][name]=raw;decoded=[]
                with patch.object(d,'_decode',side_effect=lambda *a:decoded.append(a)):
                    with self.assertRaises(d.RetainedInputInvalid):d.assess_retained(value)
                self.assertEqual([],decoded)
        with self.assertRaises(d.RetainedInputInvalid):d.assess_retained(Mapping(self.sample()))
        value=self.sample();value['files']['membership.jsonl']=b'x'*(64*d.MAX_RECORD)
        out=file_result(metadata(value),'membership.jsonl');self.assertEqual([],out['records']);self.assertEqual(64*d.MAX_RECORD,out['unconsumed_bytes'])
        self.assertIn('OVERSIZED_RECORD',out['dispositions'])

    def test_valid_maximum_records_and_owned_output_after_caller_mutation(self):
        for plane in ('local','ci'):
            value=produced(plane,64,reports=True);result=d.assess_retained(value);meta=json.loads(result.metadata_json)
            self.assertEqual('STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES',meta['byte_structure'])
            self.assertEqual(259,sum(len(x['records']) for x in meta['files']));self.assertEqual(64,len(meta['fact_rows']))
            self.assertEqual(256,len(meta['supplied_observations']['producer_acknowledgments']))
            original=result.metadata_json;value['files'].clear();value['observations'].clear();value.clear()
            self.assertEqual(original,result.metadata_json)
            with self.assertRaises(AttributeError):result.status='DESTROYED'

    def test_pure_imports_no_open_and_executor_denial_on_valid_forged_or_absent_assessment(self):
        value=self.sample()
        with patch('builtins.open',side_effect=AssertionError('NO_REFERENCE_OPEN')),patch.object(Path,'open',side_effect=AssertionError('NO_PATH_OPEN')):
            result=d.assess_retained(value)
        tree=ast.parse(Path(d.__file__).read_text(encoding='utf-8'));imports=set()
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):imports.update(x.name for x in node.names)
            elif isinstance(node,ast.ImportFrom):imports.add(node.module)
        self.assertEqual({'dataclasses','hashlib','json'},imports)
        for assessment in (result,d.RetainedAssessment(b'{}','0'*64),None):
            with self.assertRaises(d.RetainedExecutionUnavailable):d.execute_retained_assessment(assessment)
        self.assertTrue(all(v.startswith('UNAVAILABLE_') for v in metadata(value)['compatibility'].values()))

    def test_all_supplied_report_maxima_and_sparse_builtin_maps_retain_every_row(self):
        value=produced(count=64,reports=True)
        extra=copy.deepcopy(value['observations']['caller_returns'])
        for i,row in enumerate(extra):row['report_id']=ident(5000+i);row['stage']='OFFERED_RECEIPT_RETURN'
        value['observations']['caller_returns']+=extra
        bindings=json.loads(value['files']['pending.jsonl'].splitlines()[1])['file_identities']
        for repeat in range(2):
            for i,name in enumerate(d.FILES):
                raw=value['files'][name];digest=hashlib.sha256(raw).hexdigest();rid=6000+repeat*6+i
                value['observations']['file_observations'].append({'report_id':ident(rid),'file':name,'status':'PRESENT_REPORTED',
                    'identity':bindings[name],'public_file_sha256':digest})
                value['expectations'].append({'report_id':ident(rid+100),'file':name,'record_count':len(raw.splitlines()),
                    'tip_sha256':hashlib.sha256(raw.splitlines(True)[-1]).hexdigest(),'public_file_sha256':digest,'independence':'INDEPENDENT_REPORTED'})
        value['clock']={'status':'SUPPLIED','clock_epoch_id':ident(3),'monotonic_ns':200_000_000_000}
        reference=metadata(value);self.assertEqual(set(),codes(reference))
        self.assertEqual((256,256,128,12),tuple(len(reference['supplied_observations'][k]) for k in empty_observations()))
        self.assertEqual(12,len(reference['supplied_expectations']))
        def sparse(obj):
            if type(obj) is dict:
                new={f'deleted{i}':0 for i in range(64)}
                for key in list(new):del new[key]
                for key,item in reversed(list(obj.items())):new[key]=sparse(item)
                return new
            if type(obj) is list:return [sparse(x) for x in obj]
            return obj
        self.assertEqual(reference,metadata(sparse(value)))
        for key in empty_observations():
            bad=copy.deepcopy(value);bad['observations'][key].append(copy.deepcopy(bad['observations'][key][0]))
            with self.assertRaises(d.RetainedInputInvalid):d.assess_retained(bad)
        bad=copy.deepcopy(value);bad['expectations'].append(bad['expectations'][0])
        with self.assertRaises(d.RetainedInputInvalid):d.assess_retained(bad)

    def test_expectation_file_identity_and_nested_foreign_key_boundaries_preflight(self):
        value=copy.deepcopy(self.reported);bindings=json.loads(value['files']['pending.jsonl'].splitlines()[1])['file_identities']
        value['observations']['file_observations']=[{'report_id':ident(7000),'file':'membership.jsonl','status':'PRESENT_REPORTED',
            'identity':bindings['membership.jsonl'],'public_file_sha256':hashlib.sha256(value['files']['membership.jsonl']).hexdigest()}]
        value['expectations']=[{'report_id':ident(7001),'file':'membership.jsonl','record_count':2,'tip_sha256':None,
            'public_file_sha256':None,'independence':'UNKNOWN'}]
        hooks=[]
        class Key(str):
            def __hash__(self):hooks.append('hash');return 1
            def __eq__(self,other):hooks.append('equal');return self is other
        for path in [('expectations',0),('observations','file_observations',0),('observations','file_observations',0,'identity')]:
            bad=copy.deepcopy(value);parent=bad
            for key in path[:-1]:parent=parent[key]
            old=parent[path[-1]];poison={Key('a'):None,Key('b'):None}
            for i in range(64):poison['deleted'+str(i)]=0
            for i in range(64):del poison['deleted'+str(i)]
            for key,item in list(old.items())[2:]:poison[key]=item
            parent[path[-1]]=poison;hooks.clear()
            with self.assertRaises(d.RetainedInputInvalid):d.assess_retained(bad)
            self.assertEqual([],hooks)
        bad=copy.deepcopy(value);bad['observations']['file_observations'][0]['identity']['inode']+=1
        self.assertIn('FILE_IDENTITY_REPORT_DISAGREEMENT',codes(metadata(bad)))

    def test_each_original_run_field_and_all_ack_field_types_reject_or_report_disagreement(self):
        original_fields=run()
        for field in original_fields:
            value=self.sample()
            def change(p):
                old=p['original_run'][field]
                p['original_run'][field]=old+1 if type(old) is int else 'local' if field=='plane' else 'f'*len(old)
            change_line(value,'journal.jsonl',0,change);meta=metadata(value)
            self.assertTrue({'INVALID_CLOSED_CANONICAL_RECORD','ORIGINAL_BINDING_CONFLICT'} & codes(meta))
        hooks=[]
        class Foreign:
            def __eq__(self,other):hooks.append('eq');raise AssertionError('FOREIGN_COMPARISON')
        for field in self.reported['observations']['producer_acknowledgments'][0]['ack']:
            value=copy.deepcopy(self.reported);value['observations']['producer_acknowledgments'][0]['ack'][field]=Foreign()
            with self.assertRaises(d.RetainedInputInvalid):d.assess_retained(value)
            self.assertEqual([],hooks)

    def test_all_resource_families_and_supplied_bytes_do_not_create_registry_or_catalog_ids(self):
        kernel=Kernel()
        with kernel.install():
            owner=t.TransactionCoordinator(ident(1),run(),storage=kernel.storage(),clock=Clock())
            for i,family in enumerate(t.FAMILIES,1):
                value=intent(i);value['family']=family;receipt=owner.register_intent(value);owner.confirm_receipt(confirmation(receipt))
            supplied=payload(kernel.bytes());owner.close()
        meta=self.assert_pending(supplied)
        self.assertEqual(set(t.FAMILIES),{r['value']['payload']['family'] for r in file_result(meta,'membership.jsonl')['records']})
        self.assertNotIn('registry_id',json.dumps(meta));self.assertNotIn('journal_id',json.dumps(meta));self.assertNotIn('catalog_id',json.dumps(meta))
        self.assertTrue(all(v.startswith('UNAVAILABLE_') for v in meta['compatibility'].values()))


if __name__=='__main__':unittest.main(verbosity=2)
