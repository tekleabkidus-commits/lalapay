from pathlib import Path
import sys,json,hashlib,ast,copy,itertools
from unittest.mock import patch
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import watchdog_controller as w
from test_watchdog_controller import Seams,run,data
old=R.parent/'r42';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();prior=json.loads((old/'phase-compatibility-results.json').read_text());before={n:sha(old/n) for n in ('phase_compatibility_probe.py','phase-compatibility-results.json')}
def snap(out):
 m=data(out);assert out.metadata_sha256==hashlib.sha256(out.metadata).hexdigest() and m['verified_actions']==[]
 assert (out.effect_authority,out.admission_authority,out.cleanup_authority,out.assessment041_authority)==('NONE',)*4 and out.source_adoption=='NOT_ADOPTED' and len(out.missing_integrations)==8
 assert m['durability']=='IN_MEMORY_ONLY' and m['independent_observation']=='NOT_ESTABLISHED'
 return m
def step(c,orderly=False):
 with patch('builtins.open',side_effect=AssertionError('unexpected I/O')),patch.object(Path,'open',side_effect=AssertionError('unexpected I/O')):return snap(c.step(orderly=orderly))
counts={};records=[];transitions=[]
def add(k):counts[k]=counts.get(k,0)+1
# Same inputs and independent expected outcomes as the original B198 matrix.
for plane,phase,health,delta in itertools.product(('local','ci'),prior['source_active_phases'],('OK_REPORTED','FAILED','MISSING'),(-1,0,1)):
 s=Seams(run(plane));s.obs['phase']=phase;s.obs['health']['host']=health;s.obs['clock']['monotonic_ns']=s.run['deadline_monotonic_ns']+delta;c=s.controller();m=step(c)
 failure=health!='OK_REPORTED' or delta>=0;expected_mode='FAILURE' if failure else 'MONITORING';expected_action='revoke-all-access' if failure else None
 actual=json.loads(s.requests[0])['action'] if s.requests else None
 assert m['mode']==expected_mode and actual==expected_action and not m['progress_blocked']
 records.append({'plane':plane,'phase':phase,'host_health':health,'deadline_delta_ns':delta,'expected_mode':expected_mode,'expected_first_action':expected_action,'actual_mode':m['mode'],'actual_first_action':actual,'progress_blocked':m['progress_blocked']});add('original_phase_matrix_matches')
for failure in prior['mismatches']:
 now=next(r for r in records if all(r[k]==failure[k] for k in ('plane','phase','host_health','deadline_delta_ns')))
 assert now['actual_mode']==failure['expected_mode'] and now['actual_first_action']==failure['expected_first_action'] and not now['progress_blocked']
# Replay the four exact original transitions, including failure already present
# on arrival at TLS_VERIFIED, then continue to TEST with failed host health.
for row in prior['permanent_block_reproductions']:
 s=Seams(run(row['plane']));s.obs['phase']='TLS_START';c=s.controller();assert step(c)['mode']=='MONITORING'
 s.obs['phase']='TLS_VERIFIED';s.obs['health']['host']=row['health_at_TLS_VERIFIED'];m=step(c);snapshot=c.snapshot();prefix=m['events'];failed=row['health_at_TLS_VERIFIED']=='FAILED'
 assert not m['progress_blocked'] and m['mode']==('FAILURE' if failed else 'MONITORING') and len(s.requests)==int(failed)
 s.obs['phase']='TEST';s.obs['health']['host']='FAILED';later=step(c)
 expected=['revoke-all-access']+(['terminate-clients-and-sessions'] if failed else [])
 assert [json.loads(r)['action'] for r in s.requests]==expected and later['mode']=='FAILURE' and not later['progress_blocked'] and later['events'][:len(prefix)]==prefix
 assert snapshot.metadata_sha256==hashlib.sha256(snapshot.metadata).hexdigest()
 transitions.append({'plane':row['plane'],'health_at_TLS_VERIFIED':row['health_at_TLS_VERIFIED'],'original_counterexample_resolved':True,'reported_action_sequence':expected});add('original_permanent_blocks_resolved')
# New-phase monitoring followed by all critical health failures/missing reports,
# deadline, clock loss/epoch/regression, either in TLS_VERIFIED or after TEST.
triggers=[('health',name,status) for name in ('supervisor','broker','audit','launcher','host','server') for status in ('FAILED','MISSING')]+[('clock',kind,None) for kind in ('deadline','missing','failed','epoch','regressed')]
for plane,nextphase,trigger in itertools.product(('local','ci'),('TLS_VERIFIED','TEST'),triggers):
 s=Seams(run(plane));s.obs['phase']='TLS_START';c=s.controller();step(c);s.obs['phase']='TLS_VERIFIED';m=step(c);prefix=m['events'];assert not s.requests and not m['progress_blocked']
 s.obs['phase']=nextphase;kind,name,value=trigger
 if kind=='health':s.obs['health'][name]=value
 elif name=='deadline':s.obs['clock']['monotonic_ns']=s.run['deadline_monotonic_ns']
 elif name in ('missing','failed'):s.obs['clock']={'status':name.upper(),'epoch_id':None,'monotonic_ns':None}
 elif name=='epoch':s.obs['clock']['epoch_id']='f'*32
 else:s.obs['clock']['monotonic_ns']-=1
 out=step(c);assert out['mode']=='FAILURE' and not out['progress_blocked'] and out['events'][:len(prefix)]==prefix and out['original_run']==run(plane)
 assert [json.loads(r)['action'] for r in s.requests]==['revoke-all-access'];add('new_phase_failure_takeovers')
