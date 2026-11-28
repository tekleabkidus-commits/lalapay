from pathlib import Path
import sys,json,hashlib,itertools,random,builtins
from dataclasses import asdict,replace
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import cleanup_contract as c
import test_cleanup_contract as author
from precheck import FixtureExecutionDisabled
counts={}; results={}; eq_calls=[]
def inc(k):counts[k]=counts.get(k,0)+1
def check(p,accepted=True,group='controls'):
 inc(group)
 try:r=c.prepare_cleanup_contract(p)
 except c.CleanupContractFailure as e:
  assert not accepted and str(e)=='CLEANUP_PLAN_METADATA_INVALID';return
 assert accepted
 d=json.loads(r.metadata);assert r.metadata_sha256==hashlib.sha256(r.metadata).hexdigest()
 assert d['cleanup_state']=='CLEANUP_PENDING' and d['runtime_state']=='UNAVAILABLE_NOT_CREATED' and d['source_status']=='NOT_ADOPTED'
 assert d['evidence_state']=='SUPPLIED_REFERENCES_NOT_OPENED_OR_VERIFIED' and d['complete_resource_coverage']=='NOT_ESTABLISHED_BY_FAMILY_OR_ID_COUNTS'
 assert len(d['mandatory_open_gates'])==8 and len(set(d['mandatory_open_gates']))==8
 original=asdict(p)
 for field,key in [('families','family'),('artifacts','role'),('resource_evidence','registered_id')]:original[field]=sorted(original[field],key=lambda x:x[key])
 assert d['plan']==json.loads(json.dumps(original))
 return r,d

# Independent source-content oracle: access is denied, both consumer groups end,
# then leases/map/root/broker/shared and host absence; no executable cleanup.
tail=['remove-private-leases','remove-encrypted-object-map','destroy-accessible-root','terminate-broker-and-pid-namespace','verify-network-tmpfs-fd-trust-absence','verify-host-residue','retain-pending-recovery-status']
stops=['terminate-clients-and-sessions','terminate-native-families']
def source_order(actions,mode):
 pos={a:i for i,a in enumerate(actions)}
 def before(a,b):return pos[a]<pos[b]
 if not all(before(a,b) for a,b in zip(tail,tail[1:])):return False
 if not all(before('revoke-all-access',s) and before('verify-registered-ownership',s) and before(s,tail[0]) for s in stops):return False
 if mode=='ORDERLY':return before('enter-admin-only-teardown','audited-admin-disable-logins-and-terminate-sessions') and before('audited-admin-disable-logins-and-terminate-sessions','revoke-all-access')
 if not before('revoke-all-access','verify-registered-ownership'):return False
 return mode!='RECOVERY' or before('load-previous-exact-run-records','revoke-all-access')
allowed={}
for plane in ('local','ci'):
 for mode in ('ORDERLY','FAILURE','RECOVERY'):
  p=author.plan(mode,plane);head=[a for a in p.actions if a not in tail];valid=0
  for order in itertools.permutations(head):
   actions=order+tuple(tail);ok=source_order(actions,mode);check(replace(p,actions=actions),ok,'exhaustive_prefix_order');valid+=ok
  allowed[plane+'/'+mode]=valid
  # Every pair swap reaches every chain position, independently of exported edges.
  for i,j in itertools.combinations(range(len(p.actions)),2):
   actions=list(p.actions);actions[i],actions[j]=actions[j],actions[i]
   check(replace(p,actions=tuple(actions)),source_order(actions,mode),'whole_sequence_pair_swap')
assert set(allowed.values())=={2,8};results['valid_prefix_permutations']=allowed

for plane in ('local','ci'):
 for mode in ('ORDERLY','FAILURE','RECOVERY'):
  p=author.plan(mode,plane)
  for available,failed,after,path in itertools.product((False,True),(False,True),p.actions,('ORIGINAL_BROKER_JOURNAL','RECOVERY_EVIDENCE_PATH_UNIMPLEMENTED')):
   route_ok=mode!='ORDERLY' or (available and not failed)
   writer_ok=path!='ORIGINAL_BROKER_JOURNAL' or (available and not failed and p.actions.index(after)<p.actions.index('terminate-broker-and-pid-namespace'))
   check(replace(p,broker_available_metadata=available,original_audit_failed_metadata=failed,audit_intents=(c.AuditIntent(after,path),)),route_ok and writer_ok,'writer_boundary_matrix')

