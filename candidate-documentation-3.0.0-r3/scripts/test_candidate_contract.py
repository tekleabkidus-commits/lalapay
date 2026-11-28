import copy,json,unittest
from pathlib import Path
from verify_candidate_contract import validate_contract,model_binding,model_message_sender,model_object_release,model_reserve_nonce,model_exchange,model_native_lease,EXPECTED
import os
ROOT=Path(os.environ.get('LALAPAY_DOCS_ROOT',str(Path(__file__).resolve().parents[1])))
C=json.loads((ROOT/'FIXTURE-CONTRACT.json').read_text(encoding='utf-8'))
RUN='a'*32
class CandidateContractTests(unittest.TestCase):
 def test_valid_projection_and_every_registered_consumer(self):
  validate_contract(C)
  for plane in ['local','ci']:
   for namespace,item,consumer,uid,phase in EXPECTED:
    with self.subTest(plane=plane,consumer=consumer,phase=phase):self.assertTrue(model_binding(C,f'secret://{plane}/{namespace}/{RUN}/{item}',plane,RUN,consumer,uid,phase))
 def test_bad_reference_shapes(self):
  for ref in [f'SECRET://ci/database-app-rw/{RUN}/password',f'secret://CI/database-app-rw/{RUN}/password',f'secret://ci/database-app-rw/{RUN}/%70assword',f'secret://ci/database-app-rw/{RUN}/../password',f'secret://ci/database-app-rw/{RUN}/password?x=1',f'secret://ci@host/database-app-rw/{RUN}/password',f'secret://ci:1/database-app-rw/{RUN}/password',f'secret://ci/database-app-rw/{RUN}/password#x',f'secret://ci//{RUN}/password']:
   with self.subTest(ref=ref):self.assertFalse(model_binding(C,ref,'ci',RUN,'db.runtime',1105,'TEST'))
 def test_wrong_plane_run_role_consumer_uid_phase(self):
  ref=f'secret://ci/database-app-rw/{RUN}/password'
  for args in [('local',RUN,'db.runtime',1105,'TEST'),('ci','b'*32,'db.runtime',1105,'TEST'),('ci',RUN,'db.migrate',1105,'TEST'),('ci',RUN,'db.runtime',1103,'TEST'),('ci',RUN,'db.runtime',1105,'PROVISION')]:
   with self.subTest(args=args):self.assertFalse(model_binding(C,ref,*args))
 def test_bootstrap_grants_are_coupled(self):
  ref=f'secret://ci/database-bootstrap/{RUN}/password'
  self.assertFalse(model_binding(C,ref,'ci',RUN,'db.initdb',1102,'TEARDOWN'))
  self.assertFalse(model_binding(C,ref,'ci',RUN,'db.provision',1103,'INITDB'))
 def test_sealed_issuer_and_unregistered_subtype(self):
  self.assertFalse(model_binding(C,f'secret://ci/database-tls-issuer/{RUN}/private-key','ci',RUN,'tls.issuer',1101,'TEST'))
  self.assertFalse(model_binding(C,f'secret://ci/database-tls-client/{RUN}/private-key','ci',RUN,'db.runtime',1105,'TEST'))
 def test_unaudited_or_unverified_downgrades_rejected(self):
  for section,key,value in [('tls','client_sslmode','require'),('tls','probe_before_client_credentials',False),('tls','public_trust',True),('tls','client_keys_per_run',1),('store','audit_before_release_fsync',False),('store','persistent_secret_backing',True),('store','required_no_swap_core_trace',False),('lifecycle','cleanup_pending_disables',False),('lifecycle','terminate_existing_sessions',False),('lifecycle','restart_requires_new_run',False)]:
   c=copy.deepcopy(C);c[section][key]=value
   with self.subTest(section=section,key=key):self.assertRaises(ValueError,validate_contract,c)
 def test_wildcard_and_cross_phase_policy_edits_rejected(self):
  for key,val in [('namespace','*'),('phase','TEST'),('consumer','db.runtime')]:
   c=copy.deepcopy(C);c['binding_tuples'][-1][key]=val
   with self.subTest(key=key):self.assertRaises(ValueError,validate_contract,c)
 def test_missing_or_duplicate_binding_rejected(self):
  c=copy.deepcopy(C);c['binding_tuples'].pop();self.assertRaises(ValueError,validate_contract,c)
  c=copy.deepcopy(C);c['binding_tuples'].append(c['binding_tuples'][0]);self.assertRaises(ValueError,validate_contract,c)
 def test_false_approval_activation_and_results_rejected(self):
  for key,val in [('status','ADOPTED'),('qualified_approvals',[{'reviewer':'agent','decision':'PASS'}]),('planes',['local','ci','production']),('renewal',True),('max_run_seconds',3600)]:
   c=copy.deepcopy(C);c[key]=val
   with self.subTest(key=key):self.assertRaises(ValueError,validate_contract,c)
  c=copy.deepcopy(C);c['gates']['SUP-G004-A']='CLOSED';self.assertRaises(ValueError,validate_contract,c)
  c=copy.deepcopy(C);c['runtime_results']['FX06']='PASS';self.assertRaises(ValueError,validate_contract,c)
 def test_message_sender_not_original_connector_authorizes_request(self):
  registered=[4105,1105,1105]
  valid={'connected_peer':registered,'sender_credentials':registered,'credential_records':1,'sender_alive':True,'same_start_time':True,'same_executable':True,'length':100,'flags':[],'ancillary':['SCM_CREDENTIALS'],'privileged_sender':False,'fd_export_allowed':False,'unauthorized_response_reader':False}
  self.assertTrue(model_message_sender(valid,registered))
  for key,value in [('sender_credentials',[4900,1199,1199]),('credential_records',0),('credential_records',2),('sender_alive',False),('same_start_time',False),('same_executable',False),('length',4097),('length',0),('flags',['MSG_TRUNC']),('flags',['MSG_CTRUNC']),('ancillary',['SCM_CREDENTIALS','SCM_RIGHTS']),('ancillary',[]),('privileged_sender',True),('fd_export_allowed',True),('unauthorized_response_reader',True)]:
   packet=copy.deepcopy(valid);packet[key]=value
   with self.subTest(key=key,value=value):self.assertFalse(model_message_sender(packet,registered))
  # Changing stale connector metadata cannot change the actual registered sender result.
  packet=copy.deepcopy(valid);packet['connected_peer']=[4900,1199,1199];self.assertTrue(model_message_sender(packet,registered))
 def test_request_protocol_downgrades_and_response_custody_fail(self):
  for key,value in [('socket','SOCK_STREAM'),('SO_PASSCRED',False),('receive','read'),('credential_records',0),('max_packet_bytes',65536),('requests_per_connection',65),('sender_basis','SO_PEERCRED'),('reject_flags',[]),('reject_ancillary',[]),('drop_client_capabilities',False),('reject_descriptor_export',False),('prevent_unauthorized_response_read',False),('runtime_status','PASS')]:
   c=copy.deepcopy(C);c['request_protocol'][key]=value
   with self.subTest(key=key):self.assertRaises(ValueError,validate_contract,c)
 def test_encrypted_store_downgrades_root_export_and_recursive_audit_rejected(self):
  for key,value in [('algorithm','plaintext'),('tag_bits',96),('nonce_strategy','random untracked'),('max_encryption_attempts',33),('root_external_read',True),('root_persistent',True),('root_lease',True),('store_plaintext_fallback',True),('bootstrap_audit_depends_on_store_or_db',True),('aad_fields',['reference']),('audit_before_release',False),('tag_verified_before_release',False),('root_object_teardown',False)]:
   c=copy.deepcopy(C);c['encryption'][key]=value
   with self.subTest(key=key):self.assertRaises(ValueError,validate_contract,c)
  for consumer,uid in [('db.runtime',1105),('db.provision',1103),('tls.issuer',1101),('store.crypto',1100)]:
   self.assertFalse(model_binding(C,f'secret://ci/fixture-store-root/{RUN}/encryption-key','ci',RUN,consumer,uid,'TEST'))
 def test_object_binding_and_release_failure_metadata(self):
  expected={'format':'LPFXENC1','reference':f'secret://ci/database-app-rw/{RUN}/password','class':'postgresql-connection-credential','run_id':RUN,'object_version':1,'expires_at_unix_ms':1800000,'contract_sha256':'0'*64}
  conditions={'root_present':True,'tag_valid':True,'audit_available':True,'run_live':True,'phase_allowed':True,'nonce_reserved':True,'plaintext_fallback':False,'nonce_counter':1,'plaintext_size':64}
  self.assertTrue(model_object_release(expected,expected,conditions))
  for field in expected:
   actual=copy.deepcopy(expected);actual[field]='mismatched'
   with self.subTest(field=field):self.assertFalse(model_object_release(actual,expected,conditions))
  for key,value in [('root_present',False),('tag_valid',False),('audit_available',False),('run_live',False),('phase_allowed',False),('nonce_reserved',False),('plaintext_fallback',True),('nonce_counter',0),('nonce_counter',33),('plaintext_size',8193)]:
   bad=copy.deepcopy(conditions);bad[key]=value
   with self.subTest(key=key):self.assertFalse(model_object_release(expected,expected,bad))
 def test_nonce_reservation_model_burns_attempts_and_exhausts(self):
  counter=0;reserved=[]
  for _ in range(32):counter=model_reserve_nonce(counter);reserved.append(counter)
  self.assertEqual(list(range(1,33)),reserved)
  self.assertRaises(ValueError,model_reserve_nonce,counter)
  for invalid in [-1,True,1.5]:self.assertRaises(ValueError,model_reserve_nonce,invalid)
  # Simulated failed encryption never rolls the caller's reserved counter back.
  consumed=model_reserve_nonce(0);self.assertEqual(2,model_reserve_nonce(consumed))
 def test_four_provisioning_reads_and_teardown_on_same_connection(self):
  state={'closed':False,'next_seq':1}
  for seq,(namespace,item,phase) in enumerate([('database-bootstrap','password','PROVISION'),('database-role-verifier','app_rw','PROVISION'),('database-role-verifier','app_migrate','PROVISION'),('database-role-verifier','app_ro','PROVISION'),('database-bootstrap','password','TEARDOWN')],1):
   allowed,state=model_exchange(C,state,f'secret://ci/{namespace}/{RUN}/{item}','ci',RUN,'db.provision',1103,phase,seq)
   self.assertTrue(allowed)
  allowed,state=model_exchange(C,state,f'secret://ci/database-role-verifier/{RUN}/app_rw','ci',RUN,'db.provision',1103,'TEARDOWN',6)
  self.assertFalse(allowed);self.assertTrue(state['closed'])
 def test_reconnect_replay_pipeline_and_limit_on_persistent_channel(self):
  ref=f'secret://ci/database-app-rw/{RUN}/password';state={'closed':False,'next_seq':1}
  for seq in range(1,65):
   allowed,state=model_exchange(C,state,ref,'ci',RUN,'db.runtime',1105,'TEST',seq);self.assertTrue(allowed)
  self.assertFalse(model_exchange(C,state,ref,'ci',RUN,'db.runtime',1105,'TEST',65)[0])
  for kwargs,seq in [({},2),({'sender_ok':False},1),({'in_flight':True},1)]:
   allowed,closed=model_exchange(C,{'closed':False,'next_seq':1},ref,'ci',RUN,'db.runtime',1105,'TEST',seq,**kwargs)
   self.assertFalse(allowed);self.assertFalse(model_exchange(C,closed,ref,'ci',RUN,'db.runtime',1105,'TEST',1)[0])
 def test_native_lease_principals_are_not_socket_clients(self):
  conditions=dict(internal_broker_operation=True,sealed_launch=True,pinned_executable_arguments=True,exact_uid_resource=True,audit_fsynced=True,compatible_native_profile=True,broker_fd_inherited=False)
  for namespace,item,consumer,uid,phase in EXPECTED:
   if consumer not in C['consumer_profiles']['native_lease_consumers']:continue
   ref=f'secret://ci/{namespace}/{RUN}/{item}'
   self.assertTrue(model_native_lease(C,ref,'ci',RUN,consumer,uid,phase,conditions))
   self.assertFalse(model_exchange(C,{'closed':False,'next_seq':1},ref,'ci',RUN,consumer,uid,phase,1)[0])
   for key in conditions:
    bad=conditions.copy();bad[key]=not bad[key]
    with self.subTest(consumer=consumer,key=key):self.assertFalse(model_native_lease(C,ref,'ci',RUN,consumer,uid,phase,bad))
 def test_lifecycle_and_native_profile_downgrades_rejected(self):
  for section,key,value in [('request_protocol','one_in_flight',False),('request_protocol','replacement_connection',True),('request_protocol','sequence_start',0),('request_protocol','max_response_bytes',99999),('consumer_profiles','native_broker_fd',True),('consumer_profiles','native_blanket_fork_exec_ban',True),('consumer_profiles','native_pinned_launch_profile_required',False),('consumer_profiles','root_lease',True)]:
   c=copy.deepcopy(C);c[section][key]=value
   with self.subTest(key=key):self.assertRaises(ValueError,validate_contract,c)
if __name__=='__main__':unittest.main(verbosity=2)
