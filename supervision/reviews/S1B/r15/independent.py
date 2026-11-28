from pathlib import Path
import sys,json,hashlib,copy
R=Path(__file__).resolve().parent;P=R.parents[3];C=R/'candidate'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
sys.path.insert(0,str(C/'scripts'));import verify_candidate_contract as v
c=json.loads((C/'FIXTURE-CONTRACT.json').read_text());run='c'*32;traces=[]
for plane in ['local','ci']:
 state={'closed':False,'next_seq':1};rows=[]
 grants=[t for t in c['binding_tuples'] if t['consumer']=='db.provision' and t['phase']=='PROVISION'];assert len(grants)==4
 for n,t in enumerate(grants,1):
  ref=f"secret://{plane}/{t['namespace']}/{run}/{t['item']}"
  ok,state=v.model_exchange(c,state,ref,plane,run,'db.provision',1103,'PROVISION',n);assert ok
  rows.append({'sequence':n,'reference':ref,'allowed':ok})
 ref=f'secret://{plane}/database-bootstrap/{run}/password'
 ok,state=v.model_exchange(c,state,ref,plane,run,'db.provision',1103,'TEARDOWN',5);assert ok
 sealed=f'secret://{plane}/database-role-verifier/{run}/app_ro'
 ok,state=v.model_exchange(c,state,sealed,plane,run,'db.provision',1103,'TEARDOWN',6);assert not ok and state['closed']
 assert not v.model_exchange(c,state,ref,plane,run,'db.provision',1103,'TEARDOWN',6)[0]
 traces.append({'plane':plane,'provisioning':rows,'teardown_bootstrap_read':True,'sealed_verifier_denied_and_channel_remains_closed':True})
 for principal,uid,namespace in [('db.runtime',1105,'database-app-rw'),('db.readonly',1106,'database-app-ro'),('db.migrate',1104,'database-app-migrate')]:
  ref=f'secret://{plane}/{namespace}/{run}/password';state={'closed':False,'next_seq':1}
  for n in range(1,65):
   ok,state=v.model_exchange(c,state,ref,plane,run,principal,uid,'TEST',n);assert ok,(principal,n)
  assert not v.model_exchange(c,state,ref,plane,run,principal,uid,'TEST',65)[0]
  for n,kwargs in [(0,{}),(2,{}),(True,{}),(1,{'sender_ok':False}),(1,{'in_flight':True})]:
   ok,failed=v.model_exchange(c,{'closed':False,'next_seq':1},ref,plane,run,principal,uid,'TEST',n,**kwargs);assert not ok and failed['closed']
   assert not v.model_exchange(c,failed,ref,plane,run,principal,uid,'TEST',1)[0]
 conditions=dict(internal_broker_operation=True,sealed_launch=True,pinned_executable_arguments=True,exact_uid_resource=True,audit_fsynced=True,compatible_native_profile=True,broker_fd_inherited=False)
 for t in c['binding_tuples']:
  if t['consumer'] not in c['consumer_profiles']['native_lease_consumers']:continue
  ref=f"secret://{plane}/{t['namespace']}/{run}/{t['item']}";args=(c,ref,plane,run,t['consumer'],t['uid'],t['phase'])
  assert v.model_native_lease(*args,conditions)
  assert not v.model_exchange(c,{'closed':False,'next_seq':1},ref,plane,run,t['consumer'],t['uid'],t['phase'],1)[0]
  for k in conditions:
   bad=conditions.copy();bad[k]=not bad[k];assert not v.model_native_lease(*args,bad)
original_manifest=P/'evidence/documentation-1.0.1/before-sha256.json';assert sha(original_manifest)=='883725c415b0511d2b11c6f86910a90c726505f95c5e011d13564c7e65cd252d'
orig=json.loads(original_manifest.read_text());count=0
for base,files in orig['roots'].items():
 for rel,h in files.items():assert sha(P/base/rel)==h;count+=1
assert count==3463
archives=json.loads((R.parent/'r14/held-preservation.json').read_text())['archives'];archives['LalaPay-3.0.0-Candidate-r2-Documentation.zip']='cdd8a11dfed7e5100de8f087b65f559a4b4898a6ad55dcb38261d7d8db04d629'
for name,h in archives.items():assert sha(P/'outputs'/name)==h
(R/'independent-traces.json').write_text(json.dumps({'scope':'Metadata model traces only; no processes, sockets, leases, crypto, credentials or certificates generated','provisioning_traces':traces,'six_plane_principal_repeat_sequences':'64 successful exchanges each; exchange65 denied','replay_wrong_start_boolean_sequence_sender_pipeline':'Rejected for all six plane/principal combinations; closed channel stays closed','six_native_grants':'Internal sealed exact lease binding allowed; each of seven custody condition inversions denied; socket use denied','owner_text_review':'security09 lines91-105 and140-154 require independent per-message checks, phase/audit checks, persistent single channel, bounded reply framing, failure teardown and disjoint harness/native custody; model does not implement clock/kernel/audit/crypto','held_originals':count,'held_archives':archives,'disposition':'PASS closes S1B-SRC-014-F01 at proposal/documentary scope only'},indent=2)+'\n',encoding='utf-8')
print('Independent local/ci sequential and native metadata traces pass;3463 originals and5 archives unchanged')