# Admission of the phase does not widen admin eligibility, turn invalid phases
# into accepted values, or reset a previously blocked object.
hooks=[]
class Foreign(str):
 def __eq__(self,x):hooks.append('eq');return super().__eq__(x)
 __hash__=str.__hash__
for plane in ('local','ci'):
 s=Seams(run(plane));s.obs['phase']='TLS_VERIFIED';c=s.controller();m=step(c,True)
 assert m['mode']=='FAILURE' and [json.loads(r)['action'] for r in s.requests]==['revoke-all-access'];add('orderly_not_expanded')
 for phase in ('DESTROYED','TLS_VERIFIED_OTHER','tls_verified','TLS_VERIFIED ','',None,True,1,[],{},Foreign('TLS_VERIFIED')):
  s=Seams(run(plane));s.obs['phase']=phase;c=w.WatchdogController(s.run,s.inv,observations=lambda:s.obs,test_actions=s.act);hooks.clear();m=step(c)
  assert not hooks and m['progress_blocked'] and not s.requests and m['failures']==['OBSERVATION_UNAVAILABLE_OR_INVALID']
  saved=c.snapshot();s.obs['phase']='TLS_VERIFIED';s.obs['health']['host']='FAILED';assert c.step().metadata==saved.metadata;add('invalid_phase_and_no_reset')
 for position,exc in itertools.product(range(9),(OSError,KeyboardInterrupt,SystemExit)):
  s=Seams(run(plane));s.obs['phase']='TLS_VERIFIED';s.obs['health']['host']='FAILED'
  def act(raw):
   s.requests.append(raw);ack={'intent_id':hashlib.sha256(raw).hexdigest(),'outcome':'ACK_REPORTED'}
   if len(s.requests)==position+1:s.produced.append(ack);raise exc('lost synthetic report')
   return ack
  c=w.WatchdogController(s.run,s.inv,observations=s.read,test_actions=act)
  for _ in range(position):step(c)
  raised=None
  try:step(c)
  except BaseException as error:raised=type(error)
  assert raised==(None if exc is OSError else exc)
  saved=c.snapshot();m=snap(saved);assert m['progress_blocked'] and len(m['reported_obligations'])==position and len(m['attempted_actions'])==position+1
  assert len([e for e in m['events'] if e['kind']=='action.reply_reported'])==position
  for _ in range(3):assert c.step().metadata==saved.metadata
  assert len(s.requests)==position+1;add('new_phase_uncertain_action_cuts')
 for seam in ('pre','action','post'):
  s=Seams(run(plane));s.obs['phase']='TLS_VERIFIED';s.obs['health']['host']='FAILED';c=s.controller()
  if seam=='action':s.action_hook=lambda _:c.step()
  else:
   def reenter(x):
    if x.reads==(1 if seam=='pre' else 2):c.step()
   s.read_hook=reenter
  m=step(c);assert m['progress_blocked'] and 'REENTRANT_CALL' in m['failures'] and len(s.requests)==int(seam!='pre');add('new_phase_swallowed_reentry')
 for altered in ('epoch','run_id','profile','renewal'):
  s=Seams(run(plane));s.obs['phase']='TLS_VERIFIED';c=s.controller();step(c)
  if altered=='epoch':s.obs['original_run']['clock_epoch_id']='f'*32
  elif altered=='run_id':s.obs['original_run']['run_id']='f'*32
  elif altered=='profile':s.obs['original_run']['public_profile_sha256']='f'*64
  else:
   for key,delta in [('started_monotonic_ns',1000000),('deadline_monotonic_ns',1000000),('started_unix_ms',1),('expires_at_unix_ms',1)]:s.obs['original_run'][key]+=delta
  m=step(c);assert m['progress_blocked'] and m['original_run']==run(plane) and not s.requests and 'ORIGINAL_RUN_CHANGED' in m['failures'];add('new_phase_original_binding_cuts')
for n,pin in before.items():assert sha(old/n)==pin
result={'status':'PASS_WDG042_F01_INDEPENDENT_RETEST','counts':counts,'old_mismatches_resolved':18,'exact_original_transition_results':transitions,'all198_original_phase_cases':records,'original_B_evidence_preserved':before,'scope':'Repaired no-effect core; no authority, actual host timing, resource or runtime evidence. Original r42 defect evidence untouched.'}
(R/'phase-retest-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'status':result['status'],'counts':counts,'old_mismatches_resolved':18,'original_evidence_preserved':before},indent=2))