p=author.plan();families=tuple(replace(row,registered_ids=(f'{i:032x}',)) for i,row in enumerate(p.families,1));p=replace(p,families=families)
for i,row in enumerate(p.artifacts):
 for state in ('missing','pin','match','conflict','unplanned-observation','orphan-hash','orphan-record'):
  declared=row.declared_sha256 or 'b'*64; observed=None;eid=None
  if state in ('missing','unplanned-observation'):declared=None
  if state in ('match','unplanned-observation','orphan-hash'):observed=row.declared_sha256 or 'b'*64
  if state=='conflict':observed='c'*64
  if state in ('match','conflict','unplanned-observation','orphan-record'):eid='d'*32
  replacement=replace(row,declared_sha256=declared,supplied_observed_sha256=observed,evidence_record_id=eid)
  ok=state not in ('orphan-hash','orphan-record') and not (row.role in ('source-owner','fixture-contract') and declared is None)
  answer=check(replace(p,artifacts=p.artifacts[:i]+(replacement,)+p.artifacts[i+1:]),ok,'artifact_states')
  if ok:
   status=next(x['status'] for x in answer[1]['artifact_evidence'] if x['artifact']==row.role)
   assert status=={'missing':'DECLARATION_MISSING','pin':'DECLARED_PIN_ONLY','match':'MATCHING_SUPPLIED_OBSERVATION_NOT_VERIFIED','conflict':'SUPPLIED_IDENTITY_CONFLICT','unplanned-observation':'DECLARATION_MISSING'}[state]
for row in families:
 for outcome,identity,absence in itertools.product(('UNKNOWN','IDENTITY_MISMATCH','ABSENCE_REPORTED_UNVERIFIED','VERIFIED_DESTROYED'),(None,'e'*32),(None,'f'*32)):
  evidence=c.ResourceEvidence(row.family,row.registered_ids[0],identity,absence,outcome)
  ok=(outcome=='UNKNOWN' and absence is None) or (outcome=='IDENTITY_MISMATCH' and identity is not None and absence is None) or (outcome=='ABSENCE_REPORTED_UNVERIFIED' and identity is not None and absence is not None)
  answer=check(replace(p,resource_evidence=(evidence,)),ok,'resource_states')
  if ok:assert (row.registered_ids[0] not in answer[1]['resource_ids_without_supplied_absence'])==(outcome=='ABSENCE_REPORTED_UNVERIFIED')
good=c.ResourceEvidence(families[0].family,families[0].registered_ids[0],'e'*32,'f'*32,'ABSENCE_REPORTED_UNVERIFIED')
for evidence in ((good,good),(replace(good,registered_id='a'*32),),(replace(good,family=families[1].family),)):
 check(replace(p,resource_evidence=evidence),False,'orphan_duplicate_wrong_family')

class Foreign(str):
 def __eq__(self,other):eq_calls.append('eq');return True
 def __ne__(self,other):eq_calls.append('ne');return False
 __hash__=str.__hash__
class ForeignTuple(tuple):pass
class ChildPlan(c.CleanupPlan):pass
check(ChildPlan(**{f:getattr(p,f) for f in p.__dataclass_fields__}),False,'strict_types')
for field in ('plane','run_id','contract_sha256','owner_sha256','mode'):
 check(replace(p,**{field:Foreign('foreign')}),False,'strict_types')
for field in ('broker_available_metadata','original_audit_failed_metadata'):
 for value in (0,1,None,'False'):check(replace(p,**{field:value}),False,'strict_types')
for field in ('families','artifacts','resource_evidence','actions','audit_intents'):
 check(replace(p,**{field:ForeignTuple(getattr(p,field))}),False,'strict_types')
for field in ('family','registered_ids'):
 bad=Foreign('foreign') if field=='family' else ForeignTuple(families[0].registered_ids)
 check(replace(p,families=(replace(families[0],**{field:bad}),)+families[1:]),False,'strict_types')
check(replace(p,families=(replace(families[0],registered_ids=(Foreign('foreign'),)),)+families[1:]),False,'strict_types')
for i,row in enumerate(p.artifacts):
 for field in row.__dataclass_fields__:
  check(replace(p,artifacts=p.artifacts[:i]+(replace(row,**{field:Foreign('foreign')}),)+p.artifacts[i+1:]),False,'strict_types')
