from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[2]
OLD=ROOT/'candidate-documentation-3.0.0-r2';C=ROOT/'candidate-documentation-3.0.0-r3'
assert not C.exists();shutil.copytree(OLD,C)
def save(p,t):p.write_bytes(t.encode('utf-8'))
def js(p,v):save(p,json.dumps(v,indent=2,ensure_ascii=False)+'\n')
sec=C/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';t=sec.read_text(encoding='utf-8')
t=t.replace('Each connection handles exactly one request and response, then closes.', 'Each broker-aware connection client uses one persistent, launch-bound connection for bounded sequential exchanges under §9.3. Each individual packet contains exactly one request or response; no pipelining or replacement connection is allowed.')
t=t.replace('No stream concatenation, multiple requests, arbitrary length field or caller-supplied peer identity is accepted.', 'No stream concatenation, multiple requests in a packet, pipelining, arbitrary length field or caller-supplied peer identity is accepted. The exact request sequence, reply bounds and repeat-resolution lifecycle are in §9.3.')
t=t.replace('Authenticate the **sender of each message**', 'For broker-aware connection clients, authenticate the **sender of each message**')
t=t.replace('Message authentication alone does not stop another holder reading an authorized response.', 'The following no-fork/no-exec socket profile applies only to the four broker-aware connection-client harnesses in §9.3, not native lease-only tools. Message authentication alone does not stop another holder reading an authorized response.')
t=t.replace('All read/release operations, including bootstrap and TLS leases, go through its single audited `SecretResolver` implementation.', 'All read/release operations, including bootstrap and TLS leases, go through its single audited `SecretResolver` implementation. The twelve §8 consumer/phase grants comprise nine socket-read grants for four harness principals and three internally scheduled native lease grants under §9.3; the delivery paths are disjoint.')
t=t.replace('Every reconnect asks the resolver again;', 'Every PostgreSQL reconnect asks the resolver again over the same persistent admitted broker channel;')
t=t.replace('## 10. ',(ROOT/'work/source-3.0.0/lifecycle-r3.md').read_text(encoding='utf-8')+'\n\n## 10. ',1)
t=t.replace('| FX02 | Per-request kernel sender/framing checks;', '| FX02 | Sequential persistent-channel framing/replay/limit checks, native/client profile separation and per-request kernel sender checks;')
t=t.replace('| FX03 | Lazy use-time resolution and audited reconnect;', '| FX03 | Four separate provisioning reads and repeated lazy use-time resolution/audited reconnect on one channel;')
t=t.replace('| FX05 | Actual broker/consumer/private lease ownership,', '| FX05 | Native initdb/issuer/server launch and child-process profiles without broker-FD inheritance; actual broker/consumer/private lease ownership,')
t += '\n\nCandidate r3 lifecycle repair: S1B-SRC-014-F01 is addressed by §9.3 and corresponding §9 protocol/profile corrections. Revision r2 and its failed compatibility review are preserved. This is still unreleased CHG-0009, not a new adopted release or qualified approval.\n'
save(sec,t)
for name in ['START-HERE.md','RELEASE-REVIEW.md']:
 p=C/name;s=p.read_text(encoding='utf-8');s += '\n\n## Candidate r3 review checkpoint\n\nRevision r2 is retained unchanged. This revision repairs S1B-SRC-014-F01: one persistent channel supports repeated independently authorized exchanges, while three native lease consumers use sealed internal launch grants and separate compatible process profiles. See security/09 §9.3, the updated contract projection and CANDIDATE-R3-DIFF.patch. The complete baseline-to-r3 owner diff remains OWNER-DIFF.patch. All source adoption, qualified review and actual runtime gates remain OPEN. Earlier revision notes describe preserved history; current identities are in this package inventory.\n';save(p,s)
for relative in ['CHANGELOG.md','docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md','docs-engineering/97-CONSISTENCY-MATRIX.md']:
 p=C/relative;s=p.read_text(encoding='utf-8');s+='\n\nCandidate r3 CHG-0009 clarification: security/09 §9.3 repairs S1B-SRC-014-F01 with repeat resolution on one persistent broker channel and disjoint native lease launch profiles. The earlier single-use socket design was incompatible with provisioning/reconnect and remains preserved in candidate r2. This is an unreleased candidate correction; actual qualification and source adoption remain pending.\n';save(p,s)
