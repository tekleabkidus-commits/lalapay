import copy,json,unittest
from pathlib import Path
from verify_candidate_contract import validate_contract,model_binding,EXPECTED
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
if __name__=='__main__':unittest.main(verbosity=2)