for field in good.__dataclass_fields__:check(replace(p,resource_evidence=(replace(good,**{field:Foreign('foreign')}),)),False,'strict_types')
for field in p.audit_intents[0].__dataclass_fields__:
 check(replace(p,audit_intents=(replace(p.audit_intents[0],**{field:Foreign('foreign')}),)),False,'strict_types')
check(replace(p,actions=(Foreign('foreign'),)+p.actions[1:]),False,'strict_types')
for field,base in [('families',families[0]),('artifacts',p.artifacts[0]),('resource_evidence',good),('audit_intents',p.audit_intents[0])]:
 child=type('Child'+type(base).__name__,(type(base),),{})(**asdict(base))
 rows=getattr(p,field);check(replace(p,**{field:(child,)+rows[1:]}),False,'strict_types')
assert eq_calls==[];results['custom_equality_calls']=0

# All 256 logical resources with supplied absences, 17 matching public pins and
# 32 audit intentions remain pending. No actual family/resource cardinality claim.
base=author.plan();rid=0;rows=[]
for i,row in enumerate(base.families):
 n=64 if i<4 else 0;ids=tuple(f'{v:032x}' for v in range(rid+1,rid+n+1));rid+=n;rows.append(replace(row,registered_ids=ids))
artifacts=tuple(replace(row,declared_sha256=row.declared_sha256 or 'b'*64,supplied_observed_sha256=row.declared_sha256 or 'b'*64,evidence_record_id=f'{i+1000:032x}') for i,row in enumerate(base.artifacts))
evidence=tuple(c.ResourceEvidence(row.family,rid,f'{int(rid,16)+2000:032x}',f'{int(rid,16)+3000:032x}','ABSENCE_REPORTED_UNVERIFIED') for row in rows for rid in row.registered_ids)
full=replace(base,families=tuple(rows),artifacts=artifacts,resource_evidence=evidence,audit_intents=base.audit_intents*32)
r,d=check(full,True,'maximum_bounds');assert not d['resource_ids_without_supplied_absence'] and len(d['missing_registered_family_ids'])==9
results['maximal_metadata_bytes']=len(r.metadata)
for changed in [replace(full,families=(replace(rows[0],registered_ids=rows[0].registered_ids+('a'*32,)),)+tuple(rows[1:])),replace(full,families=tuple(rows[:4])+(replace(rows[4],registered_ids=('a'*32,)),)+tuple(rows[5:])),replace(full,resource_evidence=evidence+(good,)),replace(full,audit_intents=full.audit_intents+(base.audit_intents[0],))]:check(changed,False,'over_bounds')
for i in range(32):
 rng=random.Random(i);fs=list(full.families);ars=list(full.artifacts);es=list(full.resource_evidence);rng.shuffle(fs);rng.shuffle(ars);rng.shuffle(es)
 rr,_=check(replace(full,families=tuple(fs),artifacts=tuple(ars),resource_evidence=tuple(es)),True,'inventory_permutations');assert rr==r

# Pure preparation must not dereference evidence or instantiate any operational
# module. Guard both ordinary and pathlib file reads after imports have completed.
old_open=builtins.open;old_read=Path.read_bytes;old_text=Path.read_text
def forbidden(*args,**kwargs):raise AssertionError('unexpected evidence/file access')
try:
 builtins.open=forbidden;Path.read_bytes=forbidden;Path.read_text=forbidden
 for pp in (base,full):check(pp,True,'no_evidence_file_reads')
 for arg in (r,c.PreparedCleanupContract(b'forged','0'*64,'FORGED'),None):
  try:c.UnavailableCleanupExecutor().execute(arg)
  except FixtureExecutionDisabled:inc('executor_unavailable')
  else:raise AssertionError('execution unexpectedly enabled')
finally:builtins.open=old_open;Path.read_bytes=old_read;Path.read_text=old_text
assert not {'composition_owner','native_metadata','run_lifecycle','producer_journal','audit_journal'}&set(sys.modules)
results.update(counts=counts,all_passed=True,scope='Public inert metadata; author plan helper reused transparently; independent source/order/writer/evidence assertions; no operational resources')
(R/'independent-results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8');print(json.dumps(results,indent=2))