c=json.loads((C/'FIXTURE-CONTRACT.json').read_text(encoding='utf-8'))
c['candidate_revision']='r3';c['store']['transport']='pathname AF_UNIX/SOCK_SEQPACKET; one persistent launch-bound connection, sequential request/reply exchanges'
p=c['request_protocol'];p.update(requests_per_connection=64,max_response_bytes=16384,one_in_flight=True,sequence_start=1,sequence_step=1,replacement_connection=False,exchange_timeout_seconds=5,connection_failure='close channel and tear down fixture; no replacement')
c['consumer_profiles']={'socket_consumers':['db.provision','db.migrate','db.runtime','db.readonly'],'native_lease_consumers':['db.initdb','tls.server','tls.issuer'],'socket_grants':9,'native_lease_grants':3,'native_broker_fd':False,'native_blanket_fork_exec_ban':False,'native_pinned_launch_profile_required':True,'lease_authorization':'broker internal lease.publish plus sealed exact launch record; no fabricated socket sender','lease_launch_audit_before_publish':True,'lease_launch_identity_failure':'remove lease and terminate native tree; fixture teardown','root_lease':False,'runtime_status':'BLOCKED/NOT_RUN'}
js(C/'FIXTURE-CONTRACT.json',c)
p=C/'scripts/verify_candidate_contract.py';s=p.read_text(encoding='utf-8')
s=s.replace("p['requests_per_connection']==1", "p['requests_per_connection']==64")
s=s.replace(" require(p['runtime_status']=='BLOCKED/NOT_RUN','runtime not proven')", """ require(p['runtime_status']=='BLOCKED/NOT_RUN','runtime not proven')
 require(p['max_response_bytes']==16384 and p['one_in_flight'] is True and p['sequence_start']==1 and p['sequence_step']==1 and p['replacement_connection'] is False and p['exchange_timeout_seconds']==5,'persistent sequential exchange contract')
 profiles=c['consumer_profiles']
 require(profiles['socket_consumers']==['db.provision','db.migrate','db.runtime','db.readonly'] and profiles['native_lease_consumers']==['db.initdb','tls.server','tls.issuer'],'disjoint closed consumer profiles')
 require(profiles['socket_grants']==9 and profiles['native_lease_grants']==3 and profiles['native_broker_fd'] is False and profiles['root_lease'] is False,'native lease separation')
 require(profiles['native_blanket_fork_exec_ban'] is False and profiles['native_pinned_launch_profile_required'] is True and profiles['lease_launch_audit_before_publish'] is True,'native launch compatibility and custody')""")
s=s.replace("'22 actual section headings/hashes; security/09 §§1-13 and database/01 §§4/12 bodies reviewed'", "'25 actual section headings/hashes; security/09 §§1-13 including9.1-9.3 and database/01 §§4/12 bodies reviewed'")
s=s.replace('closed12 external consumer-phase tuples plus internal root contract', 'closed12 resolver grants:9 socket/3 native lease plus internal root contract')
needle="if __name__=='__main__':"
extra='''def model_exchange(c,state,reference,plane,run_id,consumer,uid,phase,sequence,*,sender_ok=True,in_flight=False):
 """Static protocol trace only; no socket, material, clock or runtime authorization."""
 allowed=(not state['closed'] and sender_ok and not in_flight
          and consumer in c['consumer_profiles']['socket_consumers']
          and type(sequence) is int and sequence==state['next_seq'] and sequence<=64
          and model_binding(c,reference,plane,run_id,consumer,uid,phase))
 if not allowed:return False,{'closed':True,'next_seq':state['next_seq']}
 return True,{'closed':False,'next_seq':sequence+1}

def model_native_lease(c,reference,plane,run_id,consumer,uid,phase,conditions):
 """Declared launch-grant fault model; no process or lease is created."""
 return (consumer in c['consumer_profiles']['native_lease_consumers']
         and model_binding(c,reference,plane,run_id,consumer,uid,phase)
         and all(conditions[k] is True for k in ('internal_broker_operation','sealed_launch','pinned_executable_arguments','exact_uid_resource','audit_fsynced','compatible_native_profile'))
         and conditions['broker_fd_inherited'] is False)

'''
assert needle in s;s=s.replace(needle,extra+needle);save(p,s)
p=C/'scripts/test_candidate_contract.py';s=p.read_text(encoding='utf-8').replace('model_reserve_nonce,EXPECTED','model_reserve_nonce,model_exchange,model_native_lease,EXPECTED').replace("('requests_per_connection',2)","('requests_per_connection',65)")
newtests=''' def test_four_provisioning_reads_and_teardown_on_same_connection(self):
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
'''
s=s.replace("if __name__=='__main__':",newtests+"if __name__=='__main__':");save(p,s)
print('Prepared r3 working candidate; not packaged or adopted.')
